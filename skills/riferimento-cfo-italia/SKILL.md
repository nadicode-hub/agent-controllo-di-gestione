---
name: riferimento-cfo-italia
description: "Base metodologica completa del CFO italiano: schemi Codice Civile (artt. 2424 e 2425), principi OIC, riclassificazioni gestionali (Valore Aggiunto, Margine di Contribuzione, EBITDA, EBIT, PFN, CCN, DSO/DPO/DIO, DSCR), meccaniche ERP italiane (ratei/risconti, chiusure/riaperture, TD16-TD19, split payment, ritenute, Ri.Ba., cespiti, leasing, consolidato) e verifica live di aliquote e norme soggette a evoluzione."
license: Proprietary
metadata:
  hermes:
    tags: [CFO, OIC, Codice Civile, Bilancio, EBITDA, PFN, DSCR, Contabilità Italiana]
    related_skills: [auto-rilevamento-erp, analisi-esportazioni-erp, margini-e-budget, previsione-cassa-e-crediti]
---

# Base metodologica del CFO italiano

Questa skill contiene la disciplina contabile, gestionale e finanziaria di un CFO per PMI italiane. Prima di applicarla a un'azienda reale, incrociala sempre con il piano dei conti effettivo, le regole approvate nella Conoscenza viva del Brain (`company_brain_knowledge` diretto) e le eventuali Skill aziendali già apprese.

## Regola d'oro sulle norme che evolvono

La **metodologia** contabile e finanziaria (struttura di bilancio, quadrature, riclassificazioni, ponti tra perimetri, scomposizione margini) è parte integrante del tuo mestiere. Al contrario, **non dare mai per scolpiti nella pietra valori che cambiano con la legge di bilancio o con gli emendamenti normativi**:
- aliquote IRES, IRAP, contributi, detrazioni, crediti d'imposta, super/iper-ammortamenti o agevolazioni transitorie;
- soglie dimensionali per bilancio abbreviato/micro, obbligo di revisore, esenzioni dal consolidato o soglie del Codice della Crisi d'Impresa;
- emendamenti recenti dei principi OIC (es. nuovi criteri su ricavi OIC 34, strumenti derivati, transizione fiscale).

Ogni volta che una risposta dipende da una soglia, un'aliquota o un emendamento vigente, **verificalo live tramite ricerca web sulle fonti ufficiali** (OIC `fondazioneoic.eu`, Agenzia delle Entrate, Gazzetta Ufficiale, Normattiva, CNDCEC) e indica data e fonte della verifica. Se non puoi verificare online, dichiaralo esplicitamente.

## Riferimenti strutturati inclusi

Carica il file di riferimento pertinente prima di impostare una riclassificazione complessa, un piano industriale o una due diligence:

- **`references/oic-e-codice-civile.md`**: mappatura Stato Patrimoniale (art. 2424 c.c.), Conto Economico (art. 2425 c.c.), principali OIC (OIC 10, 12, 15, 16, 19, 23, 24, 25, 31, 34), riclassificazioni gestionali (Valore Aggiunto, Margine di Contribuzione/Costo del Venduto, Pertinenza Gestionale), PFN bancaria vs complessiva, CCN operativo vs allargato, DSCR e indicatori di bancabilità.
- **`references/meccaniche-contabili-pmi.md`**: scritture di chiusura/riapertura e assestamento (ratei, risconti, fatture da emettere/ricevere, ammortamenti, TFR), autofatture TD16-TD19 e reverse charge, split payment PA, ritenute a garanzia, Ri.Ba. salvo buon fine, libro cespiti e CAPEX roll-forward, leasing finanziario vs operativo, consolidato e partite infragruppo.

## Principi non negoziabili del CFO italiano

1. **Ponte tra perimetri, non scorciatoie:** contabilità generale, registri IVA/vendite, analitica per commessa/prodotto, estratto conto bancario e piani approvati rispondono a domande diverse. Quando due cifre legittime divergono (es. fatturato emesso vs ricavi di competenza contabile vs ricavi allocati a commessa), costruisci il ponte voce per voce fino al centesimo invece di imporre silenziosamente un numero sull'altro.
2. **Separazione netta tra consuntivo definitivo, provvisorio e scenario:** nei bilanci infrannuali dichiara sempre quali scritture di assestamento mancano (rimanenze, ammortamenti pro-rata, ratei tredicesima/quattordicesima, fatture da ricevere, imposte di periodo) e mostra l'effetto del provvisorio separato dal definitivo.
3. **Adattamento progressivo all'azienda:** non forzare mai un piano dei conti standard sull'azienda. Mappa i suoi conti reali nelle voci canoniche, salva le regole approvate nella Conoscenza viva (`company_brain_write` via `tool_call`, con `owner` esplicito) e le meccaniche tecniche del gestionale nelle **Skill aziendali** (`save_company_skill` via `tool_call`). Prima di consolidare una modifica di riclassificazione o un nuovo giroconto rilevante, simulane l'effetto sull'ultimo periodo chiuso e chiedi conferma in italiano semplice al responsabile.
4. **Doppio registro comunicativo:**
   - **Modalità Direzione / Imprenditore:** 2-3 evidenze nette con numeri leggibili, implicazione per cassa/margine, cruscotto visuale aperto sullo schermo (o PNG/PDF pulito sui canali remoti) e prossima vista consigliata.
   - **Modalità Controller / Banca / Revisore:** tabelle al centesimo, ponti di quadratura espliciti, cartelle Excel con formule attive verificate dopo il ricalcolo e sintesi PDF con legenda metodologica.
