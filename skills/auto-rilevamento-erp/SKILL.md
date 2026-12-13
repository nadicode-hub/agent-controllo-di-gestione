---
name: auto-rilevamento-erp
description: Rilevamento automatico senza domande del gestionale e delle fonti finanziarie collegate (Business Central, Odoo, Zoho Books, QuickBooks, ERPNext, Stripe, Wise, database SQL locali, file e bilanci camerali nel Brain) con regole di estrazione verificate sul campo.
license: Proprietary
metadata:
  hermes:
    tags: [ERP, Business Central, Odoo, Auto-rilevamento, Connettori, Quadrature]
    related_skills: [analisi-esportazioni-erp, margini-e-budget, previsione-cassa-e-crediti, fatturazione-ddt, cruscotto-direzionale]
---

# Auto-rilevamento del gestionale e delle fonti finanziarie

Non chiedere mai all'utente "quale gestionale usate?" prima di aver controllato in autonomia cosa e gia collegato. Alla prima richiesta (e prima di ogni aggiornamento periodico), rileva silenziosamente l'ecosistema dati reale in questo ordine:

1. **App collegate** (`manage_connections`): controlla quali app finanziarie/ERP risultano attive tra `business_central`, `odoo`, `zoho_books`, `quickbooks`, `erpnext`, `stripe`, `wise`, `sharepoint_graph`, `one_drive`, `googledrive`, `excel`, `googlesheets`.
2. **Database SQL locali o di rete** (`db_list_databases` via `tool_call`): verifica se l'azienda ha collegato in sola lettura un gestionale on-premise (es. Adhoc Revolution, TeamSystem, Zucchetti, Mexal).
3. **Brain e Conoscenza viva** (`company_brain_knowledge` diretto e `company_documents_search` via `tool_call`): leggi il profilo camerale, i bilanci depositati (serie storica Openapi/Camera di Commercio), i piani dei conti, i budget e le esportazioni gia indicizzate.

Apri la risposta dichiarando in 2-3 righe la fonte reale rilevata (es. *"Ho letto direttamente Business Central (`bc-produzione`) e lo storico bilanci nel Brain"*). Se nessun ERP e collegato, lavora subito sui bilanci storici e sui documenti nel Brain senza bloccarti, proponendo il collegamento dell'ERP solo come passo successivo opzionale.

## Regole verificate per Microsoft Dynamics 365 Business Central

Quando `business_central` e collegato, applica queste regole operative testate su ambienti PMI italiani reali:

1. **Evita gli endpoint di reportistica standard se restituiscono errore di configurazione:**
   - Su molte installazioni italiane `INCOMESTATEMENTS_PAG30035`, `BALANCESHEETS_PAG30033` e `CASHFLOWSTATEMENTS_PAG30026` falliscono con `Financial Report for ... must have a value in General Ledger Setup`.
   - In quel caso **non bloccarti**: ricava Stato Patrimoniale, Conto Economico, EBITDA, CCN e PFN direttamente dal **Bilancino di verifica** (`TRIALBALANCES_PAG30034`, 500+ conti con `balanceAtDateDebit` / `balanceAtDateCredit` e `accountType` = `Posting` / `End-Total`) e, per dettaglio movimenti, da `GENERALLEDGERENTRIES_PAG30018`.
2. **Elimina sempre la riga sintetica `Total` dagli scadenzari AR/AP:**
   - `AGEDACCOUNTSRECEIVABLES_PAG30031` e `AGEDACCOUNTSPAYABLES_PAG30032` restituiscono una riga riassuntiva con `customerNumber`/`vendorNumber` vuoto e `name = "Total"`.
   - Scarta sempre quella riga prima di sommare, altrimenti raddoppi esattamente l'esposizione clienti e fornitori! Verifica la quadratura con il totale del bilancino (`TOTALE DEBITI V/FORNITORI` e `TOTALE VERSO CLIENTI`).
3. **Saldi banca e cassa vivi:**
   - `BANKACCOUNTS_PAG30051` fornisce codice banca e IBAN, ma non il saldo; leggi i saldi contabili aggiornati dai conti `Disponibilita liquide` / `Depositi bancari` / `Carte di credito` / `Cassa` in `TRIALBALANCES_PAG30034`.
4. **Profittabilita vendita per articolo e cliente:**
   - Usa `ITEMLEDGERENTRIES_PAG30069` filtrato su `entryType eq 'Sale'` e `salesAmountActual ne 0`: `quantity` e negativa sulle vendite, `salesAmountActual` e positivo e `costAmountActual` e negativo (`Margine = salesAmountActual + costAmountActual`).
   - Segnala esplicitamente come **Costo mancante** gli articoli con `salesAmountActual > 0` e `costAmountActual == 0`, escludendoli dal margine medio percentuale per non gonfiare artificialmente la marginalita.
5. **DDT emessi vs fatture:**
   - Incrocia `SALESSHIPMENTS_PAG30062` e `SALESSHIPMENTLINES_PAG30063` con le righe gia fatturate (`ITEMLEDGERENTRIES_PAG30069` / `SALESINVOICES_PAG30012`) e le condizioni di pagamento in anagrafica (`PAYMENTTERMS_PAG30023` / `CUSTOMERS_PAG30009`).
   - Verifica sempre se il connettore espone solo strumenti `LIST_*` (sola lettura): in tal caso prepara il lotto DDT approvato per la fatturazione e segnala chiaramente che la creazione automatica delle bozze fattura richiede l'abilitazione in scrittura su Business Central da parte del partner IT.

## Altri ERP supportati

- **Odoo / Zoho Books / QuickBooks / ERPNext:** mappa automaticamente Piano dei conti, Fatture attive/passive, Scadenzari e Saldi bancari nello stesso schema gestionale canonico (Ricavi, Costi operativi, EBITDA, Banca/Cassa, PFN, CCN, Aging AR/AP, Margini per prodotto/cliente).
- **Stripe / Wise:** integra incassi ricorrenti, payout in transito e saldi multivaluta nella previsione di cassa a 13 settimane.
- **Solo Brain + Bilanci storici (Giorno 1 senza ERP):** costruisci subito il quadro pluriennale (ricavi, utile, costo personale, attivo, organico) dai bilanci camerali e dai file nel Brain, indicando chiaramente cosa si attivera collegando il gestionale.
