# /// script
# requires-python = ">=3.11"
# dependencies = ["jinja2>=3.1", "pyyaml>=6"]
# ///
"""Generate legal documents (Markdown) from the bundled templates and legal/profile.yaml.

Usage:
    uv run scripts/generate.py [--only legal-notice,privacy-policy] [--out legal] [--lang ro]

Unknown values are never invented: they render as ``[DE COMPLETAT: <field>]`` and are
listed per document in legal/.lexora/generated.json for the compliance report.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any

from lexlib import TEMPLATES_DIR
from lexlib import profile as prof
from lexlib import signals as sig
from lexlib.paths import OutputDir
from lexlib.templating import Renderer, read_template
from lexlib.text import slugify

DEFAULT_DOCS = ["legal-notice"]  # until the assessment (#3) decides what applies


def build_context(profile: dict[str, Any], signals: list[dict[str, Any]]) -> dict[str, Any]:
    ctx = {k: v for k, v in profile.items() if not k.startswith("_")}
    ctx["signals"] = {**sig.category_flags(signals), **(profile.get("signals") or {})}
    doc = dict(profile.get("doc") or {})
    doc.setdefault("effective_date", date.today().strftime("%d.%m.%Y"))
    doc.setdefault("version", "1.0")
    ctx["doc"] = doc
    return ctx


def select(out: OutputDir, only: list[str] | None) -> list[str]:
    if only:
        return only
    assessment = out.work / "assessment.json"
    if assessment.exists():
        return json.loads(assessment.read_text(encoding="utf-8")).get("generate", DEFAULT_DOCS)
    return DEFAULT_DOCS


def template_path(slug: str, out: OutputDir) -> Path:
    for base in (out.work / "templates", TEMPLATES_DIR):  # project cache overrides bundled
        p = base / f"{slug}.md"
        if p.exists():
            return p
    raise FileNotFoundError(f"No template for '{slug}' in {out.work / 'templates'} or {TEMPLATES_DIR}")


def generate(out: OutputDir, slugs: list[str]) -> dict[str, Any]:
    profile = prof.load(out.profile)
    ctx = build_context(profile, sig.load_all(out.work))
    renderer = Renderer()
    manifest_path = out.work / "generated.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    for slug in slugs:
        tpl = read_template(template_path(slug, out))
        body = renderer.render(tpl, ctx)
        filename = slugify(tpl.title) + ".md"
        (out.md / filename).write_text(body, encoding="utf-8")
        manifest[slug] = {
            "title": tpl.title,
            "file": f"md/{filename}",
            "inventory_ids": tpl.meta.get("inventory_ids", []),
            "legal_basis": tpl.meta.get("legal_basis", []),
            "document_type": tpl.meta.get("document_type", "public"),
            "template": str(tpl.path),
            "gaps": renderer.unique_gaps(),
        }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return {s: manifest[s] for s in slugs}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", help="comma-separated template slugs")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--lang", default="ro", choices=["ro"], help="English arrives with issue #13")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    if not out.profile.exists():
        print(f"No profile at {out.profile}; run anaf.py first.", file=sys.stderr)
        return 1
    slugs = [s.strip() for s in args.only.split(",")] if args.only else select(out, None)
    try:
        result = generate(out, slugs)
    except FileNotFoundError as e:
        print(str(e), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
