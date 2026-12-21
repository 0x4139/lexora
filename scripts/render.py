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

English versions checked by ``translate.py check`` (``en`` in generated.json) are rendered too, to
legal/<slug>.pdf (e.g. privacy-policy.pdf), with legal/all-documents-en.pdf as their bundle. An English
version whose Romanian text changed since it was checked is stale: it is skipped (and listed) until it
is re-translated.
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
from lexlib import i18n
from lexlib import profile as prof
from lexlib.paths import OutputDir

GAP_RE = re.compile(r"\[DE COMPLETAT: ((?:[^\[\]]|\[\])+)\]")
BUNDLE = "all-documents.pdf"
INTERNAL_LABEL = "Document intern"
# Cover page / table of contents wording per language (the documents themselves are already translated).
STRINGS = {
    "ro": {
        "kicker": "Documente juridice", "date": "Data generării", "included": "Documente incluse",
        "internal": INTERNAL_LABEL, "review": "necesită revizuire juridică", "entries": "Intrări din inventar",
        "gaps": "valori de completat", "toc": "Cuprins", "toc_note": "Numerele de pagină se referă la acest fișier PDF.",
        "public": "Documente publice", "internal_group": "Documente interne",
        "identity": ["CUI", "Nr. Registrul Comerțului", "EUID", "Sediul social", "Website", "E-mail"],
        "disclaimer": "Proiecte generate automat din informațiile disponibile despre site și despre societate. "
                      "Valorile necunoscute sunt marcate „[DE COMPLETAT: …]”. Documentele trebuie verificate de un "
                      "jurist calificat înainte de publicare sau utilizare; nu constituie consultanță juridică.",
    },
    "en": {
        "kicker": "Legal documents (English version)", "date": "Generated on", "included": "Documents included",
        "internal": i18n.INTERNAL_LABEL, "review": "needs legal review", "entries": "Inventory entries",
        "gaps": "values to complete", "toc": "Contents", "toc_note": "Page numbers refer to this PDF file.",
        "public": "Public documents", "internal_group": "Internal documents",
        "identity": ["CUI (tax ID)", "Trade Register no.", "EUID", "Registered office", "Website", "E-mail"],
        "disclaimer": "English translations of drafts generated automatically from the information available about "
                      "the site and the company. " + i18n.NOTICE + " Unknown values are marked "
                      "“[DE COMPLETAT: …]” (to be completed). The documents must be reviewed by a qualified "
                      "lawyer before publication or use; they are not legal advice.",
    },
}
# document.css numbers pages in Romanian; other languages override it.
PAGE_CSS = {"en": '@page { @bottom-right { content: "Page " counter(page) " of " counter(pages); } }'}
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


def to_html(md_text: str, title: str, company: str, label: str | None = None, lang: str = "ro") -> str:
    body = markdown.markdown(md_text, extensions=["tables", "sane_lists", "attr_list"], output_format="html5")
    body = GAP_RE.sub(lambda m: f'<mark class="gap">[DE COMPLETAT: {m.group(1)}]</mark>', body)
    header = " · ".join(x for x in (company, label) if x)
    banner = f'<p class="doc-label">{html.escape(label)}</p>' if label else ""
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<title>{html.escape(title)}</title><meta name="author" content="{html.escape(company)}">
<style>@page {{ @top-left {{ content: "{_css_string(header)}"; }} }}</style></head>
<body>{banner}{body}</body></html>"""


def _css_string(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def first_heading(md_text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", md_text, re.M)
    return m.group(1).strip() if m else fallback


def render_file(md_path: Path, pdf_path: Path, company: str, label: str | None = None, lang: str = "ro") -> dict:
    text = md_path.read_text(encoding="utf-8")
    title = first_heading(text, md_path.stem)
    sheets = [CSS(filename=str(ASSETS_DIR / "document.css"))] + ([CSS(string=PAGE_CSS[lang])] if lang in PAGE_CSS else [])
    HTML(string=to_html(text, title, company, label, lang), base_url=str(md_path.parent)).write_pdf(
        pdf_path, stylesheets=sheets)
    return {"pdf": str(pdf_path), "title": title, "gaps": len(GAP_RE.findall(text))}


# --- bundle -----------------------------------------------------------------------------------

def bundle_order(manifest: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Public documents first, internal ones after; each group in catalog (inventory id) order."""
    def key(item):
        slug, d = item
        ids = d.get("inventory_ids") or ["999"]
        return (d.get("document_type") == "internal", min(ids), slug)
    return sorted(manifest.items(), key=key)


def _identity_rows(profile: dict[str, Any], lang: str = "ro") -> list[tuple[str, str]]:
    g = lambda p: prof.get_field(profile, p)  # noqa: E731
    fields = ("company.cui", "company.reg_com", "company.euid", "company.address", "site.url", "contact.email")
    rows = [(label, g(f)) for label, f in zip(STRINGS[lang]["identity"], fields)]
    return [(k, str(v)) for k, v in rows if v not in (None, "")]


