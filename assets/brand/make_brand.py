# SPDX-License-Identifier: CC-BY-4.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``papers.json`` (the index of this repository: the repositories it
links, the DOIs it lists and the paper workspaces it holds); no number is typed by hand. Claim map ("no
picture without a claim"): banner and card 1, how many public repositories the index links; card 2, how many of
the listed Zenodo DOIs resolved to a record on the snapshot date; card 3, how many of those records name the
author of the index as creator; card 4, how many paper workspaces the repository holds and what each links; the
chart, the same counts side by side.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ulissesflores-research
"""

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": {"rtl": False, "thousands": ",", "decimal": "."},
    "pt-BR": {"rtl": False, "thousands": ".", "decimal": ","},
    "es": {"rtl": False, "thousands": ".", "decimal": ","},
    "it": {"rtl": False, "thousands": ".", "decimal": ","},
    "he": {"rtl": True, "thousands": ",", "decimal": "."},
}
THEMES = {
    "dark": {
        "bg": "#0f1115",
        "panel": "#171a21",
        "line": "#343b47",
        "ink": "#e6e8ec",
        "mute": "#a3acb9",
        "acc": "#fb923c",
        "on_acc": "#2a1203",
        "neg": "#60a5fa",
        "flat": "#7b8696",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f3f5f8",
        "line": "#c6ccd6",
        "ink": "#1b1f27",
        "mute": "#4d5766",
        "acc": "#c2410c",
        "on_acc": "#ffffff",
        "neg": "#1d4ed8",
        "flat": "#8b95a5",
    },
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(
            f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>'
        )
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts)
    )
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(
        f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>'
    )
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang))
            if "vars" in spec
            else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(
        f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True)
    )
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [
        (r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]
    ]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get(
            "zero_stub", True
        )  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(
                text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end")
            )
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(
                text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start")
            )
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(
        f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows
    )
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json
import re

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def measure() -> dict:
    """Count what ``papers.json`` lists; every number the pictures show comes from here.

    Returns
    -------
    dict
        Snapshot date, repositories linked and featured, DOIs listed and resolved at doi.org on the snapshot
        date, DOI records that name the author as creator, paper workspaces and the repositories
        they link; also written to ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    idx = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
    repos = idx["repositories"]
    listed = [r for r in repos if r["doi"]]
    linked = (
        set()
    )  # distinct repositories the paper workspaces link, read from their READMEs
    for w in idx["paper_workspaces"]:
        text = (ROOT / w["path"] / "README.md").read_text(encoding="utf-8")
        linked |= set(
            re.findall(r"https://github\.com/ulissesflores/[A-Za-z0-9._-]+", text)
        )
    return {
        "snapshot": idx["snapshot"],
        "repositories": len(repos),
        "featured": sum(r["role"] == "featured" for r in repos),
        "doi_listed": len(listed),
        "doi_resolved": sum(
            r["resolution"]["doi_org_status"] == 200
            and r["resolution"]["title_matches"]
            for r in listed
        ),
        "author_is_creator": sum(r["zenodo"]["author_is_creator"] for r in listed),
        "paper_workspaces": len(idx["paper_workspaces"]),
        "workspace_links": len(linked),
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "nrepos": f["repositories"],
        "nfeat": f["featured"],
        "ndoi": f["doi_listed"],
        "nlinks": f["workspace_links"],
        # a date keeps its left-to-right order inside right-to-left text (isolate U+2066 .. U+2069)
        "snapshot": f"\u2066{f['snapshot']}\u2069" if lang == "he" else f["snapshot"],
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


TEXT = {
    "en": {
        "title": "Where the research is published",
        "tag": "{nrepos} public repositories and {ndoi} Zenodo DOIs, each one read against its source on {snapshot}.",
        "chips": "papers.json  ·  read by the tests  ·  no data of its own",
        "cards": [
            "public repositories linked from this index, {nfeat} of them featured in the README",
            "Zenodo DOIs listed here, all of which resolved to a record on {snapshot}",
            "DOI records that name the author of this index as creator; the other credits the upstream author",
            "paper workspace in this repository; it links to {nlinks} repository",
        ],
        "chart_title": "What the index lists, counted from papers.json",
        "note": "Counts of papers.json on {snapshot}; Zenodo records read that day. The DOI records are software deposits, not articles.",
    },
    "pt-BR": {
        "title": "Onde a pesquisa está publicada",
        "tag": "{nrepos} repositórios públicos e {ndoi} DOIs do Zenodo, cada um conferido com a fonte em {snapshot}.",
        "chips": "papers.json  ·  lido pelos testes  ·  sem dados próprios",
        "cards": [
            "repositórios públicos ligados a este índice, {nfeat} em destaque no README",
            "DOIs do Zenodo listados aqui, cada um levando a um registro em {snapshot}",
            "registros de DOI com o autor deste índice como criador; o outro credita o autor do software original",
            "espaço de trabalho de artigo neste repositório; ele aponta para {nlinks} repositório",
        ],
        "chart_title": "O que o índice lista, contado a partir de papers.json",
        "note": "Contagens do papers.json em {snapshot}; registros do Zenodo lidos nesse dia. Os registros de DOI são depósitos de software, não artigos.",
    },
    "es": {
        "title": "Dónde está publicada la investigación",
        "tag": "{nrepos} repositorios públicos y {ndoi} DOI de Zenodo, cada uno contrastado con su fuente el {snapshot}.",
        "chips": "papers.json  ·  leído por las pruebas  ·  sin datos propios",
        "cards": [
            "repositorios públicos enlazados desde este índice, {nfeat} destacados en el README",
            "DOI de Zenodo listados aquí; cada uno remitió a un registro el {snapshot}",
            "registros de DOI con el autor de este índice como creador; el otro acredita al autor del software original",
            "espacio de trabajo de artículo en este repositorio; enlaza a {nlinks} repositorio",
        ],
        "chart_title": "Lo que lista el índice, contado desde papers.json",
        "note": "Recuentos de papers.json el {snapshot}; registros de Zenodo leídos ese día. Los registros de DOI son depósitos de software, no artículos.",
    },
    "it": {
        "title": "Dove è pubblicata la ricerca",
        "tag": "{nrepos} repository pubblici e {ndoi} DOI di Zenodo, ciascuno confrontato con la propria fonte il {snapshot}.",
        "chips": "papers.json  ·  letto dai test  ·  nessun dato proprio",
        "cards": [
            "repository pubblici collegati da questo indice, {nfeat} in evidenza nel README",
            "DOI di Zenodo elencati qui, ciascuno rimandava a un record il {snapshot}",
            "record DOI con l'autore di questo indice come creatore; l'altro indica come creatore l'autore del software originale",
            "spazio di lavoro di articolo in questo repository; rimanda a {nlinks} repository",
        ],
        "chart_title": "Che cosa elenca l'indice, contato da papers.json",
        "note": "Conteggi di papers.json il {snapshot}; record di Zenodo letti quel giorno. I record DOI sono depositi di software, non articoli.",
    },
    "he": {
        "title": "היכן המחקר מתפרסם",
        "tag": "{nrepos} מאגרים ציבוריים ו-{ndoi} DOI של Zenodo, כל אחד מהם נבדק מול המקור שלו ב-{snapshot}.",
        "chips": "papers.json  ·  נקרא על ידי הבדיקות  ·  ללא נתונים משלו",
        "cards": [
            "מאגרים ציבוריים המקושרים מהאינדקס, {nfeat} מהם מודגשים ב-README",
            "DOI של Zenodo הרשומים כאן, וכל אחד מהם הפנה לרשומה ב-{snapshot}",
            "רשומות DOI עם מחבר האינדקס כיוצר; האחרת: מחבר התוכנה המקורית",
            "תיקיות עבודה למאמרים במאגר הזה; מספר המאגרים שהן מקשרות אליהם: {nlinks}",
        ],
        "chart_title": "מה האינדקס מונה, לפי papers.json",
        "note": "ספירות מתוך papers.json ב-{snapshot}; רשומות Zenodo נקראו באותו יום. רשומות ה-DOI הן הפקדות תוכנה, לא מאמרים.",
    },
}


def spec_for(f: dict) -> dict:
    """Build the spec of the five-language pictures for the counts ``f``."""
    text = {lang: dict(t) for lang, t in TEXT.items()}
    notes = {lang: t["note"].format(**_vars(f, lang)) for lang, t in text.items()}
    return {
        "repo": "ulissesflores-research",
        "mark": "bars",
        "vars": _vars,
        "text": text,
        "cards": [
            {"value": lambda f, lang: fmt(f["repositories"], lang), "tone": "acc"},
            {
                "value": lambda f, lang: f"{f['doi_resolved']}/{f['doi_listed']}",
                "tone": "acc",
            },
            {
                "value": lambda f, lang: (
                    f"{f['author_is_creator']}/{f['doi_resolved']}"
                ),
                "tone": "ink",
            },
            {"value": lambda f, lang: fmt(f["paper_workspaces"], lang), "tone": "neg"},
        ],
        "chart": {
            "decimals": 0,
            "note": notes,
            "rows": [
                {
                    "label": _row(
                        "Repositories linked",
                        "Repositórios ligados",
                        "Repositorios enlazados",
                        "Repository collegati",
                        "מאגרים מקושרים",
                    ),
                    "value": lambda f: f["repositories"],
                    "tone": "flat",
                },
                {
                    "label": _row(
                        "Featured in the README",
                        "Em destaque no README",
                        "Destacados en el README",
                        "In evidenza nel README",
                        "מודגשים ב-README",
                    ),
                    "value": lambda f: f["featured"],
                    "tone": "flat",
                },
                {
                    "label": _row(
                        "With a Zenodo DOI listed",
                        "Com DOI do Zenodo listado",
                        "Con DOI de Zenodo listado",
                        "Con DOI di Zenodo elencato",
                        "עם DOI של Zenodo רשום",
                    ),
                    "value": lambda f: f["doi_listed"],
                    "tone": "acc",
                },
                {
                    "label": _row(
                        "DOI records with the author as creator",
                        "Registros de DOI com o autor como criador",
                        "Registros de DOI con el autor como creador",
                        "Record DOI con l'autore come creatore",
                        "רשומות DOI שהמחבר מופיע בהן כיוצר",
                    ),
                    "value": lambda f: f["author_is_creator"],
                    "tone": "acc",
                },
                {
                    "label": _row(
                        "Paper workspaces",
                        "Espaços de trabalho de artigo",
                        "Espacios de trabajo de artículo",
                        "Spazi di lavoro di articolo",
                        "תיקיות עבודה של מאמרים",
                    ),
                    "value": lambda f: f["paper_workspaces"],
                    "tone": "neg",
                },
            ],
        },
    }


def dark_mark() -> None:
    """Derive ``lab-lockup-dark.png`` from the original light mark: black stroke -> theme ink."""
    from PIL import Image  # optional: only this derivation needs Pillow

    light = Image.open(OUT / "lab-lockup-light.png").convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2) + "\n", encoding="utf-8"
    )
    names = write_all(spec_for(facts), OUT, facts)
    try:
        dark_mark()
    except ImportError:
        print("Pillow missing: lab-lockup-dark.png left as committed")
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
