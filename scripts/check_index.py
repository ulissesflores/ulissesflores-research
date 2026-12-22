# SPDX-License-Identifier: CC-BY-4.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Check the index of this repository against its own files, and optionally against its sources.

Purpose
-------
``papers.json`` records what this repository lists: the public repositories it links, the Zenodo DOIs
it cites and the paper workspaces it holds. Offline, this script checks that the file and the text
agree: each repository has exactly one row in the results table of ``README.md`` and that row carries
its DOI and no other; every DOI and every repository link the README cites is in ``papers.json``; each
paper workspace links exactly the repository the file says. With ``--online`` it also reads doi.org,
the Zenodo records and the GitHub repositories and reports every field that differs from the snapshot.

Inputs
------
``papers.json``, ``README.md`` and the README of each paper workspace; with ``--online``, the network.

Outputs
-------
One line per listed DOI, a summary, and exit status 0 when everything agrees, 1 otherwise. Nothing is
written to disk.

How to run
----------
``python3 -I scripts/check_index.py`` from the repository root (standard library only);
``python3 -I scripts/check_index.py --online`` to read the sources as well.

Status
------
A consistency check of the index, not an analysis. The Zenodo and GitHub fields in ``papers.json`` are a
dated snapshot (its ``snapshot`` key); ``--online`` is how to re-read them today.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ulissesflores-research
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUB = "https://github.com/ulissesflores/ulissesflores-research"
DOI = re.compile(r"10\.\d{4,9}/[A-Za-z0-9._-]+")
REPO_LINK = re.compile(r"https://github\.com/ulissesflores/[A-Za-z0-9._-]+")


def load(root: Path = ROOT) -> dict:
    """Return the parsed ``papers.json`` of ``root``."""
    return json.loads((root / "papers.json").read_text(encoding="utf-8"))


def repo_links(text: str) -> set[str]:
    """Return the GitHub repository links of the author found in ``text`` (without ``.git``)."""
    return {m.removesuffix(".git") for m in REPO_LINK.findall(text)} - {HUB}


def recorded_dois(repo: dict) -> set[str]:
    """Return every DOI ``papers.json`` records for a repository entry."""
    z = repo["zenodo"]
    found = (
        {repo["doi"], repo["concept_doi"], z["latest_version"]["doi"]} if z else set()
    )
    return found - {None}


def check(root: Path = ROOT) -> tuple[list[str], list[str]]:
    """Compare ``papers.json`` with the README text of ``root``.

    Parameters
    ----------
    root : Path
        Repository root holding ``papers.json``, ``README.md`` and the paper workspaces.

    Returns
    -------
    tuple of list of str
        The report lines, and the problems found (empty when the index and the text agree).
    """
    idx = load(root)
    readme = (root / "README.md").read_text(encoding="utf-8")
    rows = [ln for ln in readme.split("\n") if ln.startswith("|")]
    lines: list[str] = []
    problems: list[str] = []
    for r in idx["repositories"]:
        mine = [ln for ln in rows if f"]({r['url']})" in ln]
        if len(mine) != 1:
            problems.append(
                f"{r['name']} has {len(mine)} rows in the README table, not 1"
            )
            continue
        row = mine[0]
        others = {d for o in idx["repositories"] if o is not r for d in [o["doi"]] if d}
        shown = set(DOI.findall(row))
        ok = shown == ({r["doi"]} if r["doi"] else set()) and not shown & others
        if r["doi"] and f"https://doi.org/{r['doi']}" not in row:
            ok = False
        if not ok:
            problems.append(
                f"the README row of {r['name']} shows {sorted(shown)}, not {r['doi']}"
            )
        if r["doi"]:
            z = r["zenodo"]
            lines.append(
                f"[{'OK' if ok else 'FAIL'}] {r['doi']}  {r['name']}  {z['version']}  "
                f"{z['published']}  {z['resource_type']}"
            )
    known = set().union(*(recorded_dois(r) for r in idx["repositories"]))
    for extra in sorted(set(DOI.findall(readme)) - known):
        problems.append(f"README.md cites {extra}, which papers.json does not record")
    urls = {r["url"] for r in idx["repositories"]}
    for extra in sorted(repo_links(readme) - urls):
        problems.append(f"README.md links {extra}, which papers.json does not list")
    for w in idx["paper_workspaces"]:
        text = root / w["path"] / "README.md"
        repo = next(
            r for r in idx["repositories"] if r["name"] == w["linked_repository"]
        )
        found = (
            repo_links(text.read_text(encoding="utf-8")) if text.is_file() else set()
        )
        if found != {repo["url"]}:
            problems.append(
                f"{w['path']}/README.md links {sorted(found)}, not only {repo['url']}"
            )
    listed = [r for r in idx["repositories"] if r["doi"]]
    creators = sum(r["zenodo"]["author_is_creator"] for r in listed)
    lines.append(
        f"{len(idx['repositories'])} repositories linked, {len(listed)} DOIs listed, "
        f"{creators} records name the author as creator, {len(idx['paper_workspaces'])} paper workspace"
    )
    lines.append(
        f"snapshot {idx['snapshot']}: "
        + ("index consistent" if not problems else "index INCONSISTENT")
    )
    return lines, problems


