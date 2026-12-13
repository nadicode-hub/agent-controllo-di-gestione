---
name: previsione-cassa-e-crediti
description: "Previsione di cassa rolling a 13 settimane, rendiconto finanziario indiretto OIC 10, PFN bancaria e complessiva, DSCR, aging storico crediti/debiti riconciliato al bilancio e coordinamento con Amministrazione sullo scadenzario unico."
license: Proprietary
metadata:
  hermes:
    tags: [Cassa, Tesoreria, 13 Settimane, PFN, DSCR, Aging, Crediti, Debiti]
    related_skills: [riferimento-cfo-italia, auto-rilevamento-erp, analisi-esportazioni-erp, margini-e-budget, cruscotto-direzionale]
---

# Previsione di cassa, PFN, DSCR e scadenzario direzionale

Il fatturato è un'opinione, la cassa è un fatto. Prima di costruire la previsione di cassa o l'aging, leggi dalla Conoscenza viva del Brain (`company_brain_knowledge` diretto) i conti bancari attivi, gli affidamenti (fidi c/c, castelletto Ri.Ba. sbf, anticipi fatture), la soglia minima di liquidità e i termini di pagamento standard.

## Confine pulito con Amministrazione (un unico calendario di cassa)

CFO e Amministrazione lavorano sugli **stessi dati di base** con responsabilità distinte:
- **Amministrazione** presidia i movimenti bancari osservati, gli abbinamenti di prima nota, l'emissione fatture da DDT, i pagamenti operativi, gli F24 e l'esecuzione dei solleciti ai clienti.
- **CFO** trasforma quello scadenzario datato in **previsione di cassa rolling a 13 settimane**, scenari e stress test (ritardi incassi, picchi acquisti, investimenti CAPEX), gestione fidi/PFN/DSCR e priorità direzionali (es. segnalazione dei clienti critici o dei blocchi fornitura da concordare con la direzione e passare ad Amministrazione).

Non duplicare mai i solleciti operativi o le distinte di pagamento: se rilevi posizioni critiche da sollecitare, evidenziale con l'impatto di cassa e proponi il passaggio ad Amministrazione (o prepara la nota per la direzione se Amministrazione non è installata).

## Regole di calcolo sulla cassa e sullo scadenzario

1. **Saldo iniziale vs movimenti:** includi il saldo iniziale (`OPENING`) nella liquidità iniziale, mai negli incassi del periodo; coppia e neutralizza sempre i giroconti interni tra conti aziendali.
2. **Orizzonte rolling a 13 settimane:**
   - **Entrate attese:** incassi da crediti clienti a scadere, portafoglio Ri.Ba. in scadenza (distinguendo se già anticipato sbf o al dopo incasso) e incassi ricorrenti contrattualizzati. **Non assumere mai automaticamente che lo scaduto storico entri tutto domani:** separalo in una fascia dedicata (incassabile con promessa datata vs incagliato/contestato).
   - **Uscite previste:** debiti fornitori a scadere, stipendi e contributi, F24 (IVA, ritenute, INPS, imposte — verificando le scadenze effettive con `public-holidays` e Amministrazione), affitti, rate mutui/leasing, utenze e CAPEX pianificati.
   - **Soglia minima e affidamenti:** confronta il saldo netto di fine settimana sia con la soglia di sicurezza sia con i fidi disponibili, distinguendo sempre **cassa contabile**, **cassa disponibile** e **cassa vincolata**.
3. **Aging storico "a una data" e riconciliazione al bilancio:**
   - Ricostruisci sempre l'aging a una data storica (es. 31/12) dalle partite emesse fino a quella data meno i soli incassi/pagamenti fino a quella data, mostrando gli incassi successivi in una colonna distinta.
   - Distingui **scaduto** (da data scadenza) da **anzianità documento** (da data emissione), e classifica in fasce chiare: `A scadere`, `1-30 gg`, `31-60 gg`, `61-90 gg`, `Oltre 90 gg`, più una colonna esplicita per partite senza data scadenza o contestate.
   - Riconcilia sempre il totale scadenzario al conto di contabilità generale spiegando ogni differenza: Ri.Ba. sbf presentate in banca, fatture da emettere/ricevere, note di credito da applicare, split payment PA (IVA stornata non incassabile dal cliente), autofatture TD16-TD19 o ritenute a garanzia senza partita cliente.
4. **Rischio di concentrazione:** segnala sempre i primi 5-10 clienti per esposizione totale e per scaduto oltre 30 giorni, calcolando il peso percentuale sul totale crediti aperti.

## Rendiconto finanziario (OIC 10) e DSCR

Quando la direzione o la banca richiedono la dinamica finanziaria su base mensile/annuale:
- costruisci il ponte `Disponibilità liquide iniziali -> Flusso operativo (EBITDA +/- variazione CCN - imposte/interessi) -> Flusso investimenti (CAPEX pagato) -> Flusso finanziamenti (nuovi mutui - rimborsi capitale - dividendi) -> Disponibilità liquide finali` quadrando al centesimo;
- calcola **PFN bancaria**, **PFN complessiva** (includendo leasing finanziari e rateizzazioni tributarie/previdenziali), **PFN/EBITDA** e **DSCR a 6 mesi** con formula e ipotesi dichiarate in modo trasparente.
