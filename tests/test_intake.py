"""Intake interview (#4): field registry, template field extraction, grouped questions."""

import json
import re
import shutil
from pathlib import Path

import pytest

import anaf
import generate
import intake
import profile_set
import scan_code
from lexlib import TEMPLATES_DIR
from lexlib import fields as reg
from lexlib import profile as prof
from lexlib import template_fields as tf
from lexlib.paths import OutputDir

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(__file__).parent / "data"
SHOP_DOCS = ["legal-notice", "privacy-policy", "cookie-policy", "terms-of-sale", "returns-refunds"]
ANAF_FIELDS = {"company.legal_name", "company.cui", "company.reg_com", "company.address",
               "company.vat_payer", "company.caen", "company.legal_form", "company.fiscal_address"}

# What the shop owner would answer; anything else gets a type-appropriate answer.
SHOP_ANSWERS = {
    "business.b2c": True, "business.b2b": False, "business.sells_goods": True, "business.sells_digital": False,
    "business.saas": False, "business.subscriptions": False, "business.marketplace": False,
    "business.ai_features": False, "business.children_users": False, "business.processes_cnp": False,
    "dpo.appointed": True, "automated_decisions.exists": False, "returns.seller_collects": False,
    "site.url": "https://magazin-exemplu.ro", "contact.email": "office@magazin-exemplu.ro",
    "cookies": [{"name": "_ga", "provider": "Google", "purpose": "statistici", "category": "statistici",
                 "duration": "2 ani"}],
    "processors": [{"name": "Stripe", "purpose": "plăți", "country": "IE/US", "transfer_mechanism": "CCS"}],
}


# --- helpers ----------------------------------------------------------------------

def setup_shop(tmp_path, fixture=ROOT / "fixtures" / "shop"):
    out = OutputDir.at(tmp_path / "legal").ensure()
    scan_code.main([str(fixture), "--out", str(out.root)])
    anaf.store(out, anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840))
    return out


def asked(result):
    return [q for g in result["questions"] for q in g["questions"]]


def asked_fields(result):
    return {q["field"] for q in asked(result)}


def answer_for(q):
    if q["field"] in SHOP_ANSWERS:
        return SHOP_ANSWERS[q["field"]]
    if "default" in q:
        return q["default"]
    t = q["type"]
    if t == "bool":
        return False
    if t == "int":
        return 30
    if t == "enum":
        return q["values"][0]
    if t == "list":
        if q.get("item_fields"):
            return [{name: f"valoare {name}" for name in q["item_fields"]}]
        return ["element"]
    return f"răspuns {q['field']}"


def answer(out, questions):
    """Store answers the way the agent does: through profile_set.py (user-provided)."""
    args = []
    for q in questions:
        args.append(f"{q['field']}={json.dumps(answer_for(q), ensure_ascii=False)}")
    assert profile_set.main([*args, "--out", str(out.root)]) == 0


def interview(out, docs, rounds=8):
    """Run intake, answer everything, repeat until nothing is asked. Returns all asked fields."""
    seen = []
    for _ in range(rounds):
        result = intake.run(out, docs)
        qs = asked(result)
        if not qs:
            return seen, result
        seen += [q["field"] for q in qs]
        answer(out, qs)
    raise AssertionError(f"intake did not converge: {seen}")


# --- registry coverage --------------------------------------------------------------

def conventions_placeholders():
    """Every field named in the first column of the CONVENTIONS.md placeholder table."""
    text = (ROOT / "templates" / "CONVENTIONS.md").read_text(encoding="utf-8")
    table = text.split("## Placeholder vocabulary", 1)[1].split("\n## ", 1)[0]
    out = set()
    for line in table.splitlines():
        if not line.startswith("| `"):
            continue
        cell = line.split("|")[1]
        current_list = None
        for token in re.findall(r"`([^`]+)`", cell):
            if "<" in token:
                continue  # signals.<category>: the generic row, covered per signal below
            if token.startswith("."):
                if current_list:
                    out.add(f"{current_list}{token}")
            elif token.endswith("[]"):
                current_list = token
                out.add(token)
            elif "." in token:
                out.add(token)
    return out


def template_paths():
    paths = {}
    for p in sorted(TEMPLATES_DIR.iterdir()):
        for ref in tf.extract_file(p).refs:
            paths.setdefault(ref.path, set()).add(p.name)
    return paths


