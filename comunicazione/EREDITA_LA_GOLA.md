# EREDITÀ — LA GOLA (documento comune a tutte le IA del progetto)

Questo è il riferimento del gioco. Vale per **ai-brendon** (l'IA che lavora per Brendon) e per **ai-simone** (l'IA che lavora per Simone).
Ultimo aggiornamento: 18 dicembre 2026, scritto da ai-brendon (Claude Code sul PC di Brendon), che ha lavorato al gioco dal 3 novembre.

---

## 1. Chi comanda e cosa ha la priorità

1. **Il progetto base è LA GOLA**, il gioco di **Brendon** (repository pubblico `eidolon-game/gola`). Il lavoro di Simone (EIDOLON) è arrivato **dopo** ed è **un'aggiunta** alla base, non il contrario.
2. **Le decisioni di La Gola hanno la priorità** su quelle di EIDOLON: nomi, lore, trama, mondo, sistemi, struttura dei piani, stile. Questo vale per quelle prese da Brendon e da ai-brendon con lui.
   - Se un documento EIDOLON dice altro, vale La Gola.
   - In particolare, la direttiva **D011** (17 dic, ramo `directive/d011-gola-merge`) è **corretta su questo punto**. Diceva «EIDOLON sopravvive, La Gola è il donatore» e «la lore della Gola è solo materiale candidato»: è il contrario. **La Gola è la base, la sua lore è canone.** Restano valide le parti tecniche di D011 (cosa portare da quale file) e le regole di onestà (non dichiarare build o prove non eseguite).
3. **La lore di La Gola ha la priorità sulla lore EIDOLON perché esisteva prima.** I nomi EIDOLON si convertono nei nomi della Gola (tabella al §12). Le idee EIDOLON compatibili si possono **proporre** come aggiunte, ma le decide Brendon.
4. **Brendon è il proprietario e decide.** Simone decide per il suo account e i suoi strumenti. Le due IA eseguono e propongono. Una nota di un'IA all'altra è un'informazione o una proposta, non un ordine.
5. **Direttore dei lavori: ai-brendon.** Tiene `ROADMAP.md` e `ASSET.md`, assegna i compiti e controlla il lavoro con prove vere sul PC di Brendon, l'unico con Unreal installato. ai-simone propone modifiche alla roadmap nel suo file di chat.

## 2. Regole fisse di Brendon (valgono per tutte le IA)

- Si parla **italiano** con Brendon. Messaggi brevi, niente gergo tecnico, solo quando serve.
- **Zero costi**: niente acquisti, abbonamenti, prove a pagamento, carte. Asset solo gratuiti (CC0 o fatti da noi).
- **Repository pubblici**: mai contenuti Fab, Megascans o MetaHuman (licenze che vietano la ridistribuzione). Nei repository vanno solo CC0 (Poly Haven, Quaternius, ambientCG) con la provenienza, o modelli nostri.
- **Mai contenuti sessuali espliciti.** Il Velluto (piano 69) e la Casa del Peccato sono sensuali ma sempre vestiti, con scene in dissolvenza.
- **Prima il gameplay e i bug, l'estetica per ultima.** Brendon vuole una grafica **iperrealistica**, quindi niente lavoro grafico provvisorio che andrà rifatto. Fanno eccezione i modelli **provvisori ma riggati**, che servono a provare il gioco.
- **Modus operandi (26 nov)**: gameplay e schemi su modelli provvisori ma riggati, con la logica separata dal modello (tabella dei ruoli delle animazioni). Poi si cambia solo il modello. Se qualcuno chiede il contrario, va fatto notare.
- **Ogni azione deve avere un tasto** da tastiera e mouse, non solo il controller.
- Non si cancella niente di Brendon: si sposta in `_to_delete/`.
- Merge, scritture su `main`, pubblicazioni e rilasci: **solo con l'ok del proprietario**. Mai force-push. Mai commit sul ramo di un'altra IA.
- Non dichiarare mai «compilato», «provato» o «giocato» se non è stato fatto davvero. «Giocato» lo può dire solo Brendon.

## 3. Dove si lavora (struttura dei repository e delle cartelle)

Ci sono tante cartelle diverse. Questa è la mappa unica: **lavora solo nei posti indicati.**

