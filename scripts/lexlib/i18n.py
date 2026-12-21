"""English versions of the generated documents (issue #13): translation jobs and their validation.

English documents are not rendered from templates: the agent translates the generated Romanian
Markdown. This module is the deterministic part around that translation:

* ``job()`` describes one translation: source and target paths, every ``[DE COMPLETAT: …]`` marker
  that must survive verbatim, the legal acts cited (official Romanian name + English gloss), the
  heading structure to keep, and the notice that the Romanian version prevails;
* ``validate()`` checks a translation against its Romanian source: markers kept exactly, Romanian
  act names kept with an English gloss on first use, the notice present, headings and tables kept,
  no obvious untranslated Romanian left;
* ``versions()`` tells, for each generated document, whether its English version is current, stale
  (the Romanian text changed since it was checked) or missing on disk.

The English Markdown lives in ``legal/md/en/<template slug>.md`` and its PDF in
``legal/<template slug>.pdf`` (``-en`` is appended if that name is already a Romanian file), next to
the Romanian PDFs; the English bundle is ``legal/all-documents-en.pdf``. Each checked translation is
recorded under ``en`` in its document's entry in ``legal/.lexora/generated.json``.
"""

from __future__ import annotations

import hashlib
import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any

import yaml

from . import REPO_ROOT
from .paths import OutputDir

LANG = "en"
GLOSSARY_PATH = REPO_ROOT / "catalog" / "glossary.en.yaml"
JOBS_FILE = "translate.en.json"
BUNDLE = "all-documents-en.pdf"
INTERNAL_LABEL = "Internal document"

# The sentence every English document carries right under its title (checked verbatim, ignoring
# Markdown emphasis / blockquote markers and line breaks).
NOTICE = ("This English version is a translation of the Romanian original, provided for information. "
          "In case of any discrepancy, the Romanian version prevails, in particular for consumers in Romania.")

GAP_MARKER_RE = re.compile(r"\[DE COMPLETAT: [^\]]+\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")

# --- legal acts --------------------------------------------------------------------------------

# [^\S\n]: whitespace within a line — a citation never spans lines.
_NUM = r"(?:nr\.[^\S\n]*)?(?P<num>\d{1,4})[^\S\n]*/[^\S\n]*(?P<year>\d{4})\b"
_WORD = r"[^\s\d/,;:()„”\"]+"
NATIONAL = [  # (kind, pattern); each pattern captures num/year, or code for the codes
    ("OUG", re.compile(r"\b(?:OUG|O\.U\.G\.|Ordonanț(?:a|ei)[^\S\n]+de[^\S\n]+urgență[^\S\n]+a[^\S\n]+Guvernului)[^\S\n]+" + _NUM)),
    ("OG", re.compile(r"\b(?:OG|O\.G\.|Ordonanț(?:a|ei)[^\S\n]+Guvernului)[^\S\n]+" + _NUM)),
    ("HG", re.compile(r"\b(?:HG|H\.G\.|Hotărâr(?:ea|ii)[^\S\n]+Guvernului)[^\S\n]+" + _NUM)),
    ("Legea", re.compile(r"\bLeg(?:ea|ii)(?:[^\S\n]+" + _WORD + r"){0,3}?[^\S\n]+" + _NUM)),
    ("Ordinul", re.compile(r"\bOrdin(?:ul|ului)(?:[^\S\n]+" + _WORD + r"){0,4}?[^\S\n]+" + _NUM)),
    ("Decizia", re.compile(r"\bDecizi(?:a|ei)(?:[^\S\n]+" + _WORD + r"){0,3}?[^\S\n]+" + _NUM)),
    ("Codul", re.compile(r"\bCod(?:ul|ului)[^\S\n]+(?P<code>civil|penal|fiscal|muncii|administrativ|"
                         r"de[^\S\n]+procedură[^\S\n]+(?:civilă|penală|fiscală))\b")),
]
EU = [
    re.compile(r"\b(?:Regulament(?:ul|ului)|Directiv(?:a|ei)|Decizi(?:a|ei))(?:[^\S\n]+delegat(?:ă)?|[^\S\n]+de[^\S\n]+punere[^\S\n]+în"
               r"[^\S\n]+aplicare)?[^\S\n]+\((?:UE|CE|CEE)\)[^\S\n]+(?:nr\.[^\S\n]*)?(?P<id>\d{1,4}/\d{1,4})\b"),
    re.compile(r"\bDirectiv(?:a|ei)[^\S\n]+(?P<id>\d{2,4}/\d{1,4})/(?:UE|CE|CEE)\b"),
]


