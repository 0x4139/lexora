"""CK-09 … CK-23 against the fixture twins (#8) — real headless Chromium, no internet.

fixtures/site-violations (plain HTTP) must fail every one of them; fixtures/site-compliant, served
over HTTPS with HSTS (test-only certificate), must pass every one. legal/profile.yaml holds the
fixture company's "ANAF" data before the crawl, so CK-13 compares with it.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from urllib.parse import unquote

import pytest
import yaml

import crawl
from lexlib import browser, web_rules
from site_server import serve_fixture_site

pytestmark = pytest.mark.browser

CHECKS = [f"CK-{i:02d}" for i in range(9, 24)]
ACCEPTANCE = ["CK-10", "CK-11", "CK-16", "CK-19", "CK-23"]  # issue #8: fail on the violations, pass on the twin
COMPANY = {"legal_name": "MAGAZIN TEST SRL", "cui": "18547291", "reg_com": "J2015001234408",
           "address": "Str. Exemplului, nr. 10, Sector 1 Mun. București"}


@pytest.fixture(scope="module")
def chromium():
    try:
        from lexlib.browser import BrowserUnavailable, open_browser
        with open_browser("chromium"):
            pass
    except (ImportError, BrowserUnavailable) as e:
        pytest.skip(f"no headless Chromium available ({str(e).splitlines()[0]}); "
                    "install with: uvx --from 'playwright==1.60.*' playwright install chromium")


@pytest.fixture(scope="module")
def env():
    with pytest.MonkeyPatch.context() as mp:
        # the fixtures' third parties: localhost (an EEA analytics vendor) and fonts.localhost (a US font host)
        mp.setitem(web_rules.HOSTS, "localhost",
                   web_rules.HostRule("analytics.fixture_tracker", "analytics", "Fixture Analytics", "RO"))
        mp.setitem(web_rules.HOSTS, "fonts.localhost",
                   web_rules.HostRule("embeds.fixture_fonts", "embeds", "Fixture Fonts", "US"))
        mp.setitem(browser.CONTEXT_DEFAULTS, "ignore_https_errors", True)  # the HTTPS twin's self-signed certificate
        yield


def run_site(name: str, out: Path, https: bool = False) -> dict:
    out.mkdir(parents=True)
    (out / "profile.yaml").write_text(yaml.safe_dump(
        {"company": COMPANY, "_provenance": {f"company.{k}": "observed:anaf" for k in COMPANY}}, allow_unicode=True))
    with serve_fixture_site(name, https=https) as s:
        code = crawl.main([s.url, "--out", str(out), "--delay", "0"])
        log = list(s.log)
    assert code == 0
    work = out / ".lexora"
    return {"out": out, "url": s.url, "log": log,
            "checks": {c["id"]: c for c in json.loads((work / "checks.json").read_text())["checks"]},
            "meta": json.loads((work / "signals.web.json").read_text())["web_meta"]}


@pytest.fixture(scope="module")
def violations(chromium, env, tmp_path_factory):
    return run_site("site-violations", tmp_path_factory.mktemp("violations") / "legal")


@pytest.fixture(scope="module")
def compliant(chromium, env, tmp_path_factory):
    return run_site("site-compliant", tmp_path_factory.mktemp("compliant") / "legal", https=True)


# --- fail on the violations, pass on the twin -----------------------------------------------------------

@pytest.mark.parametrize("cid", CHECKS)
def test_violating_site_fails(violations, cid):
    c = violations["checks"][cid]
    assert c["result"] == "fail", c


@pytest.mark.parametrize("cid", CHECKS)
def test_compliant_twin_passes(compliant, cid):
    c = compliant["checks"][cid]
    assert c["result"] == "pass", c


@pytest.mark.parametrize("cid", ACCEPTANCE)
def test_acceptance_checks_on_the_twins(violations, compliant, cid):
    assert (violations["checks"][cid]["result"], compliant["checks"][cid]["result"]) == ("fail", "pass")


@pytest.mark.parametrize("cid", CHECKS)
def test_evidence_and_legal_basis(violations, compliant, cid):
    for run in (violations, compliant):
        c = run["checks"][cid]
        assert c["evidence"] and c["legal_basis"] and c["inventory_ids"]
        for e in c["evidence"]:
            assert e["type"] in ("url", "header", "cookie", "request", "form", "screenshot", "html")
            assert e["location"].startswith(run["url"])
            if e["type"] == "screenshot":
                assert (run["out"] / e["detail"]["path"]).read_bytes()[:4] == b"\x89PNG"


# --- what the failures point at ---------------------------------------------------------------------------

def details(run, cid, kind=None):
    return [e["detail"] for e in run["checks"][cid]["evidence"] if kind is None or e["type"] == kind]


def test_failures_name_their_cause(violations):
    ck = violations["checks"]
    assert "Fixture Fonts (US)" in ck["CK-09"]["summary"]
    assert any(d.get("host") == "fonts.localhost" and d["transfer"].startswith("outside the EEA")
               for d in details(violations, "CK-09", "request"))
    assert any(d.get("href") == "https://ec.europa.eu/consumers/odr" for d in details(violations, "CK-11"))
    assert "„129 lei”" in ck["CK-14"]["summary"]
    issues = {d.get("issue") for d in details(violations, "CK-16", "form")}
    assert issues == {"pre-ticked marketing/newsletter consent", "marketing consent bundled with accepting the terms",
                      "no privacy information or link near the form"}
    assert "Ana" in ck["CK-21"]["summary"]
    assert "cookie_policy (English" in ck["CK-22"]["summary"]
    missing = {e["location"].rsplit("/", 1)[1]: e["detail"]["missing_in_footer"]
               for e in ck["CK-23"]["evidence"] if e["type"] == "url"}
    assert "privacy policy" in missing["produs.html"] and "terms and conditions" in missing[""]
    assert any(e["type"] == "screenshot" for e in ck["CK-23"]["evidence"])


def test_ck13_reports_each_mismatch_with_anaf(violations, compliant):
    status = {d["field"]: (d["status"], d.get("on_site"), d.get("anaf")) for d in details(violations, "CK-13", "html")}
    assert status["cui"] == ("mismatch", ["99999990"], "18547291")
    assert status["reg_com"] == ("mismatch", ["J40/999/2010"], "J2015001234408")
    assert status["address"][0] == "missing" and status["legal_name"][0] == "match"
    assert {d["field"]: d["status"] for d in details(compliant, "CK-13", "html")} == {
        "cui": "match", "reg_com": "match", "address": "match", "legal_name": "match", "email": "found"}


def test_ck20_counts_axe_violations_by_impact_per_page(violations, compliant):
    pages = {e["location"]: e["detail"] for e in violations["checks"]["CK-20"]["evidence"]
             if "violations_by_impact" in e["detail"]}
    assert len(pages) == violations["meta"]["pages_crawled"]
    produs = pages[violations["url"] + "produs.html"]
    assert produs["engine"] == "axe-core 4.13.0" and produs["violations_by_impact"]["critical"] >= 1
    assert "image-alt" in {v["id"] for v in produs["violations"]}
    for p in compliant["meta"]["pages"]:
        assert p["accessibility"]["counts"] == {"critical": 0, "serious": 0, "moderate": 0, "minor": 0}, p["url"]


def test_crawler_stays_read_only(violations, compliant):
    for run in (violations, compliant):
        assert [p for m, p in run["log"] if m != "GET"] == []
        assert run["meta"]["blocked_submissions"] == []
    assert any(e["detail"].get("action", "").endswith("/retragere-submit")
               for e in compliant["checks"]["CK-17"]["evidence"])  # seen, never posted


# --- re-check after ANAF, and the compliance report ----------------------------------------------------------

def test_recheck_uses_the_current_profile(compliant, tmp_path):
    out = tmp_path / "legal"
    shutil.copytree(compliant["out"], out)
    profile = yaml.safe_load((out / "profile.yaml").read_text())
    profile.pop("company")
    (out / "profile.yaml").write_text(yaml.safe_dump(profile, allow_unicode=True))
    assert crawl.main(["--recheck", "--out", str(out)]) == 0
    doc = json.loads((out / ".lexora" / "checks.json").read_text())
    by_id = {c["id"]: c["result"] for c in doc["checks"]}
    assert by_id["CK-13"] == "inconclusive" and by_id["CK-10"] == "pass"
    profile["company"] = COMPANY
    (out / "profile.yaml").write_text(yaml.safe_dump(profile, allow_unicode=True))
    assert crawl.main(["--recheck", "--out", str(out)]) == 0
    assert {c["id"]: c["result"] for c in json.loads((out / ".lexora" / "checks.json").read_text())["checks"]}["CK-13"] == "pass"


def test_recheck_without_a_saved_crawl(tmp_path):
    assert crawl.main(["--recheck", "--out", str(tmp_path / "legal")]) == 1


def test_compliance_report_has_website_checks_by_result(violations):
    import assess
    import report
    out = violations["out"]
    assert assess.main(["--out", str(out)]) == 0
    assert report.main(["--out", str(out)]) == 0
    md = (out / ".lexora" / "compliance-report.md").read_text()
    section = md.split("## Website checks", 1)[1].split("## Values to complete", 1)[0]
    assert '<h3 class="ck fail">fail — 22</h3>' in section and '<h3 class="ck pass">pass — 1</h3>' in section
    assert section.index("CK-10 ·") < section.index("CK-03 ·")  # failures first
    assert "Legal basis: OG 38/2015" in section and "Fixture Analytics" in section  # trackers before consent
    shots = [unquote(s.split("\"")[0]) for s in section.split("<img src=\"file://")[1:]]
    assert shots and all(Path(s).exists() for s in shots)
    assert (out / "compliance-report.pdf").stat().st_size > 10000


def test_no_axe_flag_skips_the_scan(chromium, env, tmp_path):
    with serve_fixture_site("site-compliant") as s:
        assert crawl.main([s.url, "--out", str(tmp_path / "legal"), "--delay", "0", "--max-pages", "1",
                           "--consent-pages", "1", "--no-axe"]) == 0
    doc = json.loads((tmp_path / "legal" / ".lexora" / "checks.json").read_text())
    ck20 = next(c for c in doc["checks"] if c["id"] == "CK-20")
    assert ck20["result"] == "inconclusive" and "not run" in ck20["summary"]
