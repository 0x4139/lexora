"""Local servers for the crawl fixture site (no internet in tests).

``serve_fixture_site(name="site")`` starts two threads:
- the site, ``fixtures/<name>`` on http://127.0.0.1:<port>;
- a "third party", ``fixtures/thirdparty`` on http://localhost:<port2> (a different host).
  In HTML, ``__THIRD_PARTY__`` becomes that origin and ``__THIRD_PARTY_PORT__`` its port, so a
  page can also use another third-party host name: ``http://fonts.localhost:__THIRD_PARTY_PORT__/``
  (Chromium resolves ``*.localhost`` to the loopback address).

``https=True`` serves the site over TLS with a throwaway certificate generated per test session
by ``trustme`` (127.0.0.1, localhost, *.localhost; no key is committed) and an HSTS header; the
browser context must then ignore certificate errors (``lexlib.browser.CONTEXT_DEFAULTS``).

Every request is logged as (method, path) so tests can assert what the crawler fetched.
"""

from __future__ import annotations

import ssl
import threading
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Iterator

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
_TLS_CERT = None


def _tls_cert():
    """A throwaway server certificate (generated once per process, never written to the repo)."""
    global _TLS_CERT
    if _TLS_CERT is None:
        import trustme
        _TLS_CERT = trustme.CA().issue_cert("127.0.0.1", "localhost", "*.localhost")
    return _TLS_CERT


class _Logged(SimpleHTTPRequestHandler):
    log: list[tuple[str, str]]

    def log_message(self, *args) -> None:  # keep test output quiet
        pass

    def do_POST(self) -> None:
        self.log.append(("POST", self.path))
        self.send_error(405)

    def do_GET(self) -> None:
        self.log.append(("GET", self.path))
        super().do_GET()


class _Site(_Logged):
    third_party: str = ""
    https: bool = False

    def end_headers(self) -> None:
        if self.https:
            self.send_header("Strict-Transport-Security", "max-age=31536000")
        super().end_headers()

    def do_GET(self) -> None:
        self.log.append(("GET", self.path))
        path = Path(self.translate_path(self.path))
        if path.is_dir():
            path = path / "index.html"
        if path.suffix != ".html" or not path.exists():
            return SimpleHTTPRequestHandler.do_GET(self)
        body = (path.read_text(encoding="utf-8").replace("__THIRD_PARTY__", self.third_party)
                .replace("__THIRD_PARTY_PORT__", self.third_party.rsplit(":", 1)[-1]).encode())
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Set-Cookie", "PHPSESSID=abc123; Path=/; HttpOnly; SameSite=Lax")
        self.end_headers()
        self.wfile.write(body)


@contextmanager
def _serve(handler, directory: Path, https: bool = False) -> Iterator[ThreadingHTTPServer]:
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(handler, directory=str(directory)))
    if https:
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        _tls_cert().configure_cert(ctx)
        srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        yield srv
    finally:
        srv.shutdown()
        srv.server_close()


class FixtureSite:
    def __init__(self, url: str, third_party_url: str, log: list, third_party_log: list):
        self.url, self.third_party_url = url, third_party_url
        self.log, self.third_party_log = log, third_party_log

    def paths(self, method: str = "GET") -> list[str]:
        return [p for m, p in self.log if m == method]


@contextmanager
def serve_fixture_site(name: str = "site", https: bool = False) -> Iterator[FixtureSite]:
    """Serve ``fixtures/<name>`` (``site``, ``site-violations``, ``site-compliant``) plus the third party."""
    tp_log: list = []
    site_log: list = []
    tp_handler = type("TP", (_Logged,), {"log": tp_log})
    with _serve(tp_handler, FIXTURES / "thirdparty") as tp:
        tp_url = f"http://localhost:{tp.server_address[1]}"
        site_handler = type("Site", (_Site,), {"log": site_log, "third_party": tp_url, "https": https})
        with _serve(site_handler, FIXTURES / name, https=https) as site:
            scheme = "https" if https else "http"
            yield FixtureSite(f"{scheme}://127.0.0.1:{site.server_address[1]}/", tp_url, site_log, tp_log)
