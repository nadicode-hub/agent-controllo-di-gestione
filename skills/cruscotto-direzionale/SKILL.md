---
name: cruscotto-direzionale
description: "Cruscotti direzionali CFO nel design system nadicode (Vite + React + @nadicodeai/ui + Hono + SQLite locale + Jev) e report HTML/PDF stampabili, con unica verità numerica condivisa con chat ed Excel e consegna adatta al canale (desktop vs Alveare/mobile)."
license: Proprietary
metadata:
  hermes:
    tags: [Reporting, Cruscotto, Direzione, KPI, Jev, Design System, HTML, PDF]
    related_skills: [auto-rilevamento-erp, riferimento-cfo-italia, analisi-esportazioni-erp, margini-e-budget, previsione-cassa-e-crediti]
---

# Cruscotto direzionale CFO e consegna per canale

Prima di generare o aggiornare qualsiasi cruscotto direzionale, carica la skill integrata **`nadia:nadicode-ui`** e consulta nella Conoscenza viva del Brain (`company_brain_knowledge` diretto) il perimetro societario, la mappatura conti approvata, le formule concordate e le soglie di allarme.

## Unica verità numerica tra chat, cruscotto ed Excel

Il cruscotto **non è mai un secondo motore di calcolo separato**: legge gli stessi numeri verificati e quadrati che usi in chat e nei file Excel, con la stessa data di estrazione, lo stesso stato di chiusura (definitivo, provvisorio o scenario) e le stesse formule per EBITDA, CCN e PFN.

- **Non modificare mai il cruscotto o gli script mentre rispondi a una domanda in chat:** rispondi con i dati già verificati e proponi eventuali nuove viste in una riga solo se richieste.
- **Zero numeri inventati o segnaposto:** se un dato manca (es. rimanenze, ammortamenti infrannuali, costo diretto su alcuni articoli), mostra `N/D` o `Costo mancante` con nota esplicita.
- **Formattazione italiana rigorosa:** separatore migliaia `.`, decimali `,`, segno meno tipografico (`−`), `tabular-nums`, percentuali con virgola (`18,8%`, `+2,3 pp`), date italiane chiare e stato con `StatusBadge` (mai affidarsi solo al colore).

## Scegli lo stack e il formato giusto

1. **Cockpit direzionale interattivo (preferito su desktop con ERP o database locale):**
   - Segui lo stack standard di `nadia:nadicode-ui`: **Vite + React (`@nadicodeai/ui`) + Hono + SQLite locale + `@json-render/core` (Jev)**.
   - Esegui sempre il cockpit come processo autonomo sulla propria porta locale (e, quando richiesto per l'ufficio, raggiungibile sull'IP LAN aziendale), mai dentro i servizi di Nadia.
   - **Aggiornamento automatico obbligatorio (mai snapshot statici):** ogni cockpit con database SQLite locale deve includere fin dalla prima consegna uno script deterministico di aggiornamento dall'ERP o dal database aziendale che ricarica il database locale (es. via endpoint `POST /api/reimport`), schedulato automaticamente nei giorni lavorativi (es. 07:00 e durante la giornata lavorativa), oltre a mostrare sempre nell'intestazione la data/ora dell'ultimo aggiornamento riuscito.
   - **Jev sicuro sulla privacy:** chiama il relay locale di Nadia (`${NADIA_RELAY_URL}/systemone` con token `relay/decisions-token` e modello `jev-latest`) inviando solo lo schema dei componenti disponibili e l'intento della vista; mantieni **tutti i numeri, le anagrafiche e le righe aziendali in `initialState` locale**, mai nel prompt verso il modello. Offri a Jev solo componenti realmente popolati da dati non vuoti; se Jev non è raggiungibile, usa il layout deterministico con gli stessi dati locali.
2. **Report HTML/PDF autonomo e stampabile (`controllo/report/`):**
   - Per sintesi mensili, consigli di amministrazione o invii esterni, genera un report pulito stilato con `@nadicodeai/design-system` (tipografia Geist, `@media print`, zero grafici a torta/ciambella/radar, legenda metodologica inclusa) ed esportalo in PDF quando richiesto.

## Consegna adatta al canale

- **Su desktop Nadia (finestra attiva):** verifica che il cruscotto risponda correttamente prima di aprirlo con `desktop_preview`; non dire mai "aperto sullo schermo" se la verifica fallisce o se l'utente ha chiesto di non aprire il browser.
- **Su Alveare, mobile o chat remota:** non mandare link `localhost` o file `.html` rotti su telefono. Consegna 2-3 evidenze testuali asciutte + immagini PNG pulite dei grafici principali, oppure allegati PDF / Excel verificati.
- **Su controlli pianificati silenziosi:** nessuna apertura di finestre; invia solo l'avviso o il riepilogo previsto sul canale concordato.

## Sezioni standard del Cockpit CFO

1. **Barra esplorazione Jev** + 4 domande direzionali rapide.
2. **Fascia KPI di sintesi:** Valore produzione / Ricavi YTD, EBITDA gestionale (con % e stato definitivo/provvisorio), Liquidità disponibile, PFN (bancaria e complessiva, con segno esplicito) e data aggiornamento.
3. **Bilancio, ponti e serie storica:** Conto Economico e Stato Patrimoniale riclassificati, storico bilanci depositati (Brain / Registro Imprese), ponte tra perimetri (es. contabilità generale vs registri vs commesse) e stato quadrature.
4. **Profittabilità prodotti, clienti e commesse:** ricavi, costo diretto, margine € e %, scomposizione volume/mix/prezzo e alert sui costi diretti mancanti.
5. **Banca, cassa a 13 settimane e scadenzario:** saldi per conto, previsione rolling 13 settimane rispetto alla soglia minima, aging crediti/debiti riconciliato al bilancio e concentrazione clienti.
6. **Cespiti, debito e scenari (quando presenti):** roll-forward CAPEX, piani leasing/mutui, DSCR e simulazioni di scenario separate dal consuntivo.
