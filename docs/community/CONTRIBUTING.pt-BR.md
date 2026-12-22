<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado por dar uma olhada. Este repositório é um repositório-índice: lista os artigos e os artefatos de software deste programa de pesquisa e não tem código de pesquisa próprio, apenas o script que confere o índice. O trabalho está nos repositórios vinculados, e cada um tem seu próprio guia de contribuição.

## O que cabe aqui

- Um link quebrado, um título errado, ou um campo de ano, DOI ou autor incorreto no índice ou em `CITATION.cff`: abra uma issue ou um pull request.
- Um artigo que falta no índice: abra uma issue com o DOI.
- Qualquer coisa sobre os resultados ou o código de um artigo: abra a issue no repositório desse artigo, não aqui.

## Regras

1. **Artigos publicados não são alterados sem aviso.** Uma correção vai em uma errata datada ou em uma nova versão, nunca no próprio arquivo. Funcionalidade nova (um script, uma verificação, uma tabela) vem com um teste em `tests/` (`python3 -m unittest discover -s tests`), adicionado no mesmo pull request; o CI roda a suíte em todo pull request.
2. **Sem dados privados.** Sem caminhos pessoais, tokens ou endereços de e-mail privados.
3. **Decisões vão em um ADR** (`docs/adr/`), numerado e datado, nunca reescrito.

## Pull requests

Descreva o que mudou e por quê em poucas linhas. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam à `main` somente por meio de um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição seja licenciada sob CC-BY-4.0, conforme indicado em `LICENSE`.

## Segurança

Relate vulnerabilidades de forma privada; veja `SECURITY.md`.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
