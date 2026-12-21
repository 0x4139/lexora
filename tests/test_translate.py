"""English output on request (#13): translation jobs, validation of the agent's translation, English
PDFs and bundle, manifest and report, staleness."""

import json
import re
import shutil

import pytest
from pypdf import PdfReader

import generate
import profile_set
import render
import report
import translate
from lexlib import TEMPLATES_DIR, i18n
from lexlib.templating import read_template
from lexlib.paths import OutputDir
from test_generate import manifest, shop

NOTICE = i18n.NOTICE


# --- a stand-in for the agent's translation -----------------------------------------------------

_PREFIX = re.compile(r"^(\s*(?:[-*+–]|\d+\.|>)\s+)")


def _kept(text, job, glossed):
    """What a faithful translation keeps from a piece of Romanian text, in order: gap markers verbatim,
    Romanian acts by their Romanian name (glossed on first use), EU acts by their English name."""
    acts = {c["key"]: c for c in job["citations"]}
    items = [(m.start(), m.group(0)) for m in i18n.GAP_MARKER_RE.finditer(text)]
    for c in i18n.citations(text):
        if c.eu:
            items.append((c.start, acts[c.key]["english"]))
        elif c.key in glossed:
            items.append((c.start, c.text))
        else:
            glossed.add(c.key)
            gloss = acts[c.key]["gloss"] or f"Romanian law {c.key}"
            items.append((c.start, f"{c.text} ({gloss})"))
    return " ".join(x for _, x in sorted(items))


def fake_translate(source: str, job: dict) -> str:
    """Line by line: headings keep their level, tables their rows and cells, lists their markers; the
    words become English; what must be kept is kept; the notice goes under the title."""
    glossed, lines = set(), []
    for n, line in enumerate(source.splitlines()):
        h = i18n.HEADING_RE.match(line)
        if not line.strip():
            lines.append("")
        elif h:
            words = job["document"].replace("-", " ").capitalize() if len(h.group(1)) == 1 else f"Section {n}"
            lines.append(f"{h.group(1)} {words} {_kept(line, job, glossed)}".rstrip())
            if len(h.group(1)) == 1 and not any(x.startswith("# ") for x in lines[:-1]):
                lines += ["", f"> {NOTICE}"]
        elif set(line.strip()) <= set("|-: "):
            lines.append(line)
        elif line.lstrip().startswith("|"):
            cells = line.strip().strip("|").split("|")
            lines.append("| " + " | ".join(f"Value {_kept(c, job, glossed)}".rstrip() if c.strip() else ""
                                           for c in cells) + " |")
        else:
            m = _PREFIX.match(line)
            lines.append(f"{m.group(1) if m else ''}This is the English text of the clause. "
                         f"{_kept(line, job, glossed)}".rstrip())
    return "\n".join(lines) + "\n"


def jobs_of(out):
    return {j["document"]: j for j in json.loads((out.work / i18n.JOBS_FILE).read_text())["jobs"]}


