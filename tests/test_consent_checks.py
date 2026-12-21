"""CK-01…CK-08 heuristics, the cookie inventory and the profile merge on synthetic data (no browser)."""

from __future__ import annotations

import pytest

from lexlib import checks, consent
from lexlib import cookies as ck
from lexlib.checks import consent as cc

SITE = "https://magazin.ro/"


def btn(text="Accept toate", w=180, h=42, size=16, weight=400, color="rgb(255, 255, 255)",
        bg="rgb(26, 79, 139)", banner_bg="rgb(255, 255, 255)", in_viewport=True, covered=False):
    return {"text": text, "selector": "button", "rect": {"x": 0, "y": 800, "w": w, "h": h}, "in_viewport": in_viewport,
            "covered": covered, "font_size": size, "font_weight": weight, "color": color, "background": bg,
            "background_image": False, "banner_background": banner_bg, "banner_background_image": False}


# --- CK-04 prominence -------------------------------------------------------------------------------------

def test_contrast():
    assert cc.contrast("rgb(255, 255, 255)", "rgb(0, 0, 0)") == 21.0
    assert cc.contrast("rgba(0, 0, 0, 0)", "rgb(10, 10, 10)") == 1.0
    assert cc.contrast("rgb(0 0 0 / 50%)", "rgb(255, 255, 255)") < 5
    assert cc.contrast("color(srgb 1 1 1)", "rgb(0, 0, 0)") is None


@pytest.mark.parametrize("reject,outcome,needle", [
    (btn("Refuz toate"), "pass", None),
    (None, "fail", "no reject-all"),
    (btn("Refuz toate", in_viewport=False), "fail", "outside the visible screen"),
    (btn("Refuz toate", covered=True), "fail", "covered"),
    (btn("Refuz toate", w=60, h=20), "fail", "much smaller"),
    (btn("Refuz toate", size=10), "fail", "text is much smaller"),
    (btn("Refuz toate", color="rgb(200, 200, 200)", bg="rgb(255, 255, 255)"), "fail", "low contrast"),
    (btn("Refuz toate", w=140), "inconclusive", "smaller than accept-all"),
    (btn("Refuz toate", color="rgb(26, 79, 139)", bg="rgb(255, 255, 255)"), "inconclusive", "highlighted"),
    (btn("Refuz toate", size=None), "inconclusive", "font size"),
])
def test_prominence(reject, outcome, needle):
    got, reasons, _ = cc.prominence(btn(), reject)
    assert got == outcome, reasons
    if needle:
        assert any(needle in r for r in reasons)


def test_prominence_equal_low_contrast_is_not_a_prominence_doubt():
    # both buttons white on the same mid blue (3.94:1): equally prominent; contrast itself is CK-20's business
    same = dict(color="rgb(255, 255, 255)", bg="rgb(0, 130, 230)", banner_bg="rgb(20, 20, 20)")
    assert cc.prominence(btn(**same), btn("Refuză toate", **same))[0] == "pass"
    got, reasons, _ = cc.prominence(btn(color="rgb(255, 255, 255)", bg="rgb(0, 0, 0)", banner_bg="rgb(20, 20, 20)"),
                                    btn("Refuză toate", **same))
    assert got == "inconclusive" and any("below 4.5:1" in r for r in reasons)


def test_prominence_without_accept_is_inconclusive():
    assert cc.prominence(None, btn("Refuz toate"))[0] == "inconclusive"


# --- inventory --------------------------------------------------------------------------------------------