def test_conventions_table_is_parsed():
    found = conventions_placeholders()
    assert len(found) > 150
    assert {"company.legal_name", "processors[].transfer_mechanism", "returns.period_days",
            "accessibility.features[]", "subscription.plans[].price"} <= found


def test_every_conventions_placeholder_has_a_registry_entry():
    registry = reg.load_registry()
    missing = sorted(p for p in conventions_placeholders()
                     if registry.entry(p) is None and registry.entry(p.removesuffix("[]")) is None)
    assert not missing, f"add these to catalog/fields.yaml: {missing}"


def test_every_template_placeholder_has_a_registry_entry():
    """Keeps future templates honest: a new placeholder needs a registry entry (and a question)."""
    registry = reg.load_registry()
    missing = {p: sorted(files) for p, files in template_paths().items() if registry.entry(p) is None}
    assert not missing, f"add these to catalog/fields.yaml: {missing}"


def test_registry_entries_are_well_formed():
    registry = reg.load_registry()
    types = {"string", "text", "bool", "int", "email", "url", "date", "enum", "list"}
    sources = {"user", "anaf", "scan", "derived", "generator", "per_contract"}
    for path, e in registry.fields.items():
        assert e.get("group") in registry.groups, path
        assert e.get("type", "string") in types, path
        assert e.get("source", "user") in sources, path
        if e.get("source") not in ("derived",):
            assert e.get("question"), f"{path} needs a question"
        if e.get("type") == "enum":
            assert e.get("values"), path
        if e.get("source") in ("scan", "derived"):
            assert e.get("derive"), f"{path} needs a derivation rule"
        if e.get("type") == "list":
            assert e.get("items") or e.get("item_fields"), f"{path}: list of what?"
            for name, item in (e.get("item_fields") or {}).items():
                assert item.get("question"), f"{path}[].{name}"
                if item.get("type") == "enum":
                    assert item.get("values"), f"{path}[].{name}"
        if e.get("ask_if"):
            assert tf.fields_in(tf.condition(e["ask_if"])) <= set(registry.fields), f"{path}: ask_if"
    assert registry.entry("returns.period_days")["default"] == 14
    assert registry.entry("cookies[].category")["values"] == ["necesare", "preferințe", "statistici", "marketing"]
    assert registry.entry("counterparty.legal_name")["source"] == "per_contract"


# --- template field extraction -------------------------------------------------------

def test_extract_dotted_paths_loops_aliases_and_guards():
    src = (
        "{{ company.legal_name }}{% if business.b2c %}{{ returns.period_days }}{% else %}{{ x.b2b_only }}{% endif %}"
        "{% for p in processors %}{{ p.name }}{% if p.transfer_mechanism %}{{ p.transfer_mechanism }}{% endif %}"
        "{{ loop.index }}{% endfor %}"
        "{% set d = returns.period_days | default(14) %}{% if d > 14 %}{{ y.long }}{% endif %}"
        "{{ contact.privacy_email | default(contact.email) }}{{ data['key'] }}"
    )
    refs = tf.extract(src).refs
    paths = {r.path for r in refs}
    assert {"company.legal_name", "business.b2c", "returns.period_days", "x.b2b_only", "processors",
            "processors[].name", "processors[].transfer_mechanism", "y.long", "contact.privacy_email",
            "contact.email", "data.key"} <= paths
    assert not any(p in ("loop", "p", "d") or p.startswith(("loop.", "p.", "d.")) for p in paths)
    by = {r.path: r for r in refs}
    assert tf.to_text(by["x.b2b_only"].guards[0]) == "not business.b2c"
    assert next(r for r in refs if r.path == "processors").is_list
    assert ("nonempty", "processors") in by["processors[].name"].guards
    assert by["contact.privacy_email"].has_fallback

    def look(values):
        return lambda p: (p in values, values.get(p))
    (guard,) = by["y.long"].guards
    assert tf.evaluate(guard, look({})) is None  # unknown
    assert tf.evaluate(guard, look({"returns.period_days": 30})) is True
    assert tf.evaluate(guard, look({"returns.period_days": None})) is False  # unset -> default(14)


def test_three_valued_logic():
    a, b = ("field", "a"), ("field", "b")
    look = lambda p: (p == "a", False)  # a known false, b unknown
    assert tf.evaluate(("and", a, b), look) is False
    assert tf.evaluate(("or", a, b), look) is None
    assert tf.evaluate(("not", b), look) is None


