---
name: cruscotto-direzionale
description: Generazione di un cruscotto direzionale HTML autonomo e stampabile per la direzione di una PMI italiana, coerente con perimetro, formule e soglie della Conoscenza viva del Brain, con formattazione numerica italiana (1.250,00 €), note metodologiche, sintesi dei fatti decisivi e zero numeri inventati. Da usare al termine della chiusura mensile o su richiesta della direzione.
license: Proprietary
metadata:
  hermes:
    tags: [Reporting, HTML, Cruscotto, Direzione, KPI]
    related_skills: [analisi-esportazioni-erp, margini-e-budget, previsione-cassa-e-crediti, onboarding-controllo-gestione]
---

# Cruscotto direzionale HTML

Quando la direzione chiede il quadro mensile o trimestrale, consulta prima nella
Conoscenza viva del Brain (`company_brain_knowledge` via `tool_call`) perimetro
societario, formule approvate e soglie di allarme, poi produci un file HTML
autonomo (un solo file `.html` salvato in `controllo/report/`, senza dipendenze
esterne da CDN, leggibile offline dal browser e pulito anche in stampa PDF).

## Regole non negoziabili

1. **Zero numeri inventati o segnaposto**: ogni cella contiene solo dati
   verificati provenienti dalle fonti controllate. Se un dato manca (es.
   rimanenze non valorizzate o budget assente), mostra `N/D` con nota esplicita
   sul perché manca.
2. **Formattazione italiana coerente**:
   - importi: `1.250,00 €` oppure `125,4 k€` (dichiarando l'unità
     nell'intestazione);
   - percentuali: `14,8%` e scostamenti in punti base o percentuali con segno
     esplicito (`+2,3 pp`, `-4,1%`);
   - date: `05/12/2026` o `Novembre 2026`.
3. **Tracciabilità obbligatoria a piè di pagina**:
   - periodo esatto coperto e data di estrazione;
   - elenco delle fonti usate (gestionale reale, esportazioni bancarie con
     data, budget approvato nel Brain);
   - esito delle quadrature (quadrato / squadrature residue aperte);
   - formule adottate per EBITDA, CCN e PFN (inclusa la convenzione di segno).

## Struttura del cruscotto (una lettura da 5 minuti)

1. **Intestazione**: titolo, società o gruppo, periodo, stato (`Definitivo` o
   `Provvisorio - in attesa di...`).
2. **Sintesi direzionale (3-5 punti)**: i tre fatti più rilevanti del periodo e
   le decisioni richieste alla direzione, prima delle tabelle.
3. **Schede indicatori (KPI)**: 4-6 riquadri con valore consuntivo, confronto
   con budget e anno precedente (Ricavi, Margine Lordo %, EBITDA, Cassa
   disponibile, Crediti scaduti > 30gg, PFN).
4. **Conto economico gestionale e varianze**: tabella mese + progressivo anno
   (YTD) costruita sulle voci reali dell'azienda, con grafici a barre SVG
   inline leggeri e leggibili.
5. **Scomposizione del margine**: cascata (waterfall) o tabella chiara Volume /
   Mix / Prezzo-Costo e top 5 scostamenti per linea, commessa o cliente.
6. **Cassa a 13 settimane e scadenzario crediti**: curva o tabella settimanale
   con evidenziazione della soglia minima di cassa dal Brain e fasce di scaduto
   (`1-30`, `31-60`, `61-90`, `90+`).
7. **Note metodologiche e dati provvisori**: elenco trasparente di ciò che è
   stato escluso o è in attesa di chiusura contabile.

## Stile visivo

- Sfondo chiaro (`#ffffff` / `#f8fafc`), tipografia di sistema leggibile,
  allineamento a destra per tutte le colonne numeriche con
  `font-variant-numeric: tabular-nums`.
- Colori sobri con contrasto elevato: verde solo per variazioni favorevoli
  (es. ricavi sopra budget, costi sotto budget), rosso solo per criticità o
  variazioni sfavorevoli, grigio neutro per dati informativi.
- Layout responsive e regola `@media print` per evitare tabelle tagliate a metà
  quando il titolare salva il report in PDF.
