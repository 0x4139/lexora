"""Website crawl (#6) against the local fixture site — real headless Chromium, no internet."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlsplit

import pytest

import crawl
from lexlib import checks, signals as sig, web_rules
from lexlib.paths import OutputDir
from site_server import serve_fixture_site

pytestmark = pytest.mark.browser

DATA = Path(__file__).parent / "data"
LEGAL = {
    "terms": "/termeni-si-conditii.html",
    "privacy_policy": "/politica-de-confidentialitate.html",
    "cookie_policy": "/politica-cookies.html",
    "returns": "/politica-retur.html",
    "anpc": "/anpc.html",
    "legal_notice": "/informatii-companie.html",
}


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
def site():
    with serve_fixture_site() as s:
        with pytest.MonkeyPatch.context() as mp:
            # the fixture's "third party" is localhost; give it a vendor so host mapping is exercised
            mp.setitem(web_rules.HOSTS, "localhost",
                       web_rules.HostRule("analytics.fixture_tracker", "analytics", "Fixture Analytics", "RO"))
            yield s


def run_crawl(site, out: Path, *args: str):
    before, tp_before = len(site.log), len(site.third_party_log)
    code = crawl.main([site.url, "--out", str(out), "--delay", "0", *args])
    return code, site.log[before:], site.third_party_log[tp_before:]


@pytest.fixture(scope="module")
def full(chromium, site, tmp_path_factory):
    out = tmp_path_factory.mktemp("full") / "legal"
    code, log, tp_log = run_crawl(site, out, "--max-pages", "40")
    assert code == 0
    doc = json.loads((out / ".lexora" / "signals.web.json").read_text())
    return {"out": out, "log": log, "tp_log": tp_log, "doc": doc, "meta": doc["web_meta"]}


@pytest.fixture(scope="module")
def small(chromium, site, tmp_path_factory):
    out = tmp_path_factory.mktemp("small") / "legal"
    code, log, _ = run_crawl(site, out, "--max-pages", "12")
    assert code == 0
    return {"out": out, "log": log, "meta": json.loads((out / ".lexora" / "signals.web.json").read_text())["web_meta"]}


def path(url: str) -> str:
    return urlsplit(url).path


def page(meta, p: str) -> dict:
    return next(x for x in meta["pages"] if path(x["url"]) == p)


# --- crawl scope ---------------------------------------------------------------------------------

def test_priority_order_legal_contact_signup_cart_checkout_first(small):
    order = [path(p["url"]) for p in small["meta"]["pages"]]
    assert order[0] == "/"
    assert set(order[1:7]) == set(LEGAL.values())
    assert order[7:11] == ["/contact.html", "/cont.html", "/cos.html", "/checkout.html"]


def test_max_pages_honoured_and_rest_left_unvisited(small):
    meta = small["meta"]
    assert meta["max_pages"] == 12 and meta["pages_crawled"] == 12 == len(meta["pages"])
    fetched_pages = [p for m, p in small["log"] if m == "GET" and (p.endswith(".html") or p == "/")]
    assert len(fetched_pages) == 12  # the browser loaded nothing beyond the cap
    assert any(path(x["url"]).startswith("/produs-") for x in meta["not_queued"])


def test_robots_txt_respected(full):
    assert not any(p.startswith("/privat/") for _, p in full["log"])
    assert {"url": full["doc"]["target"] + "privat/secret.html", "reason": "disallowed by robots.txt"} \
        in full["meta"]["skipped"]
    assert full["meta"]["robots"][0]["status"] == 200


def test_never_submits_forms_or_adds_to_cart(full, small):
    for run in (full, small):
        assert [p for m, p in run["log"] if m != "GET"] == []
        assert not any("add-to-cart" in p for _, p in run["log"])
    assert full["meta"]["blocked_submissions"] == []
    assert any(s["reason"].startswith("unsafe") and "add-to-cart" in s["url"] for s in full["meta"]["skipped"])


def test_same_site_only(full):
    meta = full["meta"]
    assert meta["pages_crawled"] == 28  # every fixture page except the robots-disallowed one
    assert {urlsplit(p["url"]).hostname for p in meta["pages"]} == {"127.0.0.1"}
    # third-party server only served the tag, never a page; external links are recorded, not followed
    assert {p.split("?")[0] for _, p in full["tp_log"]} == {"/tracker.js", "/collect.gif"}
    ext = {e["href"] for e in page(meta, "/")["external_links"]}
    assert {"https://reclamatiisal.anpc.ro/", "https://ec.europa.eu/consumers/odr"} <= ext


def test_www_and_apex_are_one_site():
    assert web_rules.same_site("www.magazin.ro", "magazin.ro")
    assert web_rules.same_site("MAGAZIN.ro", "www.magazin.ro")
    assert not web_rules.same_site("shop.magazin.ro", "magazin.ro")
    assert not web_rules.same_site("localhost", "127.0.0.1")
    assert crawl.page_key("https://www.magazin.ro/a#x") == crawl.page_key("http://magazin.ro/a")


# --- pre-consent records ---------------------------------------------------------------------------

def test_cookies_recorded_with_attributes_and_page(full):
    home = page(full["meta"], "/")
    cookies = {c["name"]: c for c in home["cookies"]}
    assert cookies["PHPSESSID"] == {"name": "PHPSESSID", "domain": "127.0.0.1", "path": "/", "expires": "session",
                                    "httpOnly": True, "secure": False, "sameSite": "Lax"}
    assert cookies["_ga"]["expires"] != "session" and cookies["_ga"]["httpOnly"] is False
    agg = {c["name"]: c for c in full["meta"]["pre_consent_cookies"]}
    assert agg["_ga"]["class"] == "analytics" and agg["_ga"]["first_seen_on"] == home["url"]
    assert agg["PHPSESSID"]["class"] == "necessary"


def test_storage_and_third_party_requests_recorded(full):
    home = page(full["meta"], "/")
    assert home["local_storage"] == ["_tp_seen"] and home["session_storage"] == ["_tp_session"]
    tp = {h["host"]: h for h in home["third_party_requests"]}
    assert tp["localhost"]["vendor"] == "Fixture Analytics" and tp["localhost"]["count"] >= 2
    assert "tracker.js" in tp["localhost"]["sample_url"]
    hosts = {h["host"]: h for h in full["meta"]["third_party_hosts"]}
    assert len(hosts["localhost"]["pages"]) == 28


def test_forms_recorded_with_fields_and_checkbox_state(full):
    contact = page(full["meta"], "/contact.html")
    form = next(f for f in contact["forms"] if f["id"] == "contact")
    assert form["kind"] == "contact" and form["method"] == "post" and form["action"].endswith("/contact-submit")
    boxes = {f["name"]: f for f in form["fields"] if f["type"] == "checkbox"}
    assert boxes["gdpr"]["checked"] is False and "confidențialitate" in boxes["gdpr"]["label"]
    assert boxes["newsletter_optin"]["checked"] is True and "newsletter" in boxes["newsletter_optin"]["label"]
    assert {"name", "email", "phone", "message"} <= {f["name"] for f in form["fields"]}


def test_screenshots_saved(full):
    for p in full["meta"]["pages"]:
        shot = full["out"] / p["screenshot"]
        assert shot.exists() and shot.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"


# --- signals ------------------------------------------------------------------------------------------

def test_signal_file_shape(full):
    doc = full["doc"]
    assert set(doc) == {"generated_at", "target", "signals", "web_meta"}
    for s in doc["signals"]:
        assert set(s) == {"key", "category", "source", "provenance", "evidence"}
        assert s["source"] == "web" and s["provenance"] == "observed" and s["key"].startswith(s["category"] + ".")
        assert s["evidence"] and all(e["location"].startswith(doc["target"]) for e in s["evidence"])
    meta = doc["web_meta"]
    assert meta["browser"] == "chromium-local" and meta["browser_version"]
    assert meta["start_url"] == doc["target"] and meta["started_at"] <= meta["finished_at"]
    assert meta["consent_manager"] is None and "exit_ip_country" in meta
    keys = {s["key"] for s in doc["signals"]}
    assert {"forms.contact", "forms.newsletter", "forms.registration", "forms.checkout",
            "cookies.necessary", "cookies.analytics", "analytics.fixture_tracker",
            "analytics.google_analytics"} <= keys
    assert not any(k.startswith("forms.") and k.endswith("search") for k in keys)


def test_legal_page_signals_with_urls(full):
    doc = full["doc"]
    legal = {s["key"]: s for s in doc["signals"] if s["category"] == "legal_page"}
    assert set(legal) == {f"legal_page.{t}" for t in LEGAL}
    for t, p in LEGAL.items():
        ev = legal[f"legal_page.{t}"]["evidence"]
        assert {path(e["location"]) for e in ev} == {p}
        assert ev[0]["detail"]["how"] == "visited" and ev[0]["detail"]["status"] == 200
    assert full["meta"]["legal_pages"]["privacy_policy"] == [doc["target"] + "politica-de-confidentialitate.html"]


def test_web_signals_merge_with_code_signals(full):
    merged = sig.load_all(full["out"] / ".lexora")
    flags = sig.category_flags(merged)
    assert flags["contact_form"] and flags["legal_page"] and flags["cookies"]


# --- checks ----------------------------------------------------------------------------------------------

def test_checks_written_with_schema(full):
    doc = json.loads((full["out"] / ".lexora" / "checks.json").read_text())
    assert doc["schema_version"] == 1 and doc["browser"] == "chromium-local" and doc["target"] == full["doc"]["target"]
    assert [c["id"] for c in doc["checks"]] == list(checks.CATALOG)  # all of CK-01 … CK-23
    for c in doc["checks"]:
        assert set(c) == {"id", "title", "result", "summary", "evidence", "legal_basis", "inventory_ids"}
        assert c["result"] in checks.RESULTS and c["legal_basis"] and c["inventory_ids"]
        assert all(set(e) == {"type", "location", "detail"} for e in c["evidence"])
    by_id = {c["id"]: c for c in doc["checks"]}
    assert by_id["CK-18"]["result"] == "fail" and "plain HTTP" in by_id["CK-18"]["summary"]
    assert by_id["CK-19"]["result"] == "fail" and "not served over HTTPS" in by_id["CK-19"]["summary"]
    assert by_id["CK-19"]["evidence"][0]["detail"]["fields"]["contact"] == ["mailto:security@magazin-test.ro"]
    assert doc["not_run"] == []


def test_checks_only_leaves_signals_untouched(chromium, site, tmp_path):
    out = tmp_path / "legal"
    code, log, _ = run_crawl(site, out, "--max-pages", "1", "--checks-only")
    assert code == 0
    assert (out / ".lexora" / "checks.json").exists()
    assert not (out / ".lexora" / "signals.web.json").exists()
    assert not (out / "md").exists() or not any((out / "md").iterdir())


# --- website-only pipeline ------------------------------------------------------------------------------

def test_website_only_run_produces_pdf(chromium, site, tmp_path):
    import anaf
    import generate
    import render
    out = OutputDir.at(tmp_path / "legal").ensure()
    code, _, _ = run_crawl(site, out.root, "--max-pages", "3")
    assert code == 0
    assert not (out.work / "signals.code.json").exists()  # no codebase involved
    anaf.store(out, anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840))
    assert generate.main(["--only", "legal-notice", "--out", str(out.root)]) == 0
    assert render.main(["--out", str(out.root)]) == 0
    pdf = out.root / "informatii-despre-companie.pdf"
    assert pdf.exists() and pdf.stat().st_size > 1000


def test_waits_for_a_consent_banner_that_renders_late(monkeypatch, tmp_path):
    """Real CMPs often inject the banner a second or two after `load`: the start page waits for it."""
    from lexlib import consent as consent_mod

    banner = {"banner": {"visible": True}, "controls": {"accept": {"text": "Accept toate"}}}
    calls = {"n": 0}

    def late(page, mode="first"):
        calls["n"] += 1
        return banner if calls["n"] >= 3 else {"banner": None, "controls": {}}

    monkeypatch.setattr(consent_mod, "detect", late)
    monkeypatch.setattr(crawl.time, "sleep", lambda s: None)
    c = crawl.Crawler(None, "https://s.ro/", 1, tmp_path)
    assert consent_mod.banner_found(c._detect_banner(object())) and calls["n"] == 3
    # once the site has shown a banner, later pages wait too; a site without one only pays on the start page
    c.pages.append({"url": "https://s.ro/"})
    calls["n"] = 0
    assert consent_mod.banner_found(c._detect_banner(object()))
    c2 = crawl.Crawler(None, "https://s.ro/", 1, tmp_path)
    c2.pages.append({"url": "https://s.ro/"})
    calls["n"] = 0
    assert not consent_mod.banner_found(c2._detect_banner(object())) and calls["n"] == 1
