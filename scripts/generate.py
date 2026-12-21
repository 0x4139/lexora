# /// script
# requires-python = ">=3.11"
# dependencies = ["jinja2>=3.1", "pyyaml>=6"]
# ///
"""Generate legal documents (Markdown) from the templates, the assessment and legal/profile.yaml.

Usage:
    uv run scripts/generate.py [--only privacy-policy,cookie-policy] [--out legal] [--lang ro|en]

With no ``--only``, the documents come from legal/.lexora/assessment.json (see lexlib/scope.py):
catalog entries in the MVP scope (``generate: true``) that are REQUIRED, CONDITIONAL, ALREADY_EXISTS
or NEEDS_LEGAL_REVIEW (flagged), consolidated so each template is generated once and lists every
inventory id it covers. NEEDS_VERIFICATION entries wait for answers; NOT_APPLICABLE ones are never
generated; in-scope entries without a template are reported as ``no_template``. Documents generated
earlier that are no longer in scope are removed. With ``--only``, just those documents are
(re)generated and the others are kept, so a subset can be refreshed without re-scanning.

Derived profile values (``signals.*``, ``consent.has_*``, ``transfers.outside_eea``) are recomputed
first, as intake.py does, so a re-scan without a new intake can't leave stale values; values from
the user or ANAF are never overwritten.

Companion files are generated with their document: a plain-text template whose header comment
declares ``companion_of: <slug>`` (``security.txt.j2`` for vulnerability-disclosure) is rendered to
legal/<file name without .j2> (``legal/security.txt``), listed under the document's ``companions``.

Unknown values are never invented: they render as ``[DE COMPLETAT: <field>]`` and are listed per
document in legal/.lexora/generated.json for the compliance report.

Run-time templates (found and adapted by the agent, cached in legal/.lexora/templates/) are used like
bundled ones on every later run. Each is checked first (lexlib/template_check.py, as
scripts/template_check.py does): if any fails, nothing is generated until it is fixed or deleted.
Documents generated from them are flagged ``runtime_template`` and ``needs_legal_review``.

``--lang en`` does not generate anything new in Romanian: it prepares the English translation jobs
for the documents already generated (``translate.py prepare``; ``--only`` limits them) — the agent
translates the Romanian Markdown, then ``translate.py check`` and ``render.py``.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any

from jinja2 import TemplateError

from lexlib import fields as reg
from lexlib import i18n
from lexlib import profile as prof
from lexlib import scope
from lexlib import signals as sig
from lexlib import template_check
from lexlib.paths import OutputDir
from lexlib.templating import Renderer, find_gaps, read_template
from lexlib.text import slugify

INTERNAL_LABEL = "Document intern"


class NothingToGenerate(Exception):
    pass


class InvalidCachedTemplate(Exception):
    pass


def check_cached_templates(out: OutputDir) -> None:
    """Refuse to run while a template in legal/.lexora/templates/ (or its fields.yaml) fails the checks."""
    results, fields_problems = template_check.check_cache(out.work)
    bad = [r for r in results if not r.ok]
    if not bad and not fields_problems:
        return
    lines = ["Refusing to generate: run-time templates in the cache fail validation. Fix them (re-check with "
             "`template_check.py <path>`) or delete them; nothing was generated."]
    for r in bad:
        lines.append(f"- {r.path}:")
        lines += [f"    [{p['check']}] {p['message']}" for p in r.problems]
    if fields_problems:
        lines.append(f"- {out.work / 'templates' / 'fields.yaml'}:")
        lines += [f"    [{p['check']}] {p['message']}" for p in fields_problems]
    raise InvalidCachedTemplate("\n".join(lines))


def build_context(profile: dict[str, Any], signals: list[dict[str, Any]]) -> dict[str, Any]:
    ctx = {k: v for k, v in profile.items() if not k.startswith("_")}
    ctx["signals"] = {**sig.category_flags(signals), **(profile.get("signals") or {})}
    doc = dict(profile.get("doc") or {})
    doc.setdefault("effective_date", date.today().strftime("%d.%m.%Y"))
    doc.setdefault("version", "1.0")
    ctx["doc"] = doc
    return ctx


def file_stem(meta: dict[str, Any], title: str) -> str:
    """Romanian file name: front matter ``file_name`` if set, else the slug of the title without
    any parenthetical ("Acord de prelucrare ... (clauze ...)" -> acord-de-prelucrare-...)."""
    if meta.get("file_name"):
        return slugify(str(meta["file_name"]))
    return slugify(re.sub(r"\s*\([^)]*\)", "", title)) or slugify(title)


_COMPANION_RE = re.compile(r"^\s*companion_of:\s*([\w.-]+)\s*$", re.M)


def companions(index: dict[str, Path]) -> dict[str, list[Path]]:
    """document slug -> plain-text templates generated with it (header ``companion_of: <slug>``)."""
    out: dict[str, list[Path]] = {}
    for p in sorted(set(index.values())):
        if p.suffix != ".j2":
            continue
        m = _COMPANION_RE.search(p.read_text(encoding="utf-8").split("#}", 1)[0])
        if m:
            out.setdefault(m.group(1), []).append(p)
    return out


def refresh_derived(out: OutputDir) -> dict[str, Any]:
    """Recompute intake's derived values into the profile; returns the ones that changed."""
    import intake  # the derivation logic lives with the interview

    profile = prof.load(out.profile)
    before = copy.deepcopy(profile)
    signals = sig.load_all(out.work) if any(out.work.glob("signals.*.json")) else None
    intake.apply_derivations(profile, reg.load_project_registry(out.work), signals)
    if profile == before:
        return {}
    prof.save(out.profile, profile)
    prov_before = before.get(prof.PROVENANCE_KEY) or {}
    prov_after = profile.get(prof.PROVENANCE_KEY) or {}
    changed = {}
    for path in sorted(set(prov_before) | set(prov_after)):
        if "derived" not in (prov_before.get(path), prov_after.get(path)):
            continue
        old, new = prof.get_field(before, path), prof.get_field(profile, path)
        if old != new or prof.has_field(before, path) != prof.has_field(profile, path):
            changed[path] = new if prof.has_field(profile, path) else "(removed: its inputs are gone)"
    return changed


