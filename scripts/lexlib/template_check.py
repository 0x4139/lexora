"""Check a template against templates/CONVENTIONS.md before anything is generated from it.

Used by scripts/template_check.py (the agent runs it on every run-time template it writes, and it
works on bundled templates too) and by scripts/generate.py, which refuses to use a cached template
in ``legal/.lexora/templates/`` that fails.

A *problem* makes the template unusable; a *warning* is worth reading but does not block.

Checks:

- front matter: present, parseable YAML mapping, with ``slug`` (= file name), ``title``,
  ``inventory_ids`` (quoted catalog ids), ``document_type`` (public | internal), ``legal_basis``,
  ``sources`` (each with an http(s) ``url`` and a ``retrieved`` date) and ``last_legal_check``;
- every placeholder is in catalog/fields.yaml or the project's ``legal/.lexora/templates/fields.yaml``;
- only the Jinja2 subset of the conventions: ``if`` / ``for`` / ``set``, the ``default`` filter, the
  ``defined`` / ``undefined`` / ``none`` tests; no calls, macros, includes, imports or ``_``-attributes
  (a template adapted from a web page must not be able to run code);
- it renders with an empty context and with a sample context (every field filled) without errors,
  and the output keeps no raw ``{{`` / ``{%`` / ``{#``;
- Romanian comma-below diacritics only (ș ț Ș Ț, never cedilla ş ţ Ş Ţ).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import yaml
from jinja2 import Environment, TemplateSyntaxError, nodes

from lexlib import REPO_ROOT, TEMPLATES_DIR
from lexlib import fields as reg
from lexlib import template_fields as tf
from lexlib.templating import Renderer, Template

REQUIRED_KEYS = ("slug", "title", "inventory_ids", "document_type", "legal_basis", "sources", "last_legal_check")
DOCUMENT_TYPES = ("public", "internal")
CEDILLA = {"ş": "ș", "ţ": "ț", "Ş": "Ș", "Ţ": "Ț"}
ALLOWED_FILTERS = {"default"}
ALLOWED_TESTS = {"defined", "undefined", "none"}
FORBIDDEN_NODES = {
    nodes.Call: "function or method calls",
    nodes.Macro: "macros",
    nodes.CallBlock: "call blocks",
    nodes.FilterBlock: "filter blocks",
    nodes.Include: "include",
    nodes.Import: "import",
    nodes.FromImport: "import",
    nodes.Extends: "extends",
    nodes.Block: "blocks",
    nodes.With: "with blocks",
    nodes.ScopedEvalContextModifier: "autoescape blocks",
    nodes.EvalContextModifier: "eval-context changes",
}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ID_RE = re.compile(r"^\d{3}$")
# Official sources: legislation, EU law, Romanian / EU authorities. A run-time template should cite one.
OFFICIAL_HOSTS = ("legislatie.just.ro", "monitoruloficial.ro", "eur-lex.europa.eu", "publications.europa.eu",
                  "anpc.ro", "dataprotection.ro", "edpb.europa.eu", "ancom.ro", "adr.gov.ro", "europa.eu",
                  "anaf.ro", "cdep.ro", "senat.ro", "gov.ro")
MIN_RUNTIME_SOURCES = 2
STALE_DAYS = 365
FIELD_TYPES = {"string", "text", "bool", "int", "email", "url", "date", "enum", "list"}
FIELD_SOURCES = {"user", "anaf", "scan", "derived", "generator", "per_contract"}


@dataclass
class Result:
    path: Path
    runtime: bool  # a cached run-time template (legal/.lexora/templates/), not a bundled one
    slug: str | None = None
    problems: list[dict[str, str]] = field(default_factory=list)
    warnings: list[dict[str, str]] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems

    def problem(self, check: str, message: str) -> None:
        self.problems.append({"check": check, "message": message})

    def warn(self, check: str, message: str) -> None:
        self.warnings.append({"check": check, "message": message})

    def as_dict(self) -> dict[str, Any]:
        return {"path": str(self.path), "slug": self.slug, "runtime_template": self.runtime, "ok": self.ok,
                "problems": self.problems, "warnings": self.warnings}


def is_runtime_path(path: Path) -> bool:
    """A file in a ``.lexora/templates/`` cache folder."""
    parent = path.resolve().parent
    return parent.name == "templates" and parent.parent.name == ".lexora"


def sources_note(path: Path) -> Path:
    """Where a template's research notes live: ``sources/<stem>.md`` beside a cached template,
    ``templates/sources/<stem>.md`` for a bundled one."""
    stem = path.name.split(".", 1)[0]
    if path.resolve().parent == TEMPLATES_DIR.resolve():
        return REPO_ROOT / "templates" / "sources" / f"{stem}.md"
    return path.parent / "sources" / f"{stem}.md"


# --- front matter ------------------------------------------------------------------------------

def _split(text: str, res: Result) -> tuple[dict[str, Any] | None, str]:
    if not text.startswith("---\n"):
        res.problem("front_matter", "No YAML front matter: the file must start with a '---' line, then the keys "
                    f"{', '.join(REQUIRED_KEYS)}, then a closing '---' line (see templates/CONVENTIONS.md).")
        return None, text
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        res.problem("front_matter", "Front matter is not closed: add a '---' line after the last key.")
        return None, text
    try:
        meta = yaml.safe_load(parts[1])
    except yaml.YAMLError as e:
        res.problem("front_matter", f"Front matter is not valid YAML: {' '.join(str(e).split())}")
        return None, parts[2]
    if not isinstance(meta, dict):
        res.problem("front_matter", "Front matter must be a YAML mapping of keys to values.")
        return None, parts[2]
    return meta, parts[2].lstrip("\n")


def _as_date(v: Any) -> date | None:
    if isinstance(v, date):
        return v
    if isinstance(v, str):
        try:
            return date.fromisoformat(v.strip())
        except ValueError:
            return None
    return None


def _check_meta(meta: dict[str, Any], path: Path, res: Result, catalog: dict[str, dict[str, Any]],
                today: date) -> None:
    missing = [k for k in REQUIRED_KEYS if meta.get(k) in (None, "", [])]
    if missing:
        res.problem("front_matter", f"Missing front matter keys: {', '.join(missing)}.")
    slug = meta.get("slug")
    if slug is not None:
        if not isinstance(slug, str) or not SLUG_RE.match(slug):
            res.problem("front_matter", f"slug {slug!r} must be lower-case words joined by hyphens (e.g. gift-card-terms).")
        elif path.suffix == ".md" and path.stem != slug:
            res.problem("front_matter", f"slug {slug!r} differs from the file name: name the file {slug}.md.")
    if meta.get("title") is not None and not isinstance(meta.get("title"), str):
        res.problem("front_matter", "title must be a string (the Romanian document title).")
    if meta.get("document_type") is not None and meta.get("document_type") not in DOCUMENT_TYPES:
        res.problem("front_matter", f"document_type must be one of {', '.join(DOCUMENT_TYPES)}.")

    ids = meta.get("inventory_ids")
    if ids is not None:
        if not isinstance(ids, list):
            res.problem("inventory_ids", 'inventory_ids must be a list of quoted ids, e.g. ["086"].')
        else:
            for i in ids:
                if not isinstance(i, str):
                    res.problem("inventory_ids", f"inventory id {i!r} is not a quoted string: write every id in "
                                'quotes, e.g. ["086"] (YAML reads an unquoted 071 as the number 57).')
                elif not ID_RE.match(i) or i not in catalog:
                    res.problem("inventory_ids", f"inventory id {i!r} is not in catalog/inventory.yaml.")
                elif res.runtime:
                    _check_entry(i, catalog[i], slug, res)
    for key in ("legal_basis",):
        v = meta.get(key)
        if v is not None and (not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v)):
            res.problem("front_matter", f"{key} must be a list of citations (law, article), e.g. [\"Codul civil art. 1203\"].")

    sources = meta.get("sources")
    if sources is not None:
        if not isinstance(sources, list):
            res.problem("sources", "sources must be a list of {url, retrieved, used_for}.")
            sources = []
        hosts = []
        for n, s in enumerate(sources, 1):
            if not isinstance(s, dict):
                res.problem("sources", f"source {n} must be a mapping with url, retrieved and used_for.")
                continue
            url = s.get("url")
            if url is None and isinstance(s.get("reference"), str) and s["reference"].strip():
                continue  # a document that is not online (e.g. supplied by the user), described in words
            if not isinstance(url, str) or not re.match(r"^https?://[^\s/]+\.[^\s]+$", url.strip()):
                res.problem("sources", f"source {n}: url {url!r} must be an http(s) address "
                            "(or describe an offline document under `reference`).")
            else:
                hosts.append(re.sub(r"^https?://([^/]+).*$", r"\1", url.strip()).lower())
            got = _as_date(s.get("retrieved"))
            if got is None:
                res.problem("sources", f"source {n}: retrieved must be the date the page was read (YYYY-MM-DD).")
            elif got > today:
                res.problem("sources", f"source {n}: retrieved date {got} is in the future.")
            if not s.get("used_for"):
                res.warn("sources", f"source {n} ({url}): say what was taken from it in used_for.")
        if res.runtime and sources:
            if not hosts:
                res.problem("sources", "A run-time template needs at least one source with a url.")
            if len(sources) < MIN_RUNTIME_SOURCES:
                res.warn("sources", f"Only {len(sources)} source: compare at least 2-3 (the law plus established "
                         "Romanian models) before relying on the wording.")
            if not any(h == o or h.endswith("." + o) for h in hosts for o in OFFICIAL_HOSTS):
                res.warn("sources", "No official source (legislatie.just.ro, EUR-Lex, ANPC, ANSPDCP…): cite the "
                         "law the document implements.")

    if meta.get("last_legal_check") is not None:
        checked = _as_date(meta.get("last_legal_check"))
        if checked is None:
            res.problem("front_matter", "last_legal_check must be a date (YYYY-MM-DD).")
        elif checked > today:
            res.problem("front_matter", f"last_legal_check {checked} is in the future.")
        elif (today - checked).days > STALE_DAYS:
            res.warn("front_matter", f"last_legal_check {checked} is over a year old: re-check the law before use.")

    note = sources_note(path)
    if path.suffix == ".md" and not note.exists():
        res.warn("sources_note", f"No research notes at {note}: record sources, the mandatory-element checklist "
                 "and the points for legal review there.")
    if res.runtime and isinstance(slug, str) and (TEMPLATES_DIR / f"{slug}.md").exists():
        res.warn("slug", f"Overrides the bundled template {slug}: the cached version will be used instead.")


def _check_entry(eid: str, entry: dict[str, Any], slug: Any, res: Result) -> None:
    if not entry.get("generate"):
        res.warn("inventory_ids", f"entry {eid} ({entry.get('name')}) is outside the generation scope "
                 "(generate: false): it never selects this template.")
    own = entry.get("template")
    if own and own != slug:
        res.warn("inventory_ids", f"entry {eid} ({entry.get('name')}) already has the template {own}, which is "
                 "used for it instead of this one.")


# --- Jinja -------------------------------------------------------------------------------------

def _check_syntax(ast: nodes.Template, res: Result) -> None:
    seen: set[str] = set()
    for node in ast.find_all(nodes.Node):
        for kind, label in FORBIDDEN_NODES.items():
            if isinstance(node, kind) and label not in seen:
                seen.add(label)
                res.problem("jinja", f"Line {node.lineno}: {label} are not allowed in templates "
                            "(use only if / for / set and the default filter).")
        if isinstance(node, nodes.Filter) and node.name not in ALLOWED_FILTERS:
            res.problem("jinja", f"Line {node.lineno}: filter '{node.name}' is not allowed (only 'default').")
        if isinstance(node, nodes.Test) and node.name not in ALLOWED_TESTS:
            res.problem("jinja", f"Line {node.lineno}: test '{node.name}' is not allowed "
                        f"(only {', '.join(sorted(ALLOWED_TESTS))}).")
        attr = node.attr if isinstance(node, nodes.Getattr) else (
            node.arg.value if isinstance(node, nodes.Getitem) and isinstance(node.arg, nodes.Const) else None)
        if isinstance(attr, str) and attr.startswith("_"):
            res.problem("jinja", f"Line {node.lineno}: attribute '{attr}' is not allowed.")


def _check_placeholders(refs: list[tf.Ref], registry: reg.Registry, res: Result) -> None:
    unknown = sorted({r.path for r in refs if registry.entry(r.path) is None
                      and not (r.is_list and registry.entry(r.path + "[]") is not None)})
    if unknown:
        res.problem("placeholders", "Placeholders not in the vocabulary: " + ", ".join(unknown) + ". Use a field "
                    "from templates/CONVENTIONS.md, or register a new one in legal/.lexora/templates/fields.yaml "
                    "(run-time templates) / catalog/fields.yaml + CONVENTIONS.md (bundled templates).")


def _sample(entry: dict[str, Any] | None) -> Any:
    t = (entry or {}).get("type", "string")
    if t == "bool":
        return True
    if t == "int":
        return 30
    if t == "enum":
        return ((entry or {}).get("values") or ["Exemplu"])[0]
    if t == "url":
        return "https://exemplu.ro"
    if t == "email":
        return "contact@exemplu.ro"
    if t == "date":
        return "21.12.2026"
    return "Exemplu"


def sample_context(refs: list[tf.Ref], registry: reg.Registry) -> dict[str, Any]:
    """Every referenced field filled with a value of its registry type; lists get one item."""
    ctx: dict[str, Any] = {}

    def item_for(path: str) -> Any:
        entry = registry.entry(path) or {}
        return "Exemplu" if "items" in entry and not entry.get("item_fields") else {}

    def put(path: str, is_list: bool) -> None:
        # "processors[].name" -> processors: [{name: …}]; "security.scope" (list of scalars) -> ["Exemplu"]
        node: Any = ctx
        segments = path.split("[]")
        for n, seg in enumerate(segments):
            keys = [k for k in seg.strip(".").split(".") if k]
            final = n == len(segments) - 1
            if final and not keys:  # "security.scope[]": the items of a list of scalars
                return
            for i, key in enumerate(keys):
                if not isinstance(node, dict):
                    return
                if final and i == len(keys) - 1:
                    if is_list:
                        if not isinstance(node.get(key), list):
                            node[key] = [item_for(path)]
                    else:
                        node.setdefault(key, _sample(registry.entry(path)))
                    return
                if i == len(keys) - 1:  # "[]" follows: step into the list's single item
                    items = node.get(key)
                    if not isinstance(items, list) or not items:
                        items = node[key] = ["Exemplu"] if not segments[n + 1].strip(".") else [{}]
                    node = items[0]
                else:
                    if not isinstance(node.get(key), dict):
                        node[key] = {}
                    node = node[key]

    for r in sorted(refs, key=lambda r: (not r.is_list, r.path.count("."))):
        put(r.path, r.is_list)
    return ctx


def _check_render(tpl: Template, refs: list[tf.Ref], registry: reg.Registry, res: Result) -> None:
    for label, ctx in (("an empty profile", {}), ("a sample profile", sample_context(refs, registry))):
        try:
            out = Renderer().render(tpl, ctx)
        except Exception as e:  # noqa: BLE001 - any failure makes the template unusable
            res.problem("render", f"Rendering with {label} fails: {type(e).__name__}: {e}")
            continue
        leftovers = sorted({m for m in ("{{", "{%", "{#") if m in out})
        if leftovers:
            res.problem("render", f"Output rendered with {label} still contains {' '.join(leftovers)}: remove "
                        "raw blocks or literal Jinja syntax.")


# --- text --------------------------------------------------------------------------------------

def _check_diacritics(text: str, res: Result) -> None:
    hits = [(n, ch) for n, line in enumerate(text.splitlines(), 1) for ch in line if ch in CEDILLA]
    if hits:
        lines = sorted({n for n, _ in hits})
        res.problem("diacritics", f"Cedilla diacritics ({', '.join(sorted({c for _, c in hits}))}) on line(s) "
                    f"{', '.join(map(str, lines[:10]))}{'…' if len(lines) > 10 else ''}: use comma-below "
                    + ", ".join(f"{k}→{v}" for k, v in CEDILLA.items()) + ".")


# --- project fields file ------------------------------------------------------------------------

def check_project_fields(path: Path, base: reg.Registry) -> list[dict[str, str]]:
    """Problems in a project's ``legal/.lexora/templates/fields.yaml`` (same format as catalog/fields.yaml)."""
    problems: list[dict[str, str]] = []

    def bad(msg: str) -> None:
        problems.append({"check": "fields_file", "message": f"{path.name}: {msg}"})

    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as e:
        bad(f"not valid YAML: {' '.join(str(e).split())}")
        return problems
    if not isinstance(data, dict) or not isinstance(data.get("fields") or {}, dict):
        bad("must be a mapping with `fields:` (and optionally `groups:`), like catalog/fields.yaml.")
        return problems
    groups = {**base.groups, **(data.get("groups") or {})}
    for name, e in (data.get("fields") or {}).items():
        if name in base.fields:
            bad(f"{name} is already in catalog/fields.yaml: remove it here (project fields only add new ones).")
            continue
        if not isinstance(e, dict):
            bad(f"{name}: each field needs a mapping with group, type and question.")
            continue
        if e.get("group") not in groups:
            bad(f"{name}: group {e.get('group')!r} is not a group of catalog/fields.yaml nor of this file's `groups:`.")
        if e.get("type", "string") not in FIELD_TYPES:
            bad(f"{name}: type {e.get('type')!r} must be one of {', '.join(sorted(FIELD_TYPES))}.")
        if e.get("source", "user") not in FIELD_SOURCES:
            bad(f"{name}: source {e.get('source')!r} must be one of {', '.join(sorted(FIELD_SOURCES))}.")
        if e.get("source", "user") in ("user", "anaf") and not e.get("question"):
            bad(f"{name}: add the question intake asks for it.")
        if e.get("type") == "enum" and not e.get("values"):
            bad(f"{name}: an enum needs its values.")
        if CEDILLA.keys() & set(str(e)):
            bad(f"{name}: cedilla diacritics, use comma-below ș ț.")
    return problems


