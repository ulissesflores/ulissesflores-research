<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="ulissesflores-research: 44 Zenodo records, 28 public repositories and 41 more ORCID works, counted from ORCID, Zenodo and GitHub on 2026-12-23." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**An index of the author's 44 Zenodo records, of their repositories and of the ORCID works without a Zenodo DOI, as read on 2026-12-23.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![license: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOIs checked 44/44](https://img.shields.io/badge/DOIs%20checked-44%2F44-0f766e)
![snapshot 2026-12-23](https://img.shields.io/badge/snapshot-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Finding.** On 2026-12-23 the author had **44** records on Zenodo, tied to **28** public repositories; each concept DOI resolved at doi.org to the title recorded in [`papers.json`](papers.json). Another **41** works on ORCID have no Zenodo DOI and are listed apart. A citation edition of software by another author is also listed apart, with its original creator.

> [!WARNING]
> **A snapshot, not a feed.** The fields in `papers.json` were read on 2026-12-23; Zenodo records get new versions and nothing here updates them. To read the sources again, run `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="44 Zenodo records, one per concept DOI with its newest version; 44/44 concept DOIs that resolved at doi.org to the recorded title on 2026-12-23; 28 public repositories linked from this index, not counting a citation edition; 41 ORCID works with no Zenodo DOI, listed apart" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

**Paper:** this repository holds none. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) is a workspace set aside for manuscript-side material; today it holds a README and an empty changelog, and it links the repository [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), whose Zenodo records are in the group on simulation and resilience.

## What this contributes

1. **One list of the author's Zenodo records.** 44 records, one per concept DOI with its newest version, in three groups, in the tables below and in [`papers.json`](papers.json), which a program can read. They are the records that name the author's ORCID, found through the public Zenodo API.
2. **Each concept DOI read against its source.** For each concept DOI, `papers.json` records the title, newest version, publication date, resource type and creators that Zenodo served on 2026-12-23, and the ORCID works that list it; doi.org was asked for the same DOI and returned the same title. `scripts/check_index.py --online` reads ORCID, Zenodo, doi.org and GitHub again and reports the differences it finds; it does not compare which repository goes with which record.
3. **A disagreement between text and data fails a test.** The numbers in the pictures and in the five READMEs are read from `papers.json` and checked by [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); each record has one row in the tables below, and every DOI and repository link in this README must be in `papers.json`. The `--online` option reads the sources again and reports differences.

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Terminal recording: python3 -I scripts/check_index.py reports each group of the index and the ORCID works, ends with a line that says index consistent, and then the tests pass" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## At a glance

|  |  |
|---|---|
| Scope | the Zenodo records of the author (software, publications, datasets), their repositories, one citation edition and the ORCID works without a Zenodo DOI |
| Research tracks | AI agents and software; simulation and resilience; data, statistics and audits |
| Operating model | an index here; the work itself lives in the linked repositories |
| Zenodo records listed | 44, one per concept DOI: 24 software, 16 publications, 4 datasets |
| Repositories linked | 28 tied to the records, plus the repository of the citation edition and one repository with no DOI listed, both listed apart |
| ORCID works | 85: 44 with a Zenodo DOI, 41 without |
| Paper workspaces | 1 |
| Snapshot | 2026-12-23 |
| Code | `scripts/` and `tests/`: Python 3.10+; the standard library is enough, and one test also uses Pillow when it is installed |

## Quick start

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # offline: papers.json against this README
python3 -I scripts/check_index.py --online   # also reads ORCID, Zenodo, doi.org and GitHub
python3 -m unittest discover -s tests        # the art and the five READMEs
```

Expected output of the offline check:

```text
[OK] AI agents and software      21 records, 21 README rows agree
[OK] Simulation and resilience    9 records, 9 README rows agree
[OK] Data, statistics and audits 14 records, 14 README rows agree
[OK] citation edition: creator BaiFu, not the author
[OK] ORCID: 44 works with a Zenodo DOI, 41 of 41 without one listed apart
44 Zenodo records, 28 repositories, 1 citation edition, 41 ORCID works, no Zenodo DOI
snapshot 2026-12-23: index consistent
```

With `--online`, one line per source follows (ORCID, Zenodo, doi.org, GitHub); `--verbose` lists every DOI.

## Results

What the index lists, on 2026-12-23. The tables give the concept DOI (it always resolves to the newest version), the newest version with its own DOI, the Zenodo resource type and the repository of the work.

### AI agents and software

| Work | Concept DOI | Newest version | Type | Repository |
|---|---|---|---|---|
| LLM Contextizer | [10.5281/zenodo.18343437](https://doi.org/10.5281/zenodo.18343437) | [v0.1.1, 2026-01-22](https://doi.org/10.5281/zenodo.18343563) | software | [repo2llm](https://github.com/ulissesflores/repo2llm) |
| ASP — Anticipating Shadow Points | [10.5281/zenodo.20276631](https://doi.org/10.5281/zenodo.20276631) | [2.0.0, 2026-11-09](https://doi.org/10.5281/zenodo.24090006) | software | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| ASP: An Operational Pre-Mortem Skill for LLM Coding Agents | [10.5281/zenodo.24065968](https://doi.org/10.5281/zenodo.24065968) | [2.4, 2026-11-21](https://doi.org/10.5281/zenodo.24410420) | publication | - |
| Graceful Refusals as Unsignalled Failures | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | [2.5, 2026-12-22](https://doi.org/10.5281/zenodo.25514569) | publication | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| One Sentence Before the Plan | [10.5281/zenodo.24410436](https://doi.org/10.5281/zenodo.24410436) | [1.0, 2026-11-21](https://doi.org/10.5281/zenodo.24410437) | publication | - |
| Claim records and what a coding agent says | [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761) | [1.1.0, 2026-11-24](https://doi.org/10.5281/zenodo.24489693) | software | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| Claim records and what a coding agent says: raw trial archive | [10.5281/zenodo.24450522](https://doi.org/10.5281/zenodo.24450522) | [2026-11-23](https://doi.org/10.5281/zenodo.24450523) | dataset | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| eilikrineia | [10.5281/zenodo.23752630](https://doi.org/10.5281/zenodo.23752630) | [1.0.1, 2026-10-30](https://doi.org/10.5281/zenodo.23820676) | software | [eilikrineia](https://github.com/ulissesflores/eilikrineia) |
| mythos-5-1-travas | [10.5281/zenodo.23287128](https://doi.org/10.5281/zenodo.23287128) | [1.0.0, 2026-10-10](https://doi.org/10.5281/zenodo.23287178) | software | [mythos-5-1-travas](https://github.com/ulissesflores/mythos-5-1-travas) |
| self-hosted-profile-mcp | [10.5281/zenodo.25531596](https://doi.org/10.5281/zenodo.25531596) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535136) | software | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consent Before Login (English) | [10.5281/zenodo.25531632](https://doi.org/10.5281/zenodo.25531632) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531633) | publication | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimento antes do login (português) | [10.5281/zenodo.25531636](https://doi.org/10.5281/zenodo.25531636) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531637) | publication | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimiento antes del inicio de sesión (español) | [10.5281/zenodo.25531638](https://doi.org/10.5281/zenodo.25531638) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531639) | publication | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consenso prima del login (italiano) | [10.5281/zenodo.25531641](https://doi.org/10.5281/zenodo.25531641) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531642) | publication | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| The self-correction ceiling | [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) | [0.1.1, 2026-11-07](https://doi.org/10.5281/zenodo.24043823) | software | [self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling) |
| claude-bootstrap | [10.5281/zenodo.21894809](https://doi.org/10.5281/zenodo.21894809) | [v1.0.0, 2026-08-11](https://doi.org/10.5281/zenodo.21894824) | software | [claude-bootstrap](https://github.com/ulissesflores/claude-bootstrap) |
| llm-memory-meter | [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274) | [1.0.0, 2026-08-15](https://doi.org/10.5281/zenodo.21941290) | software | [llm-memory-meter](https://github.com/ulissesflores/llm-memory-meter) |
| Who Holds the Lantern? | [10.5281/zenodo.25534302](https://doi.org/10.5281/zenodo.25534302) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25534303) | software | [who-holds-the-lantern](https://github.com/ulissesflores/who-holds-the-lantern) |
| noisy-tv-instrumentation | [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) | [1.0.0, 2026-08-03](https://doi.org/10.5281/zenodo.21764625) | software | [noisy-tv-instrumentation](https://github.com/ulissesflores/noisy-tv-instrumentation) |
| The Noisy TV in the Measurement Channel | [10.5281/zenodo.22112679](https://doi.org/10.5281/zenodo.22112679) | [v1.0.0, 2026-08-26](https://doi.org/10.5281/zenodo.22112936) | software | [noisy-tv-measurement-channel](https://github.com/ulissesflores/noisy-tv-measurement-channel) |
| Pre-registration, Time 1: Playing the equilibrium prescription | [10.5281/zenodo.25537495](https://doi.org/10.5281/zenodo.25537495) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25537496) | publication | - |

### Simulation and resilience

| Work | Concept DOI | Newest version | Type | Repository |
|---|---|---|---|---|
| Cellular Inference Mesh | [10.5281/zenodo.20108648](https://doi.org/10.5281/zenodo.20108648) | [0.4.0, 2026-12-22](https://doi.org/10.5281/zenodo.25517862) | software | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| O que a taxa de contingência move no p99 (português) | [10.5281/zenodo.25514742](https://doi.org/10.5281/zenodo.25514742) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514743) | publication | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| What the fallback rate moves in the p99 (English) | [10.5281/zenodo.25514766](https://doi.org/10.5281/zenodo.25514766) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514767) | publication | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| TechGrowth DES | [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058) | [v1.0.0, 2026-03-27](https://doi.org/10.5281/zenodo.19244059) | software | [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) |
| Blast-Radius Containment | [10.5281/zenodo.20769939](https://doi.org/10.5281/zenodo.20769939) | [1.0.0, 2026-06-20](https://doi.org/10.5281/zenodo.20769940) | software | [blast-radius-containment](https://github.com/ulissesflores/blast-radius-containment) |
| Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM) | [10.5281/zenodo.18275034](https://doi.org/10.5281/zenodo.18275034) | [v0.1.1, 2026-01-17](https://doi.org/10.5281/zenodo.18275035) | software | [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) |
| Yape architecture simulation (replication package) | [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535239) | software | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| The price of isolation (English) | [10.5281/zenodo.25533199](https://doi.org/10.5281/zenodo.25533199) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533200) | publication | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| O preço do isolamento (português) | [10.5281/zenodo.25533202](https://doi.org/10.5281/zenodo.25533202) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533204) | publication | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |

### Data, statistics and audits

| Work | Concept DOI | Newest version | Type | Repository |
|---|---|---|---|---|
| Mortality and violence against LGBT+ people in Brazil: data, code and checks | [10.5281/zenodo.23873858](https://doi.org/10.5281/zenodo.23873858) | [1.3.0, 2026-11-28](https://doi.org/10.5281/zenodo.24635451) | dataset | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortality and violence against LGBT+ people in Brazil (English) | [10.5281/zenodo.24487060](https://doi.org/10.5281/zenodo.24487060) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487061) | publication | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortalidade e violência contra pessoas LGBT+ no Brasil (português) | [10.5281/zenodo.24487045](https://doi.org/10.5281/zenodo.24487045) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487046) | publication | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Does a mayor improve a city beyond chance? | [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367) | [1.0.0, 2026-11-08](https://doi.org/10.5281/zenodo.24045296) | software | [rifle-gap-bias](https://github.com/ulissesflores/rifle-gap-bias) |
| When the threshold matters more than the model | [10.5281/zenodo.21708708](https://doi.org/10.5281/zenodo.21708708) | [1.2.1, 2026-12-11](https://doi.org/10.5281/zenodo.25081828) | software | [operating-point-dominance](https://github.com/ulissesflores/operating-point-dominance) |
| Grounding Doesn't Pay | [10.5281/zenodo.21445129](https://doi.org/10.5281/zenodo.21445129) | [v0.1.1, 2026-07-19](https://doi.org/10.5281/zenodo.21445390) | software | [grounding-doesnt-pay](https://github.com/ulissesflores/grounding-doesnt-pay) |
| Brazil governments fact-check and X-ray | [10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103) | [1.1.0, 2026-11-04](https://doi.org/10.5281/zenodo.23935141) | dataset | [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck) |
| When a trial registry outsources its own search (ReBEC) | [10.5281/zenodo.22102596](https://doi.org/10.5281/zenodo.22102596) | [1.1.1, 2026-09-04](https://doi.org/10.5281/zenodo.22311110) | publication | [rebec-search-fidelity](https://github.com/ulissesflores/rebec-search-fidelity) |
| Escada de formulação | [10.5281/zenodo.23111438](https://doi.org/10.5281/zenodo.23111438) | [1.0.0, 2026-10-02](https://doi.org/10.5281/zenodo.23111548) | software | [eleicao-2026-escada-de-formulacao](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao) |
| Block storage decides the bill | [10.5281/zenodo.21955051](https://doi.org/10.5281/zenodo.21955051) | [1.7.1, 2026-08-16](https://doi.org/10.5281/zenodo.21968989) | software | [block-storage-tco](https://github.com/ulissesflores/block-storage-tco) |
| Accuracy without economic edge (English) | [10.5281/zenodo.25532860](https://doi.org/10.5281/zenodo.25532860) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535596) | software | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Acurácia sem vantagem econômica (português) | [10.5281/zenodo.25532921](https://doi.org/10.5281/zenodo.25532921) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25532922) | publication | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Context-Window Occupancy vs. Per-Token Separability | [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566) | [0.1.0, 2026-09-28](https://doi.org/10.5281/zenodo.23022567) | software | [context-window-occupancy](https://github.com/ulissesflores/context-window-occupancy) |
| Frequency of source-code and pre-release leaks (replication package) | [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25537611) | dataset | [gta6-leak-frequency](https://github.com/ulissesflores/gta6-leak-frequency) |

### Citation edition of another author's software

| Edition | Concept DOI | Newest version | Creator on the record | Repository |
|---|---|---|---|---|
| MiroFish Citation Edition | [10.5281/zenodo.19189252](https://doi.org/10.5281/zenodo.19189252) | [0.1.2-citation.1, 2026-03-23](https://doi.org/10.5281/zenodo.19189253) | BaiFu | [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) |

### Repository with no DOI listed

| Repository | DOI |
|---|---|
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | none listed |

- `repo2llm` (formerly `llm-contextizer`): Zenodo holds a second v0.1.1 record published the same day, 10.5281/zenodo.18343438; the concept DOI 10.5281/zenodo.18343437 resolves to 10.5281/zenodo.18343563.
- `mirofish-citation-edition` is a fork. The Zenodo record of its citation edition names BaiFu as creator, and its description names the author of this index as editor and curator of the edition. The software is not the author's work.

### ORCID works without a Zenodo DOI

Listed as ORCID shows them, with no DOI added here. The links are the ones ORCID records; the check does not open them.

<details>
<summary>41 works</summary>

| Year | Title | Link |
|---|---|---|
| 2026 | Pre-registration, Time 1: Playing the equilibrium prescription: language-model agents in a Kiyotaki and Wright search economy | [page](https://doi.org/10.17605/osf.io/5vhp6) |
| 2025 | A Lei de Little como Vetor de Resiliência e Qualidade: Uma Desconstrução Sistêmica em Projetos de Data Science | [page](https://ulissesflores.com/research/2025-little-law-resilience) |
| 2025 | Análise Preditiva de Ativos Financeiros com Modelos LSTM: Um Estudo de Caso Comparativo entre Bitcoin e Blue-Chips | [page](https://ulissesflores.com/research/2025-lstm-asset-prediction) |
| 2025 | Análise Termodinâmica e Engenharia de Sistemas Híbridos de Resfriamento Radiativo (PDRC) e Evaporativo em Edificações | [page](https://ulissesflores.com/whitepapers/2025-hybrid-cooling-thermodynamics) |
| 2025 | Arquiteturas Cloudless e Soberania de Dados em IoT: Mitigando Riscos de Vigilância Corporativa | [page](https://ulissesflores.com/whitepapers/2025-iot-data-sovereignty) |
| 2025 | Clube Santo: Plataforma Digital de Ensino Teológico e Comunidade | - |
| 2025 | Detecção de Fraudes em Cartões com Redes Neurais: MLP versus Autoencoder, Regressão Logística e Isolation Forest | [page](https://ulissesflores.com/research/2025-fraud-detection-mlp) |
| 2025 | Gerador de Contexto Semântico e Engenharia de Prompt para LLMs | - |
| 2025 | Orquestração de Ambientes Inteligentes: Integração Tuya, Zigbee e Home Assistant em Edge Computing | - |
| 2025 | Pipeline de Extração e Estruturação de Conhecimento de Mídias Audiovisuais | - |
| 2025 | Prototipagem de Estruturas Modulares em Alumínio e Painéis de Visualização Digital | - |
| 2025 | Simulação de Inteligência de Enxame (Swarm Intelligence) e Autômatos Celulares | - |
| 2024 | Análise Historiográfica e Arqueológica Exaustiva: A Historicidade de Jesus de Nazaré nas Fontes Extrabíblicas | [page](https://ulissesflores.com/research/2024-historicity-jesus-archaeology) |
| 2024 | Arquitetura de Microsserviços em Ambiente Serverless e Conteinerização | - |
| 2024 | Bitcoin como Ativo de Reserva e a Teoria da Moeda na Escola Austríaca: Uma Abordagem Praxeológica | [page](https://ulissesflores.com/research/2024-bitcoin-praxeology) |
| 2024 | Canonização Escribal: Análise Histórico-Crítica da Formação do Cânon do Antigo Testamento sob a Égide de Esdras | [page](https://ulissesflores.com/research/2024-scribal-canonization-ezra) |
| 2024 | Codex Hash Algo-Trading: Sistema Estocástico de Arbitragem e Alta Frequência (HFT) | - |
| 2024 | Fundamentos Transcendentes da Ordem Econômica: Uma Análise Institucional da Moeda e da Ineficiência Extrativa | [page](https://ulissesflores.com/essays/2024-theology-economic-order) |
| 2024 | Implementação de Ring Signatures e Endereços Furtivos para Privacidade Financeira em DLTs | [page](https://ulissesflores.com/whitepapers/2024-ring-signatures-privacy) |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea | - |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea (Módulo II) | - |
| 2024 | Plataforma de Análise de Dados Políticos e Monitoramento Legislativo | - |
| 2024 | Protocolo de Crowdfunding Privativo: Implementação de Ring Signatures e Tecnologia Monero | - |
| 2024 | Transformação Ágil e Engenharia de Fluxo em Data Science no Agronegócio 4.0: Uma Análise via Método Kanban | [page](https://ulissesflores.com/whitepapers/2024-agritech-agile-flow) |
| 2024 | Tratado Exegético sobre a Representação da Moralidade e Antropologia no Cânon Bíblico | [page](https://ulissesflores.com/essays/2024-exegetical-treatise-anthropology) |
| 2023 | A Coroa e a Cruz: Análise Teológica e Fenomenológica das Aparições Marianas e o Sincretismo Religioso | [page](https://ulissesflores.com/research/2023-marian-apparitions-critique) |
| 2023 | BioBytes: Sistema de Preservação Digital de Memória e Herança Biográfica | - |
| 2023 | Desafios da Herança Digital: Preservação de Memória e Identidade Pós-Mortem em Ambientes Criptografados | [page](https://ulissesflores.com/whitepapers/2023-digital-legacy) |
| 2023 | Gerador de Entropia e Gestão de Chaves Privadas (Key Management System) | - |
| 2023 | O Clube Santo: Arqueologia Espiritual, Teológica e Visual do Metodismo Primitivo em Oxford | [page](https://ulissesflores.com/research/2023-holy-club-methodism) |
| 2023 | Time-Ledger System: Plataforma de Tokenização para Economia do Cuidado | - |
| 2022 | A Teologia da Esperança em Tempos de Crise: Uma Perspectiva de Resiliência Espiritual | [page](https://ulissesflores.com/essays/2022-theology-of-hope) |
| 2022 | Sistema de Validação Estocástica e Análise Combinatória para Loterias Federais | - |
| 2020 | Metodologias Ativas no Ensino de Lógica de Programação com Hardware Livre | [page](https://ulissesflores.com/essays/2020-robotics-education) |
| 2020 | Robótica Educacional e Lógica de Programação para Jovens | - |
| 2019 | Implementação de DLT Permissionada para Aplicações Bancárias | - |
| 2018 | GoldenLeaf: Sistema Embarcado para Controle Ambiental e Agricultura de Precisão | - |
| 2017 | Teoria do Caos: Emergência e Auto-organização em Mercados Não-Lineares | [page](https://ulissesflores.com/essays/2017-chaos-theory-economics) |
| 2016 | Algoritmo de Cálculo Atuarial e Simulação de Aposentadoria | - |
| 2015 | ERP-SIS: Sistema Integrado de Gestão Financeira e Corporativa | - |
| 1998 | Sistemas de Processamento de Dados Financeiros em Ambientes Legados | - |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="What the index lists, counted from papers.json: Zenodo records (concept DOIs) 44; AI agents and software 21; Simulation and resilience 9; Data, statistics and audits 14; Repositories linked 28; ORCID works 85; ORCID works without a Zenodo DOI 41; Citation edition of another author's software 1" src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## What is and is not claimed

| Claimed | Not claimed |
|---|---|
| `papers.json` lists 44 Zenodo records (one per concept DOI), 28 repositories, one citation edition and 41 ORCID works without a Zenodo DOI; each record has one row in the tables, and this README cites no DOI, and no repository other than this one, that `papers.json` does not record | That the list is complete: it holds the records that name the author's ORCID and the works ORCID shows, plus the citation edition and the repository listed apart |
| On 2026-12-23, each of the 44 concept DOIs resolved at doi.org to the recorded title, and Zenodo served the newest version, date and creators recorded | That they resolve today, or that the listed version is still the newest |
| The author of this index is named as creator in 44 of the 44 records; 24 are of type software, 16 publications and 4 datasets | That a record is a peer-reviewed article: the Zenodo type says nothing about review |
| The 41 ORCID works without a Zenodo DOI are listed as ORCID shows them, with no DOI added | That their links were opened: the check does not follow them |
| The numbers in the pictures and in the five READMEs are the ones `papers.json` yields | Anything about the content or the results of the linked repositories: each one carries its own claims |
| The workspace `papers/yape-cellular-autonomy` exists and holds a README and an empty changelog | That any manuscript file, or the paper itself, is in this repository: none is |
| `mirofish-citation-edition` is listed apart as a citation edition, and its record names BaiFu as creator | That the software is the author's work: it is not |

## Integrity

This repository has no hash seal: it holds an index, not results. What can be checked is the agreement between the index, the text and the sources:

```bash
python3 -I scripts/check_index.py            # papers.json and this README agree, in both directions
python3 -I scripts/check_index.py --online   # reads ORCID, Zenodo, doi.org and GitHub again and reports differences
```

The CI workflow ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs the offline check and the tests on pull requests to `main`.

## Layout

```text
papers.json                 the index: Zenodo records, repositories, citation edition, ORCID works without a Zenodo DOI (dated snapshot)
scripts/check_index.py      index against README; --online reads ORCID, Zenodo, doi.org and GitHub
tests/                      numbers of the pictures, of the five READMEs and of the index check
assets/brand/               README banner, cards and chart (generated from papers.json)
assets/demo/                terminal recording
papers/                     paper workspaces
docs/                       decisions (adr/) and community files in four more languages
.github/                    CI, CodeQL, Scorecard, issue forms
CITATION.cff, LICENSE, LICENSES/, ...citation metadata, license texts (LICENSES/), policies
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report vulnerabilities privately; English only) · license: text and data under [CC BY 4.0](LICENSE), workflows and scripts under [Apache-2.0](LICENSES/Apache-2.0.txt), the path rule in [`REUSE.toml`](REUSE.toml); the laboratory mark is outside both, see [`NOTICE`](NOTICE).

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[Project page](https://ulissesflores.com/en/repositorios/ulissesflores-research)

Other links: [LinkedIn](https://linkedin.ulissesflores.com).

## Citation

This repository has no DOI of its own (`CITATION.cff` records none). To cite a Zenodo record listed here, cite that record: use its concept DOI, which always resolves to the newest version, or, to pin one version, the DOI in the "Newest version" column. To cite the index itself, use the entry below. Machine-readable metadata: [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

```bibtex
@software{flores_ulissesflores_research,
  author = {Flores, Carlos Ulisses},
  title  = {Ulisses Flores Research},
  year   = {2026},
  url    = {https://github.com/ulissesflores/ulissesflores-research}
}
```

## Anchor references

- Zenodo REST API, the source of the record fields: <https://developers.zenodo.org/>
- Citation File Format: <https://citation-file-format.github.io/>
- CodeMeta: <https://codemeta.github.io/>
