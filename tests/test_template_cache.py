"""Run-time templates (#12): the template cache in legal/.lexora/templates/, its checks, reuse and review flag."""

import json
import shutil
from pathlib import Path

import pytest
from pypdf import PdfReader

import generate
import intake
import render
import report
import template_check
from lexlib import TEMPLATES_DIR, scope
from lexlib import fields as reg
from lexlib import template_check as tc
from lexlib.paths import OutputDir
from test_generate import B2C_SHOP, manifest, shop, statuses

CACHE_FIXTURE = Path(__file__).parent / "data" / "template_cache"
SLUG = "gift-card-terms"  # 086 Gift Card Terms: in scope, no bundled template


@pytest.fixture(scope="module")
def base(tmp_path_factory):
    """The b2c shop that also sells gift cards, assessed, nothing generated yet."""
    out = shop(tmp_path_factory.mktemp("cache"), answers=[*B2C_SHOP, "business.gift_cards=true"])
    assert statuses(out)["086"] == "REQUIRED"
    return out


@pytest.fixture
def out(base, tmp_path):
    copy = OutputDir.at(tmp_path / "legal")
    shutil.copytree(base.root, copy.root)
    return copy


def install(out, text=None, fields=True):
    """Put the fixture template (or ``text``) in the project's cache, with its sources note and fields file."""
    cache = scope.cache_dir(out.work)
    (cache / "sources").mkdir(parents=True, exist_ok=True)
    shutil.copy(CACHE_FIXTURE / "sources" / f"{SLUG}.md", cache / "sources" / f"{SLUG}.md")
    if fields:
        shutil.copy(CACHE_FIXTURE / "fields.yaml", cache / "fields.yaml")
    path = cache / f"{SLUG}.md"
    path.write_text(text if text is not None else (CACHE_FIXTURE / f"{SLUG}.md").read_text(encoding="utf-8"),
                    encoding="utf-8")
    return path


def run_json(fn, argv, capsys):
    capsys.readouterr()
    code = fn(argv)
    captured = capsys.readouterr()
    return code, (json.loads(captured.out) if captured.out.strip() else None), captured.err


# --- the checker ---------------------------------------------------------------------------------

def test_bundled_templates_pass_the_checks():
    """The checker accepts the bundled set (it is usable on bundled templates too)."""
    registry = reg.load_registry()
    for p in sorted(TEMPLATES_DIR.iterdir()):
        res = tc.check(p, registry)
        assert not res.runtime
        # unregistered placeholders of bundled templates are tests/test_intake.py's concern (catalog/fields.yaml)
        assert [x for x in res.problems if x["check"] != "placeholders"] == [], p.name


def test_valid_cached_template_passes(out, capsys):
    path = install(out)
    code, result, _ = run_json(template_check.main, [str(path)], capsys)
    assert code == 0 and result["ok"]
    (t,) = result["templates"]
    assert t["slug"] == SLUG and t["runtime_template"] and t["problems"] == []
    assert result["fields_file"]["ok"]
    # with no path, the whole cache is checked
    code, result, _ = run_json(template_check.main, ["--out", str(out.root)], capsys)
    assert code == 0 and [t["slug"] for t in result["templates"]] == [SLUG]


