"""The bundled templates on real profiles (#11): a B2C online shop and a B2B SaaS, each with a complete
answer set (fixtures/profiles/<name>/answers.yaml), run end to end through the CLI scripts.

Covers: every applicable document generates and renders with no Jinja error; every placeholder is in
the conventions vocabulary with an intake or derivation rule; conditional sections switch between
contrasting profiles; output hygiene (no raw Jinja, cedillas, Python reprs, broken tables or bullets);
the sources files' legal-review points reach the compliance report; Romanian processor purposes.
"""

import contextlib
import io
import json
import re
import shutil
from pathlib import Path

import pytest
import yaml
from pypdf import PdfReader

import anaf
import assess
import generate
import intake
import profile_set
import render
import report
import scan_code
from lexlib import TEMPLATES_DIR
from lexlib import fields as reg
from lexlib import profile as prof
from lexlib import sources as src
from lexlib import template_fields as tf
from lexlib.paths import OutputDir
from lexlib.templating import find_gaps, read_template
from test_intake import conventions_placeholders

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "fixtures" / "profiles"
TEMPLATE_PATHS = sorted(p for p in TEMPLATES_DIR.iterdir() if p.suffix in (".md", ".j2"))
ALL_SLUGS = sorted(read_template(p).slug for p in TEMPLATE_PATHS if p.suffix == ".md")


# --- running a fixture profile through the CLI ------------------------------------------------

def load_spec(name):
    return yaml.safe_load((PROFILES / name / "answers.yaml").read_text(encoding="utf-8"))


def cli_json(fn, argv):
    """Run a script's main() as the CLI does; return the JSON it prints."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert fn(argv) == 0, (fn.__module__, argv)
    return json.loads(buf.getvalue())


def run_profile(root, name):
    """scan_code.py, anaf.py (recorded response), profile_set.py, assess.py, intake.py, generate.py,
    render.py, report.py: what the agent runs, in order."""
    spec = load_spec(name)
    out = OutputDir.at(root / "legal").ensure()
    o = ["--out", str(out.root)]
    cli_json(scan_code.main, [str(ROOT / spec["codebase"]), *o])
    recorded = json.loads((PROFILES / name / "anaf.json").read_text(encoding="utf-8"))
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(anaf, "fetch", lambda cui, **_: recorded)
        cli_json(anaf.main, [str(spec["cui"]), *o])
    answers = [f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in spec["answers"].items()]
    cli_json(profile_set.main, [*answers, *o])
    cli_json(assess.main, o)
    questions = cli_json(intake.main, [*o, "--skip", ",".join(spec.get("skip") or [])])
    generated = cli_json(generate.main, o)
    cli_json(render.main, o)
    cli_json(report.main, o)
    return {"out": out, "spec": spec, "intake": questions, "generated": generated,
            "manifest": json.loads((out.work / "generated.json").read_text()),
            "assessment": json.loads((out.work / "assessment.json").read_text())}


def every_template(run, root):
    """A copy of the run with every bundled template generated, even those the profile doesn't need."""
    out = OutputDir.at(root / "legal")
    shutil.copytree(run["out"].root, out.root)
    assert generate.main(["--out", str(out.root), "--only", ",".join(ALL_SLUGS)]) == 0
    return out


@pytest.fixture(scope="module")
def shop(tmp_path_factory):
    return run_profile(tmp_path_factory.mktemp("shop"), "shop")


@pytest.fixture(scope="module")
def saas(tmp_path_factory):
    return run_profile(tmp_path_factory.mktemp("saas"), "saas")


def md(run, slug):
    return (run["out"].root / run["manifest"][slug]["file"]).read_text(encoding="utf-8")


def variant(run, tmp_path, answers, only):
    """The run with some answers changed and ``only`` regenerated, as the agent does after a new answer."""
    out = OutputDir.at(tmp_path / "legal")
    shutil.copytree(run["out"].root, out.root)
    assert profile_set.main([*answers, "--out", str(out.root)]) == 0
    assert generate.main(["--out", str(out.root), "--only", ",".join(only)]) == 0
    manifest = json.loads((out.work / "generated.json").read_text())
    return {slug: (out.root / manifest[slug]["file"]).read_text(encoding="utf-8") for slug in only}


