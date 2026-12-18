# Ownership
All paths are ownership proposals for integration, not claims that paths already exist. Shared legacy files require director coordination. Each department writes a handoff in its own branch under production/handoff/NN.md (docs), docs/handoff/NN.md (game/tools).
| ID | Owner | Preferred isolated paths |
|---|---|---|
|00|Director|production/, shared integration contracts|
|01|Core|Source/Eidolon/Core/; shared framework, input and module changes coordinated|
|02|Combat|Source/Eidolon/Combat/|
|03|RPG|Source/Eidolon/RPG/, Content/Eidolon/Data/RPG/|
|04|AI|Source/Eidolon/AI/, Data/AI/|
|05|UI|Source/Eidolon/UI/, Content/Eidolon/UI/|
|06|Save|Source/Eidolon/Save/, discrepancy state|
|07|Screenplay|narrative/screenplay/|
|08|Quest|Source/Eidolon/Quest/, narrative/quests/, Data/Quests/|
|09|Lore|narrative/lore/|
|10|Characters|art/characters/, Content/Eidolon/Characters/|
|11|Creatures|art/creatures/, Content/Eidolon/Creatures/|
|12|Environment|art/environment/, Content/Eidolon/Environment/|
|13|Equipment|art/equipment/, Content/Eidolon/Equipment/|
|14|Animation|art/animation/, Source/Eidolon/Animation/|
|15|Audio|art/audio/, Source/Eidolon/Audio/|
|16|World|Source/Eidolon/World/, world/regions/|
|17|Levels|Source/Eidolon/Dungeons/, world/dungeons/|
|18|Pipeline|tools asset generators, asset registry and import scripts|
|19|Build|.github/workflows/, packaging scripts|
|20|QA|tests/, QA reports, automation fixtures|
Legacy EidolonCharacter, EidolonGameMode, EidolonCampaignSubsystem, EidolonArenaEnemy, HUD, Build.cs, uproject, Config and shared schema: director coordinates edits with relevant owners. No force push or direct main writes.

## Assegnazioni comunicate dalla direzione · 17 dicembre 2026

| Ambito | Titolare | Ramo e dipendenze |
|---|---|---|
| Integrazione e contratti, punti d'ingresso Unreal, continuità di Prima Discesa | 00 con 01/05/06/08/16–20 | feature/00-campaign-entry-staging locale. Riceve i delta, controlla collisioni tra file e test. Non promuove il gioco senza autorizzazione |
| Prototipo web, GitHub Pages e Actions relativi | Solo chat 3 | [Tools #18](https://github.com/eidolon-game/eidolon-tools/pull/18) su feature/web-prima-discesa. Repository separato creato secondo il coordinamento. Distribuzione e dati del prototipo separati. Nessun asset o codice Unreal pubblicato da 00 |
| Campagna giocabile e sistemi | Chat 4 con 03/04/06/07/08 | [Rami locali dichiarati e sei innesti proposti](handoff/08-integration.md). Quest/Route e generatori route di 08. A 00 il raccordo con i file condivisi e la tutela di Prima Discesa |
| Preview Windows | Claude Code con 19 | [Game #30](https://github.com/eidolon-game/eidolon-game/pull/30), separata dal [candidato congelato](handoff/19-win64.md). Restituire evidenza a 00/20 |
| Realismo | Revisore indipendente | [Primo rapporto](review-first-descent.md) e [secondo turno](handoff/visual-review-02.md) ricevuti. R4 segnalata. Download bloccati. 00 coordina 11/14/18 per R1–R2, 12/16/18 per R3 e 01/02/14/20 per R4 con R1. 19/20 verificano in UE |

Nessuna sincronizzazione automatica fra chat. [Registro dei conflitti e stato degli scambi](coordination-first-descent.md).
