---
name: previsione-cassa-e-crediti
description: Previsione di cassa rolling a 13 settimane, analisi dello scadenzario crediti per fasce di scaduto (1-30, 31-60, 61-90, oltre 90 giorni), rischio di concentrazione clienti e preparazione di bozze di sollecito cortesi e ferme secondo le soglie e le policy nel Brain. Da usare per il monitoraggio settimanale della liquidità, il recupero crediti o simulazioni di tensione finanziaria.
license: Proprietary
metadata:
  hermes:
    tags: [Cash Flow, Tesoreria, Crediti, Aging, PMI]
    related_skills: [analisi-esportazioni-erp, margini-e-budget, cruscotto-direzionale, onboarding-controllo-gestione]
---

# Previsione di cassa a 13 settimane e crediti scaduti

La cassa non mente: una PMI sana a conto economico può andare in tensione
finanziaria in tre settimane per un paio di incassi ritardati o per il picco di
stipendi e F24.

Prima di aggiornare la proiezione, leggi dalla Conoscenza viva del Brain
(`company_brain_knowledge` via `tool_call`) i conti correnti e fidi attivi, la
soglia minima di cassa, eventuali fogli condivisi concordati e le policy di
sollecito dell'azienda.

## Previsione di cassa rolling (13 settimane)

Mantieni in `controllo/cassa-13-settimane.md` (e, se l'azienda usa fogli di
calcolo condivisi, nel file indicato nel Brain) la proiezione settimanale
costruita su dati verificati:

1. **Saldo iniziale di tesoreria**: somma dei saldi contabili e disponibili di
   tutti i conti correnti operativi (distinguendo liquidità libera da linee di
   fido utilizzabili e anticipi fatture).
2. **Entrate operative attese**:
   - fatture emesse a scadere (importo lordo IVA), rettificate per il ritardo
     medio storico del singolo cliente solo se documentato;
   - incassi ricorrenti certi (es. abbonamenti o canoni contrattuali);
   - promesse di pagamento confermate per iscritto su crediti scaduti (mai
     mettere in prima settimana crediti oltre 90 giorni senza conferma scritta).
3. **Uscite operative certe**:
   - fornitori in scadenza (bonifici, Ri.Ba. passive, SDD);
   - stipendi netti, contributi e ritenute F24 del giorno 16;
   - liquidazione IVA mensile o trimestrale, acconti imposte;
   - affitti, leasing, rate finanziamenti, utenze e premi assicurativi.
4. **Saldo finale settimana e margine di sicurezza**:
   - confronta il saldo finale con la soglia minima di cassa definita nelle
     policy del Brain;
   - evidenzia subito la prima settimana sotto soglia (o con uso del fido oltre
     l'80%) e proponi leve concrete: anticipo incassi prioritari, rientro da
     scaduti, rinegoziazione singole scadenze fornitori, utilizzo ordinato di
     linee autoliquidanti.

Distingui sempre tre livelli di affidabilità delle entrate: **certe** (incasso
automatico o Ri.Ba. in scadenza), **attese** (fatture emesse entro i termini) e
**stimate** (ordini da fatturare o pipeline commerciale).

## Analisi crediti scaduti (Aging) e concentrazione

1. Esegui prima `scripts/controlla_quadrature.py aging` (dalla skill
   `analisi-esportazioni-erp`) per ottenere le fasce esatte:
   - a scadere;
   - scaduto `1-30` giorni;
   - scaduto `31-60` giorni;
   - scaduto `61-90` giorni;
   - scaduto `oltre 90` giorni.
2. Calcola sempre:
   - **DSO effettivo** (giorni medi di incasso) con formula esplicita;
   - **indice di concentrazione**: quota percentuale dei primi 5 clienti sul
     totale crediti e sullo scaduto (allarme se un solo cliente pesa oltre il
     20% dello scaduto o supera il fido interno);
   - elenco delle partite contestate o bloccate da reclami/note di credito in
     attesa, tenendole separate dallo scaduto esigibile.

## Bozze di sollecito (solo approvate)

Non inviare mai email o messaggi di sollecito senza un sì esplicito della
persona responsabile. Prepara bozze pronte (usando eventuali modelli in
`controllo/modelli/`) con:

- ragione sociale, riferimento esatto di fattura (numero, data, scadenza,
  importo residuo) e coordinate IBAN aziendali verificate nel Brain;
- tono progressivo adatto al ritardo e al rapporto commerciale:
  - `1-15 giorni`: promemoria cortese di verifica amministrativa;
  - `16-30 giorni`: richiesta cortese ma ferma di data certa di pagamento e
    copia contabile;
  - `31-60 giorni`: sollecito formale con avviso di possibile sospensione di
    nuove forniture, previo via libera commerciale;
  - `oltre 60 giorni`: proposta di messa in mora via PEC o passaggio al legale
    da decidere con la direzione.

Registra ogni esito o promessa di pagamento con data e importo in
`controllo/registro-crediti.md` per verificare la settimana successiva se il
bonifico è entrato davvero. Se osservi cause ricorrenti di ritardo incassi o
mancati aggiornamenti dei saldi bancari, annotale in silenzio con data ed
episodio in `controllo/miglioramenti-osservati.md` per la revisione mensile.
