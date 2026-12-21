# /// script
# requires-python = ">=3.11"
# dependencies = ["jinja2>=3.1", "pyyaml>=6"]
# ///
"""List the questions the agent must ask the user, grouped, with proposed defaults.

Usage:
    uv run scripts/intake.py [--docs privacy-policy,cookie-policy] [--out legal] [--all]
    uv run scripts/intake.py --skip company.euid,returns.bulky_cost_estimate

Reads the templates of the documents to produce (``--docs``; default: the assessment's
``generate`` list, else the documents in legal/.lexora/generated.json, else every bundled
template), finds every profile field they use and under which conditions, and drops the
ones already known (legal/profile.yaml, ANAF data, scan signals), computed from other
fields (written to the profile with provenance ``derived``), not relevant (their
condition is known false, e.g. returns questions when ``business.b2c`` is false; the
registry's ``ask_if`` adds a condition to every use of a field, e.g. partner questions
only when ``business.marketplace``) or
per-contract (DPA counterparty). What is left is printed as JSON questions.

Questions whose condition is still unknown wait for the answers they depend on
(``pending``): store the answers with profile_set.py and run intake again until
``questions`` is empty. ``--all`` asks them now, each with its ``when`` condition.
``--skip`` records fields the user does not know or that do not apply: they stay unset
(the document shows a [DE COMPLETAT] marker or the template's fallback) and are not asked
again.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from dataclasses import replace
from datetime import date
from pathlib import Path
from typing import Any

from lexlib import TEMPLATES_DIR
from lexlib import fields as reg
from lexlib import profile as prof
from lexlib import signals as sig
from lexlib import template_fields as tf
from lexlib.paths import OutputDir
from lexlib.templating import read_template

UNKNOWN = tf.UNKNOWN


# --- documents ----------------------------------------------------------------------

def template_index(out: OutputDir) -> dict[str, Path]:
    """slug -> template path; the project's template cache overrides bundled templates."""
    index: dict[str, Path] = {}
    for base in (TEMPLATES_DIR, out.work / "templates"):
        if not base.is_dir():
            continue
        for p in sorted(base.iterdir()):
            if p.suffix in (".md", ".j2") and p.is_file():
                index[read_template(p).slug] = p
                index.setdefault(p.stem, p)
    return index


def select_docs(out: OutputDir, docs: list[str] | None, index: dict[str, Path]) -> list[str]:
    if docs:
        return docs
    assessment = out.work / "assessment.json"
    if assessment.exists():
        chosen = json.loads(assessment.read_text(encoding="utf-8")).get("generate")
        if chosen:
            return list(chosen)
    manifest = out.work / "generated.json"
    if manifest.exists():
        chosen = list(json.loads(manifest.read_text(encoding="utf-8")))
        if chosen:
            return chosen
    return sorted({read_template(p).slug for p in set(index.values())})


# --- what is known ----------------------------------------------------------------

class Known:
    """Answers "do we know this field, and what is it?" for guards and gaps."""

    def __init__(self, profile: dict[str, Any], registry: reg.Registry, signals: list[dict[str, Any]] | None):
        self.profile = profile
        self.registry = registry
        self.signals = signals
        self.skipped = set(profile.get(prof.SKIPPED_KEY) or [])
        self.flags = sig.category_flags(signals) if signals is not None else {}
        self.anaf_done = bool((profile.get("meta") or {}).get("anaf_checked_on")) or any(
            str(v).startswith("observed:anaf") for v in (profile.get(prof.PROVENANCE_KEY) or {}).values())

    def __call__(self, path: str) -> tuple[bool, Any]:
        if prof.has_field(self.profile, path):
            return True, prof.get_field(self.profile, path)
        if path in self.skipped:
            return True, None
        if path.startswith("signals.") and self.signals is not None:
            return True, self.flags.get(path.split(".", 1)[1], False)
        entry = self.registry.entry(path) or {}
        source = entry.get("source")
        if source == "generator":
            return True, "(generated)"
        if source == "derived" and not entry.get("question") and all(self(i)[0] for i in reg.derive_inputs(entry)):
            return True, None  # inputs known but empty: the renderer sees it as unset
        return False, None


