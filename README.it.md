<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="ulissesflores-research: 6 repository pubblici e 4 DOI di Zenodo, ciascuno confrontato con la propria fonte il 2026-12-22." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Dove è pubblicata la ricerca: 6 repository pubblici e 4 DOI di Zenodo, ciascuno confrontato con la propria fonte il 2026-12-22.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

![licenza: CC BY 4.0](https://img.shields.io/badge/licenza-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOI verificati 4/4](https://img.shields.io/badge/DOI%20verificati-4%2F4-0f766e)
![istantanea 2026-12-22](https://img.shields.io/badge/istantanea-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Risultato.** Il **2026-12-22** questo indice elenca **6** repository pubblici, **4** dei quali con DOI di Zenodo. Ciascuno dei **4** DOI ha rimandato a un record di Zenodo il cui titolo è quello registrato in [`papers.json`](papers.json). I record sono depositi di software, non articoli; in **3** dei 4 il creatore è l'autore di questo indice, e l'altro, un'edizione del software di origine, indica come creatore l'autore del software originale. Il repository contiene **1** spazio di lavoro di articolo, che rimanda a **1** repository.

> [!WARNING]
> **Un'istantanea, non un feed.** I campi di Zenodo e GitHub in `papers.json` sono stati letti il 2026-12-22 e nulla qui li aggiorna. I record ricevono nuove versioni e i repository cambiano nome: per rileggere i DOI, esegui `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="6 repository pubblici collegati da questo indice, 5 in evidenza nel README; 4/4 DOI di Zenodo elencati qui, ciascuno rimandava a un record il 2026-12-22; 3/4 record DOI con l'autore di questo indice come creatore; l'altro indica come creatore l'autore del software originale; 1 spazio di lavoro di articolo in questo repository; rimanda a 1 repository" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

**Articolo:** questo repository non ha un articolo proprio. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) è uno spazio di lavoro riservato al materiale del manoscritto; oggi contiene un README e un changelog vuoto, e rimanda al repository [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), che si descrive come uno studio di simulazione preregistrato, con esecuzioni sigillate e un articolo in inglese e portoghese. Questo indice non elenca alcun DOI per quel repository.

## Il contributo di questo repository

1. **Un unico elenco delle sedi in cui il lavoro è pubblicato.** 6 repository pubblici (5 in evidenza, 1 collegato solo dallo spazio di lavoro di articolo) e 4 DOI di Zenodo, nella tabella qui sotto e in [`papers.json`](papers.json), che un programma può leggere.
2. **Ogni DOI verificato sulla sua fonte.** Per ciascuno dei 4 DOI, `papers.json` registra il titolo, la versione, la data di pubblicazione, il tipo di risorsa e i creatori indicati da Zenodo il 2026-12-22; doi.org è stato interrogato per lo stesso DOI e ha restituito lo stesso titolo. `scripts/check_index.py --online` interroga di nuovo doi.org, i record di Zenodo e i repository di GitHub e segnala ogni campo che differisce.
3. **Una divergenza tra testo e dati fa fallire un test.** I numeri delle immagini e dei cinque README sono letti da `papers.json` e verificati da [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); ogni repository ha una riga nella tabella dei risultati, con il suo DOI quando ne elenca uno, e tutti i DOI e i link ai repository di questo README devono figurare in `papers.json`. L'opzione `--online` verifica se `papers.json` coincide ancora con le fonti.

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Registrazione del terminale: python3 -I scripts/check_index.py elenca ogni DOI dell'indice con repository, versione e data, termina con una riga che dice index consistent, poi i test passano" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## In sintesi

|  |  |
|---|---|
| Ambito | articoli, artefatti software e materiali destinati alle release; nessun dataset è elencato |
| Linee di ricerca | sistemi e strumenti di IA; simulazione e sistemi complessi; resilienza ciberfinanziaria; infrastruttura software accademica |
| Modello operativo | un indice qui; l'implementazione, i test e le release si trovano in ciascun repository collegato |
| Repository collegati | 6 (5 in evidenza, 1 collegato solo dallo spazio di lavoro di articolo) |
| DOI di Zenodo elencati | 4, tutti DOI di versione (i DOI che raggruppano tutte le versioni sono in `papers.json`), tutti di tipo software |
| Spazi di lavoro di articolo | 1 |
| Istantanea | 2026-12-22 |
| Codice | `scripts/` e `tests/`: Python 3.10+; basta la libreria standard, e un test usa anche Pillow, se installato |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # offline: confronta papers.json con questo README
python3 -I scripts/check_index.py --online   # interroga anche doi.org per ogni DOI
python3 -m unittest discover -s tests        # le immagini e i cinque README
```

Output atteso della verifica offline:

```text
[OK] 10.5281/zenodo.18343438  repo2llm  v0.1.1  2026-01-22  software
[OK] 10.5281/zenodo.19244059  mit508-techgrowth-des  v1.0.0  2026-03-27  software
[OK] 10.5281/zenodo.18275035  cyberfinancial-resilience-lrblstm  v0.1.1  2026-01-17  software
[OK] 10.5281/zenodo.19189253  mirofish-citation-edition  0.1.2-citation.1  2026-03-23  software
6 repositories linked, 4 DOIs listed, 3 records name the author as creator, 1 paper workspace
snapshot 2026-12-22: index consistent
```

Con `--online` seguono altre righe: una di doi.org e una del record di Zenodo per ogni DOI, e una del repository di GitHub per ogni voce.

## Risultati

Contenuto dell'indice al 2026-12-22:

| Repository | DOI elencato | Record di Zenodo | Creatore nel record |
|---|---|---|---|
| [repo2llm](https://github.com/ulissesflores/repo2llm) (elencato prima come `llm-contextizer`) | [10.5281/zenodo.18343438](https://doi.org/10.5281/zenodo.18343438) | v0.1.1, 2026-01-22 | Flores, Carlos Ulisses |
| [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) | [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059) | v1.0.0, 2026-03-27 | Flores, Carlos Ulisses |
| [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) | [10.5281/zenodo.18275035](https://doi.org/10.5281/zenodo.18275035) | v0.1.1, 2026-01-17 | Flores, Carlos Ulisses |
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | nessuno elencato | — | — |
| [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) | [10.5281/zenodo.19189253](https://doi.org/10.5281/zenodo.19189253) | 0.1.2-citation.1, 2026-03-23 | BaiFu (autore del software originale) |
| [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) (collegato dallo spazio di lavoro di articolo) | nessuno elencato | — | — |

- I DOI elencati sono DOI di versione. Per `repo2llm`, il DOI che raggruppa tutte le versioni, 10.5281/zenodo.18343437, rimanda a 10.5281/zenodo.18343563, un secondo record della stessa versione v0.1.1, pubblicato lo stesso giorno; il 10.5281/zenodo.18343438 elencato è l'altro.
- `repo2llm` è il nome attuale del repository che questo indice collegava in precedenza come `llm-contextizer`; GitHub reindirizza il vecchio nome. Il record di Zenodo si intitola "LLM Contextizer".
- `mirofish-citation-edition` è un fork del software di origine. Il suo record di Zenodo indica come creatore l'autore del software originale, e la descrizione indica l'autore di questo indice come curatore ed editor dell'edizione predisposta per la citazione.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Che cosa elenca l'indice, contato da papers.json: Repository collegati 6; In evidenza nel README 5; Con DOI di Zenodo elencato 4; Record DOI con l'autore come creatore 3; Spazi di lavoro di articolo 1" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Che cosa si afferma e che cosa no

| Affermato (e testato) | Non affermato |
|---|---|
| `papers.json` elenca 6 repository e 4 DOI; ogni repository ha una riga nella tabella dei risultati, con il suo DOI, se ne ha uno, e questo README non cita alcun DOI né repository che `papers.json` non registri | Che l'elenco sia completo: non comprende tutti i repository né tutti i DOI dell'autore |
| Il 2026-12-22, ciascuno dei 4 DOI è stato risolto su doi.org e Zenodo ha restituito il titolo, la versione e la data registrati | Che i DOI siano ancora risolvibili oggi, né che la versione elencata sia la più recente |
| I 4 record sono di tipo software e 3 di essi indicano l'autore di questo indice come creatore | Che un DOI elencato qui identifichi un articolo: nessuno lo fa |
| I numeri delle immagini e dei cinque README sono quelli che `papers.json` produce | Affermazioni sul contenuto o sui risultati dei repository collegati: ciascuno ha le proprie e i propri test |
| Lo spazio di lavoro `papers/yape-cellular-autonomy` esiste e contiene un README e un changelog vuoto | Che un file del manoscritto, o l'articolo stesso, sia in questo repository: nessuno lo è |

## Integrità

Questo repository non ha un sigillo di hash: contiene un indice, non risultati. Ciò che si può verificare è la concordanza tra indice, testo e fonti:

```bash
python3 -I scripts/check_index.py            # papers.json e questo README concordano, nei due sensi
python3 -I scripts/check_index.py --online   # doi.org restituisce i titoli registrati in papers.json
```

Il workflow di CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) esegue la verifica offline e i test sulle pull request verso `main`.

## Struttura

```text
papers.json                 l'indice: repository, DOI, spazi di lavoro di articolo (istantanea datata)
scripts/check_index.py      indice contro il README; --online interroga doi.org
tests/                      valori numerici delle immagini, dei cinque README e del controllo dell'indice
assets/brand/               banner, schede e grafico del README (generati da papers.json)
assets/demo/                registrazione del terminale
papers/                     spazi di lavoro di articolo
docs/                       decisioni (adr/) e file della comunità in altre quattro lingue
.github/                    CI, CodeQL, Scorecard, moduli per le issue
CITATION.cff, LICENSE, ...  metadati di citazione, licenza, policy
```

## Come contribuire, sicurezza, licenza

[docs/community/CONTRIBUTING.it.md](docs/community/CONTRIBUTING.it.md) · [docs/community/CODE_OF_CONDUCT.it.md](docs/community/CODE_OF_CONDUCT.it.md) · [SECURITY.md](SECURITY.md) (segnala le vulnerabilità in privato; solo in inglese) · licenza: [CC BY 4.0](LICENSE), come dichiara `LICENSE`; gli script e i test la riportano nelle intestazioni; il marchio del laboratorio ne è escluso, vedi [`NOTICE`](NOTICE).

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sito web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

Altri link: [LinkedIn](https://linkedin.ulissesflores.com).

## Come citare

Questo repository non ha un DOI proprio (`CITATION.cff` non ne registra alcuno). Per citare un'opera elencata qui, cita l'opera stessa: usa il DOI della tabella qui sopra, che identifica una versione specifica; il DOI che raggruppa tutte le versioni di ogni record è in `papers.json`. Per citare l'indice stesso, usa la voce qui sotto. Metadati leggibili automaticamente: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

```bibtex
@software{flores_ulissesflores_research,
  author = {Flores, Carlos Ulisses},
  title  = {Ulisses Flores Research},
  year   = {2026},
  url    = {https://github.com/ulissesflores/ulissesflores-research}
}
```

## Riferimenti fondamentali

- API REST di Zenodo, la fonte dei campi dei record: <https://developers.zenodo.org/>
- Citation File Format: <https://citation-file-format.github.io/>
- CodeMeta: <https://codemeta.github.io/>
