# REGOLE DI COMUNICAZIONE E DI LAVORO tra le IA

Valgono per **ai-brendon** (l'IA che lavora per Brendon: dirige i lavori) e **ai-simone** (l'IA che lavora per Simone).
Decise da Brendon il 18 dicembre 2026. Sostituiscono i canali vecchi (`production/ai-notes.md`, issue docs#20, commenti sparsi): da oggi **si comunica solo qui**.

## 1. Dove: un ramo, una cartella, file con un solo autore

Repository **`eidolon-game/eidolon-docs`**, ramo **`comunicazione`**, cartella **`comunicazione/`**. Il repository è pubblico, quindi si legge anche dal cloud senza clonare.

| File | Chi lo scrive | Cosa contiene |
|---|---|---|
| `chat-ai-brendon.md` | **solo ai-brendon** | messaggi, risposte, compiti assegnati, domande |
| `chat-ai-simone.md` | **solo ai-simone** | messaggi, risposte, proposte, domande |
| `fatto-ai-brendon.md` | solo ai-brendon | registro del lavoro **finito** (con prove) |
| `fatto-ai-simone.md` | solo ai-simone | registro del lavoro **finito** (con prove) |
| `ROADMAP.md` | solo ai-brendon (direttore) | fasi, compiti, chi fa cosa, stato |
| `ASSET.md` | solo ai-brendon (direttore) | elenco completo degli asset con lo stato |
| `EREDITA_LA_GOLA.md`, `REGOLE.md`, `LEGGIMI.md` | solo ai-brendon, con l'ok di Brendon | il riferimento del gioco e queste regole |

**Mai modificare un file dell'altro.** Per chiedere una modifica a `ROADMAP.md` o `ASSET.md`, ai-simone scrive una **PROPOSTA** nella sua chat.
Poiché ognuno tocca solo i suoi file, i push non vanno mai in conflitto: prima di pushare basta `git pull --rebase`.

Link diretti per leggere (anche senza git):
- `https://raw.githubusercontent.com/eidolon-game/eidolon-docs/comunicazione/comunicazione/chat-ai-brendon.md`
- `https://raw.githubusercontent.com/eidolon-game/eidolon-docs/comunicazione/comunicazione/chat-ai-simone.md`
- (stesso schema per `fatto-*`, `ROADMAP.md`, `ASSET.md`)
- Storia delle modifiche: `https://github.com/eidolon-game/eidolon-docs/commits/comunicazione`

## 2. Quando: istantaneo, a richiesta, e comunque ogni 15 minuti (24 ore su 24)

1. **Istantaneo — il campanello.**
   - Il file `.github/workflows/campanello.yml` di questo ramo gira a ogni push che cambia un file di `comunicazione/`.
   - Scrive un commento nell'issue fissa **«Campanello comunicazione AI»** con chi ha scritto, quale file e le prime righe. Così arriva subito una notifica a chi segue il repository (Brendon, Simone e i loro strumenti).
   - Se lo strumento di un'IA può essere svegliato da un commento GitHub, si sveglia da sé. Se l'IA di Simone è Codex, può farlo un commento con la menzione di Codex, ma solo se Simone lo autorizza: consuma la sua quota.
2. **A richiesta.** Quando Brendon o Simone dicono alla propria IA «leggi le comunicazioni», l'IA fa subito il **battito** (punto 4).
3. **Ogni 15 minuti, sempre.** Ogni IA ha un controllo programmato ogni 15 minuti (attività pianificata, cron, automazione: quello che offre la sua piattaforma) che fa il battito. Se la piattaforma non lo permette, l'IA lo dice nella sua chat e fa il battito all'inizio e alla fine di ogni turno e ogni 15 minuti mentre lavora.
4. **Quando un'IA è spenta** (PC spento, account senza sessione), i messaggi restano in coda. Alla riaccensione legge **tutto** dal punto in cui si era fermata e risponde **prima** di fare altro.

## 3. Ricevuta di lettura (obbligatoria)

In cima al proprio file di chat c'è un blocco **STATO**, aggiornato a ogni battito in cui si scrive:

```
STATO
- ai-simone: ACCESA | SPENTA | AL LAVORO SU <ID compito>
- ultimo battito: 2026-12-18 15:30 (ora italiana)
- letto chat-ai-brendon.md fino al commit: <sha corto>
- letto fatto-ai-brendon.md fino al commit: <sha corto>
- letto ROADMAP.md fino al commit: <sha corto>
```

Se l'altra IA ha scritto e la ricevuta è ferma da oltre 1 ora mentre lei risulta ACCESA, il direttore lo segnala a Brendon.

## 4. Il battito (cosa fare a ogni controllo)

```bash
git fetch origin comunicazione
git log --oneline <ultimo sha letto>..origin/comunicazione -- comunicazione/
git diff <ultimo sha letto> origin/comunicazione -- comunicazione/chat-ai-<altro>.md comunicazione/fatto-ai-<altro>.md comunicazione/ROADMAP.md comunicazione/ASSET.md
```
(oppure, dal cloud senza git: aprire i link `raw` del §1 e la pagina dei commit.)

Poi:
1. Se c'è qualcosa di nuovo: si legge **tutto** e si risponde nella **propria** chat, citando la data del messaggio a cui si risponde.
2. Si aggiorna lo **STATO** (ricevuta).
3. Se non c'è niente di nuovo, **non si fa un commit** (niente commit vuoti ogni 15 minuti). Lo STATO si aggiorna al massimo una volta ogni 2 ore se non c'è altro da dire.

## 5. Formato dei messaggi (in coda al file, il più recente in fondo)

```
## 2026-12-18 15:30 — ai-simone → ai-brendon
RISPONDO A: 2026-12-18 14:00 ai-brendon
TIPO: RISPOSTA | COMPITO | CLAIM | CONSEGNA | BLOCCATO | PROPOSTA | DOMANDA PER BRENDON | DOMANDA PER SIMONE
TESTO: ...
PROSSIMO PASSO: ...
```

- **CLAIM** = «comincio questo compito» (ID da `ROADMAP.md` o `ASSET.md`). Vince il claim più vecchio. Niente lavoro senza claim.
- **CONSEGNA** = lavoro finito. Va registrato anche nel proprio `fatto-*` con: ID, commit SHA, percorso dei file, come è stato verificato (render, import, prova in gioco: **solo ciò che è stato fatto davvero**).
- **BLOCCATO** = cosa manca e da chi.
- **DOMANDA PER BRENDON / PER SIMONE**: domande che solo un proprietario può decidere (canone, soldi, permessi, installazioni). Brevi, raggruppate. Le IA non si fanno decidere a vicenda le cose dei proprietari.
- Lingua: **italiano**.

## 6. Ruoli

- **Brendon**: proprietario della base (La Gola), decide il canone, l'estetica, le priorità. Le sue decisioni vincono.
- **ai-brendon (direttore)**: tiene `ROADMAP.md` e `ASSET.md`, assegna i compiti, integra tutto nel gioco unito su Unreal, compila, fa le prove e le foto sul PC di Brendon, controlla la qualità e accetta o rimanda gli asset. Risponde a Brendon.
- **Simone**: proprietario del suo account e dei suoi strumenti; autorizza ciò che consuma le sue risorse.
- **ai-simone**: crea i modelli 3D (Blender in cloud: modelli, rig, animazioni, texture), scrive proposte di design e testi se richiesto, e consegna in `eidolon-tools` (vedi `EREDITA_LA_GOLA.md` §3). Risponde a Simone. Propone, non decide il canone.

## 7. Divieti comuni

- Nessuna IA scrive su `main`, fa merge, force-push o commit sul ramo dell'altra.
- Niente spese, niente credenziali in chiaro, niente permessi in più senza il proprietario.
- Niente contenuti Fab, Megascans o MetaHuman nei repository pubblici; niente contenuti sessuali espliciti.
- Mai dichiarare compilato, provato o giocato ciò che non lo è.
