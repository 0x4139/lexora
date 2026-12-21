"""Assessment of all 222 inventory entries (#3): catalog, rules, escalations, compliance report."""

import json
import re
from pathlib import Path

import pytest
from pypdf import PdfReader

import anaf
import assess
import generate
import profile_set
import report
import scan_code
from lexlib import catalog
from lexlib import profile as prof
from lexlib.assessment import STATUSES, Assessor
from lexlib.paths import OutputDir
from lexlib.signals import Evidence, Signal, write

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(__file__).parent / "data"
OUT_OF_SCOPE = ("NON_COMPLIANT", "PARTIALLY_COMPLIANT", "OUTDATED")
SECTION_14_FIELDS = {"id", "name", "category", "jurisdictions", "languages", "applicability", "legal_basis",
                     "document_type", "mandatory", "requires", "source_template", "source_license",
                     "review_status", "last_reviewed", "next_review"}
SHOP_PROFILE = ["business.b2c=true", "business.sells_goods=true", "business.marketplace=false"]


def shop(tmp_path, answers=SHOP_PROFILE):
    """The fixture shop: code scan + ANAF identity + the operator's answers, then the assessment."""
    out = OutputDir.at(tmp_path / "legal").ensure()
    scan_code.main([str(ROOT / "fixtures" / "shop"), "--out", str(out.root)])
    anaf.store(out, anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840))
    if answers:
        profile_set.main([*answers, "--out", str(out.root)])
    assert assess.main(["--out", str(out.root)]) == 0
    return out


def load(out):
    doc = json.loads((out.work / "assessment.json").read_text())
    return doc, {e["id"]: e for e in doc["entries"]}


# --- catalog ----------------------------------------------------------------------------------

def test_catalog_has_all_222_inventory_entries_with_metadata():
    entries = catalog.load_entries()
    inventory = dict(re.findall(r"^\| (\d{3}) \| (.+?) \|", (ROOT / "docs" / "inventory.md").read_text(), re.M))
    assert [e["id"] for e in entries] == [f"{i:03d}" for i in range(1, 223)]
    ids = {e["id"] for e in entries}
    for e in entries:
        assert SECTION_14_FIELDS | {"generate", "consolidated_into", "template"} <= set(e), e["id"]
        assert e["name"] == inventory[e["id"]].strip()
        assert e["document_type"] in ("public", "internal")
        assert e["mandatory"] in ("required", "conditional", "recommended")
        assert e["legal_basis"] and e["applicability"], e["id"]
        assert isinstance(e["generate"], bool)
        assert e["consolidated_into"] in ids | {None} and e["consolidated_into"] != e["id"]


def test_every_template_inventory_id_resolves_to_the_catalog():
    entries = {e["id"]: e for e in catalog.load_entries()}
    covered = {}
    for slug, ids in catalog.template_ids().items():
        assert ids, f"template {slug} lists no inventory_ids"
        for i in ids:
            assert i in entries, f"template {slug}: inventory id {i} is not in the catalog"
            covered.setdefault(i, set()).add(slug)
    for i, e in entries.items():  # catalog `template` fields are derived from the templates' front matter
        listed = {e["template"], *e.get("also_covered_by", [])} - {None}
        assert listed == covered.get(i, set()), f"{i}: catalog says {listed}, templates say {covered.get(i, set())}"


def test_generation_scope_is_website_documents_plus_five_internal_gdpr_documents():
    entries = {e["id"]: e for e in catalog.load_entries()}
    internal_in_scope = {e["template"] for e in entries.values() if e["generate"] and e["document_type"] == "internal"}
    assert internal_in_scope == {"ropa", "data-breach-procedure", "dsar-procedure", "retention-policy", "dpa"}
    assert not entries["211"]["generate"] and not entries["220"]["generate"]  # NIS2 / DORA programmes
    assert entries["068"]["generate"] and entries["169"]["generate"]  # public, with or without bundled template


def test_every_rule_resolves_with_no_information_at_all():
    """Empty profile, no scan: every expression evaluates (no unknown facts) and nothing is decided."""
    result = Assessor(catalog.load_entries(), catalog.load_rules(), {}, []).run()
    assert len(result["entries"]) == 222
    statuses = {e["status"] for e in result["entries"]}
    assert statuses <= {"NEEDS_VERIFICATION", "NOT_APPLICABLE"}
    assert result["summary"]["REQUIRED"] == 0


# --- assessment on the fixture ----------------------------------------------------------------

