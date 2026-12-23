# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""``scripts/check_index.py`` accepts the index of this repository and rejects a broken one.

Purpose
-------
Locks the shape of ``papers.json`` and shows that the check fails when the text and the index
disagree (a DOI changed in the README, a repository the index does not know, a row that is missing).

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


# The 14 concept DOIs the author's GitHub profile lists: the index must hold every one of them.
PROFILE = [
    "10.5281/zenodo.20276631", "10.5281/zenodo.24410436", "10.5281/zenodo.24471761", "10.5281/zenodo.23752630",
    "10.5281/zenodo.23287128", "10.5281/zenodo.25531596", "10.5281/zenodo.20108648", "10.5281/zenodo.19244058",
    "10.5281/zenodo.20769939", "10.5281/zenodo.18275034", "10.5281/zenodo.24487060", "10.5281/zenodo.24044367",
    "10.5281/zenodo.21708708", "10.5281/zenodo.21445129",
]  # fmt: skip
DOI_RE = r"^10\.5281/zenodo\.\d+$"


class TestIndiceDoRepositorio(unittest.TestCase):
    """The index of this repository agrees with its README."""

    def test_the_check_finds_no_problem(self) -> None:
        linhas, problemas = ci.check()
        self.assertEqual(problemas, [])
        self.assertTrue(linhas[-1].endswith("index consistent"))

    def test_shape_of_each_work(self) -> None:
        idx = ci.load()
        nomes = {r["name"] for r in idx["repositories"]}
        for w in idx["works"]:
            self.assertRegex(w["concept_doi"], DOI_RE)
            self.assertRegex(w["latest_version"]["doi"], DOI_RE)
            self.assertRegex(w["latest_version"]["published"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertIn(w["group"], ci.GROUPS)
            self.assertIn(w["resource_type"], {"software", "publication", "dataset"})
            self.assertTrue(w["label"] and w["title"] and w["creators"])
            self.assertTrue(w["orcid"]["dois"] and w["orcid"]["put_codes"])
            if w["repository"]:
                self.assertIn(w["repository"], nomes)
                self.assertIn(w["repository_source"], {"zenodo", "profile", "github"})
            else:
                self.assertIsNone(w["repository_source"])

    def test_no_doi_is_recorded_twice(self) -> None:
        idx = ci.load()
        conceitos = [e["concept_doi"] for e in idx["works"] + idx["citation_editions"]]
        self.assertEqual(len(conceitos), len(set(conceitos)))
        versoes = [w["latest_version"]["doi"] for w in idx["works"]]
        self.assertEqual(len(versoes), len(set(versoes)))
        self.assertFalse(set(conceitos) & set(versoes))

    def test_the_index_holds_the_fourteen_works_of_the_profile(self) -> None:
        conceitos = {w["concept_doi"] for w in ci.load()["works"]}
        self.assertEqual(set(PROFILE) - conceitos, set())

    def test_every_listed_doi_resolved_to_the_recorded_title(self) -> None:
        idx = ci.load()
        for e in idx["works"] + idx["citation_editions"]:
            self.assertEqual(e["resolution"]["doi_org_status"], 200, e["concept_doi"])
            self.assertTrue(e["resolution"]["title_matches"], e["concept_doi"])

    def test_the_author_flag_follows_the_creator_list(self) -> None:
        idx = ci.load()
        for e in idx["works"] + idx["citation_editions"]:
            self.assertEqual(
                e["author_is_creator"],
                any(c.startswith("Flores, Carlos Ulisses") for c in e["creators"]),
            )
        for w in idx["works"]:
            self.assertTrue(w["author_is_creator"], w["concept_doi"])

    def test_the_citation_edition_is_a_fork_and_not_the_authors_work(self) -> None:
        idx = ci.load()
        (e,) = idx["citation_editions"]
        self.assertFalse(e["author_is_creator"])
        self.assertEqual(e["creators"], [e["upstream_creator"]])
        forks = {r["name"] for r in idx["repositories"] if r["fork"]}
        self.assertEqual(forks, {e["repository"]})
        self.assertNotIn(e["concept_doi"], {w["concept_doi"] for w in idx["works"]})

    def test_the_repositories_are_public_and_listed_once(self) -> None:
        repos = ci.load()["repositories"]
        nomes = [r["name"] for r in repos]
        self.assertEqual(len(nomes), len(set(nomes)))
        for r in repos:
            self.assertEqual(r["url"], f"https://github.com/ulissesflores/{r['name']}")
            self.assertTrue(r["public"])
            self.assertFalse(r["archived"])

    def test_orcid_counts_add_up_and_no_work_is_listed_twice(self) -> None:
        idx = ci.load()
        o = idx["orcid"]
        sem = idx["orcid_without_zenodo_doi"]
        self.assertEqual(o["works"], len(idx["works"]) + len(sem))
        self.assertEqual(o["works_with_zenodo_doi"], len(idx["works"]))
        self.assertEqual(o["works_without_zenodo_doi"], len(sem))
        self.assertEqual(len({w["put_code"] for w in sem}), len(sem))
        for w in sem:
            self.assertIsInstance(w["year"], int)
            self.assertTrue(w["title"])
            self.assertNotIn("|", w["title"])
            self.assertTrue(
                w["url"] is None
                or w["url"].startswith("https://ulissesflores.com/")
                or w["url"] == "https://doi.org/10.17605/osf.io/5vhp6"
            )

    def test_the_paper_workspace_holds_a_readme_and_an_empty_changelog(self) -> None:
        """The README says so in five languages: if this changes, the README text must change."""
        idx = ci.load()
        nomes = {r["name"] for r in idx["repositories"]}
        for w in idx["paper_workspaces"]:
            self.assertIn(w["linked_repository"], nomes)
            arquivos = {p.name: p.stat().st_size for p in (RAIZ / w["path"]).iterdir()}
            self.assertEqual(set(arquivos), {"README.md", "CHANGELOG.md"})
            self.assertEqual(arquivos["CHANGELOG.md"], 0)

    def test_the_second_record_of_the_first_version_is_not_a_listed_work(self) -> None:
        idx = ci.load()
        second = idx["notes"]["repo2llm_second_record"]["doi"]
        self.assertNotIn(second, {w["concept_doi"] for w in idx["works"]})
        self.assertNotIn(second, {w["latest_version"]["doi"] for w in idx["works"]})


class TestChecagemFalha(unittest.TestCase):
    """The check reports a disagreement instead of passing it."""

    def _readme(self, mudar) -> list[str]:
        """Return the problems the check finds after ``mudar`` rewrote the README text."""
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            _copia(raiz)
            texto = (raiz / "README.md").read_text(encoding="utf-8")
            (raiz / "README.md").write_text(mudar(texto), encoding="utf-8")
            return ci.check(raiz)[1]

    def test_a_doi_changed_in_the_readme_is_reported(self) -> None:
        problemas = self._readme(
            lambda t: t.replace("zenodo.19244059", "zenodo.19244060")
        )
        self.assertTrue(any("19244058" in p for p in problemas), problemas)
        self.assertTrue(any("19244060" in p for p in problemas), problemas)

    def test_a_repository_the_index_does_not_know_is_reported(self) -> None:
        problemas = self._readme(
            lambda t: t + "\n[x](https://github.com/ulissesflores/not-in-the-index)\n"
        )
        self.assertTrue(any("not-in-the-index" in p for p in problemas), problemas)

    def test_a_doi_the_index_does_not_record_is_reported(self) -> None:
        problemas = self._readme(lambda t: t + "\nSee 10.5281/zenodo.99999999.\n")
        self.assertTrue(any("99999999" in p for p in problemas), problemas)

    def test_a_doi_outside_zenodo_is_read_whole(self) -> None:
        problemas = self._readme(lambda t: t + "\nSee 10.17605/osf.io/zzzzz.\n")
        self.assertTrue(any("osf.io/zzzzz" in p for p in problemas), problemas)

    def test_two_records_that_swap_their_dois_are_reported(self) -> None:
        problemas = self._readme(
            lambda t: (
                t.replace("18275034", "@@")
                .replace("19244058", "18275034")
                .replace("@@", "19244058")
            )
        )
        self.assertTrue(any("19244058" in p for p in problemas), problemas)
        self.assertTrue(any("18275034" in p for p in problemas), problemas)

    def test_a_record_that_loses_its_row_is_reported(self) -> None:
        def sem(t: str) -> str:
            return "\n".join(
                ln
                for ln in t.split("\n")
                if not (ln.startswith("|") and "zenodo.20769939" in ln)
            )

        problemas = self._readme(sem)
        self.assertTrue(any("20769939" in p for p in problemas), problemas)

    def test_a_row_that_loses_its_repository_link_is_reported(self) -> None:
        problemas = self._readme(
            lambda t: t.replace(
                "](https://github.com/ulissesflores/blast-radius-containment)", "]()"
            )
        )
        self.assertTrue(
            any("blast-radius-containment" in p for p in problemas), problemas
        )

    def test_a_repository_without_doi_that_loses_its_row_is_reported(self) -> None:
        def sem(t: str) -> str:
            return "\n".join(
                ln
                for ln in t.split("\n")
                if not (ln.startswith("|") and "odisseo-signal-atlas" in ln)
            )

        problemas = self._readme(sem)
        self.assertTrue(any("odisseo-signal-atlas" in p for p in problemas), problemas)

    def test_an_orcid_work_that_loses_its_row_is_reported(self) -> None:
        titulo = ci.load()["orcid_without_zenodo_doi"][0]["title"]

        def sem(t: str) -> str:
            return "\n".join(ln for ln in t.split("\n") if titulo not in ln)

        problemas = self._readme(sem)
        self.assertTrue(any(titulo in p for p in problemas), problemas)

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
