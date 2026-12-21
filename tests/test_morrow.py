"""Morrow backend (#9) against a fake Morrow REST server — no Docker, no internet.

The fake implements the parts of Morrow's API Lexora uses (health, profiles create / start /
stop / delete / get, proxy check) with Morrow's rules (Bearer auth, 409 when deleting a running
profile). Playwright's ``firefox.connect`` is replaced by a fake browser, or — in the
``browser``-marked tests — by a local Chromium, so the whole crawl runs through the Morrow
backend lifecycle.
"""

from __future__ import annotations

import json
import re
import socket
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterator
from urllib.parse import unquote, urlsplit

import pytest

import crawl
from lexlib import egress, morrow
from lexlib.browser import BrowserSession, BrowserUnavailable
from lexlib.morrow import MorrowBackend, MorrowUnavailable, profile_name, select_backend

KEY = "s3cret key"


# --- fake Morrow -----------------------------------------------------------------------------------

class FakeMorrow:
    def __init__(self, api_key: str = KEY, proxy_country: str | None = "RO", proxy_ok: bool = True,
                 start_fails: bool = False):
        self.api_key, self.proxy_country, self.proxy_ok, self.start_fails = api_key, proxy_country, proxy_ok, start_fails
        self.profiles: dict[str, dict[str, Any]] = {}
        self.calls: list[tuple[str, str]] = []
        self.bodies: list[dict[str, Any]] = []
        self.url = ""

    def deleted(self) -> list[str]:
        return [unquote(p.rsplit("/", 1)[1]) for m, p in self.calls if m == "DELETE"]

    def handler(self):
        fake = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass

            def _send(self, status: int, doc: Any = None) -> None:
                body = b"" if doc is None else json.dumps(doc).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def _err(self, status: int, code: str, msg: str = "") -> None:
                self._send(status, {"error": {"code": code, "message": msg or code}})

            def _route(self, method: str) -> None:
                path = urlsplit(self.path).path
                fake.calls.append((method, path))
                n = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(n)) if n else None
                if body is not None:
                    fake.bodies.append(body)
                if path == "/api/v1/health":
                    return self._send(200, {"ok": True, "version": "1.3.7"})
                if self.headers.get("Authorization") != f"Bearer {fake.api_key}":
                    return self._err(401, "unauthorized", "Invalid API key")
                if path == "/api/v1/proxy/check":
                    if not fake.proxy_ok:
                        return self._err(400, "proxy_unreachable", "Could not reach the proxy")
                    return self._send(200, {"ip": "203.0.113.7", "country": fake.proxy_country, "rotating": False})
                if path == "/api/v1/profiles" and method == "POST":
                    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", body["name"]):
                        return self._err(400, "invalid_request", "name")
                    if body["name"] in fake.profiles:
                        return self._err(409, "profile_exists")
                    fake.profiles[body["name"]] = {**body, "status": "stopped"}
                    return self._send(201, {**body, "status": "stopped"})
                m = re.fullmatch(r"/api/v1/profiles/([^/]+)(?:/(start|stop))?", path)
                if not m:
                    return self._err(404, "not_found")
                name, action = unquote(m.group(1)), m.group(2)
                p = fake.profiles.get(name)
                if p is None:
                    return self._err(404, "profile_not_found")
                if action == "start":
                    if fake.start_fails:
                        return self._err(500, "browser_launch_failed", "camoufox crashed")
                    p["status"] = "running"
                elif action == "stop":
                    p["status"] = "stopped"
                elif method == "DELETE":
                    if p["status"] == "running":
                        return self._err(409, "profile_not_stopped", "Stop the profile before deleting it")
                    del fake.profiles[name]
                    return self._send(204)
                return self._send(200, p)

            def do_GET(self): self._route("GET")
            def do_POST(self): self._route("POST")
            def do_DELETE(self): self._route("DELETE")

        return H