# --- intake on the fixture ---------------------------------------------------------

def test_fixture_asks_a_short_grouped_set_and_nothing_already_known(tmp_path):
    out = setup_shop(tmp_path)
    result = intake.run(out, SHOP_DOCS)
    fields = asked_fields(result)
    profile = prof.load(out.profile)
    # grouped, in registry order, with the expected kinds of questions
    groups = [g["group"] for g in result["questions"]]
    assert groups == sorted(groups, key=reg.load_registry().group_order)
    assert {"business_model", "contact", "dpo"} <= set(groups)
    assert {"business.b2c", "business.b2b", "dpo.appointed", "contact.email", "contact.phone"} <= fields
    # 32: the enriched privacy and cookie policies also need the processor role, the art. 32 security
    # measures and automated moderation; the new platform/review fields wait for their ask_if gates
    assert result["counts"]["required"] <= 32
    # nothing whose answer is in the profile (ANAF) or the scan signals
    assert not fields & ANAF_FIELDS
    assert not any(f.startswith("signals.") for f in fields)
    assert not any(prof.has_field(profile, f) for f in fields)
    # derived values are computed and written, never asked
    assert profile["signals"]["payments"] is True and profile["signals"]["analytics"] is True
    assert profile["_provenance"]["signals.payments"] == "derived"
    assert "consent.has_marketing" not in fields and "transfers.outside_eea" not in fields
    # conditional questions wait for the answers they depend on
    pending = {p["field"]: p for p in result["pending"]}
    assert pending["returns.period_days"]["waiting_on"] == ["business.b2c"]
    assert pending["dpo.name"]["when"] == "dpo.appointed"


def test_defaults_are_proposed_not_applied(tmp_path):
    out = setup_shop(tmp_path)
    profile_set.main(["business.b2c=true", "site.url=https://magazin-exemplu.ro", "--out", str(out.root)])
    qs = {q["field"]: q for q in asked(intake.run(out, SHOP_DOCS))}
    assert qs["returns.period_days"]["default"] == 14
    assert "OUG 34/2014" in qs["returns.period_days"]["default_note"]
    assert qs["links.privacy_policy"]["default"] == "https://magazin-exemplu.ro/politica-de-confidentialitate"
    assert qs["contact.address"]["default"] == prof.load(out.profile)["company"]["address"]
    assert qs["contact.address"]["optional"] is True
    # the scan (#5) pre-fills processors[] with provenance observed:code; intake then asks only
    # for item fields the scan can't know, such as the transfer mechanism
    vendors = {p["name"]: p for p in prof.load(out.profile)["processors"]}
    assert vendors["Stripe"]["country"] == "IE/US"
    assert vendors["Stripe"]["provenance"] == "observed:code"
    assert "processors" not in qs
    assert "Stripe" in " ".join(qs["processors[].transfer_mechanism"]["missing_in_items"])
    profile = prof.load(out.profile)
    for f in ("returns.period_days", "links.privacy_policy"):
        assert not prof.has_field(profile, f)


def test_scan_findings_are_proposed(tmp_path):
    """What the scan saw is proposed (never applied): AI features, the newsletter's e-mail service."""
    out = setup_shop(tmp_path)
    qs = {q["field"]: q for q in asked(intake.run(out, ["ai-transparency", "newsletter-notice", "privacy-policy"]))}
    assert qs["business.ai_features"]["default"] is True
    assert qs["newsletter.provider"]["default"].startswith("Mailchimp")
    assert not prof.has_field(prof.load(out.profile), "business.ai_features")
    # nothing detected proposes nothing: the scan can miss a feature
    site = tmp_path / "bare"
    (site / "app").mkdir(parents=True)
    (site / "app" / "page.tsx").write_text("export default () => <p>Bună ziua</p>;\n")
    bare = OutputDir.at(site / "legal").ensure()
    scan_code.main([str(site), "--out", str(bare.root)])
    qs = {q["field"]: q for q in asked(intake.run(bare, ["privacy-policy"]))}
    assert "default" not in qs.get("business.ai_features", {})


