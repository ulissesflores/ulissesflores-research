<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="ulissesflores-research: 44 record di Zenodo, 28 repository pubblici e altre 41 opere di ORCID, contati su ORCID, Zenodo e GitHub il 2026-12-23." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Un indice dei 44 record dell'autore su Zenodo, dei repository collegati e delle opere di ORCID senza DOI di Zenodo, letti il 2026-12-23.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

![licenza: CC BY 4.0](https://img.shields.io/badge/licenza-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOI verificati 44/44](https://img.shields.io/badge/DOI%20verificati-44%2F44-0f766e)
![istantanea 2026-12-23](https://img.shields.io/badge/istantanea-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Risultato.** Il 2026-12-23 l'autore aveva **44** record su Zenodo, collegati a **28** repository pubblici; ogni DOI di concetto su doi.org ha rimandato al titolo registrato in [`papers.json`](papers.json). Altre **41** opere su ORCID non hanno un DOI di Zenodo e sono elencate a parte. Anche un'edizione per citazione di software di un altro autore è a parte, con il suo creatore originale.

> [!WARNING]
> **Un'istantanea, non un flusso.** I campi di `papers.json` sono stati letti il 2026-12-23; i record di Zenodo ricevono nuove versioni e nulla qui li aggiorna. Per rileggere le fonti, esegui `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="44 record di Zenodo, uno per DOI di concetto con la versione più recente; 44/44 DOI di concetto che su doi.org hanno rimandato al titolo registrato il 2026-12-23; 28 repository pubblici collegati da questo indice, esclusa un'edizione per citazione; 41 opere di ORCID senza DOI di Zenodo, elencate a parte" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

**Articolo:** questo repository non ne ha. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) è uno spazio di lavoro riservato al materiale del manoscritto; oggi contiene un README e un changelog vuoto, e rimanda al repository [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), i cui record di Zenodo sono nel gruppo su simulazione e resilienza.

## Il contributo di questo repository

1. **Un elenco dei record di Zenodo dell'autore.** 44 record, uno per DOI di concetto con la versione più recente, in tre gruppi, nelle tabelle qui sotto e in [`papers.json`](papers.json), che un programma può leggere. Sono i record che riportano l'ORCID dell'autore, trovati con l'API pubblica di Zenodo.
2. **Ogni DOI di concetto verificato sulla sua fonte.** Per ogni DOI di concetto, `papers.json` registra il titolo, la versione più recente, la data di pubblicazione, il tipo di risorsa e i creatori indicati da Zenodo il 2026-12-23, e le opere di ORCID che lo elencano; doi.org, interrogato con lo stesso DOI, ha restituito lo stesso titolo. `scripts/check_index.py --online` interroga di nuovo ORCID, Zenodo, doi.org e GitHub e segnala le differenze che trova; non confronta quale repository corrisponde a quale record.
3. **Una discordanza tra testo e dati fa fallire un test.** I numeri delle immagini e dei cinque README sono letti da `papers.json` e verificati da [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); ogni record ha una riga nelle tabelle qui sotto, e tutti i DOI e i link ai repository di questo README devono figurare in `papers.json`. L'opzione `--online` rilegge le fonti e segnala differenze.

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Registrazione del terminale: python3 -I scripts/check_index.py riporta ogni gruppo dell'indice e le opere di ORCID, termina con una riga che dice index consistent, e poi i test passano" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## In sintesi

|  |  |
|---|---|
| Ambito | i record di Zenodo dell'autore (software, pubblicazioni, dataset), i relativi repository, un'edizione per citazione e le opere di ORCID senza DOI di Zenodo |
| Linee di ricerca | agenti di IA e software; simulazione e resilienza; dati, statistica e audit |
| Modello operativo | un indice qui; il lavoro vero e proprio sta nei repository collegati |
| Record di Zenodo elencati | 44, uno per DOI di concetto: 24 software, 16 pubblicazioni, 4 dataset |
| Repository collegati | 28 legati ai record, più il repository dell'edizione per citazione e uno senza DOI elencato, entrambi a parte |
| Opere su ORCID | 85: 44 con DOI di Zenodo, 41 senza |
| Spazi di lavoro di articolo | 1 |
| Istantanea | 2026-12-23 |
| Codice | `scripts/` e `tests/`: Python 3.10+; basta la libreria standard, e un test usa anche Pillow, se installato |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # offline: confronta papers.json con README.md
python3 -I scripts/check_index.py --online   # interroga anche ORCID, Zenodo, doi.org e GitHub
python3 -m unittest discover -s tests        # le immagini e i cinque README
```

Output atteso della verifica offline:

```text
[OK] AI agents and software      21 records, 21 README rows agree
[OK] Simulation and resilience    9 records, 9 README rows agree
[OK] Data, statistics and audits 14 records, 14 README rows agree
[OK] citation edition: creator BaiFu, not the author
[OK] ORCID: 44 works with a Zenodo DOI, 41 of 41 without one listed apart
44 Zenodo records, 28 repositories, 1 citation edition, 41 ORCID works, no Zenodo DOI
snapshot 2026-12-23: index consistent
```

Con `--online`, segue una riga per fonte (ORCID, Zenodo, doi.org, GitHub); `--verbose` elenca ogni DOI.

## Risultati

Che cosa elenca l'indice, al 2026-12-23. Le tabelle riportano il DOI di concetto (rimanda sempre alla versione più recente), la versione più recente con il proprio DOI, il tipo di risorsa di Zenodo e il repository dell'opera.

### Agenti di IA e software

| Opera | DOI di concetto | Versione più recente | Tipo | Repository |
|---|---|---|---|---|
| LLM Contextizer | [10.5281/zenodo.18343437](https://doi.org/10.5281/zenodo.18343437) | [v0.1.1, 2026-01-22](https://doi.org/10.5281/zenodo.18343563) | software | [repo2llm](https://github.com/ulissesflores/repo2llm) |
| ASP — Anticipating Shadow Points | [10.5281/zenodo.20276631](https://doi.org/10.5281/zenodo.20276631) | [2.0.0, 2026-11-09](https://doi.org/10.5281/zenodo.24090006) | software | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| ASP: An Operational Pre-Mortem Skill for LLM Coding Agents | [10.5281/zenodo.24065968](https://doi.org/10.5281/zenodo.24065968) | [2.4, 2026-11-21](https://doi.org/10.5281/zenodo.24410420) | pubblicazione | - |
| Graceful Refusals as Unsignalled Failures | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | [2.5, 2026-12-22](https://doi.org/10.5281/zenodo.25514569) | pubblicazione | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| One Sentence Before the Plan | [10.5281/zenodo.24410436](https://doi.org/10.5281/zenodo.24410436) | [1.0, 2026-11-21](https://doi.org/10.5281/zenodo.24410437) | pubblicazione | - |
| Claim records and what a coding agent says | [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761) | [1.1.0, 2026-11-24](https://doi.org/10.5281/zenodo.24489693) | software | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| Claim records and what a coding agent says: raw trial archive | [10.5281/zenodo.24450522](https://doi.org/10.5281/zenodo.24450522) | [2026-11-23](https://doi.org/10.5281/zenodo.24450523) | dataset | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| eilikrineia | [10.5281/zenodo.23752630](https://doi.org/10.5281/zenodo.23752630) | [1.0.1, 2026-10-30](https://doi.org/10.5281/zenodo.23820676) | software | [eilikrineia](https://github.com/ulissesflores/eilikrineia) |
| mythos-5-1-travas | [10.5281/zenodo.23287128](https://doi.org/10.5281/zenodo.23287128) | [1.0.0, 2026-10-10](https://doi.org/10.5281/zenodo.23287178) | software | [mythos-5-1-travas](https://github.com/ulissesflores/mythos-5-1-travas) |
| self-hosted-profile-mcp | [10.5281/zenodo.25531596](https://doi.org/10.5281/zenodo.25531596) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535136) | software | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consent Before Login (English) | [10.5281/zenodo.25531632](https://doi.org/10.5281/zenodo.25531632) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531633) | pubblicazione | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimento antes do login (português) | [10.5281/zenodo.25531636](https://doi.org/10.5281/zenodo.25531636) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531637) | pubblicazione | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimiento antes del inicio de sesión (español) | [10.5281/zenodo.25531638](https://doi.org/10.5281/zenodo.25531638) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531639) | pubblicazione | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consenso prima del login (italiano) | [10.5281/zenodo.25531641](https://doi.org/10.5281/zenodo.25531641) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531642) | pubblicazione | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| The self-correction ceiling | [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) | [0.1.1, 2026-11-07](https://doi.org/10.5281/zenodo.24043823) | software | [self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling) |
| claude-bootstrap | [10.5281/zenodo.21894809](https://doi.org/10.5281/zenodo.21894809) | [v1.0.0, 2026-08-11](https://doi.org/10.5281/zenodo.21894824) | software | [claude-bootstrap](https://github.com/ulissesflores/claude-bootstrap) |
| llm-memory-meter | [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274) | [1.0.0, 2026-08-15](https://doi.org/10.5281/zenodo.21941290) | software | [llm-memory-meter](https://github.com/ulissesflores/llm-memory-meter) |
| Who Holds the Lantern? | [10.5281/zenodo.25534302](https://doi.org/10.5281/zenodo.25534302) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25534303) | software | [who-holds-the-lantern](https://github.com/ulissesflores/who-holds-the-lantern) |
| noisy-tv-instrumentation | [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) | [1.0.0, 2026-08-03](https://doi.org/10.5281/zenodo.21764625) | software | [noisy-tv-instrumentation](https://github.com/ulissesflores/noisy-tv-instrumentation) |
| The Noisy TV in the Measurement Channel | [10.5281/zenodo.22112679](https://doi.org/10.5281/zenodo.22112679) | [v1.0.0, 2026-08-26](https://doi.org/10.5281/zenodo.22112936) | software | [noisy-tv-measurement-channel](https://github.com/ulissesflores/noisy-tv-measurement-channel) |
| Pre-registration, Time 1: Playing the equilibrium prescription | [10.5281/zenodo.25537495](https://doi.org/10.5281/zenodo.25537495) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25537496) | pubblicazione | - |

### Simulazione e resilienza

| Opera | DOI di concetto | Versione più recente | Tipo | Repository |
|---|---|---|---|---|
| Cellular Inference Mesh | [10.5281/zenodo.20108648](https://doi.org/10.5281/zenodo.20108648) | [0.4.0, 2026-12-22](https://doi.org/10.5281/zenodo.25517862) | software | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| O que a taxa de contingência move no p99 (português) | [10.5281/zenodo.25514742](https://doi.org/10.5281/zenodo.25514742) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514743) | pubblicazione | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| What the fallback rate moves in the p99 (English) | [10.5281/zenodo.25514766](https://doi.org/10.5281/zenodo.25514766) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514767) | pubblicazione | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| TechGrowth DES | [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058) | [v1.0.0, 2026-03-27](https://doi.org/10.5281/zenodo.19244059) | software | [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) |
| Blast-Radius Containment | [10.5281/zenodo.20769939](https://doi.org/10.5281/zenodo.20769939) | [1.0.0, 2026-06-20](https://doi.org/10.5281/zenodo.20769940) | software | [blast-radius-containment](https://github.com/ulissesflores/blast-radius-containment) |
| Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM) | [10.5281/zenodo.18275034](https://doi.org/10.5281/zenodo.18275034) | [v0.1.1, 2026-01-17](https://doi.org/10.5281/zenodo.18275035) | software | [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) |
| Yape architecture simulation (replication package) | [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535239) | software | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| The price of isolation (English) | [10.5281/zenodo.25533199](https://doi.org/10.5281/zenodo.25533199) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533200) | pubblicazione | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| O preço do isolamento (português) | [10.5281/zenodo.25533202](https://doi.org/10.5281/zenodo.25533202) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533204) | pubblicazione | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |

### Dati, statistica e audit

| Opera | DOI di concetto | Versione più recente | Tipo | Repository |
|---|---|---|---|---|
| Mortality and violence against LGBT+ people in Brazil: data, code and checks | [10.5281/zenodo.23873858](https://doi.org/10.5281/zenodo.23873858) | [1.3.0, 2026-11-28](https://doi.org/10.5281/zenodo.24635451) | dataset | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortality and violence against LGBT+ people in Brazil (English) | [10.5281/zenodo.24487060](https://doi.org/10.5281/zenodo.24487060) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487061) | pubblicazione | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortalidade e violência contra pessoas LGBT+ no Brasil (português) | [10.5281/zenodo.24487045](https://doi.org/10.5281/zenodo.24487045) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487046) | pubblicazione | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Does a mayor improve a city beyond chance? | [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367) | [1.0.0, 2026-11-08](https://doi.org/10.5281/zenodo.24045296) | software | [rifle-gap-bias](https://github.com/ulissesflores/rifle-gap-bias) |
| When the threshold matters more than the model | [10.5281/zenodo.21708708](https://doi.org/10.5281/zenodo.21708708) | [1.2.1, 2026-12-11](https://doi.org/10.5281/zenodo.25081828) | software | [operating-point-dominance](https://github.com/ulissesflores/operating-point-dominance) |
| Grounding Doesn't Pay | [10.5281/zenodo.21445129](https://doi.org/10.5281/zenodo.21445129) | [v0.1.1, 2026-07-19](https://doi.org/10.5281/zenodo.21445390) | software | [grounding-doesnt-pay](https://github.com/ulissesflores/grounding-doesnt-pay) |
| Brazil governments fact-check and X-ray | [10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103) | [1.1.0, 2026-11-04](https://doi.org/10.5281/zenodo.23935141) | dataset | [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck) |
| When a trial registry outsources its own search (ReBEC) | [10.5281/zenodo.22102596](https://doi.org/10.5281/zenodo.22102596) | [1.1.1, 2026-09-04](https://doi.org/10.5281/zenodo.22311110) | pubblicazione | [rebec-search-fidelity](https://github.com/ulissesflores/rebec-search-fidelity) |
| Escada de formulação | [10.5281/zenodo.23111438](https://doi.org/10.5281/zenodo.23111438) | [1.0.0, 2026-10-02](https://doi.org/10.5281/zenodo.23111548) | software | [eleicao-2026-escada-de-formulacao](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao) |
| Block storage decides the bill | [10.5281/zenodo.21955051](https://doi.org/10.5281/zenodo.21955051) | [1.7.1, 2026-08-16](https://doi.org/10.5281/zenodo.21968989) | software | [block-storage-tco](https://github.com/ulissesflores/block-storage-tco) |
| Accuracy without economic edge (English) | [10.5281/zenodo.25532860](https://doi.org/10.5281/zenodo.25532860) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535596) | software | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Acurácia sem vantagem econômica (português) | [10.5281/zenodo.25532921](https://doi.org/10.5281/zenodo.25532921) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25532922) | pubblicazione | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Context-Window Occupancy vs. Per-Token Separability | [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566) | [0.1.0, 2026-09-28](https://doi.org/10.5281/zenodo.23022567) | software | [context-window-occupancy](https://github.com/ulissesflores/context-window-occupancy) |
| Frequency of source-code and pre-release leaks (replication package) | [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25537611) | dataset | [gta6-leak-frequency](https://github.com/ulissesflores/gta6-leak-frequency) |

### Edizione per citazione di software di un altro autore

| Edizione | DOI di concetto | Versione più recente | Creatore nel record | Repository |
|---|---|---|---|---|
| MiroFish Citation Edition | [10.5281/zenodo.19189252](https://doi.org/10.5281/zenodo.19189252) | [0.1.2-citation.1, 2026-03-23](https://doi.org/10.5281/zenodo.19189253) | BaiFu | [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) |

### Repository senza DOI elencato

| Repository | DOI |
|---|---|
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | nessuno elencato |

- `repo2llm` (prima `llm-contextizer`): Zenodo ha un secondo record v0.1.1 pubblicato lo stesso giorno, 10.5281/zenodo.18343438; il DOI di concetto 10.5281/zenodo.18343437 rimanda a 10.5281/zenodo.18343563.
- `mirofish-citation-edition` è un fork. Il record della sua edizione per citazione su Zenodo indica come creatore BaiFu, e la descrizione indica l'autore di questo indice come curatore ed editor dell'edizione. Il software non è opera dell'autore.

### Opere di ORCID senza DOI di Zenodo

Elencate come le mostra ORCID, senza DOI aggiunto qui. I link sono quelli che ORCID registra; la verifica non li apre.

<details>
<summary>41 opere</summary>

| Anno | Titolo | Link |
|---|---|---|
| 2026 | Pre-registration, Time 1: Playing the equilibrium prescription: language-model agents in a Kiyotaki and Wright search economy | [pagina](https://doi.org/10.17605/osf.io/5vhp6) |
| 2025 | A Lei de Little como Vetor de Resiliência e Qualidade: Uma Desconstrução Sistêmica em Projetos de Data Science | [pagina](https://ulissesflores.com/research/2025-little-law-resilience) |
| 2025 | Análise Preditiva de Ativos Financeiros com Modelos LSTM: Um Estudo de Caso Comparativo entre Bitcoin e Blue-Chips | [pagina](https://ulissesflores.com/research/2025-lstm-asset-prediction) |
| 2025 | Análise Termodinâmica e Engenharia de Sistemas Híbridos de Resfriamento Radiativo (PDRC) e Evaporativo em Edificações | [pagina](https://ulissesflores.com/whitepapers/2025-hybrid-cooling-thermodynamics) |
| 2025 | Arquiteturas Cloudless e Soberania de Dados em IoT: Mitigando Riscos de Vigilância Corporativa | [pagina](https://ulissesflores.com/whitepapers/2025-iot-data-sovereignty) |
| 2025 | Clube Santo: Plataforma Digital de Ensino Teológico e Comunidade | - |
| 2025 | Detecção de Fraudes em Cartões com Redes Neurais: MLP versus Autoencoder, Regressão Logística e Isolation Forest | [pagina](https://ulissesflores.com/research/2025-fraud-detection-mlp) |
| 2025 | Gerador de Contexto Semântico e Engenharia de Prompt para LLMs | - |
| 2025 | Orquestração de Ambientes Inteligentes: Integração Tuya, Zigbee e Home Assistant em Edge Computing | - |
| 2025 | Pipeline de Extração e Estruturação de Conhecimento de Mídias Audiovisuais | - |
| 2025 | Prototipagem de Estruturas Modulares em Alumínio e Painéis de Visualização Digital | - |
| 2025 | Simulação de Inteligência de Enxame (Swarm Intelligence) e Autômatos Celulares | - |
| 2024 | Análise Historiográfica e Arqueológica Exaustiva: A Historicidade de Jesus de Nazaré nas Fontes Extrabíblicas | [pagina](https://ulissesflores.com/research/2024-historicity-jesus-archaeology) |
| 2024 | Arquitetura de Microsserviços em Ambiente Serverless e Conteinerização | - |
| 2024 | Bitcoin como Ativo de Reserva e a Teoria da Moeda na Escola Austríaca: Uma Abordagem Praxeológica | [pagina](https://ulissesflores.com/research/2024-bitcoin-praxeology) |
| 2024 | Canonização Escribal: Análise Histórico-Crítica da Formação do Cânon do Antigo Testamento sob a Égide de Esdras | [pagina](https://ulissesflores.com/research/2024-scribal-canonization-ezra) |
| 2024 | Codex Hash Algo-Trading: Sistema Estocástico de Arbitragem e Alta Frequência (HFT) | - |
| 2024 | Fundamentos Transcendentes da Ordem Econômica: Uma Análise Institucional da Moeda e da Ineficiência Extrativa | [pagina](https://ulissesflores.com/essays/2024-theology-economic-order) |
| 2024 | Implementação de Ring Signatures e Endereços Furtivos para Privacidade Financeira em DLTs | [pagina](https://ulissesflores.com/whitepapers/2024-ring-signatures-privacy) |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea | - |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea (Módulo II) | - |
| 2024 | Plataforma de Análise de Dados Políticos e Monitoramento Legislativo | - |
| 2024 | Protocolo de Crowdfunding Privativo: Implementação de Ring Signatures e Tecnologia Monero | - |
| 2024 | Transformação Ágil e Engenharia de Fluxo em Data Science no Agronegócio 4.0: Uma Análise via Método Kanban | [pagina](https://ulissesflores.com/whitepapers/2024-agritech-agile-flow) |
| 2024 | Tratado Exegético sobre a Representação da Moralidade e Antropologia no Cânon Bíblico | [pagina](https://ulissesflores.com/essays/2024-exegetical-treatise-anthropology) |
| 2023 | A Coroa e a Cruz: Análise Teológica e Fenomenológica das Aparições Marianas e o Sincretismo Religioso | [pagina](https://ulissesflores.com/research/2023-marian-apparitions-critique) |
| 2023 | BioBytes: Sistema de Preservação Digital de Memória e Herança Biográfica | - |
| 2023 | Desafios da Herança Digital: Preservação de Memória e Identidade Pós-Mortem em Ambientes Criptografados | [pagina](https://ulissesflores.com/whitepapers/2023-digital-legacy) |
| 2023 | Gerador de Entropia e Gestão de Chaves Privadas (Key Management System) | - |
| 2023 | O Clube Santo: Arqueologia Espiritual, Teológica e Visual do Metodismo Primitivo em Oxford | [pagina](https://ulissesflores.com/research/2023-holy-club-methodism) |
| 2023 | Time-Ledger System: Plataforma de Tokenização para Economia do Cuidado | - |
| 2022 | A Teologia da Esperança em Tempos de Crise: Uma Perspectiva de Resiliência Espiritual | [pagina](https://ulissesflores.com/essays/2022-theology-of-hope) |
| 2022 | Sistema de Validação Estocástica e Análise Combinatória para Loterias Federais | - |
| 2020 | Metodologias Ativas no Ensino de Lógica de Programação com Hardware Livre | [pagina](https://ulissesflores.com/essays/2020-robotics-education) |
| 2020 | Robótica Educacional e Lógica de Programação para Jovens | - |
| 2019 | Implementação de DLT Permissionada para Aplicações Bancárias | - |
| 2018 | GoldenLeaf: Sistema Embarcado para Controle Ambiental e Agricultura de Precisão | - |
| 2017 | Teoria do Caos: Emergência e Auto-organização em Mercados Não-Lineares | [pagina](https://ulissesflores.com/essays/2017-chaos-theory-economics) |
| 2016 | Algoritmo de Cálculo Atuarial e Simulação de Aposentadoria | - |
| 2015 | ERP-SIS: Sistema Integrado de Gestão Financeira e Corporativa | - |
| 1998 | Sistemas de Processamento de Dados Financeiros em Ambientes Legados | - |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Che cosa elenca l'indice, contato da papers.json: Record di Zenodo (DOI di concetto) 44; Agenti di IA e software 21; Simulazione e resilienza 9; Dati, statistica e audit 14; Repository collegati 28; Opere su ORCID 85; Opere ORCID senza DOI di Zenodo 41; Edizione per citazione di software di un altro autore 1" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Che cosa si afferma e che cosa no

| Affermato | Non affermato |
|---|---|
| `papers.json` elenca 44 record di Zenodo (uno per DOI di concetto), 28 repository, un'edizione per citazione e 41 opere di ORCID senza DOI di Zenodo; ogni record ha una riga nelle tabelle, e questo README non cita alcun DOI, né repository diverso da questo, che `papers.json` non registri | Che l'elenco sia completo: contiene i record che riportano l'ORCID dell'autore e le opere che ORCID mostra, più l'edizione per citazione e il repository elencato a parte |
| Il 2026-12-23, ciascuno dei 44 DOI di concetto su doi.org ha rimandato al titolo registrato, e Zenodo ha restituito la versione più recente, la data e i creatori registrati | Che i DOI siano ancora risolvibili oggi o che la versione indicata sia ancora la più recente |
| L'autore di questo indice figura come creatore in 44 dei 44 record; 24 sono di tipo software, 16 pubblicazioni e 4 dataset | Che un record sia un articolo sottoposto a revisione tra pari: il tipo di Zenodo non dice nulla sulla revisione |
| Le 41 opere di ORCID senza DOI di Zenodo sono elencate come le mostra ORCID, senza DOI aggiunto | Che i loro link siano stati aperti: la verifica non li segue |
| I numeri delle immagini e dei cinque README sono quelli che `papers.json` produce | Affermazioni sul contenuto o sui risultati dei repository collegati: ciascuno ha le proprie |
| Lo spazio di lavoro `papers/yape-cellular-autonomy` esiste e contiene un README e un changelog vuoto | Che un file del manoscritto, o l'articolo stesso, sia in questo repository: nessuno lo è |
| `mirofish-citation-edition` è elencato a parte come edizione per citazione, e il suo record indica BaiFu come creatore | Che il software sia opera dell'autore: non lo è |

## Integrità

Questo repository non ha un sigillo di hash: contiene un indice, non risultati. Ciò che si può verificare è la corrispondenza tra indice, testo e fonti:

```bash
python3 -I scripts/check_index.py            # papers.json e README.md concordano, nei due sensi
python3 -I scripts/check_index.py --online   # rilegge ORCID, Zenodo, doi.org e GitHub e segnala differenze
```

Il workflow di CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) esegue la verifica offline e i test sulle pull request verso `main`.

## Struttura

```text
papers.json                 l'indice: record di Zenodo, repository, edizione per citazione, opere di ORCID senza DOI di Zenodo (istantanea datata)
scripts/check_index.py      indice contro il README; --online legge ORCID, Zenodo, doi.org e GitHub
tests/                      valori numerici delle immagini, dei cinque README e della verifica dell'indice
assets/brand/               banner, schede e grafico del README (generati da papers.json)
assets/demo/                registrazione del terminale
papers/                     spazi di lavoro di articolo
docs/                       decisioni (adr/) e file della comunità in altre quattro lingue
.github/                    CI, CodeQL, Scorecard, moduli per le issue
CITATION.cff, LICENSE, LICENSES/, ...metadati di citazione, testi di licenza (LICENSES/), policy
```

## Come contribuire, sicurezza, licenza

[docs/community/CONTRIBUTING.it.md](docs/community/CONTRIBUTING.it.md) · [docs/community/CODE_OF_CONDUCT.it.md](docs/community/CODE_OF_CONDUCT.it.md) · [SECURITY.md](SECURITY.md) (segnala le vulnerabilità in privato; solo in inglese) · licenza: testo e dati sotto [CC BY 4.0](LICENSE), workflow e script sotto [Apache-2.0](LICENSES/Apache-2.0.txt), con la regola per percorso in [`REUSE.toml`](REUSE.toml); il marchio del laboratorio è escluso da entrambe, vedi [`NOTICE`](NOTICE).

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sito web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[Pagina del progetto](https://ulissesflores.com/it/repositorios/ulissesflores-research)

Altri link: [LinkedIn](https://linkedin.ulissesflores.com).

## Come citare

Questo repository non ha un DOI proprio (`CITATION.cff` non ne registra alcuno). Per citare un record di Zenodo elencato qui, cita quel record: usa il suo DOI di concetto, che rimanda sempre alla versione più recente, oppure, per fissare una versione, il DOI della colonna "Versione più recente". Per citare l'indice stesso, usa la voce qui sotto. Metadati leggibili automaticamente: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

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
