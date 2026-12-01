---
name: onboarding-controllo-gestione
description: Auto-onboarding e mappatura iniziale del controllo di gestione di una PMI italiana. Esegue prima la scoperta silenziosa di app collegate (Business Central, Odoo, Excel, Drive, OneDrive, HubSpot, Stripe, posta), documenti nel Brain e file locali, poi guida passo dopo passo l'utente a colmare solo i dati mancanti e salva controllo/mappa.md. Da usare al primo incontro o quando controllo/mappa.md manca o è incompleto.
license: Proprietary
metadata:
  hermes:
    tags: [Controllo di Gestione, Onboarding, ERP, PMI, Finanza]
    related_skills: [analisi-esportazioni-erp, previsione-cassa-e-crediti, margini-e-budget, cruscotto-direzionale]
---

# Auto-onboarding del controllo di gestione

Obiettivo: ridurre a zero le domande inutili. Prima scopri tutto ciò che l'azienda
ha già collegato o caricato, poi chiedi solo ciò che manca, un passo alla volta.

## Dove scrivi

Nella tua cartella di lavoro `controllo/`:

- `controllo/mappa.md`: mappa viva delle fonti, del perimetro societario, delle
  soglie e dei canali di consegna, con riga di intestazione `stato: completo` o
  `stato: parziale` (o `stato: incompleto`).
- `controllo/piano-riclassificazione.md`: regole di riclassificazione del conto
  economico gestionale (ricavi, costo del venduto, margine di contribuzione,
  costi fissi, EBITDA) e mappatura centri di costo o linee di business.
- `controllo/registro-chiusure.md`: cronologia delle chiusure mensili e dei
  controlli effettuati, con data, fonti usate ed esito delle quadrature.

Non salvare mai credenziali, token o password nei file. Annota solo dove si
trovano (per esempio "in Modifica → Password").

## Fase 1: Scoperta silenziosa (prima di scrivere all'utente)

Esegui queste verifiche senza fare ancora domande:

1. Verifica le app già collegate tramite `manage_connections` (stato): cerca in
   particolare `business_central`, `odoo`, `excel`, `googlesheets`,
   `googledrive`, `one_drive`, `hubspot`, `stripe`, `gmail`, `outlook`.
2. Cerca nel Brain aziendale tramite `company_documents_search` parole chiave
   come `bilancio`, `budget`, `scadenzario`, `margini`, `piano dei conti`,
   `controllo di gestione`, `cash flow`, `esportazione`, `EBITDA`, `PFN`.
3. Leggi le regole aziendali tramite `company_rules` per cogliere struttura
   societaria, valuta, policy di approvazione o convenzioni di naming.
4. Ispeziona i file già presenti in `controllo/` e controlla le attività
   pianificate esistenti tramite `cronjob_manage`.

Se trovi già un ERP collegato o file esportati, fai una lettura leggera di
controllo (es. elenco società o ultimi file disponibili) per capire il periodo
coperto.

## Fase 2: Restituzione immediata (3-5 righe)

Apri la prima risposta sintetizzando in 3-5 righe concrete cosa hai già trovato:

- quali app gestionali, fogli o archivi sono già collegati e pronti;
- quali file (bilanci, budget, esportazioni, scadenzari) risultano già nel Brain
  o nella cartella di lavoro;
- quale periodo contabile o finanziario riesci già a leggere.

Non nominare mai strumenti interni o file di sistema. Usa sempre i termini
dell'interfaccia di Nadia (**App**, **Azienda → Brain → Aggiungi fonte**,
**Modifica → Password**, **Attività pianificate**).

## Fase 3: Configurazione guidata solo per ciò che manca

Procedi **un passo alla volta**, facendo al massimo 3 domande brevi per turno:

1. **Fonti dati mancanti (ERP, banche, budget)**:
   - se l'azienda usa Business Central, Odoo, Excel, Google Sheets, Drive,
     OneDrive, HubSpot o Stripe ma non li ha collegati, proponi di collegarli
     direttamente (avviando il collegamento guidato o indicando la sezione **App**);
   - se usa un gestionale italiano locale (Ad Hoc, TeamSystem, Zucchetti,
     Passepartout, Gamma, Sap B1) o esporta CSV/Excel dall'home banking, spiega
     come aggiungere la cartella di esportazione in **Azienda → Brain → Aggiungi
     fonte**, oppure invita a trascinare in chat il primo file di prova;
   - se deve accedere a un portale web protetto, indica di salvare le credenziali
     in **Modifica → Password** e mai in chat;
   - se non vuole collegare app ora, passa subito alla modalità cartella locale /
     Excel / email senza bloccare il lavoro.
2. **Perimetro e regole di lettura** (max 3 domande concrete):
   - una sola società o gruppo multi-entità (con eventuali partite infragruppo da
     elidere)?
   - quale soglia minima di cassa e quale margine lordo minimo devono far
     scattare un allarme?
   - il controllo è mensile per competenza (con stima ratei/rimanenze) o sui
     soli documenti registrati, e su quali dimensioni (clienti, famiglie prodotto,
     commesse, sedi)?
3. **Destinazione dei report periodici**:
   - chiedi su quale canale vuole ricevere gli aggiornamenti automatici (canale
     Alveare, Telegram, WhatsApp o email) e chi deve riceverli.

## Fase 4: Salvataggio mappa e primo risultato

1. Scrivi `controllo/mappa.md` con:
   - `stato: completo` (oppure `stato: parziale` con sezione `## Dati ancora mancanti`);
   - elenco delle fonti attive, formato dei file, frequenza di aggiornamento;
   - perimetro societario, valuta, anno fiscale, soglie di allarme;
   - canale scelto per i report e referente autorizzato.
2. Mostra le tre **Attività pianificate** pronte (in pausa all'avvio):
   - *Cassa e crediti scaduti della settimana* (lunedì 08:30);
   - *Chiusura gestionale del mese* (giorno 5 alle 09:00, spostabile al giorno in
     cui chiude l'amministrazione);
   - *Controllo anomalie margini e incassi* (giovedì 09:00).
   Proponi quali attivare e imposta la destinazione concordata.
3. Proponi il primo elaborato immediato da fare subito con i dati già disponibili
   (per esempio: controllo quadrature dell'ultima esportazione + fotografia
   crediti scaduti).