def _eu_in_english(num: str) -> re.Pattern:
    return re.compile(r"(?:Regulation|Directive|Decision)\b[^.\n]{0,40}?" + re.escape(num) + r"\b")


GLOSS_WORDS = re.compile(r"\b(?:law|ordinance|order|code|decision|regulation|directive|act|government|"
                         r"decree|statute)s?\b", re.I)


@dataclass(frozen=True)
class Citation:
    key: str          # "Legea 365/2002", "OUG 34/2014", "Codul civil", "EU 2016/679"
    text: str         # as written in the document
    start: int
    end: int
    eu: bool = False


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def citations(text: str) -> list[Citation]:
    """Every legal act cited in ``text``, in order. EU acts first claim their span, so
    'Decizia de punere în aplicare (UE) 2021/914' is not read as a Romanian decision."""
    found: list[Citation] = []
    taken: list[tuple[int, int]] = []
    for rx in EU:
        for m in rx.finditer(text):
            found.append(Citation(f"EU {m.group('id')}", m.group(0), m.start(), m.end(), eu=True))
            taken.append((m.start(), m.end()))
    for kind, rx in NATIONAL:
        for m in rx.finditer(text):
            if any(a < m.end() and m.start() < b for a, b in taken):
                continue
            if kind == "Codul":
                key = f"Codul {_norm(m.group('code'))}"
            else:
                key = f"{kind} {int(m.group('num'))}/{m.group('year')}"
            found.append(Citation(key, m.group(0), m.start(), m.end()))
            taken.append((m.start(), m.end()))
    return sorted(found, key=lambda c: c.start)


def load_glossary() -> dict[str, Any]:
    return yaml.safe_load(GLOSSARY_PATH.read_text(encoding="utf-8")) or {}


def _gloss_for(c: Citation, acts: dict[str, Any]) -> dict[str, Any]:
    known = acts.get(c.key) or {}
    if c.eu:
        num = c.key.split(" ", 1)[1]
        kind = "Regulation" if c.text.startswith("Regulament") else "Directive" if c.text.startswith("Directiv") \
            else "Decision"
        eu_kind = re.search(r"\((UE|CE|CEE)\)", c.text)
        suffix = {"UE": "EU", "CE": "EC", "CEE": "EEC"}
        if eu_kind:
            official = f"{kind} ({suffix[eu_kind.group(1)]}) {num}"
        else:
            official = f"{kind} {num}/{suffix.get(c.text.rsplit('/', 1)[-1], 'EU')}"
        return {"cited_as": c.text, "key": c.key, "english": known.get("english") or official,
                "gloss": known.get("gloss"), "keep_romanian_name": False}
    return {"cited_as": c.text, "key": c.key, "romanian_name": known.get("romanian") or c.text,
            "gloss": known.get("gloss"), "keep_romanian_name": True}


# --- jobs ---------------------------------------------------------------------------------------

def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def gap_markers(text: str) -> Counter:
    return Counter(GAP_MARKER_RE.findall(text))


def headings(text: str) -> list[tuple[int, str]]:
    out, fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        m = None if fence else HEADING_RE.match(line)
        if m:
            out.append((len(m.group(1)), m.group(2)))
    return out


def table_rows(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.lstrip().startswith("|"))


def english_stem(slug: str, taken: Iterable[str]) -> str:
    """The English file stem: the template slug (English), ``-en`` appended if it would collide
    with a Romanian file name."""
    taken = set(taken)
    return f"{slug}-en" if f"{slug}.pdf" in taken else slug


def job(out: OutputDir, slug: str, entry: dict[str, Any], taken_pdfs: Iterable[str],
        glossary: dict[str, Any] | None = None) -> dict[str, Any]:
    glossary = glossary if glossary is not None else load_glossary()
    src = out.root / entry["file"]
    text = src.read_text(encoding="utf-8")
    stem = english_stem(slug, taken_pdfs)
    acts = glossary.get("acts") or {}
    seen: dict[str, dict[str, Any]] = {}
    for c in citations(text):
        seen.setdefault(c.key, _gloss_for(c, acts))
    markers = gap_markers(text)
    return {
        "document": slug,
        "title": entry["title"],
        "document_type": entry.get("document_type"),
        "source": entry["file"],
        "target": f"md/{LANG}/{stem}.md",
        "pdf": f"{stem}.pdf",
        "source_sha256": sha256(text),
        "gaps": [{"marker": m, "count": n} for m, n in markers.items()],
        "citations": list(seen.values()),
        "headings": [f"{'#' * lvl} {t}" for lvl, t in headings(text)],
        "table_rows": table_rows(text),
    }


# --- validation -------------------------------------------------------------------------------

