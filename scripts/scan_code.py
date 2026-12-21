# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Scan a codebase for what the website does, with file:line evidence.

Usage:
    uv run scripts/scan_code.py [PATH] [--out legal]

Writes legal/.lexora/signals.code.json in the shared signal format. Works on any
language: it reads dependency manifests and searches source files with regexes.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from lexlib import code_rules
from lexlib.paths import OutputDir
from lexlib.signals import Evidence, Signal, write

SKIP_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", ".next", ".nuxt", "out", "coverage",
    "__pycache__", ".venv", "venv", "env", ".tox", "target", ".cache", "legal", ".lexora",
    ".svelte-kit", ".turbo", "bower_components",
}
SOURCE_EXT = {
    ".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".php", ".twig",
    ".blade.php", ".py", ".rb", ".erb", ".go", ".tmpl", ".liquid", ".hbs", ".ejs", ".njk", ".jinja",
    ".jinja2", ".cshtml", ".razor", ".java", ".kt", ".cs",
}
MAX_BYTES = 1_000_000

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


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for name in filenames:
            p = Path(dirpath) / name
            yield p


def rel(p: Path, root: Path) -> str:
    return p.relative_to(root).as_posix()


def is_source(p: Path) -> bool:
    return p.suffix.lower() in SOURCE_EXT or p.name.endswith(".blade.php")


def read(p: Path) -> str | None:
    try:
        if p.stat().st_size > MAX_BYTES:
            return None
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def manifest_deps(p: Path, text: str) -> list[tuple[str, int]]:
    """Return (dependency name, line number) pairs from a manifest file."""
    lines = text.splitlines()

    def line_of(name: str) -> int:
        for i, line in enumerate(lines, 1):
            if name in line:
                return i
        return 1

    names: list[str] = []
    if p.name == "package.json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return []
        for k in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
            names += list((data.get(k) or {}).keys())
    elif p.name == "composer.json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return []
        names += list((data.get("require") or {}).keys())
    elif p.name.startswith("requirements") and p.suffix == ".txt":
        names += [re.split(r"[<>=!~\[; ]", l.strip(), maxsplit=1)[0] for l in lines if l.strip() and not l.startswith("#")]
    elif p.name == "pyproject.toml":
        names += re.findall(r"^\s*[\"']([A-Za-z0-9_.\-]+)", text, re.M)
    elif p.name == "Gemfile":
        names += re.findall(r"^\s*gem\s+[\"']([^\"']+)", text, re.M)
    elif p.name == "go.mod":
        names += re.findall(r"^\s*([\w./\-]+)\s+v\d", text, re.M)
    return [(n.lower(), line_of(n)) for n in names if n]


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
                               {"excerpt": lines[start].strip()[:200], "fields": fields})],
        ))
    return out


def scan(root: Path) -> list[Signal]:
    found: dict[str, Signal] = {}

    def add(sig: Signal) -> None:
        if sig.key in found:
            found[sig.key].evidence.extend(sig.evidence)
        else:
            found[sig.key] = sig

    patterns = [(re.compile(rx, re.I), rule) for rx, rule in code_rules.PATTERNS]
    for p in iter_files(root):
        text = read(p)
        if text is None:
            continue
        path = rel(p, root)
        for dep, line in manifest_deps(p, text):
            rule = code_rules.DEPENDENCIES.get(dep)
            if rule:
                add(Signal(rule.key, rule.category, "code", evidence=[Evidence(
                    "manifest", f"{path}:{line}", {"dependency": dep, "vendor": rule.vendor, "country": rule.country})]))
        if not is_source(p):
            continue
        for sig in detect_forms(text, path):
            add(sig)
        for rx, rule in patterns:
            for m in rx.finditer(text):
                ln = text.count("\n", 0, m.start()) + 1
                add(Signal(rule.key, rule.category, "code", evidence=[Evidence(
                    "source_code", f"{path}:{ln}",
                    {"excerpt": text.splitlines()[ln - 1].strip()[:200], "vendor": rule.vendor, "country": rule.country})]))
    return list(found.values())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--out", help="output folder (default: <path>/legal)")
    args = ap.parse_args(argv)
    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"Not a directory: {root}", file=sys.stderr)
        return 1
    out = OutputDir.at(args.out or root / "legal").ensure()
    signals = scan(root)
    write(out.signals("code"), signals, target=str(root))
    print(json.dumps({"written_to": str(out.signals("code")),
                      "signals": {s.key: [e.location for e in s.evidence] for s in signals}},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