def apply_derivations(profile: dict[str, Any], registry: reg.Registry,
                      signals: list[dict[str, Any]] | None) -> dict[str, Any]:
    """Compute derived fields into the profile (provenance ``derived``); returns them."""
    derived: dict[str, Any] = {}
    for path, entry in registry.fields.items():
        if not entry.get("derive"):
            continue
        prov = profile.get(prof.PROVENANCE_KEY) or {}
        if prof.has_field(profile, path) and prov.get(path) != "derived":
            continue  # the user (or a scan) said otherwise: theirs wins
        ok, value = reg.derive(entry, Known(profile, registry, signals), signals)
        if ok:
            prof.set_field(profile, path, value, "derived")
            derived[path] = value
        elif prov.get(path) == "derived":
            prof.unset_field(profile, path)  # its inputs are gone: don't keep a stale value
    return derived


# --- relevance ----------------------------------------------------------------------

def _outer(ref: tf.Ref, unit: str) -> list:
    """Guards that decide whether a reference matters, for the whole template.

    Per-item guards (``p.transfer_mechanism``) can't be decided up front, and a field's
    guard on itself (``{% if x %}{{ x }}{% endif %}``) says nothing about whether to ask x.
    """
    out = []
    for g in ref.guards:
        names = tf.fields_in(g)
        if any("[]" in f for f in names) or any(f == unit or f.startswith(unit + "[]") for f in names):
            continue
        out.append(g)
    return out


def ref_relevance(ref: tf.Ref, unit: str, known: Known) -> Any:
    result: Any = True
    for g in _outer(ref, unit):
        v = tf.truth(tf.evaluate(g, known))
        if v is False:
            return False
        if v is UNKNOWN:
            result = UNKNOWN
    return result


def any_relevance(refs: list[tf.Ref], unit: str, known: Known) -> Any:
    values = [ref_relevance(r, unit, known) for r in refs]
    if True in values:
        return True
    return UNKNOWN if UNKNOWN in values else False


def _open_guards(refs: list[tf.Ref], unit: str, known: Known) -> list[list]:
    """For each still-possible reference, its undecided guards; redundant alternatives dropped."""
    alts: list[list] = []
    for r in refs:
        if ref_relevance(r, unit, known) is not UNKNOWN:
            continue
        alts.append([g for g in _outer(r, unit) if tf.truth(tf.evaluate(g, known)) is UNKNOWN])
    keyed = [(frozenset(tf.to_text(g) for g in a), a) for a in alts]
    minimal = []
    for key, a in keyed:  # (A) or (A and B) == A
        if any(other < key for other, _ in keyed) or any(key == k for k, _ in minimal):
            continue
        minimal.append((key, a))
    return [a for _, a in minimal]


def waiting_on(refs: list[tf.Ref], unit: str, known: Known) -> list[str]:
    out: set[str] = set()
    for alt in _open_guards(refs, unit, known):
        for g in alt:
            out |= {f for f in tf.fields_in(g) if not known(f)[0]}
    return sorted(out)


def when_text(refs: list[tf.Ref], unit: str, known: Known) -> str:
    """The still-open conditions under which the field is used, for the agent."""
    texts = [" and ".join(tf._paren(g) for g in alt) for alt in _open_guards(refs, unit, known)]
    if len(texts) == 1:
        return texts[0]
    return " or ".join(f"({t})" if " " in t else t for t in texts)


# --- intake -------------------------------------------------------------------------

