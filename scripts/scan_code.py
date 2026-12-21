# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Scan a codebase for what the website does, with file:line evidence.

Usage:
    uv run scripts/scan_code.py [PATH] [--out legal] [--no-processors]

Writes legal/.lexora/signals.code.json in the shared signal format. Works on any
language: it reads dependency manifests (package.json, composer.json, requirements*.txt,
pyproject.toml, Pipfile, Gemfile, go.mod), WordPress plugin folders, config files
(vercel.json, terraform, Dockerfiles, CI workflows, OpenAPI / GraphQL schemas) and
searches source files with regexes (rules: lexlib/code_rules.py).

Then pre-fills ``processors[]`` in legal/profile.yaml with the third-party vendors it
found (provenance ``observed:code``), never touching entries the user provided.
``--no-processors`` skips that step.
"""

from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
import tomllib
from pathlib import Path

from lexlib import code_rules
from lexlib import processors
from lexlib import profile as prof
from lexlib.paths import OutputDir
from lexlib.signals import Evidence, Signal, write

SKIP_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", ".next", ".nuxt", "out", "coverage",
    "__pycache__", ".venv", "venv", "env", ".tox", "target", ".cache", "legal", ".lexora",
    ".svelte-kit", ".turbo", "bower_components", "wp-admin", "wp-includes", "site-packages",
    ".output", ".vercel", ".netlify", ".terraform", "jspm_packages", ".yarn", ".pnpm-store",
    "Pods", "DerivedData", ".gradle", ".idea", ".vscode", "tmp", "log", "logs",
}
VISIBLE_DOT_DIRS = {".github", ".do"}  # hidden dirs that hold deploy config worth reading
WP_SKIP = {"uploads", "cache", "upgrade", "languages", "backups", "backup-db", "updraft"}
SOURCE_EXT = {
    ".html", ".htm", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".mts", ".cts", ".tsx", ".vue", ".svelte", ".astro",
    ".php", ".phtml", ".inc", ".twig", ".tpl", ".py", ".rb", ".erb", ".haml", ".slim", ".go", ".tmpl", ".gohtml",
    ".liquid", ".hbs", ".ejs", ".njk", ".jinja", ".jinja2", ".j2", ".mustache", ".cshtml", ".razor", ".java", ".kt",
    ".cs", ".prisma", ".sql",
}
ENV_EXAMPLE = re.compile(r"^\.env\.(example|sample|template|dist|defaults)$|^env\.example$", re.I)
MANIFESTS = {"package.json": "npm", "composer.json": "composer", "pyproject.toml": "pypi", "Pipfile": "pypi",
             "Gemfile": "gem", "go.mod": "go"}
MAX_BYTES = 1_000_000
MAX_EVIDENCE = 10  # per signal
MAX_EVIDENCE_PER_FILE = 3  # per signal and file, so evidence shows the spread across files
EXCERPT_LEN = 200

FORM_OPEN = re.compile(r"<(form|Form)\b", re.I)
PERSONAL_FIELD = re.compile(
    r"type=[\"'{]?\s*[\"']?(email|tel)\b|name=[\"'](e-?mail|phone|telefon|name|nume)[\"']|<textarea", re.I
)
FORM_KINDS = [
    ("newsletter", re.compile(r"newsletter|subscribe|abon(are|ează|eaza)", re.I)),
    ("registration", re.compile(r"register|sign[- ]?up|creeaz[aă] cont|înregistr|inregistr", re.I)),
    ("login", re.compile(r"log[- ]?in|sign[- ]?in|autentific|password|parol", re.I)),
    ("checkout", re.compile(r"checkout|billing|livrare|shipping|finalizeaz", re.I)),
    ("contact", re.compile(r"contact|message|mesaj|textarea", re.I)),
]
WP_HEADER = re.compile(r"^[ \t/*#@]*Plugin Name:\s*(.+?)\s*(\*/)?$", re.I | re.M)
SECRETS = [
    (re.compile(r"\b((?:sk|rk|pk|whsec)_(?:live|test)_)[A-Za-z0-9]+"), r"\1…"),
    (re.compile(r"\b(sk-(?:proj-|ant-)?)[A-Za-z0-9_\-]{12,}"), r"\1…"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AKIA…"),
    (re.compile(r"\b(xox[abprs]-)[A-Za-z0-9-]+"), r"\1…"),
    (re.compile(r"(?i)((?:secret|token|password|passwd|api[_-]?key)[\"']?\s*[:=]\s*[\"'])[^\"'\s]{8,}([\"'])"), r"\1…\2"),
]


def required_literals(pattern: str) -> frozenset[str] | None:
    """Lower-case literals, one of which occurs in every match of ``pattern``; None if unknown.

    Used as a cheap ``str in text`` prefilter: case-insensitive regexes can't use the regex
    engine's literal fast search, and most files match none of the ~150 rule regexes.
    """
    try:
        from re import _constants as sre_c, _parser as sre_p  # Python >= 3.11
    except ImportError:  # pragma: no cover
        return None

    def alts(seq) -> frozenset[str] | None:
        items = list(seq)
        if len(items) == 1 and items[0][0] is sre_c.BRANCH:
            out: set[str] = set()
            for branch in items[0][1][1]:
                sub = alts(branch)
                if sub is None:
                    return None
                out |= sub
            return frozenset(out)
        candidates: list[frozenset[str]] = []
        run = ""
        for op, av in items + [(None, None)]:
            if op is sre_c.LITERAL:
                run += chr(av)
                continue
            if len(run) >= 3:
                candidates.append(frozenset([run.lower()]))
            run = ""
            if op is sre_c.SUBPATTERN or op is sre_c.BRANCH:
                sub = alts(av[-1] if op is sre_c.SUBPATTERN else [(op, av)])
                if sub:
                    candidates.append(sub)
        candidates = [c for c in candidates if min(map(len, c)) >= 3]
        return max(candidates, key=lambda c: min(map(len, c))) if candidates else None

    try:
        return alts(sre_p.parse(pattern))
    except Exception:  # pragma: no cover - unparseable: always run the regex
        return None


_PATTERNS = [(re.compile(rx, re.I | re.M), rule, required_literals(rx)) for rx, rule in code_rules.PATTERNS]
_WP_RULES = [(re.compile(rx, re.I), rule) for rx, rule in code_rules.WP_PLUGINS]
_FILE_RULES = [(re.compile(p, re.I), re.compile(c, re.I | re.M) if c else None, rule) for p, c, rule in code_rules.FILES]


# ----------------------------------------------------------------------------- helpers

def rel(p: Path, root: Path) -> str:
    return p.relative_to(root).as_posix()


def is_source(p: Path) -> bool:
    return p.suffix.lower() in SOURCE_EXT or bool(ENV_EXAMPLE.match(p.name))


def read(p: Path, limit: int = MAX_BYTES) -> str | None:
    try:
        if p.stat().st_size > limit:
            return None
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def redact(text: str) -> str:
    for rx, repl in SECRETS:
        text = rx.sub(repl, text)
    return text


class Lines:
    """Line lookup for one file: offset -> line number and excerpt."""

    def __init__(self, text: str, env_file: bool = False):
        self.text = text
        self.env_file = env_file
        self._starts: list[int] | None = None

    def number(self, pos: int) -> int:
        if self._starts is None:
            self._starts = [0] + [m.end() for m in re.finditer("\n", self.text)]
        return bisect.bisect_right(self._starts, pos)

    def excerpt(self, pos: int) -> str:
        start = self.text.rfind("\n", 0, pos) + 1
        end = self.text.find("\n", pos)
        line = self.text[start: end if end != -1 else len(self.text)]
        if len(line.strip()) > EXCERPT_LEN:  # minified / long line: show the part around the match
            col = pos - start
            lo = max(0, col - EXCERPT_LEN // 2)
            line = ("…" if lo else "") + line[lo: lo + EXCERPT_LEN] + "…"
        line = line.strip()
        if self.env_file:  # .env.example: keep the variable name only
            line = re.sub(r"=.*", "=…", line)
        return redact(line)[: EXCERPT_LEN + 2]


class Collector:
    """Signals by key, with bounded, de-duplicated evidence."""

    def __init__(self) -> None:
        self.signals: dict[str, Signal] = {}

    def add(self, key: str, category: str, ev: Evidence) -> None:
        sig = self.signals.get(key)
        if sig is None:
            self.signals[key] = Signal(key, category, "code", evidence=[ev])
            return
        if len(sig.evidence) >= MAX_EVIDENCE or any(e.location == ev.location for e in sig.evidence):
            return
        file = ev.location.rsplit(":", 1)[0]
        if sum(1 for e in sig.evidence if e.location.rsplit(":", 1)[0] == file) >= MAX_EVIDENCE_PER_FILE:
            return
        sig.evidence.append(ev)

    def add_rule(self, rule: code_rules.Rule, etype: str, location: str, **detail) -> None:
        if rule.vendor:
            detail.update(vendor=rule.vendor, country=rule.country)
        self.add(rule.key, rule.category, Evidence(etype, location, detail))


# ---------------------------------------------------------------------- dependencies

def _line_of(lines: list[str], name: str) -> int:
    for needle in (f'"{name}"', f"'{name}'"):
        for i, line in enumerate(lines, 1):
            if needle in line:
                return i
    rx = re.compile(rf"(?<![\w.@/-]){re.escape(name)}(?![\w.-])", re.I)
    for i, line in enumerate(lines, 1):
        if rx.search(line):
            return i
    return 1


def _pypi_names(reqs: list[str]) -> list[str]:
    return [re.split(r"[<>=!~\[;@ (]", r.strip(), maxsplit=1)[0] for r in reqs if isinstance(r, str) and r.strip()]


def manifest_deps(p: Path, text: str) -> tuple[str, list[str]] | None:
    """(ecosystem, dependency names) for a manifest file, or None if p is not one."""
    name = p.name
    if name.startswith("requirements") and p.suffix in (".txt", ".in"):
        eco = "pypi"
    else:
        eco = MANIFESTS.get(name)
    if eco is None:
        return None
    names: list[str] = []
    if name in ("package.json", "composer.json"):
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return eco, []
        sections = (("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
                    if eco == "npm" else ("require", "require-dev"))
        for k in sections:
            names += list((data.get(k) or {}).keys())
    elif eco == "pypi" and name.startswith("requirements"):
        names += _pypi_names([l for l in text.splitlines() if not l.lstrip().startswith(("#", "-"))])
    elif name in ("pyproject.toml", "Pipfile"):
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError:
            return eco, re.findall(r"^\s*[\"']([A-Za-z0-9_.\-]+)", text, re.M)
        project = data.get("project") or {}
        names += _pypi_names(project.get("dependencies") or [])
        for group in (project.get("optional-dependencies") or {}).values():
            names += _pypi_names(group)
        for group in (data.get("dependency-groups") or {}).values():
            names += _pypi_names(group)
        poetry = (data.get("tool") or {}).get("poetry") or {}
        tables = [poetry.get("dependencies"), poetry.get("dev-dependencies"), data.get("packages"), data.get("dev-packages")]
        tables += [g.get("dependencies") for g in (poetry.get("group") or {}).values()]
        for t in tables:
            names += [k for k in (t or {}) if k.lower() != "python"]
    elif name == "Gemfile":
        names += re.findall(r"^\s*gem\s+[\"']([^\"']+)", text, re.M)
    elif name == "go.mod":
        names += re.findall(r"^\s*(?:require\s+)?([\w./\-]+)\s+v\d", text, re.M)
    return eco, [n for n in names if n]


def scan_manifest(p: Path, path: str, text: str, out: Collector) -> bool:
    parsed = manifest_deps(p, text)
    if parsed is None:
        return False
    eco, names = parsed
    lines = text.splitlines()
    for name in names:
        if eco == "composer" and name.lower().startswith("wpackagist-plugin/"):
            slug = name.split("/", 1)[1]
            for rule in wp_rules(slug, ""):
                ln = _line_of(lines, name)
                out.add_rule(rule, "manifest", f"{path}:{ln}", excerpt=redact(lines[ln - 1].strip())[:EXCERPT_LEN],
                             wordpress_plugin=slug)
            continue
        rule = code_rules.match_dependency(eco, name)
        if rule:
            ln = _line_of(lines, name)
            out.add_rule(rule, "manifest", f"{path}:{ln}", excerpt=redact(lines[ln - 1].strip())[:EXCERPT_LEN],
                         dependency=name, ecosystem=eco)
    return True


# ------------------------------------------------------------------------- WordPress

def wp_rules(slug: str, plugin_name: str) -> list[code_rules.Rule]:
    seen: dict[str, code_rules.Rule] = {}
    for rx, rule in _WP_RULES:
        if rule.key not in seen and (rx.search(slug) or (plugin_name and rx.search(plugin_name))):
            seen[rule.key] = rule
    return list(seen.values())


def scan_wp_plugin(plugin: Path, root: Path, out: Collector) -> None:
    """A folder (or single file) in wp-content/plugins: read its header, never its code."""
    candidates = [plugin] if plugin.is_file() else sorted(
        plugin.glob("*.php"), key=lambda f: (f.stem != plugin.name, f.name))
    for f in candidates:
        if f.suffix.lower() != ".php":
            continue
        head = read(f)
        head = head[:8192] if head else ""
        m = WP_HEADER.search(head)
        if not m:
            continue
        slug = plugin.stem if plugin.is_file() else plugin.name
        ln = head.count("\n", 0, m.start()) + 1
        for rule in wp_rules(slug, m.group(1)):
            out.add_rule(rule, "manifest", f"{rel(f, root)}:{ln}", excerpt=m.group(0).strip(" /*\t#")[:EXCERPT_LEN],
                         wordpress_plugin=slug)
        return


# ------------------------------------------------------------------------ source code

def detect_forms(text: str, path: str) -> list[Signal]:
    out: list[Signal] = []
    lines = text.splitlines()
    for m in FORM_OPEN.finditer(text):
        start = text.count("\n", 0, m.start())
        close = text.find("</form", m.end())
        if close == -1:
            close = text.find("</Form", m.end())
        block = text[m.start(): close if close != -1 else m.start() + 3000]
        if not PERSONAL_FIELD.search(block):
            continue
        context = block + " " + path
        kind = next((k for k, rx in FORM_KINDS if rx.search(context)), "other")
        fields = sorted(set(re.findall(r"name=[\"'{]\s*[\"']?([\w\-\[\]]+)", block)))
        out.append(Signal(
            key=f"forms.{kind}", category="forms", source="code",
            evidence=[Evidence("source_code", f"{path}:{start + 1}",
                               {"excerpt": redact(lines[start].strip())[:EXCERPT_LEN], "fields": fields})],
        ))
    return out


def scan_source(p: Path, path: str, text: str, out: Collector) -> None:
    for sig in detect_forms(text, path):
        for ev in sig.evidence:
            out.add(sig.key, sig.category, ev)
    lines = Lines(text, env_file=bool(ENV_EXAMPLE.match(p.name)))
    low = text.lower()
    for rx, rule, needles in _PATTERNS:
        if needles is not None and not any(n in low for n in needles):
            continue
        hits = 0
        last_line = 0
        for m in rx.finditer(text):
            ln = lines.number(m.start())
            if ln == last_line:
                continue
            last_line = ln
            out.add_rule(rule, "source_code", f"{path}:{ln}", excerpt=lines.excerpt(m.start()))
            hits += 1
            if hits >= MAX_EVIDENCE_PER_FILE:
                break


def scan_config(path: str, p: Path, out: Collector) -> None:
    matching = [(c, rule) for prx, c, rule in _FILE_RULES if prx.search(path)]
    if not matching:
        return
    text = read(p)
    if text is None:
        return
    lines = Lines(text)
    for content_rx, rule in matching:
        if content_rx is None:  # the file itself is the evidence: point at its first meaningful line
            m = re.search(r"\S.{2,}", text) or re.search(r"\S", text)
            pos = m.start() if m else 0
        else:
            m = content_rx.search(text)
            if not m:
                continue
            pos = m.start()
        out.add_rule(rule, "source_code", f"{path}:{lines.number(pos)}", excerpt=lines.excerpt(pos) or p.name)


# ------------------------------------------------------------------------------ walk

def _keep_dir(d: str) -> bool:
    return d not in SKIP_DIRS and (not d.startswith(".") or d in VISIBLE_DOT_DIRS)


def scan(root: Path) -> list[Signal]:
    root = Path(root)
    out = Collector()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if _keep_dir(d))
        here = Path(dirpath)
        if here.name == "wp-content":
            dirnames[:] = [d for d in dirnames if d not in WP_SKIP]
        if here.name == "plugins" and here.parent.name == "wp-content":
            for d in dirnames:  # third-party plugin code: detect the plugin, don't scan its code
                scan_wp_plugin(here / d, root, out)
            for f in sorted(filenames):
                if f.endswith(".php"):
                    scan_wp_plugin(here / f, root, out)
            dirnames[:] = []
            continue
        for name in sorted(filenames):
            p = here / name
            path = rel(p, root)
            if name in MANIFESTS or name.startswith("requirements"):
                text = read(p)
                if text is not None and scan_manifest(p, path, text, out):
                    continue
            if name.startswith(".env") and not ENV_EXAMPLE.match(name):
                continue  # real .env files hold secrets: never read
            scan_config(path, p, out)
            if is_source(p) and ".min." not in name:
                text = read(p)
                if text is not None:
                    scan_source(p, path, text, out)
    return list(out.signals.values())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--out", help="output folder (default: <path>/legal)")
    ap.add_argument("--no-processors", action="store_true",
                    help="don't pre-fill processors[] in legal/profile.yaml")
    args = ap.parse_args(argv)
    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"Not a directory: {root}", file=sys.stderr)
        return 1
    out = OutputDir.at(args.out or root / "legal").ensure()
    signals = scan(root)
    write(out.signals("code"), signals, target=str(root))
    report = {"written_to": str(out.signals("code")),
              "signals": {s.key: [e.location for e in s.evidence] for s in sorted(signals, key=lambda s: s.key)}}
    if not args.no_processors:
        profile = prof.load(out.profile)
        summary = processors.prefill(profile, signals)
        if summary["changed"]:
            prof.save(out.profile, profile)
        report["processors"] = summary
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
