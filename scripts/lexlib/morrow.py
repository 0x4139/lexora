"""Morrow browser backend (jekyo/morrow): a throwaway Romanian Camoufox profile per crawl.

Lifecycle (one crawl):

1. ``GET /api/v1/health`` — is Morrow there at all? (unauthenticated)
2. ``POST /api/v1/proxy/check`` when ``MORROW_PROXY`` is set — preflight; its country is the
   exit country of the crawl.
3. ``POST /api/v1/profiles`` — ``lexora-<domain>-<timestamp>``, locale ``ro-RO``, timezone
   ``Europe/Bucharest``, ``proxy`` from ``MORROW_PROXY``.
4. ``POST /api/v1/profiles/<name>/start``, then Playwright
   ``firefox.connect("ws://<host>/playwright/<name>?token=<key>")``.
5. At the end — also on errors and Ctrl-C — disconnect, ``POST .../stop`` and
   ``DELETE /api/v1/profiles/<name>`` (Morrow refuses to delete a running profile).
   ``--keep-profile`` stops it but keeps it, and its name is reported.

Fresh state per page/pass: a Morrow profile has one *persistent* context
(``browser.contexts[0]``), which the crawler never uses. ``session.new_context()`` calls
``browser.new_context()`` on the attached Camoufox instead: verified against Morrow 1.3.7
(Camoufox/Firefox 152), it gives a new, isolated context — no cookies, storage or cache from
the persistent context or any other context — that still carries the profile's fingerprint,
``ro-RO`` locale and ``Europe/Bucharest`` timezone (Camoufox applies those engine-wide). No
locale/timezone/viewport overrides are passed: Playwright's overrides would make the
fingerprint inconsistent (e.g. ``navigator.languages`` changes). So the crawl logic, and the
reject/accept passes, get the same "fresh, untouched context" contract as with Chromium.

Lexora never starts Morrow itself: a missing, unreachable or unauthorised Morrow raises
``MorrowUnavailable`` with setup instructions.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any, Mapping
from urllib.parse import quote, urlsplit, urlunsplit

from lexlib.browser import BrowserSession, BrowserUnavailable

ENV_URL, ENV_KEY, ENV_PROXY = "MORROW_URL", "MORROW_API_KEY", "MORROW_PROXY"
LOCALE, TIMEZONE = "ro-RO", "Europe/Bucharest"
PROFILE_PREFIX = "lexora"
PROFILE_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")  # Morrow's profile-name rule

# Camoufox brings its own coherent locale/timezone/screen; only behavioural options here.
CONTEXT_OPTIONS: dict[str, Any] = {"accept_downloads": False, "ignore_https_errors": False}

HTTP_TIMEOUT_S = 15
START_TIMEOUT_S = 180  # a cold Camoufox launch can take a while
CONNECT_TIMEOUT_MS = 60000
DELETE_RETRIES = 10

SETUP = (
    "Run Morrow with Docker (Lexora never starts containers itself):\n"
    "    docker run -d --name morrow -e MORROW_API_KEY=change-me \\\n"
    "      -v morrow-data:/data -p 3000:3000 ghcr.io/jekyo/morrow:latest\n"
    "    export MORROW_URL=http://localhost:3000\n"
    "    export MORROW_API_KEY=change-me\n"
    "    export MORROW_PROXY=http://user:pass@ro.proxy.example:8000   # optional: Romanian/EU exit IP\n"
    "Or crawl with local headless Chromium instead: unset MORROW_URL / MORROW_API_KEY, "
    "or pass --browser chromium."
)


class MorrowUnavailable(BrowserUnavailable):
    pass


class MorrowError(RuntimeError):
    def __init__(self, status: int, code: str, message: str):
        super().__init__(f"HTTP {status} {code}: {message}")
        self.status, self.code, self.message = status, code, message


# --- configuration / selection -------------------------------------------------------------------

def configured(env: Mapping[str, str] | None = None) -> bool:
    env = os.environ if env is None else env
    return bool(env.get(ENV_URL, "").strip() and env.get(ENV_KEY, "").strip())


def select_backend(requested: str | None, env: Mapping[str, str] | None = None) -> tuple[str, str | None]:
    """(backend kind, note for the operator). ``--browser`` wins; else Morrow when configured."""
    env = os.environ if env is None else env
    if requested == "morrow" and not configured(env):
        missing = " and ".join(k for k in (ENV_URL, ENV_KEY) if not env.get(k, "").strip())
        raise MorrowUnavailable(f"--browser morrow needs {missing} to point at a running Morrow.\n\n{SETUP}")
    if requested:
        return requested, None
    if configured(env):
        return "morrow", None
    have = [k for k in (ENV_URL, ENV_KEY) if env.get(k, "").strip()]
    why = (f"{ENV_URL} and {ENV_KEY} are not set" if not have else
           f"{have[0]} is set but {ENV_KEY if have[0] == ENV_URL else ENV_URL} is not")
    return "chromium", (f"Morrow not configured ({why}): crawling with local headless Chromium. "
                        "Sites with bot protection may block it; see README 'Optional: Morrow for crawling'.")


def profile_name(target: str, now: datetime | None = None) -> str:
    """``lexora-<domain>-<UTC timestamp>``, within Morrow's ``[a-z0-9-]{1,63}`` rule."""
    host = (urlsplit(target if "://" in target else "https://" + target).hostname or "site").lower()
    if host.startswith("www."):
        host = host[4:]
    domain = re.sub(r"-{2,}", "-", re.sub(r"[^a-z0-9]", "-", host)).strip("-")[:40].strip("-") or "site"
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y%m%d%H%M%S")
    return f"{PROFILE_PREFIX}-{domain}-{stamp}"


