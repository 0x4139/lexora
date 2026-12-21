# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.5", "weasyprint>=62", "pyyaml>=6", "jinja2>=3.1"]
# ///
"""Render the compliance report: legal/compliance-report.pdf from legal/.lexora/assessment.json.

Usage:
    uv run scripts/report.py [--out legal]

The "Website checks" section lists the crawl's checks (legal/.lexora/checks.json, written by
crawl.py) grouped by result, with evidence, legal basis, screenshots and the crawl metadata.

Lists all catalog entries grouped by status, each with reason, evidence, provenance and legal
basis, then every unresolved [DE COMPLETAT] value per generated document (legal/.lexora/generated.json)
and the in-scope documents not generated (no template yet, or awaiting answers). The Markdown source
is kept at legal/.lexora/compliance-report.md. Then, under each generated document, the points its
template's sources file flags for legal review (templates/sources/<slug>.md, lexlib/sources.py).
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from weasyprint import CSS, HTML

import render
from lexlib import ASSETS_DIR
from lexlib import fields as reg
from lexlib import i18n
from lexlib import profile as prof
from lexlib import scope
from lexlib import sources as src
from lexlib.assessment import STATUSES, load_signal_docs
from lexlib.paths import OutputDir
from lexlib.templating import find_gaps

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
h3.ck { padding: 1.2mm 2.5mm; border-radius: 1mm; color: #fff; text-transform: uppercase; }
h3.ck.fail { background: #9f1239; } h3.ck.inconclusive { background: #a16207; }
h3.ck.pass { background: #166534; } h3.ck.not_applicable { background: #6b7280; }
div.check { font-size: 8.5pt; border-left: 1mm solid #e5e7eb; padding: 0 0 0 3mm; margin: 0 0 4mm 0; }
div.check p { margin: 0.8mm 0; } p.ck-basis { color: #4b5563; }
ul.ck-ev { font-size: 7.5pt; margin: 1mm 0; padding-left: 4mm; overflow-wrap: anywhere; }
p.ck-shot img { width: 110mm; border: 0.4pt solid #9ca3af; } p.ck-shot span { font-size: 7pt; color: #6b7280; }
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


CHECK_ORDER = ("fail", "inconclusive", "pass", "not_applicable")
CHECK_MEANING = {
    "fail": "The site does not meet the requirement, on the evidence below.",
    "inconclusive": "Could not be decided automatically: check by hand (never counted as a pass).",
    "pass": "Requirement met on the crawled pages.",
    "not_applicable": "Does not apply to this site, on the evidence below.",
}
MAX_CHECK_EVIDENCE = 8


def _short(value: Any, limit: int = 140) -> str:
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return text if len(text) <= limit else text[: limit - 1] + "…"


def format_check_evidence(ev: dict[str, Any]) -> str:
    detail = {k: v for k, v in (ev.get("detail") or {}).items() if v not in (None, "", [], {}) and k != "path"}
    parts = "; ".join(f"{k}: {_short(v)}" for k, v in list(detail.items())[:8])
    return f"{ev.get('type')} · {ev.get('location')}" + (f" — {parts}" if parts else "")


def _crawl_meta(out: OutputDir) -> dict[str, Any]:
    path = out.signals("web")
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("web_meta") or {}
    except (OSError, json.JSONDecodeError):
        return {}


def website_checks_section(out: OutputDir) -> str:
    """Website compliance checks CK-01..CK-23 (legal/.lexora/checks.json), grouped by result, with evidence,
    legal basis and a screenshot per failing / inconclusive check, plus the crawl metadata."""
    path = out.work / "checks.json"
    md = ["## Website checks", ""]
    if not path.exists():
        return "\n".join(md + ['<div class="hook">No website crawl in this run: run <code>crawl.py</code> with the '
                                "site's URL to get the website checks CK-01 to CK-23.</div>", ""])
    doc = json.loads(path.read_text(encoding="utf-8"))
    checks = doc.get("checks") or []
    meta = _crawl_meta(out)
    generated = doc.get("generated_at", "")
    try:
        generated = datetime.fromisoformat(generated).strftime("%d.%m.%Y %H:%M UTC")
    except ValueError:
        pass
    trackers = sorted({h.get("vendor") or h["host"] for p in meta.get("pages") or []
                       for h in p.get("third_party_requests") or [] if h.get("category") in ("analytics", "advertising")})
    consent = meta.get("consent") or {}
    rows = [("Site", doc.get("target")), ("Checked", generated),
            ("Browser", " ".join(x for x in (doc.get("browser"), meta.get("browser_version")) if x)),
            ("Exit IP country", meta.get("exit_ip_country") or "unknown"),
            ("Pages crawled", meta.get("pages_crawled")),
            ("Consent manager", (consent.get("manager") or {}).get("label") if consent.get("passes_run") else
             "none detected (reject / accept passes skipped)" if meta else None),
            ("Trackers before consent", ", ".join(trackers) if meta else None)]
    md += ["Behaviour of the live site, checked by a read-only crawl (no form is submitted, nothing is bought). "
           "A failed check is a finding of its own: it does not change the status of any document above.", "",
           "| | |", "|---|---|"] + [f"| {k} | {_cell(v)} |" for k, v in rows if v not in (None, "")]
    counts = {r: [c for c in checks if c["result"] == r] for r in CHECK_ORDER}
    md += ["", "| Result | Count | Checks | Meaning |", "|---|---|---|---|"]
    md += [f"| {r} | {len(cs)} | {', '.join(c['id'] for c in cs) or '—'} | {CHECK_MEANING[r]} |" for r, cs in counts.items()]
    if doc.get("not_run"):
        md += ["", f"Not run: {', '.join(doc['not_run'])}."]
    for r in CHECK_ORDER:
        if not counts[r]:
            continue
        md += ["", f'<h3 class="ck {r}">{r.replace("_", " ")} — {len(counts[r])}</h3>', ""]
        for c in counts[r]:
            evidence = [e for e in c.get("evidence") or [] if e.get("type") != "screenshot"]
            shots = [e for e in c.get("evidence") or [] if e.get("type") == "screenshot" and (e.get("detail") or {}).get("path")]
            items = "".join(f"<li>{_e(format_check_evidence(e))}</li>" for e in evidence[:MAX_CHECK_EVIDENCE])
            if len(evidence) > MAX_CHECK_EVIDENCE:
                items += f"<li>… {len(evidence) - MAX_CHECK_EVIDENCE} more in legal/.lexora/checks.json</li>"
            block = [f'<div class="check"><p class="ck-head"><strong>{_e(c["id"])} · {_e(c["title"])}</strong></p>',
                     f"<p>{_e(c['summary'])}</p>",
                     f'<p class="ck-basis">Legal basis: {_e("; ".join(c.get("legal_basis") or []))} · inventory '
                     f'{_e(", ".join(c.get("inventory_ids") or []))}</p>']
            if items:
                block.append(f'<ul class="ck-ev">{items}</ul>')
            if r in ("fail", "inconclusive") and shots:
                shot = out.root / shots[0]["detail"]["path"]
                if shot.exists():
                    block.append(f'<p class="ck-shot"><img src="{shot.resolve().as_uri()}" alt="screenshot"><br>'
                                 f'<span>{_e(shots[0]["detail"].get("shows") or "screenshot")}: '
                                 f'{_e(shots[0]["location"])} ({_e(shots[0]["detail"]["path"])})</span></p>')
            md += ["".join(block) + "</div>", ""]
    return "\n".join(md) + "\n"


def _gap_field(name: str, registry: reg.Registry) -> tuple[str | None, dict[str, Any]]:
    """The registry field a gap marker names: ``contact.email``, or the first word of a template's
    literal marker such as ``security.scope - aplicații, API-uri …``."""
    found: tuple[str | None, dict[str, Any]] = (None, {})
    for candidate in (name, name.split(" ", 1)[0]):
        entry = registry.entry(candidate)
        if entry is not None:
            found = (candidate, entry)
            break
    if found[0] and "[]" in found[0] and not found[1].get("question"):  # an unknown list's item: ask for the list
        base = found[0].split("[]", 1)[0]
        return base, registry.entry(base) or {}
    return found


def runtime_templates_section(out: OutputDir) -> str:
    """Documents generated from run-time templates (legal/.lexora/templates/): always NEEDS_LEGAL_REVIEW."""
    manifest_path = out.work / "generated.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    runtime = [(slug, d) for slug, d in manifest.items() if d.get("runtime_template")]
    if not runtime:
        return ""
    md = ["## Documents from run-time templates — NEEDS_LEGAL_REVIEW", "",
          f"{len(runtime)} document(s) were generated from templates that are not bundled with Lexora: the agent "
          "found them on the web and adapted them at run time (cached in `legal/.lexora/templates/`, reused on "
          "later runs). Each is flagged **NEEDS_LEGAL_REVIEW** for every entry it covers: have a qualified lawyer "
          "check the text against its sources before publishing or using it.", "",
          "| Document | Covers | Template | Sources | Last legal check |", "|---|---|---|---|---|"]
    for slug, d in runtime:
        sources = "<br>".join(_e(s) for s in d.get("sources") or []) or "—"
        template = Path(d.get("template", ""))
        if template.is_relative_to(out.root.parent):
            template = template.relative_to(out.root.parent)
        md.append(f"| {_cell(d['title'])} | {_cell(', '.join(d.get('inventory_ids') or []))} | "
                  f"{_cell(template)} | {sources} | {_cell(d.get('last_legal_check') or '—')} |")
    return "\n".join(md) + "\n"


def gaps_section(out: OutputDir) -> str:
    """Every unresolved [DE COMPLETAT] placeholder, by generated document (legal/.lexora/generated.json),
    with the question that resolves it (catalog/fields.yaml); then what was not generated and why."""
    md = ["## Values to complete in the documents", ""]
    manifest_path = out.work / "generated.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    if not manifest:
        md += ["No documents have been generated yet (run `generate.py`, then `render.py`).", ""]
    else:
        registry = reg.load_project_registry(out.work)
        per_doc = []
        for slug, d in render.bundle_order(manifest):
            path = out.root / d["file"]
            gaps = find_gaps(path.read_text(encoding="utf-8")) if path.exists() else list(d.get("gaps") or [])
            for c in d.get("companions") or []:  # e.g. security.txt, generated with its document
                cpath = out.root / c["file"]
                cgaps = find_gaps(cpath.read_text(encoding="utf-8")) if cpath.exists() else list(c.get("gaps") or [])
                gaps += [(g, c["file"]) for g in cgaps]
            per_doc.append((slug, d, gaps))
        total = sum(len(g) for _, _, g in per_doc)
        md += [f"{total} unresolved `[DE COMPLETAT]` values in {sum(1 for *_, g in per_doc if g)} of the "
               f"{len(per_doc)} generated documents. Answer them (`intake.py`, `profile_set.py`), then re-run "
               "`generate.py` and `render.py`. Fields marked *per contract* are filled in each signed copy.", "",
               "| Document | File | Covers | Values to complete | Flags |", "|---|---|---|---|---|"]
        for slug, d, gaps in per_doc:
            flags = []
            if d.get("document_type") == "internal":
                flags.append("internal")
            if d.get("needs_legal_review"):
                flags.append("legal review: " + ", ".join(d["needs_legal_review"]))
            if d.get("runtime_template"):
                flags.append("run-time template")
            if d.get("waiting"):
                flags.append("awaiting answers: " + ", ".join(d["waiting"]))
            md.append(f"| {_cell(d['title'])} | {_cell(d.get('pdf') or d['file'])} | "
                      f"{_cell(', '.join(d.get('inventory_ids') or []))} | {len(gaps)} | {_cell('; '.join(flags)) or '—'} |")
        for slug, d, gaps in per_doc:
            if not gaps:
                continue
            md += ["", f"### {_e(d['title'])}", "", "| Placeholder | What to provide |", "|---|---|"]
            for g in gaps:
                g, where = g if isinstance(g, tuple) else (g, None)
                field_name, entry = _gap_field(g, registry)
                what = entry.get("question") or ("Described in the placeholder itself." if field_name is None else "—")
                if entry.get("source") == "per_contract":
                    what += " *(per contract)*"
                if where:
                    what += f" *(in {where})*"
                md.append(f"| `{_cell(g)}` | {_cell(what)} |")
    assessment = scope.load_assessment(out.work)
    if assessment is not None:
        sel = scope.select(assessment, scope.template_index(out.work), out.work)
        if sel.no_template:
            md += ["", "### Applicable documents without a template yet", "",
                   "In scope and applicable, but no template is bundled or cached in `legal/.lexora/templates/`.", "",
                   "| ID | Document | Entries | Status |", "|---|---|---|---|"]
            md += [f"| {x['id']} | {_cell(x['name'])} | {', '.join(x['inventory_ids'])} | "
                   f"{', '.join(sorted(set(x['statuses'].values())))} |" for x in sel.no_template]
        if sel.waiting:
            md += ["", "### Not generated until verified", "",
                   "NEEDS_VERIFICATION entries in the generation scope: answer the open questions and re-run "
                   "`assess.py` and `generate.py`.", "", "| ID | Document | Template | Open questions |", "|---|---|---|---|"]
            md += [f"| {w['id']} | {_cell(w['name'])} | {w['template'] or 'none yet'} | "
                   f"{_cell(', '.join(w['missing_fields'])) or '—'} |" for w in sel.waiting]
    return "\n".join(md) + "\n"


def legal_review_section(out: OutputDir) -> str:
    """The open legal points recorded in each generated template's sources file, by document."""
    md = ["## Points for legal review, by document", ""]
    manifest_path = out.work / "generated.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    if not manifest:
        return "\n".join(md + ["No documents have been generated yet.", ""])
    md += ["The research behind each template recorded points a lawyer must check before the document is used "
           "(uncertain interpretations, unverified sources, pending legislation, choices made for the client). "
           "They apply to every document generated from the template, whatever the answers.", ""]
    for slug, d in render.bundle_order(manifest):
        path, points = src.review_points_for(slug, d.get("template"))
        md += [f"### {_e(d['title'])}", ""]
        if d.get("needs_legal_review"):
            md += [f"Flagged NEEDS_LEGAL_REVIEW in the assessment: {', '.join(d['needs_legal_review'])}.", ""]
        if not points:
            md += ["No open points are recorded for this template." if path else
                   "No sources file was found for this template: have its legal basis checked.", ""]
            continue
        md += [f"{len(points)} points, from `{path.parent.name}/{path.name}`:", ""]
        md += [f"- {p}" for p in points] + [""]
    return "\n".join(md)