RO_WORDS = {"și", "în", "pentru", "care", "este", "sunt", "privind", "prin", "către", "dumneavoastră", "sau",
            "din", "cu", "pe", "la", "de", "ale", "unei", "unui", "acest", "această", "aceste", "datele",
            "conform", "potrivit", "precum", "dacă", "nu", "se", "vă", "ne", "mai", "fi", "fost", "vor", "poate",
            "pot", "astfel", "acestora", "noastră", "nostru", "noi", "într", "printr", "fără", "până", "după"}
EN_WORDS = {"the", "of", "and", "to", "in", "for", "with", "by", "on", "is", "are", "be", "you", "your", "we",
            "our", "or", "this", "that", "which", "any", "may", "will", "shall", "at", "from", "as", "an", "a",
            "it", "not", "if", "have", "has", "can", "must", "these", "their", "us"}
_URL = re.compile(r"(?:https?://|www\.)\S+|\S+@\S+\.\w+|\]\([^)]*\)")
_WORDS = re.compile(r"[^\W\d_]+(?:[-'][^\W\d_]+)*")


def _strip_known(s: str, keep: Iterable[str]) -> str:
    """Remove what may legitimately stay Romanian: gap markers, profile values (names, addresses),
    URLs and e-mails, cited act names."""
    s = GAP_MARKER_RE.sub(" ", s)
    s = _URL.sub(" ", s)
    for v in sorted(keep, key=len, reverse=True):
        if v:
            s = s.replace(v, " ")
    for c in reversed(citations(s)):
        s = s[:c.start] + " " + s[c.end:]
    return s


def _units(text: str) -> Iterable[str]:
    """Paragraphs, list items, headings and table cells."""
    for line in text.splitlines():
        line = line.strip()
        if not line or set(line) <= set("|-: "):
            continue
        if line.startswith("|"):
            yield from (c.strip() for c in line.strip("|").split("|") if c.strip())
        else:
            yield line


def romanian_leftovers(english: str, source: str, keep: Iterable[str] = ()) -> list[str]:
    """Text in the translation that obviously is still Romanian: a unit (paragraph, list item,
    heading, table cell) dominated by Romanian function words, or a line of the source copied
    unchanged that has Romanian function words and no English ones."""
    keep = [k for k in keep if isinstance(k, str) and len(k) > 2]
    found = []
    source_lines = {_norm(_strip_known(line, keep)) for line in _units(source)}
    for unit in _units(english):
        rest = _strip_known(unit, keep)
        words = [w.lower() for w in _WORDS.findall(rest)]
        ro = sum(1 for w in words if w in RO_WORDS)
        en = sum(1 for w in words if w in EN_WORDS)
        # copied from the source with Romanian function words and no English ones (an address or a name
        # copied as is — "Bulevardul Aviatorilor nr. 72, București" — is fine)
        copied = ro > 0 and en == 0 and sum(1 for w in words if len(w) > 1) >= 2 and _norm(rest) in source_lines
        if (ro >= 3 and ro > en) or copied:
            found.append(unit if len(unit) <= 100 else unit[:97] + "…")
    return found


def _flat(s: str) -> str:
    return _norm(re.sub(r"[*_>`]", " ", s))


def _has_gloss(english: str, c: Citation) -> bool:
    """An English gloss right after the act's first mention — 'Legea nr. 365/2002 (Law no. 365/2002 on
    electronic commerce)', also after its Romanian title ('… privind comerțul electronic (Law …)') —
    or the act named in parentheses after the English gloss ('the Civil Code (Codul civil)')."""
    line_end = english.find("\n", c.end)
    after = english[c.end: line_end if line_end != -1 else len(english)][:250]
    nxt = next((x for x in citations(after) if not x.eu), None)
    head = after[: nxt.start] if nxt else after
    depth, start = 0, None
    for j, ch in enumerate(head):
        if ch == "(":
            depth += 1
            if depth == 1:
                start = j + 1
        elif ch == ")" and depth:
            depth -= 1
            if depth == 0 and GLOSS_WORDS.search(head[start:j]):
                return True
    if depth and start is not None and GLOSS_WORDS.search(head[start:]):
        return True
    line_start = english.rfind("\n", 0, c.start) + 1
    before = english[line_start: c.start].rstrip().rstrip("„“\"'")
    if before.endswith("("):
        return bool(GLOSS_WORDS.search(before[:-1][-120:]))
    return False


