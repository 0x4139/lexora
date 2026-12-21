"""Which documents to generate: the assessment, filtered to the MVP scope and consolidated per template.

Shared by scripts/generate.py (what to render), scripts/intake.py (whose fields to ask about) and
scripts/report.py (what is missing), so they always agree.

Rules, per catalog entry with ``generate: true`` (the MVP scope: website-facing documents plus
ROPA, breach procedure, DSAR procedure, retention policy and DPA):

- REQUIRED, CONDITIONAL, ALREADY_EXISTS (a new version is still generated) -> generated;
- NEEDS_LEGAL_REVIEW -> generated, flagged ``needs_legal_review`` (the draft is a starting point
  for the lawyer, not a conclusion);
- NEEDS_VERIFICATION -> not generated until the open questions are answered and assess.py re-run
  (listed under ``waiting``);
- NOT_APPLICABLE -> never generated.

Each entry maps to one template: its own catalog ``template``, else the template of the entry it
is ``consolidated_into`` (followed up the chain), else a template (bundled or cached in
``legal/.lexora/templates/``) whose front matter ``inventory_ids`` lists it. A template is generated
once, covering every in-scope entry that maps to it. In-scope entries with no template at all are
listed under ``no_template`` (the agent fetches one at run time).

A document whose template comes from the project's cache (a run-time template the agent found and
adapted, not a bundled one) is flagged ``runtime_template`` and every entry it covers is listed in
``needs_legal_review``: such drafts always go to a lawyer before use.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from lexlib import TEMPLATES_DIR
from lexlib.templating import read_template

GENERATE_STATUSES = ("REQUIRED", "CONDITIONAL", "ALREADY_EXISTS", "NEEDS_LEGAL_REVIEW")
WAIT_STATUSES = ("NEEDS_VERIFICATION",)
CACHE_DIRNAME = "templates"  # legal/.lexora/templates/: run-time templates (+ sources/, fields.yaml)


def cache_dir(work_dir: Path) -> Path:
    return work_dir / CACHE_DIRNAME


def cached_templates(work_dir: Path) -> list[Path]:
    """Template files in the project's cache (``legal/.lexora/templates/*.md|*.j2``)."""
    base = cache_dir(work_dir)
    if not base.is_dir():
        return []
    return [p for p in sorted(base.iterdir()) if p.suffix in (".md", ".j2") and p.is_file()]


def is_cached(path: str | Path, work_dir: Path) -> bool:
    """True for a run-time template from the project's cache, False for a bundled one."""
    return Path(path).resolve().parent == cache_dir(work_dir).resolve()


def template_index(work_dir: Path) -> dict[str, Path]:
    """slug -> template path; the project's template cache (``.lexora/templates``) overrides bundled ones.

    A cached file whose front matter cannot be read is left out here (generate.py refuses to run
    until it is fixed; scripts/template_check.py says why)."""
    index: dict[str, Path] = {}
    for base in (TEMPLATES_DIR, cache_dir(work_dir)):
        if not base.is_dir():
            continue
        for p in sorted(base.iterdir()):
            if p.suffix in (".md", ".j2") and p.is_file():
                try:
                    slug = read_template(p).slug
                except (ValueError, AttributeError, yaml.YAMLError, UnicodeDecodeError):
                    if base == TEMPLATES_DIR:
                        raise
                    continue
                index[slug] = p
                index.setdefault(p.stem, p)
    return index


@dataclass
class Document:
    slug: str
    template: str  # path of the template file
    title: str
    document_type: str  # public | internal
    inventory_ids: list[str] = field(default_factory=list)  # in-scope entries this document covers
    statuses: dict[str, str] = field(default_factory=dict)  # id -> assessment status
    needs_legal_review: list[str] = field(default_factory=list)
    waiting: list[str] = field(default_factory=list)  # NEEDS_VERIFICATION entries that would also map here
    runtime_template: bool = False  # template from the project's cache, found at run time

    def flag_runtime(self, work_dir: Path) -> "Document":
        """A document from a cached (run-time) template needs legal review for every entry it covers."""
        if is_cached(self.template, work_dir):
            self.runtime_template = True
            self.needs_legal_review = list(dict.fromkeys([*self.inventory_ids, *self.needs_legal_review]))
        return self


@dataclass
class Selection:
    documents: list[Document]
    no_template: list[dict[str, Any]]  # in scope, applicable, no template (yet)
    waiting: list[dict[str, Any]]  # in scope, NEEDS_VERIFICATION
    not_applicable: int

    @property
    def slugs(self) -> list[str]:
        return [d.slug for d in self.documents]


