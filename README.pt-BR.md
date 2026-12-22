<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="ulissesflores-research: 6 repositórios públicos e 4 DOIs do Zenodo, cada um conferido com a fonte em 2026-12-22." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Onde a pesquisa está publicada: 6 repositórios públicos e 4 DOIs do Zenodo, cada um conferido com a fonte em 2026-12-22.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![licença: CC BY 4.0](https://img.shields.io/badge/licença-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOIs conferidos 4/4](https://img.shields.io/badge/DOIs%20conferidos-4%2F4-0f766e)
![retrato 2026-12-22](https://img.shields.io/badge/retrato-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Achado.** Em **2026-12-22** este índice lista **6** repositórios públicos, **4** deles com DOI do Zenodo. Cada um dos **4** DOIs levou a um registro do Zenodo cujo título é o registrado em [`papers.json`](papers.json). Os registros são depósitos de software, não artigos; em **3** dos 4 o criador é o autor deste índice, e o outro, uma edição do software original, credita o autor do software original. O repositório tem **1** espaço de trabalho de artigo, que aponta para **1** repositório.

> [!WARNING]
> **Um retrato, não um feed.** Os campos do Zenodo e do GitHub em `papers.json` foram lidos em 2026-12-22 e nada aqui os atualiza. Registros ganham versões novas e repositórios mudam de nome: para ler os DOIs de novo, rode `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="6 repositórios públicos ligados a este índice, 5 em destaque no README; 4/4 DOIs do Zenodo listados aqui, cada um levando a um registro em 2026-12-22; 3/4 registros de DOI com o autor deste índice como criador; o outro credita o autor do software original; 1 espaço de trabalho de artigo neste repositório; ele aponta para 1 repositório" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

**Artigo:** este repositório não tem artigo próprio. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) é um espaço de trabalho reservado ao material do manuscrito; hoje tem um README e um changelog vazio, e aponta para o repositório [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), que se descreve como um estudo de simulação pré-registrado, com execuções seladas e artigo em inglês e português. Este índice não lista DOI desse repositório.

## Contribuição deste repositório

1. **Uma lista de onde o trabalho está publicado.** 6 repositórios públicos (5 em destaque, 1 ligado apenas a partir do espaço de trabalho de artigo) e 4 DOIs do Zenodo, na tabela abaixo e em [`papers.json`](papers.json), que um programa consegue ler.
2. **Cada DOI conferido com a sua fonte.** Para cada um dos 4 DOIs, o `papers.json` registra o título, a versão, a data de publicação, o tipo de recurso e os criadores informados pelo Zenodo em 2026-12-22; o doi.org foi consultado pelo mesmo DOI e devolveu o mesmo título. O `scripts/check_index.py --online` lê de novo o doi.org, os registros do Zenodo e os repositórios do GitHub e relata cada campo que difere.
3. **Uma divergência entre o texto e os dados faz um teste falhar.** Os números das imagens e dos cinco READMEs são lidos de `papers.json` e verificados por [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); cada repositório tem uma linha na tabela de resultados, com o seu DOI quando lista um, e todos os DOIs e links de repositório deste README precisam constar em `papers.json`. A opção `--online` verifica se o `papers.json` ainda confere com as fontes.

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Gravação de terminal: python3 -I scripts/check_index.py lista cada DOI do índice com repositório, versão e data, termina com uma linha que diz index consistent, e em seguida os testes passam" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## Em resumo

|  |  |
|---|---|
| Escopo | artigos, artefatos de software e materiais destinados a releases; nenhum conjunto de dados é listado |
| Linhas de pesquisa | sistemas e ferramentas de IA; simulação e sistemas complexos; resiliência ciberfinanceira; infraestrutura de software acadêmico |
| Modelo de operação | um índice aqui; implementação, testes e releases ficam em cada repositório ligado |
| Repositórios ligados | 6 (5 em destaque, 1 ligado apenas a partir do espaço de trabalho de artigo) |
| DOIs do Zenodo listados | 4, todos DOIs de versão (os DOIs que abrangem todas as versões estão em `papers.json`), todos do tipo software |
| Espaços de trabalho de artigo | 1 |
| Retrato | 2026-12-22 |
| Código | `scripts/` e `tests/`: Python 3.10+; a biblioteca padrão basta, e um teste também usa o Pillow quando instalado |

## Início rápido

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # offline: confere papers.json com este README
python3 -I scripts/check_index.py --online   # consulta também o doi.org para cada DOI
python3 -m unittest discover -s tests        # as imagens e os cinco READMEs
```

Saída esperada da conferência offline:

```text
[OK] 10.5281/zenodo.18343438  repo2llm  v0.1.1  2026-01-22  software
[OK] 10.5281/zenodo.19244059  mit508-techgrowth-des  v1.0.0  2026-03-27  software
[OK] 10.5281/zenodo.18275035  cyberfinancial-resilience-lrblstm  v0.1.1  2026-01-17  software
[OK] 10.5281/zenodo.19189253  mirofish-citation-edition  0.1.2-citation.1  2026-03-23  software
6 repositories linked, 4 DOIs listed, 3 records name the author as creator, 1 paper workspace
snapshot 2026-12-22: index consistent
```

Com `--online`, vêm mais linhas: uma do doi.org e uma do registro do Zenodo para cada DOI, e uma do repositório do GitHub para cada entrada.

## Resultados

Conteúdo do índice em 2026-12-22:

| Repositório | DOI listado | Registro no Zenodo | Criador no registro |
|---|---|---|---|
| [repo2llm](https://github.com/ulissesflores/repo2llm) (listado antes como `llm-contextizer`) | [10.5281/zenodo.18343438](https://doi.org/10.5281/zenodo.18343438) | v0.1.1, 2026-01-22 | Flores, Carlos Ulisses |
| [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) | [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059) | v1.0.0, 2026-03-27 | Flores, Carlos Ulisses |
| [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) | [10.5281/zenodo.18275035](https://doi.org/10.5281/zenodo.18275035) | v0.1.1, 2026-01-17 | Flores, Carlos Ulisses |
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | nenhum listado | — | — |
| [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) | [10.5281/zenodo.19189253](https://doi.org/10.5281/zenodo.19189253) | 0.1.2-citation.1, 2026-03-23 | BaiFu (autor do software original) |
| [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) (ligado a partir do espaço de trabalho de artigo) | nenhum listado | — | — |

- Os DOIs listados são DOIs de versão. Para `repo2llm`, o DOI que abrange todas as versões, 10.5281/zenodo.18343437, direciona para 10.5281/zenodo.18343563, um segundo registro da mesma versão v0.1.1, publicado no mesmo dia; o 10.5281/zenodo.18343438 listado é o outro.
- `repo2llm` é o nome atual do repositório que este índice antes ligava como `llm-contextizer`; o GitHub redireciona o nome antigo. O registro do Zenodo se chama "LLM Contextizer".
- `mirofish-citation-edition` é um fork do software original. O registro dele no Zenodo nomeia o autor do software original como criador, e a descrição nomeia o autor deste índice como editor e curador da edição preparada para citação.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="O que o índice lista, contado a partir de papers.json: Repositórios ligados 6; Em destaque no README 5; Com DOI do Zenodo listado 4; Registros de DOI com o autor como criador 3; Espaços de trabalho de artigo 1" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## O que é e o que não é afirmado

| Afirmado (e testado) | Não afirmado |
|---|---|
| `papers.json` lista 6 repositórios e 4 DOIs; cada repositório tem uma linha na tabela de resultados, com o seu DOI, quando há um, e este README não cita DOI nem repositório que o `papers.json` não registre | Que a lista esteja completa: ela não inclui todos os repositórios nem todos os DOIs do autor |
| Em 2026-12-22, cada um dos 4 DOIs foi resolvido pelo doi.org e o Zenodo informou o título, a versão e a data registrados | Que os DOIs ainda funcionem hoje, ou que a versão listada seja a mais recente |
| Os 4 registros são do tipo software e 3 deles nomeiam o autor deste índice como criador | Que algum DOI listado aqui identifique um artigo: nenhum identifica |
| Os números das imagens e dos cinco READMEs são os que o `papers.json` produz | Qualquer coisa sobre o conteúdo ou os resultados dos repositórios ligados: cada um tem suas próprias afirmações e testes |
| O espaço de trabalho `papers/yape-cellular-autonomy` existe e tem um README e um changelog vazio | Que algum arquivo do manuscrito, ou o próprio artigo, esteja neste repositório: nenhum está |

## Integridade

Este repositório não tem selo de hash: guarda um índice, não resultados. O que se pode verificar é a concordância entre índice, texto e fontes:

```bash
python3 -I scripts/check_index.py            # papers.json e este README concordam, nos dois sentidos
python3 -I scripts/check_index.py --online   # o doi.org devolve os títulos registrados em papers.json
```

O workflow de CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) roda a conferência offline e os testes nos pull requests para o `main`.

## Estrutura

```text
papers.json                 o índice: repositórios, DOIs, espaços de trabalho de artigo (retrato datado)
scripts/check_index.py      índice contra o README; --online consulta o doi.org
tests/                      valores das imagens, dos cinco READMEs e da conferência do índice
assets/brand/               banner, cartões e gráfico do README (gerados a partir de papers.json)
assets/demo/                gravação de terminal
papers/                     espaços de trabalho de artigo
docs/                       decisões (adr/) e arquivos da comunidade em mais quatro idiomas
.github/                    CI, CodeQL, Scorecard, formulários de issue
CITATION.cff, LICENSE, ...  metadados de citação, licença, políticas
```

## Como contribuir, segurança, licença

[docs/community/CONTRIBUTING.pt-BR.md](docs/community/CONTRIBUTING.pt-BR.md) · [docs/community/CODE_OF_CONDUCT.pt-BR.md](docs/community/CODE_OF_CONDUCT.pt-BR.md) · [SECURITY.md](SECURITY.md) (relate vulnerabilidades em privado; só em inglês) · licença: [CC BY 4.0](LICENSE), como o `LICENSE` declara; os scripts e os testes a trazem nos cabeçalhos; a marca do laboratório não é abrangida por ela, veja o [`NOTICE`](NOTICE).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Site](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

Outros links: [LinkedIn](https://linkedin.ulissesflores.com).

## Como citar

Este repositório não tem DOI próprio (o `CITATION.cff` não registra nenhum). Para citar uma obra listada aqui, cite a própria obra: use o DOI da tabela acima, que identifica uma versão específica; o DOI que abrange todas as versões de cada registro está em `papers.json`. Para citar o índice em si, use a entrada abaixo. Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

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
