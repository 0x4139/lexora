"""Legal-review points recorded in a template's sources file (templates/sources/<slug>.md).

Convention (templates/CONVENTIONS.md): the points a lawyer must check before the document is used
are listed under one or more level-2 headings containing ``legal review`` (English files, e.g.
``## Open points for legal review``) or ``revizuire juridică`` (Romanian files, e.g.
``## Modificări recente și aspecte incerte (necesită revizuire juridică)``). Each top-level list
item (``1.``, ``-``, ``*``) is one point, with its continuation lines and nested items; a plain
paragraph in such a section is a point too. scripts/report.py prints them under each generated
document in the compliance report.
"""

from __future__ import annotations

import re
from pathlib import Path

from lexlib import TEMPLATES_DIR

REVIEW_HEADING = re.compile(r"legal review|revizuire juridic", re.I)
_H2 = re.compile(r"^##\s+(.*?)\s*#*\s*$")
_ITEM = re.compile(r"^(?:\d+[.)]|[-*+])\s+(.*)$")


def sources_file(slug: str, template: str | Path | None = None) -> Path | None:
    """The sources file of a template: ``sources/<slug>.md`` next to the template (a run-time template
    cached in ``legal/.lexora/templates/``) or next to its language folder (bundled ``templates/ro/x.md``
    -> ``templates/sources/x.md``). With no template: the bundled one."""
    if template is None:
        candidates = [TEMPLATES_DIR.parent / "sources" / f"{slug}.md"]
    else:
        t = Path(template)
        candidates = [t.parent / "sources" / f"{slug}.md", t.parent.parent / "sources" / f"{slug}.md"]
    return next((p for p in candidates if p.is_file()), None)


def review_points(text: str) -> list[str]:
    """Every point listed under the legal-review headings of a sources file, as one-line Markdown."""
    points: list[str] = []
    current: list[str] = []
    in_section = after_blank = False

    def close() -> None:
        if current:
            points.append(" ".join(current))
            current.clear()

    for raw in text.splitlines():
        heading = _H2.match(raw)
        if heading:
            close()
            in_section = bool(REVIEW_HEADING.search(heading.group(1)))
            continue
        if not in_section:
            continue
        line = raw.strip()
        if not line:
            after_blank = True
            continue
        indented = raw[:1] in (" ", "\t")
        item = None if indented else _ITEM.match(raw)
        if line.startswith("#"):  # a sub-heading: ends the point, is not one itself
            close()
        elif item:  # a new top-level point
            close()
            current.append(item.group(1).strip())
        elif current and (indented or not after_blank):  # continuation line or nested item
            nested = _ITEM.match(line)
            current.append(nested.group(1).strip() if nested else line)
        else:  # a plain paragraph is a point of its own
            close()
            current.append(line)
        after_blank = False
    close()
    return points


def review_points_for(slug: str, template: str | Path | None = None) -> tuple[Path | None, list[str]]:
    path = sources_file(slug, template)
    if path is None:
        return None, []
    return path, review_points(path.read_text(encoding="utf-8"))
