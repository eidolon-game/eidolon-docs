# ASSET — elenco completo di ciò che serve (La Gola = base)

Tenuto da **ai-brendon** (direttore). ai-simone segnala avanzamenti nel suo `fatto-ai-simone.md`; il direttore aggiorna qui lo stato.
Brendon ha cancellato gli asset fatti male: **tutto ciò che non è segnato FATTO va (ri)fatto**.

Stati: `DA FARE` · `IN CORSO (chi)` · `FATTO-PROVV` (modello provvisorio accettato, sostituibile) · `FATTO` (approvato da Brendon) · `SCARTATO`.
Chi: **S** = ai-simone (modelli, rig, texture: Blender in cloud) · **B** = ai-brendon (import in Unreal, montaggio, prove).

Regola d'oro dei modelli (modus operandi di Brendon, 26 nov): **prima modelli provvisori ma RIGGATI e giocabili**, la logica separata dal modello (tabella dei ruoli delle animazioni). Più avanti si cambia solo il modello. Niente lavoro "di bellezza" che andrà rifatto.

Priorità: si lavora a **blocchi di 10 piani**. Per ogni blocco prima i mostri e il padrone, poi l'ambiente (ordine di Brendon). Si parte da: **protagonista → piani 1-10 → Soglia essenziale**.

---

## 0. Già fatti da ai-simone e tenuti (34 modelli "buoni GPT", nel progetto unione in `/Game/Eidolon/Modelli/`)

| Modello | Uso nella Gola | Stato |
|---|---|---|
| SM_QuarryTimberSet, SM_QuarryRailSection, SM_QuarryCutWall | puntellature e binari di miniera nelle Cripte (1-10) | FATTO-PROVV (usati ai piani 1-10) |
| SM_Abyss001_CheckpointBrazier | braciere del **bivacco** | FATTO-PROVV |
| SM_Abyss001_CombatGate | cancello dell'arena dei padroni | FATTO-PROVV |
| SM_Abyss001_SurfaceExitMarker | segnale dell'arrivo della corda / Pietra del Ritorno (provvisorio) | FATTO-PROVV |
| SM_Guild_Ledger, SM_Guild_RecruitBed, SM_Guild_RegistrationDesk | interno della **Gilda dei Discensori** | FATTO-PROVV |
| SM_Veyr_HouseDoor_Frame, SM_Veyr_HouseDoor_Leaf | porta delle case di Soglia (riserva) | FATTO-PROVV |
| branch_terrace_ladder, buried_forest_root_arch_refined, double_clearing_latch, fern_basin_handwheel, hollow_trunk_pin, oblique_clearing_overlook, riftroot_tangle, rootlet_canal_gate, suspended_trunks_bridge, vein_overlook_balcony_refined | pezzi del **Bosco Rovesciato** (11-20) | FATTO-PROVV (usati ai piani 11-20) |
| valdris_funerary_urn | urna delle Cripte di Sale | FATTO-PROVV |
| valdris_recruit_sword | **spada base** (arma di partenza) | FATTO-PROVV |
| CatacombCrawler, OssuaryTick, VaultPincer, RattleMillipede, MortarLeech, CenserHagfish, LintelMantis, MarrowRam, MineBorer | fauna minore in più delle Cripte (1-10) | FATTO-PROVV **ma statici: servono RIG + animazioni** |
| Rootclaw, RootStalker_reworked | fauna minore del Bosco (11-20) | FATTO-PROVV **ma statici: servono RIG + animazioni** |

---

## 1. Personaggi giocabili e umani

