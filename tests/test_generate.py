"""Generation pipeline (#10): scope selection, consolidation, Romanian file names, bundle, gaps, subsets."""

import json
import os
import re
import shutil
from pathlib import Path

import pytest
from pypdf import PdfReader

import anaf
import assess
import generate
import intake
import profile_set
import render
import report
import scan_code
from lexlib import TEMPLATES_DIR, catalog
from lexlib import fields as reg
from lexlib import profile as prof
from lexlib.paths import OutputDir
from lexlib.scope import GENERATE_STATUSES
from lexlib.signals import Evidence, Signal, write
from lexlib.templating import find_gaps, read_template
from lexlib.text import slugify

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(__file__).parent / "data"

# A b2c online shop, as its owner would answer the assessment questions (the rest stays unanswered,
# so some documents keep [DE COMPLETAT] gaps — expected until intake has run).
B2C_SHOP = [
    "business.b2c=true", "business.b2b=false", "business.sells_goods=true", "business.sells_digital=false",
    "business.saas=false", "business.subscriptions=false", "business.marketplace=false",
    "business.ai_features=false", "site.url=https://magazin-exemplu.ro", "site.name=Magazin Exemplu",
    "contact.email=office@magazin-exemplu.ro", "returns.period_days=14",
]


def shop(tmp_path, answers=B2C_SHOP, fixture=ROOT / "fixtures" / "shop"):
    out = OutputDir.at(tmp_path / "legal").ensure()
    scan_code.main([str(fixture), "--out", str(out.root)])
    anaf.store(out, anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840))
    if answers:
        assert profile_set.main([*answers, "--out", str(out.root)]) == 0
    assert assess.main(["--out", str(out.root)]) == 0
    return out


def run_all(out):
    assert generate.main(["--out", str(out.root)]) == 0
    assert render.main(["--out", str(out.root)]) == 0
    assert report.main(["--out", str(out.root)]) == 0
    return manifest(out)


def manifest(out):
    return json.loads((out.work / "generated.json").read_text())


def statuses(out):
    return {e["id"]: e["status"] for e in json.loads((out.work / "assessment.json").read_text())["entries"]}


def catalog_template(entries, eid):
    """The template an entry is generated in: its own, else that of the entry it is consolidated into."""
    seen = []
    while eid and eid not in seen:
        seen.append(eid)
        if entries[eid]["template"]:
            return entries[eid]["template"]
        eid = entries[eid]["consolidated_into"]
    return None


def bundled_templates():
    return {read_template(p).slug: read_template(p) for p in sorted(TEMPLATES_DIR.glob("*.md"))}


def copy_of(full, tmp_path):
    """A private copy of the shared run, for tests that change it."""
    out = OutputDir.at(tmp_path / "legal")
    shutil.copytree(full[0].root, out.root)
    return out


@pytest.fixture(scope="module")
def full(tmp_path_factory):
    """One complete run on the shop: scan, ANAF, answers, assess, generate, render, report."""
    out = shop(tmp_path_factory.mktemp("full"))
    return out, run_all(out)


# --- scope ------------------------------------------------------------------------------------

def test_only_in_scope_applicable_documents_are_generated(full):
    out, docs = full
    entries = {e["id"]: e for e in catalog.load_entries()}
    st = statuses(out)
    expected = {catalog_template(entries, i) for i, e in entries.items()
                if e["generate"] and st[i] in GENERATE_STATUSES} - {None}
    assert set(docs) == expected
    # NOT_APPLICABLE never: a template all of whose in-scope entries are not applicable isn't generated
    not_applicable = {t for t in bundled_templates()
                      if all(st[i] == "NOT_APPLICABLE" for i, e in entries.items()
                             if e["generate"] and catalog_template(entries, i) == t)}
    assert not_applicable, "the fixture should rule out some documents (e.g. SaaS terms, AI notice)"
    assert not (not_applicable & set(docs))
    for slug, d in docs.items():
        assert any(d["statuses"][i] in GENERATE_STATUSES for i in d["inventory_ids"]), slug
        assert "NOT_APPLICABLE" not in d["statuses"].values()
        assert all(entries[i]["generate"] for i in d["inventory_ids"])


def test_not_applicable_documents_are_removed_on_regeneration(tmp_path):
    out = shop(tmp_path)
    assert generate.main(["--out", str(out.root)]) == 0
    form = manifest(out)["withdrawal-form"]
    assert (out.root / form["file"]).exists()
    profile_set.main(["business.b2c=false", "--out", str(out.root)])
    assess.main(["--out", str(out.root)])
    assert statuses(out)["068"] == "NOT_APPLICABLE"
    assert generate.main(["--out", str(out.root)]) == 0
    assert "withdrawal-form" not in manifest(out)
    assert not (out.root / form["file"]).exists()