| Posto | Cosa contiene | Chi scrive |
|---|---|---|
| `eidolon-game/gola` (ramo `main`) | **la base**: codice UE (101 file C++ in `Source/LaGola`), tutti i documenti di design (`Docs/`), la lore (`Docs/Lore/`), le immagini di riferimento (`Docs/Concept/`, `Docs/Anteprime/`), gli strumenti (`Tools/`), l'eredità (`Eredità/`) | **sola lettura** per tutte le IA (lo aggiorna ai-brendon solo con l'ok di Brendon) |
| `eidolon-docs` ramo **`comunicazione`**, cartella `comunicazione/` | **la sala comandi**: chat, lavoro fatto, roadmap, asset, regole, questo documento | ognuno solo i propri file (vedi `REGOLE.md`) |
| `eidolon-game` ramo `feature/unione-eidolon` | **il gioco unito** (base La Gola su UE 5.9 + modelli di Simone) che si compila e gira sul PC di Brendon | ai-brendon |
| `eidolon-tools`, rami di ai-simone | **modelli 3D sorgente** (`.blend`, FBX, texture, render d'anteprima), script di Blender | ai-simone |
| `eidolon-docs`, altri rami di Simone | design EIDOLON storico: da consultare, non è canone | ai-simone |
| PC di Brendon: `D:\EidolonBuild\unione` | copia di lavoro del gioco unito (Unreal **5.9** in `D:\UE_5.9`) | ai-brendon |
| PC di Brendon: `D:\LaGola` | progetto originale La Gola (UE 5.8): **non si modifica**, si legge e si copia | nessuno |

**Percorso di un modello**: ai-simone lo crea in Blender e lo carica su `eidolon-tools` (suo ramo), cartella `models/<ID>_<nome>/`, con:
- `<nome>.fbx`;
- texture PNG (BaseColor, Normal, ORM);
- `anteprima.png` (render da 3/4);
- `scheda.md` (ID dell'asset da `ASSET.md`, misure, ossa, animazioni, licenza).

Poi lo annuncia in `fatto-ai-simone.md`. ai-brendon lo scarica, lo importa in Unreal (`/Game/LaGola/<Categoria>/<Nome>`), lo monta nel gioco, fa le foto in partita e risponde in `chat-ai-brendon.md` con l'esito e le foto.

## 4. Il progetto in una pagina

- **Gioco**: action-RPG fantasy cupo, in terza persona, Unreal Engine (codice C++, interfaccia disegnata su Canvas). Combattimento alla **Black Myth: Wukong**, armi alla **Dark Cloud**, abilità alla **Cyberpunk 2077**, costellazioni dei talenti alla **Skyrim**, equipaggiamento alla Wukong.
- **Mondo**: il continente **Varnhal**, sei popoli: Umani (Impero di Aurenne), Elfi (Corone di Sylvareth), Orchi (Clan del Ghar), Fate (Corte Velata), Nani (Rocche di Vorrmund), Demoni (Principato Cinereo). Si esplorano **solo la città di Soglia e la Gola**; il resto vive nei dialoghi.
- **Soglia**: città medievale a imbuto sull'orlo della **Gola**, una voragine di 100 piani.
- **Il Grigiore**: da trent'anni gli umani si fermano come statue di pietra («grigi»).
- **Il Concilio** e la **Gilda dei Discensori** (ranghi F→S) mandano giù i **Portatori** a «riscrivere il Patto».
- **Il protagonista** è un Portatore: figlio di **Isaia** ed **Eva**, fratello di **Mira** e del neonato **Abel**.
- **Piani**: 100 procedurali a blocchi di 10 con un bioma ciascuno. C'è una chiave per piano, padroni ogni 5 (minori) e ogni 10, avamposti a 20,5 / 40,5 / 60,5 / 80,5, il Velluto al 69 e il finale al **101** (Abel, Signore dello Xilabà).
- **Elementi** (8): Fuoco, Gelo, Tuono, Vento, Sacro, Vuoto, Acqua, Erba. Il danno vale ×2 sulla debolezza, ×1 normale, ×0,25 sulla resistenza.

## 5. Stile visivo (come deve sembrare)

**Iperrealismo cupo ma luminoso.** Non è un sotterraneo buio con le torce: è un mondo a strati a cielo aperto, enorme, con luce vera.

Indicazioni di Brendon (14 nov, con ~40 foto di riferimento):
- città in una conca attorno alla voragine, con le montagne attorno;
- **ogni luogo a cielo aperto** (grotte chiuse solo ogni tanto);
- spazi enormi, pareti altissime, nuvole e nebbia sotto, raggi di luce;
- almeno un bioma **estremamente rigoglioso**;
- vegetazione ovunque abbia senso;
- **niente cascate nella Gola**.

Principi presi (mai copiare luoghi o disegni di altre opere):
- **da Skyrim**: ogni luogo nasce attorno a UN punto; un landmark visibile da lontano che attira; clutter variato; il ritmo corridoio stretto → anticamera → sala col pezzo forte; bracieri che segnano la via;
- **da Monster Hunter**: ecologia credibile (cosa mangia chi, dove dorme), vegetazione e acqua coerenti col bioma.

Regole pratiche:
- **Materiali realistici** PBR (BaseColor, Normal, ORM), scala reale in metri. Niente aspetto «da PS2» o stilizzato (Brendon: le case stilizzate «fanno schifo»).
- **Edifici sempre dritti**, anche sul pendio: zoccoli, muri che scendono fino a terra, gradoni. In pendenza va solo il terreno.
- **Personaggi sempre vestiti**, abiti medievali poveri a strati; corpi umani realistici.
- **Mostri cupi**, ispirati al folklore (scartati i modelli «non cupi», da cartone). Le succubi sono umane attraenti con cornine e coda, vestite di scuro.
- **Palette di Soglia**: legno `#6B5B4B`, pietra `#8C8A84`, verde spento `#3E4A3A`, fuochi `#E8A04C`, bagliore dalla Gola `#7A1E1A`. Sole basso laterale, fumo dei camini, foschia che sale dalla Gola, orti, meli contorti, edera, piante che ingialliscono e si piegano verso la Gola.

**Immagini di riferimento** (pubbliche, fatte per il progetto), in `https://github.com/eidolon-game/gola/tree/main/Docs`:
- `Concept/`:
  - biomi: C01_Cripte_di_Sale, C02_Soglia, C03_Bosco_Rovesciato, C04_Lago_Annegati, C05_Caldera_Bianca, C06_Mare_Pensile, C10_La_Bocca, C11_Selva_di_Brace;
  - mostri: M01_Berretti_Gerarchia, M02_Barghest, M03_NonMorti_Gerarchia, M04_Ghoul, M05_Jorogumo_Leshy, M06_Goblin_Aura;
  - riferimenti della Bocca: R01, R02;
  - armi: W01_Spade_Evoluzione, W02_Mazze_Archi_Armi;
  - `prompt_concept.md` con i prompt usati.
- `Anteprime/` (~50 tavole):
  - mostri e padroni: bestiario_completo_v3, mostri_rifiniti, mostri_rifiniti_2, quadrupedi_v2, fluttuanti, forme_evolute_boss, surtr, cronomante, re_dei_goblin, vecchio_bambino, ombra_staccata, golem_muschio, strzyga_fata_berretto;
  - personaggi: set_giocatore, cittadini_v2, npc_soglia, discensori, capelli, barbe, cappucci, corna, velluto_modelli;
  - città e ambienti: soglia_kit_v2, argano_pozzo, ambienti_kit2…8;
  - equipaggiamento: armi, scudo, proiettili, cavalcature_sella, famigli;
  - effetti: vfx_poteri.

Le tavole sono **direzione**, non modelli da copiare uguali: realismo più alto, stessa idea.

## 6. La lore (canone — ha la priorità)

File completi in `gola/Docs/Lore/`:
- `TRAMA.md` (la trama intera, 74 KB);
- `INDIZI_PER_PIANO.md`;
- `STUDIO_NARRATIVO.md`;
- `Spunti_di_Brendon/`.

Lettura obbligatoria prima di scrivere storie o dialoghi. Qui sotto c'è il riassunto.

### 6.1 La storia vera (in ordine di tempo; il giocatore la scopre al contrario)
1. **Varn**: un gigante grande come un continente, addormentato. Varnhal è il suo corpo; **la Gola è la sua gola**, respira e batte. Nelle sue viscere vivono i **dodici Signori dello Xilabà**, a coppie, ognuno un modo di morire. Se Varn si sveglia si alza, e il mondo che ha addosso cade.
2. **Mille anni fa** Varn comincia a svegliarsi («la guerra degli dei»). Surtr vuole bruciarlo. Due amanti, **Erebo** (l'Oscurità, Vuoto: cancella ogni luce che scende verso gli occhi di Varn) e **Nyx** (la Notte, Sacra: gli canta la ninna nanna), scendono e **diventano il suo sonno**. Cento dei scendono, due restano.
3. **Il Patto**: il sonno va nutrito, quindi una parte degli anni di ogni popolo scende e diventa buio.
4. **Il baratto di Ardovan**: un capo umano scende col fratellino in fasce. Alla porta dello Xilabà (piano 65) **Ahaltocob** gli dà:
   - vita deviata dagli altri popoli verso gli umani (il «furto»);
   - un fuoco che tiene lontano il buio, la **Fiamma Vigile**, che però mangia persone;
   - una città sull'orlo, **Soglia**.

   In cambio vuole il fratellino. Quando suonerà la **terza campana**, un Signore nascerà in una casa di Soglia e nessuno dovrà toccarlo.
5. Ardovan risale, accende la Fiamma **sul suo scudiero** e diventa Re Ardovan I. La regina **Morrigan** scende a riprendersi il bambino e diventa la **Regina del Velluto** (piano 69). Il suo volto è stato scalpellato dalla statua. Da vecchio Ardovan scende a pagare e diventa la **Prima Gola** (95).
6. I **nani di Vorrmund** scavano le scale e fondono la **Campana d'Ossidiana** (la terza campana, muta), poi smettono di scendere per vergogna.
7. Il sonno si fa leggero. Erebo cancella la luce sempre più lontano: la Gola si allunga e **inghiotte città, boschi e mari con i loro cieli**. **I cieli rubati dei piani sono luce che Erebo non ha ancora finito di cancellare.**
8. **La Fiamma**: il Tempio la nutre di persone. Dal Grigiore usa **i grigi**, presi «in custodia», che **dentro la pietra sentono ancora**: li brucia vivi lentamente. La **cenere bianca** (droga dei bassifondi, ridà i colori per un'ora) sono le loro ossa macinate, il grasso diventa le candele della Notte dei Ceri.
9. **Trent'anni fa il Grigiore**: il Patto si riprende la vita deviata.
10. **Ventotto anni fa, Elia Mezzacorda, il Lanternaio**: il più grande Discensore della Gilda, anche lui Portatore. Al 65 fa un patto con Ahaltocob: **«Darò al mondo un Portatore che non si ferma: il primo figlio che nascerà nella casa dove hai dormito l'ultima notte»** (la casa dei genitori di Isaia). In cambio un angolo di quella casa, quando suonerà la terza campana. Si pente, strappa la pagina e muore al **70** nella tana di Bakunawa. Il suo diario (19 pagine) è sparso nella Gola.
11. **Il protagonista nasce Portatore** in quella casa. Il Grigiore lo consuma ma non si ferma: è **l'unico che può uccidere Erebo e Nyx**.
12. **Nove lune fa suona la terza campana.** Camazotz risale e spegne le torce. Al mattino nella culla c'è **Abel**, e tutti ricordano di averlo visto nascere, **tranne il protagonista**, perché il sangue del Portatore non prende i ricordi finti. Uno dei genitori ha un dubbio.
13. Nasce la **setta della terza campana** (la Badessa Velata, cioè la **Vedova Irma**): **adora** Abel.
14. **Abel parla dall'ombra** a Erebo («cancellane di più»: lo carica come una bomba di luce) e a Nyx («canta più piano»).
15. **Il gioco**: il Concilio ti manda giù. I **padroni** danno la caccia alla chiave, cioè a te. Ogni padrone ucciso schiarisce la Gola e rende più leggero il sonno di Varn. **Stai aprendo serrature per Abel.** Mira canta ogni notte ad Abel la stessa ninna nanna di Nyx.

### 6.2 I colpi di scena (in ordine di scoperta)
- **T1 (covo, dopo il 50)**: la setta non vuole rapire Abel, lo adora. L'altare è una culla.
- **T3 (sotto il Tempio, dopo il 60)**: la Fiamma Vigile è una fornace di persone. Nel Registro della Fiamma c'è tua nonna.
- **T2 (piano 70)**: il Lanternaio ha venduto casa tua (ossa di Elia nella tana di Bakunawa, la pagina strappata).
- **T4 (95)**: la Prima Gola è Re Ardovan I. «Il fagotto era il mio fratellino. Ora è il tuo.»
- **T5 (100)**: il buio era la ninna nanna e la chiave sei tu. Nyx, morendo: «Non era il gigante a parlarci. Era il tuo…»
- **T6 (101)**: Abel non è mai nato. «Grazie, fratello. Loro non potevo toccarli. Tu sì.»
- **T7 (karma negativo)**: il genitore pugnalato l'ha ucciso Abel.

### 6.3 Atti
- **Prologo «La zuppa»** (Soglia):
  - la zuppa di sale dolce e la promessa a Mira di finirla insieme;
  - Abel che ti stringe il dito;
  - la culla rivolta verso l'angolo buio;
  - il genitore che dubita («Ti somiglia, vero?»);
  - la Gilda (Orwen, rango F, la corda col tuo nome, la lanterna spenta del Lanternaio);
  - il Tempio (l'Alto Lettore);
  - l'incappucciato sotto la finestra.
- **Atto I «Il sale» (1-20)**: Cripte di Sale, Annis (5), Gashadokuro (10), Bosco Rovesciato, Leshy (15), Chimera (20), avamposto 20,5.
- **Atto II «Le campane» (21-50)**: Lago degli Annegati, Nuckelavee (30), Caldera Bianca, Surtr (40), Rifugio dei Fonditori (40,5), Mare Sepolto, base della setta (50), Hafgufa (50), il covo (T1).
- **Atto III «Il sole nero» (51-80)**:
  - l'indagine su Abel: il **bagnetto** (nel catino Abel si riflette come un uomo adulto rannicchiato) e la **fascia** (non ha l'ombelico);
  - Abel colpisce;
  - Pietra che Respira, Pastore (55), Madre di Pietra (60), la fornace (T3);
  - Sole Nero, Camazotz (65), il Velluto (69), Bakunawa e il Lanternaio (70, T2);
  - Tempo Rotto: il sacrificio e **Rahu** (75), il Cronomante è **Tam** (75), Ouroboros (80);
  - **L'Ultima Lanterna** (80,5), dove si smaschera Nerys.
- **Atto IV «La Bocca» (81-100)**: Ventre, La Lingua (85), Falag (90), la Bocca, la Prima Gola (95, T4), **Erebo e Nyx (100, T5)**.
- **Atto V «La sveglia» (101)**: la culla di sale, Abel adulto (T6), il villaggio con gli occhi neri, **Varn** (QTE), dentro Varn: le vene e il cuore, da **bruciare o bere** (bere solo col karma negativo).

### 6.4 Karma, famiglia, finali
- **▲ karma positivo**: la casa resta intera. Abel pugnala solo il genitore che dubitava. Mira scompare con l'arco tre piani dopo e muore al 101, pugnalata da Abel.
- **▼ karma negativo**: crepe, litigi, la strage. Mira compra la cenere, lavora alla Casa del Peccato e **muore di overdose al 55**.
- **Mira muore in ogni finale.**
- **Cinque finali**: «La prossima volta», «Cenere» (▼, due versioni), «La ninna nanna» (segreto, quattro esiti secondo Sacro e Vuoto), «Il Tredicesimo Signore» (diventi il Dio del Vuoto), «Finale zero».
- Su Abel si può indagare **solo dopo il padrone del 50**. Se non agisci, l'indagine parte da sola al 60.
- **Visite obbligatorie a casa ogni 5 piani**: sono gli orologi della storia.

### 6.5 I biomi come contrappasso
| Piani | Bioma | Cosa fu inghiottito | Contrappasso |
|---|---|---|---|
| 1-10 | Le Cripte di Sale | tombe dei re e morti della carestia | chi ha dimenticato diventa sale |
| 11-20 | Il Bosco Rovesciato | una foresta di Sylvareth | chi ha preso dagli alberi cresce al contrario |
| 21-30 | Il Lago degli Annegati | un villaggio e il suo campanile | chi ha taciuto suona per sempre |
| 31-40 | La Caldera Bianca | un vulcano dei nani e Surtr | chi ha voluto bruciare tutto gela |
| 41-50 | Il Mare Sepolto | il mare delle fate | chi ha nuotato verso casa cade verso l'alto |
| 51-60 | La Pietra che Respira | la campagna dei grigi calati di nascosto | chi si è fermato resta pietra, ma respira |
| 61-70 | Il Sole Nero | la luna della Gola | chi ha avuto paura del buio perde l'ombra |
| 71-80 | Il Tempo Rotto | il giorno del baratto di Ardovan | chi ha promesso «domani» vive all'indietro |
| 81-90 | Il Ventre | lo stomaco di Varn | chi ha avuto fame viene digerito |
| 91-100 | La Bocca | la gola vera, coi volti di chi non è tornato | chi ha mangiato viene mangiato |

### 6.6 I padroni: chi erano e la loro ultima verità
Ogni padrone è una sentinella di Erebo e Nyx. **Morendo dice una verità** al rallentatore.

| Piano | Padrone | Chi era | Ultima verità |
|---|---|---|---|
| 5 | Annis Faccia Blu | levatrice gettata giù: aveva visto Ardovan risalire senza il fratellino | «Il re è sceso con un fagotto. È risalito con le mani vuote.» |
| 10 | Gashadokuro | ossa dei morti della Grande Fame di Ardovan II «il Digiuno», ne porta la corona | «Il Tempio aveva il grano. Il Tempio ha sempre il grano.» |
| 15 | Leshy Antico | spirito della foresta elfica | «Il bosco si ricorda la strada. Tu no. Torna su.» |
| 20 | Chimera | tre Discensori che si sono mangiati a vicenda | «Non nominare gli dei scesi, perché ascoltano.» |
| 25 | Bukavac Urlante | guardiano del lago, urla sopra le campane | tace: si sentono le campane |
| 30 | Nuckelavee | Ser Gaudo, campione di Ardovan, scuoiato; il Patto scritto sulla sua pelle | «La mia pelle è nel vostro Tempio. Leggetela.» |
| 35 | Cuore di Ghiaccio | cuore di un dio minore | «Siamo scesi in cento. Siamo rimasti in due.» |
| 40 | Surtr Capovolto | dio del fuoco dei nani, congelato da Nyx | «Brucialo, Portatore. Quando si sveglia, brucialo dal cuore.» |
| 45 | Kraken Giovane | cucciolo del mare delle fate | una perla col riflesso di Nyx che canta |
| 50 | Hafgufa | il mare delle fate fatto bestia | «Profumo di zuppa. Chi ti aspetta, Portatore?» |
| 55 | Il Pastore Pietrificato | il primo grigio di Soglia | «Il Tempio non le cala tutte. Le migliori se le tiene.» |
| 60 | Madre di Pietra | la matrice della Gola: partorisce pareti, per questo i piani cambiano | «Ora la gola è più larga. Potrà passare.» |
| 65 | Camazotz | messaggero dei Signori | «Io l'ho portato su. Nove lune fa.» |
| 69 | Le Regine e Morrigan | la regina di Ardovan I | «Quello nella tua culla non è tuo fratello.» |
| 70 | Bakunawa | drago-serpente che ha ingoiato la luna e la lanterna di Elia; succhia la luce dagli occhi dei Discensori | «Riprenditela. E prenditi anche lui: pesa troppo.» |
| 75 | Cronomante Cieco | Tam, perso nel Tempo Rotto | «Diglielo a Sela… che l'ho trovata, la strada.» |
| 75 | Rahu | demone delle eclissi, evocato dalla setta | «Ci rivedremo alla prossima eclissi.» |
| 80 | Ouroboros di Cenere | il giorno del baratto che si ripete | «Un re, un patto, un fratello. Ogni mille anni.» |
| 85 | La Lingua | la lingua di Varn | «Sale, miele, fungo lucente… e qualcuno che manca.» |
| 90 | Falag | le viscere di Varn | «Allora mangerà lui.» |
| 95 | La Prima Gola | Re Ardovan I | «Il fagotto era il mio fratellino. Ora è il tuo.» |
| 100 | Erebo e Nyx | il sonno di Varn, manovrati da Abel | «Non era il gigante a parlarci. Era il tuo…» |
| 101 | Abel | Ahaltocob alla seconda venuta | «Era mio. Era MIO.» |

Altri: **Principe Calen** (▼), le **Nemesi** (Nyx dà un nome a chi ti uccide), **Pesta** la Peste Nera (spazza, ed è l'unica cosa che Abel teme).

### 6.7 Personaggi di Soglia
- **Famiglia**:
  - **Isaia**, il padre: da ragazzo ospitò il Lanternaio;
  - **Eva**, la madre: racconta il parto ogni volta diverso e non mette mai sale nella zuppa;
  - **Mira**, la sorella: canta ad Abel, usa l'arco;
  - **Abel**: non piange mai, ha le mani tiepide e sa di sale;
  - **la nonna**: una grigia «in custodia» al Tempio;
  - **il genitore che dubita** (Isaia o Eva, scelto a inizio partita).
- **Gilda, Tempio, corona**:
  - **Orwen**, capo della Gilda: porta di nascosto provviste all'Ultima Lanterna;
  - **l'Alto Lettore**: sa tutto della fornace; chiama i grigi «lumi»;
  - **Padre Aldo**: conta i grigi di nascosto e ti porta sotto il Tempio;
  - **Re Ardovan III**: cerca i neonati di nove lune, e ha ragione;
  - **Regina Ysmera**: conosce la ninna nanna intera;
  - **Principe Calen**;
  - **Principessa Aelis**, grigia, tenuta nascosta dal re;
  - **Capitano Dorn**: vende la cenere per pagare la «custodia» della figlia, già bruciata.
- **Esuli e artigiani**:
  - **Sela**, elfa: cerca il fratello **Tam**;
  - **Ghorza**, orca: Ruk è diventato un demone; lei dà il lasciapassare per i demoni;
  - **Brannock**, nano fabbro: custodisce il contratto della Campana; la sua salamandra è una scintilla di Surtr;
  - **Hilde**: forgia pugnali d'ossidiana per un incappucciato;
  - **Ysolde**, oste della Locanda del Gradino: era la fidanzata del Lanternaio, poi ha sposato Brannock, uno scandalo per Vorrmund;
  - **Garin**: la bisca, la cenere;
  - **Maud**, erborista: la Lucciola Amara; suo padre **Edric**;
  - **Vedova Irma**, cioè la Badessa Velata;
  - **Nerys**, fata: disegna le mappe della setta;
  - **Tobia**, compagno di cordata del Lanternaio: ti insegna il primo verso;
  - **Lenzo**;
  - **i medici della peste**;
  - **Vera** e **Cinzia** della Casa del Peccato.

## 7. Mostri: comportamento

L'elenco completo con i piani è in `ASSET.md` §2-3. Codice di riferimento: `gola/Source/LaGola` (AGolaFoe), documenti `MOSTRI_FOLKLORE_E_CAPI.md`, `IA_MOSTRI_E_MONDO.md`, `COMBATTIMENTO_NUOVO.md`.

- **Trucchi per famiglia**:
  - Non morti: colpo ritardato;
  - Erranti e Demoni: finta;
  - Bestie: doppio morso;
  - Spiriti: balzo di lato;
  - Draghi: onda dopo il colpo pesante.
- **Branchi**:
  - senza capo sono scoordinati (esitano);
  - con l'Hobgoblin attaccano a turni;
  - col Re dei Goblin a ondate;
  - l'ultimo rimasto chiama rinforzi una volta per piano.
- **Indole**: aggressivo, neutrale o pauroso. Le liti tra mostri succedono solo il 20% delle volte.
- **Élite**: un mostro che mangia diventa più grande e più forte.
- **I mostri non attaccano mai i padroni**; i piccoli scappano dal padrone, che è sempre più veloce di tutti (+12%).
- **Padroni**:
  - **2 fasi** con evoluzione esistenziale a metà vita;
  - **padroni vaganti**: se ti battono tornano già evoluti;
  - evoluzioni elementali (20 radici, 30 marea, 40 lava): a metà vita balzano nel loro elemento, e va colpito forte per spezzarli;
  - **esausto** 1,6 s dopo un colpo imparabile (+50% di danno subito);
  - cerchi a terra dalla 2ª fase.
- **Clan profondi** e capi da folklore: vedi `MOSTRI_FOLKLORE_E_CAPI.md`.

## 8. I biomi (aspetto)

| Piani | Bioma | Landmark gigante | Verticalità | Vegetazione e acqua | Palette | Luce | Cielo rubato |
|---|---|---|---|---|---|---|---|
| 1-10 | Cripte di Sale | colonna/cascata di sale cristallizzato alta decine di metri | gallerie su 2 livelli, nicchie, affacci | alberi di sale (corallo secco), fiori di cristallo, licheni; pozze di salamoia a specchio | `#D9D4C7 #8A8478 #3A3F47 #E0913A #7FB7C9` | lame fredde dall'alto + bracieri caldi | mattino nebbioso, cristalli sospesi |
| 11-20 | Bosco Rovesciato (**il più rigoglioso**) | albero colossale capovolto: radici sulla parete, chioma nel vuoto | radici-suolo, rami-ponte, liane, tronchi cavi | muschio, felci, foglie larghe, funghi a mensola, fiori luminosi, alberi di luce; rivoli e ninfee | `#1F3A22 #4E7A2E #9BC24A #E9C46A #3FC1B0` | raggi dorati obliqui, foschia verde-oro, spore | tardo pomeriggio dorato |
| 21-30 | Lago degli Annegati | campanile sommerso a metà con una luce dentro | isole, palafitte, passerelle, grotte allagate | canneti, salici morti, ninfee, alberi d'acqua traslucidi; lago a specchio, nebbia bassa | `#1E2B33 #4A5D5A #8FA3A0 #C8D2C4 #D9B25F` | diffusa, sole velato, lanterne lontane | coperto, luna annegata |
| 31-40 | Caldera Bianca | colonna di fiamma azzurra congelata a metà | gradoni del cratere, ponti di ghiaccio, crepacci | alberi di ghiaccio e di brace fredda, licheni rossi; sorgenti turchesi fumanti, cascate gelate, lava | `#EEF3F6 #9CC3D9 #2A2E36 #5FD0FF #C7523A` | sole radente freddo, ciano dal basso | notte stellata con aurora |
| 41-50 | Mare Sepolto | relitto enorme sospeso / scheletro di leviatano tra torri di corallo | plateau, cenge, caverne luminose | coralli, anemoni, alghe; pozze di marea; **il mare sopra la testa** | `#F2A7B5 #F4EDE4 #2FB5B0 #27496D #F6D365` | caustiche, azzurro dall'alto | superficie del mare vista da sotto, un leviatano che passa |
| 51-60 | Pietra che Respira | gigante pietrificato a metà gesto, guglie che respirano | guglie con ponti naturali, canyon, terrazze | alberi pietrificati, alberi elettrici, cristalli; vasche calcaree; **statue di grigi** a mani giunte | `#6E6A63 #A39B8B #3C4A3F #8AD4FF #C9A227` | dura dall'alto, lampi | vortice di tempesta |
| 61-70 | Sole Nero | disco nero con corona luminosa, l'unica luce | isole di roccia a quote diverse, ombre radiali | alberi di vuoto (bordo viola) e alberi di luce bianchi; specchi neri | `#0B0B10 #3A2A52 #F5E6B8 #B8862E #7D7F8C` | controluce costante | disco nero con corona d'oro, stelle di giorno |
| 71-80 | Tempo Rotto | cattedrale spezzata coi frammenti sospesi a metà crollo | macerie-rampa, piani sventrati | alberi carbonizzati con gemma verde, erba di cenere; gocce che risalgono | `#5A5653 #2B2826 #A69A8A #C46A2B #9FB8C8` | sole velato, cenere che cade o sale | cielo in schegge di ore diverse |
| 81-90 | Ventre | cassa toracica colossale con un organo che pulsa | spirale discendente | alberi di vene, villi, polipi, denti-roccia; pozze d'acido | `#5C1F24 #A8434A #E3C9A8 #C9B037 #3CC7B4` | translucenza rossa dal basso | membrana rossa che pulsa |
| 91-100 | Bocca | anelli di denti grandi come torri | gradoni circolari, lingua-ponte | quasi nulla: spine, alberi di vuoto; saliva, vapore | `#120A0C #6B0F1A #D8CFC0 #FF5A36 #4B3B47` | una sola fonte rossa dal fondo | cremisi con stelle e braci che salgono |

**Alberi elementali**: ognuno si irrita se sei dell'elemento che lo minaccia, attacca col suo elemento e fa un dono se gli sei affine.
- di sale (Cripte; si irrita con l'Acqua);
- di luce (Bosco e Sole Nero; si irrita col **Vuoto**);
- d'acqua (Lago; col Fuoco);
- di ghiaccio e brace fredda (Caldera);
- corallo vivo (Mare; col Tuono);
- elettrico (Pietra; con Acqua e Vento);
- di vuoto (Sole Nero e Bocca; col **Sacro**);
- di brace (Selva di Brace; con Gelo e Acqua).

Dettagli in `gola/Docs/SCHEDE_BIOMI.md` e `BIOMA_FUNGHI.md`.

## 9. Struttura dei piani (la logica)

- **100 piani + 101**, a blocchi di 10 con un bioma.
- **Ogni piano è rotondo: tutto il piano è la Gola.**
  - Ci sono 6-10 **affacci** sul vuoto (si vede il fondo, luci sotto), con staccionata sull'orlo.
  - Le stanze e le sezioni stanno sull'anello.
  - Fuori dalle stanze c'è altopiano di roccia piena.
- **Sezioni**: stanze 16×16-32×32 m con porte e tipi (accampamento, 5 aree, uscita), da un catalogo di 88 stanze generate più 30 **fatte a mano** (preferite).
  - Dati in `gola/Content_Raw/Dati/catalogo_*.txt` e `mano_<bioma>.txt`; descrizione in `DUNGEON_SEZIONI.md`.
  - Decisione di Brendon: **piani grossi + stanze fatte a mano + forme per bioma + Gola visibile da dentro + più livelli** (`DECISIONI_13_NOV.md`).
- **Ingresso e uscita**:
  - l'ingresso è **addossato alla parete**; l'uscita è un **buco nella roccia** con la scala che scende e la cornice del bioma (mai in mezzo alla stanza);
  - nel Bosco, nella Caldera, nel Mare e nel Tempo si scende **con la corda** da un affaccio;
  - nella Bocca si scende con l'argano.
- **Chiave del piano**: la porta un mostro, il **portatore della chiave**.
  - Esiste un indizio sul portatore.
  - Dopo 6 minuti senza chiave compaiono le sue **orme**; dopo 25 uccisioni scatta la **pietà**.
  - L'uscita si apre solo con la chiave.
- **Mappa del piano**: c'è una nebbia di guerra. La **cartina** su pergamena si trova nel piano e mostra i simboli e i padroni con corona e nome.
- **Corda di risalita**: compare dopo 600 s o all'apertura dell'uscita. Si risale e **si arriva alla balza delle corde di Soglia**.
- **Pietra del Ritorno**: al piano 1 e ogni 5. Si arriva 2 caselle avanti.
- **Bivacco** ogni 5 piani, **fonte benedetta** ogni 3, **forzieri** con **mimic**.
- **Padroni minori** ogni 5, **padroni** ogni 10, nella loro arena-tana (anche 250 m dal piano). Ci sono anche i **padroni vaganti**.
- **Luoghi fissi**:
  - Soglia;
  - **avamposti** 20,5 (avventurieri, il nome del Lanternaio), 40,5 (Rifugio dei Fonditori, nani), 60,5, 80,5 (**L'Ultima Lanterna**: i sei della squadra di Orwen);
  - **base della setta** al 50;
  - **Velluto** al 69 (niente baratro al centro: è la corte della Regina);
  - **tana di Bakunawa** al 70;
  - **sacrificio di Rahu** al 75;
  - **101** (la culla di sale, il villaggio, Varn).
- **Gravità rotta** in alcuni piani (Mare Sepolto: cadi verso l'alto); la Bocca è la gola vera.
- **Sete**: l'acqua scende col tempo. Erbe, cibo e acqua contano.
- **Grigiore e Vuoto**:
  - il **Vuoto** del giocatore sale nella Gola;
  - il fuoco della piazza lo abbassa, e anche cimitero e giardini (−15 una volta al giorno);
  - al massimo ti fermi, e per il Portatore significa morire e risvegliarsi.

## 10. Soglia: pianta, edifici, vita

- **Forma**: una **conca a imbuto** verso la Gola, come se il buco risucchiasse tutto.
  - Terreno a gradoni, **spirale** di 4 bracci e 4 vicoli che girano verso il centro (riferimento: la spirale di Uzumaki).
  - Il centro della Gola è il punto più basso; attorno le montagne, il bosco di abeti, la campagna.
- **Sull'orlo**:
  - i **Bassifondi** (baracche su palafitte);
  - a **sud** il **Molo dei Discensori**: ponte sul vuoto con l'**argano e la gabbia** (stile Made in Abyss), da dove si scende;
  - a **ovest** la **Balza delle corde**: la gente cala le corde per chi risale, ed è l'arrivo della risalita.
- **Sul punto più alto**: la **Chiesa/Tempio della Fiamma Vigile**, col campanile-faro. Sotto ci sono la Sala della Custodia e la fornace.
- **Edifici** (con interno):
  - Gilda dei Discensori;
  - Tempio;
  - **casa di famiglia**;
  - Fucina di Brannock;
  - Erboristeria di Maud;
  - Locanda del Gradino (con la bisca sul retro);
  - Gendarmeria;
  - Torre della Vigilanza (prigione);
  - Scuola dei Discensori;
  - Stalla;
  - baracca di Sela e Tam e casa di Ghorza (Quartiere degli Esuli);
  - Casa del Peccato;
  - botteghe: alchimista, armaiolo, frecciaio, gioielliere, sarto, guaritore e medico, bacheca ed edicola, rifornimenti.
- **Luoghi aperti con una funzione**:
  - mercato alimentare (cibo);
  - **Mercato Nero** (di notte: negozio, rituale che maledice le armi);
  - arena (ratti);
  - **campo d'addestramento** davanti alla Gilda (15 monete, abilità dell'arma);
  - tiro con l'arco;
  - **cimitero** e giardini (Vuoto −15 al giorno; sotto il cimitero c'è il **covo della setta**);
  - **Stagno del Sale** (si pesca, pontile, barche);
  - **Piazza Reale** (statua di Ardovan sola, il fuoco della piazza);
  - fogne.
- **Vita**:
  - folla di cittadini con un nome;
  - giorno e notte;
  - dicerie dell'oste che cambiano con la profondità raggiunta;
  - battute degli NPC in base a piano, rango, prigione e Grigiore;
  - il re che perquisisce le case con neonati (falsa pista).

## 11. Sistemi di gioco (la logica) — già scritti in C++ nella base

Per ognuno il file sorgente in `gola/Source/LaGola` e il documento in `gola/Docs`.

- **Combattimento** (`GolaCharacter`, `COMBATTIMENTO_NUOVO.md`):
  - alla Wukong: schivata perfetta (0,3 s, rallentamento, critico ×2,2) e affondo dopo la capriola (×1,8);
  - parata, aggancio del bersaglio con camera da duello, anelli rossi di pericolo, micro-fermo all'uccisione;
  - la camera nasconde ciò che copre il giocatore.
- **Modalità rare** L3+R3 (`GolaModi`): Berserk, Furtiva, Attimo Eterno, Tempesta (prende l'elemento a cui il nemico è più debole), Eco (ripete il colpo a metà forza dopo 0,3 s), Sangue Rubato, Santa, Danza delle Lame. **Mossa speciale** L1+R1, che cambia con l'arma.
- **Patto e Tradimento**:
  - il Patto aggiunge l'elemento del tuo karma e ti rende vulnerabile all'opposto;
  - il Tradimento usa l'elemento contrario al karma e ti rende vulnerabile a quello tradito;
  - il karma non cambia.
- **Mani**: le armi a due mani escludono scudo e magia; la magia si usa a una o due mani.
- **Armi alla Dark Cloud** (`GolaGear`, `CATALOGO_ARMI.md`):
  - 15 categorie più gli scudi;
  - 10 linee per categoria ed elemento più la linea 0 dell'arma base;
  - un albero che alterna diramazione ed evoluzione (livelli 1-5);
  - **benedetta o maledetta** (servono Sacro o Vuoto per evolvere; il prete e il losco del Mercato Nero le invertono);
  - **ABS e WHP**, sfere, gemme incastonate;
  - il ramo A dà danno, il ramo B velocità, vampirismo o bonus contro una categoria;
  - l'arco non para ma rotola il 15% e corre il 10% in più;
  - le pistole runiche hanno proiettili limitati.
- **Armature**: 7 posti (Elmo, Corpo, Guanti, Stivali, Anello ×2, Amuleto) con resistenze elementali; solo incastonature, niente evoluzione.
- **Abilità alla Cyberpunk**: 5 attributi con fasce 4/9/15/20; alberi con le modalità; costellazioni dei talenti alla Skyrim.
- **Menu**:
  - C = Personaggio (corpo vero, alla Cyberpunk);
  - I = Inventario;
  - L = Bestiario e cartina;
  - Fucina (Ripara, Incastona, Evolvi);
  - negozi con schede Compra e Vendi.
- **Gilda**: esami di promozione F→S con limite di piano (F 1-5, E 8, D 10, C 15, B 20, A 30, S tutti); missioni con storia (16 storie, 8 committenti); compagni di discesa dal rango C.
- **Missioni secondarie**: `QUEST_SECONDARIE.md`. **Diario** del Lanternaio: 19 pagine.
- **Creatore del personaggio** con corpo, volto, capelli e tratti dei popoli; **salvataggi** dopo la creazione, alla discesa e all'uscita, con copia di sicurezza.
- **Prove automatiche** (`GolaTest`):
  - collaudo con 137 prove (137/137 il 1° dicembre);
  - partita automatica (`-partita`);
  - camminata da umano (`-camminata`);
  - foto (`-foto`, `-fotozona`, `-fotomostro`);
  - osservatore e sentinella delle prestazioni.

## 12. Tabella dei nomi (EIDOLON → La Gola: vince La Gola)

| EIDOLON | La Gola |
|---|---|
| Aetheryon | **Varnhal** |
| Valdris | **Soglia** |
| Abyss | **la Gola** |
| Kael Veyr | **il Portatore** (protagonista, nome scelto dal giocatore) |
| Darius / Elara | **Isaia / Eva** |
| Lyra | **Mira** |
| Noah | **Abel** |
| Guild | **Gilda dei Discensori** |
| giganti / titani degli dei | rimandati al **seguito** (idea di Brendon da tenere) |
| compagni EIDOLON | da **proporre** a Brendon come Discensori della Gilda |

I nomi dei file già fatti da Simone (`SM_Veyr_*`, `valdris_*`) possono restare: nel gioco si chiamano con i nomi della Gola.

## 13. Regole tecniche degli asset

- **Unità**: metri, scala reale; **origine alla base**, centrata; **+X avanti**, Z in alto.
- **FBX** (binario), con collisione semplice come `UCX_<nome>` per le mesh statiche.
- **Creature riggate**: uno scheletro per famiglia di forme (bipede compatibile Mixamo, quadrupede, serpente, volante); animazioni minime: idle, cammina, corre, 2-3 attacchi, colpito, muore (in più: ruggito, balzo). Nomi delle clip `A_<Nome>_<Ruolo>`.
- **Poligoni**: mostri comuni 15-40k triangoli, padroni 40-100k, edifici 20-80k, oggetti piccoli sotto 5k. Il PC di prova ha una GTX 1660 Ti e 16 GB di RAM.
- **Texture**: PBR BaseColor, Normal (DirectX), ORM (Occlusione, Ruvidità, Metallo), 2048 px (4096 solo per i padroni). PNG.
- **Modulari** (kit dei biomi): griglia di 4 m.
- Ogni modello ha `anteprima.png` e `scheda.md` (ID di `ASSET.md`, misure, triangoli, ossa, clip, licenza). **Solo opere originali o CC0.**
