#!/usr/bin/env python3
"""Controlli deterministici di quadratura su esportazioni ERP e banca (CSV).

Usa solo la libreria standard Python con aritmetica esatta Decimal.
Restituisce JSON su stdout:
- exit code 0: controlli popolati e quadrati senza anomalie bloccanti
- exit code 2: squadrature, file vuoto, celle mancanti, duplicati o anomalie rilevate
- exit code 1: errore di argomenti o file non leggibile
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


def parse_decimal(raw: str | None, *, allow_empty: bool = False) -> Decimal:
    """Converte stringhe numeriche italiane (1.234,56) o anglosassoni (1234.56).

    Rifiuta stringhe vuote per default per non trasformare celle mancanti in zero silenziosi.
    """
    if raw is None:
        raise ValueError("Valore numerico mancante")
    text = raw.strip().replace("\u00a0", "").replace(" ", "")
    text = text.replace("€", "").replace("EUR", "")
    if not text:
        if allow_empty:
            return Decimal("0")
        raise ValueError("Valore numerico vuoto")
    negative = False
    if text.startswith("(") and text.endswith(")"):
        negative = True
        text = text[1:-1]
    if text.endswith("-"):
        negative = True
        text = text[:-1]
    if text.startswith("−"):
        negative = True
        text = text[1:]
    if "," in text and "." in text:
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        parts = text.split(",")
        if len(parts) == 2 and len(parts[1]) <= 4:
            text = text.replace(",", ".")
        else:
            text = text.replace(",", "")
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"Numero non valido: {raw!r}") from exc
    return -abs(value) if negative else value


def parse_date(raw: str | None) -> dt.date:
    """Converte date YYYY-MM-DD, DD/MM/YYYY, DD-MM-YYYY o DD.MM.YYYY."""
    if raw is None or not raw.strip():
        raise ValueError("Data mancante")
    text = raw.strip().split(" ")[0].split("T")[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d", "%d.%m.%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Formato data non riconosciuto: {raw!r}")


def read_csv_with_headers(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Legge intestazioni e righe non vuote di un CSV rilevando il delimitatore."""
    content = path.read_text(encoding="utf-8-sig")
    lines = content.splitlines()
    if not lines:
        raise ValueError(f"File vuoto: {path}")
    sample = "\n".join(lines[:20])
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=";,\t|")
        delimiter = dialect.delimiter
    except csv.Error:
        delimiter = ";" if sample.count(";") >= sample.count(",") else ","
    reader = csv.DictReader(lines, delimiter=delimiter)
    if not reader.fieldnames:
        raise ValueError(f"Intestazioni mancanti in {path}")
    fieldnames = [h.strip() for h in reader.fieldnames if h is not None]
    rows: list[dict[str, str]] = []
    for row in reader:
        cleaned = {
            (k.strip() if k else ""): (v.strip() if v is not None else "")
            for k, v in row.items()
        }
        if any(cleaned.values()):
            rows.append(cleaned)
    return fieldnames, rows


def require_column(fieldnames: list[str], col: str, label: str) -> None:
    if col not in fieldnames:
        raise ValueError(f"Colonna '{col}' non trovata in {label}. Disponibili: {sorted(fieldnames)}")


def normalize_piva(raw: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]", "", raw or "").upper()
    if cleaned.startswith("IT") and len(cleaned) == 13 and cleaned[2:].isdigit():
        return cleaned[2:]
    return cleaned