def test_needs_verification_waits_and_needs_legal_review_is_flagged(tmp_path, capsys):
    out = shop(tmp_path, answers=["business.sells_goods=true"])  # b2c unknown
    assess.main(["--out", str(out.root), "--escalate", "014=NEEDS_LEGAL_REVIEW:Large-scale customer profiling"])
    st = statuses(out)
    assert st["068"] == "NEEDS_VERIFICATION" and st["014"] == "NEEDS_LEGAL_REVIEW"
    capsys.readouterr()
    assert generate.main(["--out", str(out.root)]) == 0
    printed = json.loads(capsys.readouterr().out)
    docs = manifest(out)
    assert "withdrawal-form" not in docs  # its only entry is NEEDS_VERIFICATION
    assert "068" in {w["id"] for w in printed["waiting"]}
    assert any("business.b2c" in n for n in printed["notes"])
    assert docs["privacy-policy"]["needs_legal_review"] == ["014"]
    assert printed["generated"]["privacy-policy"]["needs_legal_review"] == ["014"]


def test_in_scope_entries_without_a_template_are_reported(full, tmp_path, capsys):
    out = copy_of(full, tmp_path)
    entries = {e["id"]: e for e in catalog.load_entries()}
    st = statuses(out)
    capsys.readouterr()
    assert generate.main(["--out", str(out.root)]) == 0
    printed = json.loads(capsys.readouterr().out)
    listed = {i for x in printed["no_template"] for i in x["inventory_ids"]}
    expected = {i for i, e in entries.items() if e["generate"] and st[i] in GENERATE_STATUSES
                and catalog_template(entries, i) is None}
    assert expected and listed == expected
    md = (out.work / "compliance-report.md").read_text()
    assert "without a template yet" in md
    assert all(f"| {x['id']} |" in md for x in printed["no_template"])


def test_cached_template_covers_an_entry_without_a_bundled_one(full, tmp_path):
    out = copy_of(full, tmp_path)
    # 081 Product Information and Specifications: REQUIRED for the shop, no bundled template
    cache = out.work / "templates"
    cache.mkdir()
    (cache / "product-information.md").write_text(
        '---\nslug: product-information\ntitle: Informații despre produse\ninventory_ids: ["081"]\n'
        'document_type: public\nlegal_basis: ["OUG 34/2014 art. 6 alin. (1) lit. a)"]\nsources:\n'
        "  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913\n    retrieved: 2026-12-21\n"
        "    used_for: caracteristicile principale ale produselor\nlast_legal_check: 2026-12-21\n---\n"
        "# Informații despre produse\n\nVânzător: {{ company.legal_name }}, {{ contact.phone }}.\n", encoding="utf-8")
    assert generate.main(["--out", str(out.root)]) == 0
    d = manifest(out)["product-information"]
    assert d["inventory_ids"] == ["081"] and d["pdf"] == "informatii-despre-produse.pdf"
    assert d["runtime_template"] and d["needs_legal_review"] == ["081"]  # tests/test_template_cache.py has more


# --- consolidation ----------------------------------------------------------------------------

def test_entries_are_consolidated_and_each_document_lists_its_inventory_ids(full):
    out, docs = full
    entries = {e["id"]: e for e in catalog.load_entries()}
    st = statuses(out)
    templates = bundled_templates()
    seen = {}
    for slug, d in docs.items():
        assert d["inventory_ids"], slug
        for i in d["inventory_ids"]:
            assert i in templates[slug].meta["inventory_ids"], (slug, i)
            seen.setdefault(i, []).append(slug)
    for i, e in entries.items():
        if e["generate"] and st[i] in GENERATE_STATUSES and catalog_template(entries, i) in docs:
            assert catalog_template(entries, i) in seen.get(i, []), i
            if e["consolidated_into"]:  # e.g. 015 contact-form notice inside the privacy policy
                assert catalog_template(entries, e["consolidated_into"]) in seen[i]
    assert {"014", "015", "020", "022"} <= set(docs["privacy-policy"]["inventory_ids"])
    assert len(docs) == len({d["file"] for d in docs.values()})  # each template once


# --- outputs ----------------------------------------------------------------------------------

