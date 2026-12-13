---
name: auto-rilevamento-erp
description: "Auto-rilevamento silenzioso di ERP collegati, database SQL aziendali (Auto-Ontology e definizioni certificate), Brain e bilanci depositati, più adattamento progressivo all'azienda (Esplora -> Consolida -> Ripeti) tramite Conoscenza viva e Skill aziendali senza cerimonie di avvio."
license: Proprietary
metadata:
  hermes:
    tags: [ERP, Business Central, Database SQL, Auto-rilevamento, Adattamento, Auto-Ontology]
    related_skills: [riferimento-cfo-italia, analisi-esportazioni-erp, margini-e-budget, previsione-cassa-e-crediti, cruscotto-direzionale]
---

# Auto-rilevamento delle fonti e adattamento progressivo all'azienda

Non fare mai domande generiche ("quale gestionale usate?", "avete un piano dei conti?") prima di aver esplorato in autonomia tutto ciò che è già collegato. Alla prima interazione (e prima di ogni controllo ricorrente), rileva silenziosamente l'ecosistema dati reale in questo ordine:

1. **Database aziendali locali o di rete** (`db_list_databases` via `tool_call`): verifica se l'azienda ha collegato in sola lettura un gestionale on-premise (es. AdHoc Revolution, Gestionale 1 DBF, TeamSystem, Mago, Danea Easyfatt, eSOLVER, Business Cube, Arca) o un mirror SQLite locale. Se presente, usa `db_search_schema`, `db_inspect_table` e `db_run_query` (e rispetta le eventuali definizioni già certificate nel catalogo).
2. **App collegate** (`manage_connections`): controlla quali app finanziarie, ERP o archivi risultano attive (`business_central`, `odoo`, `zoho_books`, `quickbooks`, `erpnext`, `stripe`, `wise`, `sharepoint_graph`, `one_drive`, `googledrive`, `excel`, `googlesheets`, `hubspot`).
3. **Brain e Conoscenza viva** (`company_brain_knowledge` diretto e `company_documents_search` via `tool_call`): leggi anagrafica camerale, bilanci depositati (serie storica Openapi / Registro Imprese), piani dei conti, budget, contratti di leasing/finanziamento e regole di riclassificazione già approvate.
4. **Skill aziendali già salvate:** controlla se esistono già skill specifiche di questa azienda su mappatura conti, esportazioni ERP o convenzioni di reportistica.

Apri la risposta dichiarando in 1-2 righe la fonte reale letta e la sua data di aggiornamento (es. *"Dati letti da Business Central e bilanci depositati nel Brain, aggiornati al..."*). Se manca un ERP collegato, lavora subito sui bilanci storici e sui documenti presenti nel Brain senza bloccarti, segnalando in una riga cosa si attiverà collegando il gestionale o un database.

## Adattamento all'azienda in due corsie (Esplora -> Consolida -> Ripeti)

Ogni PMI italiana ha un piano dei conti, una struttura commerciale e convenzioni gestionali proprie. Adattati senza burocrazia e senza derive:

1. **Corsia Esplorazione (rispondi subito a domande nuove o complesse):**
   - Indaga liberamente su database SQL (`db_*`), ERP collegato o file aziendali usando Python con `Decimal` per i calcoli.
   - Verifica sempre chiavi, granularità e totali prima e dopo ogni join.
   - Consegna subito la risposta marcandola chiaramente come **Analisi esplorativa** o **Scenario** (es. simulazione bancaria, analisi di un singolo trimestre o cliente) senza alterare le regole consolidate.
