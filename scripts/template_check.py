# /// script
# requires-python = ">=3.11"
# dependencies = ["jinja2>=3.1", "pyyaml>=6"]
# ///
"""Check templates against templates/CONVENTIONS.md: front matter, placeholders, Jinja, rendering, diacritics.

Usage:
    uv run scripts/template_check.py legal/.lexora/templates/gift-card-terms.md
    uv run scripts/template_check.py                 # every template in the project's cache
    uv run scripts/template_check.py --bundled       # every bundled template (templates/ro/)

Prints JSON: per template ``ok``, ``problems`` (each blocks use: generate.py refuses a cached template
with problems) and ``warnings`` (read them; they do not block). Placeholders are checked against
catalog/fields.yaml plus the project's ``legal/.lexora/templates/fields.yaml``, which is checked too.
Exit code 0 when every template is ok, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from lexlib import TEMPLATES_DIR
from lexlib import fields as reg
from lexlib import template_check as tc
from lexlib.catalog import load_entries
from lexlib.paths import OutputDir


def run(paths: list[Path], work_dir: Path, bundled: bool = False) -> dict:
    base = reg.load_registry()
    entries = load_entries()
    fields_file = reg.project_fields_path(work_dir)
    out: dict = {"templates": []}
    if fields_file.is_file():
        problems = tc.check_project_fields(fields_file, base)
        out["fields_file"] = {"path": str(fields_file), "ok": not problems, "problems": problems}
    if bundled:
        paths = [*paths, *sorted(p for p in TEMPLATES_DIR.iterdir() if p.suffix in (".md", ".j2"))]
    if not paths and not bundled:
        from lexlib import scope
        paths = scope.cached_templates(work_dir)
        if not paths:
            out["note"] = f"No templates in {work_dir / 'templates'}."
    project = reg.load_project_registry(work_dir, base)
    for p in paths:
        # a bundled template is checked against the catalog only; a cached one also sees the project's fields
        registry = base if p.resolve().parent == TEMPLATES_DIR.resolve() else project
        out["templates"].append(tc.check(p, registry, entries).as_dict())
    out["ok"] = all(t["ok"] for t in out["templates"]) and out.get("fields_file", {}).get("ok", True)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("paths", nargs="*", type=Path, help="template files (default: the project's template cache)")
    ap.add_argument("--bundled", action="store_true", help="also check every bundled template")
    ap.add_argument("--out", help="output folder whose .lexora/templates/ is the cache (default: ./legal)")
    args = ap.parse_args(argv)
    work = OutputDir.at(args.out).work
    if args.paths and not args.out:  # a cached template names its own project: <legal>/.lexora/templates/x.md
        first = args.paths[0]
        if tc.is_runtime_path(first):
            work = first.resolve().parent.parent
    missing = [str(p) for p in args.paths if not p.is_file()]
    if missing:
        print(f"No such file: {', '.join(missing)}", file=sys.stderr)
        return 1
    result = run(list(args.paths), work, args.bundled)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
