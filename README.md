<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="ulissesflores-research: 6 public repositories and 4 Zenodo DOIs, each one read against its source on 2026-12-22." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Where the research is published: 6 public repositories and 4 Zenodo DOIs, each one read against its source on 2026-12-22.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![license: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOIs checked 4/4](https://img.shields.io/badge/DOIs%20checked-4%2F4-0f766e)
![snapshot 2026-12-22](https://img.shields.io/badge/snapshot-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Finding.** On **2026-12-22** this index lists **6** public repositories, **4** of which carry a Zenodo DOI. All **4** DOIs resolved to a Zenodo record whose title is the one recorded in [`papers.json`](papers.json). The records are software deposits, not articles; in **3** of the 4 the creator is the author of this index, and the other one, an edition of upstream software, credits the upstream author. The repository holds **1** paper workspace, which links **1** repository.

> [!WARNING]
> **A snapshot, not a feed.** The Zenodo and GitHub fields in `papers.json` were read on 2026-12-22 and nothing here updates them. Records get new versions and repositories get renamed: to read the DOIs again, run `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="6 public repositories linked from this index, 5 of them featured in the README; 4/4 Zenodo DOIs listed here, all of which resolved to a record on 2026-12-22; 3/4 DOI records that name the author of this index as creator; the other credits the upstream author; 1 paper workspace in this repository; it links to 1 repository" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

**Paper:** none of its own. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) is a workspace set aside for manuscript-side material; today it holds a README and an empty changelog, and it links the repository [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), which describes itself as a pre-registered simulation study with sealed runs and a paper in English and Portuguese. This index lists no DOI for that repository.

## What this contributes

1. **One list of where the work is published.** 6 public repositories (5 featured, 1 linked only from the paper workspace) and 4 Zenodo DOIs, in the table below and in [`papers.json`](papers.json), which a program can read.
2. **Each DOI read against its source.** For each of the 4 DOIs, `papers.json` records the title, version, publication date, resource type and creators that Zenodo served on 2026-12-22; doi.org was asked for the same DOI and returned the same title. `scripts/check_index.py --online` reads doi.org, the Zenodo records and the GitHub repositories again and reports every field that differs.
3. **A disagreement between text and data fails a test.** The numbers in the pictures and in the five READMEs are read from `papers.json` and locked by [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); each repository has one row in the results table, with its DOI when it lists one, and every DOI and repository link in this README must be in `papers.json`. Whether `papers.json` still matches the sources is what `--online` reads.

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Terminal recording: python3 -I scripts/check_index.py lists each DOI of the index with its repository, version and date and ends with a line that says index consistent, then the tests pass" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## At a glance

|  |  |
|---|---|
| Scope | papers, software artifacts and release-oriented outputs; no dataset is listed |
| Research tracks | AI systems and tooling; simulation and complex systems; cyber-financial resilience; scholarly software infrastructure |
| Operating model | an index here; implementation, tests and releases live in each linked repository |
| Repositories linked | 6 (5 featured, 1 linked only from the paper workspace) |
| Zenodo DOIs listed | 4, all version DOIs (the all-versions DOIs are in `papers.json`), all of resource type software |
| Paper workspaces | 1 |
| Snapshot | 2026-12-22 |
| Code | `scripts/` and `tests/`: Python 3.10+; the standard library is enough, and one test also uses Pillow when it is installed |

## Quick start

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # offline: papers.json against this README
python3 -I scripts/check_index.py --online   # also asks doi.org for each DOI
python3 -m unittest discover -s tests        # the art and the five READMEs
```

Expected output of the offline check:

```text
[OK] 10.5281/zenodo.18343438  repo2llm  v0.1.1  2026-01-22  software
[OK] 10.5281/zenodo.19244059  mit508-techgrowth-des  v1.0.0  2026-03-27  software
[OK] 10.5281/zenodo.18275035  cyberfinancial-resilience-lrblstm  v0.1.1  2026-01-17  software
[OK] 10.5281/zenodo.19189253  mirofish-citation-edition  0.1.2-citation.1  2026-03-23  software
6 repositories linked, 4 DOIs listed, 3 records name the author as creator, 1 paper workspace
snapshot 2026-12-22: index consistent
```

With `--online`, more lines follow: one for doi.org and one for the Zenodo record of each DOI, and one for the GitHub repository of each entry.

## Results

What the index lists, on 2026-12-22:

| Repository | DOI listed | Zenodo record | Creator on the record |
|---|---|---|---|
| [repo2llm](https://github.com/ulissesflores/repo2llm) (listed earlier as `llm-contextizer`) | [10.5281/zenodo.18343438](https://doi.org/10.5281/zenodo.18343438) | v0.1.1, 2026-01-22 | Flores, Carlos Ulisses |
| [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) | [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059) | v1.0.0, 2026-03-27 | Flores, Carlos Ulisses |
| [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) | [10.5281/zenodo.18275035](https://doi.org/10.5281/zenodo.18275035) | v0.1.1, 2026-01-17 | Flores, Carlos Ulisses |
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | none listed | — | — |
| [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) | [10.5281/zenodo.19189253](https://doi.org/10.5281/zenodo.19189253) | 0.1.2-citation.1, 2026-03-23 | BaiFu (upstream author) |
| [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) (linked from the paper workspace) | none listed | — | — |

- The listed DOIs are version DOIs. For `repo2llm`, the all-versions record 10.5281/zenodo.18343437 resolves to 10.5281/zenodo.18343563, a second record of the same version v0.1.1, published the same day; the listed 10.5281/zenodo.18343438 is the other one.
- `repo2llm` is the current name of the repository this index used to link as `llm-contextizer`; GitHub redirects the old name. The Zenodo record is titled "LLM Contextizer".
- `mirofish-citation-edition` is a fork of upstream software. Its Zenodo record names the upstream author as creator, and its description names the author of this index as editor and curator of the citation edition.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="What the index lists, counted from papers.json: Repositories linked 6; Featured in the README 5; With a Zenodo DOI listed 4; DOI records with the author as creator 3; Paper workspaces 1" src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## What is and is not claimed

| Claimed (and tested) | Not claimed |
|---|---|
| `papers.json` lists 6 repositories and 4 DOIs; each repository has one row in the results table, with its DOI when it lists one, and this README cites no DOI or repository that `papers.json` does not record | That the list is complete: it is not every repository or DOI of the author |
| On 2026-12-22, each of the 4 DOIs resolved at doi.org and Zenodo served the title, version and date recorded | That they resolve today, or that the listed version is the latest one |
| The 4 records are of type software and 3 of them name the author of this index as creator | That any listed DOI identifies an article: none does |
| The numbers in the pictures and in the five READMEs are the ones `papers.json` yields | Anything about the content or the results of the linked repositories: each one carries its own claims and tests |
| The workspace `papers/yape-cellular-autonomy` exists and holds a README and an empty changelog | That any manuscript file, or the paper itself, is in this repository: none is |

## Integrity

This repository has no hash seal: it holds an index, not results. What can be checked is the agreement between the index, the text and the sources:

```bash
python3 -I scripts/check_index.py            # papers.json and this README agree, in both directions
python3 -I scripts/check_index.py --online   # doi.org returns the titles recorded in papers.json
```

The CI workflow ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs the offline check and the tests on pull requests to `main`.

## Layout

```text
papers.json                 the index: repositories, DOIs, paper workspaces (dated snapshot)
scripts/check_index.py      index against README; --online asks doi.org
tests/                      numbers of the art, of the five READMEs and of the index check
assets/brand/               README banner, cards and chart (generated from papers.json)
assets/demo/                terminal recording
papers/                     paper workspaces
docs/                       decisions (adr/) and community files in four more languages
.github/                    CI, CodeQL, Scorecard, issue forms
CITATION.cff, LICENSE, ...  citation metadata, license, policies
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report vulnerabilities privately; English only) · license: [CC BY 4.0](LICENSE), as `LICENSE` declares; the scripts and tests carry it in their headers; the laboratory mark is outside it, see [`NOTICE`](NOTICE).

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

Other links: [LinkedIn](https://linkedin.ulissesflores.com).

## Citation

This repository has no DOI of its own (`CITATION.cff` records none). To cite a work listed here, cite that work: use the DOI in the table above, which pins one version; the all-versions DOI of each record is in `papers.json`. To cite the index itself, use the entry below. Machine-readable metadata: [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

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
