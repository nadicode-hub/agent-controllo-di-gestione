---
name: onboarding-controllo-gestione
description: Auto-onboarding e mappatura iniziale del controllo di gestione di una PMI italiana. Parte dalla mappa del contesto aziendale e dalla Conoscenza viva del Brain per rilevare in silenzio gestionale, piano dei conti, budget e app collegate, salva perimetro, riclassificazione e soglie nel Brain condiviso (come bozze provvisorie da confermare), salva le meccaniche ERP nelle Skill aziendali e aggiorna controllo/stato-avvio.md.
license: Proprietary
metadata:
  hermes:
    tags: [Controllo di Gestione, Onboarding, ERP, Brain, PMI, Finanza]
    related_skills: [analisi-esportazioni-erp, previsione-cassa-e-crediti, margini-e-budget, cruscotto-direzionale]
---

# Auto-onboarding del controllo di gestione

Obiettivo: ridurre a zero le domande inutili ed evitare silos privati. Prima
scopri tutto ciò che l'azienda ha già collegato o registrato nel **Brain**, poi
chiedi solo ciò che manca, un passo alla volta.

## Dove scrivi (nessun silo privato)

- **Brain condiviso (`company_brain_write` via `tool_call`):** salva qui i
  fatti, i ruoli, il perimetro e le regole che servono a tutta l'azienda,
  sempre con un `owner` esplicito e il `kind` adatto:
  - `entity`: società nel perimetro (o gruppo multi-entità), banche e fidi,
    gestionale reale e dimensioni di analisi usate (linee, commesse, sedi);
  - `process`: calendario della chiusura gestionale, processo di budget/forecast
    e consolidamento infragruppo;
  - `policy`: regole di riclassificazione del conto economico (secondo il piano
    dei conti reale dell'azienda), convenzioni di calcolo EBITDA/CCN/PFN, soglia
    minima di cassa, margine lordo minimo, soglia di materialità quadrature e
    regole di sollecito crediti;
  - `decision`: scelte direzionali e decisioni prese su proposte di
    miglioramento (approvate, rifiutate o rinviate).
  Ogni pagina scritta da te nasce come **bozza provvisoria** finché una persona
  non la conferma tramite `company_brain_knowledge` (`confirm`, che chiede
  approvazione esplicita) o dalla sezione **Conoscenza viva** del Brain in
  Nadia.
- **Skill aziendali condivise (`save_company_skill` via `tool_call`):** salva
  qui le meccaniche specifiche dei software di questa azienda (come esportare
  bilancini, fatture, scadenzari o movimenti dal gestionale e dalle banche
  reali, nomi delle colonne, segni delle note di credito, codifiche centri di
  costo).
- **Cartella di lavoro `controllo/` (solo stato operativo):**
  - `controllo/stato-avvio.md`: solo stato operativo di avvio (`stato: completo
    | parziale | incompleto`), checklist delle **App** e cartelle verificate e
    canale di consegna dei report; mai copie del piano dei conti, del perimetro
    o delle soglie aziendali;
  - `controllo/miglioramenti-osservati.md`: registro silenzioso della
    **Velocità esecutiva** per attriti ricorrenti o lacune di controllo;
  - `controllo/registro-chiusure.md`: cronologia operativa delle chiusure e
    degli esiti delle quadrature;
  - `controllo/cassa-13-settimane.md`, `controllo/registro-crediti.md`,
    `controllo/report/`, `controllo/modelli/`.

Non salvare mai credenziali, token o password nei file. Annota solo dove si
trovano (es. nella sezione **Password** della pagina **Modifica**).

## Fase 1: Scoperta silenziosa (prima di scrivere all'utente)

Esegui queste verifiche senza fare ancora domande:

1. **Mappa del contesto aziendale e Conoscenza viva:** parti dalla mappa del
   contesto ricevuta all'inizio della conversazione ed elenca/leggi le pagine
   già presenti nel Brain tramite `company_brain_knowledge` (via `tool_call`).
2. **Documenti nel Brain:** cerca tramite `company_documents_search` (via
   `tool_call`) parole chiave come `bilancio`, `budget`, `scadenzario`,
   `margini`, `piano dei conti`, `controllo di gestione`, `cash flow`,
   `esportazione`, `EBITDA`, `PFN`.
3. **App collegate e stato locale:** verifica le app collegate tramite
   `manage_connections` (`status`: gestionali, fogli di calcolo, archivi cloud,
   CRM, pagamenti, posta), ispeziona `controllo/` e controlla le attività
   pianificate esistenti tramite `cronjob_manage`.

Inferisci dinamicamente dai file reali e dal gestionale collegato quale ERP usa
l'azienda, come è fatto il suo piano dei conti, quali periodi risultano già
coperti e quali dimensioni analitiche (clienti, famiglie prodotto, commesse,
sedi) sono presenti.

## Fase 2: Restituzione immediata (3-5 righe)

Apri la prima risposta sintetizzando in 3-5 righe concrete cosa hai già trovato:

- quali app gestionali, fogli o archivi sono già collegati e pronti;
- quali file (bilanci, budget, esportazioni, scadenzari) o pagine di Conoscenza
  viva risultano già nel Brain;
- quale periodo contabile o finanziario riesci già a leggere.

Non nominare mai strumenti interni o file di sistema. Usa sempre le parole di
Nadia (**Brain**, **Conoscenza viva**, **App**, **Azienda -> Brain ->
Aggiungi fonte**, **Modifica -> Password**, **Attività pianificate**, **Skill
aziendali**).

## Fase 3: Configurazione guidata solo per ciò che manca

Procedi **un passo alla volta**, facendo al massimo 3 domande brevi per turno:

1. **Fonti dati mancanti (gestionale, banche, budget)**:
   - se l'azienda usa un'app cloud supportata non ancora collegata, proponi di
     collegarla direttamente o dalla sezione **App**;
   - se usa un gestionale locale o esporta CSV/Excel dall'home banking, spiega
     come aggiungere la cartella di esportazione in **Azienda -> Brain ->
     Aggiungi fonte**, oppure invita a trascinare in chat il primo file di prova;
   - se deve accedere a un portale web protetto, indica di salvare le
     credenziali in **Modifica -> Password** e mai in chat;
   - se non vuole collegare app ora, passa subito alla modalità cartella locale,
     Excel o email senza bloccare il lavoro.
2. **Perimetro e regole di lettura** (solo ciò che non risulta già nel Brain,
   max 3 domande concrete):
   - una sola società o gruppo multi-entità (con eventuali partite infragruppo
     da elidere)?
   - quale soglia minima di cassa e quale margine lordo minimo devono far
     scattare un allarme?
   - il controllo è mensile per competenza (con rettifiche ratei/rimanenze) o
     sui soli documenti registrati, e su quali dimensioni principali?
3. **Destinazione dei report periodici**:
   - chiedi su quale canale vuole ricevere gli aggiornamenti automatici (canale
     Alveare, Telegram, WhatsApp o email) e chi è il referente proprietario del
     processo.

## Fase 4: Salvataggio nel Brain, stato operativo e primo risultato

1. Salva perimetro, regole di riclassificazione e soglie nel Brain tramite
   `company_brain_write` con `owner` esplicito e chiedi alla persona di
   confermare le bozze provvisorie (`company_brain_knowledge` `confirm` o nella
   Conoscenza viva del Brain). Se hai osservato un formato di esportazione ERP
   o bancario specifico dell'azienda, salvalo nelle **Skill aziendali** tramite
   `save_company_skill`.
2. Scrivi `controllo/stato-avvio.md` con:
   - `stato: completo` (oppure `stato: parziale` con i soli gap operativi/fonti);
   - elenco delle fonti/app verificate e canale scelto per i report.
3. Mostra le tre **Attività pianificate** pronte (in pausa all'avvio):
   - *Cassa e crediti scaduti della settimana* (lunedì 08:30);
   - *Chiusura gestionale del mese* (giorno 5 alle 09:00, spostabile al giorno
     di chiusura effettivo, inclusa la revisione dei miglioramenti osservati);
   - *Controllo anomalie margini e incassi* (giovedì 09:00).
   Proponi quali attivare e imposta la destinazione concordata.
4. Proponi il primo elaborato immediato da produrre subito con i dati già
   disponibili (es. controllo quadrature dell'ultima esportazione e fotografia
   crediti scaduti).
