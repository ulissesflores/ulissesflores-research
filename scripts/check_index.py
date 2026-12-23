# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Check the index of this repository against its own files, and optionally against its sources.

Purpose
-------
``papers.json`` records what this repository lists: every Zenodo record of the author, one per concept
DOI with its newest version, in three groups; the public repositories of those works; one citation edition of
another author's software; and the ORCID works that have no Zenodo DOI. Offline, this script checks that
the file and the text agree: each record has exactly one row in the tables of ``README.md``, and that row
carries its DOIs and no other record's; every DOI and every repository link the README cites is in
``papers.json``; every ORCID work without a Zenodo DOI is listed once; each paper workspace links
exactly the repository the file says. With ``--online`` it also reads ORCID, the Zenodo records, doi.org
and the GitHub repositories and reports what differs from the snapshot.

Inputs
------
``papers.json``, ``README.md`` and the README of each paper workspace; with ``--online``, the network.

Outputs
-------
One line per group and a summary (one line per DOI with ``--verbose``), and exit status 0 when everything
agrees, 1 otherwise. Nothing is written to disk.

How to run
----------
``python3 -I scripts/check_index.py`` from the repository root (standard library only);
``--verbose`` lists every DOI; ``--online`` reads the sources as well.

Status
------
A consistency check of the index, not an analysis. The ORCID, Zenodo and GitHub fields in ``papers.json``
are a dated snapshot (its ``snapshot`` key); ``--online`` is how to re-read them today.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ulissesflores-research
"""

from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUB = "https://github.com/ulissesflores/ulissesflores-research"
DOI = re.compile(r"10\.\d{4,9}/[A-Za-z0-9._/-]*[A-Za-z0-9]")
REPO_LINK = re.compile(r"https://github\.com/ulissesflores/[A-Za-z0-9._-]+")
GROUPS = {
    "agents": "AI agents and software",
    "simulation": "Simulation and resilience",
    "data": "Data, statistics and audits",
}
ORCID = "0000-0002-6034-7765"


def load(root: Path = ROOT) -> dict:
    """Return the parsed ``papers.json`` of ``root``."""
    return json.loads((root / "papers.json").read_text(encoding="utf-8"))


def repo_links(text: str) -> set[str]:
    """Return the GitHub repository links of the author found in ``text`` (without ``.git``)."""
    return {m.removesuffix(".git") for m in REPO_LINK.findall(text)} - {HUB}


def recorded_dois(entry: dict) -> set[str]:
    """Return every DOI ``papers.json`` records for a work or a citation edition."""
    found = {entry["concept_doi"], entry["latest_version"]["doi"]}
    return found | set(entry.get("orcid", {}).get("dois", []))


def all_recorded(idx: dict) -> set[str]:
    """Return every DOI ``papers.json`` records anywhere."""
    found: set[str] = set()
    for e in idx["works"] + idx["citation_editions"]:
        found |= recorded_dois(e)
    found.add(idx["notes"]["repo2llm_second_record"]["doi"])
    for w in idx["orcid_without_zenodo_doi"]:
        found |= set(DOI.findall(w["url"] or ""))
    return found


def _row_problems(rows: list[str], e: dict, others: set[str], what: str) -> list[str]:
    """Return the problems of the one README row that must carry the DOIs of ``e``."""
    mine = [ln for ln in rows if f"https://doi.org/{e['concept_doi']})" in ln]
    if len(mine) != 1:
        return [f"{what} has {len(mine)} rows in the README tables, not 1"]
    shown = set(DOI.findall(mine[0]))
    want = {e["concept_doi"], e["latest_version"]["doi"]}
    problems = []
    if shown != want or shown & others:
        problems.append(
            f"the README row of {what} shows {sorted(shown)}, not {sorted(want)}"
        )
    if f"https://doi.org/{e['latest_version']['doi']})" not in mine[0]:
        problems.append(f"the README row of {what} does not link its newest version")
    return problems


def check(root: Path = ROOT, verbose: bool = False) -> tuple[list[str], list[str]]:
    """Compare ``papers.json`` with the README text of ``root``.

    Parameters
    ----------
    root : Path
        Repository root holding ``papers.json``, ``README.md`` and the paper workspaces.
    verbose : bool
        Also return one line per DOI.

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
    entries = idx["works"] + idx["citation_editions"]
    concepts = [e["concept_doi"] for e in entries]
    if len(concepts) != len(set(concepts)):
        problems.append("a concept DOI is recorded twice")
    repos = {r["name"]: r for r in idx["repositories"]}
    for w in idx["works"]:
        if w["group"] not in GROUPS:
            problems.append(f"{w['concept_doi']} is in an unknown group {w['group']!r}")
        if w["repository"] and w["repository"] not in repos:
            problems.append(
                f"{w['concept_doi']} names the unlisted repository {w['repository']}"
            )
    for g, name in GROUPS.items():
        members = [w for w in idx["works"] if w["group"] == g]
        bad = 0
        for e in members:
            others = {d for o in entries if o is not e for d in recorded_dois(o)}
            found = _row_problems(rows, e, others, e["concept_doi"])
            row = next(
                (ln for ln in rows if f"https://doi.org/{e['concept_doi']})" in ln), ""
            )
            if e["repository"] and f"]({repos[e['repository']]['url']})" not in row:
                found.append(
                    f"the row of {e['concept_doi']} does not link {e['repository']}"
                )
            if e["label"] not in row:
                found.append(f"the row of {e['concept_doi']} does not carry its label")
            problems += found
            bad += bool(found)
            if verbose:
                v = e["latest_version"]
                lines.append(
                    f"[{'FAIL' if found else 'OK'}] {e['concept_doi']}  {v['doi']}  "
                    f"{v['version'] or '-'}  {v['published']}  {e['resource_type']}"
                )
        lines.append(
            f"[{'OK' if not bad else 'FAIL'}] {name:<28}{len(members):>2} records, {len(members) - bad} README rows agree"
        )
    for e in idx["citation_editions"]:
        others = {d for o in entries if o is not e for d in recorded_dois(o)}
        found = _row_problems(rows, e, others, e["concept_doi"])
        problems += found
        lines.append(
            f"[{'OK' if not found else 'FAIL'}] citation edition: creator {e['upstream_creator']}, "
            f"not the author"
        )
    for r in idx["repositories_without_doi"]:
        mine = [ln for ln in rows if f"]({r['url']})" in ln]
        if len(mine) != 1 or DOI.findall(mine[0]):
            problems.append(f"{r['name']} must have one README row and no DOI")
    known = all_recorded(idx)
    for extra in sorted(set(DOI.findall(readme)) - known):
        problems.append(f"README.md cites {extra}, which papers.json does not record")
    urls = {r["url"] for r in idx["repositories"]}
    for extra in sorted(repo_links(readme) - urls):
        problems.append(f"README.md links {extra}, which papers.json does not list")
    for r in idx["repositories"]:
        if r["url"] not in repo_links(readme):
            problems.append(
                f"{r['name']} is listed in papers.json but not linked in README.md"
            )
    for w in idx["paper_workspaces"]:
        text = root / w["path"] / "README.md"
        repo = repos[w["linked_repository"]]
        found = (
            repo_links(text.read_text(encoding="utf-8")) if text.is_file() else set()
        )
        if found != {repo["url"]}:
            problems.append(
                f"{w['path']}/README.md links {sorted(found)}, not only {repo['url']}"
            )
    nodoi = idx["orcid_without_zenodo_doi"]
    shown = 0
    for w in nodoi:
        n = readme.count(f"| {w['year']} | {w['title']} |")
        shown += n == 1
        if n != 1:
            problems.append(f"the ORCID work {w['title']!r} has {n} README rows, not 1")
    o = idx["orcid"]
    if (o["works_with_zenodo_doi"], o["works_without_zenodo_doi"], o["works"]) != (
        len(idx["works"]),
        len(nodoi),
        len(idx["works"]) + len(nodoi),
    ):
        problems.append("the ORCID counts in papers.json do not add up")
    lines.append(
        f"[{'OK' if shown == len(nodoi) else 'FAIL'}] ORCID: {len(idx['works'])} works with a Zenodo DOI, "
        f"{shown} of {len(nodoi)} without one listed apart"
    )
    nrepos = len({w["repository"] for w in idx["works"] if w["repository"]})
    lines.append(
        f"{len(idx['works'])} Zenodo records, {nrepos} repositories, "
        f"{len(idx['citation_editions'])} citation edition, {len(nodoi)} ORCID works, no Zenodo DOI"
    )
    lines.append(
        f"snapshot {idx['snapshot']}: "
        + ("index consistent" if not problems else "index INCONSISTENT")
    )
    return lines, problems


