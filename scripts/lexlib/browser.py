"""Browser backends for the crawler, behind one small interface.

The crawl logic only sees a ``BrowserSession``: ``session.new_context()`` gives a
fresh, isolated Playwright ``BrowserContext`` (no cookies, no storage), and
``session.name`` / ``session.version`` go into ``web_meta``. A backend decides how
the browser is obtained:

- ``chromium`` (this module): local headless Chromium. Uses the Playwright-managed
  build; if it is not installed, falls back to a system Chromium/Chrome; otherwise
  raises ``BrowserUnavailable`` with the install command.
- ``morrow`` (``lexlib.morrow``): a throwaway Morrow profile (ro-RO, Europe/Bucharest),
  attached with ``playwright.firefox.connect(ws_url)``; ``new_context()`` there is a fresh
  isolated Camoufox context, never the profile's persistent one. Deleted on stop.

``open_browser(kind, target, **options)`` passes ``options`` (e.g. ``keep_profile``) to the
backend's constructor. ``session.exit_hint`` is the exit country a backend already knows
(Morrow's proxy check), used by ``lexlib.egress``.

Requires ``playwright==1.60.*`` (pinned to match Morrow's playwright-core 1.60.0).
"""

from __future__ import annotations

import os
import shutil
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator, Protocol

INSTALL_HINT = (
    "No Chromium available for the crawl. Install Playwright's Chromium once with:\n"
    "    uvx --from 'playwright==1.60.*' playwright install chromium\n"
    "(or install Chromium/Google Chrome system-wide, or point LEXORA_CHROMIUM at a Chromium binary)."
)

# Context defaults: a Romanian visitor on a desktop screen.
CONTEXT_DEFAULTS: dict[str, Any] = {
    "locale": "ro-RO",
    "timezone_id": "Europe/Bucharest",
    "viewport": {"width": 1366, "height": 900},
    "accept_downloads": False,
    "ignore_https_errors": False,
}

SYSTEM_CHROMIUM = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"]
SYSTEM_CHROMIUM_PATHS = [
    "/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome", "/snap/bin/chromium",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]


class BrowserUnavailable(RuntimeError):
    pass


@dataclass
class BrowserSession:
    name: str  # web_meta.browser: "chromium-local" | "morrow"
    browser: Any  # playwright.sync_api.Browser
    version: str = ""
    detail: dict[str, Any] = field(default_factory=dict)  # e.g. executable, profile name
    context_options: dict[str, Any] = field(default_factory=lambda: dict(CONTEXT_DEFAULTS))
    exit_hint: dict[str, Any] | None = None  # {"country": "RO", "source": "..."} when the backend knows it

    def new_context(self, **overrides: Any) -> Any:
        return self.browser.new_context(**{**self.context_options, **overrides})

    def meta(self) -> dict[str, Any]:
        return {"browser": self.name, "browser_version": self.version, **self.detail}


class Backend(Protocol):
    def start(self, pw: Any, target: str) -> BrowserSession: ...

    def stop(self, session: BrowserSession) -> None: ...


def find_system_chromium() -> str | None:
    env = os.environ.get("LEXORA_CHROMIUM")
    if env:
        return env if os.path.exists(env) else None
    for name in SYSTEM_CHROMIUM:
        p = shutil.which(name)
        if p:
            return p
    return next((p for p in SYSTEM_CHROMIUM_PATHS if os.path.exists(p)), None)


class ChromiumLocal:
    """Local headless Chromium: Playwright-managed build first, then a system Chromium."""

    def __init__(self, args: list[str] | None = None):
        self.args = args or []

    def start(self, pw: Any, target: str) -> BrowserSession:
        from playwright.sync_api import Error as PlaywrightError

        forced = os.environ.get("LEXORA_CHROMIUM")
        if not forced:
            try:
                b = pw.chromium.launch(headless=True, args=self.args)
                return BrowserSession("chromium-local", b, b.version, {"browser_executable": "playwright-managed"})
            except PlaywrightError as e:
                if "Executable doesn't exist" not in str(e) and "playwright install" not in str(e):
                    raise
        exe = find_system_chromium()
        if not exe:
            raise BrowserUnavailable(INSTALL_HINT)
        try:
            b = pw.chromium.launch(headless=True, executable_path=exe, args=self.args)
        except PlaywrightError as e:
            raise BrowserUnavailable(f"System Chromium at {exe} failed to start: {e}\n\n{INSTALL_HINT}") from e
        return BrowserSession("chromium-local", b, b.version, {"browser_executable": exe})

    def stop(self, session: BrowserSession) -> None:
        session.browser.close()


def _morrow(**options: Any) -> Backend:
    from lexlib.morrow import MorrowBackend

    return MorrowBackend(**options)


BACKENDS: dict[str, Callable[..., Backend]] = {"chromium": ChromiumLocal, "morrow": _morrow}


@contextmanager
def _interrupt_in_main_greenlet() -> Iterator[None]:
    """Deliver Ctrl-C to the main greenlet while Playwright runs.

    Playwright's sync API runs its event loop in a dispatcher greenlet. If SIGINT's
    KeyboardInterrupt is raised there (it usually is: that is where the process waits), the
    dispatcher dies and every later Playwright call - ``ctx.close()`` in a ``finally``, the
    backend's ``stop`` - busy-spins forever, so the Morrow profile is never deleted. Throwing
    the interrupt into the main greenlet instead leaves the loop alive and lets cleanup run.
    """
    import signal
    import threading

    if (threading.current_thread() is not threading.main_thread()
            or signal.getsignal(signal.SIGINT) is not signal.default_int_handler):
        yield
        return
    import greenlet

    main = greenlet.getcurrent()

    def on_sigint(signum: int, frame: Any) -> None:
        if greenlet.getcurrent() is main:
            raise KeyboardInterrupt
        main.throw(KeyboardInterrupt)

    previous = signal.signal(signal.SIGINT, on_sigint)
    try:
        yield
    finally:
        signal.signal(signal.SIGINT, previous)


@contextmanager
def open_browser(kind: str = "chromium", target: str = "", **options: Any) -> Iterator[BrowserSession]:
    """Start a browser session of the given backend kind; always stopped on exit (also on Ctrl-C)."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as e:  # pragma: no cover - only outside `uv run`
        raise BrowserUnavailable("Python Playwright is not installed; run the crawler with `uv run`.") from e
    if kind not in BACKENDS:
        raise BrowserUnavailable(f"Unknown browser backend '{kind}'. Available: {', '.join(BACKENDS)}")
    with _interrupt_in_main_greenlet(), sync_playwright() as pw:
        backend = BACKENDS[kind](**options)
        session = backend.start(pw, target)
        try:
            yield session
        finally:
            backend.stop(session)