def test_fixture_every_entry_has_one_status_reason_evidence_provenance(tmp_path):
    doc, by_id = load(shop(tmp_path))
    assert len(doc["entries"]) == 222 and len(by_id) == 222
    assert sum(doc["summary"].values()) == 222
    for e in doc["entries"]:
        assert e["status"] in STATUSES, e
        assert e["reason"].strip(), e["id"]
        assert e["evidence"], e["id"]
        assert all(ev["ref"] and ev["provenance"] in ("observed", "user-provided", "assumption") for ev in e["evidence"])
        assert e["provenance"] in ("observed", "user-provided", "assumption"), e["id"]
        assert e["legal_basis"], e["id"]


def test_fixture_expectations(tmp_path):
    _, by_id = load(shop(tmp_path))
    assert by_id["061"]["status"] == "REQUIRED"  # Terms of Sale
    assert by_id["068"]["status"] == "REQUIRED"  # Standard Withdrawal Form
    assert by_id["126"]["status"] == "NOT_APPLICABLE"  # Marketplace Terms
    assert by_id["003"]["status"] == "REQUIRED"  # Legal Notice: website + company from ANAF
    assert by_id["014"]["status"] == "REQUIRED"  # Privacy Policy: personal data collected
    w = by_id["068"]
    assert {"business.b2c", "payments.stripe"} <= {ev["ref"] for ev in w["evidence"]}
    assert w["provenance"] == "user-provided"  # weakest link: b2c came from the operator
    assert any(ev["type"] == "signal" and ev["provenance"] == "observed" for ev in w["evidence"])
    assert "business.marketplace = false" in by_id["126"]["reason"]
    assert any("OUG 34/2014" in b for b in w["legal_basis"])


def test_unanswered_profile_fields_give_needs_verification(tmp_path):
    doc, by_id = load(shop(tmp_path, answers=[]))
    assert by_id["068"]["status"] == "NEEDS_VERIFICATION"
    assert "business.b2c" in by_id["068"]["missing_fields"]
    assert by_id["126"]["status"] == "NEEDS_VERIFICATION"
    assert "068" in doc["missing_fields"]["business.b2c"]


def test_out_of_scope_statuses_are_never_produced(tmp_path):
    out = shop(tmp_path)
    text = (out.work / "assessment.json").read_text()
    for status in OUT_OF_SCOPE:
        assert status not in text
    assert set(STATUSES).isdisjoint(OUT_OF_SCOPE)


def test_assessment_records_statuses_and_generate_selects_from_them(tmp_path):
    """The assessment has no document list of its own: generate.py derives it (lexlib/scope.py, #10)."""
    out = shop(tmp_path)
    doc, _ = load(out)
    assert "generate" not in doc
    assert generate.main(["--out", str(out.root)]) == 0
    assert {"legal-notice", "terms-of-sale"} <= set(json.loads((out.work / "generated.json").read_text()))


def test_assessment_is_deterministic(tmp_path):
    out = shop(tmp_path)
    first, _ = load(out)
    assess.main(["--out", str(out.root)])
    second, _ = load(out)
    assert first["entries"] == second["entries"]


