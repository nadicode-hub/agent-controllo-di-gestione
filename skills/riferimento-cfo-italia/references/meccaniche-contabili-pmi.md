# Meccaniche Contabili Reali delle PMI Italiane (Trappole da ERP e Due Diligence)

Queste regole nascono dalla pratica reale su gestionali italiani ed ERP cloud/on-premise. Usale come checklist ogni volta che riconcili un bilancio, un partitario o un margine.

## 1. Chiusure, riaperture e scritture provvisorie
- **Chiusura e riapertura esercizio:** molti ERP registrano scritture automatiche di chiusura conto economico/stato patrimoniale (`CHI`, `DET`, `APE`, `RIS`) a fine dicembre o nei primi mesi dell'anno successivo con competenza esercizio precedente. Escludi sempre le scritture puramente tecniche di chiusura/azzeramento dai movimenti di periodo, ma verifica che il risultato d'esercizio coincida con la scrittura di rilevazione utile/perdita.
- **Scritture provvisorie / extracontabili:** tieni sempre separate le registrazioni definitive da quelle provvisorie (ratei manuali, simulazioni di ammortamento, stime rimanenze). Mostra il risultato definitivo e l'impatto del provvisorio come riga distinta.
- **Competenza a cavallo d'anno (`fatture da emettere` e `fatture da ricevere`):** un acquisto di dicembre fatturato a gennaio ha spesso il costo nell'anno `N` (su conto `fatture da ricevere`) e la fattura XML registrata nell'anno `N+1` a storno del conto patrimoniale. Se fai solo un join sui conti di costo nell'anno `N+1` perdi il dettaglio articolo; se sommi costo + storno raddoppi la spesa! Separa sempre registrazione economica e regolazione patrimoniale.

## 2. Trappole IVA e documenti italiani (TD16-TD19, Split Payment, Note di Credito)
- **Autofatture e integrazioni Reverse Charge (`TD16`, `TD17`, `TD18`, `TD19`):** nel ciclo passivo generano spesso un doppio movimento IVA o una partita compensata automaticamente nei partitari. Escludile sempre dal fatturato attivo e verifica che non gonfino artificialmente i crediti clienti o gli scadenzari.
- **Split Payment (PA e società soggette):** il cliente versa all'azienda solo l'imponibile, mentre l'IVA va direttamente all'Erario tramite storno contabile. Nei crediti aperti verso PA, l'incassabile reale è il netto (salvo diversa contabilizzazione del gestionale): verifica sempre sui documenti sottostanti e non dedurlo solo dal nome del cliente.
- **Note di credito (`TD04`):** in molti ERP e file XML/CSV arrivano con importo positivo e tipo documento `NC`/`TD04`; in altri arrivano già col segno meno. Controlla SEMPRE il segno su 3 documenti reali prima di aggregare!
- **Acquisti vs CAPEX vs Personale:** quando prepari un'analisi acquisti fornitori, separa rigorosamente:
  1. acquisti a Conto Economico (materie, merci, servizi, godimento beni di terzi);
  2. investimenti patrimonializzati (CAPEX / immobilizzazioni — mai mescolati nei costi operativi correnti);
  3. costo del personale (buste paga, INPS, INAIL, TFR — escluso dagli acquisti fornitori e protetto da riservatezza).