def test_markdown_and_pdfs_with_romanian_file_names(full):
    out, docs = full
    for slug, d in docs.items():
        md = out.root / d["file"]
        assert md.parent == out.md and md.exists()
        stem = slugify(re.sub(r"\s*\([^)]*\)", "", d["title"]))
        assert md.name == f"{stem}.md" and d["pdf"] == f"{stem}.pdf"
        assert (out.root / d["pdf"]).exists()
        text = md.read_text()
        assert "{{" not in text and "{%" not in text and "{#" not in text, slug
    assert docs["privacy-policy"]["pdf"] == "politica-de-confidentialitate.pdf"
    assert docs["cookie-policy"]["pdf"] == "politica-de-cookie-uri.pdf"


def test_bundle_has_cover_toc_and_every_document_public_first(full):
    out, docs = full
    reader = PdfReader(out.root / "all-documents.pdf")
    pages = [p.extract_text() for p in reader.pages]
    cover = pages[0]
    assert "DANTE INTERNATIONAL SA" in cover and "14399840" in cover and "J2002000372404" in cover
    assert re.search(r"\d{2}\.\d{2}\.\d{4}", cover)
    flat = re.sub(r"\s+", " ", " ".join(pages[:4]))
    assert "Cuprins" in flat and "Documente publice" in flat and "Documente interne" in flat
    for d in docs.values():
        assert re.sub(r"\s+", " ", d["title"]).split(" (")[0] in flat
    # every document follows, public ones first, internal ones after and labelled
    outline = [o.title for o in reader.outline if not isinstance(o, list)]
    assert outline[0] == "Cuprins"
    order = [d for d in sorted(docs.values(), key=lambda d: (d["document_type"] == "internal", d["inventory_ids"][0]))]
    assert [t.removesuffix(" (Document intern)") for t in outline[1:]] == [d["title"] for d in order]
    kinds = [d["document_type"] for d in order]
    assert kinds == sorted(kinds, key=lambda k: k == "internal") and "internal" in kinds
    n_docs = sum(len(PdfReader(out.root / d["pdf"]).pages) for d in docs.values())
    n_front = len(reader.pages) - n_docs
    assert 2 <= n_front <= 4
    # the table of contents points at the first page of each document
    for d in order:
        first = PdfReader(out.root / d["pdf"]).pages[0].extract_text()
        start = reader.get_destination_page_number(next(o for o in reader.outline if not isinstance(o, list)
                                                        and o.title.startswith(d["title"])))
        assert pages[start] == first
        if d["document_type"] == "internal":
            assert "Document intern" in first or "DOCUMENT INTERN" in first


def test_internal_documents_are_labelled_in_their_own_pdf(full):
    out, docs = full
    for d in docs.values():
        text = PdfReader(out.root / d["pdf"]).pages[0].extract_text()
        assert ("Document intern" in text) == (d["document_type"] == "internal"), d["title"]


# --- gaps -------------------------------------------------------------------------------------

def test_compliance_report_lists_every_unresolved_placeholder_by_document(full):
    out, docs = full
    md = (out.work / "compliance-report.md").read_text()
    section = md.split("## Values to complete in the documents", 1)[1]
    registry = reg.load_registry()
    total = 0
    for slug, d in docs.items():
        gaps = find_gaps((out.root / d["file"]).read_text())
        assert gaps == d["gaps"], slug
        total += len(gaps) + sum(len(c["gaps"]) for c in d.get("companions", []))  # e.g. security.txt
        if not gaps:
            continue
        block = section.split(f"### {d['title']}\n", 1)[1].split("\n### ", 1)[0]
        for g in gaps:
            assert f"`{g}`" in block, (slug, g)
            q = (registry.entry(g) or {}).get("question")
            if q:
                assert q.replace("|", "\\|") in block
    assert total and f"{total} unresolved" in section
    assert "[DE COMPLETAT: contact.phone]" in (out.root / docs["legal-notice"]["file"]).read_text()
    text = " ".join(p.extract_text() for p in PdfReader(out.root / "compliance-report.pdf").pages)
    assert "Values to complete in the documents" in text and "contact.phone" in text


# --- subsets, re-runs ---------------------------------------------------------------------------