def cmd_fatture(args: argparse.Namespace) -> tuple[dict, int]:
    h_fields, headers = read_csv_with_headers(Path(args.testate))
    l_fields, lines = read_csv_with_headers(Path(args.righe))
    require_column(h_fields, args.col_id, "testate")
    require_column(h_fields, args.col_totale_testata, "testate")
    require_column(l_fields, args.col_id, "righe")
    require_column(l_fields, args.col_totale_riga, "righe")

    if not headers or not lines:
        return (
            {
                "controllo": "fatture_testate_vs_righe",
                "quadrato": False,
                "errore_popolazione": "Almeno uno dei file non contiene righe dati",
                "documenti_testate": len(headers),
                "righe_dettaglio": len(lines),
            },
            2,
        )

    tol = Decimal(str(args.tolleranza))
    tol_tot = Decimal(str(args.tolleranza_totale))
    header_totals: dict[str, Decimal] = {}
    duplicate_headers: list[str] = []
    parse_errors: list[dict[str, str]] = []

    for idx, row in enumerate(headers, start=2):
        doc_id = row[args.col_id].strip()
        if not doc_id:
            parse_errors.append({"file": "testate", "riga": str(idx), "errore": "ID documento vuoto"})
            continue
        try:
            amount = parse_decimal(row[args.col_totale_testata])
        except ValueError as exc:
            parse_errors.append({"file": "testate", "riga": str(idx), "id": doc_id, "errore": str(exc)})
            continue
        if doc_id in header_totals:
            duplicate_headers.append(doc_id)
            header_totals[doc_id] += amount
        else:
            header_totals[doc_id] = amount

    line_totals: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    for idx, row in enumerate(lines, start=2):
        doc_id = row[args.col_id].strip()
        if not doc_id:
            parse_errors.append({"file": "righe", "riga": str(idx), "errore": "ID documento vuoto"})
            continue
        try:
            line_totals[doc_id] += parse_decimal(row[args.col_totale_riga])
        except ValueError as exc:
            parse_errors.append({"file": "righe", "riga": str(idx), "id": doc_id, "errore": str(exc)})

    all_ids = sorted(set(header_totals) | set(line_totals))
    mismatches = []
    only_in_headers = []
    only_in_lines = []
    abs_diff_sum = Decimal("0")

    for doc_id in all_ids:
        in_h = doc_id in header_totals
        in_l = doc_id in line_totals
        if in_h and not in_l:
            only_in_headers.append(doc_id)
        elif in_l and not in_h:
            only_in_lines.append(doc_id)
        h_val = header_totals.get(doc_id, Decimal("0"))
        l_val = line_totals.get(doc_id, Decimal("0"))
        diff = h_val - l_val
        abs_diff_sum += abs(diff)
        if abs(diff) > tol:
            mismatches.append(
                {
                    "id": doc_id,
                    "totale_testata": f"{h_val:.2f}",
                    "somma_righe": f"{l_val:.2f}",
                    "differenza": f"{diff:.2f}",
                }
            )

    tot_h = sum(header_totals.values(), Decimal("0"))
    tot_l = sum(line_totals.values(), Decimal("0"))
    tot_diff = tot_h - tot_l
    aggregate_drift = abs(tot_diff) > tol_tot or abs_diff_sum > tol_tot
    ok = (
        not parse_errors
        and not mismatches
        and not duplicate_headers
        and not only_in_headers
        and not only_in_lines
        and not aggregate_drift
    )
    result = {
        "controllo": "fatture_testate_vs_righe",
        "quadrato": ok,
        "documenti_testate": len(header_totals),
        "documenti_righe": len(line_totals),
        "totale_testate": f"{tot_h:.2f}",
        "totale_righe": f"{tot_l:.2f}",
        "differenza_complessiva": f"{tot_diff:.2f}",
        "somma_differenze_assolute": f"{abs_diff_sum:.2f}",
        "tolleranza_documento": f"{tol:.2f}",
        "tolleranza_totale": f"{tol_tot:.2f}",
        "deriva_aggregata_superata": aggregate_drift,
        "testate_duplicate": sorted(set(duplicate_headers)),
        "solo_in_testate": only_in_headers[:50],
        "solo_in_righe": only_in_lines[:50],
        "squadrature_trovate": len(mismatches),
        "prime_squadrature": mismatches[:25],
        "errori_lettura": parse_errors[:25],
    }
    return result, (0 if ok else 2)


