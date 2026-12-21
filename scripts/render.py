# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.5", "weasyprint>=62", "pyyaml>=6", "pypdf>=5"]
# ///
"""Render generated Markdown documents in legal/md/ to PDF, and the all-documents.pdf bundle.

Usage:
    uv run scripts/render.py [--out legal] [--force]
    uv run scripts/render.py FILE.md [...] [--out legal]

With no files, renders every document listed in legal/.lexora/generated.json to
legal/<Romanian file name>.pdf (only those whose Markdown changed since their PDF, unless
``--force``) and rebuilds legal/all-documents.pdf: a cover page (company identity, date, list of
documents), a table of contents, then every document, public ones first and internal ones after
(labelled "Document intern"). ``[DE COMPLETAT: …]`` gaps are highlighted so they can't be missed.
"""

from __future__ import annotations

import argparse
import html
import io
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any

import markdown
from weasyprint import CSS, HTML

from lexlib import ASSETS_DIR
from lexlib import profile as prof
from lexlib.paths import OutputDir

GAP_RE = re.compile(r"\[DE COMPLETAT: ((?:[^\[\]]|\[\])+)\]")
BUNDLE = "all-documents.pdf"
INTERNAL_LABEL = "Document intern"
FRONT_CSS = """
@page { @top-left { content: none; } @top-right { content: none; } @bottom-right { content: none; } }
.cover { break-after: page; }
.kicker { font-size: 9pt; letter-spacing: 0.08em; text-transform: uppercase; color: #6b7280; margin: 8mm 0 2mm; }
.cover-title { font-size: 24pt; font-weight: 700; color: #13245A; line-height: 1.2; margin: 0 0 6mm;
  padding-bottom: 3mm; border-bottom: 2px solid #F2B632; }
table.identity td:first-child { width: 32%; color: #4b5563; }
.cover ol { font-size: 9pt; } .cover ol li { text-align: left; margin-bottom: 0.4mm; }
.cover .meta, .toc .meta { color: #6b7280; font-size: 8.5pt; }
.tag { white-space: nowrap; font-size: 7.5pt; font-weight: 600; padding: 0 1.2mm; border-radius: 1mm; background: #e5e7eb; color: #374151; }
.tag.review { background: #fde2e7; color: #9f1239; }
.disclaimer { margin-top: 8mm; font-size: 8.5pt; color: #4b5563; }
.toc h2 { margin-top: 0; }
table.toc-list { font-size: 9pt; margin-top: 1mm; } table.toc-list td { border: 0; border-bottom: 0.5pt dotted #d1d5db; padding: 0.8mm 1mm; }
table.toc-list td.page { width: 14mm; text-align: right; white-space: nowrap; }
"""


def to_html(md_text: str, title: str, company: str, label: str | None = None) -> str:
    body = markdown.markdown(md_text, extensions=["tables", "sane_lists", "attr_list"], output_format="html5")
    body = GAP_RE.sub(lambda m: f'<mark class="gap">[DE COMPLETAT: {m.group(1)}]</mark>', body)
    header = " · ".join(x for x in (company, label) if x)
    banner = f'<p class="doc-label">{html.escape(label)}</p>' if label else ""
    return f"""<!doctype html><html lang="ro"><head><meta charset="utf-8">
<title>{html.escape(title)}</title><meta name="author" content="{html.escape(company)}">
<style>@page {{ @top-left {{ content: "{_css_string(header)}"; }} }}</style></head>
<body>{banner}{body}</body></html>"""