def plan(out: OutputDir, only: list[str] | None, index: dict[str, Path]) -> tuple[list[scope.Document], dict[str, Any]]:
    """The documents to generate, and what the selection left out (for the output)."""
    assessment = scope.load_assessment(out.work)
    selection = scope.select(assessment, index, out.work) if assessment is not None else None
    selected = {d.slug: d for d in selection.documents} if selection else {}
    info: dict[str, Any] = {}
    if selection is not None and not only:
        info = {"waiting": selection.waiting, "no_template": selection.no_template}
    if only:
        unknown = [s for s in only if s not in index or index[s].suffix != ".md"]
        if unknown:
            available = sorted({read_template(p).slug for p in index.values() if p.suffix == ".md"})
            raise NothingToGenerate(f"No template for {', '.join(unknown)}. Available: {', '.join(available)}")
        docs = []
        for slug in only:
            if slug in selected:
                docs.append(selected[slug])
                continue
            tpl = read_template(index[slug])
            ids = [str(i) for i in tpl.meta.get("inventory_ids") or []]
            docs.append(scope.Document(slug=slug, template=str(index[slug]), title=tpl.title,
                                       document_type=tpl.meta.get("document_type") or "public",
                                       inventory_ids=ids).flag_runtime(out.work))
            if selection is not None:
                info.setdefault("not_in_scope", []).append(slug)
        return docs, info
    if selection is not None:
        return selection.documents, info
    manifest = load_manifest(out)
    if manifest:  # no assessment: regenerate what was generated before
        return plan(out, list(manifest), index)[0], info
    raise NothingToGenerate("No assessment at legal/.lexora/assessment.json: run assess.py first, "
                            "or name the documents with --only.")


