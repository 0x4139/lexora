"""Crawl the fixture site through a real Morrow (#9) and compare with local Chromium.

Opt-in: runs only when MORROW_URL and MORROW_API_KEY are set. Morrow's browser must reach the
fixture site on the host's 127.0.0.1, so run Morrow on the host network, e.g.

    docker run -d --name morrow --network host -e MORROW_PORT=3000 -e MORROW_API_KEY=k \\
      -e MORROW_VIEWER=off ghcr.io/jekyo/morrow:latest
    MORROW_URL=http://127.0.0.1:3000 MORROW_API_KEY=k uv run pytest -m morrow

The exit-IP lookup is live here (it goes to a public geo-IP endpoint through Morrow).
"""

from __future__ import annotations

import json
import re

import pytest

import crawl
from conftest import MORROW_ENV
from lexlib.morrow import MorrowClient, MorrowError
from lexlib.browser import BrowserUnavailable, open_browser
from site_server import serve_fixture_site

pytestmark = [
    pytest.mark.morrow,
    pytest.mark.skipif(not (MORROW_ENV.get("MORROW_URL") and MORROW_ENV.get("MORROW_API_KEY")),
                       reason="set MORROW_URL and MORROW_API_KEY to run against a real Morrow"),
]


@pytest.fixture(scope="module")
def chromium():
    try:
        with open_browser("chromium"):
            pass
    except (ImportError, BrowserUnavailable) as e:
        pytest.skip(f"no headless Chromium for the comparison run ({str(e).splitlines()[0]})")


@pytest.fixture(scope="module")
def site():
    with serve_fixture_site() as s:
        yield s


@pytest.fixture(scope="module")
def client():
    return MorrowClient(MORROW_ENV["MORROW_URL"], MORROW_ENV["MORROW_API_KEY"])


def run(site, out, *args, env: dict[str, str] | None = None, geoip: bool = False):
    with pytest.MonkeyPatch.context() as mp:
        for k, v in (env or {}).items():
            mp.setenv(k, v)
        if geoip:
            mp.delenv("LEXORA_GEOIP_URL", raising=False)
        code = crawl.main([site.url, "--out", str(out), "--delay", "0", *args])
    work = out / ".lexora"
    return code, json.loads((work / "signals.web.json").read_text()), json.loads((work / "checks.json").read_text())


@pytest.fixture(scope="module")
def both(site, chromium, tmp_path_factory):
    base = tmp_path_factory.mktemp("morrow")
    m = run(site, base / "morrow", "--max-pages", "40", env=MORROW_ENV, geoip=True)
    c = run(site, base / "chromium", "--max-pages", "40", "--browser", "chromium")
    assert m[0] == 0 and c[0] == 0
    return {"morrow": m, "chromium": c}


def summary(doc, checks):
    meta = doc["web_meta"]
    return {
        "pages": sorted(p["url"] for p in meta["pages"]),
        "signals": sorted(s["key"] for s in doc["signals"]),
        "evidence": sorted((s["key"], e["location"]) for s in doc["signals"] for e in s["evidence"]),
        "legal_pages": meta["legal_pages"],
        "third_party_hosts": [h["host"] for h in meta["third_party_hosts"]],
        "cookies": sorted((c["name"], c["class"]) for c in meta["pre_consent_cookies"]),
        "storage": meta["pre_consent_storage"],
        "checks": {c["id"]: c["result"] for c in checks["checks"]},
        "skipped": sorted((s["url"], s["reason"]) for s in meta["skipped"]),
    }


def test_morrow_crawl_matches_chromium(both):
    (_, m_doc, m_checks), (_, c_doc, c_checks) = both["morrow"], both["chromium"]
    assert m_doc["web_meta"]["browser"] == "morrow" and c_doc["web_meta"]["browser"] == "chromium-local"
    assert m_checks["browser"] == "morrow"
    assert summary(m_doc, m_checks) == summary(c_doc, c_checks)


def test_morrow_meta_profile_deleted_and_exit_country(both, client):
    meta = both["morrow"][1]["web_meta"]
    name = meta["morrow_profile"]
    assert re.fullmatch(r"lexora-127-0-0-1-\d{14}", name) and meta["morrow_profile_kept"] is False
    assert meta["locale"] == "ro-RO" and meta["timezone"] == "Europe/Bucharest" and meta["morrow_version"]
    with pytest.raises(MorrowError) as e:
        client.get_profile(name)
    assert e.value.status == 404  # deleted after the crawl
    assert meta["exit_ip_country"] is None or re.fullmatch(r"[A-Z]{2}", meta["exit_ip_country"])
    assert isinstance(meta["warnings"], list)


def test_keep_profile_keeps_a_ro_profile(site, client, tmp_path):
    code, doc, _ = run(site, tmp_path / "legal", "--max-pages", "1", "--keep-profile", env=MORROW_ENV)
    assert code == 0
    name = doc["web_meta"]["morrow_profile"]
    try:
        p = client.get_profile(name)
        assert p["locale"] == "ro-RO" and p["timezone"] == "Europe/Bucharest" and p["status"] == "stopped"
    finally:
        client.delete_profile(name)