def validate(english: str, source: str, keep: Iterable[str] = ()) -> list[str]:
    """Problems with ``english`` as a translation of ``source``; empty when it is acceptable."""
    errors: list[str] = []
    if not english.strip():
        return ["the English file is empty"]
    # 1. gap markers: every one kept verbatim, the same number of times; none added or translated
    want, got = gap_markers(source), gap_markers(english)
    for m in sorted(want):
        if got[m] < want[m]:
            errors.append(f"gap marker {m} appears {got[m]} time(s), the Romanian has {want[m]}: "
                          "keep every [DE COMPLETAT: …] marker verbatim, never fill or drop it")
    for m in sorted(got):
        if got[m] > want[m]:
            errors.append(f"gap marker {m} appears {got[m]} time(s), the Romanian has {want[m]}")
    translated = re.findall(r"\[(?:TO BE COMPLETED|TO COMPLETE|TO BE FILLED|TBC|TODO)[^\]]*\]", english, re.I)
    if translated:
        errors.append(f"translated gap marker(s) {', '.join(sorted(set(translated)))}: keep the Romanian "
                      "'[DE COMPLETAT: …]' form")
    # 2. the Romanian version prevails
    flat = _flat(english)
    if _flat(NOTICE) not in flat:
        errors.append(f"missing the notice (put it right under the title): {NOTICE}")
    else:
        first_h2 = re.search(r"^#{2,6}\s", english, re.M)
        if first_h2 and _flat(NOTICE) not in _flat(english[: first_h2.start()]):
            errors.append("the 'Romanian version prevails' notice must come right under the title, "
                          "before the first section")
    # 3. legal acts: Romanian national acts keep their official Romanian name, glossed on first use
    en_cites = citations(english)
    first: dict[str, Citation] = {}
    for c in en_cites:
        first.setdefault(c.key, c)
    for key, c in {c.key: c for c in reversed(citations(source))}.items():
        if c.eu:
            num = key.split(" ", 1)[1]
            if key not in first and not _eu_in_english(num).search(english):
                errors.append(f"EU act {c.text!r} is not cited (as 'Regulation (EU) {num}' or similar)")
            continue
        if key not in first:
            errors.append(f"legal act {c.text!r} must keep its official Romanian name (e.g. '{c.text}') "
                          "with an English gloss on first use")
        elif not _has_gloss(english, first[key]):
            errors.append(f"no English gloss on the first use of {first[key].text!r}: write e.g. "
                          f"'{first[key].text} (Law no. …)' — a parenthesis naming the act in English")
    # 4. structure
    src_h, en_h = headings(source), headings(english)
    if [lvl for lvl, _ in src_h] != [lvl for lvl, _ in en_h]:
        errors.append(f"heading structure differs: the Romanian has {len(src_h)} headings "
                      f"(levels {''.join(str(lvl) for lvl, _ in src_h)}), the English {len(en_h)} "
                      f"(levels {''.join(str(lvl) for lvl, _ in en_h)}); translate every heading, keep its level")
    if table_rows(source) != table_rows(english):
        errors.append(f"tables differ: the Romanian has {table_rows(source)} table rows, the English "
                      f"{table_rows(english)}; keep every table and row")
    # 5. untranslated Romanian
    left = romanian_leftovers(english, source, keep)
    if left:
        errors.append(f"{len(left)} passage(s) still in Romanian: " + " | ".join(left[:5]))
    return errors


def profile_values(profile: Any) -> list[str]:
    """String values of the profile (company name, address…): they stay as they are in English."""
    if isinstance(profile, dict):
        return [v for k, x in profile.items() if not str(k).startswith("_") for v in profile_values(x)]
    if isinstance(profile, list):
        return [v for x in profile for v in profile_values(x)]
    return [str(profile)] if isinstance(profile, str) else []


# --- state --------------------------------------------------------------------------------------

def versions(out: OutputDir, manifest: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """slug -> {"state": current | stale | missing | none, "entry": the ``en`` record or None}."""
    result = {}
    for slug, d in manifest.items():
        en = d.get(LANG)
        if not en:
            result[slug] = {"state": "none", "entry": None}
            continue
        src, target = out.root / d["file"], out.root / en["file"]
        if not target.exists():
            state = "missing"
        elif not src.exists() or sha256(src.read_text(encoding="utf-8")) != en.get("source_sha256"):
            state = "stale"
        else:
            state = "current"
        result[slug] = {"state": state, "entry": en}
    return result


def bundle_view(out: OutputDir, manifest: dict[str, Any]) -> dict[str, Any]:
    """The manifest as the English bundle sees it: current English versions only, English titles
    and PDFs."""
    view = {}
    for slug, v in versions(out, manifest).items():
        if v["state"] != "current":
            continue
        d, en = manifest[slug], v["entry"]
        view[slug] = {**{k: d.get(k) for k in ("document_type", "inventory_ids", "needs_legal_review", "gaps")},
                      "title": en["title"], "file": en["file"], "pdf": en["pdf"]}
    return view