def load_manifest(out: OutputDir) -> dict[str, Any]:
    path = out.work / "generated.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def generate(out: OutputDir, docs: list[scope.Document], replace_all: bool = False,
             index: dict[str, Path] | None = None) -> dict[str, Any]:
    """Render ``docs`` to legal/md/ (and their companion files to legal/) and record them in
    legal/.lexora/generated.json.

    ``replace_all``: the manifest becomes exactly ``docs``; documents no longer listed are removed
    (their Markdown and PDF too). Otherwise other documents are kept as they are.
    """
    profile = prof.load(out.profile)
    ctx = build_context(profile, sig.load_all(out.work))
    renderer = Renderer()
    extra = companions(index if index is not None else scope.template_index(out.work))
    old = load_manifest(out)
    manifest = {} if replace_all else dict(old)
    used = {d["file"] for s, d in manifest.items() if s not in {x.slug for x in docs}}
    today = date.today().isoformat()
    for d in docs:
        tpl = read_template(Path(d.template))
        try:
            body = renderer.render(tpl, ctx)
        except TemplateError as e:
            raise TemplateError(f"template {d.slug} ({tpl.path}): {e}") from e
        stem = file_stem(tpl.meta, tpl.title)
        if f"md/{stem}.md" in used:
            stem = f"{stem}-{d.slug}"
        used.add(f"md/{stem}.md")
        (out.md / f"{stem}.md").write_text(body, encoding="utf-8")
        manifest[d.slug] = {
            "title": tpl.title,
            "file": f"md/{stem}.md",
            "pdf": f"{stem}.pdf",
            "document_type": d.document_type,
            "label": INTERNAL_LABEL if d.document_type == "internal" else None,
            "inventory_ids": d.inventory_ids,
            "statuses": d.statuses,
            "needs_legal_review": d.needs_legal_review,
            "waiting": d.waiting,
            "legal_basis": tpl.meta.get("legal_basis", []),
            "template": str(tpl.path),
            **({"runtime_template": True, "sources": [s.get("url") or s.get("reference")
                                                      for s in tpl.meta.get("sources") or []],
                "last_legal_check": str(tpl.meta.get("last_legal_check"))} if d.runtime_template else {}),
            "generated_on": today,
            "gaps": find_gaps(body),
        }
        for path in extra.get(d.slug, []):
            text = renderer.render(read_template(path), ctx)
            name = path.name.removesuffix(".j2")
            (out.root / name).write_text(text, encoding="utf-8")
            manifest[d.slug].setdefault("companions", []).append({"file": name, "gaps": find_gaps(text)})
        if old.get(d.slug, {}).get("en"):  # the English version (translate.py); stale once the text changes
            manifest[d.slug]["en"] = old[d.slug]["en"]
    removed = []
    for slug, d in old.items():
        if slug in manifest:
            _remove(out, d, keep=manifest[slug])
            continue
        removed.append(slug)
        _remove(out, d, keep=None)
    (out.work / "generated.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"documents": {d.slug: manifest[d.slug] for d in docs}, "removed": removed}


def _remove(out: OutputDir, entry: dict[str, Any], keep: dict[str, Any] | None) -> None:
    rels = [entry.get("file"), entry.get("pdf"), *(c["file"] for c in entry.get("companions", []))]
    if keep is None and entry.get("en"):  # the document is gone: so is its English version
        rels += [entry["en"].get("file"), entry["en"].get("pdf")]
    kept = set() if keep is None else {keep.get("file"), keep.get("pdf"), *(c["file"] for c in keep.get("companions", []))}
    for rel in rels:
        if rel and rel not in kept:
            (out.root / rel).unlink(missing_ok=True)


def summary(result: dict[str, Any], info: dict[str, Any], derived: dict[str, Any]) -> dict[str, Any]:
    docs = result["documents"]
    out: dict[str, Any] = {
        "generated": {
            slug: {"title": d["title"], "file": d["file"], "pdf": d["pdf"], "document_type": d["document_type"],
                   "inventory_ids": d["inventory_ids"], "gaps": len(d["gaps"]),
                   **({"companions": [c["file"] for c in d["companions"]]} if d.get("companions") else {}),
                   **({"needs_legal_review": d["needs_legal_review"]} if d["needs_legal_review"] else {}),
                   **({"runtime_template": d["template"]} if d.get("runtime_template") else {}),
                   **({"waiting": d["waiting"]} if d["waiting"] else {})}
            for slug, d in docs.items()},
        "gaps_total": sum(len(d["gaps"]) for d in docs.values()),
    }
    if result["removed"]:
        out["removed"] = result["removed"]
    if derived:
        out["derived"] = derived
    notes = []
    review = {i for d in docs.values() for i in d["needs_legal_review"]}
    if review:
        notes.append(f"NEEDS_LEGAL_REVIEW entries {', '.join(sorted(review))} were generated as drafts flagged "
                     "for a lawyer's review.")
    runtime = [f"{slug} ({d['template']})" for slug, d in docs.items() if d.get("runtime_template")]
    if runtime:
        notes.append("Generated from run-time templates (not bundled; found and adapted at run time), so flagged "
                     "NEEDS_LEGAL_REVIEW: " + ", ".join(runtime) + ".")
    waiting = info.get("waiting") or []
    if waiting:
        fields = sorted({f for w in waiting for f in w["missing_fields"]})
        notes.append(f"{len(waiting)} NEEDS_VERIFICATION entries are not generated until answered "
                     f"(profile_set.py, then assess.py and generate.py): {', '.join(fields)}.")
        out["waiting"] = [{k: w[k] for k in ("id", "name", "template")} for w in waiting]
    if info.get("no_template"):
        out["no_template"] = [{k: x[k] for k in ("id", "name", "inventory_ids")} for x in info["no_template"]]
        notes.append(f"{len(info['no_template'])} in-scope documents have no template yet: "
                     + ", ".join(f"{x['id']} {x['name']}" for x in info["no_template"])
                     + ". Find and adapt one into legal/.lexora/templates/ (SKILL.md, \"Documents without a "
                     "template\"), then re-run generate.py.")
    if info.get("not_in_scope"):
        out["not_in_scope"] = info["not_in_scope"]
        notes.append("Generated on request although the assessment does not select them: "
                     + ", ".join(info["not_in_scope"]) + ".")
    if notes:
        out["notes"] = notes
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", help="comma-separated template slugs to (re)generate; others are kept")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--lang", default="ro", choices=["ro", "en"],
                    help="en: prepare the English translation jobs for the generated documents (translate.py)")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    if args.lang == "en":
        import translate
        return translate.main(["prepare", "--out", str(out.root), *(["--only", args.only] if args.only else [])])
    if not out.profile.exists():
        print(f"No profile at {out.profile}; run anaf.py first.", file=sys.stderr)
        return 1
    only = [s.strip() for s in args.only.split(",") if s.strip()] if args.only else None
    try:
        check_cached_templates(out)
    except InvalidCachedTemplate as e:
        print(str(e), file=sys.stderr)
        return 1
    index = scope.template_index(out.work)
    try:
        docs, info = plan(out, only, index)
        derived = refresh_derived(out)
        result = generate(out, docs, replace_all=only is None, index=index)
    except (NothingToGenerate, TemplateError) as e:
        print(str(e), file=sys.stderr)
        return 1
    printed = summary(result, info, derived)
    outdated = [s for s, v in i18n.versions(out, load_manifest(out)).items() if v["state"] in ("stale", "missing")]
    if outdated:
        printed["english_outdated"] = outdated
        printed.setdefault("notes", []).append("The Romanian text changed for documents with an English version: "
                                               f"{', '.join(outdated)}. Run generate.py --lang en to re-translate.")
    print(json.dumps(printed, ensure_ascii=False, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
