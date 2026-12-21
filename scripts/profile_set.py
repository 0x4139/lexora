# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Set fields in legal/profile.yaml from the operator's answers (provenance: user-provided).

Usage:
    uv run scripts/profile_set.py contact.email=office@firma.ro contact.phone="0722 000 000" [--out legal]
    uv run scripts/profile_set.py business.b2c=true returns.period_days=30
    uv run scripts/profile_set.py 'processors[].transfer_mechanism=Clauze contractuale standard'
    uv run scripts/profile_set.py 'processors[Stripe].country=IE' 'processors[0].purpose=plăți online'

``list[].field=value`` sets the field on every item that lacks it; ``list[Name].field`` targets
the item whose ``name`` is Name; ``list[3].field`` targets an item by index. Items written this
way get ``provenance: user-provided`` for that field.

Values are parsed as YAML scalars, so true/false and numbers keep their type.
Use --provenance assumption for values the agent inferred rather than heard.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

import yaml

from lexlib import profile as prof
from lexlib.paths import OutputDir


ITEM_RE = re.compile(r"^(?P<list>[\w.]+)\[(?P<sel>[^\]]*)\]\.(?P<field>[\w.]+)$")


def set_item_field(profile: dict, list_path: str, selector: str, field: str, value) -> int:
    """Set ``field`` on matching items of the list at ``list_path``; returns how many changed."""
    items = prof.get_field(profile, list_path)
    if not isinstance(items, list):
        raise SystemExit(f"{list_path} is not a list in profile.yaml")
    if selector == "":
        targets = [it for it in items if isinstance(it, dict) and field not in it]
    elif selector.isdigit():
        targets = [items[int(selector)]] if int(selector) < len(items) else []
    else:
        targets = [it for it in items if isinstance(it, dict) and str(it.get("name", "")).lower() == selector.lower()]
    if not targets:
        raise SystemExit(f"No item in {list_path} matches [{selector}]")
    for it in targets:
        it[field] = value
        it.setdefault("field_provenance", {})[field] = "user-provided"
    return len(targets)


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
        key = key.strip()
        value = yaml.safe_load(raw) if raw.strip() else None
        m = ITEM_RE.match(key)
        if m:
            n = set_item_field(profile, m["list"], m["sel"], m["field"], value)
            changed[key] = {"value": value, "items": n}
            continue
        prof.set_field(profile, key, value, args.provenance)
        changed[key] = value
    prof.save(out.profile, profile)
    print(json.dumps({"written_to": str(out.profile), "set": changed}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
