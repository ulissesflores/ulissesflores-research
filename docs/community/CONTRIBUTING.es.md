<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por echar un vistazo. Este repositorio es un repositorio índice: enumera los artículos y los artefactos de software de este programa de investigación y no tiene código de investigación propio, solo el script que comprueba el índice. El trabajo se desarrolla en los repositorios enlazados y cada uno tiene su propia guía de contribución.

## Qué corresponde aquí

- Un enlace roto, un título equivocado, o un campo de año, DOI o autor incorrecto en el índice o en `CITATION.cff`: abre una issue o un pull request.
- Un artículo que falta en el índice: abre una issue con el DOI.
- Cualquier cosa sobre los resultados o el código de un artículo: abre la issue en el repositorio de ese artículo, no aquí.

## Reglas

1. **Los artículos publicados no se modifican sin dejar constancia.** Una corrección va en una fe de erratas fechada o en una nueva versión, nunca sobre el propio archivo. Una funcionalidad nueva (un script, una verificación, una tabla) llega con una prueba en `tests/` (`python3 -m unittest discover -s tests`), añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.
2. **Sin datos privados.** Sin rutas personales, tokens ni direcciones de correo privadas.
3. **Las decisiones van en un ADR** (`docs/adr/`), numerado y fechado, nunca reescrito.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de máximo 50 caracteres. Los cambios llegan a `main` solo mediante un pull request que pase las verificaciones del CI.

Al contribuir, aceptas que tu contribución se licencie bajo CC-BY-4.0, como se indica en `LICENSE`.

## Seguridad

Reporta las vulnerabilidades de forma privada; consulta `SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
