# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.5", "weasyprint>=62", "pyyaml>=6"]
# ///
"""Render the compliance report: legal/compliance-report.pdf from legal/.lexora/assessment.json.

Usage:
    uv run scripts/report.py [--out legal]

Lists all catalog entries grouped by status, each with reason, evidence, provenance and legal
basis. The Markdown source is kept at legal/.lexora/compliance-report.md.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from datetime import datetime
from typing import Any

from weasyprint import CSS, HTML

import render
from lexlib import ASSETS_DIR
from lexlib import profile as prof
from lexlib.assessment import STATUSES, load_signal_docs
from lexlib.paths import OutputDir

TITLE = "Compliance report"
STATUS_ORDER = ("NEEDS_LEGAL_REVIEW", "REQUIRED", "ALREADY_EXISTS", "CONDITIONAL", "NEEDS_VERIFICATION", "NOT_APPLICABLE")
assert set(STATUS_ORDER) == set(STATUSES)
STATUS_MEANING = {
    "REQUIRED": "Legally required for the assessed business.",
    "CONDITIONAL": "Applies, but is mandatory only under further conditions, or is recommended practice.",
    "NOT_APPLICABLE": "Not applicable to the business, on the evidence below.",
    "NEEDS_VERIFICATION": "More information is needed: answer the open questions and re-run the assessment.",
    "ALREADY_EXISTS": "An existing page was found on the website (its text is not audited in this version).",
    "NEEDS_LEGAL_REVIEW": "Legal interpretation requires review by a qualified lawyer.",
}
REPORT_CSS = """
@page { size: A4 landscape; margin: 16mm 14mm 16mm 14mm;
  @bottom-right { content: "Page " counter(page) " of " counter(pages); } }