def front_html(profile: dict[str, Any], docs: list[tuple[str, dict[str, Any]]], pages: dict[str, int],
               on: date, lang: str = "ro") -> str:
    """Cover page (identity, date, document list) and table of contents (``pages``: slug -> first page)."""
    t = STRINGS[lang]
    company = prof.get_field(profile, "company.legal_name") or "[DE COMPLETAT: company.legal_name]"
    e = html.escape
    ident = "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in _identity_rows(profile, lang))
    ident += f"<tr><td>{t['date']}</td><td>{on.strftime('%d.%m.%Y')}</td></tr>"

    def tags(d: dict[str, Any]) -> str:
        out = []
        if d.get("document_type") == "internal":
            out.append(f'<span class="tag">{t["internal"]}</span>')
        if d.get("needs_legal_review"):
            out.append(f'<span class="tag review">{t["review"]}</span>')
        return " ".join(out)

    items = "".join(f"<li>{e(d['title'])} {tags(d)}</li>" for _, d in docs)

    def meta(d: dict[str, Any]) -> str:
        gaps = len(d.get("gaps") or [])
        return (f"<br><span class=\"meta\">{t['entries']}: {e(', '.join(d.get('inventory_ids') or []) or '—')}"
                f"{f' · {gaps} ' + t['gaps'] if gaps else ''}</span>")

    def toc_group(title: str, group: list[tuple[str, dict[str, Any]]]) -> str:
        if not group:
            return ""
        rows = "".join(f"<tr><td>{e(d['title'])} {tags(d)}{meta(d)}</td><td class=\"page\">{pages.get(s, '')}</td></tr>"
                       for s, d in group)
        return f"<h3>{e(title)}</h3><table class=\"toc-list\"><tbody>{rows}</tbody></table>"

    public = [x for x in docs if x[1].get("document_type") != "internal"]
    internal = [x for x in docs if x[1].get("document_type") == "internal"]
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t['kicker']} — {e(company)}</title>
</head><body>
<section class="cover">
<p class="kicker">{t['kicker']}</p>
<div class="cover-title">{e(company)}</div>
<table class="identity"><tbody>{ident}</tbody></table>
<h2>{t['included']} ({len(docs)})</h2>
<ol>{items}</ol>
<p class="disclaimer">{e(t['disclaimer'])}</p>
</section>
<section class="toc">
<h2>{t['toc']}</h2>
<p class="meta">{t['toc_note']}</p>
{toc_group(t['public'], public)}
{toc_group(t['internal_group'] + " (" + t['internal'] + ")", internal)}
</section>
</body></html>"""


def _render_front(profile, docs, pages, on, lang="ro") -> bytes:
    return HTML(string=front_html(profile, docs, pages, on, lang)).write_pdf(
        stylesheets=[CSS(filename=str(ASSETS_DIR / "document.css")), CSS(string=FRONT_CSS)])


def build_bundle(out: OutputDir, manifest: dict[str, Any], profile: dict[str, Any], on: date | None = None,
                 lang: str = "ro") -> dict:
    """legal/all-documents.pdf: cover + table of contents + every document's PDF, with bookmarks.
    ``lang="en"``: legal/all-documents-en.pdf, from ``i18n.bundle_view`` (English titles and PDFs)."""
    from pypdf import PdfReader, PdfWriter

    t = STRINGS[lang]
    on = on or date.today()
    docs = [(s, d) for s, d in bundle_order(manifest) if (out.root / d["pdf"]).exists()]
    counts = {s: len(PdfReader(out.root / d["pdf"]).pages) for s, d in docs}
    front, n_front = b"", 0
    for _ in range(3):  # the table of contents' own length shifts the page numbers it shows
        pages, page = {}, n_front + 1
        for s, _d in docs:
            pages[s] = page
            page += counts[s]
        front = _render_front(profile, docs, pages, on, lang)
        n = len(PdfReader(io.BytesIO(front)).pages)
        if n == n_front:
            break
        n_front = n
    writer = PdfWriter()
    writer.append(io.BytesIO(front), outline_item=t["toc"])
    for s, d in docs:
        label = f"{d['title']} ({t['internal']})" if d.get("document_type") == "internal" else d["title"]
        writer.append(str(out.root / d["pdf"]), outline_item=label)
    company = prof.get_field(profile, "company.legal_name") or ""
    writer.add_metadata({"/Title": f"{t['kicker']} — {company}".strip(" —"), "/Author": company})
    path = out.root / (i18n.BUNDLE if lang == "en" else BUNDLE)
    with path.open("wb") as f:
        writer.write(f)
    return {"pdf": str(path), "documents": [s for s, _ in docs], "pages": n_front + sum(counts.values()),
            "toc": pages}


def _stale(md: Path, pdf: Path) -> bool:
    return not pdf.exists() or pdf.stat().st_mtime < md.stat().st_mtime


def render_english(out: OutputDir, manifest: dict[str, Any], profile: dict[str, Any], company: str,
                   force: bool = False) -> dict[str, Any]:
    """The English versions recorded by translate.py check, and all-documents-en.pdf."""
    state = i18n.versions(out, manifest)
    if all(v["state"] == "none" for v in state.values()):
        (out.root / i18n.BUNDLE).unlink(missing_ok=True)
        return {}
    rendered, unchanged = [], []
    for slug, d in bundle_order(manifest):
        if state[slug]["state"] != "current":
            continue
        en = d[i18n.LANG]
        md, pdf = out.root / en["file"], out.root / en["pdf"]
        if force or _stale(md, pdf):
            label = i18n.INTERNAL_LABEL if d.get("document_type") == "internal" else None
            rendered.append({"document": slug, **render_file(md, pdf, company, label, lang=i18n.LANG)})
        else:
            unchanged.append(slug)
    result: dict[str, Any] = {"rendered": rendered, "unchanged": unchanged}
    skipped = {s: v["state"] for s, v in state.items() if v["state"] in ("stale", "missing")}
    if skipped:
        result["skipped"] = skipped
        result["note"] = ("English versions not rendered: the Romanian text changed since they were checked (stale) "
                          "or their Markdown is gone (missing). Run generate.py --lang en (or translate.py prepare) "
                          "to re-translate them.")
    view = i18n.bundle_view(out, manifest)
    if view:
        result["bundle"] = build_bundle(out, view, profile, lang=i18n.LANG)
    else:
        (out.root / i18n.BUNDLE).unlink(missing_ok=True)
    return result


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
    english = render_english(out, manifest, profile, company, args.force)
    if english:
        result["english"] = english
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
