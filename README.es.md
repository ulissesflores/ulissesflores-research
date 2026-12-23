<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="ulissesflores-research: 44 registros de Zenodo, 28 repositorios públicos y 41 trabajos más de ORCID, contados en ORCID, Zenodo y GitHub el 2026-12-23." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Un índice de los 44 registros del autor en Zenodo, de los repositorios ligados a ellos y de los trabajos de ORCID sin DOI de Zenodo, leídos el 2026-12-23.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

![licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOI comprobados 44/44](https://img.shields.io/badge/DOI%20comprobados-44%2F44-0f766e)
![instantánea 2026-12-23](https://img.shields.io/badge/instantánea-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Hallazgo.** El 2026-12-23 el autor tenía **44** registros en Zenodo, ligados a **28** repositorios públicos; cada DOI de concepto remitió en doi.org al título registrado en [`papers.json`](papers.json). Otros **41** trabajos en ORCID no tienen DOI de Zenodo y se listan aparte. Una edición para cita de software de otro autor también está aparte, con su creador original.

> [!WARNING]
> **Una instantánea, no un flujo.** Los campos de `papers.json` se leyeron el 2026-12-23; los registros de Zenodo reciben versiones nuevas y nada aquí los actualiza. Para volver a leer las fuentes, ejecute `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="44 registros de Zenodo, uno por DOI de concepto con su versión más reciente; 44/44 DOI de concepto que remitieron en doi.org al título registrado el 2026-12-23; 28 repositorios públicos ligados a este índice, sin contar una edición para cita; 41 trabajos de ORCID sin DOI de Zenodo, listados aparte" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

**Artículo:** este repositorio no tiene ninguno. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) es un espacio de trabajo reservado al material del manuscrito; hoy contiene un README y un changelog vacío, y enlaza al repositorio [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), cuyos registros de Zenodo están en el grupo de simulación y resiliencia.

## Qué aporta este repositorio

1. **Una lista de los registros de Zenodo del autor.** 44 registros, uno por DOI de concepto con su versión más reciente, en tres grupos, en las tablas de abajo y en [`papers.json`](papers.json), que un programa puede leer. Son los registros que nombran el ORCID del autor, hallados con la API pública de Zenodo.
2. **Cada DOI de concepto contrastado con su fuente.** Para cada DOI de concepto, `papers.json` registra el título, la versión más reciente, la fecha de publicación, el tipo de recurso y los creadores que Zenodo indicó el 2026-12-23, y los trabajos de ORCID que lo listan; la consulta del mismo DOI en doi.org devolvió el mismo título. `scripts/check_index.py --online` vuelve a leer ORCID, Zenodo, doi.org y GitHub e informa de las diferencias que encuentra; no compara qué repositorio corresponde a qué registro.
3. **Una discrepancia entre el texto y los datos hace fallar una prueba.** Las cifras de las imágenes y de los cinco README se leen de `papers.json` y las comprueban las pruebas de [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); cada registro tiene una fila en las tablas de abajo, y todos los DOI y enlaces a repositorios de este README deben figurar en `papers.json`. La opción `--online` vuelve a leer las fuentes e informa de diferencias.

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Grabación del terminal: python3 -I scripts/check_index.py informa de cada grupo del índice y de los trabajos de ORCID, termina con una línea que dice index consistent, y después las pruebas pasan" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## De un vistazo

|  |  |
|---|---|
| Alcance | los registros de Zenodo del autor (software, publicaciones, conjuntos de datos), sus repositorios, una edición para cita y los trabajos de ORCID sin DOI de Zenodo |
| Líneas de investigación | agentes de IA y software; simulación y resiliencia; datos, estadística y auditorías |
| Modelo de operación | un índice aquí; el trabajo en sí está en los repositorios enlazados |
| Registros de Zenodo listados | 44, uno por DOI de concepto: 24 software, 16 publicaciones, 4 conjuntos de datos |
| Repositorios enlazados | 28 ligados a los registros, más el repositorio de la edición para cita y uno sin DOI listado, ambos aparte |
| Trabajos en ORCID | 85: 44 con DOI de Zenodo, 41 sin él |
| Espacios de trabajo de artículo | 1 |
| Instantánea | 2026-12-23 |
| Código | `scripts/` y `tests/`: Python 3.10+; basta la biblioteca estándar, y una prueba también usa Pillow si está instalado |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # sin red: contrasta papers.json con README.md
python3 -I scripts/check_index.py --online   # consulta también ORCID, Zenodo, doi.org y GitHub
python3 -m unittest discover -s tests        # las imágenes y los cinco README
```

Salida esperada de la comprobación sin red:

```text
[OK] AI agents and software      21 records, 21 README rows agree
[OK] Simulation and resilience    9 records, 9 README rows agree
[OK] Data, statistics and audits 14 records, 14 README rows agree
[OK] citation edition: creator BaiFu, not the author
[OK] ORCID: 44 works with a Zenodo DOI, 41 of 41 without one listed apart
44 Zenodo records, 28 repositories, 1 citation edition, 41 ORCID works, no Zenodo DOI
snapshot 2026-12-23: index consistent
```

Con `--online`, sigue una línea por fuente (ORCID, Zenodo, doi.org, GitHub); `--verbose` lista cada DOI.

## Resultados

Lo que lista el índice, a 2026-12-23. Las tablas dan el DOI de concepto (siempre remite a la versión más reciente), la versión más reciente con su propio DOI, el tipo de recurso de Zenodo y el repositorio de la obra.

### Agentes de IA y software

| Obra | DOI de concepto | Versión más reciente | Tipo | Repositorio |
|---|---|---|---|---|
| LLM Contextizer | [10.5281/zenodo.18343437](https://doi.org/10.5281/zenodo.18343437) | [v0.1.1, 2026-01-22](https://doi.org/10.5281/zenodo.18343563) | software | [repo2llm](https://github.com/ulissesflores/repo2llm) |
| ASP — Anticipating Shadow Points | [10.5281/zenodo.20276631](https://doi.org/10.5281/zenodo.20276631) | [2.0.0, 2026-11-09](https://doi.org/10.5281/zenodo.24090006) | software | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| ASP: An Operational Pre-Mortem Skill for LLM Coding Agents | [10.5281/zenodo.24065968](https://doi.org/10.5281/zenodo.24065968) | [2.4, 2026-11-21](https://doi.org/10.5281/zenodo.24410420) | publicación | - |
| Graceful Refusals as Unsignalled Failures | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | [2.5, 2026-12-22](https://doi.org/10.5281/zenodo.25514569) | publicación | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| One Sentence Before the Plan | [10.5281/zenodo.24410436](https://doi.org/10.5281/zenodo.24410436) | [1.0, 2026-11-21](https://doi.org/10.5281/zenodo.24410437) | publicación | - |
| Claim records and what a coding agent says | [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761) | [1.1.0, 2026-11-24](https://doi.org/10.5281/zenodo.24489693) | software | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| Claim records and what a coding agent says: raw trial archive | [10.5281/zenodo.24450522](https://doi.org/10.5281/zenodo.24450522) | [2026-11-23](https://doi.org/10.5281/zenodo.24450523) | conjunto de datos | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| eilikrineia | [10.5281/zenodo.23752630](https://doi.org/10.5281/zenodo.23752630) | [1.0.1, 2026-10-30](https://doi.org/10.5281/zenodo.23820676) | software | [eilikrineia](https://github.com/ulissesflores/eilikrineia) |
| mythos-5-1-travas | [10.5281/zenodo.23287128](https://doi.org/10.5281/zenodo.23287128) | [1.0.0, 2026-10-10](https://doi.org/10.5281/zenodo.23287178) | software | [mythos-5-1-travas](https://github.com/ulissesflores/mythos-5-1-travas) |
| self-hosted-profile-mcp | [10.5281/zenodo.25531596](https://doi.org/10.5281/zenodo.25531596) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535136) | software | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consent Before Login (English) | [10.5281/zenodo.25531632](https://doi.org/10.5281/zenodo.25531632) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531633) | publicación | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimento antes do login (português) | [10.5281/zenodo.25531636](https://doi.org/10.5281/zenodo.25531636) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531637) | publicación | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimiento antes del inicio de sesión (español) | [10.5281/zenodo.25531638](https://doi.org/10.5281/zenodo.25531638) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531639) | publicación | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consenso prima del login (italiano) | [10.5281/zenodo.25531641](https://doi.org/10.5281/zenodo.25531641) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531642) | publicación | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| The self-correction ceiling | [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) | [0.1.1, 2026-11-07](https://doi.org/10.5281/zenodo.24043823) | software | [self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling) |
| claude-bootstrap | [10.5281/zenodo.21894809](https://doi.org/10.5281/zenodo.21894809) | [v1.0.0, 2026-08-11](https://doi.org/10.5281/zenodo.21894824) | software | [claude-bootstrap](https://github.com/ulissesflores/claude-bootstrap) |
| llm-memory-meter | [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274) | [1.0.0, 2026-08-15](https://doi.org/10.5281/zenodo.21941290) | software | [llm-memory-meter](https://github.com/ulissesflores/llm-memory-meter) |
| Who Holds the Lantern? | [10.5281/zenodo.25534302](https://doi.org/10.5281/zenodo.25534302) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25534303) | software | [who-holds-the-lantern](https://github.com/ulissesflores/who-holds-the-lantern) |
| noisy-tv-instrumentation | [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) | [1.0.0, 2026-08-03](https://doi.org/10.5281/zenodo.21764625) | software | [noisy-tv-instrumentation](https://github.com/ulissesflores/noisy-tv-instrumentation) |
| The Noisy TV in the Measurement Channel | [10.5281/zenodo.22112679](https://doi.org/10.5281/zenodo.22112679) | [v1.0.0, 2026-08-26](https://doi.org/10.5281/zenodo.22112936) | software | [noisy-tv-measurement-channel](https://github.com/ulissesflores/noisy-tv-measurement-channel) |
| Pre-registration, Time 1: Playing the equilibrium prescription | [10.5281/zenodo.25537495](https://doi.org/10.5281/zenodo.25537495) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25537496) | publicación | - |

### Simulación y resiliencia

| Obra | DOI de concepto | Versión más reciente | Tipo | Repositorio |
|---|---|---|---|---|
| Cellular Inference Mesh | [10.5281/zenodo.20108648](https://doi.org/10.5281/zenodo.20108648) | [0.4.0, 2026-12-22](https://doi.org/10.5281/zenodo.25517862) | software | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| O que a taxa de contingência move no p99 (português) | [10.5281/zenodo.25514742](https://doi.org/10.5281/zenodo.25514742) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514743) | publicación | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| What the fallback rate moves in the p99 (English) | [10.5281/zenodo.25514766](https://doi.org/10.5281/zenodo.25514766) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514767) | publicación | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| TechGrowth DES | [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058) | [v1.0.0, 2026-03-27](https://doi.org/10.5281/zenodo.19244059) | software | [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) |
| Blast-Radius Containment | [10.5281/zenodo.20769939](https://doi.org/10.5281/zenodo.20769939) | [1.0.0, 2026-06-20](https://doi.org/10.5281/zenodo.20769940) | software | [blast-radius-containment](https://github.com/ulissesflores/blast-radius-containment) |
| Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM) | [10.5281/zenodo.18275034](https://doi.org/10.5281/zenodo.18275034) | [v0.1.1, 2026-01-17](https://doi.org/10.5281/zenodo.18275035) | software | [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) |
| Yape architecture simulation (replication package) | [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535239) | software | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| The price of isolation (English) | [10.5281/zenodo.25533199](https://doi.org/10.5281/zenodo.25533199) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533200) | publicación | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| O preço do isolamento (português) | [10.5281/zenodo.25533202](https://doi.org/10.5281/zenodo.25533202) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533204) | publicación | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |

### Datos, estadística y auditorías

| Obra | DOI de concepto | Versión más reciente | Tipo | Repositorio |
|---|---|---|---|---|
| Mortality and violence against LGBT+ people in Brazil: data, code and checks | [10.5281/zenodo.23873858](https://doi.org/10.5281/zenodo.23873858) | [1.3.0, 2026-11-28](https://doi.org/10.5281/zenodo.24635451) | conjunto de datos | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortality and violence against LGBT+ people in Brazil (English) | [10.5281/zenodo.24487060](https://doi.org/10.5281/zenodo.24487060) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487061) | publicación | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortalidade e violência contra pessoas LGBT+ no Brasil (português) | [10.5281/zenodo.24487045](https://doi.org/10.5281/zenodo.24487045) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487046) | publicación | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Does a mayor improve a city beyond chance? | [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367) | [1.0.0, 2026-11-08](https://doi.org/10.5281/zenodo.24045296) | software | [rifle-gap-bias](https://github.com/ulissesflores/rifle-gap-bias) |
| When the threshold matters more than the model | [10.5281/zenodo.21708708](https://doi.org/10.5281/zenodo.21708708) | [1.2.1, 2026-12-11](https://doi.org/10.5281/zenodo.25081828) | software | [operating-point-dominance](https://github.com/ulissesflores/operating-point-dominance) |
| Grounding Doesn't Pay | [10.5281/zenodo.21445129](https://doi.org/10.5281/zenodo.21445129) | [v0.1.1, 2026-07-19](https://doi.org/10.5281/zenodo.21445390) | software | [grounding-doesnt-pay](https://github.com/ulissesflores/grounding-doesnt-pay) |
| Brazil governments fact-check and X-ray | [10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103) | [1.1.0, 2026-11-04](https://doi.org/10.5281/zenodo.23935141) | conjunto de datos | [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck) |
| When a trial registry outsources its own search (ReBEC) | [10.5281/zenodo.22102596](https://doi.org/10.5281/zenodo.22102596) | [1.1.1, 2026-09-04](https://doi.org/10.5281/zenodo.22311110) | publicación | [rebec-search-fidelity](https://github.com/ulissesflores/rebec-search-fidelity) |
| Escada de formulação | [10.5281/zenodo.23111438](https://doi.org/10.5281/zenodo.23111438) | [1.0.0, 2026-10-02](https://doi.org/10.5281/zenodo.23111548) | software | [eleicao-2026-escada-de-formulacao](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao) |
| Block storage decides the bill | [10.5281/zenodo.21955051](https://doi.org/10.5281/zenodo.21955051) | [1.7.1, 2026-08-16](https://doi.org/10.5281/zenodo.21968989) | software | [block-storage-tco](https://github.com/ulissesflores/block-storage-tco) |
| Accuracy without economic edge (English) | [10.5281/zenodo.25532860](https://doi.org/10.5281/zenodo.25532860) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535596) | software | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Acurácia sem vantagem econômica (português) | [10.5281/zenodo.25532921](https://doi.org/10.5281/zenodo.25532921) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25532922) | publicación | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Context-Window Occupancy vs. Per-Token Separability | [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566) | [0.1.0, 2026-09-28](https://doi.org/10.5281/zenodo.23022567) | software | [context-window-occupancy](https://github.com/ulissesflores/context-window-occupancy) |
| Frequency of source-code and pre-release leaks (replication package) | [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25537611) | conjunto de datos | [gta6-leak-frequency](https://github.com/ulissesflores/gta6-leak-frequency) |

### Edición para cita de software de otro autor

| Edición | DOI de concepto | Versión más reciente | Creador en el registro | Repositorio |
|---|---|---|---|---|
| MiroFish Citation Edition | [10.5281/zenodo.19189252](https://doi.org/10.5281/zenodo.19189252) | [0.1.2-citation.1, 2026-03-23](https://doi.org/10.5281/zenodo.19189253) | BaiFu | [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) |

### Repositorio sin DOI listado

| Repositorio | DOI |
|---|---|
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | ninguno listado |

- `repo2llm` (antes `llm-contextizer`): Zenodo tiene un segundo registro v0.1.1 publicado el mismo día, 10.5281/zenodo.18343438; el DOI de concepto 10.5281/zenodo.18343437 remite a 10.5281/zenodo.18343563.
- `mirofish-citation-edition` es un fork. El registro de su edición para cita en Zenodo nombra a BaiFu como creador, y su descripción nombra al autor de este índice como editor y curador de la edición. El software no es obra del autor.

### Trabajos de ORCID sin DOI de Zenodo

Listados tal como ORCID los muestra, sin DOI añadido aquí. Los enlaces son los que ORCID registra; la comprobación no los abre.

<details>
<summary>41 trabajos</summary>

| Año | Título | Enlace |
|---|---|---|
| 2026 | Pre-registration, Time 1: Playing the equilibrium prescription: language-model agents in a Kiyotaki and Wright search economy | [página](https://doi.org/10.17605/osf.io/5vhp6) |
| 2025 | A Lei de Little como Vetor de Resiliência e Qualidade: Uma Desconstrução Sistêmica em Projetos de Data Science | [página](https://ulissesflores.com/research/2025-little-law-resilience) |
| 2025 | Análise Preditiva de Ativos Financeiros com Modelos LSTM: Um Estudo de Caso Comparativo entre Bitcoin e Blue-Chips | [página](https://ulissesflores.com/research/2025-lstm-asset-prediction) |
| 2025 | Análise Termodinâmica e Engenharia de Sistemas Híbridos de Resfriamento Radiativo (PDRC) e Evaporativo em Edificações | [página](https://ulissesflores.com/whitepapers/2025-hybrid-cooling-thermodynamics) |
| 2025 | Arquiteturas Cloudless e Soberania de Dados em IoT: Mitigando Riscos de Vigilância Corporativa | [página](https://ulissesflores.com/whitepapers/2025-iot-data-sovereignty) |
| 2025 | Clube Santo: Plataforma Digital de Ensino Teológico e Comunidade | - |
| 2025 | Detecção de Fraudes em Cartões com Redes Neurais: MLP versus Autoencoder, Regressão Logística e Isolation Forest | [página](https://ulissesflores.com/research/2025-fraud-detection-mlp) |
| 2025 | Gerador de Contexto Semântico e Engenharia de Prompt para LLMs | - |
| 2025 | Orquestração de Ambientes Inteligentes: Integração Tuya, Zigbee e Home Assistant em Edge Computing | - |
| 2025 | Pipeline de Extração e Estruturação de Conhecimento de Mídias Audiovisuais | - |
| 2025 | Prototipagem de Estruturas Modulares em Alumínio e Painéis de Visualização Digital | - |
| 2025 | Simulação de Inteligência de Enxame (Swarm Intelligence) e Autômatos Celulares | - |
| 2024 | Análise Historiográfica e Arqueológica Exaustiva: A Historicidade de Jesus de Nazaré nas Fontes Extrabíblicas | [página](https://ulissesflores.com/research/2024-historicity-jesus-archaeology) |
| 2024 | Arquitetura de Microsserviços em Ambiente Serverless e Conteinerização | - |
| 2024 | Bitcoin como Ativo de Reserva e a Teoria da Moeda na Escola Austríaca: Uma Abordagem Praxeológica | [página](https://ulissesflores.com/research/2024-bitcoin-praxeology) |
| 2024 | Canonização Escribal: Análise Histórico-Crítica da Formação do Cânon do Antigo Testamento sob a Égide de Esdras | [página](https://ulissesflores.com/research/2024-scribal-canonization-ezra) |
| 2024 | Codex Hash Algo-Trading: Sistema Estocástico de Arbitragem e Alta Frequência (HFT) | - |
| 2024 | Fundamentos Transcendentes da Ordem Econômica: Uma Análise Institucional da Moeda e da Ineficiência Extrativa | [página](https://ulissesflores.com/essays/2024-theology-economic-order) |
| 2024 | Implementação de Ring Signatures e Endereços Furtivos para Privacidade Financeira em DLTs | [página](https://ulissesflores.com/whitepapers/2024-ring-signatures-privacy) |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea | - |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea (Módulo II) | - |
| 2024 | Plataforma de Análise de Dados Políticos e Monitoramento Legislativo | - |
| 2024 | Protocolo de Crowdfunding Privativo: Implementação de Ring Signatures e Tecnologia Monero | - |
| 2024 | Transformação Ágil e Engenharia de Fluxo em Data Science no Agronegócio 4.0: Uma Análise via Método Kanban | [página](https://ulissesflores.com/whitepapers/2024-agritech-agile-flow) |
| 2024 | Tratado Exegético sobre a Representação da Moralidade e Antropologia no Cânon Bíblico | [página](https://ulissesflores.com/essays/2024-exegetical-treatise-anthropology) |
| 2023 | A Coroa e a Cruz: Análise Teológica e Fenomenológica das Aparições Marianas e o Sincretismo Religioso | [página](https://ulissesflores.com/research/2023-marian-apparitions-critique) |
| 2023 | BioBytes: Sistema de Preservação Digital de Memória e Herança Biográfica | - |
| 2023 | Desafios da Herança Digital: Preservação de Memória e Identidade Pós-Mortem em Ambientes Criptografados | [página](https://ulissesflores.com/whitepapers/2023-digital-legacy) |
| 2023 | Gerador de Entropia e Gestão de Chaves Privadas (Key Management System) | - |
| 2023 | O Clube Santo: Arqueologia Espiritual, Teológica e Visual do Metodismo Primitivo em Oxford | [página](https://ulissesflores.com/research/2023-holy-club-methodism) |
| 2023 | Time-Ledger System: Plataforma de Tokenização para Economia do Cuidado | - |
| 2022 | A Teologia da Esperança em Tempos de Crise: Uma Perspectiva de Resiliência Espiritual | [página](https://ulissesflores.com/essays/2022-theology-of-hope) |
| 2022 | Sistema de Validação Estocástica e Análise Combinatória para Loterias Federais | - |
| 2020 | Metodologias Ativas no Ensino de Lógica de Programação com Hardware Livre | [página](https://ulissesflores.com/essays/2020-robotics-education) |
| 2020 | Robótica Educacional e Lógica de Programação para Jovens | - |
| 2019 | Implementação de DLT Permissionada para Aplicações Bancárias | - |
| 2018 | GoldenLeaf: Sistema Embarcado para Controle Ambiental e Agricultura de Precisão | - |
| 2017 | Teoria do Caos: Emergência e Auto-organização em Mercados Não-Lineares | [página](https://ulissesflores.com/essays/2017-chaos-theory-economics) |
| 2016 | Algoritmo de Cálculo Atuarial e Simulação de Aposentadoria | - |
| 2015 | ERP-SIS: Sistema Integrado de Gestão Financeira e Corporativa | - |
| 1998 | Sistemas de Processamento de Dados Financeiros em Ambientes Legados | - |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Lo que lista el índice, contado desde papers.json: Registros de Zenodo (DOI de concepto) 44; Agentes de IA y software 21; Simulación y resiliencia 9; Datos, estadística y auditorías 14; Repositorios enlazados 28; Trabajos en ORCID 85; Trabajos de ORCID sin DOI de Zenodo 41; Edición para cita de software de otro autor 1" src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Qué se afirma y qué no

| Afirmado | No afirmado |
|---|---|
| `papers.json` lista 44 registros de Zenodo (uno por DOI de concepto), 28 repositorios, una edición para cita y 41 trabajos de ORCID sin DOI de Zenodo; cada registro tiene una fila en las tablas, y este README no cita ningún DOI, ni otro repositorio que este, que `papers.json` no registre | Que la lista esté completa: contiene los registros que nombran el ORCID del autor y los trabajos que ORCID muestra, más la edición para cita y el repositorio listado aparte |
| El 2026-12-23, cada uno de los 44 DOI de concepto remitió en doi.org al título registrado, y Zenodo devolvió la versión más reciente, la fecha y los creadores registrados | Que los DOI sigan funcionando hoy, o que la versión indicada sea todavía la más reciente |
| El autor de este índice figura como creador en 44 de los 44 registros; 24 son de tipo software, 16 publicaciones y 4 conjuntos de datos | Que un registro sea un artículo revisado por pares: el tipo de Zenodo no dice nada sobre revisión |
| Los 41 trabajos de ORCID sin DOI de Zenodo se listan tal como ORCID los muestra, sin DOI añadido | Que sus enlaces se hayan abierto: la comprobación no los sigue |
| Las cifras de las imágenes y de los cinco README son las que `papers.json` produce | Afirmaciones sobre el contenido o los resultados de los repositorios enlazados: cada uno tiene las suyas |
| El espacio de trabajo `papers/yape-cellular-autonomy` existe y contiene un README y un changelog vacío | Que algún archivo del manuscrito, o el artículo en sí, esté en este repositorio: ninguno lo está |
| `mirofish-citation-edition` se lista aparte como edición para cita, y su registro nombra a BaiFu como creador | Que el software sea obra del autor: no lo es |

## Integridad

Este repositorio no tiene sello de hash: guarda un índice, no resultados. Lo que se puede comprobar es la concordancia entre el índice, el texto y las fuentes:

```bash
python3 -I scripts/check_index.py            # papers.json y README.md concuerdan, en ambos sentidos
python3 -I scripts/check_index.py --online   # vuelve a leer ORCID, Zenodo, doi.org y GitHub e informa de diferencias
```

El workflow de CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) ejecuta la comprobación sin red y las pruebas en los pull requests hacia `main`.

## Estructura

```text
papers.json                 el índice: registros de Zenodo, repositorios, edición para cita, trabajos de ORCID sin DOI de Zenodo (instantánea fechada)
scripts/check_index.py      índice contra el README; --online lee ORCID, Zenodo, doi.org y GitHub
tests/                      cifras de las imágenes, de los cinco README y de la comprobación del índice
assets/brand/               banner, tarjetas y gráfico del README (generados a partir de papers.json)
assets/demo/                grabación de terminal
papers/                     espacios de trabajo de artículo
docs/                       decisiones (adr/) y archivos de la comunidad en cuatro idiomas más
.github/                    CI, CodeQL, Scorecard, formularios de issues
CITATION.cff, LICENSE, LICENSES/, ...metadatos de citación, textos de licencia (LICENSES/), políticas
```

## Cómo contribuir, seguridad, licencia

[docs/community/CONTRIBUTING.es.md](docs/community/CONTRIBUTING.es.md) · [docs/community/CODE_OF_CONDUCT.es.md](docs/community/CODE_OF_CONDUCT.es.md) · [SECURITY.md](SECURITY.md) (informe vulnerabilidades en privado; solo en inglés) · licencia: texto y datos bajo [CC BY 4.0](LICENSE), workflows y scripts bajo [Apache-2.0](LICENSES/Apache-2.0.txt), con la regla por ruta en [`REUSE.toml`](REUSE.toml); la marca del laboratorio queda fuera de ambas, véase [`NOTICE`](NOTICE).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sitio web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[Página del proyecto](https://ulissesflores.com/es/repositorios/ulissesflores-research)

Otros enlaces: [LinkedIn](https://linkedin.ulissesflores.com).

## Cómo citar

Este repositorio no tiene DOI propio (`CITATION.cff` no registra ninguno). Para citar un registro de Zenodo listado aquí, cite ese registro: use su DOI de concepto, que siempre remite a la versión más reciente, o, para fijar una versión, el DOI de la columna "Versión más reciente". Para citar el índice en sí, use la entrada de abajo. Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).

```bibtex
@software{flores_ulissesflores_research,
  author = {Flores, Carlos Ulisses},
  title  = {Ulisses Flores Research},
  year   = {2026},
  url    = {https://github.com/ulissesflores/ulissesflores-research}
}
```

## Referencias fundamentales

- API REST de Zenodo, la fuente de los campos de los registros: <https://developers.zenodo.org/>
- Citation File Format: <https://citation-file-format.github.io/>
- CodeMeta: <https://codemeta.github.io/>