@pytest.mark.parametrize("name,domain,category,provider", [
    ("_ga", "magazin.ro", "statistici", "Google Analytics"),
    ("_ga_ABC123", ".magazin.ro", "statistici", "Google Analytics"),
    ("_gid", "magazin.ro", "statistici", "Google Analytics"),
    ("_gcl_au", "magazin.ro", "marketing", "Google Ads"),
    ("_fbp", ".magazin.ro", "marketing", "Meta (Facebook Pixel)"),
    ("_ttp", ".magazin.ro", "marketing", "TikTok Pixel"),
    ("_hjSessionUser_123", "magazin.ro", "statistici", "Hotjar"),
    ("_clck", "magazin.ro", "statistici", "Microsoft Clarity"),
    ("PHPSESSID", "magazin.ro", "necesare", "magazin.ro"),
    ("CookieConsent", "magazin.ro", "necesare", "Cookiebot"),
    ("OptanonConsent", "magazin.ro", "necesare", "OneTrust"),
    ("cookieyes-consent", "magazin.ro", "necesare", "CookieYes"),
    ("cmplz_marketing", "magazin.ro", "necesare", "Complianz"),
    ("wordpress_logged_in_abc", "magazin.ro", "necesare", "magazin.ro"),
    ("woocommerce_cart_hash", "magazin.ro", "necesare", "magazin.ro"),
    ("woocommerce_recently_viewed", "magazin.ro", "preferințe", "magazin.ro"),
    ("fr", ".facebook.com", "marketing", "Meta (Facebook)"),
    ("xyz", ".doubleclick.net", "marketing", "Google Ads"),  # unknown name on a known ad vendor's domain
])
def test_known_cookies(name, domain, category, provider):
    d = ck.describe(name, domain, SITE.split("/")[2])
    assert (d["category"], d["provider"]) == (category, provider)


@pytest.mark.parametrize("name,domain", [("fr", "magazin.ro"), ("fixture_ab", "magazin.ro"), ("abc", ".unknown.io")])
def test_unknown_cookies_are_not_guessed(name, domain):
    d = ck.describe(name, domain, "magazin.ro")
    assert d["category"] is None and d["purpose"] is None and d["note"].startswith("unknown cookie")


