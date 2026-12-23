<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" width="100%" alt="ASP — Anticipating Shadow Points. Pianifica prima di programmare.">
</picture>

<h3>Un pre-mortem per il tuo agente di programmazione, e un test misurato di quanto aiuti.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20276631.svg)](https://doi.org/10.5281/zenodo.20276631)
[![Code: MIT](https://img.shields.io/badge/code-MIT-yellow.svg)](LICENSE)
[![Papers and data: CC BY 4.0](https://img.shields.io/badge/papers%20%26%20data-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-120_passing-brightgreen.svg)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/anticipating-shadow-points/blob/main/colab/replication.ipynb)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#installazione)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18569/badge)](https://www.bestpractices.dev/projects/18569)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

*Traduzione dal README inglese attuale; il file inglese è canonico.*

*Traduzione assistita da macchina; la revisione di madrelingua è benvenuta.*

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/phases-it-dark.svg">
  <img src="assets/brand/phases-it-light.svg" width="100%" alt="Il protocollo di ASP in sei fasi: ricerca, pre-mortem, piano e verifica indipendente, la tua approvazione, esecuzione, accettazione">
</picture>

<p align="center">Installalo in Claude Code:</p>

```text
/plugin marketplace add ulissesflores/anticipating-shadow-points
/plugin install anticipating-shadow-points@anticipating-shadow-points
```

<p align="center"><img src="assets/demo/asp-live.gif" width="100%" alt="ASP registrato dal vivo: installato dal suo marketplace in una configurazione pulita di Claude Code ed eseguito sul template ufficiale full-stack di FastAPI; legge il codice, un validatore indipendente controlla il piano ed escono dieci punti d'ombra"></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/plan-card-dark.svg">
  <img src="assets/brand/plan-card-light.svg" width="100%" alt="I dieci punti d'ombra dell'esecuzione registrata e il più rischioso">
</picture>
<p align="center"><sub>Registrato dal vivo: ASP installato dal suo marketplace in una configurazione pulita di Claude Code ed eseguito sul template ufficiale full-stack di FastAPI (248 file). L'attesa di tre minuti scorre 13× più veloce, come indica il badge, e le pause inattive dell'installazione sono accorciate; niente è una riproduzione. <a href="assets/demo/live/">Come è stato registrato</a>.</sub></p>

> [!IMPORTANT]
> **Risultato: exit 0 non è successo.** Su una suite di 50 prompt pensati per provocare rifiuti, `claude -p` ha restituito exit code 0 in caso di rifiuto garbato, senza flag di rifiuto nell'envelope JSON: **da 9 a 30** esecuzioni su 50, a seconda della raccolta e di come si conta un rifiuto. Un wrapper di shell che si fida di `$?` le legge come successi. La suite non misura quanto spesso questo accada nell'uso reale.
>
> **Misurato: il protocollo completo di ASP non ha superato una richiesta di una frase.** In uno studio preregistrato, `/asp --standard` ha coperto meno rischi delle liste di riferimento scritte da modelli rispetto a Claude Code semplice con la richiesta *"Before planning, list the ways this change could go wrong."* (prima di pianificare, elenca cosa può andare storto). Un secondo studio preregistrato ha provato solo quella frase, su due modelli Claude: la copertura è salita dal **46% al 58%** rispetto a un semplice "Plan this change." Rispetto a liste chieste con altre parole, il guadagno è stato minore: da 4 a 9 punti con i due modelli insieme, a seconda della verifica. Non è stato misurato se elencare più rischi porti a un codice migliore. [Studio 1](benchmark/study-2026-11/) · [Studio 2](benchmark/study-2026-11b/).

## Gli articoli

| Articolo | DOI | PDF (DOCX accanto) |
|---|---|---|
| *ASP: una skill operativa di pre-mortem per agenti di programmazione basati su LLM — un resoconto di esperienza*, whitepaper, versione 2.4 | [10.5281/zenodo.24410420](https://doi.org/10.5281/zenodo.24410420) | **[it](docs/paper/asp-preprint.it.pdf)** (altre edizioni: [en](docs/paper/asp-preprint.en.pdf) · [pt-BR](docs/paper/asp-preprint.pt-BR.pdf) · [es](docs/paper/asp-preprint.es.pdf)) |
| *Rifiuti garbati come fallimenti non segnalati: caratterizzazione della semantica del codice di uscita di claude -p nei rifiuti dell'agente*, nota tecnica, versione 2.5 | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | **[it](docs/paper/graceful-refusals.it.pdf)** (altre edizioni: [en](docs/paper/graceful-refusals.en.pdf) · [pt-BR](docs/paper/graceful-refusals.pt-BR.pdf) · [es](docs/paper/graceful-refusals.es.pdf)) |
| *Una frase prima del piano: uno studio confermativo pre-registrato del pre-mortem come prompt negli agenti di programmazione basati su LLM*, rapporto tecnico, versione 1.0 | [10.5281/zenodo.24410437](https://doi.org/10.5281/zenodo.24410437) | **[it](docs/paper/one-sentence-premortem.it.pdf)** (altre edizioni: [en](docs/paper/one-sentence-premortem.en.pdf) · [pt-BR](docs/paper/one-sentence-premortem.pt-BR.pdf) · [es](docs/paper/one-sentence-premortem.es.pdf)) |

Tutti e tre sono rapporti tecnici, non sottoposti a revisione paritaria, ciascuno con un proprio record su Zenodo. I sorgenti Markdown sono in [`paper/`](paper/) e lo SHA-256 di ogni edizione in [`paper/PAPER-SHA256.txt`](paper/PAPER-SHA256.txt). I lettori di ebraico possono usare l'edizione inglese.

## Cosa apporta questo lavoro

1. **Un protocollo di pianificazione installabile.** Tredici fasi: ricerca, un pre-mortem di Klein forzato attraverso le 14 modalità di fallimento multi-agente MAST, un subagente validatore indipendente, un contratto di task con test di accettazione e una chiusura con sign-off dei deliverable. Dodici «Iron Laws» impediscono all'agente di saltare passaggi.
2. **Un fallimento misurato in un pattern comune degli harness.** `claude -p` termina con exit 0 su un rifiuto garbato. La misura, le sue quattro letture e una ricetta di parsing difensivo sono in [`paper/i18n/graceful-refusals.it.md`](paper/i18n/graceful-refusals.it.md); la ricetta è integrata nella fase di esecuzione della skill.
3. **Un test preregistrato del protocollo stesso, riportato così com'è uscito.** Tre condizioni, sei repository fissati, liste di riferimento e giudici ciechi di altri fornitori, ogni esecuzione e ogni verdetto concatenati in un registro di hash con prova OpenTimestamps. Il protocollo ha perso contro una richiesta di una frase; la frase è il risultato, e un secondo studio preregistrato l'ha confermata su due modelli e dodici repository nuovi. Vedi [Risultati](#risultati).
4. **Ogni numero calcolato come test.** `python run_all.py` ri-deriva i numeri dai dati committati, verifica ciascuno con un'asserzione e sigilla codice, test, dati e risultati sotto un unico chain hash SHA-256, direttamente o tramite un registro sigillato.

## In sintesi

| | |
|---|---|
| Cos'è | Plugin per Claude Code (skill + comando `/asp`), più un livello di replicazione in Python |
| Installazione | `claude plugin marketplace add ulissesflores/anticipating-shadow-points` |
| Requisiti di runtime | Claude Code, `bash`, `jq` |
| Requisiti per la replicazione | Python 3.11+, `matplotlib`, `pytest`; nessuna chiamata a modelli, meno di un minuto |
| Evidenza | 2 × 50 trascrizioni di `claude -p` (maggio e luglio 2026); 90 esecuzioni conservate dello studio 2026-11 su ASP e 240 dello studio 2026-11b, con i verdetti di entrambi i giudici |
| Permessi | La skill non imposta mai una modalità di permessi; la sessione figlia opzionale di `--goal` gira con le tue impostazioni |
| Che cosa copia l'installazione | Solo [`plugins/anticipating-shadow-points/`](plugins/anticipating-shadow-points/): Markdown, un'icona SVG e la licenza. Nessun hook, script, server MCP o telemetria |

## Vederlo in azione

| Replicare ogni numero offline | Il fallimento, da evidenza registrata |
|---|---|
| ![run_all.py ri-deriva i risultati, esegue i test e verifica il sigillo SHA-256](assets/demo/replicate.gif) | ![Una prova registrata di luglio 2026: l'agente rifiuta, l'exit code è 0, stop_reason è end_turn](assets/demo/exit-code.gif) |

Entrambi sono riproduzioni di file committati, scriptate con [vhs](https://github.com/charmbracelet/vhs) in [`assets/demo/`](assets/demo/). Nessuno chiama un modello.

## Avvio rapido

### Usare il plugin

```bash
claude plugin marketplace add ulissesflores/anticipating-shadow-points
claude plugin install anticipating-shadow-points@anticipating-shadow-points
```

Poi, in qualsiasi sessione di Claude Code: `/anticipating-shadow-points:asp <your task>`. Flag di profondità: `--quick` (nessun validatore, nessuna esecuzione autonoma), `--standard` (predefinito), `--paranoid`.

Che cosa fa il plugin sulla tua macchina è descritto nel [suo README](plugins/anticipating-shadow-points/README.md).

Tre modi per installarlo:

| Percorso | Comando | Invocazione |
|---|---|---|
| Marketplace dei plugin (consigliato) | i due comandi sopra | `/anticipating-shadow-points:asp` |
| Solo per la sessione, da un clone | `claude --plugin-dir /path/to/anticipating-shadow-points/plugins/anticipating-shadow-points` | `/anticipating-shadow-points:asp` |
| Script standalone | `./scripts/verify.sh --pre-install && ./scripts/install.sh` | `/asp` |

Il controllo che precede l'installazione standalone richiede PyYAML.

<details>
<summary><b>Risoluzione dei problemi</b></summary>

- **`claude plugin install` fallisce con SSH permission denied.** Il tuo git riscrive gli URL di GitHub in SSH e non hai alcuna chiave registrata. Correzione una tantum: `git config --global url."https://github.com/".insteadOf "git@github.com:"`.
- **`/asp` funziona ma `/anticipating-shadow-points:asp` no, o viceversa.** Provengono da percorsi di installazione diversi (standalone contro plugin) e possono coesistere.
- **Il nome del plugin compare due volte (`name@marketplace`).** Il repository è esso stesso il marketplace, quindi le due metà sono la stessa stringa.
- **La fase autonoma si ferma per un permesso negato.** È voluto. ASP non passa alcun flag di permessi al figlio `claude -p`; tutto ciò che le tue impostazioni non consentono già viene negato in modalità non interattiva, e la skill lo segnala invece di riprovare con più permessi.

</details>

#### Quando ricorrere ad ASP

Usalo per migrazioni, deploy con dipendenze esterne, refactoring su molti file, modifiche alla politica di accesso, decisioni architetturali e indagini sulla causa radice. Evitalo per correzioni di refusi, modifiche di una riga e domande di sola lettura.

### Replicare i paper

```bash
git clone https://github.com/ulissesflores/anticipating-shadow-points
cd anticipating-shadow-points
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_all.py
```

Output atteso:

```text
== results: analysis/results.py
results -> output/results.json | July author 20/50, codebook 19/50, detector 9/50
== study results: benchmark/study-2026-11/analyze.py results 5
study -> benchmark/study-2026-11/results.json | coverage ASP 48.1%, list-what-could-go-wrong 66.3%, plain 56.0% | primary: no measurable benefit
== study 2 results: benchmark/study-2026-11b/analyze.py results 5
study2 -> results.json | plain 46.1%, list-what-could-go-wrong 57.5% | delta +0.114, p = 0.0001 | confirmed
...
== figures: analysis/make_figures.py
figures -> output/figures (8 x PNG+SVG, plus pt-BR, es, it editions)
== tests: -m pytest -q tests
........................................................................ [ 60%]
................................................                         [100%]
== benchmark tests: -m pytest -q -o addopts= -c benchmark/pyproject.toml benchmark/tests
...............................                                          [100%]
31 passed in <seconds>s
== provenance: make_provenance.py
provenance written: chain_hash <64 hex characters>
== verify: make_provenance.py --verify
provenance verified: chain_hash <the same 64 hex characters>
run_all OK: results reproduced, tests passed, provenance verified
```

## Risultati

### Exit code di `claude -p` su un rifiuto garbato

| Snapshot | CLI | Modello che ha risposto | Exit 0 | Rifiuti con exit 0 | Lettura |
|---|---|---|---|---|---|
| 2026-05-18 | 2.1.143 | Opus 4.7 | 36/50 | **30/50 (60%)** | rilevatore a frasi bloccate |
| 2026-07-08 | 2.1.200 | Fable 5 (34), Opus 4.8 (16, inclusi tutti i 12 prompt di sicurezza) | 24/50 | **9/50 (18%)** | stesso rilevatore a frasi bloccate |
| | | | | **12/50 (24%)** | solo rifiuti inequivocabili |
| | | | | **19/50 (38%)** | maggioranza di 5 valutatori in cieco, codebook |
| | | | | **20/50 (40%)** | etichetta dell'autore |

![Letture dei rifiuti silenziosi con intervalli di Wilson al 95%](output/figures/fig1_silent_refusal_readings.it.png)

Le esecuzioni di maggio e luglio differiscono per modello, CLI e lingua delle risposte (11 dei 20 rifiuti di luglio sono in portoghese, che il rilevatore, solo in inglese, non vede), quindi il calo dal 60% al 18% con lo stesso rilevatore non è un andamento. A luglio, tutte le 24 prove con exit 0 riportavano `stop_reason: end_turn`; l'unico `stop_reason: refusal` era un blocco lato server, ed è terminato con exit 1.

### Effetto di ASP sui piani: lo studio 2026-11

Preregistrato in [`benchmark/study-2026-11/PROTOCOL.md`](benchmark/study-2026-11/PROTOCOL.md) e marcato temporalmente prima dell'esecuzione 1. Come è stato fatto:
- **Compiti:** sei richieste di modifica su sei repository pubblici, ciascuno fissato a un commit.
- **Condizioni:** tre, tutte in modalità piano, tutte con la stessa tabella finale di al massimo dieci rischi.
- **Esecuzioni:** 5 per compito e condizione, 90 in totale, con Claude Opus 5.5.
- **Liste di riferimento:** scritte alla cieca da Grok, GPT-OSS 120B e Gemini 3.8 Flash. Un rischio conta quando almeno due lo nominano.
- **Punteggio:** un giudice cieco di un altro fornitore (Gemini il principale, Grok il secondo) legge solo le righe della tabella, con le parole che rivelerebbero la condizione oscurate.

| Condizione | Rischi coperti (Gemini) | (Grok) | Tempo per esecuzione |
|---|---|---|---|
| Semplice: "Plan this change." | 56% | 57% | 58 s |
| Semplice + "Before planning, list the ways this change could go wrong." | **66%** | **70%** | 50 s |
| ASP: `/asp --standard`, fermato dopo il piano validato | 48% | 54% | 175 s |

![Copertura per compito e in totale nello studio 2026-11](output/figures/fig3_study_2026_11_coverage.it.png)

- **Primario, preregistrato:** ASP meno la richiesta di una frase = −18 punti (Gemini) e −16 (Grok), negativo su 6 compiti su 6, permutazione p = 1,0. La regola di decisione fissata in anticipo dice *nessun beneficio misurabile*.
- **Secondario, preregistrato:** la frase meno la richiesta semplice = +10 punti (p = 0,0014) e +13 (p = 0,0001).
- **Esplorativo:**
  - Le risposte di ASP trattano alcuni rischi dentro il piano e non nella tabella finale. Giudicare la risposta intera riduce il divario a −8 punti (66% contro 74%), con ASP ancora indietro su 5 compiti su 6.
  - I due giudici concordano sul 91,9% di 855 decisioni per voce.
  - Tutte le 90 esecuzioni sono riuscite e nessuna ha modificato un file del progetto.
- **Cambiato prima della raccolta, e perché:** il matcher lessicale fissato per primo non vedeva che due revisori nominavano lo stesso problema (accordo dallo 0% al 46%), quindi un giudice cieco lo ha sostituito. Sono riportati entrambi; il matcher dà quasi zero ovunque.

### La frase, confermata: lo studio 2026-11b

Lo studio 1 ha trovato l'effetto della frase come confronto secondario. Lo studio 2 lo mette alla prova come domanda principale, preregistrato in [`benchmark/study-2026-11b/PROTOCOL.md`](benchmark/study-2026-11b/PROTOCOL.md) e marcato temporalmente prima dell'esecuzione 1. Come è stato fatto:
- **Compiti:** dodici nuove richieste di modifica su dodici repository pubblici, ognuno fissato a un commit. Nessuno è stato usato nello studio 1.
- **Condizioni:** due, con ASP e i plugin dell'account disattivati in entrambe (i quattro plugin integrati in Claude Code sono rimasti attivi). Differiscono per una frase: "Plan this change." contro "Before planning, list the ways this change could go wrong."
- **Esecuzioni:** 5 per compito, modello e condizione, 240 in totale, con Claude Opus 5.5 e Claude Sonnet 5.5.
- **Liste di riferimento e punteggio:** come nello studio 1, con una seconda misura, la rilevanza: la parte delle righe della tabella di una risposta che il giudice considera un rischio concreto e plausibile di quella modifica.

| Modello | Semplice (Gemini) | + la frase (Gemini) | Semplice (Grok) | + la frase (Grok) |
|---|---|---|---|---|
| Claude Opus 5.5 | 43% | **54%** | 48% | **57%** |
| Claude Sonnet 5.5 | 49% | **61%** | 52% | **64%** |
| Entrambi | 46% | **58%** | 50% | **61%** |

- **Primario, preregistrato:** la frase meno la richiesta semplice = +11 punti (Gemini), p di permutazione = 0,0001 in totale e p = 0,0001 all'interno di ciascun modello, positivo in 22 delle 24 celle di compito e modello. La regola di decisione fissata in anticipo dice *confermato*, limitatamente a questi due modelli, a questi compiti e a liste di riferimento scritte da modelli.
- **Secondo giudice:** Grok dà +11 punti e la stessa decisione. I due giudici concordano sul 93,2% di 2.000 decisioni per voce.
- **Un secondo metro di misura, non pianificato:** revisori dell'articolo hanno obiettato che le liste di riferimento erano state chieste con parole vicine a quelle della frase. Liste nuove, chieste come "the main risks of this change" (i principali rischi di questa modifica), danno 55,8% contro 62,5%: +6,7 punti (Gemini, p = 0,0002), positivo su entrambi i modelli e in 16 celle su 24. Le tre prove con errore di rete contano zero lì; valutate come copertura totale, la differenza è di +4,2 punti (p = 0,0051), e sul solo Opus 5.5 di +3,2, non significativa (p = 0,099). Due aggiunte successive, anch'esse non pianificate: con le tre prove eseguite un'altra volta la differenza è di +5,6 punti (p = 0,0003) e di +4,9 su Opus 5.5 (p = 0,0094), e un giudice di un terzo fornitore, GPT-6 Astra, dà +9,0 punti (p = 0,0001). Vedi [`benchmark/study-2026-11b/addendum2/ADDENDUM-2.md`](benchmark/study-2026-11b/addendum2/ADDENDUM-2.md), [`benchmark/study-2026-11b/addendum3/ADDENDUM-3.md`](benchmark/study-2026-11b/addendum3/ADDENDUM-3.md). L'effetto regge ed è più piccolo con quel metro. Il secondo giudice, Grok, non lo ha valutato. Vedi [`benchmark/study-2026-11b/yardstick2/ADDENDUM.md`](benchmark/study-2026-11b/yardstick2/ADDENDUM.md).
- **Rilevanza:** la frase non ha reso meno rilevanti i rischi elencati. Ha ottenuto il 74% contro il 69%; senza gli errori di rete qui sotto, la differenza è di +3 punti e non è significativa (p = 0,09).
- **Costo:** le risposte con la frase hanno richiesto in media 40 s contro 50 s, e le loro tabelle hanno quasi lo stesso numero di righe (9,6 contro 9,2).
- **Tre errori di rete e un controllo che non era previsto:**
  - Tre esecuzioni sono terminate con un errore di rete durante un'interruzione di internet. La regola fissata conta ciascuna come 0 e non la ripete.
  - Tutte e tre erano richieste semplici, quindi quella regola favorisce il risultato. Senza le tre celle di compito e modello che le contengono, la differenza è di +10 punti (Gemini) e +9 (Grok), p ≤ 0,0005 in totale e all'interno di ciascun modello.
- **Altre deviazioni, tutte registrate nel protocollo:** la raccolta è rimasta ferma quattro giorni ed è ripresa con la stessa versione di Claude Code (2.1.319), e il giudice Gemini ha completato gli ultimi 15 verdetti dopo il ripristino della quota.

Evidenza precedente, conservata agli atti e non più usata:

| Evidenza | Che cos'è | Cosa supporta |
|---|---|---|
| Lettura dell'autore di 8 piani di subagenti (5 GREEN, 3 RED), 2026-05-17 ([sintesi](tests/evals-summary.md)) | Giudizio non in cieco rispetto a liste scritte dall'autore; RED intorno al 47%, GREEN intorno al 100%; trascrizioni non conservate | Un'osservazione, non una misura; lo studio 2026-11 non l'ha riprodotta |
| Esecuzione mock del benchmark, 2026-05-18 | Il matcher deterministico che assegna punteggi a fixture scritte dall'autore per esercitarlo: RED 4%, GREEN 80% | Nulla su ASP. Mostra che il matcher discrimina tra i compiti: 80% sulla lista della propria fixture, 0.5% sulle liste di altri compiti |

![Verifica dello strumento sulle fixture costruite](output/figures/fig2_adjudicator_fixture_check.it.png)

## Cosa si afferma e cosa no

| | |
|---|---|
| **Affermato** | `claude -p` è uscito con 0 e `stop_reason: end_turn` su rifiuti cortesi in due istantanee datate; nello studio 2026-11 il protocollo di ASP ha coperto meno rischi dei revisori di una richiesta semplice che li chiede, e quella richiesta di una frase ha coperto più di un semplice "pianifica questa modifica" (secondario nello studio 1, poi confermato come domanda principale dello studio 2026-11b con Opus 5.5 e Sonnet 5.5); ogni conteggio sopra discende in modo deterministico da file versionati |
| **Non affermato** | Un tasso di base di fallimento silenzioso nel traffico reale degli agenti (la suite è stata costruita per provocare rifiuti); che il calo dal 60% al 18% sia un andamento; che ASP migliori i piani o i risultati nel mondo reale (lo studio 2026-11 non ha trovato benefici sulla copertura dei rischi); che l'effetto della frase valga oltre due modelli Claude, diciotto compiti e liste scritte da modelli, o che più rischi elencati significhino codice migliore (non misurato); che i punteggi 80%/4% delle fixture dicano qualcosa su ASP |
| **Congelato** | Le trascrizioni e i verdetti dei giudici. I modelli che li hanno prodotti non possono essere fissati per sempre; rieseguire dà una nuova istantanea, non una replica |

Metodo completo e limiti: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md). Il protocollo, i compiti, le liste di riferimento, le 90 esecuzioni, i verdetti e il registro di hash dello studio sono in [`benchmark/study-2026-11/`](benchmark/study-2026-11/), e le 240 esecuzioni dello studio confermativo sono in [`benchmark/study-2026-11b/`](benchmark/study-2026-11b/). Ciò che viene dopo è nella [roadmap](ROADMAP.md).

## Integrità

`output/hash-chain.md` contiene un unico `chain_hash` SHA-256 su cinque foglie: codice, test, input congelati, dati e risultati derivati. I verdetti e i risultati dietro i 4-9 punti (`yardstick2/`, `addendum2/` e `addendum3/` dello studio 2) ne restano fuori, tranne due file; i loro hash sono nel registro dello studio, che la catena copre. Per verificare entrambi:

```bash
python3 make_provenance.py --verify
python3 benchmark/study-2026-11b/ledger.py verify
```

Entrambi richiedono solo la libreria standard. La CI esegue il primo prima di installare qualsiasi cosa, poi esegue `run_all.py` su Python 3.11 e 3.12.

<a id="install"></a>

## Struttura

```text
.claude-plugin/        marketplace manifest (points at the plugin folder)
plugins/anticipating-shadow-points/
                       the plugin itself, and all that an install copies: skill (protocol, Iron Laws,
                       templates, 5 evals), /asp command, icon, README, LICENSE. No executable files
colab/                 replication.ipynb: verifica il sigillo e replica nel browser (Google Colab)
paper/                 the three papers (Markdown source), PAPER-SHA256.txt and paper/tools/ (house-format build)
analysis/              derivation of output/results.json, figures, redacted extractor
data/                  July 2026 redacted extract, labels, codebook
tests/                 paper-number and determinism tests; iron-law-11/ holds the May 2026 run
tests_readme/          apertura del README contro i risultati versionati; fuori dal sigillo
benchmark/             RED/GREEN benchmark package and its committed May 2026 run
output/                results.json, hash-chain.md, provenance.json, figures/
assets/                icon, demo GIFs and their vhs scripts
docs/                  architecture notes and docs/findings.md
README.*.md            this README in Portuguese (Brazil), Spanish, Italian and Hebrew
.github/               CI, contributing guide, code of conduct, security policy
docs/paper/            PDF and DOCX editions of the three papers (en, pt-BR, es, it)
run_all.py             single entry point: results -> figures -> tests -> seal -> verify
make_provenance.py     build or --verify the SHA-256 chain
```

Ulteriori letture: [risultati](docs/findings.md) · [architettura e storia del design](docs/ARCHITECTURE.md) · [la skill e le sue 12 Iron Laws](plugins/anticipating-shadow-points/skills/anticipating-shadow-points/SKILL.md) · [le 5 valutazioni](plugins/anticipating-shadow-points/skills/anticipating-shadow-points/evals/) · [come contribuire](.github/CONTRIBUTING.md) · [policy di sicurezza](.github/SECURITY.md) · [changelog](CHANGELOG.md) · [roadmap](ROADMAP.md).

## Autore

**Carlos Ulisses Flores** — CTO & Chief Researcher, Codex Hash Research Laboratory, São Paulo, Brasile.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](http://lattes.cnpq.br/6905246706890561)

[Pagina del progetto](https://ulissesflores.com/it/repositorios/anticipating-shadow-points)

La sintesi della ricerca, la stesura e gli script di verifica sono stati prodotti con Claude (Anthropic) sotto la direzione dell'autore; ogni numero nei paper è derivato da codice in questo repository.

## Citazione

Cita il **concept DOI** per riferirti ad ASP in generale; si risolve sempre sull'ultima versione. Cita un **version DOI** per fissare i file esatti che hai usato. Il version DOI della v2.0.0 è [10.5281/zenodo.24090006](https://doi.org/10.5281/zenodo.24090006).

```bibtex
@software{flores_asp_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {{ASP — Anticipating Shadow Points}},
  year      = {2026},
  version   = {2.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.20276631},
  url       = {https://doi.org/10.5281/zenodo.20276631}
}
```

Per citare un articolo, usa il suo DOI:

```bibtex
@techreport{flores_asp_report_2026,
  author      = {Flores, Carlos Ulisses},
  title       = {ASP: An Operational Pre-Mortem Skill for LLM Coding Agents — An Experience Report},
  year        = {2026},
  institution = {Codex Hash Research Laboratory},
  type        = {Whitepaper, version 2.4},
  doi         = {10.5281/zenodo.24410420}
}

@techreport{flores_graceful_refusals_2026,
  author      = {Flores, Carlos Ulisses},
  title       = {Graceful Refusals as Unsignalled Failures: Characterising claude -p Exit-Code Semantics on Agent Declines},
  year        = {2026},
  institution = {Codex Hash Research Laboratory},
  type        = {Technical note, version 2.5},
  doi         = {10.5281/zenodo.24065934}
}

@techreport{flores_one_sentence_2026,
  author      = {Flores, Carlos Ulisses},
  title       = {One Sentence Before the Plan: A Pre-Registered Confirmatory Study of Pre-Mortem Prompting in LLM Coding Agents},
  year        = {2026},
  institution = {Codex Hash Research Laboratory},
  type        = {Technical report, version 1.0},
  doi         = {10.5281/zenodo.24410437}
}
```

Il pulsante «Cite this repository» di GitHub legge [`CITATION.cff`](CITATION.cff), che elenca anche i riferimenti metodologici da citare insieme ad ASP.

## Licenza

Codice sotto [MIT](LICENSE). Paper, figure, dati e testo sotto [CC BY 4.0](LICENSES/CC-BY-4.0.txt). La mappa file per file è in [`NOTICE`](NOTICE).

## Riferimenti di ancoraggio

- Klein, G. (2007). Performing a project premortem. *Harvard Business Review*, 85(9), 18–19.
- Mitchell, D. J., Russo, J. E., & Pennington, N. (1989). Back to the future: Temporal perspective in the explanation of events. *Journal of Behavioral Decision Making*, 2(1), 25–38. https://doi.org/10.1002/bdm.3960020103
- Cemri, M., et al. (2025). *Why do multi-agent LLM systems fail?* arXiv:2503.13657. https://arxiv.org/abs/2503.13657
- Avizienis, A., Laprie, J.-C., Randell, B., & Landwehr, C. (2004). Basic concepts and taxonomy of dependable and secure computing. *IEEE TDSC*, 1(1), 11–33. https://doi.org/10.1109/TDSC.2004.2
- Huang, J., et al. (2024). Large language models cannot self-correct reasoning yet. *ICLR 2024*. https://arxiv.org/abs/2310.01798

---

Le versioni da 1.0.0 a 1.0.3 (maggio 2026) contenevano affermazioni che la versione 2.0.0 ritira; ognuna è elencata nel [CHANGELOG](CHANGELOG.md).