def english_section(out: OutputDir) -> str:
    """The English versions (translate.py, issue #13): which documents have one, and whether it is
    current. Empty when no English version was ever made."""
    manifest_path = out.work / "generated.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    state = i18n.versions(out, manifest)
    if all(v["state"] == "none" for v in state.values()):
        return ""
    meaning = {"current": "current", "stale": "out of date — the Romanian text changed; re-translate",
               "missing": "Markdown missing — re-translate", "none": "none"}
    rows = [f"| {_cell(d['title'])} | {_cell((state[s]['entry'] or {}).get('title', '—'))} | "
            f"{_cell((state[s]['entry'] or {}).get('pdf', '—'))} | {meaning[state[s]['state']]} |"
            for s, d in render.bundle_order(manifest)]
    current = sum(1 for v in state.values() if v["state"] == "current")
    return "\n".join([
        "## English versions", "",
        f"{current} of the {len(manifest)} generated documents have a current English translation "
        f"(PDFs next to the Romanian ones, bundled in `{i18n.BUNDLE}`). Each states that the Romanian version "
        "prevails; `[DE COMPLETAT]` values are the same as in the Romanian document.", "",
        "| Document | English title | English PDF | Status |", "|---|---|---|---|", *rows]) + "\n"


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
    manifest_path = out.work / "generated.json"
    manifest_docs = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    runtime = [d["title"] for d in manifest_docs.values() if d.get("runtime_template")]
    if runtime:
        notes.append(f"NEEDS_LEGAL_REVIEW: {len(runtime)} document(s) generated from run-time templates (found on the "
                     f"web, not bundled): {', '.join(runtime)}. See \"Documents from run-time templates\".")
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
    md += ["", website_checks_section(out), "", runtime_templates_section(out), gaps_section(out), "",
           legal_review_section(out)]
    english = english_section(out)
    if english:
        md += ["", english]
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