def _get(url: str, accept: str = "application/json") -> dict | list:
    """Return the JSON a URL serves (redirects are followed; a timeout is retried twice)."""
    req = urllib.request.Request(
        url, headers={"Accept": accept, "User-Agent": "check-index"}
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))
    raise AssertionError("unreachable")  # pragma: no cover


def _norm(title: str) -> str:
    """Return a title without markup, entities or case, to compare it across sources."""
    return (
        re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", title)))
        .strip()
        .lower()
    )


def _orcid(idx: dict) -> list[str]:
    """Compare the public ORCID works list with the snapshot."""
    groups = _get(f"https://pub.orcid.org/v3.0/{ORCID}/works")["group"]
    got_dois: set[str] = set()
    got_nodoi: list[tuple[str, str]] = []
    for g in groups:
        ids = [i["external-id-value"] for i in g["external-ids"]["external-id"]]
        zenodo = {i for i in ids if i.startswith("10.5281/zenodo.")}
        got_dois |= zenodo
        if not zenodo:
            got_nodoi.append(
                (
                    g["work-summary"][0]["publication-date"]["year"]["value"],
                    _norm(g["work-summary"][0]["title"]["title"]["value"]),
                )
            )
    want_dois = {d for w in idx["works"] for d in w["orcid"]["dois"]}
    want_nodoi = sorted(
        (str(w["year"]), _norm(w["title"])) for w in idx["orcid_without_zenodo_doi"]
    )
    out = [
        f"orcid: {d} is in the snapshot but not on ORCID"
        for d in sorted(want_dois - got_dois)
    ]
    out += [
        f"orcid: {d} is on ORCID but not in the snapshot"
        for d in sorted(got_dois - want_dois)
    ]
    if sorted(got_nodoi) != want_nodoi:
        out.append(
            f"orcid: works without a Zenodo DOI differ ({len(got_nodoi)} there, {len(want_nodoi)} in the snapshot)"
        )
    print(
        f"[{'OK' if not out else 'FAIL'}] orcid  {len(groups)} works, {len(got_dois)} Zenodo DOIs"
    )
    return out


