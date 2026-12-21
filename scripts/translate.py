# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""English versions of the generated documents: prepare the translation jobs, then check them.

Usage:
    uv run scripts/translate.py prepare [--only privacy-policy,cookie-policy] [--all] [--out legal]
    uv run scripts/translate.py check   [--only privacy-policy,cookie-policy] [--out legal]

English documents are translated by the agent from the generated Romanian Markdown, not rendered
from templates. ``prepare`` (also run by ``generate.py --lang en``) writes
legal/.lexora/translate.en.json and prints it: one job per document whose English version is
missing or out of date (``--all``: every document; ``--only``: those), each with the Romanian
source, the English target (legal/md/en/<slug>.md), the ``[DE COMPLETAT: …]`` markers to keep
verbatim, the legal acts cited with their English gloss, the headings to keep, and the notice that
the Romanian version prevails. The agent writes each target file.

``check`` validates every English file against its Romanian source (markers kept, Romanian act
names kept and glossed on first use, notice present, same headings and tables, no untranslated
Romanian left) and records each valid one under ``en`` in legal/.lexora/generated.json; render.py
then writes legal/<slug>.pdf and legal/all-documents-en.pdf. Exit code 1 if any job is missing or
invalid (its errors are printed; nothing is recorded for it).
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from typing import Any

from lexlib import i18n
from lexlib import profile as prof
from lexlib.paths import OutputDir

RULES = [
    "Translate the whole Romanian Markdown file (source) into English and write it to target. A faithful "
    "legal translation: same meaning, obligations, deadlines, amounts and conditions; formal register; "
    "address the reader as 'you'. Do not add, drop, summarise or 'improve' clauses.",
    "Keep every [DE COMPLETAT: …] marker exactly as written (listed in gaps), the same number of times. "
    "Never fill a gap, translate a marker or remove one — unknown values stay unknown.",
    "Right under the title (the '# …' line) put the notice, as its own paragraph, word for word.",
    "Romanian legal acts (citations with keep_romanian_name: true) keep their official Romanian name, "
    "followed on their first use by the English gloss in parentheses, e.g. 'Legea nr. 365/2002 (Law no. "
    "365/2002 on electronic commerce)'. Use the gloss given; write one when it is null. Later mentions: "
    "the Romanian name alone. EU acts are cited by their official English name ('Regulation (EU) 2016/679').",
    "Keep the structure: every heading at the same level (translated), every table with the same rows and "
    "columns, lists, numbering, bold, links (translate link text, keep URLs).",
    "Keep as they are: company name, addresses, identifiers (CUI, Reg. Com., EUID), e-mails, phone numbers, "
    "URLs, dates, amounts, and the acronyms ANPC, ANSPDCP, SAL (gloss them on first use, see terms).",
    "Use the terms glossary for recurring legal terms (operator → controller, persoană împuternicită → "
    "processor, …).",
]


def load_manifest(out: OutputDir) -> dict[str, Any]:
    path = out.work / "generated.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save_manifest(out: OutputDir, manifest: dict[str, Any]) -> None:
    (out.work / "generated.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")


def _taken(manifest: dict[str, Any]) -> set[str]:
    return {d["pdf"] for d in manifest.values() if d.get("pdf")} | {"all-documents.pdf", "compliance-report.pdf"}


