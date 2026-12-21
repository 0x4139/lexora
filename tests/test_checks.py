"""Website checks framework and CK-18 / CK-19 on synthetic crawl data (no browser)."""

from datetime import datetime, timezone

import pytest

from lexlib import checks
from lexlib.checks import security

NOW = datetime(2026, 12, 21, tzinfo=timezone.utc)
GOOD_TXT = "Contact: mailto:security@site.ro\nExpires: 2027-06-30T00:00:00Z\n"


def inp(pages=None, **probes):
    return checks.CheckInput({"pages": pages or [], "probes": probes})


def sec(status=200, body=GOOD_TXT, url="https://site.ro/.well-known/security.txt", ctype="text/plain; charset=utf-8"):
    return {"url": url, "final_url": url, "status": status, "content_type": ctype, "body": body}


def https_page(url="https://site.ro/", hsts="max-age=31536000; includeSubDomains", **kw):
    return {"url": url, "headers": {"strict-transport-security": hsts}, "insecure_requests": [], "insecure_refs": [], **kw}


def test_catalog_covers_ck01_to_ck23():
    assert list(checks.CATALOG) == [f"CK-{i:02d}" for i in range(1, 24)]
    assert all(s.legal_basis and s.inventory_ids for s in checks.CATALOG.values())


def test_result_validates_outcome():
    r = checks.result("CK-19", "pass", "ok")
    assert r.legal_basis[0] == "RFC 9116" and r.inventory_ids == ["011", "215", "218"]
    with pytest.raises(ValueError):
        checks.result("CK-19", "ok", "nope")
    with pytest.raises(KeyError):
        checks.check("CK-99")


def test_broken_check_is_inconclusive_not_fatal(monkeypatch):
    def boom(_):
        raise RuntimeError("bad heuristic")
    checks._load_modules()
    monkeypatch.setitem(checks.REGISTRY, "CK-23", boom)
    r = {x.id: x for x in checks.run_all(inp())}["CK-23"]
    assert r.result == "inconclusive" and "bad heuristic" in r.summary


def test_write_lists_not_run(tmp_path):
    doc = checks.write(tmp_path / "checks.json", [checks.result("CK-18", "pass", "ok")], "https://s.ro/", "chromium-local")
    assert doc["checks"][0]["id"] == "CK-18" and len(doc["not_run"]) == 22


@pytest.mark.parametrize("probe,expected,needle", [
    (sec(), "pass", "valid"),
    (sec(body="Contact: mailto:a@b.ro\nExpires: 2026-01-01T00:00:00Z\n"), "fail", "expired"),
    (sec(body="Expires: 2027-06-30T00:00:00Z\n"), "fail", "no Contact"),
    (sec(body="Contact: mailto:a@b.ro\n"), "fail", "no Expires"),
    (sec(body="Contact: mailto:a@b.ro\nExpires: tomorrow\n"), "fail", "RFC 3339"),
    (sec(status=404), "fail", "not found"),
    (sec(ctype="text/html"), "fail", "Content-Type"),
    (sec(url="http://site.ro/.well-known/security.txt"), "fail", "HTTPS"),
    (sec(body="Contact: mailto:a@b.ro\nExpires: 2030-01-01T00:00:00Z\n"), "pass", "more than a year"),
    ({"url": "https://site.ro/.well-known/security.txt", "error": "net::ERR_TIMED_OUT"}, "inconclusive", "could not"),
])
def test_ck19_security_txt(probe, expected, needle):
    r = security.security_txt(inp(security_txt=probe), now=NOW)
    assert r.result == expected and needle in r.summary
    assert r.evidence and r.evidence[0].type == "url"


def test_ck19_ignores_pgp_signature_and_comments():
    body = ("-----BEGIN PGP SIGNED MESSAGE-----\nHash: SHA256\n\n# comment\n" + GOOD_TXT +
            "-----BEGIN PGP SIGNATURE-----\nExpires: 1999-01-01T00:00:00Z\n-----END PGP SIGNATURE-----\n")
    assert security.security_txt(inp(security_txt=sec(body=body)), now=NOW).result == "pass"


def test_ck19_not_probed_is_inconclusive():
    assert security.security_txt(inp()).result == "inconclusive"


def test_ck18_pass():
    r = security.https_everywhere(inp([https_page()], http_redirect={
        "url": "http://site.ro/", "status": 301, "location": "https://site.ro/"}))
    assert r.result == "pass"


@pytest.mark.parametrize("pages,redirect,needle", [
    ([https_page(hsts=None)], None, "HSTS"),
    ([https_page(hsts="max-age=0")], None, "HSTS"),
    ([https_page(insecure_refs=["http://cdn.x/a.js"])], None, "mixed content"),
    ([https_page(), {"url": "http://site.ro/old", "headers": {}}], None, "plain HTTP"),
    ([https_page()], {"url": "http://site.ro/", "status": 200, "location": None}, "does not redirect"),
])
def test_ck18_fail(pages, redirect, needle):
    probes = {"http_redirect": redirect} if redirect else {}
    r = security.https_everywhere(inp(pages, **probes))
    assert r.result == "fail" and needle in r.summary


def test_ck18_no_pages_inconclusive():
    assert security.https_everywhere(inp()).result == "inconclusive"
