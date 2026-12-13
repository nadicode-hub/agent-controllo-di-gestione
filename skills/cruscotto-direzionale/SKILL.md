---
name: cruscotto-direzionale
description: Generazione di cruscotti direzionali interattivi (Vite + React + @nadicodeai/ui + Hono + Jev) o HTML autonomi con il design system nadicode, coerenti con perimetro, formule e soglie della Conoscenza viva del Brain, formattazione italiana e zero numeri inventati.
license: Proprietary
metadata:
  hermes:
    tags: [Reporting, HTML, Cruscotto, Direzione, KPI, Jev, Design System]
    related_skills: [auto-rilevamento-erp, analisi-esportazioni-erp, margini-e-budget, previsione-cassa-e-crediti, fatturazione-ddt]
---

# Cruscotto direzionale (Cockpit interattivo Jev e report HTML)

Prima di generare o aggiornare qualsiasi cruscotto direzionale, carica la skill integrata **`nadia:nadicode-ui`** e consulta nella Conoscenza viva del Brain (`company_brain_knowledge` via `tool_call`) perimetro societario, formule approvate e soglie di allarme.

## Scegli il formato giusto

1. **Cockpit interattivo persistente (preferito per direzione con ERP collegato):**
   - Usa lo stack standard descritto in `nadia:nadicode-ui`: **Vite + React (`@nadicodeai/ui`) + Hono + SQLite locale + `@json-render/core` (Jev)**.
   - Sincronizza le tabelle ERP in un database locale SQLite in modo che filtri, ricerche per articolo, tabelle DDT e composizioni Jev rispondano in pochi millisecondi.
   - Per la barra interattiva **Jev**, chiama il relay locale di Nadia (`${NADIA_RELAY_URL}/systemone` con il token dedicato `relay/decisions-token` nella cartella radice di Nadia e modello `jev-latest`), mantenendo tutti gli importi e le anagrafiche in `initialState` (solo la domanda e le descrizioni dei grafici vengono inviate a Jev) e offrendo a Jev soltanto i grafici realmente supportati da dati non vuoti.
   - Esegui sempre il cockpit come processo autonomo sulla propria porta locale, mai dentro i servizi di Nadia.
2. **Report HTML autonomo e stampabile (`controllo/report/`):**
   - Per sintesi mensili da archiviare o esportare in PDF, genera un singolo file `.html` stilato con `@nadicodeai/design-system` (tipografia Geist con `tabular-nums`, `StatusBadge` con forma per tono, zero grafici a torta/ciambella/radar, `@media print` pulito).

## Regole non negoziabili sui dati

1. **Zero numeri inventati o segnaposto**: ogni cella contiene solo dati verificati dalle fonti controllate. Se un dato manca (es. rimanenze finali, ammortamenti infrannuali o costo diretto su alcuni articoli), mostra `N/D` o `Costo mancante` con nota esplicita.
2. **Formattazione italiana coerente**:
   - importi con separatore delle migliaia e segno meno tipografico (`1.250,00 €`, `−45.200,00 €`);
   - percentuali con virgola (`18,8%`, `+2,3 pp`);
   - date chiare (`13/12/2026` o `Dicembre 2026`).
3. **Tracciabilita obbligatoria**: periodo esatto, data di estrazione, gestionale/fonti usate, esito delle quadrature (es. Bilancino vs Scadenzario) e formule adottate per EBITDA, CCN e PFN.

## Sezioni standard del Cockpit CFO

1. **Esploratore istantaneo Jev** + 4 domande rapide direzionali.
2. **Fascia KPI di sintesi**: Valore produzione YTD, EBITDA gestionale provvisorio (con margine %), Liquidita disponibile, PFN (cassa netta / debito netto).
3. **Bilancio e andamento**: fatturato e margine mensile, storico bilanci depositati (Openapi / Brain), bilancino di verifica per sezione e note metodologiche.
4. **Profittabilita prodotti e clienti**: ricavi, costo diretto, margine € e % per articolo e per cliente con filtro istantaneo e alert costi mancanti.
5. **Banca, cassa e scadenzario**: saldi per conto corrente (con IBAN), previsione cassa rolling a 13 settimane vs soglia minima, scadenzario crediti clienti e debiti fornitori.
6. **Coda fatturazione DDT**: DDT emessi non ancora fatturati con condizioni di pagamento in anagrafica e selezione di approvazione lotto.