# --- the two profiles generate end to end -----------------------------------------------------

@pytest.mark.parametrize("name", ["shop", "saas"])
def test_answer_set_is_complete(name, request):
    run = request.getfixturevalue(name)
    assert run["intake"]["questions"] == [] and run["intake"]["pending"] == [], "the answer set misses fields"
    assert run["assessment"]["missing_fields"] == {}, "assessment questions left unanswered"
    assert not [e["id"] for e in run["assessment"]["entries"] if e["status"] == "NEEDS_VERIFICATION"]
    assert "waiting" not in run["generated"]
    # answers are the user's; ANAF and the scan filled the rest
    provenance = prof.load(run["out"].profile)["_provenance"]
    assert provenance["company.legal_name"] == "observed:anaf" and provenance["business.b2c"] == "user-provided"


@pytest.mark.parametrize("name,expected,excluded", [
    ("shop", {"legal-notice", "terms-and-conditions", "terms-of-sale", "withdrawal-information", "withdrawal-form",
              "returns-refunds", "shipping-delivery", "legal-guarantee", "consumer-disputes", "privacy-policy",
              "cookie-policy", "newsletter-notice", "accessibility-statement", "ai-transparency",
              "vulnerability-disclosure", "ropa", "dpa", "dsar-procedure", "data-breach-procedure", "retention-policy"},
     {"saas-terms", "subscription-terms", "platform-business-terms", "review-moderation-policy"}),
    ("saas", {"legal-notice", "terms-and-conditions", "saas-terms", "subscription-terms", "acceptable-use",
              "privacy-policy", "cookie-policy", "ai-transparency", "vulnerability-disclosure", "ropa", "dpa",
              "dsar-procedure", "data-breach-procedure", "retention-policy"},
     {"withdrawal-information", "withdrawal-form", "shipping-delivery", "legal-guarantee", "newsletter-notice",
      "platform-business-terms", "review-moderation-policy"}),
])
def test_applicable_documents_generate_and_render(name, expected, excluded, request):
    run = request.getfixturevalue(name)
    out, docs = run["out"], run["manifest"]
    assert expected <= set(docs), expected - set(docs)
    assert not excluded & set(docs)
    registry = reg.load_registry()
    for slug, d in docs.items():
        text = (out.root / d["file"]).read_text(encoding="utf-8")
        assert text.startswith("# "), slug
        assert (out.root / d["pdf"]).stat().st_size > 2000, slug
        # complete answers: the only gaps left are the DPA's per-contract fields (counterparty, annex II)
        for g in d["gaps"]:
            assert (registry.entry(g) or {}).get("source") == "per_contract", (slug, g)
    assert (out.root / "all-documents.pdf").exists() and (out.root / "compliance-report.pdf").exists()


@pytest.mark.parametrize("name", ["shop", "saas"])
def test_security_txt_is_generated_with_the_vulnerability_policy(name, request):
    run = request.getfixturevalue(name)
    d = run["manifest"]["vulnerability-disclosure"]
    assert d["companions"] == [{"file": "security.txt", "gaps": []}]
    text = (run["out"].root / "security.txt").read_text(encoding="utf-8")
    site = run["spec"]["answers"]["site.url"]
    assert f"Policy: {site}/politica-de-divulgare-a-vulnerabilitatilor" in text
    assert re.search(r"^Contact: mailto:securitate@", text, re.M)
    assert re.search(r"^Expires: \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$", text, re.M)
    assert text.count("Expires:") == 1 and "{#" not in text and "slug:" not in text


def test_security_txt_goes_with_its_document(shop, tmp_path):
    out = OutputDir.at(tmp_path / "legal")
    shutil.copytree(shop["out"].root, out.root)
    profile_set.main(["security.expires=", "--out", str(out.root)])
    assert generate.main(["--out", str(out.root), "--only", "vulnerability-disclosure"]) == 0
    assert "[DE COMPLETAT: security.expires]" in (out.root / "security.txt").read_text()
    report.main(["--out", str(out.root)])
    gaps = (out.work / "compliance-report.md").read_text().split("## Values to complete", 1)[1]
    assert "`security.expires`" in gaps and "(in security.txt)" in gaps
    profile_set.main(["business.b2c=false", "--out", str(out.root)])  # still applicable: kept
    generate.main(["--out", str(out.root)])
    assert (out.root / "security.txt").exists()
    manifest = json.loads((out.work / "generated.json").read_text())
    generate._remove(out, manifest["vulnerability-disclosure"], keep=None)
    assert not (out.root / "security.txt").exists()