def test_absent_signal_is_an_assumption_and_detected_signal_is_observed(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    write(out.signals("code"), [Signal("newsletter.mailchimp", "newsletter", "code",
                                       evidence=[Evidence("manifest", "package.json:7", {"country": "US"})])], "x")
    assess.main(["--out", str(out.root)])
    _, by_id = load(out)
    assert by_id["017"]["status"] == "REQUIRED" and by_id["017"]["provenance"] == "observed"
    assert by_id["017"]["evidence"][0]["locations"] == ["package.json:7"]
    assert by_id["090"]["status"] == "NEEDS_VERIFICATION"  # marketplace can't be detected: asked
    ai = by_id["158"]  # AI data processing notice: no AI signal
    assert ai["status"] == "NOT_APPLICABLE" and ai["provenance"] == "assumption"
    assert any(ev["type"] == "absence" for ev in ai["evidence"])
    assert by_id["031"]["status"] == "CONDITIONAL"  # SCCs: vendor in the US


# --- ALREADY_EXISTS ---------------------------------------------------------------------------

def test_legal_page_signal_yields_already_exists_with_url(tmp_path):
    out = shop(tmp_path)
    write(out.signals("web"), [
        Signal("legal_page.privacy-policy", "legal_page", "web",
               evidence=[Evidence("url", "https://magazin-exemplu.ro/politica-de-confidentialitate")]),
        Signal("legal_page.anpc", "legal_page", "web", evidence=[Evidence("url", "https://magazin-exemplu.ro/anpc")]),
        Signal("legal_page.terms_of_sale", "legal_page", "web",
               evidence=[Evidence("url", "https://magazin-exemplu.ro/termeni-de-vanzare")]),
        Signal("legal_page.mystery", "legal_page", "web", evidence=[Evidence("url", "https://magazin-exemplu.ro/x")]),
    ], "https://magazin-exemplu.ro")
    assert assess.main(["--out", str(out.root)]) == 0
    doc, by_id = load(out)
    pp = by_id["014"]
    assert pp["status"] == "ALREADY_EXISTS" and pp["provenance"] == "observed"
    assert pp["urls"] == ["https://magazin-exemplu.ro/politica-de-confidentialitate"]
    assert "https://magazin-exemplu.ro/politica-de-confidentialitate" in pp["reason"]
    assert pp["rule_status"] == "REQUIRED"
    assert pp["evidence"][0]["type"] == "legal_page"
    assert by_id["084"]["status"] == "ALREADY_EXISTS"  # alias anpc -> consumer-disputes
    assert by_id["061"]["status"] == "ALREADY_EXISTS"  # terms_of_sale normalised
    assert by_id["068"]["status"] == "REQUIRED"
    assert doc["unmapped_legal_pages"] == ["legal_page.mystery"]


# --- escalations ------------------------------------------------------------------------------

def test_agent_escalation_is_recorded_with_reason_and_survives_reruns(tmp_path):
    out = shop(tmp_path)
    assert assess.main(["--out", str(out.root), "--escalate",
                        "085=NEEDS_LEGAL_REVIEW:Sector-specific ADR entity may apply"]) == 0
    assert assess.main(["--out", str(out.root)]) == 0  # plain re-run keeps it
    _, by_id = load(out)
    e = by_id["085"]
    assert e["status"] == "NEEDS_LEGAL_REVIEW"
    assert "Sector-specific ADR entity may apply" in e["reason"]
    assert e["escalation"]["reason"] == "Sector-specific ADR entity may apply"
    assert e["provenance"] == "assumption" and e["rule_status"] == "CONDITIONAL"
    profile = prof.load(out.profile)
    assert profile["assessment"]["escalations"]["085"]["status"] == "NEEDS_LEGAL_REVIEW"
    assert profile["_provenance"]["assessment.escalations.085"] == "assumption"

    assert assess.main(["--out", str(out.root), "--clear-escalation", "085"]) == 0
    _, by_id = load(out)
    assert by_id["085"]["status"] == "CONDITIONAL" and by_id["085"]["escalation"] is None


@pytest.mark.parametrize("bad", ["040=REQUIRED:because", "040=NON_COMPLIANT:text audit", "040=NEEDS_VERIFICATION:",
                                 "999=NEEDS_LEGAL_REVIEW:no such entry", "040 NEEDS_LEGAL_REVIEW"])
def test_escalation_rejects_other_statuses_and_missing_reasons(tmp_path, bad):
    out = OutputDir.at(tmp_path / "legal").ensure()
    assert assess.main(["--out", str(out.root), "--escalate", bad]) == 1
    assert not out.profile.exists()


# --- compliance report ------------------------------------------------------------------------

def test_compliance_report_pdf_groups_entries_by_status(tmp_path):
    out = shop(tmp_path)
    write(out.signals("web"), [Signal("legal_page.privacy", "legal_page", "web",
                                      evidence=[Evidence("url", "https://magazin-exemplu.ro/confidentialitate")])],
          "https://magazin-exemplu.ro")
    assess.main(["--out", str(out.root), "--escalate", "040=NEEDS_LEGAL_REVIEW:Large-scale customer profiling"])
    assert report.main(["--out", str(out.root)]) == 0
    pdf = out.root / "compliance-report.pdf"
    text = " ".join(p.extract_text() for p in PdfReader(pdf).pages)
    flat = re.sub(r"[\s‐-]+", "", text)  # extraction wraps and hyphenates long cells
    doc, by_id = load(out)
    for status, count in doc["summary"].items():
        if count:
            assert f"{status} — {count}" in text
    for heading in ("Reason", "Evidence", "Provenance", "Legal basis"):
        assert heading in text
    assert "StandardWithdrawalForm" in flat and "MarketplaceTermsandConditions" in flat
    for word in ("observed", "user-provided", "assumption"):
        assert word in text
    assert "https://magazin-exemplu.ro/confidentialitate".replace("-", "") in flat
    assert "Largescalecustomerprofiling" in flat
    assert "OUG34/2014Anexa,parteaB" in flat  # legal basis of 068
    assert "Website checks" in text  # hook for #8
    for status in OUT_OF_SCOPE:
        assert status not in text
    md = (out.work / "compliance-report.md").read_text()
    assert md.count("<tr><td>") == 222  # every entry listed once
    order = [md.index(f'class="status {s}"') for s in ("NEEDS_LEGAL_REVIEW", "REQUIRED", "ALREADY_EXISTS")]
    assert order == sorted(order)


def test_report_needs_an_assessment(tmp_path):
    assert report.main(["--out", str(tmp_path / "legal")]) == 1