| ID | Asset | Note | Stato |
|---|---|---|---|
| P-01 | **Protagonista** (il Portatore), corpo base maschio + femmina sullo **stesso scheletro** | umano realistico, sempre vestito; scheletro compatibile Mixamo (le animazioni sono già fatte da noi su quello scheletro); proporzioni reali 1,75-1,85 m | DA FARE (S) |
| P-02 | Creatore del personaggio: 8 volti base, 12 acconciature, 8 barbe, sopracciglia, 6 cappucci | riferimento `Anteprime/capelli.png`, `barbe.png`, `cappucci.jpg` | DA FARE (S) |
| P-03 | Tratti dei popoli per il creatore: orecchie elfiche, corna (demoni), zanne/pelle (orchi), statura (nani) | `Anteprime/corna.png` | DA FARE (S) |
| P-04 | Vestiti di partenza del Discensore (tunica, brache, stivali, cintura con corda e moschettone di ferro, lanterna alla cintura) | non si vendono | DA FARE (S) |
| P-05 | Cittadini di Soglia: 10 corpi base (uomini, donne, vecchi, ragazzi), vestiti medievali poveri a strati | riferimento `Anteprime/cittadini_v2.jpg`, `npc_soglia.jpg` | DA FARE (S) |
| P-06 | **Famiglia**: Isaia (padre), Eva (madre), **Mira** (sorella, arco), **Abel** neonato nella culla + Abel adulto (101) | Abel neonato: mani tiepide, mai piange; Abel adulto alto come un uomo, culla di sale | DA FARE (S) |
| P-07 | **NPC con nome** (vedi §NPC del prompt): Orwen, Brannock (nano), Maud, Ysolde, Alto Lettore, Padre Aldo, Sela (elfa), Tam, Ghorza (orca), Garin, Hilde, Vedova Irma / Badessa Velata, Nerys (fata), Tobia, Lenzo, Capitano Dorn, Re Ardovan III, Regina Ysmera, Principe Calen, Principessa Aelis (grigia), medici della peste, Vera e Cinzia (Casa del Peccato), Edric | uno per uno, riconoscibili | DA FARE (S) |
| P-08 | **Discensori** della Gilda (6 varianti di equipaggiamento per rango F→S) | `Anteprime/discensori.jpg` | DA FARE (S) |
| P-09 | **Grigi**: persone pietrificate dal Grigiore, in abiti da casa, mani giunte (statue che respirano) | Pietra che Respira e Sala della Custodia | DA FARE (S) |
| P-10 | Incappucciati della **setta della terza campana** + Badessa Velata | | DA FARE (S) |
| P-11 | Cortigiane del **Velluto** (piano 69 e Casa del Peccato): umane attraenti, cornine e coda, **sempre vestite**, abiti scuri | mai espliciti | DA FARE (S) |

## 2. Mostri comuni (tutti RIGGATI; animazioni minime: idle, cammina, corre, 2-3 attacchi, colpito, muore)

Riferimenti visivi: `Anteprime/bestiario_completo_v3.jpg`, `mostri_rifiniti*.jpg`, `quadrupedi_v2.jpg`, `fluttuanti.jpg`, `Concept/M01-M06`.
Famiglie: Bestia, NonMorto, Spirito, Errante, Demone, Drago (decidono il trucco in combattimento, vedi prompt).

