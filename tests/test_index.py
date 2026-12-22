# SPDX-License-Identifier: CC-BY-4.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""``scripts/check_index.py`` accepts the index of this repository and rejects a broken one.

Purpose
-------
Locks the shape of ``papers.json`` and shows that the check fails when the text and the index
disagree (a DOI changed in the README, a repository the index does not know).

Inputs
------
``papers.json``, ``README.md``, ``papers/*/README.md`` and ``scripts/check_index.py``.

Outputs
-------
Test results only; the negative cases work on a temporary copy.

How to run
----------
``python3 -m unittest discover -s tests`` from the repository root.

Status
------
Consistency checks of an index; the network is not used.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ulissesflores-research
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "check_index", RAIZ / "scripts" / "check_index.py"
)
ci = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ci)


def _copia(destino: Path) -> None:
    """Copy the files the check reads into ``destino``."""
    shutil.copy(RAIZ / "papers.json", destino / "papers.json")
    shutil.copy(RAIZ / "README.md", destino / "README.md")
    shutil.copytree(RAIZ / "papers", destino / "papers")


class TestIndiceDoRepositorio(unittest.TestCase):
    """The index of this repository agrees with its README."""

    def test_the_check_finds_no_problem(self) -> None:
        linhas, problemas = ci.check()
        self.assertEqual(problemas, [])
        self.assertTrue(linhas[-1].endswith("index consistent"))

    def test_shape_of_papers_json(self) -> None:
        idx = ci.load()
        nomes = [r["name"] for r in idx["repositories"]]
        self.assertEqual(len(nomes), len(set(nomes)))
        for r in idx["repositories"]:
            self.assertEqual(r["url"], f"https://github.com/ulissesflores/{r['name']}")
            self.assertTrue(r["public"])
            if r["doi"]:
                self.assertRegex(r["doi"], r"^10\.5281/zenodo\.\d+$")
                self.assertNotEqual(r["doi"], r["concept_doi"])
                self.assertRegex(r["concept_doi"], r"^10\.5281/zenodo\.\d+$")
                self.assertEqual(r["zenodo"]["resource_type"], "software")
                self.assertRegex(r["zenodo"]["published"], r"^\d{4}-\d{2}-\d{2}$")
            else:
                self.assertIsNone(r["zenodo"])
        for w in idx["paper_workspaces"]:
            self.assertTrue((RAIZ / w["path"] / "README.md").is_file())
            self.assertIn(w["linked_repository"], nomes)

    def test_no_doi_is_recorded_twice(self) -> None:
        todos = [
            d for r in ci.load()["repositories"] for d in sorted(ci.recorded_dois(r))
        ]
        self.assertEqual(len(todos), len(set(todos)), todos)

    def test_resolution_is_recorded_for_each_listed_doi(self) -> None:
        for r in ci.load()["repositories"]:
            if r["doi"]:
                self.assertEqual(r["resolution"]["doi_org_status"], 200)
                self.assertTrue(r["resolution"]["title_matches"])
            else:
                self.assertNotIn("resolution", r)

    def test_only_the_citation_edition_is_a_fork(self) -> None:
        forks = {r["name"] for r in ci.load()["repositories"] if r["fork"]}
        self.assertEqual(forks, {"mirofish-citation-edition"})

    def test_the_paper_workspace_holds_a_readme_and_an_empty_changelog(self) -> None:
        """The README says so in five languages: if this changes, the README text must change."""
        for w in ci.load()["paper_workspaces"]:
            arquivos = {p.name: p.stat().st_size for p in (RAIZ / w["path"]).iterdir()}
            self.assertEqual(set(arquivos), {"README.md", "CHANGELOG.md"})
            self.assertEqual(arquivos["CHANGELOG.md"], 0)

    def test_author_flag_follows_the_creator_list(self) -> None:
        for r in ci.load()["repositories"]:
            if r["zenodo"]:
                z = r["zenodo"]
                self.assertEqual(
                    z["author_is_creator"], "Flores, Carlos Ulisses" in z["creators"]
                )


class TestChecagemFalha(unittest.TestCase):
    """The check reports a disagreement instead of passing it."""

    def test_a_doi_changed_in_the_readme_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            texto = (raiz / "README.md").read_text(encoding="utf-8")
            (raiz / "README.md").write_text(
                texto.replace("zenodo.19244059", "zenodo.19244060"), encoding="utf-8"
            )
            _, problemas = ci.check(raiz)
        self.assertTrue(any("19244059" in p for p in problemas), problemas)
        self.assertTrue(any("19244060" in p for p in problemas), problemas)

    def test_a_repository_the_index_does_not_know_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            texto = (raiz / "README.md").read_text(encoding="utf-8")
            (raiz / "README.md").write_text(
                texto + "\n[x](https://github.com/ulissesflores/not-in-the-index)\n",
                encoding="utf-8",
            )
            _, problemas = ci.check(raiz)
        self.assertTrue(any("not-in-the-index" in p for p in problemas), problemas)

    def test_two_repositories_that_swap_their_dois_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            texto = (raiz / "README.md").read_text(encoding="utf-8")
            trocado = (
                texto.replace("18343438", "@@")
                .replace("19244059", "18343438")
                .replace("@@", "19244059")
            )
            (raiz / "README.md").write_text(trocado, encoding="utf-8")
            _, problemas = ci.check(raiz)
        self.assertTrue(any("repo2llm" in p for p in problemas), problemas)
        self.assertTrue(any("mit508" in p for p in problemas), problemas)

    def test_a_repository_without_doi_that_loses_its_row_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            linhas = (raiz / "README.md").read_text(encoding="utf-8").split("\n")
            sem = [
                ln
                for ln in linhas
                if not (ln.startswith("|") and "odisseo-signal-atlas" in ln)
            ]
            self.assertLess(len(sem), len(linhas))
            (raiz / "README.md").write_text("\n".join(sem), encoding="utf-8")
            _, problemas = ci.check(raiz)
        self.assertTrue(any("odisseo-signal-atlas" in p for p in problemas), problemas)

    def test_a_second_link_in_the_workspace_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            ws = raiz / "papers" / "yape-cellular-autonomy" / "README.md"
            ws.write_text(
                ws.read_text(encoding="utf-8")
                + "\n[x](https://github.com/ulissesflores/extra)\n",
                encoding="utf-8",
            )
            _, problemas = ci.check(raiz)
        self.assertTrue(any("extra" in p for p in problemas), problemas)

    def test_a_workspace_that_loses_its_link_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            ws = raiz / "papers" / "yape-cellular-autonomy" / "README.md"
            ws.write_text(
                re.sub(r"https://github\.com/\S+", "", ws.read_text(encoding="utf-8")),
                encoding="utf-8",
            )
            _, problemas = ci.check(raiz)
        self.assertTrue(
            any("yape-cellular-autonomy" in p for p in problemas), problemas
        )


if __name__ == "__main__":
    unittest.main()