@contextmanager
def fake_morrow(**kw: Any) -> Iterator[FakeMorrow]:
    fake = FakeMorrow(**kw)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), fake.handler())
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    fake.url = f"http://127.0.0.1:{srv.server_address[1]}"
    try:
        yield fake
    finally:
        srv.shutdown()
        srv.server_close()


class FakeBrowser:
    version = "camoufox-fake"

    def __init__(self):
        self.closed = False
        self.contexts = [object()]

    def close(self):
        self.closed = True

    def new_context(self, **kw):
        raise AssertionError("not used in these tests")


class FakePW:
    def __init__(self, fail: Exception | None = None):
        self.connected: list[str] = []
        self.fail = fail
        self.browser = FakeBrowser()
        self.firefox = SimpleNamespace(connect=self._connect)

    def _connect(self, url: str, timeout: float = 0):
        self.connected.append(url)
        if self.fail:
            raise self.fail
        return self.browser


@pytest.fixture
def server():
    with fake_morrow() as f:
        yield f


@pytest.fixture
def env(server, monkeypatch):
    monkeypatch.setenv("MORROW_URL", server.url)
    monkeypatch.setenv("MORROW_API_KEY", KEY)
    monkeypatch.delenv("MORROW_PROXY", raising=False)
    return server


def closed_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


# --- selection ---------------------------------------------------------------------------------------

def test_selection_env_and_flag():
    both = {"MORROW_URL": "http://localhost:3000", "MORROW_API_KEY": "k"}
    assert select_backend(None, both) == ("morrow", None)
    kind, note = select_backend(None, {})
    assert kind == "chromium" and "MORROW_URL and MORROW_API_KEY are not set" in note and "Chromium" in note
    kind, note = select_backend(None, {"MORROW_URL": "http://x"})
    assert kind == "chromium" and "MORROW_API_KEY is not" in note
    assert select_backend("chromium", both) == ("chromium", None)  # flag beats env
    assert select_backend("morrow", both) == ("morrow", None)
    with pytest.raises(MorrowUnavailable) as e:
        select_backend("morrow", {"MORROW_URL": "http://x"})
    assert "MORROW_API_KEY" in str(e.value) and "docker run" in str(e.value)


@pytest.fixture
def captured(monkeypatch):
    """crawl.main with crawl.crawl stubbed: records which backend main chose."""
    seen: dict[str, Any] = {}

    def fake_crawl(url, out, max_pages, browser, checks_only, delay, keep_profile=False, consent_pages=10):
        seen.update(browser=browser, keep_profile=keep_profile)
        return {"browser": browser}
    monkeypatch.setattr(crawl, "crawl", fake_crawl)
    return seen


def test_main_unset_env_falls_back_to_chromium_with_note(captured, monkeypatch, tmp_path, capsys):
    monkeypatch.delenv("MORROW_URL", raising=False)
    monkeypatch.delenv("MORROW_API_KEY", raising=False)
    assert crawl.main(["https://magazin.ro", "--out", str(tmp_path)]) == 0
    out, err = capsys.readouterr()
    assert captured["browser"] == "chromium" and "Morrow not configured" in err
    assert "Morrow not configured" in json.loads(out)["browser_note"]


def test_main_env_selects_morrow_and_flag_overrides(captured, env, tmp_path, capsys):
    assert crawl.main(["https://magazin.ro", "--out", str(tmp_path), "--keep-profile"]) == 0
    assert captured == {"browser": "morrow", "keep_profile": True}
    assert "browser_note" not in json.loads(capsys.readouterr().out)
    assert crawl.main(["https://magazin.ro", "--out", str(tmp_path), "--browser", "chromium"]) == 0
    assert captured["browser"] == "chromium"
    assert "browser_note" not in json.loads(capsys.readouterr().out)