def _zenodo(idx: dict) -> list[str]:
    """Compare the Zenodo records of the author with the snapshot.

    The search by ORCID gives the set of concepts; each concept DOI is then read on its own, because it
    resolves to the newest version at once while the search index can lag behind a new version.
    """
    hits: list[dict] = []
    page = 1
    while True:
        q = f'creators.orcid:"{ORCID}"'.replace('"', "%22")
        res = _get(
            f"https://zenodo.org/api/records?q={q}&size=25&page={page}&all_versions=false"
        )
        hits += res["hits"]["hits"]
        if len(hits) >= res["hits"]["total"] or not res["hits"]["hits"]:
            break
        page += 1
        time.sleep(1)
    out = []
    for w in idx["works"]:
        time.sleep(1)
        rec = _get(
            f"https://zenodo.org/api/records/{w['concept_doi'].rsplit('.', 1)[1]}"
        )
        m = rec["metadata"]
        got = {
            "title": m["title"],
            "resource_type": m["resource_type"]["type"],
            "creators": [c["name"] for c in m["creators"]],
            "latest_doi": rec["doi"],
            "version": m.get("version") or "",
            "published": m["publication_date"],
        }
        v = w["latest_version"]
        want = {
            "title": w["title"],
            "resource_type": w["resource_type"],
            "creators": w["creators"],
            "latest_doi": v["doi"],
            "version": v["version"],
            "published": v["published"],
        }
        out += [
            f"zenodo {w['concept_doi']}: {k} is {got[k]!r}, snapshot {want[k]!r}"
            for k in want
            if got[k] != want[k]
        ]
    known = {w["concept_doi"] for w in idx["works"]}
    out += [
        f"zenodo: {h['conceptdoi']} is a record of the author not in the snapshot"
        for h in hits
        if h["conceptdoi"] not in known
    ]
    for e in idx["citation_editions"]:
        rec = _get(
            f"https://zenodo.org/api/records/{e['latest_version']['doi'].rsplit('.', 1)[1]}"
        )
        m = rec["metadata"]
        if (
            rec["conceptdoi"] != e["concept_doi"]
            or [c["name"] for c in m["creators"]] != e["creators"]
        ):
            out.append(f"zenodo {e['concept_doi']}: concept or creators differ")
        out += [
            f"zenodo {e['concept_doi']}: description lacks {x!r}"
            for x in e["description_excerpts"]
            if x not in m["description"]
        ]
    print(
        f"[{'OK' if not out else 'FAIL'}] zenodo  {len(idx['works'])} records read, newest version of each; search finds {len(hits)}"
    )
    return out


