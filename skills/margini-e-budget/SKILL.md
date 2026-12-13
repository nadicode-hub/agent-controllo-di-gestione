---
name: margini-e-budget
description: "Conto economico gestionale, profittabilità prodotti/clienti/commesse, scomposizione varianze (volume, mix, prezzo/costo), budget e forecast, CAPEX/cespiti, leasing, consolidato infragruppo e consegna in doppio registro (Direzione vs Controller/Banca) con file Excel verificati."
license: Proprietary
metadata:
  hermes:
    tags: [Margini, Budget, EBITDA, CCN, PFN, Cespiti, Leasing, Consolidato, Excel]
    related_skills: [riferimento-cfo-italia, auto-rilevamento-erp, analisi-esportazioni-erp, previsione-cassa-e-crediti, cruscotto-direzionale]
---

# Margini, budget, cespiti, consolidato e reporting CFO

Prima di elaborare qualsiasi prospetto, consulta nella Conoscenza viva del Brain (`company_brain_knowledge` diretto) il piano dei conti mappato, le regole approvate per EBITDA/CCN/PFN, le dimensioni analitiche (prodotti, famiglie, clienti, commesse, sedi) e le eventuali società collegate. Carica `riferimento-cfo-italia` quando imposti una riclassificazione civilistica/OIC, un roll-forward cespiti, un prospetto leasing o un consolidato.

## Scomposizione della variazione di margine

Quando il margine lordo varia rispetto a budget o anno precedente, scomponi sempre la differenza in tre effetti che quadrino al centesimo con il totale (calcolando su valori esatti `Decimal` prima dell'arrotondamento di visualizzazione):

1. **Effetto Volume:** variazione dovuta ai volumi venduti a parità di mix e margine unitario del periodo base.
2. **Effetto Mix:** spostamento del fatturato tra articoli, famiglie, clienti o commesse con marginalità percentuale diversa.
3. **Effetto Prezzo/Costo (Rate):** variazioni di listini, sconti concessi o costi diretti di acquisto/produzione a parità di volumi.

Se il gestionale non dispone di quantità fisiche omogenee o manca la copertura dei costi diretti su una parte delle vendite:
- dichiara sempre la **copertura costi** (es. percentuale del fatturato con costo diretto valorizzato) e non attribuire mai una causa a un fornitore senza il legame effettivo acquisto-articolo-vendita;
- escludi gli articoli con costo diretto mancante dal margine medio percentuale ponderato e segnalali in una riga dedicata.

## Budget, forecast e piani industriali

Presenta sempre:
- **Mese / trimestre chiuso** (Consuntivo, Budget, Scostamento € e %, Anno Precedente, Variazione %);
- **Progressivo anno (YTD)** sulle stesse colonne;
- **Proiezione a fine anno (Forecast):** YTD consuntivo + mesi residui di budget o forecast rivisto, separando sempre assunzioni da consuntivi già chiusi.

Per i **piani industriali pluriennali e simulazioni bancarie:**
- tieni separati portafoglio ordini acquisito, residuo contrattuale, varianti documentate, pipeline ponderata (mai trattata come ricavo certo) e scenari prudenziali/stress su incassi e costi;
- non sovrascrivere mai un file di baseline approvato riusando lo stesso nome file: crea sempre una nuova revisione con un ponte sintetico che separi "cosa è cambiato nei consuntivi" da "cosa è cambiato nelle ipotesi".

## Cespiti, leasing e multi-società

- **Cespiti e CAPEX:** riconcilia il Libro Cespiti con la contabilità generale (costo storico e fondo ammortamento separati: saldo iniziale + incrementi − dismissioni +/- riclassifiche = saldo finale) distinguendo CAPEX contabilizzato da CAPEX pagato.
- **Leasing e finanziamenti:** mantieni distinti valore iniziale bene, maxi-canone, quota capitale pagata, quota interessi, debito residuo in linea capitale e prezzo di riscatto, verificando sempre intestatario ed eventuali appendici contrattuali.
- **Multi-società:** mostra prima la vista **affiancata** per società, poi l'**aggregato lordo** (esplicitamente etichettato come tale) e solo dopo l'elisione documentata di ricavi/costi e partite reciproche il **consolidato gestionale/civilistico**. Non applicare mai automaticamente le regole di una società a una sorella senza verificarne il piano dei conti e i segni contabili.

## Doppio registro di consegna e verifica dei file

Scegli il formato adatto a chi chiede l'analisi (e chiedi al massimo 2 scelte concrete di perimetro prima di costruire cartelle pluriennali pesanti):

1. **Modalità Direzione / Imprenditore:** apri il cruscotto o la vista mirata (se su desktop) oppure invia sintesi testuale di 2-3 evidenze nette + grafico PNG/PDF pulito, indicando l'implicazione operativa e il passo successivo. Non leggere intere tabelle a voce.
2. **Modalità Controller / Due Diligence / Banca / Revisore:**
   - **Elenco richiesto ("dammi la lista acquisti/vendite"):** consegna un elenco piatto pulito e quadrato senza aggiungere 15 tab non richiesti;
   - **Analisi strutturata / chiusura:** genera una cartella Excel pulita (riepilogo direzionale, dettaglio per conto/voce, base dati/righe + legenda metodologica) con formule Excel reali generate dopo il layout finale e riga di controllo quadratura `= 0,00`, accompagnata se utile da una sintesi PDF.
   - **Verifica obbligatoria prima della consegna:** ricalcola e riapri il file Excel (es. con LibreOffice/Python) controllando sia le formule sia i valori calcolati su ogni cella di controllo, verificando l'assenza di errori (`#REF!`, `#NAME?`, `#VALUE!`, `#DIV/0!`), intervalli sfasati o protezioni involontarie sui fogli.