def redact_proxy(proxy: str | None) -> str | None:
    """Proxy URL without credentials (never written to web_meta)."""
    if not proxy:
        return None
    u = urlsplit(proxy if "://" in proxy else "http://" + proxy)
    netloc = u.hostname or ""
    if u.port:
        netloc += f":{u.port}"
    return urlunsplit((u.scheme, netloc, "", "", ""))


# --- REST client ---------------------------------------------------------------------------------

class MorrowClient:
    def __init__(self, base_url: str, api_key: str, timeout_s: float = HTTP_TIMEOUT_S):
        self.base_url = base_url.strip().rstrip("/")
        self.api_key = api_key.strip()
        self.timeout_s = timeout_s

    def _request(self, method: str, path: str, body: dict[str, Any] | None = None,
                 timeout_s: float | None = None, auth: bool = True) -> Any:
        headers = {"Accept": "application/json"}
        if auth:
            headers["Authorization"] = f"Bearer {self.api_key}"
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(self.base_url + path, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout_s or self.timeout_s) as r:
                raw = r.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            try:
                err = json.loads(e.read() or b"{}").get("error") or {}
            except (ValueError, AttributeError):
                err = {}
            raise MorrowError(e.code, err.get("code", "http_error"), err.get("message", e.reason or "")) from None
        except (urllib.error.URLError, OSError) as e:  # refused, DNS, timeout
            reason = getattr(e, "reason", e)
            raise MorrowUnavailable(
                f"Morrow at {self.base_url} is not reachable ({reason}).\n"
                f"Check that it is running and that {ENV_URL} is right.\n\n{SETUP}") from None

    def _auth(self, e: MorrowError) -> MorrowUnavailable:
        return MorrowUnavailable(
            f"Morrow at {self.base_url} rejected {ENV_KEY} ({e}).\n"
            f"Set {ENV_KEY} to the key Morrow was started with (`docker logs morrow` shows the key "
            f"Morrow generated if none was given).\n\n{SETUP}")

    def health(self) -> dict[str, Any]:
        try:
            doc = self._request("GET", "/api/v1/health", auth=False)
        except MorrowError as e:
            raise MorrowUnavailable(f"{self.base_url} answered /api/v1/health with {e}: is {ENV_URL} "
                                    f"pointing at Morrow?\n\n{SETUP}") from None
        if not isinstance(doc, dict) or doc.get("ok") is not True:
            raise MorrowUnavailable(f"{self.base_url} does not look like Morrow (unexpected /api/v1/health "
                                    f"answer).\n\n{SETUP}")
        return doc

    def check_proxy(self, proxy: str) -> dict[str, Any]:
        try:
            return self._request("POST", "/api/v1/proxy/check", {"proxy": proxy}, timeout_s=60)
        except MorrowError as e:
            if e.status == 401:
                raise self._auth(e) from None
            raise MorrowUnavailable(f"{ENV_PROXY} ({redact_proxy(proxy)}) failed Morrow's proxy check: "
                                    f"{e.message or e.code}. Fix or unset {ENV_PROXY}.") from None

    def create_profile(self, name: str, proxy: str | None = None) -> dict[str, Any]:
        body: dict[str, Any] = {"name": name, "locale": LOCALE, "timezone": TIMEZONE}
        if proxy:
            body["proxy"] = proxy
        try:
            return self._request("POST", "/api/v1/profiles", body)
        except MorrowError as e:
            if e.status == 401:
                raise self._auth(e) from None
            raise

    def start_profile(self, name: str) -> dict[str, Any]:
        return self._request("POST", f"/api/v1/profiles/{quote(name)}/start", timeout_s=START_TIMEOUT_S)

    def stop_profile(self, name: str) -> None:
        self._request("POST", f"/api/v1/profiles/{quote(name)}/stop", timeout_s=60)

    def delete_profile(self, name: str) -> None:
        self._request("DELETE", f"/api/v1/profiles/{quote(name)}")

    def get_profile(self, name: str) -> dict[str, Any]:
        return self._request("GET", f"/api/v1/profiles/{quote(name)}")

    def ws_endpoint(self, name: str) -> str:
        u = urlsplit(self.base_url)
        scheme = "wss" if u.scheme == "https" else "ws"
        return urlunsplit((scheme, u.netloc, f"{u.path}/playwright/{quote(name)}", f"token={quote(self.api_key)}", ""))

    def redact(self, text: str) -> str:
        return text.replace(quote(self.api_key), "***").replace(self.api_key, "***") if self.api_key else text