# --- entry point --------------------------------------------------------------------------------

def check(path: Path, registry: reg.Registry | None = None, catalog_entries: list[dict[str, Any]] | None = None,
          runtime: bool | None = None, today: date | None = None) -> Result:
    """Check one template file. ``registry`` should include the project's fields (see
    ``fields.load_project_registry``); ``runtime`` defaults to "the file is in a .lexora/templates cache"."""
    path = Path(path)
    res = Result(path=path, runtime=is_runtime_path(path) if runtime is None else runtime)
    today = today or date.today()
    if registry is None:
        registry = reg.load_project_registry(path.parent.parent) if res.runtime else reg.load_registry()
    if catalog_entries is None:
        from lexlib.catalog import load_entries
        catalog_entries = load_entries()
    catalog = {str(e["id"]): e for e in catalog_entries}

    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        res.problem("file", f"Cannot read the file as UTF-8 text: {e}")
        return res
    _check_diacritics(text, res)

    if path.suffix == ".md":
        meta, body = _split(text, res)
        if meta is not None:
            res.slug = meta.get("slug") if isinstance(meta.get("slug"), str) else None
            _check_meta(meta, path, res, catalog, today)
    elif path.suffix == ".j2":  # a non-document asset (security.txt): no front matter
        meta, body = {}, text
    else:
        res.problem("file", "Templates are Markdown (.md) files.")
        return res
    res.slug = res.slug or path.name.split(".", 1)[0]

    try:
        ast = Environment().parse(body)
    except TemplateSyntaxError as e:
        res.problem("jinja", f"Jinja syntax error on body line {e.lineno}: {e.message}")
        return res
    _check_syntax(ast, res)
    if any(p["check"] == "jinja" for p in res.problems):
        return res  # never render a template that could execute code
    refs = tf.extract(body).refs
    _check_placeholders(refs, registry, res)
    _check_render(Template(slug=res.slug, meta=meta or {}, body=body, path=path), refs, registry, res)
    return res


def check_cache(work_dir: Path, today: date | None = None) -> tuple[list[Result], list[dict[str, str]]]:
    """Every template in ``legal/.lexora/templates/`` plus the project's fields file."""
    from lexlib import scope

    base = reg.load_registry()
    fields_problems = []
    fields_file = reg.project_fields_path(work_dir)
    if fields_file.is_file():
        fields_problems = check_project_fields(fields_file, base)
    registry = reg.load_project_registry(work_dir, base)
    from lexlib.catalog import load_entries
    entries = load_entries()
    results = [check(p, registry, entries, runtime=True, today=today) for p in scope.cached_templates(work_dir)]
    return results, fields_problems