def test_main_flag_morrow_without_env_explains_setup(captured, monkeypatch, tmp_path, capsys):
    monkeypatch.delenv("MORROW_URL", raising=False)
    monkeypatch.delenv("MORROW_API_KEY", raising=False)
    assert crawl.main(["https://magazin.ro", "--out", str(tmp_path), "--browser", "morrow"]) == 2
    assert "docker run" in capsys.readouterr().err and "browser" not in captured


# --- profile lifecycle ------------------------------------------------------------------------------

def test_profile_name_format():
    from datetime import datetime, timezone
    now = datetime(2026, 12, 21, 9, 5, 7, tzinfo=timezone.utc)
    assert profile_name("https://www.Magazin-Exemplu.ro/x", now) == "lexora-magazin-exemplu-ro-20261221090507"
    assert profile_name("http://127.0.0.1:8080/", now) == "lexora-127-0-0-1-20261221090507"
    long = profile_name("https://" + "a" * 60 + ".example.co.uk", now)
    assert len(long) <= 63 and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", long)


def test_lifecycle_create_start_connect_stop_delete(server, capsys):
    pw = FakePW()
    backend = MorrowBackend(server.url, KEY)
    session = backend.start(pw, "https://www.magazin.ro/")
    name = session.detail["morrow_profile"]
    assert re.fullmatch(r"lexora-magazin-ro-\d{14}", name)
    assert server.bodies[0] == {"name": name, "locale": "ro-RO", "timezone": "Europe/Bucharest"}
    assert server.profiles[name]["status"] == "running"
    assert pw.connected == [f"ws://127.0.0.1:{urlsplit(server.url).port}/playwright/{name}?token=s3cret%20key"]
    assert session.name == "morrow" and session.version == "camoufox-fake"
    assert session.meta()["browser"] == "morrow" and session.meta()["morrow_profile_kept"] is False
    assert "locale" not in session.context_options and "timezone_id" not in session.context_options

    backend.stop(session)
    assert pw.browser.closed and name not in server.profiles
    assert server.calls == [("GET", "/api/v1/health"), ("POST", "/api/v1/profiles"),
                            ("POST", f"/api/v1/profiles/{name}/start"), ("POST", f"/api/v1/profiles/{name}/stop"),
                            ("DELETE", f"/api/v1/profiles/{name}")]
    assert capsys.readouterr().err == ""


def test_keep_profile_stops_but_keeps_and_prints_name(server, capsys):
    backend = MorrowBackend(server.url, KEY, keep_profile=True)
    session = backend.start(FakePW(), "magazin.ro")
    name = session.detail["morrow_profile"]
    assert session.detail["morrow_profile_kept"] is True
    backend.stop(session)
    assert server.profiles[name]["status"] == "stopped" and server.deleted() == []
    err = capsys.readouterr().err
    assert f"Kept Morrow profile {name}" in err
    assert '-H "Authorization: Bearer $MORROW_API_KEY"' in err  # double quotes: the shell expands the key


def test_connect_failure_deletes_profile_and_hides_key(server):
    pw = FakePW(fail=RuntimeError(f"WebSocket error: ws://x/playwright/p?token={KEY.replace(' ', '%20')} 428"))
    with pytest.raises(MorrowUnavailable) as e:
        MorrowBackend(server.url, KEY).start(pw, "magazin.ro")
    assert "Could not attach Playwright" in str(e.value) and "s3cret" not in str(e.value)
    assert server.profiles == {} and len(server.deleted()) == 1


def test_start_failure_deletes_profile():
    with fake_morrow(start_fails=True) as server:
        with pytest.raises(MorrowUnavailable, match="browser_launch_failed"):
            MorrowBackend(server.url, KEY).start(FakePW(), "magazin.ro")
        assert server.profiles == {} and len(server.deleted()) == 1