def test_regenerating_a_subset_without_rescanning(full, tmp_path, capsys):
    out = copy_of(full, tmp_path)
    before = {p.name: p.stat().st_mtime_ns for p in out.root.glob("*.pdf")}
    signals_mtime = out.signals("code").stat().st_mtime_ns
    assessment_mtime = (out.work / "assessment.json").stat().st_mtime_ns
    old_docs = manifest(out)
    os.utime(out.root / "all-documents.pdf", ns=(0, 0))
    profile_set.main(["contact.phone=+40 21 000 0000", "--out", str(out.root)])

    assert generate.main(["--out", str(out.root), "--only", "privacy-policy,cookie-policy"]) == 0
    capsys.readouterr()
    assert render.main(["--out", str(out.root)]) == 0
    result = json.loads(capsys.readouterr().out)

    assert sorted(r["document"] for r in result["rendered"]) == ["cookie-policy", "privacy-policy"]
    docs = manifest(out)
    assert set(docs) == set(old_docs)  # the other documents are kept
    for slug, d in docs.items():
        changed = (out.root / d["pdf"]).stat().st_mtime_ns != before[d["pdf"]]
        assert changed == (slug in ("privacy-policy", "cookie-policy")), slug
    assert "+40 21 000 0000" in (out.root / docs["privacy-policy"]["file"]).read_text()
    assert "contact.phone" not in docs["privacy-policy"]["gaps"]
    assert "[DE COMPLETAT: contact.phone]" in (out.root / docs["legal-notice"]["file"]).read_text()  # untouched
    # the bundle is rebuilt with the new text; scan and assessment were not re-run
    assert (out.root / "all-documents.pdf").stat().st_mtime_ns > 0
    bundle = " ".join(p.extract_text() for p in PdfReader(out.root / "all-documents.pdf").pages)
    assert "+40 21 000 0000" in bundle
    assert out.signals("code").stat().st_mtime_ns == signals_mtime
    assert (out.work / "assessment.json").stat().st_mtime_ns == assessment_mtime


def test_unknown_document_is_an_error(full, tmp_path):
    out = copy_of(full, tmp_path)
    assert generate.main(["--out", str(out.root), "--only", "no-such-document"]) == 1


def test_generate_without_assessment_needs_only(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    anaf.store(out, anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840))
    assert generate.main(["--out", str(out.root)]) == 1
    assert generate.main(["--out", str(out.root), "--only", "legal-notice"]) == 0


def test_every_template_renders_without_jinja_errors_or_raw_syntax(full, tmp_path):
    """Including the documents the shop doesn't need (SaaS, AI, newsletter…), on request."""
    out = copy_of(full, tmp_path)
    slugs = sorted(bundled_templates())
    assert generate.main(["--out", str(out.root), "--only", ",".join(slugs)]) == 0
    docs = manifest(out)
    for slug in slugs:
        text = (out.root / docs[slug]["file"]).read_text()
        assert "{{" not in text and "{%" not in text and "{#" not in text, slug


def test_intake_and_generate_select_the_same_documents(full):
    out, docs = full
    assert intake.run(out)["documents"] == list(docs)


# --- derived values ---------------------------------------------------------------------------

def _shop_without_newsletter(tmp_path):
    """The shop fixture has a newsletter since #5; this test needs one to appear later."""
    site = tmp_path / "site"
    shutil.copytree(ROOT / "fixtures" / "shop", site)
    (site / "app" / "components" / "NewsletterForm.tsx").unlink()
    shutil.rmtree(site / "app" / "api" / "newsletter")
    pkg = json.loads((site / "package.json").read_text())
    pkg["dependencies"] = {k: v for k, v in pkg["dependencies"].items() if "mailchimp" not in k}
    (site / "package.json").write_text(json.dumps(pkg))
    return site


def test_generate_refreshes_derived_values_after_a_rescan(tmp_path):
    out = shop(tmp_path, fixture=_shop_without_newsletter(tmp_path))
    intake.run(out)  # derives signals.* from the scan
    profile_set.main(["signals.analytics=false", "--out", str(out.root)])  # the user's word wins
    profile = prof.load(out.profile)
    assert profile["signals"]["newsletter"] is False and profile["_provenance"]["signals.newsletter"] == "derived"
    # re-scan finds a newsletter (here: a web signal); intake is not re-run
    write(out.signals("web"), [Signal("forms.newsletter", "forms", "web",
                                      evidence=[Evidence("form", "https://magazin-exemplu.ro/")])],
          "https://magazin-exemplu.ro")
    assess.main(["--out", str(out.root)])
    assert statuses(out)["017"] in GENERATE_STATUSES  # the scan decides, not the stale derived copy
    assert generate.main(["--out", str(out.root)]) == 0
    profile = prof.load(out.profile)
    assert profile["signals"]["newsletter"] is True
    assert profile["_provenance"]["signals.newsletter"] == "derived"
    assert profile["signals"]["analytics"] is False  # user-provided: not overwritten
    assert profile["_provenance"]["signals.analytics"] == "user-provided"
    assert "newsletter-notice" in manifest(out)
