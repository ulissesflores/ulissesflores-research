# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the numbers of ``papers.json``, and only those.

Purpose
-------
Locks four things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` produces from ``papers.json`` today; (2) each of the five README
files prints the headline counts, the results table and the expected output of the index check,
all taken from ``papers.json`` and from running ``scripts/check_index.py``; (3) the five files are
structurally equal (same numbers, link targets, sections, tables and pictures), which catches a
translation that adds or drops a number or a section, not a changed meaning; (4) each picture
embedded in a README is the one of its own language and its alt text is the picture's own label.

Inputs
------
``papers.json``, ``assets/brand/``, the five ``README*.md`` files and ``scripts/check_index.py``.

Outputs
-------
Test results only; nothing is written to the repository.

How to run
----------
``python3 -m unittest discover -s tests`` from the repository root.

Status
------
Presentation checks of an index; there are no experimental results here.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ulissesflores-research
"""

from __future__ import annotations

import html
import importlib.util
import json
import re
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRAND = RAIZ / "assets" / "brand"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}

_spec = importlib.util.spec_from_file_location("make_brand", BRAND / "make_brand.py")
mb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mb)

TIPOS = {
    "en": {"software": "software", "publication": "publication", "dataset": "dataset"},
    "pt-BR": {
        "software": "software",
        "publication": "publicação",
        "dataset": "conjunto de dados",
    },
    "es": {
        "software": "software",
        "publication": "publicación",
        "dataset": "conjunto de datos",
    },
    "it": {
        "software": "software",
        "publication": "pubblicazione",
        "dataset": "dataset",
    },
    "he": {"software": "תוכנה", "publication": "פרסום", "dataset": "מערך נתונים"},
}
NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _indice() -> dict:
    """Return the parsed ``papers.json``."""
    return json.loads((RAIZ / "papers.json").read_text(encoding="utf-8"))


def _leia(nome: str) -> str:
    """Return the text of a file of the repository."""
    return (RAIZ / nome).read_text(encoding="utf-8")


def _normaliza(tok: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _alvo(destino: str) -> str:
    """Link target without the language of a community file (``CONTRIBUTING.es.md`` -> ``CONTRIBUTING.md``)."""
    return re.sub(r"^docs/community/(\w+)\.[\w-]+\.md$", r"\1.md", destino)


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    texto = texto.replace("\u200e", "").replace("\u200f", "")
    sem_link = ALVO.sub(" ", texto)
    sem_link = re.sub(r"https?://\S+", " ", sem_link)
    sem_link = re.sub(r"`[^`]*`", " ", sem_link)
    nums = Counter(_normaliza(t) for t in NUM.findall(sem_link))
    alvos = Counter(
        _alvo(a or b)
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
    )
    linhas = texto.split("\n")
    estrutura = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in linhas),
            "table rows": sum(ln.startswith("|") for ln in linhas),
            "pictures": texto.count("<picture>"),
            "code blocks": texto.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in linhas),
        }
    )
    return nums, alvos, estrutura


class TestFatosDaArte(unittest.TestCase):
    """The pictures are generated from ``papers.json``, never typed."""

    def test_facts_json_is_what_the_generator_measures_today(self) -> None:
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_headline_numbers(self) -> None:
        f = mb.measure()
        self.assertEqual(
            (f["zenodo_records"], f["agents"], f["simulation"], f["data"]),
            (38, 16, 9, 13),
        )
        self.assertEqual(
            (f["doi_resolved"], f["repositories"], f["citation_editions"]),
            (38, 27, 1),
        )
        self.assertEqual(
            (f["orcid_works"], f["orcid_without_doi"]),
            (78, 40),
        )
        self.assertEqual(
            (f["author_is_creator"], f["software"], f["publication"], f["dataset"]),
            (38, 24, 11, 3),
        )
        self.assertEqual((f["paper_workspaces"], f["workspace_links"]), (1, 1))
        self.assertEqual(f["snapshot"], "2026-12-22")

    def test_headline_numbers_agree_with_a_second_count_of_the_index(self) -> None:
        idx = _indice()
        f = mb.measure()
        works = idx["works"]
        self.assertEqual(f["zenodo_records"], len({w["concept_doi"] for w in works}))
        self.assertEqual(f["agents"] + f["simulation"] + f["data"], f["zenodo_records"])
        self.assertEqual(
            f["software"] + f["publication"] + f["dataset"], f["zenodo_records"]
        )
        self.assertEqual(
            f["repositories"], len({w["repository"] for w in works} - {None})
        )
        autor = [w for w in works if "Flores, Carlos Ulisses" in w["creators"]]
        self.assertEqual(f["author_is_creator"], len(autor))
        self.assertEqual(f["orcid_works"], f["zenodo_records"] + f["orcid_without_doi"])
        self.assertEqual(f["orcid_without_doi"], len(idx["orcid_without_zenodo_doi"]))

    def test_every_picture_exists_in_five_languages_and_two_themes(self) -> None:
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo in ("banner", "cards", "chart"):
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))

    def test_pictures_are_what_the_generator_would_write(self) -> None:
        f = mb.measure()
        spec = mb.spec_for(f)
        feitas = {"banner": mb.banner, "cards": mb.cards, "chart": mb.chart}
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo, desenha in feitas.items():
                    self.assertEqual(
                        (BRAND / f"{tipo}-{lang}-{tema}.svg").read_text(
                            encoding="utf-8"
                        ),
                        desenha(spec, lang, tema, f),
                        f"{tipo} {lang} {tema}",
                    )

    def test_dark_lockup_keeps_the_shape_of_the_light_one(self) -> None:
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow is not installed")
        light = Image.open(BRAND / "lab-lockup-light.png").convert("RGBA")
        dark = Image.open(BRAND / "lab-lockup-dark.png").convert("RGBA")
        self.assertEqual(light.size, dark.size)
        self.assertEqual(
            light.getchannel("A").tobytes(), dark.getchannel("A").tobytes()
        )