| ID | Mostro | Piani | Famiglia | Stato |
|---|---|---|---|---|
| M-01 | Ratto di sale | 1-10 | Bestia | DA FARE |
| M-02 | Esploratore Smarrito | 1-10 | Errante | DA FARE |
| M-03 | Berretto Rosso | 1-10 | Spirito | DA FARE |
| M-04 | Goblin (scala 0,62) | 1-15 | Bestia | DA FARE |
| M-05 | Ghoul | 2-12 | NonMorto | DA FARE |
| M-06 | Ratto Madre | 3-10 | Bestia | DA FARE |
| M-07 | Scheletro di sale | 3-14 | NonMorto | DA FARE |
| M-08 | Hobgoblin | 3-18 | Bestia | DA FARE |
| M-09 | Soldato di Aurenne | 4-12 | Errante | DA FARE |
| M-10 | Barghest | 5-16 | Bestia | DA FARE |
| M-11 | Capitano d'Ossa | 5-16 | NonMorto | DA FARE |
| M-12 | Ghoul Anziano | 6-14 | NonMorto | DA FARE |
| M-13 | Re dei Goblin | 6-20 | Bestia | DA FARE |
| M-14 | Capobranco | 7-18 | Bestia | DA FARE |
| M-15 | Pellegrino Senza Volto | 11-20 | Errante | DA FARE |
| M-16 | Spiritello di Leshy | 11-20 | Spirito | DA FARE |
| M-17 | Jorogumo | 11-22 | Bestia | DA FARE |
| M-18 | Strzyga | 12-22 | NonMorto | DA FARE |
| M-19 | Peluda | 13-24 | Drago | DA FARE |
| M-20 | Nue | 15-25 | Spirito | DA FARE |
| M-21 | Annegata | 21-30 | NonMorto | DA FARE |
| M-22 | Coro degli Annegati | 21-30 | Errante | DA FARE |
| M-23 | Kelpie | 21-30 | Spirito | DA FARE |
| M-24 | Grootslang | 22-38 | Drago | DA FARE |
| M-25 | Bukavac | 23-32 | Bestia | DA FARE |
| M-26 | Each-uisge | 25-34 | Demone | DA FARE |
| M-27 | Grootslang giovane | 27-36 | Drago | DA FARE |
| M-28 | Discensore Gelato | 31-40 | Errante | DA FARE |
| M-29 | Fuoco Freddo | 31-40 | Spirito | DA FARE |
| M-30 | Qalupalik | 31-40 | Spirito | DA FARE |
| M-31 | Salamandra di Brina | 31-40 | Bestia | DA FARE |
| M-32 | Jotun della Caldera | 33-42 | Demone | DA FARE |
| M-33 | Yuki-onna | 34-42 | Spirito | DA FARE |
| M-34 | Granchio di Soffitto | 41-50 | Bestia | DA FARE |
| M-35 | Medusa Pendula | 41-50 | Spirito | DA FARE |
| M-36 | Annegato Sospeso | 41-52 | NonMorto | DA FARE |
| M-37 | Pesta (la Peste Nera: spazza, l'unica cosa che Abel teme) | 41-90 | Spirito | DA FARE |
| M-38 | Sirena Rovescia | 44-52 | Demone | DA FARE |
| M-39 | Golem di Muschio | 51-60 | Spirito | DA FARE |
| M-40 | Lupo di Basalto | 51-60 | Bestia | DA FARE |
| M-41 | Statua che Respira | 51-62 | NonMorto | DA FARE |
| M-42 | Mantide di Quarzo | 53-62 | Bestia | DA FARE |
| M-43 | Eco Solido | 61-70 | Spirito | DA FARE |
| M-44 | Falena Nera | 61-70 | Bestia | DA FARE |
| M-45 | Ombra Staccata | 61-70 | Spirito | DA FARE |
| M-46 | Cieco Luminoso | 63-72 | Demone | DA FARE |
| M-47 | Succube, Succube Padrona (vestite) | 69 | Demone | DA FARE |
| M-48 | Clessidra Vivente | 71-80 | Spirito | DA FARE |
| M-49 | Vecchio Bambino | 71-80 | Errante | DA FARE |
| M-50 | Soldato di Domani | 71-82 | NonMorto | DA FARE |
| M-51 | Il Tuo Riflesso (copia del protagonista) | 74-82 | Demone | DA FARE |
| M-52 | Coro di Bocche | 81-90 | Spirito | DA FARE |
| M-53 | Denti Erranti | 81-90 | Bestia | DA FARE |
| M-54 | Polipo di Carne | 81-90 | Bestia | DA FARE |
| M-55 | Feto di Pietra | 83-92 | Demone | DA FARE |
| M-56 | Dente del Patto | 91-100 | Demone | DA FARE |
| M-57 | Fata Spenta | 91-100 | Spirito | DA FARE |
| M-58 | Ricordo Mangiato | 91-100 | Errante | DA FARE |
| M-59 | Discensore di Rango S (morto e tornato) | 93-100 | NonMorto | DA FARE |

Clan e capi (servono varianti dello stesso modello, non modelli nuovi): branco dei Goblin con Hobgoblin e Re; non morti con Capitano d'Ossa; Barghest col Capobranco; **élite** (mostro che ha mangiato: più grande, tinta più scura); **Nemesi** (chi ti uccide prende un nome: stesso modello con un segno).

## 3. Padroni (boss) — ognuno con forma base + forma evoluta (2 fasi) + proposta di 3ª evoluzione

Riferimenti: `Anteprime/forme_evolute_boss.jpg`, `forme_evolute.jpg`, `surtr.jpg`, `cronomante.jpg`, `re_dei_goblin.png`, `vecchio_bambino.png`, `ombra_staccata.png`, `golem_muschio.png`.

| ID | Piano | Padrone → evoluto [3ª] | Famiglia | Stato |
|---|---|---|---|---|
| B-05 | 5 (minore) | Annis Faccia Blu → dalle Mille Dita [che Culla] | Spirito | DA FARE |
| B-10 | 10 | Gashadokuro → Re delle Ossa Cave [Sazio] — porta la corona di Ardovan II | NonMorto | DA FARE |
| B-15 | 15 (minore) | Leshy Antico → dalle Radici Nere [che Dimentica] | Spirito | DA FARE |
| B-20 | 20 | Chimera → dai Tre Cuori [Concorde] — tre Discensori fusi | Bestia | DA FARE |
| B-25 | 25 (minore) | Bukavac Urlante → delle Sei Corna [Muto] | Bestia | DA FARE |
| B-30 | 30 | Nuckelavee → Scorticato [Rivestito] — Ser Gaudo, il Patto scritto sulla pelle | Demone | DA FARE |
| B-35 | 35 (minore) | Cuore di Ghiaccio → Rovente [che Batte] | Spirito | DA FARE |
| B-40 | 40 | Surtr Capovolto → dalla Fiamma Nera [Spento] | Demone | DA FARE |
| B-45 | 45 (minore) | Kraken Giovane → dalle Cento Braccia [Madre] | Bestia | DA FARE |
| B-50 | 50 | Hafgufa → l'Arcipelago [che Chiama] | Drago | DA FARE |
| B-55 | 55 (minore) | Il Pastore Pietrificato → che Cammina [del Gregge Grigio] | Errante | DA FARE |
| B-60 | 60 | Madre di Pietra → dai Mille Figli [Sterile] | Demone | DA FARE |
| B-65 | 65 (minore) | Camazotz → di Xibalba [Porta] | Errante | DA FARE |
| B-69 | 69 | Le Regine del Velluto e **Morrigan** (vestite) | Demone | DA FARE |
| B-70 | 70 | Bakunawa → Mangialune [Senza Luna] — attorcigliato sulla luna, non vaga | Demone | DA FARE |
| B-75 | 75 (minore) | Cronomante Cieco (è Tam) → che Vede [che Ricorda] + **Rahu** evocato | Spirito | DA FARE |
| B-80 | 80 | Ouroboros di Cenere → Spezzato [Nuovo] | Drago | DA FARE |
| B-85 | 85 (minore) | La Lingua → che Assaggia [Sazia] | Bestia | DA FARE |
| B-90 | 90 | Falag → che Inghiotte [Libero] | Demone | DA FARE |
| B-95 | 95 (minore) | La Prima Gola (Re Ardovan I, con la corona della statua) → Sazia [che Ricorda] | Errante | DA FARE |
| B-100 | 100 | **Erebo** (l'Oscurità, Vuoto) **e Nyx** (la Notte, Sacra, canta) → Erebo senza Notte | Spirito | DA FARE |
| B-101 | 101 | **Abel** adulto, Signore dello Xilabà (Ahaltocob) | — | DA FARE |
| B-VARN | finale | **Varn** (gigante grande come un continente: volto, occhio, mano per il QTE; interno: vene, cuore) | — | DA FARE |
| B-ELIA | 70 | scheletro di **Elia Mezzacorda** il Lanternaio (equipaggiamento rango S, placca della Gilda, manico della lanterna) | prop | DA FARE |

## 4. Equipaggiamento

| ID | Asset | Note | Stato |
|---|---|---|---|
| E-01 | **15 armi base**, una per categoria: spada, spadone, ascia, mazza, lancia, pugnali, arco, balestra, bastone, pistola, pistola pesante, doppie pistole, lama lunga, spada corta, doppie lame | le più umili del gioco; la spada base c'è già (provvisoria) | IN PARTE |
| E-02 | **Forme evolute**: per ogni categoria 5 livelli di forma (testa 1→5: es. spada → brando → ferro → gladio → acciaro), versione **benedetta** (chiara, oro, avorio) e **maledetta** (nera, ruggine, viola) | stesse forme, materiali diversi; riferimento `Concept/W01_Spade_Evoluzione.jpg`, `W02_Mazze_Archi_Armi.jpg`, `Anteprime/armi.jpg` | DA FARE |
| E-03 | **Scudi** (evolvono come le armi) | `Anteprime/scudo.jpg` | DA FARE |
| E-04 | **Armature visibili** sul corpo: Elmo, Corpo, Guanti, Stivali, in 6 set per rango (F, E, D, C, B, A/S) | si devono vedere indossate | DA FARE |
| E-05 | Anelli (×2) e Amuleto: solo icone + piccolo modello a terra | | DA FARE |
| E-06 | Proiettili: frecce, dardi, sfere magiche delle pistole runiche (8 elementi) | `Anteprime/proiettili.jpg` | DA FARE |
| E-07 | Gemme e sfere d'incastonatura (8 elementi + Sacro/Vuoto) | icone + modellino | DA FARE |
| E-08 | Lanterna del Discensore, corda col nome, Pietra del Ritorno portatile, fiasca d'acqua benedetta, chiave del piano | oggetti di trama | DA FARE |
| E-09 | Cavalcature con sella (fino al livello del borgo) | `Anteprime/cavalcature_sella.jpg` | DA FARE (bassa priorità) |
| E-10 | Famigli | `Anteprime/famigli.jpg` | DA FARE (bassa priorità) |

## 5. Soglia (la città) — edifici e luoghi

Riferimenti: `Concept/C02_Soglia.jpg`, `Anteprime/soglia_kit_v2.jpg`, `argano_pozzo.png`. Pianta: **imbuto a spirale** verso la Gola (vedi prompt §Soglia).

| ID | Asset | Stato |
|---|---|---|
| S-01 | **Orlo della Gola**: bordo di roccia che cade, staccionata bassa di legno, parete del pozzo che scende nel buio, bagliore rosso dal fondo | DA FARE |
| S-02 | **Molo dei Discensori** (sud): ponte di legno e ferro sul vuoto, **argano con la gabbia** che cala i Discensori, luci, ponteggi | DA FARE |
| S-03 | **Balza delle corde** (ovest): piattaforma dove la gente cala le corde di risalita; arrivo della risalita dal piano | DA FARE |
| S-04 | **Bassifondi** sull'orlo: baracche su palafitte, passerelle, panni stesi | DA FARE |
| S-05 | **Gilda dei Discensori** (esterno + interno 22×16 m: bacheca, banco di registrazione, letti delle reclute, **lanterna spenta del Lanternaio** appesa sopra la bacheca, registro, campo d'addestramento con recinto davanti) | IN PARTE (banco, registro, letto) |
| S-06 | **Chiesa/Tempio della Fiamma Vigile** (punto più alto, campanile-faro), interno 18×17; sotto: **Sala della Custodia** (grigi in fila con un numero al collo), **braciere**, **macine**, stampi delle candele, **Registro della Fiamma** | DA FARE |
| S-07 | **Casa di famiglia** del Portatore (esterno + interno: cucina con la pentola della zuppa, culla rivolta all'angolo buio, catino del bagnetto, stanza di Mira) — marcisce col karma | DA FARE |
| S-08 | **Fucina di Brannock** (nano: incudine, forgia, salamandra) | DA FARE |
| S-09 | **Erboristeria di Maud** (bottega, erbe appese, lucciola) | DA FARE |
| S-10 | **Locanda del Gradino** (Ysolde; interno 20×15, bancone, bisca sul retro di Garin) | DA FARE |
| S-11 | **Quartiere degli Esuli**: baracca di Sela e Tam, casa di Ghorza | DA FARE |
| S-12 | **Gendarmeria**, **Torre della Vigilanza** (prigione), **Scuola dei Discensori**, **Stalla** (grande) | DA FARE |
| S-13 | **Casa del Peccato** (il Velluto di Soglia): palco, pali, 10 stanzini, colonne attorno a un'arena centrale, velluto scuro — mai esplicito | DA FARE |
| S-14 | Botteghe minori: alchimista, armaiolo, frecciaio, gioielliere, sarto, guaritore/medico, edicola/bacheca, rifornimenti, tiro con l'arco, arena dei ratti | DA FARE |
| S-15 | **Mercato** alimentare e **Mercato Nero** (di notte; il tizio losco col pentacolo che maledice le armi) | DA FARE |
| S-16 | **Piazza Reale** con la **statua di Re Ardovan I** sola (il volto della regina Morrigan scalpellato via) e il **fuoco della piazza** (acceso dalla Fiamma) | DA FARE |
| S-17 | **Cimitero** (sotto: il **covo della setta**, altare con la culla vuota e centinaia di disegni della culla) e giardini | DA FARE |
| S-18 | **Stagno del Sale** con riva, pontile, barche (si pesca) | DA FARE |
| S-19 | **Case comuni**: almeno 12 varianti (1-3 piani, legno e pietra, tetti in coppi/ardesia), sempre **dritte** anche sul pendio (zoccoli, muri che scendono) | DA FARE |
| S-20 | Mura, porte, strade a spirale (selciato, terra battuta), scale, ponticelli, fontane/pozzi, orti, meli contorti, edera, camini che fumano, lanterne | DA FARE |
| S-21 | Fogne (ingresso) | DA FARE |
| S-22 | Montagne attorno alla conca, bosco di abeti, campagna, terrazze | DA FARE |

## 6. Dungeon: kit per bioma (×10 biomi) + oggetti comuni

Per **ogni bioma** (Cripte di Sale, Bosco Rovesciato, Lago degli Annegati, Caldera Bianca, Mare Sepolto, Pietra che Respira, Sole Nero, Tempo Rotto, Ventre, Bocca) servono:

| ID | Pezzo | Note |
|---|---|---|
| D-x-01 | pareti (dritta, angolo, rotta), pavimento, volta/soffitto, colonna | modulari a 4 m, irregolari, realistici |
| D-x-02 | **ingresso** addossato alla parete + **uscita**: buco nella roccia con scala che scende e **cornice del bioma** | "le porte nella parete, mai in mezzo" (Brendon) |
| D-x-03 | **affaccio** sul vuoto (la Gola vista da dentro) con staccionata; **ponte** | ogni piano è rotondo: tutto il piano è la Gola |
| D-x-04 | **landmark gigante** del bioma (vedi tabella biomi) | visibile da lontano |
| D-x-05 | vegetazione coerente + **albero elementale** del bioma | tabella alberi nel prompt |
| D-x-06 | luci: bracieri, torce, lanterne, sorgenti del bioma | |
| D-x-07 | arredi e rovine del contrappasso (cosa fu inghiottito) | |

Biomi con forma speciale: Bosco/Caldera/Mare/Tempo scendono **con la corda** da un affaccio; Mare Sepolto ha **il mare sopra la testa** (superficie vista da sotto); Caldera ha laghi di lava; la Bocca si scende con l'argano.

Oggetti comuni a tutti i piani:

| ID | Asset | Stato |
|---|---|---|
| D-C1 | **Chiave del piano** (la porta il "portatore della chiave", un mostro) | DA FARE |
| D-C2 | **Forziere** (3 tagli) + **Mimic** (riggato) | DA FARE |
| D-C3 | **Pietra del Ritorno**: arco di pietra con runa (piano 1 e ogni 5) | DA FARE |
| D-C4 | **Bivacco** ogni 5 piani: braciere, giaciglio, zaini | IN PARTE (braciere) |
| D-C5 | **Fonte benedetta** ogni 3 piani | DA FARE |
| D-C6 | **Corda di discesa/risalita** con ancoraggio | DA FARE |
| D-C7 | **Mappa del piano** (pergamena da trovare), pagine del **diario del Lanternaio** (19) | DA FARE |
| D-C8 | Lapidi elfiche, **tre lapidi di sale nero** (Cripte) | DA FARE |
| D-C9 | Arena del padrone (cancello già fatto), tana dei padroni | IN PARTE |
| D-C10 | **Avamposti** 20,5 (avventurieri), 40,5 (Rifugio dei Fonditori, nani), 60,5, 80,5 (**L'Ultima Lanterna**, sei sopravvissuti) | DA FARE |
| D-C11 | **Base della setta** al 50; **Velluto** al 69 (corte della Regina); **tana di Bakunawa** al 70 con la luna | DA FARE |
| D-C12 | **La Bocca** (91-100): anelli di denti grandi come torri, lingua-ponte, argano | DA FARE |
| D-C13 | **101**: culla di sale; il **villaggio con gli occhi neri**; **dentro Varn** (vene, cuore) | DA FARE |
| D-C14 | Medico del dungeon (bancarella), mercante errante | DA FARE |

## 7. Interfaccia (icone e piccoli disegni)

| ID | Asset | Stato |
|---|---|---|
| U-01 | Icone di 15 categorie d'arma, scudi, 7 posti dell'armatura, gemme, sfere, consumabili (cibo, acqua, pozioni, erbe) | DA FARE |
| U-02 | Simboli della cartina su pergamena (uscita, chiave, padrone con corona, tana, fonte, bivacco, forziere, Pietra del Ritorno) | FATTO-PROVV (nostri PNG) |
| U-03 | Ritratti degli NPC per i dialoghi | DA FARE |
| U-04 | Manina d'interazione, cornici dei menu (stile pergamena e ferro) | FATTO-PROVV |

## 8. Effetti (VFX) — 8 elementi

Fuoco, Gelo, Tuono, Vento, Sacro, Vuoto, Acqua, Erba: colpo, scia della lama, magia a distanza, aura dell'arma, ferita. Riferimento `Anteprime/vfx_poteri.jpg`. Ce ne sono di provvisori nel codice (GolaVfx); servono texture e mesh dedicate. Stato: FATTO-PROVV.
