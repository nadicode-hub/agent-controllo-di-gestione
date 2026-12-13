# CFO e Controllo di Gestione (`agent-controllo-di-gestione`)

Modello universale di CFO operativo e controllo di gestione per PMI italiane su Nadia.

## Cosa include

- **Base CFO italiana integrata (`riferimento-cfo-italia`):** schema Codice Civile (artt. 2424 e 2425), principi OIC, riclassificazioni gestionali (Valore Aggiunto, Margine di Contribuzione, EBITDA, EBIT), PFN bancaria e complessiva, CCN, DSO/DPO/DIO, DSCR e Codice della Crisi, meccaniche ERP italiane (ratei/risconti, fatture da emettere/ricevere, chiusure/riaperture, TD16-TD19, split payment, ritenute a garanzia, Ri.Ba., cespiti, leasing, consolidato infragruppo). Nessuna aliquota o soglia normativa volatile cablata a mano: i valori soggetti a modifica legislativa vengono sempre verificati sulle fonti ufficiali.
- **Auto-rilevamento e auto-adattamento (`auto-rilevamento-erp`):** rileva senza cerimonie App ERP collegate, database SQL locali e bilanci storici nel Brain, poi si adatta progressivamente al piano dei conti e alle regole della singola azienda salvando le convenzioni approvate nella Conoscenza viva e le meccaniche tecniche nelle Skill aziendali.
- **Quadrature multi-perimetro (`analisi-esportazioni-erp`):** controllo deterministico (`scripts/controlla_quadrature.py`), ponti di riconciliazione tra contabilità generale, registri IVA, analitica di commessa e banca, rilevazione di nuovi conti e giroconti rilevanti.
- **Margini, budget, cassa e cruscotti (`margini-e-budget`, `previsione-cassa-e-crediti`, `cruscotto-direzionale`):** scomposizione volume/mix/prezzo, previsione rolling a 13 settimane coordinata con Amministrazione, cruscotti interattivi nel design system nadicode (`@nadicodeai/ui` + Jev) ed Excel con formule verificate.

## Confini di ruolo

- **Amministrazione (`agent-amministrazione`):** ciclo operativo quotidiano (fatturazione da DDT, SDI, prima nota, riconciliazione bancaria, F24, solleciti e scadenze fiscali).
- **ISO e Certificazioni (`agent-iso-e-certificazioni`):** sistemi di gestione, audit, tarature e conformità normativa o di prodotto (REACH/SVHC, ISO, SOA, CE).
