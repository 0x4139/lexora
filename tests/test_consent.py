"""Consent passes (#7) against local fixture sites — real headless Chromium, no internet.

fixtures/site-violations: tracker before consent, accept-only first layer, pre-ticked
category, a reject that doesn't work, no reopen link, no policy links in the banner.
fixtures/site-compliant: its compliant twin. fixtures/site: no banner at all.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

import crawl
from lexlib import consent, web_rules
from site_server import serve_fixture_site

pytestmark = pytest.mark.browser

CONSENT_CHECKS = [f"CK-0{i}" for i in range(1, 9)]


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
def tracker_host():
    with pytest.MonkeyPatch.context() as mp:
        # the fixtures' "third party" is localhost; give it a vendor so CK-02 / CK-05 see a tracker
        mp.setitem(web_rules.HOSTS, "localhost",
                   web_rules.HostRule("analytics.fixture_tracker", "analytics", "Fixture Analytics", "RO"))
        yield


def run_site(name: str, out: Path, *args: str) -> dict:
    with serve_fixture_site(name) as s:
        before = len(s.log)
        code = crawl.main([s.url, "--out", str(out), "--delay", "0", *args])
        log = s.log[before:]
    assert code == 0
    work = out / ".lexora"
    checks = {c["id"]: c for c in json.loads((work / "checks.json").read_text())["checks"]}
    signals = (work / "signals.web.json")
    meta = json.loads(signals.read_text())["web_meta"] if signals.exists() else None
    profile = yaml.safe_load((out / "profile.yaml").read_text()) if (out / "profile.yaml").exists() else {}
    return {"out": out, "checks": checks, "meta": meta, "profile": profile, "log": log}


@pytest.fixture(scope="module")
def violations(chromium, tracker_host, tmp_path_factory):
    return run_site("site-violations", tmp_path_factory.mktemp("violations") / "legal")


@pytest.fixture(scope="module")
def compliant(chromium, tracker_host, tmp_path_factory):
    return run_site("site-compliant", tmp_path_factory.mktemp("compliant") / "legal")


@pytest.fixture(scope="module")
def no_banner(chromium, tracker_host, tmp_path_factory):
    return run_site("site", tmp_path_factory.mktemp("nobanner") / "legal", "--max-pages", "3")


# --- the checks -----------------------------------------------------------------------------------------

@pytest.mark.parametrize("cid,needle", [
    ("CK-01", "_ga (statistici)"),
    ("CK-02", "Fixture Analytics"),
    ("CK-04", "no reject-all control on the banner's first layer"),
    ("CK-05", "_ga"),
    ("CK-06", "Statistici"),
    ("CK-07", "5 of 5 pages"),
    ("CK-08", "banner links neither"),
])
def test_violating_site_fails_the_right_checks(violations, cid, needle):
    c = violations["checks"][cid]
    assert c["result"] == "fail", c
    assert needle in c["summary"]


def test_violating_site_has_a_banner(violations):
    assert violations["checks"]["CK-03"]["result"] == "pass"  # the banner exists; it is just non-compliant


@pytest.mark.parametrize("cid", CONSENT_CHECKS)
def test_compliant_twin_passes(compliant, cid):
    c = compliant["checks"][cid]
    assert c["result"] == "pass", c


@pytest.mark.parametrize("cid", CONSENT_CHECKS)
def test_checks_carry_evidence_and_legal_basis(violations, compliant, cid):
    for run in (violations, compliant):
        c = run["checks"][cid]
        assert c["evidence"] and c["legal_basis"] and c["inventory_ids"]
        for e in c["evidence"]:
            assert e["type"] in ("url", "header", "cookie", "request", "form", "screenshot", "html")
            assert e["location"].startswith("http://127.0.0.1:")
            if e["type"] == "screenshot":
                assert (run["out"] / e["detail"]["path"]).read_bytes()[:4] == b"\x89PNG"


def test_failing_evidence_points_at_the_cause(violations):
    ck = violations["checks"]
    ck05 = ck["CK-05"]["evidence"]
    assert any(e["type"] == "cookie" and e["detail"]["name"] == "_ga" and e["detail"]["after"] == "reject" for e in ck05)
    assert any(e["type"] == "request" and e["detail"]["host"] == "localhost" for e in ck05)
    assert any(e["type"] == "screenshot" for e in ck05)
    pre = [e for e in ck["CK-06"]["evidence"] if e["type"] == "html" and e["detail"]["checked"]]
    assert {e["detail"]["label"] for e in pre} == {"Necesare", "Statistici"}
    ck04 = {e["detail"].get("control"): e for e in ck["CK-04"]["evidence"] if e["type"] == "html"}
    assert ck04["accept"]["detail"]["text"] == "Accept toate" and "reject" not in ck04
    assert any(e["type"] == "screenshot" and "banner" in e["detail"]["path"] for e in ck["CK-04"]["evidence"])


def test_reject_reached_through_settings_layer_when_not_on_first_layer(violations):
    recs = violations["meta"]["consent"]["reject_pass"]
    assert recs and all(r["choice"]["method"] == "settings_layer" for r in recs)
    assert recs[0]["choice"]["control"]["text"] == "Refuz toate" and recs[0]["choice"]["via"]["text"] == "Setări"


def test_prominence_measured_on_compliant_first_layer(compliant):
    ev = next(e for e in compliant["checks"]["CK-04"]["evidence"] if "area_ratio" in e["detail"])
    assert ev["detail"]["area_ratio"] == 1.0 and ev["detail"]["font_size_ratio"] == 1.0
    assert ev["detail"]["text_contrast_reject"] >= 4.5


# --- passes and fresh contexts --------------------------------------------------------------------------

def test_passes_run_on_priority_pages_only(compliant):
    c = compliant["meta"]["consent"]
    assert c["passes_run"] and compliant["meta"]["passes"] == ["pre-consent", "reject", "accept"]
    paths = [u.split("/", 3)[3] for u in c["priority_pages"]]
    assert paths == ["", "termeni-si-conditii.html", "politica-de-confidentialitate.html", "politica-cookies.html",
                     "declaratie-accesibilitate.html", "retragere-din-contract.html", "contact.html"]
    assert "produs.html" not in paths  # an ordinary link: pre-consent pass only
    assert [r["url"] for r in c["reject_pass"]] == [r["url"] for r in c["accept_pass"]] == c["priority_pages"]


@pytest.mark.parametrize("run_name", ["violations", "compliant"])
def test_each_pass_runs_in_a_fresh_context(run_name, request):
    meta = request.getfixturevalue(run_name)["meta"]
    c = meta["consent"]
    for kind in ("reject", "accept"):
        for r in c[f"{kind}_pass"]:
            # the banner shows on every load: no consent cookie carried over from another pass or page
            assert r["banner_before"], (kind, r["url"])
            assert r["choice"]["method"], r
            assert not r["banner_after_reload"]  # ...and the choice made in this context is remembered in it
    for r in c["reject_pass"]:
        assert "_fbp" not in {x["name"] for x in r["cookies"]}  # set only by accepting: never leaks into reject
    for r in c["accept_pass"]:
        assert "_fbp" in {x["name"] for x in r["cookies"]}
    for p in meta["pages"]:  # the pre-consent pass never sees a consent cookie either
        assert "cookie_consent" not in {x["name"] for x in p["cookies"]}
        assert p["consent"]["banner"]


def test_compliant_reject_pass_is_clean_and_accept_pass_loads_trackers(compliant):
    c = compliant["meta"]["consent"]
    for r in c["reject_pass"]:
        assert {x["name"] for x in r["cookies"]} == {"PHPSESSID", "cookie_consent"}
        assert r["third_party_requests"] == [] and r["local_storage"] == []
        assert r["reopen"] and r["reopen"][0]["text"] == "Setări cookie-uri"
    for r in c["accept_pass"]:
        assert {h["host"] for h in r["third_party_requests"]} == {"localhost"}
        assert r["local_storage"] == ["_tp_seen"]


def test_settings_layer_opened_untouched(compliant):
    s = compliant["meta"]["consent"]["settings_layer"]
    assert s["opened"] and s["settings_control"]["text"] == "Setări"
    by_label = {t["label"]: t for t in s["toggles"]}
    assert by_label["Strict necesare"] == {**by_label["Strict necesare"], "checked": True, "disabled": True,
                                           "category": "necessary"}
    assert all(not by_label[k]["checked"] and by_label[k]["category"] == "non_essential"
               for k in ("Preferințe", "Statistici", "Marketing"))


def test_consent_manager_recorded(compliant):
    meta = compliant["meta"]
    assert meta["consent_manager"] == "generic"
    assert meta["consent"]["manager"]["how"] == "button text"
    assert "consent.manager" not in (compliant["profile"].get("consent") or {})  # only known CMPs go to the profile


def test_never_submits_forms_or_posts_during_passes(violations, compliant):
    for run in (violations, compliant):
        assert [p for m, p in run["log"] if m != "GET"] == []
        assert run["meta"]["blocked_submissions"] == []


# --- cookie inventory -------------------------------------------------------------------------------------

def test_cookie_inventory_categories(compliant):
    inv = {c["name"]: c for c in compliant["meta"]["cookie_inventory"]}
    assert {k: v["category"] for k, v in inv.items()} == {
        "PHPSESSID": "necesare", "cookie_consent": "necesare", "pll_language": "preferințe",
        "_ga": "statistici", "_fbp": "marketing", "fixture_ab": None}
    assert inv["fixture_ab"]["note"].startswith("unknown cookie") and inv["fixture_ab"]["purpose"] is None
    assert inv["_ga"]["provider"] == "Google Analytics" and inv["_fbp"]["provider"].startswith("Meta")
    assert inv["PHPSESSID"]["duration"] == "sesiune" and inv["_fbp"]["duration"] == "3 luni"
    assert inv["pll_language"]["duration"] == "1 an" and inv["cookie_consent"]["duration"] == "6 luni"
    assert inv["PHPSESSID"]["seen_in"] == ["pre-consent", "accept"] and inv["_ga"]["seen_in"] == ["accept"]
    post = {c["name"] for c in compliant["meta"]["post_consent_cookies"]}
    assert post == set(inv)
    assert {c["name"] for c in compliant["meta"]["pre_consent_cookies"]} == {"PHPSESSID"}
    assert {c["name"] for c in compliant["meta"]["post_reject_cookies"]} == {"PHPSESSID", "cookie_consent"}


def test_cookie_inventory_prefills_profile(compliant):
    prof = compliant["profile"]
    assert prof["_provenance"]["cookies"] == "observed:web"
    items = {c["name"]: c for c in prof["cookies"]}
    assert items["_ga"] == {"name": "_ga", "provider": "Google Analytics", "category": "statistici",
                            "purpose": items["_ga"]["purpose"], "duration": items["_ga"]["duration"],
                            "provenance": "observed:web"}
    assert "category" not in items["fixture_ab"] and "purpose" not in items["fixture_ab"]  # intake asks


def test_accept_only_trackers_become_signals(compliant):
    doc = json.loads((compliant["out"] / ".lexora" / "signals.web.json").read_text())
    sig = {s["key"]: s for s in doc["signals"]}
    ev = sig["analytics.fixture_tracker"]["evidence"][0]["detail"]
    assert ev["pre_consent"] is False and ev["after"] == "accept"
    assert {"cookies.analytics", "cookies.advertising", "cookies.necessary"} <= set(sig)
    hosts = {h["host"]: h for h in compliant["meta"]["third_party_hosts"]}
    assert hosts["localhost"]["passes"] == ["accept"] and hosts["localhost"]["pages"] == []


def test_recrawl_keeps_user_provided_cookies(chromium, tracker_host, tmp_path):
    out = tmp_path / "legal"
    out.mkdir()
    (out / "profile.yaml").write_text(yaml.safe_dump({
        "cookies": [{"name": "_ga", "provider": "Google", "purpose": "statistici proprii", "category": "statistici",
                     "duration": "2 ani"}],
        "_provenance": {"cookies": "user-provided"}}, allow_unicode=True))
    run = run_site("site-compliant", out, "--consent-pages", "1")
    items = run["profile"]["cookies"]
    assert items[0] == {"name": "_ga", "provider": "Google", "purpose": "statistici proprii",
                        "category": "statistici", "duration": "2 ani"}
    assert {i["name"] for i in items[1:]} == {"PHPSESSID", "cookie_consent", "pll_language", "_fbp", "fixture_ab"}
    assert run["profile"]["_provenance"]["cookies"] == "user-provided"


# --- no banner ----------------------------------------------------------------------------------------------

def test_no_banner_skips_passes_and_says_so(no_banner):
    meta = no_banner["meta"]
    assert meta["consent_manager"] is None and meta["passes"] == ["pre-consent"]
    c = meta["consent"]
    assert c["passes_run"] is False and c["reject_pass"] == [] and c["accept_pass"] == []
    assert "reject and accept passes were skipped" in c["note"]
    assert meta["post_consent_cookies"] is None
    shots = {p.name for p in (no_banner["out"] / ".lexora" / "shots").iterdir()}
    assert not any(s.startswith(("reject-", "accept-", "settings-")) for s in shots)
    ck = no_banner["checks"]
    assert ck["CK-03"]["result"] == "fail"
    for cid in ("CK-04", "CK-05", "CK-06", "CK-07"):
        assert ck[cid]["result"] == "inconclusive" and "passes were skipped" in ck[cid]["summary"]
        assert c["note"] in json.dumps(ck[cid]["evidence"], ensure_ascii=False)


def test_no_banner_reported_in_cli_summary(chromium, tracker_host, tmp_path, capsys):
    with serve_fixture_site("site") as s:
        assert crawl.main([s.url, "--out", str(tmp_path / "legal"), "--delay", "0", "--max-pages", "1"]) == 0
    summary = json.loads(capsys.readouterr().out)
    assert summary["consent_manager"] is None
    assert summary["consent_passes"]["run"] is False and "skipped" in summary["consent_passes"]["note"]


# --- late banner ----------------------------------------------------------------------------------------

def test_late_banner_with_late_handlers(chromium, tracker_host, tmp_path):
    """A banner injected after `load` is still found, and a first click that lands before its handlers
    are bound is retried, so the reject / accept choices stick (seen on a large Romanian shop)."""
    r = run_site("site-late-banner", tmp_path / "legal", "--max-pages", "2", "--no-axe")
    consent = r["meta"]["consent"]
    assert consent["passes_run"], consent["note"]
    assert r["checks"]["CK-03"]["result"] == "pass"
    for rec in consent["reject_pass"] + consent["accept_pass"]:
        assert rec["choice"]["method"] == "first_layer", rec
        assert not rec["banner_after_reload"], rec
    assert any(rec["choice"].get("retried") for rec in consent["reject_pass"] + consent["accept_pass"])


# --- consent manager detection --------------------------------------------------------------------------

CMP_PAGES = {
    "onetrust": ('<div id="onetrust-consent-sdk"><div id="onetrust-banner-sdk"><p>We use cookies.</p>'
                 '<button id="onetrust-pc-btn-handler">Cookie Settings</button>'
                 '<button id="onetrust-reject-all-handler">Reject All</button>'
                 '<button id="onetrust-accept-btn-handler">Accept All Cookies</button></div></div>',
                 ("Accept All Cookies", "Reject All", "Cookie Settings")),
    "cookiebot": ('<div id="CybotCookiebotDialog"><p>Acest site folosește cookie-uri.</p>'
                  '<button id="CybotCookiebotDialogBodyButtonDecline">Refuză</button>'
                  '<button id="CybotCookiebotDialogBodyLevelButtonCustomize">Personalizează</button>'
                  '<button id="CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll">Permite toate</button></div>',
                  ("Permite toate", "Refuză", "Personalizează")),
    "cookieyes": ('<div class="cky-consent-container"><div class="cky-consent-bar"><p>Folosim cookie-uri.</p>'
                  '<button class="cky-btn cky-btn-customize">Personalizează</button>'
                  '<button class="cky-btn cky-btn-reject">Respinge tot</button>'
                  '<button class="cky-btn cky-btn-accept">Acceptă tot</button></div></div>',
                  ("Acceptă tot", "Respinge tot", "Personalizează")),
    "complianz": ('<div class="cmplz-cookiebanner"><div class="cmplz-message">Folosim cookie-uri.</div>'
                  '<button class="cmplz-btn cmplz-accept">Accept</button>'
                  '<button class="cmplz-btn cmplz-deny">Refuz</button>'
                  '<button class="cmplz-btn cmplz-view-preferences">Vezi preferințele</button></div>',
                  ("Accept", "Refuz", "Vezi preferințele")),
    "termly": ('<div id="termly-code-snippet-support"><div data-tid="banner-container"><p>We use cookies.</p>'
               '<button data-tid="banner-decline">Decline</button><button data-tid="banner-accept">Accept</button>'
               '</div></div>', ("Accept", "Decline", None)),
    "generic": ('<div style="position:fixed;bottom:0"><p>Acest site folosește module cookie.</p>'
                '<button>Doar necesare</button> <button>Setări</button> <button>Acceptă toate</button></div>',
                ("Acceptă toate", "Doar necesare", "Setări")),
}


@pytest.fixture(scope="module")
def page(chromium):
    from lexlib.browser import open_browser
    with open_browser("chromium") as session:
        ctx = session.new_context()
        yield ctx.new_page()
        ctx.close()


@pytest.mark.parametrize("cmp", list(CMP_PAGES))
def test_cmp_detection(page, cmp):
    html, (accept, reject, settings) = CMP_PAGES[cmp]
    page.set_content(f"<html><body><main><h1>Magazin</h1></main>{html}</body></html>")
    det = consent.detect(page)
    assert det["cmp"] == cmp and consent.banner_found(det)
    ctl = det["controls"]
    assert ctl["accept"]["text"] == accept and ctl["reject"]["text"] == reject
    assert (ctl["settings"] or {}).get("text") == settings
    assert page.locator('[data-lexora-control="reject"]').inner_text() == reject  # marked for clicking


def test_generic_english_banner_and_reopen_controls(page):
    page.set_content('<html><body><div class="cookie-notice" style="position:fixed;bottom:0">'
                     '<p>We use cookies. <a href="/cookies">Cookie policy</a></p>'
                     '<button>Manage preferences</button><button>Reject all</button><button>Accept all</button></div>'
                     '<footer><a href="#" onclick="return false">Cookie settings</a></footer>'
                     '<button class="cky-btn-revisit" aria-label="Consent preferences">🍪</button></body></html>')
    det = consent.detect(page)
    assert det["cmp"] == "generic"
    assert [det["controls"][k]["text"] for k in ("accept", "reject", "settings")] == \
        ["Accept all", "Reject all", "Manage preferences"]
    assert det["links"][0]["text"] == "Cookie policy"
    assert {r["text"] for r in det["reopen"]} >= {"Cookie settings", "Consent preferences"}


def test_no_banner_detected(page):
    page.set_content('<html><body><form><input type="email"><button>Abonează-te</button></form>'
                     '<button>OK</button><p>Produse noi în fiecare săptămână.</p></body></html>')
    det = consent.detect(page)
    assert det["cmp"] is None and not consent.banner_found(det) and det["banner"] is None


def test_cmp_loaded_without_banner_is_identified_but_not_actionable(page):
    page.set_content('<html><body><div id="onetrust-consent-sdk"></div><p>Magazin</p></body></html>')
    det = consent.detect(page)
    assert det["cmp"] == "onetrust" and det["banner"] is None and not consent.banner_found(det)