def load_assessment(work_dir: Path) -> dict[str, Any] | None:
    p = work_dir / "assessment.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def _front_matter_ids(index: dict[str, Path], work_dir: Path) -> dict[str, list[str]]:
    """inventory id -> template slugs listing it in their front matter (cached templates first)."""
    cache = (work_dir / "templates").resolve()
    out: dict[str, list[str]] = {}
    paths = sorted(set(index.values()), key=lambda p: (cache not in p.resolve().parents, p.name))
    for p in paths:
        if p.suffix != ".md":
            continue
        tpl = read_template(p)
        for i in tpl.meta.get("inventory_ids") or []:
            out.setdefault(str(i), []).append(tpl.slug)
    return out


def select(assessment: dict[str, Any], index: dict[str, Path], work_dir: Path,
           catalog_entries: list[dict[str, Any]] | None = None) -> Selection:
    """The documents to generate for this assessment (see the module docstring)."""
    rows = assessment.get("entries") or []
    if catalog_entries is None:
        from lexlib.catalog import load_entries
        catalog_entries = load_entries()
    catalog = {e["id"]: e for e in catalog_entries}

    def meta(eid: str, key: str) -> Any:  # the current catalog wins over what the assessment copied
        if eid in catalog:
            return catalog[eid].get(key)
        return by_id.get(eid, {}).get(key)

    by_id = {r["id"]: r for r in rows}
    order = {r["id"]: n for n, r in enumerate(rows)}
    fm_ids = _front_matter_ids(index, work_dir)

    def chain(eid: str) -> list[str]:
        out = []
        while eid and eid not in out:
            out.append(eid)
            eid = meta(eid, "consolidated_into")
        return out

    def template_for(eid: str) -> str | None:
        ids = chain(eid)
        for i in ids:
            t = meta(i, "template")
            if t and t in index and index[t].suffix == ".md":
                return t
        for i in ids:
            for t in fm_ids.get(i, []):
                return t
        return None

    docs: dict[str, Document] = {}
    no_template: dict[str, dict[str, Any]] = {}
    waiting: list[dict[str, Any]] = []
    for r in rows:
        eid, status = r["id"], r["status"]
        if not meta(eid, "generate") or status not in GENERATE_STATUSES + WAIT_STATUSES:
            continue
        slug = template_for(eid)
        if status in WAIT_STATUSES:
            waiting.append({"id": eid, "name": r.get("name"), "template": slug,
                            "missing_fields": r.get("missing_fields") or []})
            continue
        if slug is None:
            lead = chain(eid)[-1]
            item = no_template.setdefault(lead, {"id": lead, "name": by_id.get(lead, r).get("name"),
                                                 "inventory_ids": [], "statuses": {}})
            item["inventory_ids"].append(eid)
            item["statuses"][eid] = status
            continue
        if slug not in docs:
            tpl = read_template(index[slug])
            docs[slug] = Document(slug=slug, template=str(index[slug]), title=tpl.title,
                                  document_type=tpl.meta.get("document_type") or meta(eid, "document_type") or "public")
        d = docs[slug]
        d.inventory_ids.append(eid)
        d.statuses[eid] = status
        if status == "NEEDS_LEGAL_REVIEW":
            d.needs_legal_review.append(eid)

    for w in waiting:
        if w["template"] in docs:
            docs[w["template"]].waiting.append(w["id"])
    # entries a selected document also covers (catalog ``also_covered_by``), when applicable
    for r in rows:
        if r["status"] not in GENERATE_STATUSES or not meta(r["id"], "generate"):
            continue
        for slug in meta(r["id"], "also_covered_by") or []:
            d = docs.get(slug)
            if d and r["id"] not in d.inventory_ids:
                d.inventory_ids.append(r["id"])
                d.statuses[r["id"]] = r["status"]
    for d in docs.values():
        d.inventory_ids.sort(key=lambda i: order.get(i, 10**6))
        d.flag_runtime(work_dir)

    documents = sorted(docs.values(), key=lambda d: (d.document_type == "internal",
                                                    min(order.get(i, 10**6) for i in d.inventory_ids)))
    return Selection(documents=documents, no_template=list(no_template.values()), waiting=waiting,
                     not_applicable=sum(1 for r in rows if r["status"] == "NOT_APPLICABLE" and meta(r["id"], "generate")))


def default_documents(work_dir: Path, index: dict[str, Path],
                      catalog_entries: list[dict[str, Any]] | None = None) -> list[str] | None:
    """The documents a run without ``--only`` / ``--docs`` covers: the assessment's selection, else the
    documents of the last generation, else None (no assessment yet)."""
    assessment = load_assessment(work_dir)
    if assessment is not None:
        return select(assessment, index, work_dir, catalog_entries).slugs
    manifest = work_dir / "generated.json"
    if manifest.exists():
        chosen = list(json.loads(manifest.read_text(encoding="utf-8")))
        if chosen:
            return chosen
    return None
