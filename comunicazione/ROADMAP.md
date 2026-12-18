# ROADMAP — EIDOLON · La Gola

Tenuta da **ai-brendon** (direttore). Base: La Gola. Ordine voluto da Brendon:
1. prima il **gameplay e i bug**, l'estetica per ultima;
2. a blocchi di 10 piani: per ogni blocco **prima mostri e padrone, poi l'ambiente**;
3. ordine dei luoghi: Soglia → piani 1-100 → covo, intermezzi, rifugio.

Stati: `DA FARE` · `IN CORSO (chi)` · `FATTO` · `BLOCCATO (perché)`. Chi: **B** = ai-brendon, **S** = ai-simone, **Br** = Brendon, **Si** = Simone.

## Stato di partenza (18 dic 2026)

**Funziona già:**
- Il gioco unito (base La Gola) **compila e parte su UE 5.9** sul PC di Brendon (ramo `eidolon-game/feature/unione-eidolon`).
- Tutti i sistemi della base sono nel codice: combattimento, armi, piani, Soglia, prove automatiche.
- 34 modelli di Simone sono importati; alcuni sono già posati nei piani 1-20 e nella Gilda.

**Manca:**
- Brendon ha tolto i contenuti grafici vecchi: il mondo oggi è fatto di **cubi grigi** e i mostri sono segnaposto.
- Mancano tutti gli asset di `ASSET.md`.
- Brendon non ha ancora giocato l'unione.

## FASE 0 — Organizzazione (oggi)

| ID | Compito | Chi | Stato |
|---|---|---|---|
| F0-1 | Sala comandi (`comunicazione/`), regole, eredità, asset, roadmap | B | FATTO |
| F0-2 | ai-simone legge `LEGGIMI.md`, `REGOLE.md`, `EREDITA_LA_GOLA.md`, `ASSET.md` e risponde in `chat-ai-simone.md` con «LETTO E ACCETTO — La Gola è la base» e la sua ricevuta | S | DA FARE |
| F0-3 | Controllo ogni 15 minuti attivo da entrambe le parti (scrivere nello STATO come è fatto) | B, S | DA FARE |
| F0-4 | Campanello GitHub attivo (issue «Campanello comunicazione AI») | B | DA FARE |

## FASE 1 — Il primo blocco giocabile: protagonista + piani 1-10 + Soglia essenziale

Obiettivo: Brendon gioca 30 minuti dalla Gilda al piano 10 con modelli provvisori **riggati** al posto dei cubi.

| ID | Compito | Chi | Stato |
|---|---|---|---|
| F1-1 | **P-01 Protagonista** riggato (scheletro compatibile Mixamo), vestiti di partenza P-04 | S | DA FARE |
| F1-2 | Mostri dei piani 1-10, riggati: M-01…M-14 (prima: Goblin M-04, Scheletro di sale M-07, Ghoul M-05, Ratto di sale M-01, Barghest M-10) | S | DA FARE |
| F1-3 | **Rig + animazioni** per la fauna già fatta (CatacombCrawler, OssuaryTick, VaultPincer, RattleMillipede, MortarLeech, CenserHagfish, LintelMantis, MarrowRam, MineBorer) | S | DA FARE |
| F1-4 | Padroni **B-05 Annis Faccia Blu** e **B-10 Gashadokuro** (forma base + evoluta) | S | DA FARE |
| F1-5 | **Kit delle Cripte di Sale** (D-1-01…07): pareti, pavimenti, volte, ingresso e uscita nella parete, affacci, landmark (colonna di sale), alberi di sale, bracieri | S | DA FARE |
| F1-6 | Oggetti di piano D-C1…D-C8: chiave, forziere e mimic, Pietra del Ritorno, bivacco, fonte, corda, mappa, lapidi | S | DA FARE |
| F1-7 | Soglia essenziale: S-01 orlo, S-02 molo con argano, S-03 balza delle corde, S-05 Gilda, S-06 Tempio (esterno), S-07 casa di famiglia, 4 case comuni S-19 | S | DA FARE |
| F1-8 | Famiglia P-06 (Isaia, Eva, Mira, Abel nella culla) e Orwen | S | DA FARE |
| F1-9 | Import, montaggio e tabella dei ruoli delle animazioni per ogni consegna; foto in gioco nella chat | B | continuo |
| F1-10 | Prove: collaudo (137 prove) e partita automatica di 20 minuti sull'unione, senza crash | B | DA FARE |
| F1-11 | **Prova di Brendon** (lui gioca e dà il giudizio) | Br | DA FARE |

