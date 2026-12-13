---
name: analisi-esportazioni-erp
description: "Verifica, quadrature multi-perimetro e riconciliazione di dati ERP, database SQL, banca e file CSV/Excel prima di ogni analisi CFO, con controllo deterministico tramite scripts/controlla_quadrature.py (fatture, banca, aging vs contabilità generale, bilancio dare/avere, duplicati P.IVA)."
license: Proprietary
metadata:
  hermes:
    tags: [ERP, Quadrature, Riconciliazione, Bilancio, Excel, CSV, Controllo di Gestione]
    related_skills: [auto-rilevamento-erp, riferimento-cfo-italia, margini-e-budget, previsione-cassa-e-crediti, cruscotto-direzionale]
---

# Analisi, quadrature e ponti multi-perimetro

Nessun numero entra in un report direzionale o in un cruscotto se prima non supera le quadrature. Un errore di lettura (doppio conteggio su join, separatore decimale invertito, note di credito con segno sbagliato, riga `Total` sommata al dettaglio, file troncato) distorce l'intera analisi.

Prima di leggere un'esportazione, verifica se esistono già **Skill aziendali** per il gestionale o la banca di questa azienda e consulta nella Conoscenza viva del Brain (`company_brain_knowledge` diretto) la mappatura conti, la soglia di materialità e il perimetro societario concordati. Quando scopri la struttura reale di un'esportazione aziendale (nomi colonne, codifica note di credito, chiavi di raccordo), salvala come **Skill aziendale** (`save_company_skill` via `tool_call`).

## Legge dei ponti multi-perimetro

Contabilità generale (bilancio di verifica), registri IVA/vendite, contabilità analitica (commesse/prodotti), estratto conto bancario e piani approvati rispondono a domande diverse e legittime. Quando due cifre differiscono:
1. **Non forzare mai una fonte sull'altra di nascosto** e non inserire tappi o arrotondamenti silenziosi;
2. **Costruisci il ponte di riconciliazione al centesimo** spiegando ogni scostamento (es. conti inclusi in un perimetro ed esclusi nell'altro, contributi in conto capitale senza analitica, righe analitiche senza commessa, fatture da emettere/ricevere, note di credito, ritenute a garanzia, Ri.Ba. sbf, split payment PA);
3. **Distingui sempre:** dato mancante, dato non disponibile per permessi, voce esclusa per policy, attività nulla e zero misurato.

## Controlli obbligatori su dati italiani

1. **Formati e segni:** rileva separatore (`;`, `,`, tab), formato decimale italiano vs anglosassone, date (`DD/MM/YYYY` vs `YYYY-MM-DD`) e verifica su campioni reali il segno delle note di credito (`TD04` / `NC`). Una cella importo vuota è un'anomalia da segnalare, mai uno zero silenzioso.
2. **Perimetro temporale e fiscale:** separa sempre **data documento**, **data registrazione**, **competenza economica** e **data incasso/pagamento**; distingui imponibile netto IVA (Conto Economico e margini) da lordo IVA (cassa e scadenzari).
3. **Nuovi conti e giroconti rilevanti:** nei controlli periodici non limitarti a cercare codici conto mai visti. Monitora anche **giroconti e riclassifiche di importo rilevante tra classi diverse** (anche quando i due conti hanno descrizioni identiche), conti prima dormienti che si movimentano e conti mappati che non confluiscono in nessuna riga del prospetto finale.
4. **Isolamento dei domini:** se una nuova voce di stato patrimoniale richiede conferma del responsabile, sospendi solo il prospetto impattato e continua ad aggiornare vendite, margini e cassa già quadrati con la loro data effettiva.
5. **Acquisti vs CAPEX vs Personale:** separa sempre acquisti a conto economico, investimenti capitalizzati (CAPEX) e costo del personale (escluso dagli elenchi acquisti fornitori e protetto da riservatezza).

## Verifica deterministica con `scripts/controlla_quadrature.py`

Usa lo script incluso (`scripts/controlla_quadrature.py`, solo libreria standard Python, aritmetica esatta `Decimal`) su esportazioni CSV prima di commentarle:

- **Testate vs righe fattura** (controlla sia tolleranza per documento sia deriva complessiva aggregata, rifiuta file vuoti e importi vuoti):
  ```bash
  python3 scripts/controlla_quadrature.py fatture \
    --testate testate.csv --righe righe.csv \
    --col-id numero_fattura --col-totale-testata imponibile \
    --col-totale-riga importo_riga --tolleranza 0.02 --tolleranza-totale 0.05
  ```
- **Bilancio di verifica Dare = Avere e totali lordi**:
  ```bash
  python3 scripts/controlla_quadrature.py bilancio \
    --bilancio bilancino.csv --col-conto codice_conto \
    --col-dare dare --col-avere avere --tolleranza 0.01
  ```
- **Estratto conto bancario (`saldo iniziale + movimenti = saldo finale`)**:
  ```bash
  python3 scripts/controlla_quadrature.py banca \
    --movimenti banca.csv --col-importo importo \
    --saldo-iniziale 125000.00 --saldo-finale 142380.45
  ```
- **Aging crediti/debiti con quadratura opzionale al saldo contabile di bilancio**:
  ```bash
  python3 scripts/controlla_quadrature.py aging \
    --scadenzario crediti.csv --col-scadenza data_scadenza \
    --col-residuo residuo --data-riferimento 2026-12-01 \
    --saldo-contabile 290824.19
  ```
- **Duplicati Partita IVA prima di qualsiasi join**:
  ```bash
  python3 scripts/controlla_quadrature.py duplicati-piva \
    --anagrafica clienti.csv --col-piva partita_iva --col-nome ragione_sociale
  ```

Lo script esce con `0` solo se il file è popolato e tutte le verifiche sono quadrate, `2` se rileva squadrature, importi mancanti o anomalie, `1` su errore di lettura o colonne mancanti.