def _get(url: str, accept: str = "application/json") -> dict:
    """Return the JSON a URL serves (redirects are followed)."""
    req = urllib.request.Request(
        url, headers={"Accept": accept, "User-Agent": "check-index"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def _zenodo(doi: str) -> dict:
    """Return the Zenodo record of a ``10.5281/zenodo.<id>`` DOI."""
    return _get(f"https://zenodo.org/api/records/{doi.rsplit('.', 1)[1]}")


def online(root: Path = ROOT) -> list[str]:
    """Read doi.org, Zenodo and GitHub for every entry and return the fields that differ.

    Parameters
    ----------
    root : Path
        Repository root holding ``papers.json``.

    Returns
    -------
    list of str
        One problem per source that did not answer or whose answer differs from the snapshot.
    """
    problems = []
    for r in load(root)["repositories"]:
        z = r["zenodo"]
        steps = []
        if r["doi"]:
            steps.append(("doi.org", r["doi"], lambda r=r, z=z: _doi_org(r, z)))
            steps.append(("zenodo", r["doi"], lambda r=r, z=z: _zenodo_fields(r, z)))
        steps.append(("github", r["name"], lambda r=r: _github(r)))
        for source, name, step in steps:
            try:
                detail, diffs = step()
            except (OSError, ValueError, KeyError) as exc:
                problems.append(f"{source} {name}: no answer ({exc})")
                continue
            print(f"[{'OK' if not diffs else 'FAIL'}] {source} {name}  {detail}")
            problems += [f"{source} {name}: {d}" for d in diffs]
    return problems


def _doi_org(r: dict, z: dict) -> tuple[str, list[str]]:
    """Ask doi.org for the title of a DOI."""
    title = _get(
        f"https://doi.org/{r['doi']}", "application/vnd.citationstyles.csl+json"
    )["title"]
    return title, (
        [] if title == z["title"] else [f"title is {title!r}, snapshot {z['title']!r}"]
    )


def _zenodo_fields(r: dict, z: dict) -> tuple[str, list[str]]:
    """Compare the Zenodo record of a DOI, and of its latest version, with the snapshot."""
    rec = _zenodo(r["doi"])
    m = rec["metadata"]
    latest = _zenodo(z["latest_version"]["doi"])["metadata"]
    got = {
        "title": m["title"],
        "version": m["version"],
        "published": m["publication_date"],
        "resource_type": m["resource_type"]["type"],
        "creators": [c["name"] for c in m["creators"]],
        "concept_doi": rec["conceptdoi"],
    }
    want = {
        k: z[k] for k in ("title", "version", "published", "resource_type", "creators")
    }
    want["concept_doi"] = r["concept_doi"]
    diffs = [
        f"{k} is {got[k]!r}, snapshot {want[k]!r}" for k in want if got[k] != want[k]
    ]
    lv = z["latest_version"]
    if (latest["version"], latest["publication_date"]) != (
        lv["version"],
        lv["published"],
    ):
        diffs.append(f"latest version record {lv['doi']} differs from the snapshot")
    diffs += [
        f"description lacks {x!r}"
        for x in z.get("description_excerpts", [])
        if x not in m["description"]
    ]
    return f"{got['version']} {got['published']} {got['resource_type']}", diffs


def _github(r: dict) -> tuple[str, list[str]]:
    """Compare a GitHub repository (read under its older name when it has one) with the snapshot."""
    d = _get(f"https://api.github.com/repos/ulissesflores/{r['listed_as']}")
    diffs = []
    if d["name"].lower() != r["name"].lower():
        diffs.append(f"name is {d['name']!r}, snapshot {r['name']!r}")
    if d["private"] == r["public"]:
        diffs.append("visibility changed")
    if d["fork"] != r["fork"]:
        diffs.append(f"fork is {d['fork']}, snapshot {r['fork']}")
    if r.get("github_description") and d["description"] != r["github_description"]:
        diffs.append("description changed")
    return (
        f"ulissesflores/{d['name']}  {'public' if not d['private'] else 'private'}",
        diffs,
    )


def main(argv: list[str]) -> int:
    """Run the offline check (and ``--online`` when asked); return the exit status."""
    lines, problems = check()
    print("\n".join(lines))
    if "--online" in argv:
        problems += online()
    for p in problems:
        print(f"problem: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