# --- placeholder coverage ---------------------------------------------------------------------

def test_every_template_placeholder_is_in_the_vocabulary_with_an_intake_or_derivation_rule():
    """CONVENTIONS.md lists it, catalog/fields.yaml says how intake obtains it: a question (asked at
    intake, or filled from ANAF / the scan first), a derivation rule, the generator, or the contract."""
    vocabulary = conventions_placeholders()
    registry = reg.load_registry()
    problems = {}
    for path in TEMPLATE_PATHS:
        for ref in tf.extract_file(path).refs:
            p = ref.path
            in_vocabulary = (p in vocabulary or f"{p}[]" in vocabulary or p.removesuffix("[]") in vocabulary
                             or (p.startswith("signals.") and "." not in p.split(".", 1)[1]))  # signals.<category>
            entry = registry.entry(p)
            if "[]" in p and entry is not None and not entry.get("question"):  # scalar list item: the list's rule
                entry = registry.entry(p.split("[]", 1)[0])
            source = (entry or {}).get("source", "user")
            rule = entry is not None and (
                (source in ("user", "anaf") and entry.get("question"))
                or (source in ("scan", "derived") and entry.get("derive"))
                or source in ("generator", "per_contract"))
            if not (in_vocabulary and rule):
                problems.setdefault(p, set()).add(path.name)
            if p.startswith("signals."):
                assert registry.entry(p) and registry.entry(p).get("derive"), f"{p}: no scan derivation"
    assert not problems, f"placeholders without vocabulary entry or intake/derivation rule: {problems}"


def test_security_txt_is_covered_by_the_placeholder_checks():
    paths = {r.path for r in tf.extract_file(TEMPLATES_DIR / "security.txt.j2").refs}
    assert {"security.expires", "links.vulnerability_disclosure", "security.contact_email"} <= paths


# --- conditional sections ---------------------------------------------------------------------

def test_b2c_and_b2b(shop, saas):
    # consumer rights only for consumers; professional-client clauses only for businesses
    assert "## Dreptul de retragere" in md(shop, "terms-of-sale")
    assert "## Dreptul de retragere" not in md(saas, "terms-of-sale")
    assert "## Dreptul de retragere pentru consumatori" in md(shop, "returns-refunds")
    assert "## Clienți persoane juridice și alți profesioniști" in md(saas, "returns-refunds")
    assert "## Clienți persoane juridice și alți profesioniști" not in md(shop, "returns-refunds")
    assert "„Dreptul de retragere" not in md(saas, "returns-refunds")  # no reference to the missing section
    assert {"withdrawal-information", "withdrawal-form"} <= set(shop["manifest"])
    assert not {"withdrawal-information", "withdrawal-form"} & set(saas["manifest"])
    # the pre-contractual information table stays one table without its consumer rows
    rows = "| Modalitățile de plată și de livrare"
    assert re.search(re.escape(rows) + r"[^\n]*\n\| Garanția legală de conformitate", md(saas, "terms-of-sale"))
    assert re.search(re.escape(rows) + r"[^\n]*\n\| Dreptul de retragere", md(shop, "terms-of-sale"))


def test_goods_and_digital(shop, saas):
    assert "Costuri de livrare aplicabile: 19,99 lei" in md(shop, "terms-of-sale")
    assert "Costuri de livrare aplicabile" not in md(saas, "terms-of-sale")
    assert "Pentru conținutul digital, pagina Produsului indică" in md(saas, "terms-of-sale")
    assert "Pentru conținutul digital, pagina Produsului indică" not in md(shop, "terms-of-sale")
    assert "Livrăm în următoarele zone: în toată România" in md(shop, "terms-of-sale")
    assert "Livrăm în următoarele zone" not in md(saas, "terms-of-sale")
    assert "shipping-delivery" in shop["manifest"] and "shipping-delivery" not in saas["manifest"]
    assert "saas-terms" in saas["manifest"] and "saas-terms" not in shop["manifest"]