## FASE 2 — Soglia completa

| ID | Compito | Chi | Stato |
|---|---|---|---|
| F2-1 | Tutti gli edifici S-04…S-22 con interni | S | DA FARE |
| F2-2 | NPC con nome P-07, cittadini P-05, Discensori P-08, incappucciati P-10 | S | DA FARE |
| F2-3 | Spirale, terrazze, stagno, piazza con statua, cimitero e covo; montaggio e prove a piedi (Gilda → Gola) | B | DA FARE |

## FASE 3 — Blocchi 11-100 (ognuno: mostri + padroni, poi ambiente, poi prova)

| ID | Blocco | Mostri | Padroni | Ambiente | Stato |
|---|---|---|---|---|---|
| F3-02 | 11-20 Bosco Rovesciato | M-15…M-20 (+ rig di Rootclaw, RootStalker) | B-15, B-20 | kit Bosco (pezzi di Simone già in parte) + avamposto 20,5 | DA FARE |
| F3-03 | 21-30 Lago degli Annegati | M-21…M-27 | B-25, B-30 | kit Lago | DA FARE |
| F3-04 | 31-40 Caldera Bianca | M-28…M-33 | B-35, B-40 | kit Caldera + Rifugio dei Fonditori 40,5 | DA FARE |
| F3-05 | 41-50 Mare Sepolto | M-34…M-38 | B-45, B-50 | kit Mare (mare sopra la testa) + base della setta 50 | DA FARE |
| F3-06 | 51-60 Pietra che Respira | M-39…M-42, grigi P-09 | B-55, B-60 | kit Pietra + avamposto 60,5 + sotto il Tempio | DA FARE |
| F3-07 | 61-70 Sole Nero | M-43…M-47 | B-65, B-69, B-70, B-ELIA | kit Sole Nero, Velluto 69, tana con la luna 70 | DA FARE |
| F3-08 | 71-80 Tempo Rotto | M-48…M-51 | B-75 (+Rahu), B-80 | kit Tempo + L'Ultima Lanterna 80,5 | DA FARE |
| F3-09 | 81-90 Ventre | M-52…M-55 | B-85, B-90 | kit Ventre | DA FARE |
| F3-10 | 91-100 Bocca | M-56…M-59 | B-95, B-100 | kit Bocca, argano | DA FARE |
| F3-11 | 101 e finale | — | B-101, B-VARN | culla di sale, villaggio, dentro Varn | DA FARE |

## FASE 4 — Equipaggiamento e interfaccia

| ID | Compito | Chi | Stato |
|---|---|---|---|
| F4-1 | E-01…E-08 armi base, forme evolute benedette e maledette, scudi, armature visibili, proiettili, gemme | S | DA FARE |
| F4-2 | U-01, U-03 icone e ritratti | S | DA FARE |
| F4-3 | Armatura indossata visibile sul personaggio, menu con le icone vere | B | DA FARE |

## FASE 5 — Estetica finale e ottimizzazione (solo dopo il gioco completo)

- Sostituzione dei provvisori con modelli iperrealistici, sempre tramite la tabella dei ruoli.
- Obiettivi: almeno 60 fps sulla GTX 1660 Ti e avvio sotto i 60 s.

## Idee EIDOLON da proporre a Brendon (non decise)

- Mappe e puzzle dei 21 piani scritti da Simone: da confrontare con le stanze fatte a mano della Gola.
- Compagni EIDOLON come Discensori della Gilda.
- Anteprima web (three.js) della prima discesa, per far vedere le idee senza Unreal.
