# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This repository is a hub: it lists the papers and software artifacts of this research programme and
holds no research code of its own, only the script that checks its index. The work lives in the linked repositories, and each one has its own contributing guide.

## What belongs here

- A broken link, a wrong title, year, DOI or author field in the index or in `CITATION.cff`: open an issue or a pull request.
- A paper that is missing from the index: open an issue with the DOI.
- Anything about a paper's results or code: open the issue in that paper's repository, not here.

## Rules

1. **Published papers are not edited silently.** A correction goes in a dated erratum or in a new version, never in place. New functionality (a script, a check, a table) comes with a test in `tests/` (`python3 -m unittest discover -s tests`), added in the same pull request; the CI runs the suite on every pull request.
2. **No private data.** No personal paths, tokens or private e-mail addresses.
3. **Decisions go in an ADR** (`docs/adr/`), numbered and dated, never rewritten.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of
at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under CC-BY-4.0, as stated in `LICENSE`.

## Security

Report vulnerabilities privately; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