## 3. Ritenute a garanzia, Ri.Ba. e aging storico
- **Ritenute a garanzia (es. 0,5% o 5% su appalti/commesse):** possono essere parcheggiate in conti "altri crediti" o girate nei conti clienti con giroconti contabili. Attenzione: un giroconto perfettamente quadrato tra due conti con descrizione identica può spostare centinaia di migliaia di euro tra classi patrimoniali senza creare alcun "nuovo conto". Controlla sempre i movimenti e giroconti rilevanti oltre ai nuovi conti! Inoltre, una ritenuta spostata sul mastro clienti senza collegamento alla singola partita cliente non va attribuita a un cliente a caso.
- **Ri.Ba. salvo buon fine (sbf) e anticipi fatture:** in contabilità una fattura presentata in banca come Ri.Ba. sbf può risultare chiusa sul partitario clienti ma ancora esposta come rischio bancario fino alla scadenza e al buon fine. Separa sempre: crediti aperti diretti, portafoglio Ri.Ba. a scadere (sbf / dopo incasso) e insoluti.
- **Aging storico "a una data" (es. al 31/12):** non si ricostruisce mai filtrando lo stato "aperto oggi" (perché una fattura di dicembre incassata a febbraio era aperta al 31/12!). L'aging a data storica si ricostruisce da tutte le partite emesse fino a quella data meno i soli pagamenti/incassi registrati entro quella data; gli incassi successivi vanno mostrati in una colonna separata ("incassato dopo la data di riferimento"). Distingui sempre **anzianità fattura** (da data emissione) da **scaduto** (da data scadenza).

## 4. Cespiti (Libro Cespiti), CAPEX e Leasing
- **Roll-forward Cespiti:** per ogni categoria (terreni/fabbricati, impianti, attrezzature, automezzi, immateriali) riconcilia separatamente **costo storico** e **fondo ammortamento**: `Saldo iniziale + Incrementi (acquisizioni) − Dismissioni/vendite +/- Riclassifiche/giroconti = Saldo finale`. Confronta sempre il Libro Cespiti con i saldi di contabilità generale evidenziando eventuali differenze (es. beni duplicati, acconti a fornitori per immobilizzazioni in corso, dismissioni non stornate).
- **CAPEX contabilizzato vs CAPEX pagato:** distingui la data di capitalizzazione (fattura/collaudo) dall'uscita di cassa effettiva (bonifici/acconti/rate), perché impattano diversamente CE/SP e Rendiconto Finanziario.
- **Leasing finanziario vs operativo:** in bilancio civilistico italiano (OIC 12) il leasing finanziario passa spesso a canoni in `B.8` con debito residuo solo in Nota Integrativa. Per la PFN complessiva e le analisi bancarie, mantieni distinti: valore iniziale del bene, maxi-canone, quota capitale pagata, quota interessi, debito residuo in linea capitale e prezzo di riscatto finale. Verifica sempre contraente/società intestataria ed eventuali appendici contrattuali.

## 5. Multi-società, parti correlate e consolidato
- **Prima affiancato, poi aggregato, poi consolidato:** non chiamare mai "consolidato" una semplice somma aritmetica tra due società!
  1. Vista **affiancata** (società A, società B);
  2. **Aggregato lordo** (somma dichiarata come tale);
  3. **Consolidato gestionale / civilistico** (con elisione esplicita di ricavi/costi infragruppo, crediti/debiti reciproci, finanziamenti infragruppo, dividendi e margini interni su rimanenze/cespiti, più nota su eventuali differenze di riconciliazione o date di rifinanziamento esterno).
- **Attenzione ai codici omonimi tra sorelle:** due società dello stesso gruppo sullo stesso ERP possono usare lo stesso numero di conto o di commessa per cose completamente diverse e segni opposti sulle note di credito. Ogni regola va sempre scoped per **società + fonte + esercizio**.

## 6. Controllo qualità sugli output Excel (zero errori silenziosi)
Quando generi o aggiorni un file Excel destinato a direzione, commercialista o banca:
- usa sempre formule Excel reali (mai valori incollati dove serve una somma/differenza/controllo) riferite ai riferimenti esatti generati dopo il layout finale;
- inserisci una riga o colonna di **controllo quadratura** (`= 0,00`) su ogni prospetto;
- **ricalcola e riapri il file** (es. via LibreOffice / script Python di verifica su formule e valori calcolati) controllando ogni cella di controllo e verificando che non ci siano errori (`#REF!`, `#NAME?`, `#VALUE!`, `#DIV/0!`), intervalli sfasati dopo inserimento colonne o fogli protetti per errore;
- non sovrascrivere mai un file di baseline approvato riusando lo stesso nome: salva sempre una nuova revisione datata/numerata con nota di variazione.
