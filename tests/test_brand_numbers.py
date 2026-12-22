# SPDX-License-Identifier: CC-BY-4.0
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
            (f["repositories"], f["featured"], f["doi_listed"], f["doi_resolved"]),
            (6, 5, 4, 4),
        )
        self.assertEqual(
            (f["author_is_creator"], f["paper_workspaces"], f["workspace_links"]),
            (3, 1, 1),
        )
        self.assertEqual(f["snapshot"], "2026-12-22")

    def test_headline_numbers_agree_with_a_second_count_of_the_index(self) -> None:
        idx = _indice()
        f = mb.measure()
        nomes = [r["name"] for r in idx["repositories"]]
        self.assertEqual(f["repositories"], len(set(nomes)))
        self.assertEqual(
            f["doi_listed"], len([r for r in idx["repositories"] if r["doi"]])
        )
        autor = [
            r["name"]
            for r in idx["repositories"]
            if r["zenodo"] and "Flores, Carlos Ulisses" in r["zenodo"]["creators"]
        ]
        self.assertEqual(f["author_is_creator"], len(autor))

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
                f["snapshot"],
                f["repositories"],
                f["doi_listed"],
                f["author_is_creator"],
            ):
                self.assertIn(f"**{n}**", callout, f"{nome} lacks {n} in the finding")
            self.assertIn(f"**{f['paper_workspaces']}**", callout, nome)
            self.assertIn(f"{f['doi_resolved']}/{f['doi_listed']}", texto, nome)

    def test_results_table_is_the_index_in_every_language(self) -> None:
        idx = _indice()
        for nome in LANGS.values():
            linhas = [ln for ln in _leia(nome).split("\n") if ln.startswith("|")]
            celulas = [[c.strip() for c in ln.strip("|").split("|")] for ln in linhas]
            tabela = [c for c in celulas if len(c) == 4 and c[0].startswith("[")]
            self.assertEqual(len(tabela), len(idx["repositories"]), nome)
            for r, c in zip(idx["repositories"], tabela, strict=True):
                self.assertIn(f"[{r['name']}]({r['url']})", c[0], nome)
                if r["doi"]:
                    z = r["zenodo"]
                    self.assertEqual(
                        c[1], f"[{r['doi']}](https://doi.org/{r['doi']})", nome
                    )
                    self.assertEqual(c[2], f"{z['version']}, {z['published']}", nome)
                    self.assertEqual(
                        c[3].split(" (")[0], "; ".join(z["creators"]), nome
                    )
                    self.assertEqual(" (" in c[3], not z["author_is_creator"], nome)
                else:
                    self.assertEqual((c[2], c[3]), ("—", "—"), nome)
                    self.assertNotIn("10.5281", c[1], nome)

    def test_version_history_note_carries_the_recorded_dois(self) -> None:
        """The note on the repository with two records of one version names the recorded DOIs."""
        r = next(x for x in _indice()["repositories"] if x["name"] == "repo2llm")
        z = r["zenodo"]
        for nome in LANGS.values():
            linha = next(
                ln
                for ln in _leia(nome).split("\n")
                if ln.startswith("- ") and r["concept_doi"] in ln
            )
            for esperado in (
                r["concept_doi"],
                z["latest_version"]["doi"],
                r["doi"],
                z["version"],
            ):
                self.assertIn(esperado, linha, nome)
            self.assertEqual(z["latest_version"]["version"], z["version"])
            self.assertEqual(z["latest_version"]["published"], z["published"])
            self.assertNotEqual(z["latest_version"]["doi"], r["doi"])

    def test_notes_on_names_and_forks_follow_the_index(self) -> None:
        idx = _indice()["repositories"]
        r = next(x for x in idx if x["name"] == "repo2llm")
        fork = next(x for x in idx if x["fork"])
        for nome in LANGS.values():
            texto = _leia(nome)
            self.assertIn(f"`{r['listed_as']}`", texto, nome)
            self.assertIn(f'"{r["zenodo"]["title"]}"', texto, nome)
            self.assertIn(f"`{fork['name']}`", texto, nome)
        creditos = fork["zenodo"]["description_excerpts"]
        self.assertIn("BaiFu", creditos[0])
        self.assertIn("editor/curator", creditos[1])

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
