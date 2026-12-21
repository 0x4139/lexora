# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.5", "weasyprint>=62", "pyyaml>=6"]
# ///
"""Render generated Markdown documents in legal/md/ to PDF.

Usage:
    uv run scripts/render.py [FILE.md ...] [--out legal]

With no files, renders every document listed in legal/.lexora/generated.json.
``[DE COMPLETAT: …]`` gaps are highlighted so they can't be missed.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

import markdown
from weasyprint import CSS, HTML

from lexlib import ASSETS_DIR
from lexlib import profile as prof
from lexlib.paths import OutputDir

GAP_RE = re.compile(r"\[DE COMPLETAT: ([^\]]+)\]")


def to_html(md_text: str, title: str, company: str) -> str:
    body = markdown.markdown(md_text, extensions=["tables", "sane_lists", "attr_list"], output_format="html5")
    body = GAP_RE.sub(lambda m: f'<mark class="gap">[DE COMPLETAT: {m.group(1)}]</mark>', body)
    return f"""<!doctype html><html lang="ro"><head><meta charset="utf-8">
<title>{html.escape(title)}</title><meta name="author" content="{html.escape(company)}">
<style>@page {{ @top-left {{ content: "{_css_string(company)}"; }} }}</style></head>
<body>{body}</body></html>"""


def _css_string(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def first_heading(md_text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", md_text, re.M)
    return m.group(1).strip() if m else fallback


def render_file(md_path: Path, pdf_path: Path, company: str) -> dict:
    text = md_path.read_text(encoding="utf-8")
    title = first_heading(text, md_path.stem)
    HTML(string=to_html(text, title, company), base_url=str(md_path.parent)).write_pdf(
        pdf_path, stylesheets=[CSS(filename=str(ASSETS_DIR / "document.css"))])
    return {"pdf": str(pdf_path), "title": title, "gaps": len(GAP_RE.findall(text))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    company = prof.get_field(prof.load(out.profile), "company.legal_name", "") or ""
    if args.files:
        mds = [Path(f) for f in args.files]
    else:
        manifest = out.work / "generated.json"
        if not manifest.exists():
            print("Nothing to render: run generate.py first.", file=sys.stderr)
            return 1
        mds = [out.root / d["file"] for d in json.loads(manifest.read_text(encoding="utf-8")).values()]
    results = [render_file(p, out.root / (p.stem + ".pdf"), company) for p in mds]
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