def _css_string(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def first_heading(md_text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", md_text, re.M)
    return m.group(1).strip() if m else fallback


def render_file(md_path: Path, pdf_path: Path, company: str, label: str | None = None) -> dict:
    text = md_path.read_text(encoding="utf-8")
    title = first_heading(text, md_path.stem)
    HTML(string=to_html(text, title, company, label), base_url=str(md_path.parent)).write_pdf(
        pdf_path, stylesheets=[CSS(filename=str(ASSETS_DIR / "document.css"))])
    return {"pdf": str(pdf_path), "title": title, "gaps": len(GAP_RE.findall(text))}


# --- bundle -----------------------------------------------------------------------------------

def bundle_order(manifest: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Public documents first, internal ones after; each group in catalog (inventory id) order."""
    def key(item):
        slug, d = item
        ids = d.get("inventory_ids") or ["999"]
        return (d.get("document_type") == "internal", min(ids), slug)
    return sorted(manifest.items(), key=key)


def _identity_rows(profile: dict[str, Any]) -> list[tuple[str, str]]:
    g = lambda p: prof.get_field(profile, p)  # noqa: E731
    rows = [("CUI", g("company.cui")), ("Nr. Registrul Comerțului", g("company.reg_com")), ("EUID", g("company.euid")),
            ("Sediul social", g("company.address")), ("Website", g("site.url")), ("E-mail", g("contact.email"))]
    return [(k, str(v)) for k, v in rows if v not in (None, "")]


def front_html(profile: dict[str, Any], docs: list[tuple[str, dict[str, Any]]], pages: dict[str, int],
               on: date) -> str:
    """Cover page (identity, date, document list) and table of contents (``pages``: slug -> first page)."""
    company = prof.get_field(profile, "company.legal_name") or "[DE COMPLETAT: company.legal_name]"
    e = html.escape
    ident = "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in _identity_rows(profile))
    ident += f"<tr><td>Data generării</td><td>{on.strftime('%d.%m.%Y')}</td></tr>"

    def tags(d: dict[str, Any]) -> str:
        out = []
        if d.get("document_type") == "internal":
            out.append(f'<span class="tag">{INTERNAL_LABEL}</span>')
        if d.get("needs_legal_review"):
            out.append('<span class="tag review">necesită revizuire juridică</span>')
        return " ".join(out)

    items = "".join(f"<li>{e(d['title'])} {tags(d)}</li>" for _, d in docs)

    def meta(d: dict[str, Any]) -> str:
        gaps = len(d.get("gaps") or [])
        return (f"<br><span class=\"meta\">Intrări din inventar: {e(', '.join(d.get('inventory_ids') or []) or '—')}"
                f"{f' · {gaps} valori de completat' if gaps else ''}</span>")

    def toc_group(title: str, group: list[tuple[str, dict[str, Any]]]) -> str:
        if not group:
            return ""
        rows = "".join(f"<tr><td>{e(d['title'])} {tags(d)}{meta(d)}</td><td class=\"page\">{pages.get(s, '')}</td></tr>"
                       for s, d in group)
        return f"<h3>{e(title)}</h3><table class=\"toc-list\"><tbody>{rows}</tbody></table>"

    public = [x for x in docs if x[1].get("document_type") != "internal"]
    internal = [x for x in docs if x[1].get("document_type") == "internal"]
    return f"""<!doctype html><html lang="ro"><head><meta charset="utf-8"><title>Documente juridice — {e(company)}</title>
</head><body>
<section class="cover">
<p class="kicker">Documente juridice</p>
<div class="cover-title">{e(company)}</div>
<table class="identity"><tbody>{ident}</tbody></table>
<h2>Documente incluse ({len(docs)})</h2>
<ol>{items}</ol>
<p class="disclaimer">Proiecte generate automat din informațiile disponibile despre site și despre societate.
Valorile necunoscute sunt marcate „[DE COMPLETAT: …]”. Documentele trebuie verificate de un jurist calificat
înainte de publicare sau utilizare; nu constituie consultanță juridică.</p>
</section>
<section class="toc">
<h2>Cuprins</h2>
<p class="meta">Numerele de pagină se referă la acest fișier PDF.</p>
{toc_group("Documente publice", public)}
{toc_group("Documente interne (" + INTERNAL_LABEL + ")", internal)}
</section>
</body></html>"""


def _render_front(profile, docs, pages, on) -> bytes:
    return HTML(string=front_html(profile, docs, pages, on)).write_pdf(
        stylesheets=[CSS(filename=str(ASSETS_DIR / "document.css")), CSS(string=FRONT_CSS)])


def build_bundle(out: OutputDir, manifest: dict[str, Any], profile: dict[str, Any], on: date | None = None) -> dict:
    """legal/all-documents.pdf: cover + table of contents + every document's PDF, with bookmarks."""
    from pypdf import PdfReader, PdfWriter

    on = on or date.today()
    docs = [(s, d) for s, d in bundle_order(manifest) if (out.root / d["pdf"]).exists()]
    counts = {s: len(PdfReader(out.root / d["pdf"]).pages) for s, d in docs}
    front, n_front = b"", 0
    for _ in range(3):  # the table of contents' own length shifts the page numbers it shows
        pages, page = {}, n_front + 1
        for s, _d in docs:
            pages[s] = page
            page += counts[s]
        front = _render_front(profile, docs, pages, on)
        n = len(PdfReader(io.BytesIO(front)).pages)
        if n == n_front:
            break
        n_front = n
    writer = PdfWriter()
    writer.append(io.BytesIO(front), outline_item="Cuprins")
    for s, d in docs:
        label = f"{d['title']} ({INTERNAL_LABEL})" if d.get("document_type") == "internal" else d["title"]
        writer.append(str(out.root / d["pdf"]), outline_item=label)
    company = prof.get_field(profile, "company.legal_name") or ""
    writer.add_metadata({"/Title": f"Documente juridice — {company}".strip(" —"), "/Author": company})
    path = out.root / BUNDLE
    with path.open("wb") as f:
        writer.write(f)
    return {"pdf": str(path), "documents": [s for s, _ in docs], "pages": n_front + sum(counts.values()),
            "toc": pages}


def _stale(md: Path, pdf: Path) -> bool:
    return not pdf.exists() or pdf.stat().st_mtime < md.stat().st_mtime


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--force", action="store_true", help="re-render every PDF, even if its Markdown is unchanged")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    profile = prof.load(out.profile)
    company = prof.get_field(profile, "company.legal_name", "") or ""
    if args.files:
        results = [render_file(Path(f), out.root / (Path(f).stem + ".pdf"), company) for f in args.files]
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    manifest_path = out.work / "generated.json"
    if not manifest_path.exists():
        print("Nothing to render: run generate.py first.", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rendered, unchanged = [], []
    for slug, d in bundle_order(manifest):
        md = out.root / d["file"]
        pdf = out.root / d.get("pdf", Path(d["file"]).stem + ".pdf")
        d["pdf"] = pdf.name
        if not md.exists():
            print(f"Missing {md}: run generate.py again.", file=sys.stderr)
            return 1
        if args.force or _stale(md, pdf):
            label = INTERNAL_LABEL if d.get("document_type") == "internal" else None
            rendered.append({"document": slug, **render_file(md, pdf, company, label)})
        else:
            unchanged.append(slug)
    result: dict[str, Any] = {"rendered": rendered, "unchanged": unchanged}
    if manifest:
        result["bundle"] = build_bundle(out, manifest, profile)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