def write_translations(out, jobs, translate_fn=fake_translate):
    for j in jobs.values():
        target = out.root / j["target"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(translate_fn((out.root / j["source"]).read_text(), j), encoding="utf-8")


@pytest.fixture(scope="module")
def english(tmp_path_factory):
    """Romanian documents generated for the shop, then English on request: prepare, translate, check,
    render, report."""
    out = shop(tmp_path_factory.mktemp("en"))
    assert generate.main(["--out", str(out.root)]) == 0
    assert render.main(["--out", str(out.root)]) == 0
    ro_pdfs = {p.name: p.stat().st_mtime_ns for p in out.root.glob("*.pdf")}
    assert generate.main(["--out", str(out.root), "--lang", "en"]) == 0
    jobs = jobs_of(out)
    write_translations(out, jobs)
    assert translate.main(["check", "--out", str(out.root)]) == 0
    assert render.main(["--out", str(out.root)]) == 0
    assert report.main(["--out", str(out.root)]) == 0
    return out, jobs, ro_pdfs


def copy_of(english, tmp_path):
    out = OutputDir.at(tmp_path / "legal")
    shutil.copytree(english[0].root, out.root)
    return out


# --- jobs ---------------------------------------------------------------------------------------

def test_prepare_lists_one_job_per_generated_document(english):
    out, jobs, _ = english
    docs = manifest(out)
    assert set(jobs) == set(docs)
    data = json.loads((out.work / i18n.JOBS_FILE).read_text())
    assert data["notice"] == NOTICE and data["rules"] and data["terms"]["persoană împuternicită"] == "processor"
    for slug, j in jobs.items():
        assert j["source"] == docs[slug]["file"]
        assert j["target"] == f"md/en/{slug}.md" and j["pdf"] == f"{slug}.pdf"
        source = (out.root / j["source"]).read_text()
        assert {g["marker"]: g["count"] for g in j["gaps"]} == dict(i18n.gap_markers(source))
        assert len(j["headings"]) == len(i18n.headings(source))
    legal = jobs["legal-notice"]
    assert {"marker": "[DE COMPLETAT: contact.phone]", "count": 1} in legal["gaps"]
    acts = {c["key"]: c for c in jobs["cookie-policy"]["citations"]}
    assert acts["Legea 506/2004"]["keep_romanian_name"] is True
    assert acts["Legea 506/2004"]["gloss"].startswith("Law no. 506/2004")
    assert acts["EU 2016/679"] == {**acts["EU 2016/679"], "keep_romanian_name": False,
                                   "english": "Regulation (EU) 2016/679"}


def test_generate_lang_en_needs_the_romanian_documents(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    assert generate.main(["--out", str(out.root), "--lang", "en"]) == 1


def test_citations_are_recognised_in_their_romanian_forms():
    text = ("art. 5 din Legea nr. 365/2002 și art. 6 din Legii 365/2002; Ordonanța de urgență a Guvernului nr. "
            "34/2014, OUG nr. 34/2014; Ordonanței Guvernului nr. 38/2015; Hotărârea Guvernului nr. 947/2000; "
            "Ordinul ANPC nr. 449/2022; Legii contabilității nr. 82/1991; Codului civil; Codul de procedură civilă; "
            "Regulamentului (UE) 2016/679; Decizia de punere în aplicare (UE) 2021/914; Directiva 2011/93/UE; "
            "Legea aplicabilă este legea română.")
    keys = [c.key for c in i18n.citations(text)]
    assert keys == ["Legea 365/2002", "Legea 365/2002", "OUG 34/2014", "OUG 34/2014", "OG 38/2015", "HG 947/2000",
                    "Ordinul 449/2022", "Legea 82/1991", "Codul civil", "Codul de procedură civilă", "EU 2016/679",
                    "EU 2021/914", "EU 2011/93"]
    glossary = i18n.load_glossary()["acts"]
    template_keys = {c.key for p in TEMPLATES_DIR.glob("*.md") for c in i18n.citations(read_template(p).body)}
    assert template_keys - set(glossary) <= {"Legea 36/2023", "EU 2026/1744"}, "gloss the acts the templates cite"


# --- English Markdown and PDFs --------------------------------------------------------------------

def test_english_markdown_and_pdfs_next_to_the_romanian_ones(english):
    out, _, ro_pdfs = english
    docs = manifest(out)
    for slug, d in docs.items():
        en = d["en"]
        assert en["file"] == f"md/en/{slug}.md" and (out.root / en["file"]).exists()
        assert en["pdf"] == f"{slug}.pdf" and (out.root / en["pdf"]).parent == out.root
        assert (out.root / d["pdf"]).exists()  # the Romanian PDF is still there
        assert en["source_sha256"] == i18n.sha256((out.root / d["file"]).read_text())
        text = " ".join(p.extract_text() for p in PdfReader(out.root / en["pdf"]).pages)
        assert "Romanian version prevails" in re.sub(r"\s+", " ", text), slug
        assert ("Internal document" in text) == (d["document_type"] == "internal"), slug
    assert docs["privacy-policy"]["en"]["pdf"] == "privacy-policy.pdf"
    # rendering English did not touch the Romanian PDFs
    assert all((out.root / name).stat().st_mtime_ns == mtime for name, mtime in ro_pdfs.items()
               if name != "all-documents.pdf")


def test_english_bundle(english):
    out, _, _ = english
    docs = manifest(out)
    reader = PdfReader(out.root / i18n.BUNDLE)
    front = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in reader.pages[:4]))
    assert "LEGAL DOCUMENTS (ENGLISH VERSION)" in front.upper() and "DANTE INTERNATIONAL SA" in front
    assert "Pagina" not in front and re.search(r"Page \d+ of \d+", " ".join(p.extract_text() for p in reader.pages))
    assert "Contents" in front and "Public documents" in front and "Internal documents" in front
    assert "Romanian version prevails" in front
    outline = [o.title for o in reader.outline if not isinstance(o, list)]
    assert outline[0] == "Contents"
    assert {t.removesuffix(" (Internal document)") for t in outline[1:]} == {d["en"]["title"] for d in docs.values()}
    n_docs = sum(len(PdfReader(out.root / d["en"]["pdf"]).pages) for d in docs.values())
    assert 2 <= len(reader.pages) - n_docs <= 4
    assert (out.root / "all-documents.pdf").exists()  # the Romanian bundle stays