table.entries { font-size: 7.5pt; table-layout: fixed; }
table.entries td, table.entries th { padding: 1.2mm 1.6mm; }
table.entries td { text-align: left; hyphens: manual; overflow-wrap: anywhere; }
table.entries col.id { width: 5%; } table.entries col.doc { width: 15%; } table.entries col.reason { width: 35%; }
table.entries col.ev { width: 21%; } table.entries col.prov { width: 8%; } table.entries col.basis { width: 16%; }
table.entries .meta { color: #6b7280; display: block; margin-top: 0.8mm; }
h3.status { padding: 1.2mm 2.5mm; border-radius: 1mm; color: #fff; background: #13245A; }
h3.NEEDS_LEGAL_REVIEW { background: #9f1239; } h3.REQUIRED { background: #13245A; }
h3.ALREADY_EXISTS { background: #166534; } h3.CONDITIONAL { background: #1d4ed8; }
h3.NEEDS_VERIFICATION { background: #a16207; } h3.NOT_APPLICABLE { background: #6b7280; }
.hook { border: 0.5pt dashed #9ca3af; padding: 2mm 3mm; color: #4b5563; }
"""


def _e(s: Any) -> str:
    return html.escape(str(s), quote=False)


def _cell(s: str) -> str:
    """A Markdown table cell."""
    return str(s).replace("|", "\\|").replace("\n", " ")


def format_evidence(ev: dict[str, Any]) -> str:
    locs = ", ".join(l for l in ev.get("locations") or [] if l)
    kind, ref = ev.get("type"), ev.get("ref")
    if kind == "profile":
        text = f"profile: {ref} = {ev.get('value')} ({ev.get('source')})"
    elif kind == "signal":
        text = f"signal {ref} ({ev.get('source')}): {locs}"
    elif kind == "absence":
        text = f"not detected ({ev.get('source')} scan): {ref}"
    elif kind == "unanswered":
        text = f"not answered: {ref}"
    elif kind == "legal_page":
        text = f"page {ref}: {locs}"
    elif kind == "escalation":
        text = f"escalation ({ev.get('source')}): {ev.get('value')}"
    elif kind == "scan":
        text = f"{ev.get('source')} scan of {locs}"
    else:
        text = f"{kind} {ref} {locs}".strip()
    return text


def entries_table(entries: list[dict[str, Any]]) -> str:
    rows = []
    for r in entries:
        meta = [r.get("category") or "", r.get("document_type") or ""]
        if r.get("template"):
            meta.append(f"template: {r['template']}")
        if r.get("consolidated_into"):
            meta.append(f"in document of {r['consolidated_into']}")
        evidence = "<br>".join(_e(format_evidence(ev)) for ev in r.get("evidence", [])) or "—"
        rows.append(
            f"<tr><td>{_e(r['id'])}</td><td><strong>{_e(r['name'])}</strong>"
            f"<span class=\"meta\">{_e(' · '.join(m for m in meta if m))}</span></td>"
            f"<td>{_e(r['reason'])}</td><td>{evidence}</td><td>{_e(r['provenance'])}</td>"
            f"<td>{'<br>'.join(_e(b) for b in r.get('legal_basis', [])) or '—'}</td></tr>")
    return ("<table class=\"entries\"><colgroup><col class=\"id\"><col class=\"doc\"><col class=\"reason\">"
            "<col class=\"ev\"><col class=\"prov\"><col class=\"basis\"></colgroup>"
            "<thead><tr><th>ID</th><th>Document</th><th>Reason</th><th>Evidence</th><th>Provenance</th>"
            "<th>Legal basis</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>")


def website_checks_section(out: OutputDir) -> str:
    """HOOK (issue #8): website compliance checks CK-01..CK-23 and crawl metadata go here."""
    return ("## Website checks\n\n<div class=\"hook\">Website compliance checks (CK-01 to CK-23) were not run: "
            "they are not available in this version.</div>\n")


def gaps_section(out: OutputDir) -> str:
    """HOOK (issue #10): every unresolved [DE COMPLETAT] placeholder, by generated document, goes here."""
    return ("## Values to complete in the documents\n\n<div class=\"hook\">The list of unresolved "
            "[DE COMPLETAT] placeholders per generated document is not included in this version.</div>\n")


def build_markdown(assessment: dict[str, Any], profile: dict[str, Any], out: OutputDir) -> str:
    company = profile.get("company") or {}
    sources = assessment.get("inputs", {}).get("signals", [])
    src_text = "; ".join(f"{s['source']} scan of {s.get('target')} ({s['count']} signals)" for s in sources) or "none"
    generated = assessment.get("generated_at", "")
    try:
        generated = datetime.fromisoformat(generated).strftime("%d.%m.%Y %H:%M UTC")
    except ValueError:
        pass
    total = len(assessment["entries"])
    md = [f"# {TITLE}", "", "| | |", "|---|---|",
          f"| Company | {_cell(company.get('legal_name', '—'))} |",
          f"| CUI / Reg. Com. | {_cell(company.get('cui', '—'))} / {_cell(company.get('reg_com', '—'))} |",
          f"| Website | {_cell(prof.get_field(profile, 'site.url') or '—')} |",
          f"| Evidence sources | {_cell(src_text)} |",
          f"| Assessed | {_cell(generated)} |", "",
          f"Each of the {total} document types in the Romania / EU inventory has exactly one status, with the "
          "reason, the evidence behind it, its provenance and the legal basis. Provenance: **observed** "
          "(found by the code scan, website crawl or ANAF), **user-provided** (answered by you), "
          "**assumption** (inferred, e.g. something was not detected). Whether the *text* of existing "
          "documents complies is not assessed in this version.", "",
          "> This report and the generated documents are drafts for review by a qualified lawyer, not legal advice.",
          "", "## Summary", "", "| Status | Entries | Meaning |", "|---|---|---|"]
    md += [f"| {s} | {assessment['summary'].get(s, 0)} | {STATUS_MEANING[s]} |" for s in STATUS_ORDER]

    md += ["", "## Detected signals", ""]
    sig_rows = _signal_rows(out)
    md += (["| Signal | Source | Evidence |", "|---|---|---|"] + sig_rows) if sig_rows else ["No signals were detected."]

    missing = assessment.get("missing_fields") or {}
    if missing:
        md += ["", "## Open questions", "",
               "Answering these (with `profile_set.py`) resolves the NEEDS_VERIFICATION entries.", "",
               "| Profile field | Entries |", "|---|---|"]
        md += [f"| {_cell(f)} | {', '.join(ids)} |" for f, ids in missing.items()]
    notes = list(assessment.get("warnings") or [])
    if assessment.get("unmapped_legal_pages"):
        notes.append("Existing pages not matched to an inventory entry: " + ", ".join(assessment["unmapped_legal_pages"]))
    if notes:
        md += ["", "## Notes", ""] + [f"- {_cell(n)}" for n in notes]

    md += ["", "## Assessment by status", ""]
    for status in STATUS_ORDER:
        group = [r for r in assessment["entries"] if r["status"] == status]
        if not group:
            continue
        md += [f'<h3 class="status {status}">{status} — {len(group)}</h3>', "",
               STATUS_MEANING[status], "", entries_table(group), ""]
    md += ["", website_checks_section(out), "", gaps_section(out)]
    return "\n".join(md) + "\n"


def _signal_rows(out: OutputDir) -> list[str]:
    rows = []
    for doc in load_signal_docs(out.work):
        for s in doc["signals"]:
            locs = ", ".join(e.get("location", "") for e in s.get("evidence", [])[:4])
            rows.append(f"| {_cell(s['key'])} | {_cell(doc['source'])} | {_cell(locs)} |")
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", help="output folder (default: ./legal)")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    path = out.work / "assessment.json"
    if not path.exists():
        print("No assessment: run assess.py first.", file=sys.stderr)
        return 1
    assessment = json.loads(path.read_text(encoding="utf-8"))
    profile = prof.load(out.profile)
    md_text = build_markdown(assessment, profile, out)
    md_path = out.work / "compliance-report.md"
    md_path.write_text(md_text, encoding="utf-8")
    pdf_path = out.root / "compliance-report.pdf"
    company = prof.get_field(profile, "company.legal_name", "") or ""
    HTML(string=render.to_html(md_text, TITLE, company), base_url=str(out.root)).write_pdf(
        pdf_path, stylesheets=[CSS(filename=str(ASSETS_DIR / "document.css")), CSS(string=REPORT_CSS)])
    print(json.dumps({"pdf": str(pdf_path), "markdown": str(md_path), "summary": assessment["summary"]},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