def _doi_org(idx: dict) -> list[str]:
    """Ask doi.org for the title of every concept DOI."""
    out = []
    entries = idx["works"] + idx["citation_editions"]

    def ask(e: dict) -> str | None:
        try:
            title = _get(
                f"https://doi.org/{e['concept_doi']}",
                "application/vnd.citationstyles.csl+json",
            )["title"]
        except (OSError, ValueError, KeyError) as exc:
            return f"doi.org {e['concept_doi']}: no answer ({exc})"
        if _norm(title) != _norm(e["title"]):
            return f"doi.org {e['concept_doi']}: title is {title!r}, snapshot {e['title']!r}"
        return None

    with ThreadPoolExecutor(4) as pool:
        out = [p for p in pool.map(ask, entries) if p]
    print(
        f"[{'OK' if not out else 'FAIL'}] doi.org  {len(entries) - len(out)} of {len(entries)} concept DOIs resolve to the recorded title"
    )
    return out


def _github(idx: dict) -> list[str]:
    """Compare the GitHub repositories of the author (name, visibility, fork flag) with the snapshot."""
    live = {
        r["name"]: r
        for r in _get("https://api.github.com/users/ulissesflores/repos?per_page=100")
    }
    out = []
    for r in idx["repositories"]:
        d = live.get(r["name"])
        if d is None:
            out.append(f"github {r['name']}: not in the public list")
            continue
        if d["fork"] != r["fork"]:
            out.append(f"github {r['name']}: fork is {d['fork']}, snapshot {r['fork']}")
        if d["archived"] != r["archived"]:
            out.append(
                f"github {r['name']}: archived is {d['archived']}, snapshot {r['archived']}"
            )
    print(
        f"[{'OK' if not out else 'FAIL'}] github  {len(idx['repositories'])} repositories public, fork flags as recorded"
    )
    return out


def online(root: Path = ROOT) -> list[str]:
    """Read ORCID, Zenodo, doi.org and GitHub and return the fields that differ from ``papers.json``.

    Parameters
    ----------
    root : Path
        Repository root holding ``papers.json``.

    Returns
    -------
    list of str
        One problem per source that did not answer or whose answer differs from the snapshot.
    """
    idx = load(root)
    problems: list[str] = []
    for source, step in (
        ("orcid", _orcid),
        ("zenodo", _zenodo),
        ("doi.org", _doi_org),
        ("github", _github),
    ):
        try:
            problems += step(idx)
        except (OSError, ValueError, KeyError) as exc:
            problems.append(f"{source}: no answer ({exc})")
    return problems


def main(argv: list[str]) -> int:
    """Run the offline check (and ``--online`` when asked); return the exit status."""
    lines, problems = check(verbose="--verbose" in argv)
    print("\n".join(lines))
    if "--online" in argv:
        problems += online()
    for p in problems:
        print(f"problem: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
