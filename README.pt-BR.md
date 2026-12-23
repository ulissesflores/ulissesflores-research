<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="ulissesflores-research: 44 registros do Zenodo, 28 repositórios públicos e mais 41 trabalhos do ORCID, contados no ORCID, no Zenodo e no GitHub em 2026-12-23." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Um índice dos 44 registros do autor no Zenodo, dos repositórios ligados a eles e dos trabalhos do ORCID sem DOI do Zenodo, lidos em 2026-12-23.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![licença: CC BY 4.0](https://img.shields.io/badge/licença-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOIs conferidos 44/44](https://img.shields.io/badge/DOIs%20conferidos-44%2F44-0f766e)
![retrato 2026-12-23](https://img.shields.io/badge/retrato-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Achado.** Em 2026-12-23 o autor tinha **44** registros no Zenodo, ligados a **28** repositórios públicos; cada DOI de conceito levou, no doi.org, ao título registrado em [`papers.json`](papers.json). Outros **41** trabalhos no ORCID não têm DOI do Zenodo e estão listados à parte. Uma edição para citação de software de outro autor também está à parte, com o criador original.

> [!WARNING]
> **Um retrato, não um feed.** Os campos do `papers.json` foram lidos em 2026-12-23; registros do Zenodo ganham versões novas e nada aqui os atualiza. Para ler as fontes de novo, rode `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="44 registros do Zenodo, um por DOI de conceito com a versão mais nova; 44/44 DOIs de conceito que levaram, no doi.org, ao título registrado em 2026-12-23; 28 repositórios públicos ligados a este índice, sem contar uma edição para citação; 41 trabalhos do ORCID sem DOI do Zenodo, listados à parte" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

**Artigo:** este repositório não tem nenhum. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) é um espaço de trabalho reservado ao material do manuscrito; hoje tem um README e um changelog vazio, e aponta para o repositório [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), cujos registros no Zenodo estão no grupo de simulação e resiliência.

## Contribuição deste repositório

1. **Uma lista dos registros do Zenodo do autor.** 44 registros, um por DOI de conceito com a versão mais nova, em três grupos, nas tabelas abaixo e em [`papers.json`](papers.json), que um programa consegue ler. São os registros que citam o ORCID do autor, achados pela API pública do Zenodo.
2. **Cada DOI de conceito conferido com a sua fonte.** Para cada DOI de conceito, o `papers.json` registra o título, a versão mais nova, a data de publicação, o tipo de recurso e os criadores que o Zenodo informou em 2026-12-23, e os trabalhos do ORCID que o listam; o doi.org foi consultado com o mesmo DOI e devolveu o mesmo título. `scripts/check_index.py --online` consulta de novo ORCID, Zenodo, doi.org e GitHub e aponta as diferenças que encontra; não compara qual repositório corresponde a qual registro.
3. **Uma divergência entre o texto e os dados faz um teste falhar.** Os números das imagens e dos cinco READMEs são lidos do `papers.json` e verificados por [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); cada registro tem uma linha nas tabelas abaixo, e todos os DOIs e links de repositório deste README precisam constar em `papers.json`. A opção `--online` consulta as fontes de novo e aponta diferenças.

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Gravação do terminal: python3 -I scripts/check_index.py informa cada grupo do índice e os trabalhos do ORCID, termina com uma linha que diz index consistent, e em seguida os testes passam" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## Em resumo

|  |  |
|---|---|
| Escopo | os registros do Zenodo do autor (software, publicações, conjuntos de dados), os repositórios das obras, uma edição para citação e os trabalhos do ORCID sem DOI do Zenodo |
| Linhas de pesquisa | agentes de IA e software; simulação e resiliência; dados, estatística e auditorias |
| Modelo de operação | um índice aqui; o trabalho em si fica nos repositórios ligados |
| Registros do Zenodo listados | 44, um por DOI de conceito: 24 software, 16 publicações, 4 conjuntos de dados |
| Repositórios ligados | 28 ligados aos registros, mais o repositório da edição para citação e um repositório sem DOI listado, ambos à parte |
| Trabalhos no ORCID | 85: 44 com DOI do Zenodo, 41 sem |
| Espaços de trabalho de artigo | 1 |
| Retrato | 2026-12-23 |
| Código | `scripts/` e `tests/`: Python 3.10+; a biblioteca padrão basta, e um teste também usa o Pillow quando instalado |

## Início rápido

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # offline: confere papers.json com o README.md
python3 -I scripts/check_index.py --online   # consulta também ORCID, Zenodo, doi.org e GitHub
python3 -m unittest discover -s tests        # as imagens e os cinco READMEs
```

Saída esperada da conferência offline:

```text
[OK] AI agents and software      21 records, 21 README rows agree
[OK] Simulation and resilience    9 records, 9 README rows agree
[OK] Data, statistics and audits 14 records, 14 README rows agree
[OK] citation edition: creator BaiFu, not the author
[OK] ORCID: 44 works with a Zenodo DOI, 41 of 41 without one listed apart
44 Zenodo records, 28 repositories, 1 citation edition, 41 ORCID works, no Zenodo DOI
snapshot 2026-12-23: index consistent
```

Com `--online`, segue uma linha por fonte (ORCID, Zenodo, doi.org, GitHub); `--verbose` lista cada DOI.

## Resultados

O que o índice lista, em 2026-12-23. As tabelas trazem o DOI de conceito (ele sempre leva à versão mais nova), a versão mais nova com o seu próprio DOI, o tipo de recurso do Zenodo e o repositório da obra.

### Agentes de IA e software

| Obra | DOI de conceito | Versão mais nova | Tipo | Repositório |
|---|---|---|---|---|
| LLM Contextizer | [10.5281/zenodo.18343437](https://doi.org/10.5281/zenodo.18343437) | [v0.1.1, 2026-01-22](https://doi.org/10.5281/zenodo.18343563) | software | [repo2llm](https://github.com/ulissesflores/repo2llm) |
| ASP — Anticipating Shadow Points | [10.5281/zenodo.20276631](https://doi.org/10.5281/zenodo.20276631) | [2.0.0, 2026-11-09](https://doi.org/10.5281/zenodo.24090006) | software | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| ASP: An Operational Pre-Mortem Skill for LLM Coding Agents | [10.5281/zenodo.24065968](https://doi.org/10.5281/zenodo.24065968) | [2.4, 2026-11-21](https://doi.org/10.5281/zenodo.24410420) | publicação | - |
| Graceful Refusals as Unsignalled Failures | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | [2.5, 2026-12-22](https://doi.org/10.5281/zenodo.25514569) | publicação | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| One Sentence Before the Plan | [10.5281/zenodo.24410436](https://doi.org/10.5281/zenodo.24410436) | [1.0, 2026-11-21](https://doi.org/10.5281/zenodo.24410437) | publicação | - |
| Claim records and what a coding agent says | [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761) | [1.1.0, 2026-11-24](https://doi.org/10.5281/zenodo.24489693) | software | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| Claim records and what a coding agent says: raw trial archive | [10.5281/zenodo.24450522](https://doi.org/10.5281/zenodo.24450522) | [2026-11-23](https://doi.org/10.5281/zenodo.24450523) | conjunto de dados | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| eilikrineia | [10.5281/zenodo.23752630](https://doi.org/10.5281/zenodo.23752630) | [1.0.1, 2026-10-30](https://doi.org/10.5281/zenodo.23820676) | software | [eilikrineia](https://github.com/ulissesflores/eilikrineia) |
| mythos-5-1-travas | [10.5281/zenodo.23287128](https://doi.org/10.5281/zenodo.23287128) | [1.0.0, 2026-10-10](https://doi.org/10.5281/zenodo.23287178) | software | [mythos-5-1-travas](https://github.com/ulissesflores/mythos-5-1-travas) |
| self-hosted-profile-mcp | [10.5281/zenodo.25531596](https://doi.org/10.5281/zenodo.25531596) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535136) | software | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consent Before Login (English) | [10.5281/zenodo.25531632](https://doi.org/10.5281/zenodo.25531632) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531633) | publicação | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimento antes do login (português) | [10.5281/zenodo.25531636](https://doi.org/10.5281/zenodo.25531636) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531637) | publicação | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimiento antes del inicio de sesión (español) | [10.5281/zenodo.25531638](https://doi.org/10.5281/zenodo.25531638) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531639) | publicação | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consenso prima del login (italiano) | [10.5281/zenodo.25531641](https://doi.org/10.5281/zenodo.25531641) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531642) | publicação | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| The self-correction ceiling | [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) | [0.1.1, 2026-11-07](https://doi.org/10.5281/zenodo.24043823) | software | [self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling) |
| claude-bootstrap | [10.5281/zenodo.21894809](https://doi.org/10.5281/zenodo.21894809) | [v1.0.0, 2026-08-11](https://doi.org/10.5281/zenodo.21894824) | software | [claude-bootstrap](https://github.com/ulissesflores/claude-bootstrap) |
| llm-memory-meter | [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274) | [1.0.0, 2026-08-15](https://doi.org/10.5281/zenodo.21941290) | software | [llm-memory-meter](https://github.com/ulissesflores/llm-memory-meter) |
| Who Holds the Lantern? | [10.5281/zenodo.25534302](https://doi.org/10.5281/zenodo.25534302) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25534303) | software | [who-holds-the-lantern](https://github.com/ulissesflores/who-holds-the-lantern) |
| noisy-tv-instrumentation | [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) | [1.0.0, 2026-08-03](https://doi.org/10.5281/zenodo.21764625) | software | [noisy-tv-instrumentation](https://github.com/ulissesflores/noisy-tv-instrumentation) |
| The Noisy TV in the Measurement Channel | [10.5281/zenodo.22112679](https://doi.org/10.5281/zenodo.22112679) | [v1.0.0, 2026-08-26](https://doi.org/10.5281/zenodo.22112936) | software | [noisy-tv-measurement-channel](https://github.com/ulissesflores/noisy-tv-measurement-channel) |
| Pre-registration, Time 1: Playing the equilibrium prescription | [10.5281/zenodo.25537495](https://doi.org/10.5281/zenodo.25537495) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25537496) | publicação | - |

### Simulação e resiliência

| Obra | DOI de conceito | Versão mais nova | Tipo | Repositório |
|---|---|---|---|---|
| Cellular Inference Mesh | [10.5281/zenodo.20108648](https://doi.org/10.5281/zenodo.20108648) | [0.4.0, 2026-12-22](https://doi.org/10.5281/zenodo.25517862) | software | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| O que a taxa de contingência move no p99 (português) | [10.5281/zenodo.25514742](https://doi.org/10.5281/zenodo.25514742) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514743) | publicação | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| What the fallback rate moves in the p99 (English) | [10.5281/zenodo.25514766](https://doi.org/10.5281/zenodo.25514766) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514767) | publicação | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| TechGrowth DES | [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058) | [v1.0.0, 2026-03-27](https://doi.org/10.5281/zenodo.19244059) | software | [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) |
| Blast-Radius Containment | [10.5281/zenodo.20769939](https://doi.org/10.5281/zenodo.20769939) | [1.0.0, 2026-06-20](https://doi.org/10.5281/zenodo.20769940) | software | [blast-radius-containment](https://github.com/ulissesflores/blast-radius-containment) |
| Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM) | [10.5281/zenodo.18275034](https://doi.org/10.5281/zenodo.18275034) | [v0.1.1, 2026-01-17](https://doi.org/10.5281/zenodo.18275035) | software | [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) |
| Yape architecture simulation (replication package) | [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535239) | software | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| The price of isolation (English) | [10.5281/zenodo.25533199](https://doi.org/10.5281/zenodo.25533199) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533200) | publicação | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| O preço do isolamento (português) | [10.5281/zenodo.25533202](https://doi.org/10.5281/zenodo.25533202) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533204) | publicação | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |

### Dados, estatística e auditorias

| Obra | DOI de conceito | Versão mais nova | Tipo | Repositório |
|---|---|---|---|---|
| Mortality and violence against LGBT+ people in Brazil: data, code and checks | [10.5281/zenodo.23873858](https://doi.org/10.5281/zenodo.23873858) | [1.3.0, 2026-11-28](https://doi.org/10.5281/zenodo.24635451) | conjunto de dados | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortality and violence against LGBT+ people in Brazil (English) | [10.5281/zenodo.24487060](https://doi.org/10.5281/zenodo.24487060) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487061) | publicação | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortalidade e violência contra pessoas LGBT+ no Brasil (português) | [10.5281/zenodo.24487045](https://doi.org/10.5281/zenodo.24487045) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487046) | publicação | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Does a mayor improve a city beyond chance? | [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367) | [1.0.0, 2026-11-08](https://doi.org/10.5281/zenodo.24045296) | software | [rifle-gap-bias](https://github.com/ulissesflores/rifle-gap-bias) |
| When the threshold matters more than the model | [10.5281/zenodo.21708708](https://doi.org/10.5281/zenodo.21708708) | [1.2.1, 2026-12-11](https://doi.org/10.5281/zenodo.25081828) | software | [operating-point-dominance](https://github.com/ulissesflores/operating-point-dominance) |
| Grounding Doesn't Pay | [10.5281/zenodo.21445129](https://doi.org/10.5281/zenodo.21445129) | [v0.1.1, 2026-07-19](https://doi.org/10.5281/zenodo.21445390) | software | [grounding-doesnt-pay](https://github.com/ulissesflores/grounding-doesnt-pay) |
| Brazil governments fact-check and X-ray | [10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103) | [1.1.0, 2026-11-04](https://doi.org/10.5281/zenodo.23935141) | conjunto de dados | [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck) |
| When a trial registry outsources its own search (ReBEC) | [10.5281/zenodo.22102596](https://doi.org/10.5281/zenodo.22102596) | [1.1.1, 2026-09-04](https://doi.org/10.5281/zenodo.22311110) | publicação | [rebec-search-fidelity](https://github.com/ulissesflores/rebec-search-fidelity) |
| Escada de formulação | [10.5281/zenodo.23111438](https://doi.org/10.5281/zenodo.23111438) | [1.0.0, 2026-10-02](https://doi.org/10.5281/zenodo.23111548) | software | [eleicao-2026-escada-de-formulacao](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao) |
| Block storage decides the bill | [10.5281/zenodo.21955051](https://doi.org/10.5281/zenodo.21955051) | [1.7.1, 2026-08-16](https://doi.org/10.5281/zenodo.21968989) | software | [block-storage-tco](https://github.com/ulissesflores/block-storage-tco) |
| Accuracy without economic edge (English) | [10.5281/zenodo.25532860](https://doi.org/10.5281/zenodo.25532860) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535596) | software | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Acurácia sem vantagem econômica (português) | [10.5281/zenodo.25532921](https://doi.org/10.5281/zenodo.25532921) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25532922) | publicação | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Context-Window Occupancy vs. Per-Token Separability | [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566) | [0.1.0, 2026-09-28](https://doi.org/10.5281/zenodo.23022567) | software | [context-window-occupancy](https://github.com/ulissesflores/context-window-occupancy) |
| Frequency of source-code and pre-release leaks (replication package) | [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25537611) | conjunto de dados | [gta6-leak-frequency](https://github.com/ulissesflores/gta6-leak-frequency) |

### Edição para citação de software de outro autor

| Edição | DOI de conceito | Versão mais nova | Criador no registro | Repositório |
|---|---|---|---|---|
| MiroFish Citation Edition | [10.5281/zenodo.19189252](https://doi.org/10.5281/zenodo.19189252) | [0.1.2-citation.1, 2026-03-23](https://doi.org/10.5281/zenodo.19189253) | BaiFu | [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) |

### Repositório sem DOI listado

| Repositório | DOI |
|---|---|
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | nenhum listado |

- `repo2llm` (antes `llm-contextizer`): o Zenodo tem um segundo registro v0.1.1 publicado no mesmo dia, 10.5281/zenodo.18343438; o DOI de conceito 10.5281/zenodo.18343437 leva a 10.5281/zenodo.18343563.
- `mirofish-citation-edition` é um fork. O registro da edição para citação, no Zenodo, nomeia BaiFu como criador, e a descrição nomeia o autor deste índice como editor e curador da edição. O software não é obra do autor.

### Trabalhos do ORCID sem DOI do Zenodo

Listados como o ORCID os mostra, sem DOI acrescentado aqui. Os links são os que o ORCID registra; a conferência não os abre.

<details>
<summary>41 trabalhos</summary>

| Ano | Título | Link |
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
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="O que o índice lista, contado a partir de papers.json: Registros do Zenodo (DOIs de conceito) 44; Agentes de IA e software 21; Simulação e resiliência 9; Dados, estatística e auditorias 14; Repositórios ligados 28; Trabalhos no ORCID 85; Trabalhos do ORCID sem DOI do Zenodo 41; Edição para citação de software de outro autor 1" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## O que é e o que não é afirmado

| Afirmado | Não afirmado |
|---|---|
| O `papers.json` lista 44 registros do Zenodo (um por DOI de conceito), 28 repositórios, uma edição para citação e 41 trabalhos do ORCID sem DOI do Zenodo; cada registro tem uma linha nas tabelas, e este README não cita DOI, nem repositório além deste, que o `papers.json` não registre | Que a lista esteja completa: ela traz os registros que citam o ORCID do autor e os trabalhos que o ORCID mostra, mais a edição para citação e o repositório listado à parte |
| Em 2026-12-23, cada um dos 44 DOIs de conceito levou, no doi.org, ao título registrado, e o Zenodo informou a versão mais nova, a data e os criadores registrados | Que os DOIs ainda funcionem hoje, ou que a versão listada seja a mais nova |
| O autor deste índice consta como criador em 44 dos 44 registros; 24 são do tipo software, 16 publicações e 4 conjuntos de dados | Que um registro seja artigo revisado por pares: o tipo do Zenodo não diz nada sobre revisão |
| Os 41 trabalhos do ORCID sem DOI do Zenodo estão listados como o ORCID os mostra, sem DOI acrescentado | Que os links tenham sido abertos: a conferência não os segue |
| Os números das imagens e dos cinco READMEs são os que o `papers.json` produz | Qualquer coisa sobre o conteúdo ou os resultados dos repositórios ligados: cada um tem as suas afirmações |
| O espaço de trabalho `papers/yape-cellular-autonomy` existe e tem um README e um changelog vazio | Que algum arquivo do manuscrito, ou o próprio artigo, esteja neste repositório: nenhum está |
| `mirofish-citation-edition` está listado à parte como edição para citação, e o seu registro nomeia BaiFu como criador | Que o software seja obra do autor: não é |

## Integridade

Este repositório não tem selo de hash: guarda um índice, não resultados. O que se pode verificar é a concordância entre índice, texto e fontes:

```bash
python3 -I scripts/check_index.py            # papers.json e README.md concordam, nos dois sentidos
python3 -I scripts/check_index.py --online   # consulta de novo ORCID, Zenodo, doi.org e GitHub e aponta diferenças
```

O workflow de CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) roda a conferência offline e os testes nos pull requests para o `main`.

## Estrutura

```text
papers.json                 o índice: registros do Zenodo, repositórios, edição para citação, trabalhos do ORCID sem DOI do Zenodo (retrato datado)
scripts/check_index.py      índice contra o README; --online consulta ORCID, Zenodo, doi.org e GitHub
tests/                      valores das imagens, dos cinco READMEs e da conferência do índice
assets/brand/               banner, cartões e gráfico do README (gerados a partir de papers.json)
assets/demo/                gravação de terminal
papers/                     espaços de trabalho de artigo
docs/                       decisões (adr/) e arquivos da comunidade em mais quatro idiomas
.github/                    CI, CodeQL, Scorecard, formulários de issue
CITATION.cff, LICENSE, LICENSES/, ...metadados de citação, textos de licença (LICENSES/), políticas
```

## Como contribuir, segurança, licença

[docs/community/CONTRIBUTING.pt-BR.md](docs/community/CONTRIBUTING.pt-BR.md) · [docs/community/CODE_OF_CONDUCT.pt-BR.md](docs/community/CODE_OF_CONDUCT.pt-BR.md) · [SECURITY.md](SECURITY.md) (relate vulnerabilidades em privado; só em inglês) · licença: texto e dados em [CC BY 4.0](LICENSE), workflows e scripts em [Apache-2.0](LICENSES/Apache-2.0.txt), com a regra por caminho em [`REUSE.toml`](REUSE.toml); a marca do laboratório não é abrangida por nenhuma das duas, veja o [`NOTICE`](NOTICE).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Site](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[Página do projeto](https://ulissesflores.com/repositorios/ulissesflores-research)

Outros links: [LinkedIn](https://linkedin.ulissesflores.com).

## Como citar

Este repositório não tem DOI próprio (o `CITATION.cff` não registra nenhum). Para citar um registro do Zenodo listado aqui, cite esse registro: use o DOI de conceito dele, que sempre leva à versão mais nova, ou, para fixar uma versão, o DOI da coluna "Versão mais nova". Para citar o índice em si, use a entrada abaixo. Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

```bibtex
@software{flores_ulissesflores_research,
  author = {Flores, Carlos Ulisses},
  title  = {Ulisses Flores Research},
  year   = {2026},
  url    = {https://github.com/ulissesflores/ulissesflores-research}
}
```

## Referências fundamentais

- API REST do Zenodo, a fonte dos campos dos registros: <https://developers.zenodo.org/>
- Citation File Format: <https://citation-file-format.github.io/>
- CodeMeta: <https://codemeta.github.io/>
