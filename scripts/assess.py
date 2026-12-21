# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6", "jinja2>=3.1"]
# ///
"""Assess all 222 catalog entries against the signals and legal/profile.yaml.

Usage:
    uv run scripts/assess.py [--out legal]
    uv run scripts/assess.py --escalate 040=NEEDS_LEGAL_REVIEW:"Large-scale health data" [--escalate ...]
    uv run scripts/assess.py --clear-escalation 040

Writes legal/.lexora/assessment.json: one status per entry (REQUIRED, CONDITIONAL, NOT_APPLICABLE,
NEEDS_VERIFICATION, ALREADY_EXISTS, NEEDS_LEGAL_REVIEW) with reason, evidence, provenance and
legal basis. Escalations are stored in legal/profile.yaml (assessment.escalations.<id>) so they
survive re-runs; they may only raise an entry to NEEDS_LEGAL_REVIEW or NEEDS_VERIFICATION and
always need a reason.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

from lexlib import catalog
from lexlib import profile as prof
from lexlib.assessment import ESCALATION_STATUSES, ESCALATIONS_FIELD, Assessor, load_signal_docs
from lexlib.paths import OutputDir

ESCALATE_RE = re.compile(r"^\s*(\d{1,3})\s*=\s*([A-Z_]+)\s*:\s*(.+)$", re.S)


def parse_escalation(raw: str, ids: set[str]) -> tuple[str, str, str]:
    m = ESCALATE_RE.match(raw)
    if not m:
        raise ValueError(f'Expected ID=STATUS:"reason", got: {raw}')
    eid, status, reason = m.group(1).zfill(3), m.group(2), m.group(3).strip()
    if status not in ESCALATION_STATUSES:
        raise ValueError(f"Escalation status must be one of {', '.join(ESCALATION_STATUSES)}, got {status}")
    if eid not in ids:
        raise ValueError(f"No catalog entry {eid}")
    if not reason:
        raise ValueError(f"Escalation of {eid} needs a reason")
    return eid, status, reason


def assess(out: OutputDir) -> dict:
    entries = catalog.load_entries()
    result = Assessor(entries, catalog.load_rules(), prof.load(out.profile), load_signal_docs(out.work)).run()
    result["inputs"]["profile"] = str(out.profile) if out.profile.exists() else None
    (out.work / "assessment.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--escalate", action="append", default=[], metavar='ID=STATUS:"reason"',
                    help="record an escalation to NEEDS_LEGAL_REVIEW or NEEDS_VERIFICATION (repeatable)")
    ap.add_argument("--clear-escalation", action="append", default=[], metavar="ID")
    ap.add_argument("--provenance", default="assumption", choices=["assumption", "user-provided"],
                    help="provenance of escalations: the agent's judgement (default) or the user's")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()

    if args.escalate or args.clear_escalation:
        ids = {e["id"] for e in catalog.load_entries()}
        profile = prof.load(out.profile)
        try:
            for raw in args.escalate:
                eid, status, reason = parse_escalation(raw, ids)
                prof.set_field(profile, f"{ESCALATIONS_FIELD}.{eid}", {"status": status, "reason": reason},
                               args.provenance)
        except ValueError as e:
            print(str(e), file=sys.stderr)
            return 1
        for raw in args.clear_escalation:
            eid = raw.strip().zfill(3)
            (prof.get_field(profile, ESCALATIONS_FIELD) or {}).pop(eid, None)
            profile.get(prof.PROVENANCE_KEY, {}).pop(f"{ESCALATIONS_FIELD}.{eid}", None)
        prof.save(out.profile, profile)

    result = assess(out)
    by_status = {s: [f"{r['id']} {r['name']}" for r in result["entries"] if r["status"] == s]
                 for s in ("REQUIRED", "NEEDS_LEGAL_REVIEW", "ALREADY_EXISTS")}
    print(json.dumps({
        "written_to": str(out.work / "assessment.json"),
        "summary": result["summary"],
        **{s.lower(): v for s, v in by_status.items()},
        "needs_verification_fields": result["missing_fields"],
        "escalations": {r["id"]: r["escalation"] for r in result["entries"] if r["escalation"]},
        "unmapped_legal_pages": result["unmapped_legal_pages"],
        "warnings": result["warnings"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