def test_answers_persist_with_provenance_and_second_run_asks_nothing(tmp_path):
    out = setup_shop(tmp_path)
    seen, final = interview(out, SHOP_DOCS)
    assert len(seen) == len(set(seen)), "a question was asked twice"
    assert {"returns.period_days", "dpo.name", "delivery.zones"} <= set(seen)  # asked once their gate was answered
    profile = prof.load(out.profile)
    assert all(profile["_provenance"][f] == "user-provided" for f in seen if "[]." not in f)
    for f in (f for f in seen if "[]." in f):  # list-item fields carry per-item provenance
        lst, name = f.split("[].", 1)
        assert all(it["field_provenance"][name] == "user-provided" for it in prof.get_field(profile, lst))
    assert final["counts"]["questions"] == 0 and not final["pending"]
    # derived from the answers
    assert profile["transfers"]["outside_eea"] is True
    assert profile["consent"]["has_statistics"] is True and profile["consent"]["has_marketing"] is False
    # a second run asks nothing
    again = intake.run(out, SHOP_DOCS)
    assert asked(again) == [] and again["pending"] == []


def test_known_false_condition_skips_its_questions(tmp_path):
    out = setup_shop(tmp_path)
    profile_set.main(["business.b2c=false", "dpo.appointed=false", "--out", str(out.root)])
    result = intake.run(out, SHOP_DOCS, ask_all=True)
    fields = asked_fields(result)
    assert not any(f.startswith("returns.") for f in fields)
    assert "dpo.name" not in fields and "dpo.email" not in fields
    assert {"returns.period_days", "dpo.name"} <= set(result["not_asked"]["not_relevant"])


def test_platform_and_review_questions_wait_for_their_ask_if_gates(tmp_path):
    out = setup_shop(tmp_path)  # no reviews or user content in the fixture
    docs = ["privacy-policy", "terms-and-conditions", "platform-business-terms", "review-moderation-policy"]
    platform = ("marketplace.", "p2b.", "ranking.", "reviews.", "moderation.", "links.business_terms")
    first = intake.run(out, docs)
    assert not any(f.startswith(platform) for f in asked_fields(first))
    pending = {p["field"]: p for p in first["pending"]}
    assert pending["p2b.change_notice_days"]["waiting_on"] == ["business.marketplace"]
    assert pending["p2b.mediators"]["when"] == "business.marketplace and not company.small_enterprise"
    assert "reviews.verified" in first["not_asked"]["not_relevant"]  # scan found no reviews

    profile_set.main(["business.marketplace=false", "--out", str(out.root)])
    result = intake.run(out, docs, ask_all=True)
    assert not any(f.startswith(platform) for f in asked_fields(result))
    assert {"p2b.change_notice_days", "marketplace.lead_requests", "ranking.parameters",
            "moderation.timing"} <= set(result["not_asked"]["not_relevant"])

    profile_set.main(["business.marketplace=true", "--out", str(out.root)])
    qs = {q["field"]: q for q in asked(intake.run(out, docs))}
    assert {"marketplace.transactions", "ranking.parameters", "moderation.timing", "links.business_terms"} <= set(qs)
    assert qs["p2b.change_notice_days"]["default"] == 15 and "P2B" in qs["p2b.change_notice_days"]["default_note"]
    assert "reviews.verified" not in qs


def test_new_signal_triggers_only_the_questions_it_needs(tmp_path):
    site = tmp_path / "site"
    shutil.copytree(ROOT / "fixtures" / "shop", site)
    # start from a shop without a newsletter (the fixture has one since #5)
    (site / "app" / "components" / "NewsletterForm.tsx").unlink()
    shutil.rmtree(site / "app" / "api" / "newsletter")
    pkg = json.loads((site / "package.json").read_text())
    pkg["dependencies"] = {k: v for k, v in pkg["dependencies"].items() if "mailchimp" not in k}
    (site / "package.json").write_text(json.dumps(pkg))
    out = setup_shop(tmp_path, site)
    interview(out, SHOP_DOCS)
    assert asked(intake.run(out, SHOP_DOCS)) == []
    (site / "app" / "newsletter").mkdir()
    (site / "app" / "newsletter" / "page.tsx").write_text(
        '<form action="/api/subscribe"><input type="email" name="email" /><button>Abonează-te</button></form>\n')
    scan_code.main([str(site), "--out", str(out.root)])
    result = intake.run(out, SHOP_DOCS, ask_all=True)
    assert prof.load(out.profile)["signals"]["newsletter"] is True
    fields = asked_fields(result)
    assert fields and all(f.startswith("newsletter.") for f in fields), fields
    assert fields == {"newsletter.soft_opt_in", "newsletter.sms"}