def test_gaps_survive_translation_and_stay_highlighted(english):
    out, _, _ = english
    docs = manifest(out)
    en_md = (out.root / docs["legal-notice"]["en"]["file"]).read_text()
    assert "[DE COMPLETAT: contact.phone]" in en_md
    text = " ".join(p.extract_text() for p in PdfReader(out.root / docs["legal-notice"]["en"]["pdf"]).pages)
    assert "DE COMPLETAT: contact.phone" in text
    for d in docs.values():
        assert i18n.gap_markers((out.root / d["en"]["file"]).read_text()) == \
            i18n.gap_markers((out.root / d["file"]).read_text())


def test_report_lists_the_english_versions(english):
    out, _, _ = english
    md = (out.work / "compliance-report.md").read_text()
    section = md.split("## English versions", 1)[1]
    docs = manifest(out)
    assert f"{len(docs)} of the {len(docs)} generated documents have a current English translation" in section
    for d in docs.values():
        assert d["en"]["pdf"] in section


# --- validation: what the checker rejects ----------------------------------------------------------

LEGAL_RO = """# Informații despre companie

Site-ul este operat de **DANTE INTERNATIONAL SA**, potrivit Legea nr. 365/2002 privind comerțul electronic.

## Date de contact

| | |
|---|---|
| Telefon | [DE COMPLETAT: contact.phone] |
| E-mail | office@magazin-exemplu.ro |

Datele sunt prelucrate conform Regulamentului (UE) 2016/679 (GDPR) și Legea nr. 365/2002.
"""

LEGAL_EN = f"""# Company information

{NOTICE}

The Site is operated by **DANTE INTERNATIONAL SA**, in accordance with Legea nr. 365/2002 privind comerțul \
electronic (Law no. 365/2002 on electronic commerce).

## Contact details

| | |
|---|---|
| Telephone | [DE COMPLETAT: contact.phone] |
| E-mail | office@magazin-exemplu.ro |

The data is processed in accordance with Regulation (EU) 2016/679 (GDPR) and Legea nr. 365/2002.
"""


def test_a_faithful_translation_passes():
    assert i18n.validate(LEGAL_EN, LEGAL_RO, ["DANTE INTERNATIONAL SA"]) == []
    # the English gloss may also come first, with the Romanian name in parentheses
    alt = LEGAL_EN.replace("Legea nr. 365/2002 privind comerțul electronic (Law no. 365/2002 on electronic commerce)",
                           "the Law on electronic commerce (Legea nr. 365/2002)")
    assert i18n.validate(alt, LEGAL_RO, ["DANTE INTERNATIONAL SA"]) == []


@pytest.mark.parametrize("change, expected", [
    (("[DE COMPLETAT: contact.phone]", "+40 21 000 0000"), "gap marker [DE COMPLETAT: contact.phone] appears 0"),
    (("| Telephone | [DE COMPLETAT: contact.phone] |", "| Telephone | |"), "appears 0 time(s)"),
    (("[DE COMPLETAT: contact.phone]", "[TO BE COMPLETED: contact.phone]"), "translated gap marker"),
    ((NOTICE, ""), "missing the notice"),
    ((f"\n{NOTICE}\n", "\n"), "missing the notice"),
    (("Legea nr. 365/2002", "Law no. 365/2002"), "must keep its official Romanian name"),
    ((" (Law no. 365/2002 on electronic commerce)", ""), "no English gloss on the first use"),
    (("Regulation (EU) 2016/679 (GDPR)", "the GDPR"), "EU act"),
    (("## Contact details\n", ""), "heading structure differs"),
    (("| E-mail | office@magazin-exemplu.ro |\n", ""), "tables differ"),
    (("The data is processed in accordance with Regulation (EU) 2016/679 (GDPR) and Legea nr. 365/2002.",
      "Datele sunt prelucrate conform Regulation (EU) 2016/679 și Legea nr. 365/2002, pentru care este necesar."),
     "still in Romanian"),
    (("## Contact details", "## Date de contact"), "still in Romanian"),
])
def test_the_checker_rejects(change, expected):
    bad = LEGAL_EN.replace(*change)
    assert bad != LEGAL_EN
    errors = i18n.validate(bad, LEGAL_RO, ["DANTE INTERNATIONAL SA"])
    assert any(expected in e for e in errors), errors


