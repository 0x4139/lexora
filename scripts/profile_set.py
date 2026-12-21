# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Set fields in legal/profile.yaml from the operator's answers (provenance: user-provided).

Usage:
    uv run scripts/profile_set.py contact.email=office@firma.ro contact.phone="0722 000 000" [--out legal]
    uv run scripts/profile_set.py business.b2c=true returns.period_days=30

Values are parsed as YAML scalars, so true/false and numbers keep their type.
Use --provenance assumption for values the agent inferred rather than heard.
"""

from __future__ import annotations

import argparse
import json
import sys

import yaml

from lexlib import profile as prof
from lexlib.paths import OutputDir


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("assignments", nargs="+", metavar="field=value")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--provenance", default="user-provided", choices=["user-provided", "assumption"])
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    profile = prof.load(out.profile)
    changed = {}
    for a in args.assignments:
        if "=" not in a:
            print(f"Expected field=value, got: {a}", file=sys.stderr)
            return 1
        key, raw = a.split("=", 1)
        value = yaml.safe_load(raw) if raw.strip() else None
        prof.set_field(profile, key.strip(), value, args.provenance)
        changed[key.strip()] = value
    prof.save(out.profile, profile)
    print(json.dumps({"written_to": str(out.profile), "set": changed}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