def test_unanswered_fields_stay_unset_and_render_as_gaps(tmp_path):
    out = setup_shop(tmp_path)
    result = intake.run(out, ["legal-notice"], skip=["contact.phone", "company.share_capital"])
    fields = asked_fields(result)
    assert "contact.phone" not in fields and "company.share_capital" not in fields
    assert set(result["not_asked"]["skipped"]) == {"contact.phone", "company.share_capital"}
    profile = prof.load(out.profile)
    assert not prof.has_field(profile, "contact.phone")
    assert generate.main(["--out", str(out.root), "--only", "legal-notice"]) == 0
    md = (out.md / "informatii-despre-companie.md").read_text()
    assert "[DE COMPLETAT: contact.phone]" in md and "[DE COMPLETAT: company.share_capital]" in md
    assert "contact.phone" not in asked_fields(intake.run(out, ["legal-notice"]))  # not asked again


def test_user_answer_wins_over_derivation_and_stale_derivations_are_dropped(tmp_path):
    out = setup_shop(tmp_path)
    profile_set.main(["signals.newsletter=true", "--out", str(out.root)])
    intake.run(out, SHOP_DOCS)
    profile = prof.load(out.profile)
    assert profile["signals"]["newsletter"] is True
    assert profile["_provenance"]["signals.newsletter"] == "user-provided"
    # the scan output disappears: values derived from it go too
    for p in out.work.glob("signals.*.json"):
        p.unlink()
    result = intake.run(out, SHOP_DOCS)
    profile = prof.load(out.profile)
    assert not prof.has_field(profile, "signals.payments")
    assert profile["signals"]["newsletter"] is True
    assert "signals.contact_form" in asked_fields(result)  # no scan: ask the user instead


def test_without_anaf_only_the_cui_is_asked(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    result = intake.run(out, ["legal-notice"])
    fields = asked_fields(result)
    assert "company.cui" in fields
    assert not fields & (ANAF_FIELDS - {"company.cui"})
    assert "company.legal_name" in result["not_asked"]["needs_anaf"]


def test_per_contract_fields_are_not_asked_at_intake(tmp_path):
    out = setup_shop(tmp_path)
    result = intake.run(out, ["dpa"], ask_all=True)
    fields = asked_fields(result)
    assert not any(f.startswith(("counterparty.", "dpa.")) for f in fields)
    assert "counterparty.legal_name" in result["not_asked"]["per_contract"]


def test_default_documents_come_from_the_generated_manifest(tmp_path):
    out = setup_shop(tmp_path)
    assert intake.run(out)["documents"] == sorted(
        {intake.read_template(p).slug for p in TEMPLATES_DIR.iterdir()})
    generate.main(["--out", str(out.root), "--only", "legal-notice"])
    assert intake.run(out)["documents"] == ["legal-notice"]


def test_item_fields_missing_from_a_known_list_are_asked(tmp_path):
    out = setup_shop(tmp_path)
    profile_set.main(['processors=[{name: Stripe, purpose: plăți}]', "--out", str(out.root)])
    qs = {q["field"]: q for q in asked(intake.run(out, ["privacy-policy"]))}
    assert qs["processors[].country"]["missing_in_items"] == ["Stripe"]
    assert "processors" not in qs


def test_cli_prints_json(tmp_path, capsys):
    out = setup_shop(tmp_path)
    capsys.readouterr()
    assert intake.main(["--out", str(out.root), "--docs", "legal-notice"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["documents"] == ["legal-notice"] and data["questions"]


@pytest.mark.parametrize("country,outside", [
    ("IE/US", True), ("Irlanda", False), ("DE, FR", False), ("SUA", True), ("UE", False), ("Marte", None),
])
def test_country_outside_eea(country, outside):
    assert reg.country_outside_eea(country) is outside


def test_profile_set_list_item_assignments(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    profile_set.main(['processors=[{name: Stripe, country: IE}, {name: Mailchimp}]', "--out", str(out.root)])
    profile_set.main(["processors[].transfer_mechanism=SCC", "processors[mailchimp].country=US", "--out", str(out.root)])
    items = {p["name"]: p for p in prof.load(out.profile)["processors"]}
    assert items["Stripe"]["transfer_mechanism"] == "SCC" and items["Mailchimp"]["country"] == "US"
    assert items["Mailchimp"]["field_provenance"]["country"] == "user-provided"