def test_notice_must_come_under_the_title():
    moved = LEGAL_EN.replace(f"{NOTICE}\n\n", "") + f"\n{NOTICE}\n"
    assert any("right under the title" in e for e in i18n.validate(moved, LEGAL_RO))


@pytest.mark.parametrize("damage", ["fill", "drop", "notice"])
def test_check_rejects_a_bad_translation_and_records_nothing(english, tmp_path, capsys, damage):
    out = copy_of(english, tmp_path)
    docs = manifest(out)
    en = docs["legal-notice"]["en"]
    path = out.root / en["file"]
    text = path.read_text()
    if damage == "fill":
        text = text.replace("[DE COMPLETAT: contact.phone]", "+40 21 000 0000")
    elif damage == "drop":
        text = text.replace("[DE COMPLETAT: contact.phone]", "")
    else:
        text = text.replace(NOTICE, "")
    path.write_text(text)
    capsys.readouterr()
    assert translate.main(["check", "--out", str(out.root), "--only", "legal-notice"]) == 1
    result = json.loads(capsys.readouterr().out)
    assert set(result["invalid"]) == {"legal-notice"}
    assert "en" not in manifest(out)["legal-notice"]
    assert not (out.root / en["pdf"]).exists()  # no English PDF for an invalid translation
    assert render.main(["--out", str(out.root)]) == 0
    bundle = [o.title for o in PdfReader(out.root / i18n.BUNDLE).outline if not isinstance(o, list)]
    assert en["title"] not in bundle and len(bundle) == len(docs)  # Contents + the other documents


def test_check_reports_missing_translations(english, tmp_path, capsys):
    out = copy_of(english, tmp_path)
    assert translate.main(["prepare", "--out", str(out.root), "--only", "cookie-policy"]) == 0
    (out.root / "md/en/cookie-policy.md").unlink()
    capsys.readouterr()
    assert translate.main(["check", "--out", str(out.root)]) == 1
    assert json.loads(capsys.readouterr().out)["missing"] == ["cookie-policy"]


# --- re-runs --------------------------------------------------------------------------------------

def test_english_version_goes_stale_when_the_romanian_changes(english, tmp_path, capsys):
    out = copy_of(english, tmp_path)
    old_en_pdf = (out.root / "legal-notice.pdf").stat().st_mtime_ns
    profile_set.main(["contact.phone=+40 21 000 0000", "--out", str(out.root)])
    capsys.readouterr()
    assert generate.main(["--out", str(out.root), "--only", "legal-notice"]) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["english_outdated"] == ["legal-notice"]
    assert manifest(out)["legal-notice"]["en"]  # kept, but stale
    assert render.main(["--out", str(out.root)]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["english"]["skipped"] == {"legal-notice": "stale"}
    assert (out.root / "legal-notice.pdf").stat().st_mtime_ns == old_en_pdf  # not re-rendered from stale text
    assert "legal-notice" not in result["english"]["bundle"]["documents"]
    # only the stale document is prepared again; translating it brings it back
    assert generate.main(["--out", str(out.root), "--lang", "en"]) == 0
    jobs = jobs_of(out)
    assert set(jobs) == {"legal-notice"} and jobs["legal-notice"]["reason"] == "stale"
    assert "[DE COMPLETAT: contact.phone]" not in {g["marker"] for g in jobs["legal-notice"]["gaps"]}
    write_translations(out, jobs)
    assert translate.main(["check", "--out", str(out.root)]) == 0
    capsys.readouterr()
    assert render.main(["--out", str(out.root)]) == 0
    result = json.loads(capsys.readouterr().out)
    assert [r["document"] for r in result["english"]["rendered"]] == ["legal-notice"]
    assert "legal-notice" in result["english"]["bundle"]["documents"]
    assert report.main(["--out", str(out.root)]) == 0


def test_english_files_go_with_a_document_that_no_longer_applies(english, tmp_path):
    out = copy_of(english, tmp_path)
    en = manifest(out)["withdrawal-form"]["en"]
    assert (out.root / en["file"]).exists() and (out.root / en["pdf"]).exists()
    profile_set.main(["business.b2c=false", "--out", str(out.root)])
    import assess
    assess.main(["--out", str(out.root)])
    assert generate.main(["--out", str(out.root)]) == 0
    assert "withdrawal-form" not in manifest(out)
    assert not (out.root / en["file"]).exists() and not (out.root / en["pdf"]).exists()