def test_newsletter(shop, saas):
    assert "### Newsletter și comunicări comerciale" in md(shop, "privacy-policy")
    assert "### Newsletter și comunicări comerciale" not in md(saas, "privacy-policy")
    assert "newsletter-notice" in shop["manifest"] and "newsletter-notice" not in saas["manifest"]


def test_analytics(shop, saas):
    assert "### Analiza traficului și a utilizării Site-ului" in md(shop, "privacy-policy")
    assert "### Analiza traficului și a utilizării Site-ului" not in md(saas, "privacy-policy")
    assert "### Cookie-uri de statistică (analiză)" in md(shop, "cookie-policy")
    assert "| _ga | Google |" in md(shop, "cookie-policy")
    assert "### Cookie-uri de statistică (analiză)" not in md(saas, "cookie-policy")


def test_advertising(shop, tmp_path):
    """Neither fixture advertises: the shop starts running a Meta Pixel with a marketing cookie."""
    heading = "### Publicitate personalizată și remarketing"
    assert heading not in md(shop, "privacy-policy")
    assert "### Cookie-uri de marketing (publicitate)" not in md(shop, "cookie-policy")
    cookies = load_spec("shop")["answers"]["cookies"] + [
        {"name": "_fbp", "provider": "Meta", "purpose": "măsurarea eficienței reclamelor", "category": "marketing",
         "duration": "3 luni"}]
    docs = variant(shop, tmp_path, ["signals.advertising=true", f"cookies={json.dumps(cookies, ensure_ascii=False)}"],
                   ["privacy-policy", "cookie-policy"])
    assert heading in docs["privacy-policy"]
    assert "**parteneri de publicitate**" in docs["privacy-policy"]
    assert "### Cookie-uri de marketing (publicitate)" in docs["cookie-policy"]
    assert "| _fbp | Meta |" in docs["cookie-policy"]


def test_ai_features(shop, saas, tmp_path):
    heading = "### Funcționalități bazate pe inteligență artificială"
    assert heading in md(shop, "privacy-policy") and heading in md(saas, "privacy-policy")
    assert "ai-transparency" in shop["manifest"] and "ai-transparency" in saas["manifest"]
    assert "Asistentul de documente" in md(saas, "ai-transparency")
    assert "## 5. Funcționalitățile bazate pe inteligență artificială" in md(saas, "acceptable-use")
    docs = variant(shop, tmp_path, ["business.ai_features=false", "signals.ai=false"],
                   ["privacy-policy", "acceptable-use"])
    assert heading not in docs["privacy-policy"]
    assert "inteligență artificială" not in docs["acceptable-use"]
    assert "## 5. Utilizare echitabilă și limite de utilizare" in docs["acceptable-use"]  # renumbered


def test_processor_role_in_dpa_and_ropa(shop, saas):
    company = "**{}**, CUI {}"
    saas_dpa, shop_dpa = md(saas, "dpa"), md(shop, "dpa")
    assert re.search(re.escape(company.format("EXEMPLU SOFTWARE SRL", "41234572")) + r"[^\n]*în calitate de "
                     r"\*\*persoană împuternicită de operator\*\*", saas_dpa)
    assert re.search(re.escape(company.format("MAGAZIN EXEMPLU SRL", "41234564")) + r"[^\n]*în calitate de "
                     r"\*\*operator\*\*", shop_dpa)
    section = "## 4. Evidența categoriilor de activități de prelucrare desfășurate în calitate de persoană împuternicită"
    assert section in md(saas, "ropa") and section not in md(shop, "ropa")
    assert "clienții Serviciului (fiecare companie cu abonament activ)" in md(saas, "ropa")
    assert "**Datele pe care le prelucrăm în numele clienților noștri.**" in md(saas, "privacy-policy")
    assert "**Datele pe care le prelucrăm în numele clienților noștri.**" not in md(shop, "privacy-policy")


# --- processors in Romanian -------------------------------------------------------------------