@pytest.mark.parametrize("expires,observed,expected", [
    ("session", None, "sesiune"),
    ("2026-12-21T10:30:00+00:00", "2026-12-21T10:00:00+00:00", "30 de minute"),
    ("2026-12-21T10:01:00+00:00", "2026-12-21T10:00:00+00:00", "1 minut"),
    ("2026-12-22T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "1 zi"),
    ("2026-12-28T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "7 zile"),
    ("2027-03-21T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "3 luni"),
    ("2027-12-21T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "1 an"),
    ("2028-12-20T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "2 ani"),
    ("2028-01-25T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "13 luni"),  # Chromium's 400-day cap
    ("2046-12-21T10:00:00+00:00", "2026-12-21T10:00:00+00:00", "20 de ani"),
])
def test_duration_ro(expires, observed, expected):
    assert ck.duration_ro(expires, observed) == expected


def test_inventory_merges_passes_and_orders_by_category():
    pre = ck.aggregate([("https://m.ro/", "2026-12-21T10:00:00+00:00", [
        {"name": "PHPSESSID", "domain": "m.ro", "path": "/", "expires": "session"}])], "m.ro")
    acc = ck.aggregate([("https://m.ro/", "2026-12-21T10:00:00+00:00", [
        {"name": "PHPSESSID", "domain": "m.ro", "path": "/", "expires": "session"},
        {"name": "_ga", "domain": ".m.ro", "path": "/", "expires": "2027-12-21T10:00:00+00:00"},
        {"name": "zz", "domain": "m.ro", "path": "/", "expires": "session"}])], "m.ro")
    inv = ck.inventory(pre, acc)
    assert [(c["name"], c["category"], c["seen_in"]) for c in inv] == [
        ("PHPSESSID", "necesare", ["pre-consent", "accept"]), ("_ga", "statistici", ["accept"]), ("zz", None, ["accept"])]
    items = ck.profile_items(inv)
    assert items[1] == {"name": "_ga", "provider": "Google Analytics", "purpose": inv[1]["purpose"],
                        "category": "statistici", "duration": "1 an", "provenance": "observed:web"}
    assert items[2] == {"name": "zz", "provider": "m.ro", "duration": "sesiune", "provenance": "observed:web"}


# --- profile merge ----------------------------------------------------------------------------------------

OBSERVED = [{"name": "_ga", "provider": "Google Analytics", "category": "statistici", "provenance": "observed:web"},
            {"name": "PHPSESSID", "provider": "m.ro", "category": "necesare", "provenance": "observed:web"}]


def test_merge_into_empty_profile():
    p: dict = {}
    changed = ck.merge_into_profile(p, OBSERVED, "Cookiebot")
    assert p["cookies"] == OBSERVED and p["consent"]["manager"] == "Cookiebot"
    assert p["_provenance"] == {"cookies": "observed:web", "consent.manager": "observed:web"}
    assert changed["cookies"] == {"added": 2, "kept": 0}


def test_merge_keeps_user_entries_and_answers():
    user = [{"name": "_ga", "provider": "Google", "category": "statistici", "purpose": "statistici", "duration": "2 ani"}]
    p = {"cookies": list(user), "consent": {"manager": "Propriu"},
         "_provenance": {"cookies": "user-provided", "consent.manager": "user-provided"}}
    ck.merge_into_profile(p, OBSERVED, "Cookiebot")
    assert p["cookies"][0] == user[0] and [c["name"] for c in p["cookies"]] == ["_ga", "PHPSESSID"]
    assert p["consent"]["manager"] == "Propriu" and p["_provenance"]["cookies"] == "user-provided"


def test_recrawl_replaces_only_observed_entries():
    p: dict = {}
    ck.merge_into_profile(p, OBSERVED, None)
    p["cookies"].append({"name": "custom", "provider": "noi", "category": "preferințe"})  # hand-added
    ck.merge_into_profile(p, [OBSERVED[1]], None)
    assert [c["name"] for c in p["cookies"]] == ["custom", "PHPSESSID"]
    assert ck.merge_into_profile(p, [OBSERVED[1]], None) == {}  # idempotent


def test_intake_asks_for_unknown_cookie_category(tmp_path):
    import intake
    from lexlib import profile as prof
    from lexlib.paths import OutputDir
    out = OutputDir.at(tmp_path / "legal").ensure()
    p: dict = {}
    ck.merge_into_profile(p, ck.profile_items(ck.inventory(ck.aggregate([("https://m.ro/", None, [
        {"name": "_fbp", "domain": "m.ro", "path": "/", "expires": "session"},
        {"name": "fixture_ab", "domain": "m.ro", "path": "/", "expires": "session"}])], "m.ro"), None)), None)
    prof.save(out.profile, p)
    res = intake.run(out, docs=["cookie-policy"])
    qs = {q["field"]: q for g in res["questions"] for q in g["questions"]}
    assert qs["cookies[].category"]["missing_in_items"] == ["fixture_ab"]
    assert "cookies" not in qs  # the list itself is known
    assert prof.load(out.profile)["consent"]["has_marketing"] is True  # derived from the observed _fbp


# --- consent detection helpers ----------------------------------------------------------------------------

@pytest.mark.parametrize("label,expected", [
    ("Strict necesare", "necessary"), ("Cookie-uri esențiale", "necessary"), ("Necessary", "necessary"),
    ("Statistici", "non_essential"), ("Marketing", "non_essential"), ("Preferințe", "non_essential"),
    ("Funcționale", "non_essential"), ("Analytics", "non_essential"), ("Altele", None),
])
def test_toggle_category(label, expected):
    assert consent.toggle_category(label) == expected


# --- checks on synthetic web_meta -------------------------------------------------------------------------

def page(url=SITE, cookies=(), tp=(), cons=None, local=(), legal=(), **kw):
    return {"url": url, "cookies": list(cookies), "third_party_requests": list(tp), "local_storage": list(local),
            "session_storage": [], "consent": cons, "legal_links": list(legal), "screenshot": None, **kw}


def run(cid, pages, consent_meta=None, **meta):
    m = {"start_url": SITE, "pages": pages, "consent": consent_meta or {"passes_run": False, "note": "none found"},
         **meta}
    return checks.REGISTRY[cid](checks.CheckInput(m))


def setup_module(_):
    checks._load_modules()


GA = {"name": "_ga", "domain": "magazin.ro", "path": "/", "expires": "session"}
GTM = {"host": "www.googletagmanager.com", "category": "analytics", "signal": "analytics.google_tag_manager",
       "vendor": "Google Tag Manager"}


def test_ck01_unknown_cookie_is_inconclusive():
    r = run("CK-01", [page(cookies=[{"name": "abc", "domain": "magazin.ro", "path": "/", "expires": "session"}])])
    assert r.result == "inconclusive" and "abc" in r.summary


def test_ck01_tracking_storage_key_fails():
    r = run("CK-01", [page(local=["_hjSessionStorage"])])
    assert r.result == "fail" and "localStorage" in r.summary


def test_ck02_tag_manager_alone_is_inconclusive():
    assert run("CK-02", [page(tp=[GTM])]).result == "inconclusive"


def test_ck03_no_banner_no_trackers_not_applicable():
    assert run("CK-03", [page()]).result == "not_applicable"
    assert run("CK-03", [page(cookies=[GA])]).result == "fail"


def test_ck03_unreadable_notice_is_inconclusive():
    notice = {"selector": "div#cn", "text": "Acest site folosește cookie-uri."}
    r = run("CK-03", [page(cookies=[GA], cons={"cmp": None, "banner": None, "notice": notice, "reopen": []})])
    assert r.result == "inconclusive"


def test_ck04_to_07_not_applicable_without_banner_or_trackers():
    for cid in ("CK-04", "CK-05", "CK-06", "CK-07"):
        assert run(cid, [page()]).result == "not_applicable"


BANNER = {"cmp": "cookieyes", "banner": {"selector": "div.cky"}, "controls": {}, "links": [], "reopen": []}
CONSENT = {"passes_run": True, "manager": {"id": "cookieyes", "label": "CookieYes", "how": "selector"}}


def test_ck05_banner_stuck_after_click_is_inconclusive():
    rec = {"url": SITE, "choice": {"method": "first_layer", "control": {"text": "Refuz"}}, "cookies": [],
           "third_party_requests": [], "banner_after_click": True}
    assert run("CK-05", [page(cons=BANNER)], {**CONSENT, "reject_pass": [rec]}).result == "inconclusive"


def test_ck05_no_reject_anywhere_is_inconclusive():
    rec = {"url": SITE, "choice": {"method": None, "note": "no reject-all control on the first layer and no settings"}}
    r = run("CK-05", [page(cons=BANNER)], {**CONSENT, "reject_pass": [rec]})
    assert r.result == "inconclusive" and "could not reject" in r.summary


@pytest.mark.parametrize("probe,expected", [
    ({"url": SITE, "settings_control": None, "opened": False}, "not_applicable"),
    ({"url": SITE, "settings_control": {"text": "Setări"}, "opened": True, "toggles": []}, "inconclusive"),
    ({"url": SITE, "settings_control": {"text": "Setări"}, "opened": True, "toggles": [
        {"label": "Altele", "checked": True, "disabled": False, "category": None}]}, "inconclusive"),
    ({"url": SITE, "settings_control": None, "opened": False, "first_layer_toggles": [
        {"label": "Marketing", "checked": True, "disabled": False, "category": "non_essential"}]}, "fail"),
])
def test_ck06(probe, expected):
    assert run("CK-06", [page(cons=BANNER)], {**CONSENT, "settings_layer": probe}).result == expected


def test_ck07_cmp_floating_widget_inferred_on_other_pages():
    widget = [{"text": "", "selector": "button.cky-btn-revisit", "how": "cmp:cookieyes"}]
    rec = {"url": SITE, "choice": {"method": "first_layer"}, "reopen": widget}
    pages = [page(cons=BANNER), page(url=SITE + "produs", cons=BANNER)]
    r = run("CK-07", pages, {**CONSENT, "reject_pass": [rec], "accept_pass": []})
    assert r.result == "pass" and "floating widget" in r.evidence[1].detail["how"]
    pages[1]["consent"] = {**BANNER, "cmp": None}
    assert run("CK-07", pages, {**CONSENT, "reject_pass": [rec], "accept_pass": []}).result == "fail"


def test_ck08_footer_without_cookie_policy_fails():
    legal = [{"href": SITE + "confidentialitate", "text": "Confidențialitate", "types": ["privacy_policy"],
              "in_footer": True}]
    r = run("CK-08", [page(legal=legal)])
    assert r.result == "fail" and "no cookie policy link in the footer" in r.summary


def test_catalog_entries_ck01_to_ck08_registered():
    assert {f"CK-0{i}" for i in range(1, 9)} <= set(checks.REGISTRY)