def cmd_bilancio(args: argparse.Namespace) -> tuple[dict, int]:
    fields, rows = read_csv_with_headers(Path(args.bilancio))
    require_column(fields, args.col_conto, "bilancio")
    require_column(fields, args.col_dare, "bilancio")
    require_column(fields, args.col_avere, "bilancio")

    if not rows:
        return (
            {
                "controllo": "bilancio_dare_avere",
                "quadrato": False,
                "errore_popolazione": "Il file bilancio non contiene righe dati",
            },
            2,
        )

    tol = Decimal(str(args.tolleranza))
    tot_dare = Decimal("0")
    tot_avere = Decimal("0")
    seen_accounts: dict[str, int] = defaultdict(int)
    parse_errors: list[dict[str, str]] = []

    for idx, row in enumerate(rows, start=2):
        conto = row[args.col_conto].strip()
        if not conto:
            parse_errors.append({"riga": str(idx), "errore": "Codice conto vuoto"})
            continue
        seen_accounts[conto] += 1
        try:
            dare = parse_decimal(row[args.col_dare], allow_empty=bool(args.vuoto_come_zero))
            avere = parse_decimal(row[args.col_avere], allow_empty=bool(args.vuoto_come_zero))
        except ValueError as exc:
            parse_errors.append({"riga": str(idx), "conto": conto, "errore": str(exc)})
            continue
        tot_dare += dare
        tot_avere += avere

    diff = tot_dare - tot_avere
    dup_accounts = sorted(c for c, n in seen_accounts.items() if n > 1)
    ok = not parse_errors and abs(diff) <= tol and (not dup_accounts or bool(args.consenti_conti_duplicati))
    result = {
        "controllo": "bilancio_dare_avere",
        "quadrato": ok,
        "righe_analizzate": len(rows),
        "conti_unici": len(seen_accounts),
        "totale_dare": f"{tot_dare:.2f}",
        "totale_avere": f"{tot_avere:.2f}",
        "differenza_dare_avere": f"{diff:.2f}",
        "tolleranza": f"{tol:.2f}",
        "conti_duplicati": dup_accounts[:25],
        "errori_lettura": parse_errors[:25],
    }
    return result, (0 if ok else 2)


def cmd_banca(args: argparse.Namespace) -> tuple[dict, int]:
    fields, rows = read_csv_with_headers(Path(args.movimenti))
    require_column(fields, args.col_importo, "movimenti")
    opening = parse_decimal(args.saldo_iniziale)
    expected_closing = parse_decimal(args.saldo_finale)
    tol = Decimal(str(args.tolleranza))

    inflows = Decimal("0")
    outflows = Decimal("0")
    parse_errors: list[dict[str, str]] = []
    for idx, row in enumerate(rows, start=2):
        try:
            amount = parse_decimal(row[args.col_importo])
        except ValueError as exc:
            parse_errors.append({"riga": str(idx), "errore": str(exc)})
            continue
        if amount >= 0:
            inflows += amount
        else:
            outflows += amount

    computed_closing = opening + inflows + outflows
    diff = computed_closing - expected_closing
    ok = not parse_errors and abs(diff) <= tol
    result = {
        "controllo": "banca_saldi_vs_movimenti",
        "quadrato": ok,
        "righe_movimenti": len(rows),
        "saldo_iniziale": f"{opening:.2f}",
        "entrate": f"{inflows:.2f}",
        "uscite": f"{outflows:.2f}",
        "saldo_calcolato": f"{computed_closing:.2f}",
        "saldo_finale_atteso": f"{expected_closing:.2f}",
        "differenza": f"{diff:.2f}",
        "tolleranza": f"{tol:.2f}",
        "errori_lettura": parse_errors[:25],
    }
    return result, (0 if ok else 2)


