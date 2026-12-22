<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per l'attenzione. Questo repository è un repository indice: elenca i paper e gli artefatti software di questo programma di ricerca e
non contiene codice di ricerca proprio, solo lo script che verifica l'indice. Il lavoro si svolge nei repository collegati e ciascuno ha la propria guida per contribuire.

## Cosa appartiene qui

- Un link rotto, un titolo sbagliato, un anno, un DOI o un campo autore errato nell'indice o in `CITATION.cff`: apri una issue o una pull request.
- Un paper che manca nell'indice: apri una issue con il DOI.
- Tutto ciò che riguarda i risultati o il codice di un paper: apri la issue nel repository di quel paper, non qui.

## Regole

1. **I paper pubblicati non si modificano senza darne comunicazione.** Le correzioni si pubblicano in un errata corrige datato o in una nuova versione, senza modificare l'originale. Una funzionalità nuova (uno script, un controllo, una tabella) arriva con un test in `tests/` (`python3 -m unittest discover -s tests`), aggiunto nella stessa pull request; la CI esegue la suite a ogni pull request.
2. **Nessun dato privato.** Niente percorsi personali, token o indirizzi e-mail privati.
3. **Le decisioni vanno in un ADR** (`docs/adr/`), numerato e datato, mai riscritto.

## Pull request

Descrivi che cosa è cambiato e perché in poche righe. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di
al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza CC-BY-4.0, come indicato in `LICENSE`.

## Sicurezza

Segnala le vulnerabilità in privato; vedi `SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