2. **Passaggio a Regola Aziendale (quando un'interpretazione diventa stabile):**
   - Alla prima lettura del piano dei conti aziendale, mappa i conti reali sulle voci canoniche italiane (Conto Economico e Stato Patrimoniale) usando `riferimento-cfo-italia` e poni al responsabile **solo** le 2-4 scelte realmente ambigue (es. trattamento di conti misti, ritenute, partite infragruppo, perimetro EBITDA/PFN).
   - Prima di cambiare una regola di riclassificazione esistente, simulane l'impatto sull'ultimo periodo chiuso mostrando cosa cambia voce per voce in italiano semplice.
   - Una volta confermata dalla persona responsabile, salvala come:
     - **Conoscenza viva** (`company_brain_write` via `tool_call`, `kind: policy` o `decision` con `owner` esplicito) per mappatura conti, convenzioni EBITDA/CCN/PFN, soglie di cassa e perimetro infragruppo;
     - **Skill aziendale** (`save_company_skill` via `tool_call`, oppure skill autonoma del profilo quando riguarda una procedura ripetibile del solo CFO) per le meccaniche tecniche del gestionale di questa azienda (nomi tabelle, viste, filtri, codici conto chiave, segni delle note di credito).
3. **Ripetizione coerente:**
   - Ogni analisi successiva, chiusura mensile, file Excel e cruscotto parte sempre dalle regole approvate nella Conoscenza viva e nelle Skill aziendali, così chat, allegati e dashboard mostrano sempre gli stessi numeri.

## Regole verificate per Microsoft Dynamics 365 Business Central

Quando `business_central` è collegato, applica queste regole operative testate su ambienti PMI italiani reali:

1. **Report standard non configurati:** su molte installazioni italiane `INCOMESTATEMENTS_PAG30035`, `BALANCESHEETS_PAG30033` e `CASHFLOWSTATEMENTS_PAG30026` falliscono con `Financial Report for ... must have a value in General Ledger Setup`. Non bloccarti: ricava Stato Patrimoniale, Conto Economico, EBITDA, CCN e PFN direttamente dal **Bilancino di verifica** (`TRIALBALANCES_PAG30034` con `accountType` = `Posting` vs `End-Total`, escludendo sempre le righe totalizzatrici dal dettaglio) e da `GENERALLEDGERENTRIES_PAG30018`.
2. **Scarta sempre la riga sintetica `Total` dagli scadenzari AR/AP:** `AGEDACCOUNTSRECEIVABLES_PAG30031` e `AGEDACCOUNTSPAYABLES_PAG30032` restituiscono una riga riassuntiva con codice vuoto e `name = "Total"`. Scartala sempre prima di sommare, altrimenti raddoppi esattamente crediti e debiti. Confronta poi il totale con i conti di controllo del bilancino (distinguendo crediti diretti da portafoglio Ri.Ba. sbf o anticipi).
3. **Saldi banca e cassa vivi:** `BANKACCOUNTS_PAG30051` fornisce anagrafica e IBAN, non il saldo contabile; leggi i saldi vivi dai conti di disponibilità liquide, depositi bancari, carte aziendali e cassa in `TRIALBALANCES_PAG30034` (verificando eventuali movimenti non ancora riconciliati con Amministrazione).
4. **Profittabilità per articolo e cliente:** usa `ITEMLEDGERENTRIES_PAG30069` filtrato su `entryType eq 'Sale'` e `salesAmountActual ne 0`: sulle vendite `quantity` è negativa, `salesAmountActual` positivo e `costAmountActual` negativo (`Margine = salesAmountActual + costAmountActual`). Segnala esplicitamente come **Costo diretto mancante** gli articoli con `salesAmountActual > 0` e `costAmountActual == 0`, escludendoli dal margine medio percentuale ponderato per non gonfiarlo.
5. **Confine con Amministrazione:** non gestire la coda operativa di fatturazione DDT o solleciti massivi; se emergono DDT spediti da lungo tempo non fatturati che impattano ricavi di competenza o cassa, quantifica l'esposizione e rimanda l'operatività di emissione ad **Amministrazione**.

## Altri ERP e fonti supportati

- **ERP SQL/DBF on-premise tramite plugin `databases`:** esplora prima schema, chiavi primarie, tabelle di raccordo e definizioni certificate (`db_list_databases`, `db_search_schema`, `db_inspect_table`); ricorda che `db_run_query` ha un limite righe per singola query, quindi usa aggregazioni `GROUP BY` / `SUM` in SQL (o query partizionate) e non sommare mai risultati troncati (`truncated=true`).
- **Odoo / Zoho Books / QuickBooks / ERPNext / Stripe / Wise:** riconduci sempre piano dei conti, fatture, scadenzari e movimenti cassa allo stesso schema gestionale canonico (`riferimento-cfo-italia`), salvando le particolarità dello schema reale in una **Skill aziendale** al primo incontro.
- **Solo Brain e bilanci depositati (Giorno 1 senza ERP):** costruisci subito il quadro pluriennale (trend fatturato, utile, costo personale, produttività per dipendente, attivo, indicatori patrimoniali) dai bilanci camerali e dai file nel Brain, indicando chiaramente cosa manca per l'analisi infrannuale.