def cmd_aging(args: argparse.Namespace) -> tuple[dict, int]:
    fields, rows = read_csv_with_headers(Path(args.scadenzario))
    require_column(fields, args.col_scadenza, "scadenzario")
    require_column(fields, args.col_residuo, "scadenzario")
    if not rows:
        return (
            {
                "controllo": "aging_crediti",
                "quadrato": False,
                "errore_popolazione": "Lo scadenzario non contiene righe dati",
            },
            2,
        )

    ref_date = parse_date(args.data_riferimento) if args.data_riferimento else dt.date.today()
    buckets: dict[str, Decimal] = {
        "a_scadere": Decimal("0"),
        "scaduto_1_30": Decimal("0"),
        "scaduto_31_60": Decimal("0"),
        "scaduto_61_90": Decimal("0"),
        "scaduto_oltre_90": Decimal("0"),
    }
    counts: dict[str, int] = {k: 0 for k in buckets}
    anomalies: list[dict[str, str]] = []
    by_customer: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    col_cliente = args.col_cliente
    if col_cliente:
        require_column(fields, col_cliente, "scadenzario")

    for idx, row in enumerate(rows, start=2):
        try:
            due = parse_date(row[args.col_scadenza])
            res = parse_decimal(row[args.col_residuo])
        except ValueError as exc:
            anomalies.append({"riga": str(idx), "errore": str(exc)})
            continue
        days_overdue = (ref_date - due).days
        if days_overdue <= 0:
            fascia = "a_scadere"
        elif days_overdue <= 30:
            fascia = "scaduto_1_30"
        elif days_overdue <= 60:
            fascia = "scaduto_31_60"
        elif days_overdue <= 90:
            fascia = "scaduto_61_90"
        else:
            fascia = "scaduto_oltre_90"
        buckets[fascia] += res
        counts[fascia] += 1
        if col_cliente and days_overdue > 0:
            by_customer[row[col_cliente] or "(senza nome)"] += res

    total = sum(buckets.values(), Decimal("0"))
    total_overdue = total - buckets["a_scadere"]
    top_overdue = sorted(by_customer.items(), key=lambda kv: kv[1], reverse=True)[:10]

    gl_check = None
    gl_ok = True
    if args.saldo_contabile is not None:
        gl_balance = parse_decimal(args.saldo_contabile)
        gl_diff = total - gl_balance
        gl_tol = Decimal(str(args.tolleranza))
        gl_ok = abs(gl_diff) <= gl_tol
        gl_check = {
            "saldo_contabile_atteso": f"{gl_balance:.2f}",
            "differenza_scadenzario_vs_bilancio": f"{gl_diff:.2f}",
            "tolleranza": f"{gl_tol:.2f}",
            "quadrato_al_bilancio": gl_ok,
        }

    ok = len(anomalies) == 0 and gl_ok
    result = {
        "controllo": "aging_crediti",
        "quadrato": ok,
        "riconciliato_al_bilancio": gl_check is not None and gl_ok,
        "data_riferimento": ref_date.isoformat(),
        "partite_analizzate": sum(counts.values()),
        "totale_esposizione": f"{total:.2f}",
        "totale_scaduto": f"{total_overdue:.2f}",
        "fasce_importi": {k: f"{v:.2f}" for k, v in buckets.items()},
        "fasce_conteggi": counts,
        "top_clienti_scaduti": [
            {"cliente": name, "scaduto": f"{val:.2f}"} for name, val in top_overdue
        ],
        "verifica_bilancio": gl_check,
        "righe_anomale": anomalies[:25],
    }
    return result, (0 if ok else 2)