class TestReadmes(unittest.TestCase):
    """The five README files print the numbers of ``papers.json``."""

    def test_headline_numbers_in_each_language(self) -> None:
        f = mb.measure()
        for nome in LANGS.values():
            texto = _leia(nome)
            callout = texto.split("> [!IMPORTANT]")[1].split("> [!WARNING]")[0]
            for n in (
                f["zenodo_records"],
                f["repositories"],
                f["orcid_without_doi"],
            ):
                self.assertIn(f"**{n}**", callout, f"{nome} lacks {n} in the finding")
            self.assertEqual(f["doi_resolved"], f["zenodo_records"])
            self.assertIn(f["snapshot"], callout, nome)
            self.assertIn(f"{f['doi_resolved']}/{f['zenodo_records']}", texto, nome)

    def test_the_tables_are_the_index_in_every_language(self) -> None:
        idx = _indice()
        repos = {r["name"]: r["url"] for r in idx["repositories"]}
        for lang, nome in LANGS.items():
            linhas = [ln for ln in _leia(nome).split("\n") if ln.startswith("|")]
            celulas = [[c.strip() for c in ln.strip("|").split("|")] for ln in linhas]
            for w in idx["works"]:
                doi = w["concept_doi"]
                achadas = [
                    c
                    for c in celulas
                    if len(c) == 5 and c[1] == f"[{doi}](https://doi.org/{doi})"
                ]
                self.assertEqual(len(achadas), 1, f"{nome} {doi}")
                c = achadas[0]
                v = w["latest_version"]
                versao = (
                    f"{v['version']}, {v['published']}"
                    if v["version"]
                    else v["published"]
                )
                self.assertEqual(c[0], w["label"], nome)
                self.assertEqual(c[2], f"[{versao}](https://doi.org/{v['doi']})", nome)
                self.assertEqual(c[3], TIPOS[lang][w["resource_type"]], nome)
                if w["repository"]:
                    self.assertEqual(
                        c[4], f"[{w['repository']}]({repos[w['repository']]})", nome
                    )
                else:
                    self.assertEqual(c[4], "-", nome)
            # each group table holds exactly the works of its group
            for g, n in (("agents", 16), ("simulation", 9), ("data", 13)):
                self.assertEqual(len([w for w in idx["works"] if w["group"] == g]), n)
            (e,) = idx["citation_editions"]
            achadas = [c for c in celulas if len(c) == 5 and e["concept_doi"] in c[1]]
            self.assertEqual(len(achadas), 1, nome)
            self.assertEqual(achadas[0][3], "; ".join(e["creators"]), nome)

    def test_the_groups_are_in_the_order_of_the_profile(self) -> None:
        idx = _indice()
        for nome in LANGS.values():
            texto = _leia(nome)
            posicoes = []
            for g in ("agents", "simulation", "data"):
                doi = next(w["concept_doi"] for w in idx["works"] if w["group"] == g)
                posicoes.append(texto.index(f"https://doi.org/{doi})"))
            self.assertEqual(posicoes, sorted(posicoes), nome)

    def test_every_orcid_work_without_a_doi_is_listed_once_and_given_none(self) -> None:
        sem = _indice()["orcid_without_zenodo_doi"]
        for nome in LANGS.values():
            texto = _leia(nome)
            bloco = texto.split("<details>")[1].split("</details>")[0]
            for w in sem:
                self.assertEqual(
                    texto.count(f"| {w['year']} | {w['title']} |"),
                    1,
                    f"{nome}: {w['title']}",
                )
            self.assertNotIn("10.5281", bloco, nome)
            self.assertEqual(
                len(
                    [
                        ln
                        for ln in bloco.split("\n")
                        if ln.startswith("| ") and ln[2].isdigit()
                    ]
                ),
                len(sem),
                nome,
            )

    def test_notes_carry_the_recorded_dois_and_names(self) -> None:
        idx = _indice()
        w = next(
            x for x in idx["works"] if x["concept_doi"] == "10.5281/zenodo.18343437"
        )
        segundo = idx["notes"]["repo2llm_second_record"]["doi"]
        (e,) = idx["citation_editions"]
        antigo = next(r for r in idx["repositories"] if r["name"] == "repo2llm")[
            "listed_as"
        ]
        defasados = [
            x
            for x in idx["works"]
            if x["latest_version"]["doi"] not in x["orcid"]["dois"]
        ]
        for nome in LANGS.values():
            notas = [ln for ln in _leia(nome).split("\n") if ln.startswith("- ")]
            renomeado = next(ln for ln in notas if "`repo2llm`" in ln)
            for esperado in (
                antigo,
                segundo,
                w["concept_doi"],
                w["latest_version"]["doi"],
            ):
                self.assertIn(esperado, renomeado, nome)
            self.assertNotEqual(segundo, w["latest_version"]["doi"])
            fork = next(ln for ln in notas if f"`{e['repository']}`" in ln)
            self.assertIn(e["upstream_creator"], fork, nome)
            if defasados:
                nota = next(ln for ln in notas if idx["snapshot"] in ln)
                for x in defasados:
                    self.assertIn(f"`{x['label']}`", nota, nome)

    def test_expected_output_block_is_what_the_check_prints(self) -> None:
        real = subprocess.run(
            [sys.executable, "-I", "scripts/check_index.py"],
            cwd=RAIZ,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(real.returncode, 0, real.stdout)
        for nome in LANGS.values():
            bloco = re.search(r"```text\n(\[OK\].*?)\n```", _leia(nome), re.DOTALL)
            self.assertIsNotNone(bloco, nome)
            self.assertEqual(bloco.group(1), real.stdout.rstrip("\n"), nome)

    def test_each_readme_points_at_the_pictures_of_its_own_language(self) -> None:
        for lang, nome in LANGS.items():
            texto = _leia(nome)
            for tipo in ("banner", "cards", "chart"):
                for tema in ("light", "dark"):
                    self.assertEqual(
                        texto.count(f"assets/brand/{tipo}-{lang}-{tema}.svg"), 1, nome
                    )
            for outro in (x for x in LANGS if x != lang):
                self.assertNotIn(f"-{outro}-light.svg", texto, nome)

    def test_alt_text_of_each_picture_is_the_label_of_the_picture(self) -> None:
        for lang, nome in LANGS.items():
            texto = _leia(nome)
            for tipo in ("banner", "cards", "chart"):
                svg = (BRAND / f"{tipo}-{lang}-light.svg").read_text(encoding="utf-8")
                rotulo = html.unescape(re.search(r'aria-label="([^"]*)"', svg).group(1))
                self.assertIn(f'alt="{rotulo}"', texto, f"{nome}: alt of {tipo}")

    def test_language_selector_and_current_language_in_bold(self) -> None:
        for lang, nome in LANGS.items():
            cabeca = _leia(nome).split("</div>")[0]
            for outro, arq in LANGS.items():
                if outro == lang:
                    self.assertNotIn(f"]({arq})", cabeca, nome)
                else:
                    self.assertIn(f"]({arq})", cabeca, nome)
            self.assertEqual(
                len(
                    re.findall(
                        r"\*\*(?:English|Português \(Brasil\)|Español|Italiano|עברית)\*\*",
                        cabeca,
                    )
                ),
                1,
            )

    def test_parity_with_the_english_text(self) -> None:
        n_en, a_en, e_en = _perfil(_leia(LANGS["en"]))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil(_leia(nome))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            # The project page is the same page in another language.
            for alvos in (a_en, a):
                for alvo in [x for x in alvos if "/repositorios/" in x]:
                    alvos["project page"] += alvos.pop(alvo)
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_every_local_file_a_readme_names_exists(self) -> None:
        for nome in LANGS.values():
            for a, b in ALVO.findall(_leia(nome)):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue(
                    (RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist"
                )

    def test_every_path_of_the_layout_block_exists(self) -> None:
        bloco = re.search(
            r"## Layout\n\n```text\n(.*?)\n```", _leia("README.md"), re.DOTALL
        ).group(1)
        for linha in bloco.split("\n"):
            caminho = linha.split()[0].rstrip(",")
            self.assertTrue((RAIZ / caminho).exists(), f"Layout names {caminho}")

    def test_no_personal_path_in_the_readmes(self) -> None:
        for nome in LANGS.values():
            self.assertNotIn("/Users/", _leia(nome), nome)

    def test_dated_snapshot_is_the_one_of_the_index(self) -> None:
        for nome in LANGS.values():
            self.assertIn(_indice()["snapshot"], _leia(nome), nome)


if __name__ == "__main__":
    unittest.main()