def prepare(out: OutputDir, only: list[str] | None = None, everything: bool = False) -> dict[str, Any]:
    """Write legal/.lexora/translate.en.json with the jobs; returns it."""
    manifest = load_manifest(out)
    if not manifest:
        raise LookupError("No generated documents: run generate.py (Romanian) first.")
    unknown = [s for s in only or [] if s not in manifest]
    if unknown:
        raise LookupError(f"Not generated: {', '.join(unknown)}. Generated: {', '.join(manifest)}.")
    state = i18n.versions(out, manifest)
    glossary = i18n.load_glossary()
    taken = _taken(manifest)
    jobs, up_to_date = [], []
    for slug in only or list(manifest):
        if not (only or everything) and state[slug]["state"] == "current":
            up_to_date.append(slug)
            continue
        jobs.append({**i18n.job(out, slug, manifest[slug], taken, glossary), "reason": state[slug]["state"]})
    result = {
        "lang": i18n.LANG,
        "generated_on": date.today().isoformat(),
        "notice": i18n.NOTICE,
        "rules": RULES,
        "terms": glossary.get("terms") or {},
        "jobs": jobs,
        "up_to_date": up_to_date,
        "next": "Write each job's target file (paths are relative to the legal/ folder), then run "
                "translate.py check, then render.py.",
    }
    (out.work / i18n.JOBS_FILE).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def check(out: OutputDir, only: list[str] | None = None) -> dict[str, Any]:
    """Validate the English files; record the valid ones in generated.json."""
    manifest = load_manifest(out)
    jobs_path = out.work / i18n.JOBS_FILE
    jobs = {j["document"]: j for j in json.loads(jobs_path.read_text(encoding="utf-8"))["jobs"]} \
        if jobs_path.exists() else {}
    taken = _taken(manifest)
    targets: dict[str, dict[str, Any]] = {}
    for slug, d in manifest.items():
        if only and slug not in only:
            continue
        j = jobs.get(slug)
        if j is None and d.get(i18n.LANG):
            j = {"target": d[i18n.LANG]["file"], "pdf": d[i18n.LANG]["pdf"]}
        if j is None:
            stem = i18n.english_stem(slug, taken)
            if not (out.root / f"md/{i18n.LANG}/{stem}.md").exists():
                continue
            j = {"target": f"md/{i18n.LANG}/{stem}.md", "pdf": f"{stem}.pdf"}
        targets[slug] = j
    for slug in only or []:
        if slug not in manifest:
            raise LookupError(f"Not generated: {slug}.")
    keep = i18n.profile_values(prof.load(out.profile))
    valid, invalid, missing = {}, {}, []
    for slug, j in targets.items():
        d = manifest[slug]
        target = out.root / j["target"]
        if not target.exists():
            missing.append(slug)
            continue
        source = (out.root / d["file"]).read_text(encoding="utf-8")
        english = target.read_text(encoding="utf-8")
        errors = i18n.validate(english, source, keep)
        if errors:
            invalid[slug] = {"file": j["target"], "errors": errors}
            old = d.pop(i18n.LANG, None)
            if old:  # an English PDF that no longer matches a valid translation is not kept
                (out.root / old["pdf"]).unlink(missing_ok=True)
            continue
        title = (i18n.headings(english) or [(1, d["title"])])[0][1]
        d[i18n.LANG] = {"title": title, "file": j["target"], "pdf": j["pdf"],
                        "source_sha256": i18n.sha256(source), "checked_on": date.today().isoformat(),
                        "gaps": d.get("gaps") or []}
        valid[slug] = {"title": title, "file": j["target"], "pdf": j["pdf"]}
    save_manifest(out, manifest)
    result: dict[str, Any] = {"valid": valid, "invalid": invalid, "missing": missing}
    state = i18n.versions(out, manifest)
    result["stale"] = [s for s, v in state.items() if v["state"] == "stale"]
    if invalid or missing:
        result["next"] = ("Fix the files listed under invalid (or write the missing ones) and run "
                          "translate.py check again.")
    else:
        result["next"] = "Run render.py: it writes the English PDFs and all-documents-en.pdf."
    return result


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=["prepare", "check"])
    ap.add_argument("--only", help="comma-separated document slugs")
    ap.add_argument("--all", action="store_true", help="prepare: also documents whose English version is current")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    only = [s.strip() for s in args.only.split(",") if s.strip()] if args.only else None
    try:
        result = prepare(out, only, args.all) if args.command == "prepare" else check(out, only)
    except LookupError as e:
        print(str(e), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.command == "check" and (result["invalid"] or result["missing"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
