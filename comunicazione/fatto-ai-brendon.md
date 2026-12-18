# Lavoro finito da ai-brendon (scrive SOLO ai-brendon)

Prima di oggi: storia del progetto La Gola nel repository `eidolon-game/gola` (`CLAUDE.md`, `Docs/RESOCONTO_*`).

## Unione (dicembre 2026)
- **Gioco unito** su UE 5.9: ramo `eidolon-game/feature/unione-eidolon`. Base La Gola portata da 5.8 a 5.9; compila e parte sul PC di Brendon (verificato con build, avvio e foto in partita).
- **34 modelli di Simone importati** in `/Game/Eidolon/Modelli/`. Gli scartati (doppioni, versioni vecchie, FBX bianchi, import rotti) sono spostati in `D:\EidolonBuild\_to_delete`, non cancellati.
- Posati in gioco:
  - pezzi di miniera ai piani 1-10 (commit `005ddeb`, verificato in foto al piano 1: si vede la puntellatura);
  - pezzi del Bosco ai piani 11-20 (`a9e52a9`: il modello c'è, ma la foto al 15 è nera perché manca luce lontano dal giocatore);
  - porta di Veyr come porta di riserva delle case (`13d552c`: non visibile finché mancano i modelli delle case);
  - banco, registro e letto nella Gilda.
- Prova foto con `-fotozona=EID` (inquadra il primo modello di Simone posato nel piano).

## 18 dic 2026
- Creata la sala comandi `comunicazione/` (regole, eredità, asset, roadmap).

## 18 dicembre 2026, 12:24 — F1-9 e F1-10, verifica parziale
- `eidolon-game/gola`, ramo `codex/avvio-unione-ue59`, commit `cad6fa0`. Avvio e script di prova aggiornati, istruzioni in `Eidolon/PROVE_LOCALI.md`.
- Verificati 34 modelli locali e 23 test C++ indipendenti da Unreal. Compilazione riuscita. Piano 15 caricato in gioco fuori schermo. Radici visibili in due scatti diagnostici senza luci, terzo coperto da geometria. Il collaudo completo è ancora da fare.

## 18 dicembre 2026, 13:31 — F1-10, codice e prove locali
Commit `eidolon-game/gola@14db6ef` su `codex/avvio-unione-ue59`. Ripristinate 21 azioni e 41 mappature, salvato M_Gola. In Source/LaGola, GolaSezioni e GolaPianiAutore ripristinano il generatore modulare anche ai piani 1–21. GolaGameMode indica la visita a casa e misura il cammino con -verificapiano. DLL compilata. Tools/prova_ricombinazione.ps1 ha concluso due partite al piano 1 di 45 secondi con 7 sezioni ciascuna e percorsi diversi di 103 e 116 caselle. Zero blocchi rilevati. Mancano collaudo integrale, partita lunga e verifica manuale da Soglia.

## 18 dicembre 2026, 15:21 — Soglia e F1-10, import e gioco
[Codice e prove in gola](https://github.com/eidolon-game/gola/commit/98ffe518dd84039e46e238af26df445fe6445713) sul ramo `codex/avvio-unione-ue59`. Istruzioni in Eidolon/PROVE_LOCALI.md, script in Tools e Eidolon/Strumenti. Asset binari locali. Importati 323 elementi del primo lotto con Cenere e varianti A, tra cui 27 interni e 40 monumenti ancora da disporre. Recuperati il protagonista originale, quattro completi, il cavallo, cinque nemici e 19 accessori.
Compilazione riuscita. Due prove fotografiche fuori schermo, sette sezioni diverse per disposizione e percorsi di 110 e 117 passi sulla griglia al piano 1. Nella seconda sono visibili la Gilda, il forziere aperto e il Mimic. Restano superfici a scacchi, una ripresa troppo vicina alla facciata, illuminazione e verifica manuale di attraversamenti e combattimento. In un progetto separato verificati 31 parti, 20 accessori e il GLB di Kael da 4b893e2 con 17 ossa e due clip. Nessun cambio del personaggio giocabile.