@pytest.mark.parametrize("error", [RuntimeError("boom"), KeyboardInterrupt()])
def test_crawl_failure_or_ctrl_c_still_deletes_profile(env, monkeypatch, tmp_path, error):
    pw_browser = FakeBrowser()
    monkeypatch.setattr(MorrowBackend, "connect", lambda self, pw, ws: pw_browser)

    def explode(self):
        raise error
    monkeypatch.setattr(crawl.Crawler, "run", explode)
    with pytest.raises(type(error)):
        crawl.main(["https://magazin.ro", "--out", str(tmp_path)])
    assert env.profiles == {} and len(env.deleted()) == 1 and pw_browser.closed


def test_crawl_failure_with_keep_profile_keeps_it(env, monkeypatch, tmp_path):
    monkeypatch.setattr(MorrowBackend, "connect", lambda self, pw, ws: FakeBrowser())
    monkeypatch.setattr(crawl.Crawler, "run", lambda self: 1 / 0)
    with pytest.raises(ZeroDivisionError):
        crawl.main(["https://magazin.ro", "--out", str(tmp_path), "--keep-profile"])
    assert len(env.profiles) == 1 and env.deleted() == []


# --- errors: auth, unreachable, proxy -----------------------------------------------------------------

def test_wrong_api_key_is_explained_and_creates_nothing(server, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("MORROW_URL", server.url)
    monkeypatch.setenv("MORROW_API_KEY", "wrong")
    assert crawl.main(["https://magazin.ro", "--out", str(tmp_path)]) == 2
    err = capsys.readouterr().err
    assert "rejected MORROW_API_KEY" in err and "401" in err and "docker logs morrow" in err
    assert server.profiles == {} and "wrong" not in err


def test_unreachable_morrow_is_explained_no_container_started(monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("MORROW_URL", f"http://127.0.0.1:{closed_port()}")
    monkeypatch.setenv("MORROW_API_KEY", KEY)
    calls: list = []
    monkeypatch.setattr("subprocess.run", lambda *a, **k: calls.append(a))  # e.g. `docker run`
    monkeypatch.setattr("os.system", lambda *a, **k: calls.append(a))
    assert crawl.main(["https://magazin.ro", "--out", str(tmp_path)]) == 2
    err = capsys.readouterr().err
    assert "is not reachable" in err and "docker run -d --name morrow" in err and "--browser chromium" in err
    assert "never starts containers" in err and calls == []


def test_not_morrow_at_url(tmp_path, monkeypatch, capsys):
    from site_server import serve_fixture_site
    with serve_fixture_site() as site:  # a plain web server, not Morrow
        monkeypatch.setenv("MORROW_URL", site.url)
        monkeypatch.setenv("MORROW_API_KEY", KEY)
        assert crawl.main(["https://magazin.ro", "--out", str(tmp_path)]) == 2
    assert "pointing at Morrow" in capsys.readouterr().err


def test_proxy_is_preflighted_passed_to_profile_and_redacted():
    with fake_morrow(proxy_country="DE") as server:
        backend = MorrowBackend(server.url, KEY, proxy="http://user:pw@ro.proxy.example:8000")
        session = backend.start(FakePW(), "magazin.ro")
        assert server.calls[1] == ("POST", "/api/v1/proxy/check")
        assert server.bodies[0] == {"proxy": "http://user:pw@ro.proxy.example:8000"}
        assert server.bodies[1]["proxy"] == "http://user:pw@ro.proxy.example:8000"
        assert session.detail["morrow_proxy"] == "http://ro.proxy.example:8000"
        assert "pw@" not in json.dumps(session.meta())
        assert session.exit_hint == {"country": "DE", "source": "morrow proxy check"}
        assert egress.lookup(session) == {"exit_ip_country": "DE", "exit_ip_source": "morrow proxy check",
                                          "warnings": []}
        backend.stop(session)
        assert server.profiles == {}


def test_unreachable_proxy_fails_before_creating_a_profile():
    with fake_morrow(proxy_ok=False) as server:
        with pytest.raises(MorrowUnavailable, match="MORROW_PROXY .*failed Morrow's proxy check") as e:
            MorrowBackend(server.url, KEY, proxy="http://u:p@bad.example:1").start(FakePW(), "magazin.ro")
        assert "u:p@" not in str(e.value) and server.profiles == {}


# --- exit country and the EU/EEA warning --------------------------------------------------------------

@pytest.mark.parametrize("country,warn", [("RO", False), ("de", False), ("NO", False), ("US", True),
                                          ("GB", True), ("CH", True), (None, False)])
def test_eu_eea_warning(country, warn):
    w = egress.warnings_for(country)
    assert bool(w) is warn
    if warn:
        assert country.upper() in w[0] and "outside the EU/EEA" in w[0]


def test_non_eu_proxy_exit_warns():
    session = BrowserSession("morrow", None)
    session.exit_hint = {"country": "US", "source": "morrow proxy check"}
    info = egress.lookup(session)
    assert info["exit_ip_country"] == "US" and info["warnings"]
    meta = egress.merge({"warnings": ["earlier"], "exit_ip_country": None}, info)
    assert meta["exit_ip_country"] == "US" and meta["warnings"][0] == "earlier" and len(meta["warnings"]) == 2


class _Resp:
    def __init__(self, status, doc):
        self.status, self.doc = status, doc

    def json(self):
        return self.doc


class _Ctx:
    def __init__(self, answers):
        self.answers, self.closed = answers, False

    def new_page(self):
        return SimpleNamespace(goto=lambda url, **kw: self.answers[url]() if callable(self.answers[url])
                               else self.answers[url])

    def close(self):
        self.closed = True


def test_lookup_falls_back_between_endpoints_and_handles_failure(monkeypatch):
    monkeypatch.setenv("LEXORA_GEOIP_URL", "https://a.test/, https://b.test/json")

    def boom():
        raise RuntimeError("net::ERR_NAME_NOT_RESOLVED")
    ctx = _Ctx({"https://a.test/": boom, "https://b.test/json": _Resp(200, {"country_code": "us"})})
    session = SimpleNamespace(exit_hint=None, new_context=lambda: ctx)
    info = egress.lookup(session)
    assert info["exit_ip_country"] == "US" and info["exit_ip_source"] == "b.test" and info["warnings"] and ctx.closed

    ctx = _Ctx({"https://a.test/": boom, "https://b.test/json": _Resp(429, {})})
    info = egress.lookup(SimpleNamespace(exit_hint=None, new_context=lambda: ctx))
    assert info["exit_ip_country"] is None and info["warnings"] == []
    assert "a.test: net::ERR_NAME_NOT_RESOLVED" in info["exit_ip_error"] and "HTTP 429" in info["exit_ip_error"]

    monkeypatch.setenv("LEXORA_GEOIP_URL", "off")
    assert egress.lookup(SimpleNamespace(exit_hint=None))["exit_ip_country"] is None


# --- full crawl through the Morrow lifecycle (local Chromium stands in for Camoufox) --------------------

@pytest.fixture
def chromium_as_morrow(monkeypatch):
    from lexlib.browser import ChromiumLocal
    try:
        from lexlib.browser import open_browser
        with open_browser("chromium"):
            pass
    except (ImportError, BrowserUnavailable) as e:
        pytest.skip(f"no headless Chromium available ({str(e).splitlines()[0]})")
    seen: list[str] = []

    def connect(self, pw, ws):
        seen.append(ws)
        return ChromiumLocal().start(pw, "").browser
    monkeypatch.setattr(MorrowBackend, "connect", connect)
    return seen


@contextmanager
def geo_server(country: str) -> Iterator[str]:
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def do_GET(self):
            body = json.dumps({"ip": "198.51.100.1", "country": country}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{srv.server_address[1]}/json"
    finally:
        srv.shutdown()
        srv.server_close()


@pytest.mark.browser
def test_crawl_via_morrow_backend_records_browser_profile_and_exit_warning(env, chromium_as_morrow, monkeypatch,
                                                                           tmp_path, capsys):
    from site_server import serve_fixture_site
    out = tmp_path / "legal"
    with serve_fixture_site() as site, geo_server("US") as geo:
        monkeypatch.setenv("LEXORA_GEOIP_URL", geo)
        code = crawl.main([site.url, "--out", str(out), "--delay", "0", "--max-pages", "3"])
    captured = capsys.readouterr()
    assert code == 0
    summary = json.loads(captured.out)
    meta = json.loads((out / ".lexora" / "signals.web.json").read_text())["web_meta"]
    name = meta["morrow_profile"]
    assert meta["browser"] == "morrow" and summary["browser"] == "morrow"
    assert json.loads((out / ".lexora" / "checks.json").read_text())["browser"] == "morrow"
    assert re.fullmatch(r"lexora-127-0-0-1-\d{14}", name) and summary["morrow_profile"] == name
    assert chromium_as_morrow == [f"ws://127.0.0.1:{urlsplit(env.url).port}/playwright/{name}?token=s3cret%20key"]
    assert env.profiles == {} and env.deleted() == [name]  # deleted after the crawl
    assert meta["exit_ip_country"] == "US" and meta["exit_ip_source"] == "127.0.0.1"
    assert meta["warnings"] and "outside the EU/EEA" in meta["warnings"][0]
    assert summary["warnings"] == meta["warnings"] and "Warning: The crawl exited" in captured.err
    assert meta["pages_crawled"] == 3


@pytest.mark.browser
def test_chromium_backend_records_exit_country_too(monkeypatch, tmp_path, capsys):
    from site_server import serve_fixture_site
    try:
        from lexlib.browser import open_browser
        with open_browser("chromium"):
            pass
    except (ImportError, BrowserUnavailable) as e:
        pytest.skip(f"no headless Chromium available ({str(e).splitlines()[0]})")
    out = tmp_path / "legal"
    with serve_fixture_site() as site, geo_server("RO") as geo:
        monkeypatch.setenv("LEXORA_GEOIP_URL", geo)
        assert crawl.main([site.url, "--out", str(out), "--delay", "0", "--max-pages", "1"]) == 0
    summary = json.loads(capsys.readouterr().out)
    meta = json.loads((out / ".lexora" / "signals.web.json").read_text())["web_meta"]
    assert meta["browser"] == "chromium-local" and meta["exit_ip_country"] == "RO" and meta["warnings"] == []
    assert summary["exit_ip_country"] == "RO" and "warnings" not in summary and "browser_note" in summary


@pytest.mark.browser
def test_real_ctrl_c_during_page_load_still_deletes_profile(env, chromium_as_morrow, tmp_path):
    """SIGINT while Playwright's loop runs used to kill its dispatcher; cleanup then spun forever."""
    import faulthandler
    import os
    import signal
    import time

    class Slow(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def do_GET(self):
            if self.path == "/robots.txt":
                self.send_error(404)
                return
            time.sleep(3)
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<html><body>slow</body></html>")
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Slow)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    timer = threading.Timer(1.5, lambda: os.kill(os.getpid(), signal.SIGINT))
    faulthandler.dump_traceback_later(60, exit=True)  # fail loudly instead of hanging if cleanup spins
    try:
        timer.start()
        with pytest.raises(KeyboardInterrupt):
            crawl.main([f"http://127.0.0.1:{srv.server_address[1]}/", "--out", str(tmp_path), "--delay", "0"])
    finally:
        faulthandler.cancel_dump_traceback_later()
        timer.cancel()
        srv.shutdown()
        srv.server_close()
    assert env.profiles == {} and len(env.deleted()) == 1
    assert signal.getsignal(signal.SIGINT) is signal.default_int_handler  # handler restored