def _units(docs: list[str], index: dict[str, Path]) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Group template references by question unit: a scalar field, or a whole list."""
    units: dict[str, dict[str, Any]] = {}
    missing_docs = []
    for slug in docs:
        path = index.get(slug)
        if path is None:
            missing_docs.append(slug)
            continue
        for ref in tf.extract_file(path).refs:
            base = ref.path.split("[]", 1)[0]
            u = units.setdefault(base, {"refs": [], "items": {}, "docs": []})
            if slug not in u["docs"]:
                u["docs"].append(slug)
            if "[]" in ref.path:
                u["items"].setdefault(ref.path, []).append(ref)
            else:
                u["refs"].append(ref)
    return units, missing_docs


def _add_ask_if(units: dict[str, dict[str, Any]], registry: reg.Registry) -> None:
    """A registry ``ask_if`` condition guards every reference to the field, in every template."""
    for path, u in units.items():
        cond = (registry.entry(path) or {}).get("ask_if")
        if not cond:
            continue
        g = _conjuncts(tf.condition(cond))
        u["refs"] = [replace(r, guards=(*r.guards, *g)) for r in u["refs"]]
        u["items"] = {p: [replace(r, guards=(*r.guards, *g)) for r in rs] for p, rs in u["items"].items()}


def _conjuncts(e: tuple) -> tuple:
    """``a and b`` -> (a, b): separate guards read better in ``when`` and are checked the same."""
    return _conjuncts(e[1]) + _conjuncts(e[2]) if e[0] == "and" else (e,)


def _question(path: str, entry: dict[str, Any], refs: list[tf.Ref], docs: list[str], known: Known,
              registry: reg.Registry, item_paths: list[str]) -> dict[str, Any]:
    q: dict[str, Any] = {"field": path, "question": entry.get("question", path), "type": entry.get("type", "string")}
    for k in ("values", "items", "hint", "fallback"):
        if k in entry:
            q[k] = entry[k]
    if entry.get("type") == "list" and entry.get("item_fields"):
        used = {p.split("[].", 1)[1] for p in item_paths if "[]." in p}
        q["item_fields"] = {
            name: {k: v for k, v in spec.items()} for name, spec in entry["item_fields"].items() if name in used
        }
    default = reg.propose(entry, known, known.signals)
    if default is None:
        consts = [r.template_default for r in refs if r.template_default is not None]
        default = consts[0] if consts else None
    if default is not None:
        q["default"] = default
        if "default_note" in entry:
            q["default_note"] = entry["default_note"]
    q["optional"] = bool(entry.get("optional")) or (bool(refs) and all(r.has_fallback for r in refs))
    q["used_in"] = docs
    return q


def run(out: OutputDir, docs: list[str] | None = None, skip: list[str] | None = None,
        ask_all: bool = False, registry: reg.Registry | None = None) -> dict[str, Any]:
    registry = registry or reg.load_registry()
    profile = prof.load(out.profile)
    before = copy.deepcopy(profile)
    if skip:
        skipped = list(dict.fromkeys([*(profile.get(prof.SKIPPED_KEY) or []), *skip]))
        profile[prof.SKIPPED_KEY] = skipped
    signals = sig.load_all(out.work) if any(out.work.glob("signals.*.json")) else None
    derived = apply_derivations(profile, registry, signals)
    if profile != before:
        prof.save(out.profile, profile)

    index = template_index(out)
    docs = select_docs(out, docs, index)
    units, missing_docs = _units(docs, index)
    _add_ask_if(units, registry)
    known = Known(profile, registry, signals)

    asked: list[dict[str, Any]] = []
    pending: list[dict[str, Any]] = []
    report: dict[str, list[str]] = {"not_relevant": [], "per_contract": [], "needs_anaf": [], "skipped": [],
                                    "unregistered": []}
    n_known = 0

    def order(path: str) -> tuple[int, int]:
        entry = registry.entry(path) or {}
        keys = list(registry.fields)
        return registry.group_order(entry.get("group", "")), keys.index(path) if path in keys else len(keys)

    for path in sorted(units, key=order):
        u = units[path]
        entry = registry.entry(path)
        if entry is None:
            report["unregistered"].append(path)
            continue
        refs = u["refs"] or [r for rs in u["items"].values() for r in rs]
        relevance = any_relevance(refs, path, known)
        source = entry.get("source", "user")
        if path in known.skipped and not prof.has_field(profile, path):
            report["skipped"].append(path)
            continue
        is_known, value = known(path)
        if is_known:
            n_known += 1
            if isinstance(value, list) and value and entry.get("item_fields") and relevance is not False:
                asked += _item_questions(path, entry, u, value, known)
            continue
        if source == "per_contract":
            if relevance is not False:
                report["per_contract"].append(path)
            continue
        if source == "generator":
            continue
        if relevance is False:
            report["not_relevant"].append(path)
            continue
        if source == "anaf" and not known.anaf_done:
            report["needs_anaf"].append(path)
            continue
        inputs = [i for i in reg.derive_inputs(entry) if not known(i)[0]]
        if source == "derived" and (inputs or not entry.get("question")):
            pending.append({"field": path, "waiting_on": inputs})  # computed once its inputs are known
            continue
        q = _question(path, entry, refs, u["docs"], known, registry, list(u["items"]))
        if relevance is UNKNOWN:
            q["when"] = when_text(refs, path, known)
            q["waiting_on"] = waiting_on(refs, path, known)
            pending.append(q)
        else:
            asked.append(q)

    if report["needs_anaf"] and not prof.has_field(profile, "company.cui") and not any(
            q["field"] == "company.cui" for q in asked):
        asked.insert(0, _question("company.cui", registry.entry("company.cui"), [], [], known, registry, []))
    # Ask conditional questions once nothing else is left (or when asked to): the loop always ends.
    if ask_all or not asked:
        promote = [p for p in pending if "question" in p]
        asked += promote
        pending = [p for p in pending if "question" not in p]

    groups: dict[str, list[dict[str, Any]]] = {}
    for q in asked:
        groups.setdefault((registry.entry(q["field"]) or {}).get("group", "other"), []).append(q)
    question_groups = [
        {"group": g, "title": registry.groups.get(g, g),
         "questions": sorted(qs, key=lambda q: q["optional"])}
        for g, qs in sorted(groups.items(), key=lambda kv: registry.group_order(kv[0]))
    ]
    return {
        "profile": str(out.profile),
        "documents": docs,
        **({"missing_templates": missing_docs} if missing_docs else {}),
        "scan": signals is not None,
        "anaf": known.anaf_done,
        "derived": derived,
        "questions": question_groups,
        "counts": {
            "questions": len(asked),
            "required": sum(1 for q in asked if not q["optional"]),
            "pending": len(pending),
            "known": n_known,
        },
        "pending": [{"field": p["field"], **({"when": p["when"]} if "when" in p else {}),
                     "waiting_on": p.get("waiting_on", [])} for p in pending],
        "not_asked": {k: v for k, v in report.items() if v},
    }


def _label(item: Any, i: int) -> str:
    if isinstance(item, dict):
        for k in ("name", "purpose", "data_category", "issue", "element", "resource"):
            if item.get(k):
                return str(item[k])
    return f"#{i + 1}"


def _item_questions(path: str, entry: dict[str, Any], unit: dict[str, Any], items: list[Any],
                    known: Known) -> list[dict[str, Any]]:
    """For a known list: ask for item fields some items lack (e.g. a processor's country)."""
    out = []
    for item_path, refs in unit["items"].items():
        if "[]." not in item_path or item_path in known.skipped:
            continue
        name = item_path.split("[].", 1)[1]
        spec = (entry.get("item_fields") or {}).get(name)
        if spec is None or any_relevance(refs, path, known) is False:
            continue
        missing = [_label(it, i) for i, it in enumerate(items) if isinstance(it, dict) and name not in it]
        if not missing:
            continue
        q = {"field": item_path, "question": spec.get("question", item_path), "type": spec.get("type", "string"),
             "missing_in_items": missing, "optional": bool(spec.get("optional")) or all(r.has_fallback for r in refs),
             "hint": (f"profile_set.py '{path}[].{name}=<value>' sets it on every item missing it; "
                      f"'{path}[<name or index>].{name}=<value>' sets one item."),
             "used_in": unit["docs"]}
        if "values" in spec:
            q["values"] = spec["values"]
        out.append(q)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--docs", help="comma-separated template slugs (default: assessment / generated / all)")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--skip", help="comma-separated fields the user doesn't know or that don't apply")
    ap.add_argument("--all", action="store_true", help="also ask questions whose condition is still unknown")
    args = ap.parse_args(argv)
    out = OutputDir.at(args.out).ensure()
    docs = [s.strip() for s in args.docs.split(",") if s.strip()] if args.docs else None
    skip = [s.strip() for s in args.skip.split(",") if s.strip()] if args.skip else None
    result = run(out, docs, skip, args.all)
    print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
