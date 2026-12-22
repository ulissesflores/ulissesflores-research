<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="ulissesflores-research: 6 repositorios públicos y 4 DOI de Zenodo, cada uno contrastado con su fuente el 2026-12-22." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**Dónde está publicada la investigación: 6 repositorios públicos y 4 DOI de Zenodo, cada uno contrastado con su fuente el 2026-12-22.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

![licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOI comprobados 4/4](https://img.shields.io/badge/DOI%20comprobados-4%2F4-0f766e)
![instantánea 2026-12-22](https://img.shields.io/badge/instantánea-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Hallazgo.** El **2026-12-22** este índice lista **6** repositorios públicos, **4** de ellos con DOI de Zenodo. Cada uno de los **4** DOI remitió a un registro de Zenodo cuyo título es el registrado en [`papers.json`](papers.json). Los registros son depósitos de software, no artículos; en **3** de los 4 el creador es el autor de este índice, y el otro, una edición del software de origen, acredita al autor del software original. El repositorio tiene **1** espacio de trabajo de artículo, que enlaza a **1** repositorio.

> [!WARNING]
> **Una instantánea, no un feed.** Los campos de Zenodo y GitHub en `papers.json` se leyeron el 2026-12-22 y nada aquí los actualiza. Los registros reciben versiones nuevas y los repositorios cambian de nombre: para leer los DOI de nuevo, ejecuta `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="6 repositorios públicos enlazados desde este índice, 5 destacados en el README; 4/4 DOI de Zenodo listados aquí; cada uno remitió a un registro el 2026-12-22; 3/4 registros de DOI con el autor de este índice como creador; el otro acredita al autor del software original; 1 espacio de trabajo de artículo en este repositorio; enlaza a 1 repositorio" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

**Artículo:** este repositorio no tiene ningún artículo propio. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) es un espacio de trabajo reservado al material del manuscrito; hoy contiene un README y un changelog vacío, y enlaza al repositorio [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), que se describe como un estudio de simulación registrado previamente, con ejecuciones selladas y un artículo en inglés y portugués. Este índice no lista ningún DOI de ese repositorio.

## Qué aporta este repositorio

1. **Una lista de dónde está publicado el trabajo.** 6 repositorios públicos (5 destacados, 1 enlazado solo desde el espacio de trabajo de artículo) y 4 DOI de Zenodo, en la tabla de abajo y en [`papers.json`](papers.json), que un programa puede leer.
2. **Cada DOI contrastado con su fuente.** Para cada uno de los 4 DOI, `papers.json` registra el título, la versión, la fecha de publicación, el tipo de recurso y los creadores que Zenodo indicó el 2026-12-22; la consulta del mismo DOI en doi.org devolvió el mismo título. `scripts/check_index.py --online` vuelve a leer doi.org, los registros de Zenodo y los repositorios de GitHub, e informa de cada campo que difiere.
3. **Una divergencia entre texto y datos hace fallar una prueba.** Los números de las imágenes y de los cinco README se leen de `papers.json` y los comprueban las pruebas de [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); cada repositorio tiene una fila en la tabla de resultados, con su DOI cuando lista uno, y todos los DOI y enlaces a repositorios de este README deben figurar en `papers.json`. La opción `--online` comprueba si `papers.json` sigue coincidiendo con las fuentes.

## Míralo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="Grabación de terminal: python3 -I scripts/check_index.py lista cada DOI del índice con su repositorio, versión y fecha, termina con una línea que dice index consistent, y después las pruebas pasan" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## De un vistazo

|  |  |
|---|---|
| Alcance | artículos, artefactos de software y materiales destinados a releases; no se lista ningún conjunto de datos |
| Líneas de investigación | sistemas y herramientas de IA; simulación y sistemas complejos; resiliencia ciberfinanciera; infraestructura de software académico |
| Modelo de operación | un índice aquí; la implementación, las pruebas y los releases viven en cada repositorio enlazado |
| Repositorios enlazados | 6 (5 destacados, 1 enlazado solo desde el espacio de trabajo de artículo) |
| DOI de Zenodo listados | 4, todos DOI de versión (los DOI que abarcan todas las versiones están en `papers.json`), todos de tipo software |
| Espacios de trabajo de artículo | 1 |
| Instantánea | 2026-12-22 |
| Código | `scripts/` y `tests/`: Python 3.10+; basta la biblioteca estándar, y una prueba también usa Pillow si está instalado |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # sin red: contrasta papers.json con este README
python3 -I scripts/check_index.py --online   # consulta también a doi.org por cada DOI
python3 -m unittest discover -s tests        # las imágenes y los cinco README
```

Salida esperada de la comprobación sin red:

```text
[OK] 10.5281/zenodo.18343438  repo2llm  v0.1.1  2026-01-22  software
[OK] 10.5281/zenodo.19244059  mit508-techgrowth-des  v1.0.0  2026-03-27  software
[OK] 10.5281/zenodo.18275035  cyberfinancial-resilience-lrblstm  v0.1.1  2026-01-17  software
[OK] 10.5281/zenodo.19189253  mirofish-citation-edition  0.1.2-citation.1  2026-03-23  software
6 repositories linked, 4 DOIs listed, 3 records name the author as creator, 1 paper workspace
snapshot 2026-12-22: index consistent
```

Con `--online` siguen más líneas: una de doi.org y una del registro de Zenodo por cada DOI, y una del repositorio de GitHub por cada entrada.

## Resultados

Contenido del índice a 2026-12-22:

| Repositorio | DOI listado | Registro de Zenodo | Creador en el registro |
|---|---|---|---|
| [repo2llm](https://github.com/ulissesflores/repo2llm) (listado antes como `llm-contextizer`) | [10.5281/zenodo.18343438](https://doi.org/10.5281/zenodo.18343438) | v0.1.1, 2026-01-22 | Flores, Carlos Ulisses |
| [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) | [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059) | v1.0.0, 2026-03-27 | Flores, Carlos Ulisses |
| [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) | [10.5281/zenodo.18275035](https://doi.org/10.5281/zenodo.18275035) | v0.1.1, 2026-01-17 | Flores, Carlos Ulisses |
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | ninguno listado | — | — |
| [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) | [10.5281/zenodo.19189253](https://doi.org/10.5281/zenodo.19189253) | 0.1.2-citation.1, 2026-03-23 | BaiFu (autor del software original) |
| [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) (enlazado desde el espacio de trabajo de artículo) | ninguno listado | — | — |

- Los DOI listados son DOI de versión. Para `repo2llm`, el DOI que abarca todas las versiones, 10.5281/zenodo.18343437, remite a 10.5281/zenodo.18343563, un segundo registro de la misma versión v0.1.1, publicado el mismo día; el 10.5281/zenodo.18343438 listado es el otro.
- `repo2llm` es el nombre actual del repositorio que este índice enlazaba como `llm-contextizer`; GitHub redirige el nombre antiguo. El registro de Zenodo se titula "LLM Contextizer".
- `mirofish-citation-edition` es un fork del software de origen. Su registro de Zenodo nombra al autor del software original como creador, y su descripción nombra al autor de este índice como editor y curador de la edición preparada para su cita.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Lo que lista el índice, contado desde papers.json: Repositorios enlazados 6; Destacados en el README 5; Con DOI de Zenodo listado 4; Registros de DOI con el autor como creador 3; Espacios de trabajo de artículo 1" src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Qué se afirma y qué no

| Afirmado (y probado) | No afirmado |
|---|---|
| `papers.json` lista 6 repositorios y 4 DOI; cada repositorio tiene una fila en la tabla de resultados, con su DOI, si lo tiene, y este README no cita ningún DOI ni repositorio que `papers.json` no registre | Que la lista esté completa: no incluye todos los repositorios ni todos los DOI del autor |
| El 2026-12-22, cada uno de los 4 DOI se resolvió correctamente en doi.org y Zenodo devolvió el título, la versión y la fecha registrados | Que los DOI sigan funcionando hoy, ni que la versión listada sea la más reciente |
| Los 4 registros son de tipo software y 3 de ellos nombran al autor de este índice como creador | Que algún DOI listado aquí identifique un artículo: ninguno lo hace |
| Los números de las imágenes y de los cinco README son los que produce `papers.json` | Afirmaciones sobre el contenido o los resultados de los repositorios enlazados: cada uno tiene las suyas y sus propias pruebas |
| El espacio de trabajo `papers/yape-cellular-autonomy` existe y contiene un README y un changelog vacío | Que algún archivo del manuscrito, o el artículo en sí, esté en este repositorio: ninguno lo está |

## Integridad

Este repositorio no tiene sello de hash: guarda un índice, no resultados. Lo que se puede comprobar es la concordancia entre índice, texto y fuentes:

```bash
python3 -I scripts/check_index.py            # papers.json y este README concuerdan, en ambos sentidos
python3 -I scripts/check_index.py --online   # doi.org devuelve los títulos registrados en papers.json
```

El workflow de CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) ejecuta la comprobación sin red y las pruebas en los pull requests hacia `main`.

## Estructura

```text
papers.json                 el índice: repositorios, DOI, espacios de trabajo de artículo (instantánea fechada)
scripts/check_index.py      índice contra el README; --online consulta a doi.org
tests/                      cifras de las imágenes, de los cinco README y de la comprobación del índice
assets/brand/               banner, tarjetas y gráfico del README (generados desde papers.json)
assets/demo/                grabación de terminal
papers/                     espacios de trabajo de artículo
docs/                       decisiones (adr/) y archivos de la comunidad en cuatro idiomas más
.github/                    CI, CodeQL, Scorecard, formularios de issues
CITATION.cff, LICENSE, ...  metadatos de citación, licencia, políticas
```

## Cómo contribuir, seguridad, licencia

[docs/community/CONTRIBUTING.es.md](docs/community/CONTRIBUTING.es.md) · [docs/community/CODE_OF_CONDUCT.es.md](docs/community/CODE_OF_CONDUCT.es.md) · [SECURITY.md](SECURITY.md) (reporta vulnerabilidades en privado; solo en inglés) · licencia: [CC BY 4.0](LICENSE), como declara `LICENSE`; los scripts y las pruebas la llevan en sus cabeceras; la marca del laboratorio no está cubierta por ella, véase [`NOTICE`](NOTICE).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sitio web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

Otros enlaces: [LinkedIn](https://linkedin.ulissesflores.com).

## Cómo citar

Este repositorio no tiene DOI propio (`CITATION.cff` no registra ninguno). Para citar una obra listada aquí, cita la propia obra: usa el DOI de la tabla de arriba, que identifica una versión concreta; el DOI que abarca todas las versiones de cada registro está en `papers.json`. Para citar el índice en sí, usa la entrada de abajo. Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).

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