@pytest.mark.parametrize("name", ["shop", "saas"])
def test_prefilled_processors_print_romanian_purposes(name, request):
    run = request.getfixturevalue(name)
    profile = prof.load(run["out"].profile)
    for p in profile["processors"]:
        assert p["provenance"] == "observed:code"
        assert p["purpose"] != p["purpose_en"], p["name"]
    privacy, ropa = md(run, "privacy-policy"), md(run, "ropa")
    for p in profile["processors"]:
        assert f"| {p['name']} | {p['purpose']} |" in privacy + ropa, p["name"]
        assert p["purpose_en"].split(";")[0] not in privacy + ropa
    if name == "saas":
        assert "| Sentry (Functional Software) | monitorizarea erorilor tehnice | US (regiune UE" in privacy


# --- output hygiene ---------------------------------------------------------------------------

JINJA = re.compile(r"\{\{|\}\}|\{%|%\}|\{#|#\}")
CEDILLA = re.compile(r"[şţŞŢ]")
REPR = re.compile(r"\b(None|True|False)\b|\[\]|\{'|\['|'\]|\{\}|\bnan\b")
GAP = re.compile(r"\[DE COMPLETAT: (?:[^\[\]]|\[\])+\]")
SEPARATOR = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")
LINE_CHECKS = {
    "empty table row": re.compile(r"^\|(\s*\|)+\s*$"),
    "empty table cell": re.compile(r"\|\s+\|"),
    "dangling bullet": re.compile(r"^\s*([-*+]|\d+\.)\s*[.;,:]?\s*$"),
    "empty heading": re.compile(r"^#+\s*$"),
    "double space": re.compile(r"\S {2,}\S"),
    "space before punctuation": re.compile(r"\s[.,;:](\s|$)"),
    "doubled punctuation": re.compile(r"(?<![.…])\.\.(?!\.)|,,|;;|,\.|\.,"),
    "empty parentheses or quotes": re.compile(r"\(\s*\)|„\s*”"),
}


def hygiene_problems(text, template_text, name):
    """Problems in one generated Markdown (or text) file. Lines copied verbatim from the template (blank
    forms with empty cells, signature lines) are intentional and allowed."""
    template_lines = {line.strip() for line in template_text.splitlines()}
    problems = []
    if JINJA.search(text):
        problems.append(f"{name}: raw Jinja syntax")
    if CEDILLA.search(text):
        problems.append(f"{name}: cedilla diacritics")
    plain = GAP.sub("", text)
    for m in REPR.finditer(plain):
        problems.append(f"{name}: Python value {m.group(0)!r}: …{plain[max(0, m.start() - 50):m.end() + 30]}…")
    if re.search(r"\n[ \t]*\n[ \t]*\n", text):
        problems.append(f"{name}: run of blank lines")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip() in template_lines:
            continue
        for label, rx in LINE_CHECKS.items():
            if rx.search(line):
                problems.append(f"{name}:{i + 1}: {label}: {line[:120]}")
    for i, line in enumerate(lines):
        if SEPARATOR.match(line) and not (i + 1 < len(lines) and lines[i + 1].startswith("|")):
            problems.append(f"{name}:{i + 1}: table without rows")
        if line.startswith("|") and i + 2 < len(lines) and not lines[i + 1].strip() and lines[i + 2].startswith("|") \
                and not (i + 3 < len(lines) and SEPARATOR.match(lines[i + 3])):
            problems.append(f"{name}:{i + 1}: table split by a blank line")
    return problems


def generated_files(out):
    manifest = json.loads((out.work / "generated.json").read_text())
    for slug, d in manifest.items():
        template = Path(d["template"]).read_text(encoding="utf-8")
        yield slug, out.root / d["file"], template
        for c in d.get("companions", []):
            yield slug, out.root / c["file"], (TEMPLATES_DIR / f"{c['file']}.j2").read_text(encoding="utf-8")


@pytest.mark.parametrize("name", ["shop", "saas"])
def test_markdown_hygiene_for_every_template(name, request, tmp_path):
    """The documents the profile needs, and every other template rendered with its answers."""
    run = request.getfixturevalue(name)
    problems = []
    for out in (run["out"], every_template(run, tmp_path)):
        for slug, path, template in generated_files(out):
            problems += hygiene_problems(path.read_text(encoding="utf-8"), template, f"{slug}/{path.name}")
    assert not problems, "\n".join(sorted(set(problems)))