# --- backend -------------------------------------------------------------------------------------

class MorrowBackend:
    """``BACKENDS["morrow"]``: same ``start``/``stop`` interface as ``ChromiumLocal``."""

    def __init__(self, url: str | None = None, api_key: str | None = None, proxy: str | None = None,
                 keep_profile: bool = False, log: Any = None):
        url = url if url is not None else os.environ.get(ENV_URL, "")
        api_key = api_key if api_key is not None else os.environ.get(ENV_KEY, "")
        if not (url.strip() and api_key.strip()):
            raise MorrowUnavailable(f"Morrow needs {ENV_URL} and {ENV_KEY}.\n\n{SETUP}")
        self.client = MorrowClient(url, api_key)
        self.proxy = (proxy if proxy is not None else os.environ.get(ENV_PROXY, "")).strip() or None
        self.keep_profile = keep_profile
        self.log = log or sys.stderr
        self.profile: str | None = None

    def _say(self, msg: str) -> None:
        print(msg, file=self.log)

    def connect(self, pw: Any, ws_endpoint: str) -> Any:
        return pw.firefox.connect(ws_endpoint, timeout=CONNECT_TIMEOUT_MS)

    def start(self, pw: Any, target: str) -> BrowserSession:
        health = self.client.health()
        egress = self.client.check_proxy(self.proxy) if self.proxy else None
        name = profile_name(target)
        try:
            self.client.create_profile(name, self.proxy)
        except MorrowError as e:
            if e.code != "profile_exists":
                raise MorrowUnavailable(f"Morrow could not create profile {name}: {e}") from None
            name = f"{name}-2"
            self.client.create_profile(name, self.proxy)
        self.profile = name
        try:
            try:
                self.client.start_profile(name)
                browser = self.connect(pw, self.client.ws_endpoint(name))
            except MorrowError as e:
                raise MorrowUnavailable(f"Morrow could not start profile {name}: {e}") from None
            except MorrowUnavailable:
                raise
            except Exception as e:  # Playwright connect errors (version mismatch, closed socket, ...)
                msg = self.client.redact(str(e).strip().splitlines()[0] if str(e).strip() else repr(e))
                raise MorrowUnavailable(
                    f"Could not attach Playwright to Morrow profile {name}: {msg}\n"
                    f"Lexora's Playwright is 1.60.x; Morrow must run a matching playwright-core (1.60).") from None
        except BaseException:
            self._cleanup(name)
            raise
        detail = {
            "morrow_url": self.client.base_url,
            "morrow_version": health.get("version"),
            "morrow_profile": name,
            "morrow_profile_kept": self.keep_profile,
            "morrow_proxy": redact_proxy(self.proxy),
            "locale": LOCALE,
            "timezone": TIMEZONE,
        }
        session = BrowserSession("morrow", browser, getattr(browser, "version", ""), detail, dict(CONTEXT_OPTIONS))
        if egress and egress.get("country"):
            session.exit_hint = {"country": egress["country"], "source": "morrow proxy check"}
        return session

    def stop(self, session: BrowserSession) -> None:
        try:
            session.browser.close()  # a connected browser: only disconnects, Morrow keeps running
        except Exception:
            pass
        if self.profile:
            self._cleanup(self.profile)

    def _cleanup(self, name: str) -> None:
        """Stop the profile, then delete it (unless kept). Never raises: it runs in ``finally``."""
        try:
            self.client.stop_profile(name)
        except (MorrowError, MorrowUnavailable):
            pass  # not running / already gone; the delete below reports real problems
        if self.keep_profile:
            self._say(f"Kept Morrow profile {name} (--keep-profile). Delete it when done: "
                      f"curl -X DELETE -H \"Authorization: Bearer $MORROW_API_KEY\" "
                      f"{self.client.base_url}/api/v1/profiles/{name}")
            return
        for attempt in range(DELETE_RETRIES):
            try:
                self.client.delete_profile(name)
                return
            except MorrowError as e:
                if e.status == 404:
                    return
                if e.code == "profile_not_stopped" and attempt < DELETE_RETRIES - 1:
                    time.sleep(1)
                    try:
                        self.client.stop_profile(name)
                    except (MorrowError, MorrowUnavailable):
                        pass
                    continue
                err: Exception = e
            except MorrowUnavailable as e:
                err = e
            self._say(f"Warning: could not delete Morrow profile {name}: {str(err).splitlines()[0]}. "
                      f"Delete it by hand: curl -X DELETE -H \"Authorization: Bearer $MORROW_API_KEY\" "
                      f"{self.client.base_url}/api/v1/profiles/{name}")
            return
