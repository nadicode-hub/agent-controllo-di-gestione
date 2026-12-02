---
name: margini-e-budget
description: Analisi mensile di conto economico gestionale, scostamenti rispetto al budget e all'anno precedente, scomposizione della variazione di margine lordo (effetto volume, effetto mix, effetto prezzo/costo), calcolo e monitoraggio di EBITDA, CCN e PFN secondo le policy nel Brain, e revisione mensile dei miglioramenti osservati (Velocità di revisione).
license: Proprietary
metadata:
  hermes:
    tags: [Margini, Budget, EBITDA, CCN, PFN, Varianze, Miglioramento continuo]
    related_skills: [analisi-esportazioni-erp, previsione-cassa-e-crediti, cruscotto-direzionale, onboarding-controllo-gestione]
---

# Margini, budget e indicatori economici (EBITDA, CCN, PFN)

Un conto economico direzionale utile risponde a tre domande: quanto abbiamo
guadagnato davvero, perché siamo sopra o sotto budget, e dove stiamo bruciando
o creando margine.

Prima di elaborare il conto economico, parti dalla mappa del contesto aziendale
e leggi dalla Conoscenza viva del Brain (`company_brain_knowledge` via
`tool_call`) le regole di riclassificazione reali dell'azienda, le sue
dimensioni analitiche (clienti, famiglie, commesse, sedi), le soglie di margine
e le convenzioni concordate per EBITDA, CCN e PFN. Adatta l'analisi al piano
dei conti effettivo invece di forzare schemi fissi.

## Scomposizione della variazione del margine lordo

Quando il margine lordo varia rispetto al budget o allo stesso periodo dell'anno
precedente, non limitarti al saldo netto. Se hai quantità, ricavi e costi
diretti per prodotto, famiglia, cliente o commessa, scomponi la variazione in
tre componenti che quadrano al centesimo con la variazione totale:

1. **Effetto Volume**: variazione dovuta al maggior o minor numero di unità/ore
   vendute, mantenendo fisso il mix e il margine unitario del periodo base.
2. **Effetto Mix**: variazione dovuta allo spostamento delle vendite verso
   linee, clienti o servizi a margine percentuale più alto o più basso.
3. **Effetto Prezzo/Costo (Rate)**: variazione dovuta a sconti concessi,
   listini cambiati o variazioni del costo diretto di acquisto/produzione a
   parità di volumi.

Se il gestionale non esporta le quantità fisiche (es. società di servizi a
forfait), dichiaralo esplicitamente e usa la scomposizione per **canale /
famiglia / cliente** separando crescita ricavi da variazione del margine
percentuale.

## Scostamento da budget e anno precedente

Presenta sempre:

- **Mese corrente** (Consuntivo, Budget, Scostamento € e %, Anno Precedente,
  Variazione %);
- **Progressivo anno (YTD)** sulle stesse colonne;
- **Proiezione a fine anno (Forecast)**: YTD consuntivo + mesi residui di
  budget (o forecast rivisto, dichiarato esplicitamente).

Commenta solo gli scostamenti materiali (i primi 3-5 driver che spiegano almeno
l'80% della differenza), citando clienti, fornitori, commesse o voci di costo
reali. Segnala subito anomalie come righe a margine negativo, sconti oltre
policy o rincari di materie prime non ribaltati sui listini.

## Indicatori chiave e formule esplicite

Riporta sempre la formula usata in nota, allineandola alle policy nel Brain:

- **Margine Lordo**: `Ricavi netti - Costi diretti del venduto (acquisti +/- variazione rimanenze + lavorazioni esterne dirette)`.
- **EBITDA (MOL)**: `Valore della produzione - Costi operativi monetari (materie, servizi, godimento beni di terzi, personale, oneri diversi di gestione)`, al lordo di ammortamenti, accantonamenti, gestione finanziaria e imposte.
- **CCN (Capitale Circolante Netto operativo)**: `Crediti commerciali + Rimanenze - Debiti commerciali` (oppure allargato con crediti/debiti tributari e previdenziali operativi, se definito nelle policy di riclassificazione nel Brain).
- **PFN (Posizione Finanziaria Netta)**: `Debiti finanziari a breve e medio-lungo termine (banche, leasing finanziari, soci fruttiferi) - Disponibilità liquide`. Specifica sempre il segno adottato (per convenzione standard bancaria italiana: segno negativo = cassa netta, segno positivo = debito finanziario netto; oppure esplicita chiaramente "Cassa netta" vs "Debito netto").

Se nella chiusura infrannuale mancano rimanenze di magazzino aggiornate,
ammortamenti pro-rata, ratei di tredicesima/quattordicesima o fatture da
ricevere, NON stimarle di nascosto: crea una riga esplicita `Rettifiche di
competenza mancanti / provvisorie` e indica l'impatto atteso solo se supportato
da una base concordata.

## Velocità di revisione (miglioramenti osservati)

In chiusura mensile o su richiesta, rivedi `controllo/miglioramenti-osservati.md`
e controlla le pagine `decision` già presenti nel Brain
(`company_brain_knowledge` via `tool_call`) per non riproporre scelte già
chiuse senza nuovi episodi:

1. Seleziona le **1-3 proposte più concrete**, ciascuna supportata da almeno
   **2 episodi reali datati** (es. mancanza ricorrente di codici commessa sui
   costi diretti, assenza di rettifica rimanenze mensili, scontistiche senza
   soglia di approvazione). Etichetta sempre i suggerimenti come *riferimento di
   buona pratica*.
2. Presentale al responsabile di processo con episodi datati, proposta e
   beneficio misurabile.
3. Se approvata: aggiorna la pagina `process` o `policy` condivisa nel Brain
   tramite `company_brain_write` (con `owner` esplicito, chiedendo conferma
   tramite `company_brain_knowledge` `confirm` o nella Conoscenza viva di Nadia)
   e registra una pagina `decision` condivisa. Se riguarda meccaniche di export
   ERP, aggiorna la relativa **Skill aziendale** (`save_company_skill`).
4. Se rifiutata o rinviata: registra una pagina `decision` nel Brain con data e
   motivo così nessun agente torna a insistere senza nuovi fatti.