@pytest.mark.parametrize("name", ["shop", "saas"])
def test_pdf_hygiene(name, request):
    run = request.getfixturevalue(name)
    out = run["out"]
    pdfs = sorted(out.root.glob("*.pdf"))
    assert len(pdfs) == len(run["manifest"]) + 2  # one per document, the bundle, the compliance report
    for pdf in pdfs:
        text = "\n".join(p.extract_text() for p in PdfReader(pdf).pages)
        assert not JINJA.search(text), pdf.name
        assert not CEDILLA.search(text), pdf.name
        if pdf.name != "compliance-report.pdf":  # the report quotes profile values (True/False) as evidence
            plain = GAP.sub("", text)
            assert not re.search(r"\b(None|True|False)\b|\{'|\['", plain), pdf.name
    bundle = "\n".join(p.extract_text() for p in PdfReader(out.root / "all-documents.pdf").pages)
    assert run["spec"]["answers"]["site.name"] in bundle


# --- legal-review points in the compliance report ---------------------------------------------

def test_every_template_has_sources_with_legal_review_points():
    for path in TEMPLATE_PATHS:
        if path.suffix != ".md":
            continue
        slug = read_template(path).slug
        sources_path, points = src.review_points_for(slug, path)
        assert sources_path == TEMPLATES_DIR.parent / "sources" / f"{slug}.md", slug
        assert len(points) >= 2, slug
        for p in points:
            assert not p.startswith(("#", "- ", "1. ")) and "\n" not in p, (slug, p)


def test_review_points_parser():
    text = """# Sources: x

## Sources

1. Not a review point.

## Open points for legal review

1. **First.** Spans
   two lines.
   - with a nested item
2. Second point.

- A bullet point,
continued without indent.

A paragraph point.

### Sub-heading

3. Third.

## Placeholders used

- `company.cui`

## Modificări recente și aspecte incerte (necesită revizuire juridică)

1. **Unu.** Punct românesc.
"""
    assert src.review_points(text) == [
        "**First.** Spans two lines. with a nested item", "Second point.",
        "A bullet point, continued without indent.", "A paragraph point.", "Third.", "**Unu.** Punct românesc."]


@pytest.mark.parametrize("name", ["shop", "saas"])
def test_legal_review_points_appear_under_each_document(name, request):
    run = request.getfixturevalue(name)
    out = run["out"]
    text = (out.work / "compliance-report.md").read_text(encoding="utf-8")
    section = text.split("## Points for legal review, by document", 1)[1]
    for slug, d in run["manifest"].items():
        _, points = src.review_points_for(slug, d["template"])
        block = section.split(f"### {d['title']}\n", 1)[1].split("\n### ", 1)[0]
        assert f"{len(points)} points, from `sources/{slug}.md`" in block, slug
        for p in points:
            assert f"- {p}" in block, (slug, p[:60])
    # in the PDF too (weasyprint wraps lines: compare without whitespace)
    pdf = re.sub(r"\s+", "", "".join(p.extract_text() for p in PdfReader(out.root / "compliance-report.pdf").pages))
    assert "Pointsforlegalreview,bydocument" in pdf
    dpa_point = src.review_points_for("dpa")[1][0]
    assert re.sub(r"\s+", "", re.sub(r"[*`]", "", dpa_point))[:60] in pdf


def test_unknown_lists_show_a_gap_instead_of_an_empty_table(shop, tmp_path):
    docs = variant(shop, tmp_path, ["subscription.plans=", "payments.methods="], ["subscription-terms"])
    text = docs["subscription-terms"]
    assert "| [DE COMPLETAT: subscription.plans[].name] | [DE COMPLETAT: subscription.plans[].price] |" in text
    assert "prin [DE COMPLETAT: payments.methods[]]." in text
    assert "payments.methods[]" in find_gaps(text)


def test_b2b_complaints_have_no_consumer_adr(saas, shop):
    """A B2B-only business is not pointed to the consumer ADR procedure (OG 38/2015 / ANPC)."""
    b2b = md(saas, "consumer-disputes")
    assert "art. 25 alin. (3)" not in b2b and "sau prin procedura SAL" not in b2b and "## Soluționarea alternativă" not in b2b
    assert "nu se aplică litigiilor dintre profesioniști" in b2b
    b2c = md(shop, "consumer-disputes")
    assert "art. 25 alin. (3)" in b2c and "sau prin procedura SAL" in b2c