FIXTURE = (CACHE_FIXTURE / f"{SLUG}.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("name, text, fields, check, needle", [
    ("unknown placeholder", FIXTURE.replace("{{ site.url }}", "{{ site.url }} {{ gift_cards.secret_code }}"), True,
     "placeholders", "gift_cards.secret_code"),
    ("new placeholders not registered", FIXTURE, False, "placeholders", "gift_cards.validity_months"),
    ("cedilla diacritics", FIXTURE.replace("Societatea", "Societăţii").replace("și", "şi"), True,
     "diacritics", "ş"),
    ("front matter not closed", FIXTURE.replace("last_legal_check: 2026-12-21\n---\n", "last_legal_check: 2026-12-21\n"),
     True, "front_matter", "not closed"),
    ("front matter not YAML", FIXTURE.replace('inventory_ids: ["086"]', 'inventory_ids: ["086"'), True,
     "front_matter", "not valid YAML"),
    ("no front matter", FIXTURE.split("---\n", 2)[2], True, "front_matter", "No YAML front matter"),
    ("missing sources", FIXTURE.split("sources:\n", 1)[0] + "last_legal_check: 2026-12-21\n---\n"
     + FIXTURE.split("---\n", 2)[2], True, "front_matter", "sources"),
    ("source without date", FIXTURE.replace("    retrieved: 2026-12-21\n", "", 1), True, "sources", "retrieved"),
    ("unquoted inventory id", FIXTURE.replace('inventory_ids: ["086"]', "inventory_ids: [071]"), True,
     "inventory_ids", "not a quoted string"),
    ("unknown inventory id", FIXTURE.replace('"086"', '"999"'), True, "inventory_ids", "999"),
    ("slug differs from file name", FIXTURE.replace(f"slug: {SLUG}", "slug: gift-cards"), True,
     "front_matter", "name the file gift-cards.md"),
    ("method call", FIXTURE.replace("{{ company.legal_name }}", "{{ company.legal_name.upper() }}"), True,
     "jinja", "calls"),
    ("private attribute", FIXTURE.replace("{{ company.cui }}", "{{ company.__class__ }}"), True, "jinja", "__class__"),
    ("include", FIXTURE + "{% include 'x.md' %}\n", True, "jinja", "include"),
    ("filter other than default", FIXTURE.replace("{{ site.name }}", "{{ site.name | upper }}"), True,
     "jinja", "upper"),
    ("syntax error", FIXTURE.replace("{% endif %}\n## Contact", "\n## Contact"), True, "jinja", "syntax"),
    ("render error", FIXTURE.replace("{{ gift_cards.validity_months }}", "{{ gift_cards.validity_months + 'x' }}"),
     True, "render", "fails"),
    ("raw Jinja left in output", FIXTURE + "{% raw %}{{ company.cui }}{% endraw %}\n", True, "render", "{{"),
])
def test_invalid_cached_template_is_rejected_with_clear_problems(out, capsys, name, text, fields, check, needle):
    path = install(out, text, fields=fields)
    code, result, _ = run_json(template_check.main, [str(path)], capsys)
    assert code == 1 and not result["ok"]
    problems = result["templates"][0]["problems"]
    assert any(p["check"] == check and needle in p["message"] for p in problems), (name, problems)

    # generate.py refuses to use it, says why, and writes nothing
    code, printed, err = run_json(generate.main, ["--out", str(out.root)], capsys)
    assert code == 1 and printed is None
    assert "Refusing to generate" in err and str(path) in err and f"[{check}]" in err
    assert not (out.work / "generated.json").exists()


def test_unreadable_cached_template_does_not_break_the_other_stages(out):
    install(out, FIXTURE.replace("last_legal_check: 2026-12-21\n---\n", "last_legal_check: 2026-12-21\n"))
    assert SLUG not in scope.template_index(out.work)  # left out until fixed; generate.py refuses meanwhile
    assert intake.run(out)["documents"]
    assert generate.main(["--out", str(out.root)]) == 1


def test_bad_project_fields_file_is_rejected(out, capsys):
    install(out)
    fields = scope.cache_dir(out.work) / "fields.yaml"
    fields.write_text(fields.read_text(encoding="utf-8")
                      + "  contact.email:\n    group: contact\n    question: Redefined\n"
                      + "  gift_cards.code_format:\n    group: nowhere\n", encoding="utf-8")
    code, result, _ = run_json(template_check.main, ["--out", str(out.root)], capsys)
    assert code == 1
    messages = " ".join(p["message"] for p in result["fields_file"]["problems"])
    assert "contact.email is already in catalog/fields.yaml" in messages
    assert "group 'nowhere'" in messages and "add the question" in messages
    code, _, err = run_json(generate.main, ["--out", str(out.root)], capsys)
    assert code == 1 and "fields.yaml" in err


# --- generation from the cache ---------------------------------------------------------------------