def cmd_duplicati_piva(args: argparse.Namespace) -> tuple[dict, int]:
    fields, rows = read_csv_with_headers(Path(args.anagrafica))
    require_column(fields, args.col_piva, "anagrafica")
    col_nome = args.col_nome
    if col_nome:
        require_column(fields, col_nome, "anagrafica")
    if not rows:
        return (
            {
                "controllo": "duplicati_partita_iva",
                "quadrato": False,
                "errore_popolazione": "Il file anagrafica non contiene righe dati",
            },
            2,
        )

    groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    missing = 0
    invalid_it = []
    for idx, row in enumerate(rows, start=2):
        raw = row[args.col_piva]
        norm = normalize_piva(raw)
        if not norm:
            missing += 1
            continue
        if norm.isdigit() and len(norm) != 11:
            invalid_it.append({"riga": str(idx), "valore": raw})
        entry = {"riga": str(idx), "valore_originale": raw}
        if col_nome:
            entry["nome"] = row[col_nome]
        groups[norm].append(entry)

    duplicates = [
        {"piva_normalizzata": piva, "occorrenze": len(entries), "voci": entries}
        for piva, entries in sorted(groups.items())
        if len(entries) > 1
    ]
    ok = not duplicates and not invalid_it
    result = {
        "controllo": "duplicati_partita_iva",
        "quadrato": ok,
        "righe_totali": len(rows),
        "piva_mancanti": missing,
        "piva_italiane_lunghezza_errata": invalid_it[:25],
        "piva_duplicate": len(duplicates),
        "dettaglio_duplicati": duplicates[:25],
    }
    return result, (0 if ok else 2)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verifica deterministica di quadrature su esportazioni ERP e banca."
    )
    sub = parser.add_subparsers(dest="comando", required=True)

    p_fat = sub.add_parser("fatture", help="Quadra totali di testata contro somma righe")
    p_fat.add_argument("--testate", required=True, help="CSV testate fatture")
    p_fat.add_argument("--righe", required=True, help="CSV righe fatture")
    p_fat.add_argument("--col-id", required=True, help="Nome colonna identificativo documento")
    p_fat.add_argument("--col-totale-testata", required=True, help="Colonna totale in testate")
    p_fat.add_argument("--col-totale-riga", required=True, help="Colonna importo in righe")
    p_fat.add_argument("--tolleranza", type=float, default=0.02, help="Tolleranza per documento in euro")
    p_fat.add_argument("--tolleranza-totale", type=float, default=0.05, help="Tolleranza massima aggregata in euro")
    p_fat.set_defaults(func=cmd_fatture)

    p_bil = sub.add_parser("bilancio", help="Verifica quadratura Dare = Avere e conti duplicati")
    p_bil.add_argument("--bilancio", required=True, help="CSV bilancio di verifica")
    p_bil.add_argument("--col-conto", required=True, help="Colonna codice conto")
    p_bil.add_argument("--col-dare", required=True, help="Colonna totale Dare")
    p_bil.add_argument("--col-avere", required=True, help="Colonna totale Avere")
    p_bil.add_argument("--tolleranza", type=float, default=0.01, help="Tolleranza in euro")
    p_bil.add_argument("--vuoto-come-zero", action="store_true", help="Tratta celle Dare/Avere vuote come 0")
    p_bil.add_argument("--consenti-conti-duplicati", action="store_true", help="Consenti più righe per conto (es. movimenti)")
    p_bil.set_defaults(func=cmd_bilancio)

    p_bank = sub.add_parser("banca", help="Quadra saldo iniziale + movimenti contro saldo finale")
    p_bank.add_argument("--movimenti", required=True, help="CSV movimenti bancari")
    p_bank.add_argument("--col-importo", required=True, help="Colonna importo firmato")
    p_bank.add_argument("--saldo-iniziale", required=True, help="Saldo iniziale periodo")
    p_bank.add_argument("--saldo-finale", required=True, help="Saldo finale estratto conto")
    p_bank.add_argument("--tolleranza", type=float, default=0.01, help="Tolleranza in euro")
    p_bank.set_defaults(func=cmd_banca)

    p_aging = sub.add_parser("aging", help="Calcola fasce scaduto 1-30/31-60/61-90/90+ e quadratura opzionale al bilancio")
    p_aging.add_argument("--scadenzario", required=True, help="CSV partite aperte")
    p_aging.add_argument("--col-scadenza", required=True, help="Colonna data scadenza")
    p_aging.add_argument("--col-residuo", required=True, help="Colonna importo residuo")
    p_aging.add_argument("--col-cliente", help="Colonna ragione sociale (opzionale)")
    p_aging.add_argument("--data-riferimento", help="Data riferimento YYYY-MM-DD")
    p_aging.add_argument("--saldo-contabile", help="Saldo contabile di controllo in bilancio (opzionale)")
    p_aging.add_argument("--tolleranza", type=float, default=0.01, help="Tolleranza quadratura al bilancio")
    p_aging.set_defaults(func=cmd_aging)

    p_dup = sub.add_parser("duplicati-piva", help="Rileva partite IVA duplicate prima di join")
    p_dup.add_argument("--anagrafica", required=True, help="CSV clienti o fornitori")
    p_dup.add_argument("--col-piva", required=True, help="Colonna Partita IVA")
    p_dup.add_argument("--col-nome", help="Colonna ragione sociale (opzionale)")
    p_dup.set_defaults(func=cmd_duplicati_piva)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        payload, code = args.func(args)
    except (OSError, ValueError) as exc:
        print(json.dumps({"errore": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
