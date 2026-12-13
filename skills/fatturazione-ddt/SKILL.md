---
name: fatturazione-ddt
description: Controllo dei DDT emessi non ancora fatturati incrociati con le condizioni di fatturazione e pagamento in anagrafica cliente, preparazione di lotti di fatturazione pronti per l'approvazione e verifica di eventuali blocchi o permessi ERP.
license: Proprietary
metadata:
  hermes:
    tags: [DDT, Fatturazione, Ciclo Attivo, Business Central, Anagrafica]
    related_skills: [auto-rilevamento-erp, analisi-esportazioni-erp, previsione-cassa-e-crediti, cruscotto-direzionale]
---

# Fatturazione clienti da DDT emessi e condizioni in anagrafica

Trasformare rapidamente i DDT spediti in fatture corrette riduce il DSO e impedisce ritardi di cassa o dimenticanze di fine mese.

## Procedura operativa

1. **Estrai i DDT emessi nel periodo di interesse:**
   - Su Business Central leggi testate (`SALESSHIPMENTS_PAG30062`) e righe (`SALESSHIPMENTLINES_PAG30063`) e incrocia con i movimenti vendite gia fatturati (`ITEMLEDGERENTRIES_PAG30069` dove `salesAmountActual != 0`) e le fatture emesse (`SALESINVOICES_PAG30012`).
   - Su altri ERP o esportazioni CSV/Excel verifica lo stato `da fatturare` / `quantita spedita > quantita fatturata` eseguendo sempre la quadratura righe-testata.
2. **Incrocia le condizioni di fatturazione e pagamento in anagrafica:**
   - Recupera per ogni cliente `paymentTermsCode` / `paymentTermsId`, scadenza (`30GGFM`, `60GGFM`, `RI.BA.`, `EFFETTUATO`, `AVV-MP`), eventuale raggruppamento mensile vs fattura immediata, fido residuo e stato blocco cliente (`CUSTOMERS_PAG30009`, `PAYMENTTERMS_PAG30023`).
   - Valorizza l'imponibile stimato di ogni DDT aperto sommando `quantity * unitPrice * (1 - discountPercent / 100)` sulle righe spedite; se `unitPrice` e `0` o mancante, segnalalo esplicitamente come **Prezzo da verificare** (mai stimarlo).
3. **Classifica per priorita e prepara il lotto di approvazione:**
   - Evidenzia subito:
     - **DDT scaduti oltre 30 giorni dalla spedizione** non ancora fatturati;
     - **DDT con condizioni a vista / avviso merce pronta / pagamento anticipato** fatturabili immediatamente;
     - **DDT a fatturazione differita fine mese** pronti per il lotto di fine periodo;
     - **Anomalie**: righe con prezzo zero, condizioni pagamento mancanti in anagrafica o cliente con scaduto elevato/bloccato.
4. **Rispetta la regola di approvazione e i permessi ERP:**
   - Non emetti mai fatture definitive senza conferma esplicita della persona responsabile.
   - Se il connettore ERP e in **sola lettura** (es. Business Central MCP con soli strumenti `LIST_*`), prepara il prospetto completo del lotto pronto (in tabella o nel Cockpit Direzionale) e indica chiaramente alla direzione o al partner IT che per creare automaticamente le bozze fattura nel gestionale occorre abilitare la scrittura sul relativo endpoint (`salesInvoices`).