def test_cached_template_is_generated_flagged_and_reused(out, capsys):
    # before: 086 is applicable but has no template, so the agent is told to find one
    code, printed, _ = run_json(generate.main, ["--out", str(out.root)], capsys)
    assert code == 0
    assert "086" in {i for x in printed["no_template"] for i in x["inventory_ids"]}
    assert any("Documents without a template" in n for n in printed["notes"])

    path = install(out)
    code, printed, _ = run_json(generate.main, ["--out", str(out.root)], capsys)
    assert code == 0
    assert "086" not in {i for x in printed.get("no_template", []) for i in x["inventory_ids"]}
    g = printed["generated"][SLUG]
    assert g["inventory_ids"] == ["086"] and g["needs_legal_review"] == ["086"]
    assert g["runtime_template"] == str(path)
    assert any("run-time templates" in n and SLUG in n for n in printed["notes"])
    d = manifest(out)[SLUG]
    assert d["runtime_template"] is True and d["template"] == str(path)
    assert d["needs_legal_review"] == ["086"] and d["statuses"] == {"086": "REQUIRED"}
    assert d["last_legal_check"] == "2026-12-21" and len(d["sources"]) == 3
    assert d["pdf"] == "termeni-si-conditii-privind-cardurile-cadou.pdf"
    text = (out.root / d["file"]).read_text(encoding="utf-8")
    assert "DANTE INTERNATIONAL SA" in text and "office@magazin-exemplu.ro" in text
    assert "[DE COMPLETAT: gift_cards.values]" in text and "Dreptul de retragere" in text
    assert "{{" not in text and "{%" not in text
    # bundled documents are not flagged
    assert not manifest(out)["legal-notice"].get("runtime_template")
    assert manifest(out)["legal-notice"]["needs_legal_review"] == []

    # the new fields are asked at intake, like any other (registered in the cache's fields.yaml)
    result = intake.run(out)
    asked = {q["field"] for g in result["questions"] for q in g["questions"]}
    asked |= {p["field"] for p in result["pending"]}
    assert {"gift_cards.values", "gift_cards.validity_months"} <= asked
    assert not set(result["not_asked"].get("unregistered", [])) & {"gift_cards.values", "gift_cards.validity_months"}

    # the compliance report and the bundle show the review flag
    assert render.main(["--out", str(out.root)]) == 0
    assert report.main(["--out", str(out.root)]) == 0
    md = (out.work / "compliance-report.md").read_text(encoding="utf-8")
    section = md.split("## Documents from run-time templates — NEEDS_LEGAL_REVIEW", 1)[1].split("\n## ", 1)[0]
    assert "Termeni și condiții privind cardurile cadou" in section and "086" in section
    assert "https://legislatie.just.ro/Public/DetaliiDocument/88290" in section and "2026-12-21" in section
    assert "legal/.lexora/templates/gift-card-terms.md" in section
    assert "NEEDS_LEGAL_REVIEW: 1 document(s) generated from run-time templates" in md
    row = next(l for l in md.splitlines() if l.startswith("| Termeni și condiții privind cardurile cadou |")
               and ".pdf" in l)
    assert "legal review: 086" in row and "run-time template" in row
    pdf = " ".join(p.extract_text() for p in PdfReader(out.root / "compliance-report.pdf").pages)
    assert "Documents from run-time templates" in pdf
    cover = " ".join(p.extract_text() for p in PdfReader(out.root / "all-documents.pdf").pages[:3])
    assert "cardurile cadou" in cover and "revizuire juridică" in cover

    # second run: the cache is used as it is (nothing to search for), the template file is untouched
    before = path.stat().st_mtime_ns
    code, printed, _ = run_json(generate.main, ["--out", str(out.root)], capsys)
    assert code == 0
    assert printed["generated"][SLUG]["runtime_template"] == str(path)
    assert "086" not in {i for x in printed.get("no_template", []) for i in x["inventory_ids"]}
    assert path.stat().st_mtime_ns == before
    # --only regenerates it with the same flag
    code, printed, _ = run_json(generate.main, ["--out", str(out.root), "--only", SLUG], capsys)
    assert code == 0 and printed["generated"][SLUG]["needs_legal_review"] == ["086"]
    assert manifest(out)[SLUG]["runtime_template"] is True


def test_scope_prefers_the_cache_and_flags_its_documents(out):
    install(out)
    index = scope.template_index(out.work)
    assert index[SLUG] == scope.cache_dir(out.work) / f"{SLUG}.md"
    sel = scope.select(scope.load_assessment(out.work), index, out.work)
    doc = next(d for d in sel.documents if d.slug == SLUG)
    assert doc.runtime_template and doc.needs_legal_review == ["086"]
    assert all(not d.runtime_template for d in sel.documents if d.slug != SLUG)
    assert "086" not in {i for x in sel.no_template for i in x["inventory_ids"]}
