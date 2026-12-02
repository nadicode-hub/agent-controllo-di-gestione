---
name: analisi-esportazioni-erp
description: Verifica e riconciliazione di esportazioni del gestionale e della banca (CSV, Excel, ERP collegati) prima di ogni analisi economica o finanziaria. Adatta la lettura al gestionale reale dell'azienda tramite Skill aziendali e controlla quadrature testata-righe, duplicati su partita IVA o codice cliente, saldi bancari iniziali contro movimenti e fasce di scaduto usando scripts/controlla_quadrature.py.
license: Proprietary
metadata:
  hermes:
    tags: [ERP, Quadrature, Riconciliazione, Excel, CSV, Controllo di Gestione]
    related_skills: [onboarding-controllo-gestione, previsione-cassa-e-crediti, margini-e-budget, cruscotto-direzionale]
---

# Analisi e quadratura delle esportazioni ERP

Nessun numero entra in un report direzionale se prima non supera le quadrature.
Un errore di esportazione (doppio conteggio su join, separatore decimale
errato, note di credito con segno sbagliato, righe filtrate a metà mese) falsa
tutto il commento.

Prima di leggere un file, verifica se esistono già **Skill aziendali** per il
gestionale o la banca di questa azienda e consulta nella Conoscenza viva del
Brain (`company_brain_knowledge` via `tool_call`) la soglia di materialità e il
perimetro societario concordati. Quando incontri per la prima volta la
struttura reale di export del gestionale di questa azienda (nomi colonne,
codifica note di credito, mappatura conti), salvala come **Skill aziendale**
con `save_company_skill` (via `tool_call`) così resta valida per tutti gli
agenti.

## Regole di lettura per i file italiani

1. **Formati numerici e date**:
   - verifica subito se i file CSV/Excel usano separatore `;` o `,`, decimale
     `,` (`1.234,56`) o `.` (`1234.56`), e date `DD/MM/YYYY` o `YYYY-MM-DD`;
   - verifica il segno delle note di credito (spesso esportate con importo
     positivo e colonna tipo documento `NC` o `TD04`: vanno sottratte, mai
     sommate).
2. **Perimetro temporale e fiscale**:
   - distingui sempre tra **data documento**, **data registrazione** e
     **competenza economica**;
   - verifica se gli importi sono imponibili (al netto IVA, per conto economico
     e margini) oppure lordi IVA (per cassa e scadenzario crediti/debiti).
3. **Duplicati e chiavi sporche**:
   - controlla duplicati di `numero_documento + anno + controparte` e spazi o
     prefissi `IT` incoerenti sulle partite IVA prima di fare qualsiasi join.

## Verifica deterministica con lo script di controllo

Quando hai file CSV esportati dal gestionale o dalla banca, esegui lo script
incluso nella skill (`scripts/controlla_quadrature.py`) per avere una verifica
ripetibile e tracciabile senza errori di calcolo a mente.

Modalità disponibili:

- **Quadratura testata fatture contro righe**:
  ```bash
  python3 scripts/controlla_quadrature.py fatture \
    --testate testate.csv --righe righe.csv \
    --col-id numero_fattura --col-totale-testata imponibile \
    --col-totale-riga importo_riga --tolleranza 0.02
  ```
- **Quadratura estratto conto (saldo iniziale + movimenti = saldo finale)**:
  ```bash
  python3 scripts/controlla_quadrature.py banca \
    --movimenti banca.csv --col-importo importo \
    --saldo-iniziale 125000.00 --saldo-finale 142380.45
  ```
- **Controllo scadenzario crediti e fasce aging**:
  ```bash
  python3 scripts/controlla_quadrature.py aging \
    --scadenzario crediti.csv --col-scadenza data_scadenza \
    --col-residuo residuo --data-riferimento 2026-12-01
  ```
- **Controllo duplicati su Partita IVA / anagrafica**:
  ```bash
  python3 scripts/controlla_quadrature.py duplicati-piva \
    --anagrafica clienti.csv --col-piva partita_iva --col-nome ragione_sociale
  ```

Lo script accetta numeri sia in formato italiano (`1.250,50`) sia anglosassone
(`1250.50`), rileva automaticamente il delimitatore CSV (`;`, `,`, tab) e
restituisce JSON leggibile oltre al codice di uscita (`0` = quadrato, `2` =
squadratura o anomalia rilevata).

## Cosa fare in caso di squadratura

- **Mai forzare o nascondere la differenza.** Riporta l'importo esatto della
  squadratura, il numero di documenti coinvolti e i primi cinque casi con
  identificativo.
- Classifica la causa probabile:
  - arrotondamento IVA/centesimi (sotto soglia concordata);
  - note di credito con segno invertito;
  - fatture di acconto, omaggi, spese di trasporto o bolli presenti solo in
    testata;
  - duplicazione su anagrafica o esportazione parziale.
- Se la squadratura supera la soglia di materialità (per default `0,5%` del
  totale o `500,00 €`, salvo diversa policy confermata nel Brain), ferma la
  pubblicazione del report definitivo e presenta prima la diagnostica alla
  persona responsabile.
- Annota l'esito in `controllo/registro-chiusure.md`. Se la stessa anomalia di
  esportazione o di anagrafica si ripete, registrane in silenzio l'episodio
  datato in `controllo/miglioramenti-osservati.md` (etichettato come
  *riferimento di buona pratica*) per la revisione mensile.

## Consolidamento multi-società

Se il perimetro nel Brain comprende più società del gruppo:

1. verifica che tutte le società coprano esattamente le stesse date;
2. identifica le controparti infragruppo per Partita IVA e separa ricavi,
   costi, crediti e debiti infragruppo prima di sommare;
3. segnala qualsiasi sbilancio infragruppo (es. fattura emessa dalla società A
   e non ancora registrata dalla società B) in una riga dedicata `Sbilancio
   infragruppo da riconciliare`.
