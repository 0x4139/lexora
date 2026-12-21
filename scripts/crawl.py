# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright==1.60.*", "pyyaml>=6"]
# ///
"""Crawl a live website (read-only) and record what it does before and after consent, with evidence.

Usage:
    uv run scripts/crawl.py https://site.ro [--max-pages 30] [--out legal] [--browser morrow|chromium]
                                            [--keep-profile] [--checks-only] [--delay 0.5] [--consent-pages 10]
                                            [--no-axe]
    uv run scripts/crawl.py --recheck [--out legal]

Visits up to --max-pages same-site pages (www. and the apex count as one site),
legal/footer links first, then contact, signup/account, cart and checkout. Honours
robots.txt (RFC 9309), never submits forms, never follows add-to-cart/logout links.
Each page is loaded in a fresh browser context and left untouched (pre-consent pass):
cookies, local/session storage keys, third-party requests, forms and a screenshot are
recorded with the page URL, plus what the consent banner looks like (lexlib.consent), the
page text (whole for legal/contact pages), footer text, buttons, struck-through prices,
SAL / guarantee images, chat widgets and an axe-core accessibility scan (lexlib.a11y), for
the website checks (lexlib.checks).

If a consent banner is found, each priority page (start, legal, contact, signup, cart,
checkout; at most --consent-pages) is loaded again in a fresh context after clicking
reject-all (reject pass) and in another fresh context after clicking accept-all (accept
pass), and the start page's settings layer is opened once to read its category toggles.
Otherwise those passes are skipped and web_meta.consent.note says why. The accept pass
yields the cookie inventory (lexlib.cookies), pre-filled into legal/profile.yaml
``cookies[]`` (provenance observed:web; the user's entries are never overwritten).

Writes:
  legal/.lexora/signals.web.json   web signals (same shape as signals.code.json) + web_meta
  legal/.lexora/checks.json        website compliance check results (lexlib.checks)
  legal/.lexora/shots/*.png        screenshots
  legal/profile.yaml               cookies[] and consent.manager, when observed

--checks-only writes checks.json and screenshots but leaves signals.web.json (and so
document generation) untouched. --recheck re-evaluates the checks on the saved crawl
(signals.web.json) and the current profile.yaml, e.g. once anaf.py has stored the company,
so CK-13 can compare the site's identification with ANAF.

Browser: Morrow when MORROW_URL and MORROW_API_KEY are set (a throwaway ro-RO profile per
crawl, deleted afterwards unless --keep-profile; MORROW_PROXY optional), else local headless
Chromium (uvx --from 'playwright==1.60.*' playwright install chromium). --browser overrides.
The exit-IP country is recorded; a non-EU/EEA exit adds a warning.
"""

from __future__ import annotations

import argparse
import heapq
import json
import re
import shutil
import sys
import time
from dataclasses import asdict
from datetime import datetime, timezone
from itertools import count
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit, urlunsplit
from urllib.robotparser import RobotFileParser

from lexlib import checks as checks_mod
from lexlib import consent as consent_mod
from lexlib import cookies as cookies_mod
from lexlib import a11y, egress, legal_pages, web_rules
from lexlib import profile as prof
from lexlib.browser import BACKENDS, BrowserSession, BrowserUnavailable, open_browser
from lexlib.morrow import select_backend
from lexlib.paths import OutputDir
from lexlib.signals import Evidence, Signal, write
from lexlib.text import slugify

ROBOTS_AGENT = "Lexora"
MAX_SKIPPED = 200
MAX_EXTERNAL_LINKS = 60
MAX_BACKOFF_S = 10.0

PAGE_JS = r"""() => {
  const txt = el => (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
  const inFooter = el => !!el.closest('footer, [role=contentinfo], #footer, .footer, [class*="footer"], [id*="footer"]');
  const links = Array.from(document.querySelectorAll('a[href]')).map(a => {
    const img = a.querySelector('img');
    return { href: a.href, text: (txt(a) || a.getAttribute('aria-label') || a.title || (img && img.alt) || '').slice(0, 200),
             img_src: img ? img.src : null, in_footer: inFooter(a) };
  });
  const labelOf = el => {
    if (el.labels && el.labels.length) return Array.from(el.labels).map(txt).join(' ');
    const l = el.closest('label'); if (l) return txt(l);
    return el.getAttribute('aria-label') || el.getAttribute('placeholder') || '';
  };
  const forms = Array.from(document.querySelectorAll('form')).map((f, i) => {
    let action = f.getAttribute('action') || '';
    try { action = new URL(action, location.href).href; } catch (e) {}
    const fields = Array.from(f.querySelectorAll('input, select, textarea')).map(e => ({
      tag: e.tagName.toLowerCase(), type: (e.getAttribute('type') || (e.tagName === 'INPUT' ? 'text' : e.tagName)).toLowerCase(),
      name: e.getAttribute('name') || e.id || '', required: !!e.required,
      checked: (e.type === 'checkbox' || e.type === 'radio') ? !!e.checked : null,
      label: labelOf(e).slice(0, 300) }));
    const submits = Array.from(f.querySelectorAll('button, input[type=submit], input[type=image]'))
      .map(b => (txt(b) || b.value || b.getAttribute('aria-label') || '').slice(0, 80)).filter(Boolean);
    // the form's surroundings (CK-16): the smallest ancestor, up to 3 levels, still under 1500 characters
    let near = f;
    for (let k = 0; k < 3 && near.parentElement && near.parentElement !== document.body; k++) {
      if (txt(near.parentElement).length > 1500) break;
      near = near.parentElement;
    }
    const nearLinks = Array.from(near.querySelectorAll('a[href]')).slice(0, 30)
      .map(a => ({ href: a.href, text: (txt(a) || a.getAttribute('aria-label') || '').slice(0, 120) }));
    return { index: i, id: f.id || '', name: f.getAttribute('name') || '', class: f.getAttribute('class') || '',
             action, action_attr: f.hasAttribute('action'), method: (f.getAttribute('method') || 'get').toLowerCase(),
             fields, submit_texts: submits, text: txt(f).slice(0, 500), in_footer: inFooter(f),
             near_links: nearLinks, near_text: txt(near).slice(0, 800) };
  });
  const insecure = location.protocol === 'https:' ? Array.from(document.querySelectorAll(
      'script[src], img[src], iframe[src], audio[src], video[src], source[src], link[rel=stylesheet][href], form[action]'))
    .map(e => e.getAttribute('src') || e.getAttribute('href') || e.getAttribute('action') || '')
    .filter(u => u.startsWith('http://')) : [];
  const h1 = document.querySelector('h1');
  const visible = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const footerEls = Array.from(document.querySelectorAll('footer, [role=contentinfo]'));
  const footerAlt = footerEls.length ? [] : [document.querySelector('#footer, .footer, [class*="footer"], [id*="footer"]')]
    .filter(Boolean);
  const footerText = footerEls.concat(footerAlt).map(txt).join(' | ').slice(0, 3000);
  // buttons and button-like links (add-to-cart, „retrageți-vă din contract aici”, …)
  const buttons = Array.from(document.querySelectorAll(
      'button, [role=button], input[type=submit], input[type=button], a[class*="button" i], a[class*="btn" i], a[class*="cart" i]'))
    .map(b => ({ text: (txt(b) || b.value || b.getAttribute('aria-label') || '').slice(0, 120), tag: b.tagName.toLowerCase(),
                 href: b.tagName === 'A' ? b.href : null, in_footer: inFooter(b) }))
    .filter(b => b.text).slice(0, 150);
  // struck-through / "old" prices (CK-14), with the text around them
  const struck = [];
  const seenStruck = new Set();
  document.querySelectorAll('del, s, strike, [class*="old-price" i], [class*="oldprice" i], [class*="regular-price" i], ' +
      '[class*="price-old" i], [class*="was-price" i], [class*="compare" i], [class*="line-through" i], ' +
      '[style*="line-through"], [class*="price" i]').forEach(el => {
    if (struck.length >= 20 || !visible(el)) return;
    const t = txt(el);
    if (!t || t.length > 40 || !/\d/.test(t)) return;
    const tag = el.tagName.toLowerCase();
    const crossed = ['del', 's', 'strike'].includes(tag) || getComputedStyle(el).textDecorationLine.includes('line-through');
    if (!crossed) return;
    for (const s of seenStruck) if (s.contains(el)) return;
    seenStruck.add(el);
    let ctx = el;
    for (let k = 0; k < 5 && ctx.parentElement && ctx.parentElement !== document.body; k++) {
      ctx = ctx.parentElement;
      if (txt(ctx).length >= 60) break;
    }
    struck.push({ text: t, tag, class: (el.getAttribute('class') || '').slice(0, 80), context: txt(ctx).slice(0, 600) });
  });
  // images that may be the SAL / SOL pictograms or the legal-guarantee notice (CK-10, CK-15)
  const notable = /\bsal\b|\bsol\b|anpc|litigi|odr|garan|guarantee|warrant|conformit/i;
  const images = Array.from(document.querySelectorAll('img')).filter(im =>
      notable.test(`${im.alt || ''} ${im.title || ''} ${im.getAttribute('src') || ''}`)).slice(0, 20).map(im => {
    const a = im.closest('a[href]'); const r = im.getBoundingClientRect();
    return { src: im.src, alt: (im.alt || '').slice(0, 300), title: (im.title || '').slice(0, 200), href: a ? a.href : null,
             in_footer: inFooter(im), w: Math.round(r.width), h: Math.round(r.height) };
  });
  // chat / assistant widgets (CK-21): outermost element whose id, class, title, aria-label or src names one
  const chatToken = /^(chat\w*|\w*chat|bot|chatbot|chatbox|assistant|asistent|intercom|tidio|crisp|tawk|drift|zendesk|zopim|botpress|voiceflow|chatbase|landbot|freshchat|livechat|webchat)$/;
  const chats = [];
  for (const el of document.querySelectorAll('body *')) {
    if (chats.length >= 10) break;
    if (['SCRIPT', 'STYLE', 'LINK', 'META', 'NOSCRIPT', 'TEMPLATE'].includes(el.tagName)) continue;
    const words = `${el.id || ''} ${el.getAttribute('class') || ''} ${el.getAttribute('title') || ''} ` +
                  `${el.getAttribute('aria-label') || ''} ${el.tagName === 'IFRAME' ? el.getAttribute('src') || '' : ''}`;
    const tokens = words.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
    if (!tokens.some(t => chatToken.test(t))) continue;
    if (chats.some(c => c.el.contains(el))) continue;
    const r = el.getBoundingClientRect();
    chats.push({ el, rec: { tag: el.tagName.toLowerCase(), id: el.id || '', class: (el.getAttribute('class') || '').slice(0, 120),
      title: el.getAttribute('title') || '', aria_label: el.getAttribute('aria-label') || '',
      src: el.tagName === 'IFRAME' ? el.src : null, visible: visible(el), w: Math.round(r.width), h: Math.round(r.height),
      text: txt(el).slice(0, 600) } });
  }
  return { title: document.title || '', lang: document.documentElement.getAttribute('lang') || '',
           h1: h1 ? txt(h1).slice(0, 200) : '', links, forms, insecure_refs: insecure.slice(0, 20),
           text: document.body ? txt(document.body).slice(0, 40000) : '', footer_text: footerText,
           buttons, struck_prices: struck, images, chat_widgets: chats.map(c => c.rec) };
}"""

# Text of chat widgets in (cross-origin) iframes; Playwright can read any frame.
FRAME_TEXT_JS = "() => (document.body ? (document.body.innerText || '') : '').replace(/\\s+/g, ' ').trim().slice(0, 600)"
CHAT_FRAME = re.compile(r"chat|bot|assistant|asistent|intercom|tidio|crisp|tawk|drift|zendesk|zopim|botpress|"
                        r"voiceflow|chatbase|landbot|freshchat|livechat", re.I)
TEXT_CAP_LEGAL = 40000  # legal, contact and start pages: whole policies, for CK-09/13/22
TEXT_CAP_OTHER = 8000
# external links kept beyond MAX_EXTERNAL_LINKS: consumer-dispute bodies (CK-10, CK-11)
CONSUMER_LINK = re.compile(r"anpc\.ro|ec\.europa\.eu/(consumers/)?odr|webgate\.ec\.europa\.eu/odr", re.I)

STORAGE_JS = r"""() => {
  const keys = s => { try { return Object.keys(s); } catch (e) { return null; } };
  return { local: keys(window.localStorage), session: keys(window.sessionStorage) };
}"""


def _int(value: str | None, default: int) -> int:
    try:
        return int(value or "")
    except ValueError:
        return default


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def normalize_url(url: str) -> str:
    """Drop the fragment, lowercase scheme/host, default ports and empty path."""
    u = urlsplit(url.strip())
    scheme = (u.scheme or "https").lower()
    host = (u.hostname or "").lower()
    port = u.port
    netloc = host if port is None or (scheme, port) in (("http", 80), ("https", 443)) else f"{host}:{port}"
    return urlunsplit((scheme, netloc, u.path or "/", u.query, ""))


def page_key(url: str) -> str:
    """Identity of a page for de-duplication: scheme and www. don't matter."""
    u = urlsplit(url)
    port = f":{u.port}" if u.port and u.port not in (80, 443) else ""
    return f"{web_rules.site_host(u.hostname)}{port}{u.path or '/'}{'?' + u.query if u.query else ''}"


def origin(url: str) -> str:
    u = urlsplit(url)
    return f"{u.scheme}://{u.netloc}"


def link_legal_types(text: str, url: str, in_footer: bool) -> list[str]:
    """Legal page types of a link. Link text only counts in the footer or on query-less URLs,
    so shop filters like '?livrare=in-stoc' or product names never pass for legal pages."""
    u = urlsplit(url)
    return legal_pages.classify(text if in_footer or not u.query else "", unquote(u.path))


def link_rank(text: str, url: str, in_footer: bool) -> tuple[int, str]:
    path = unquote(urlsplit(url).path)
    types = link_legal_types(text, url, in_footer)
    if types:
        return web_rules.RANK_LEGAL, "legal:" + ",".join(types)
    blob = web_rules.norm(f"{text} {path}")
    best = (web_rules.RANK_FOOTER, "footer") if in_footer else (web_rules.RANK_OTHER, "link")
    for rank, reason, rx in web_rules.PRIORITY:
        if rank < best[0] and rx.search(blob):
            best = (rank, reason)
    return best


class Crawler:
    def __init__(self, session: BrowserSession, start_url: str, max_pages: int, shots_dir: Path,
                 shots_rel: str = ".lexora/shots", goto_timeout_ms: int = 20000, settle_ms: int = 2500,
                 delay_s: float = 0.5, consent_pages: int = 10, accessibility: bool = True):
        self.session = session
        self.start_url = normalize_url(start_url)
        self.site = urlsplit(self.start_url).hostname or ""
        self.max_pages = max_pages
        self.shots_dir = shots_dir
        self.shots_rel = shots_rel
        self.goto_timeout_ms = goto_timeout_ms
        self.settle_ms = settle_ms
        self.delay_s = delay_s
        self.consent_pages = consent_pages
        self.accessibility = accessibility
        self.pages: list[dict[str, Any]] = []
        self.skipped: list[dict[str, Any]] = []
        self.blocked: list[dict[str, Any]] = []
        self.robots: dict[str, dict[str, Any]] = {}
        self._parsers: dict[str, RobotFileParser] = {}
        self._seen: set[str] = set()
        self._queue: list[tuple[int, int, str, str]] = []
        self._order = count()
        self._probe_ctx: Any = None
        self._banner_seen = False

    # A consent banner often renders a moment after `load` (the CMP script loads async). Wait for one on
    # the start page and, once the site has shown one, on every page; a site without a banner pays once.
    BANNER_WAIT_S = 4.0

    def _detect_banner(self, page: Any) -> dict[str, Any] | None:
        wait = self.BANNER_WAIT_S if (self._banner_seen or not self.pages) else 0.0
        deadline = time.monotonic() + wait
        while True:
            det = consent_mod.detect(page)
            if consent_mod.banner_found(det) or time.monotonic() >= deadline:
                break
            time.sleep(0.4)
        self._banner_seen = self._banner_seen or consent_mod.banner_found(det)
        return det

    # --- robots.txt (RFC 9309) ---------------------------------------------------------------
    def _robots_for(self, url: str) -> RobotFileParser:
        o = origin(url)
        if o in self._parsers:
            return self._parsers[o]
        rp = RobotFileParser()
        info: dict[str, Any] = {"url": o + "/robots.txt"}
        try:
            r = self._probe_ctx.request.get(info["url"], timeout=10000, fail_on_status_code=False)
            info["status"] = r.status
            if r.status == 200:
                rp.parse(r.text().splitlines())
                info["policy"] = "parsed"
            elif 400 <= r.status < 500:
                rp.allow_all, info["policy"] = True, "unavailable (4xx): allow all"
            else:
                rp.disallow_all, info["policy"] = True, "unreachable (5xx): disallow all"
        except Exception as e:  # network error: RFC 9309 says assume complete disallow
            rp.disallow_all = True
            info.update(error=str(e).splitlines()[0][:200], policy="unreachable: disallow all")
        self._parsers[o], self.robots[o] = rp, info
        return rp

    def allowed(self, url: str) -> bool:
        return self._robots_for(url).can_fetch(ROBOTS_AGENT, url)

    def _delay_for(self, url: str) -> float:
        crawl_delay = self._robots_for(url).crawl_delay(ROBOTS_AGENT)
        return min(float(crawl_delay), MAX_BACKOFF_S) if crawl_delay else self.delay_s

    # --- queue ----------------------------------------------------------------------------------
    def _skip(self, url: str, reason: str, **extra: Any) -> None:
        if len(self.skipped) < MAX_SKIPPED:
            self.skipped.append({"url": url, "reason": reason, **extra})

    def enqueue(self, url: str, rank: int, reason: str) -> None:
        key = page_key(url)
        if key in self._seen:
            return
        self._seen.add(key)
        if web_rules.UNSAFE_URL.search(url):
            return self._skip(url, "unsafe (cart/logout/state-changing link)")
        if not self.allowed(url):
            return self._skip(url, "disallowed by robots.txt")
        heapq.heappush(self._queue, (rank, next(self._order), url, reason))

    # --- one page ---------------------------------------------------------------------------------
    def _guard(self, route: Any, request: Any) -> None:
        """Read-only browsing: block any non-GET navigation (i.e. a form submission)."""
        if request.is_navigation_request() and request.method not in ("GET", "HEAD"):
            self.blocked.append({"url": request.url, "method": request.method})
            route.abort("blockedbyclient")
        else:
            route.continue_()

    def visit(self, url: str, rank: int, reason: str, retry: bool = True) -> dict[str, Any] | None:
        from playwright.sync_api import Error as PlaywrightError

        ctx = self.session.new_context()
        requests: list[tuple[str, str]] = []
        ctx.on("request", lambda r: requests.append((r.url, r.resource_type)))
        ctx.route("**/*", self._guard)
        page = ctx.new_page()
        page.on("dialog", lambda d: d.dismiss())
        try:
            try:
                resp = page.goto(url, wait_until="load", timeout=self.goto_timeout_ms)
                if resp and resp.status in (429, 503) and retry:
                    ctx.close()
                    time.sleep(min(_int(resp.headers.get("retry-after"), 5), MAX_BACKOFF_S))
                    return self.visit(url, rank, reason, retry=False)
            except PlaywrightError as e:
                self._skip(url, "load failed", error=str(e).splitlines()[0][:200])
                return None
            if resp and resp.status >= 400:
                self._skip(url, f"HTTP {resp.status}")
                return None
            try:
                page.wait_for_load_state("networkidle", timeout=self.settle_ms)
            except PlaywrightError:
                pass
            final = normalize_url(page.url)
            if not web_rules.same_site(urlsplit(final).hostname, self.site):
                self._skip(url, "redirected off-site", final_url=final)
                return None
            ctype = (resp.headers.get("content-type", "") if resp else "")
            if resp and ctype and "html" not in ctype:
                self._skip(url, "not an HTML page", content_type=ctype)
                return None
            if page_key(final) != page_key(url):
                if page_key(final) in {page_key(p["url"]) for p in self.pages}:
                    self._skip(url, "redirect to an already crawled page", final_url=final)
                    return None
                self._seen.add(page_key(final))
            try:
                info = page.evaluate(PAGE_JS)
                storage = page.evaluate(STORAGE_JS)
            except PlaywrightError as e:  # e.g. a script navigated away mid-read
                self._skip(url, "page changed while reading", error=str(e).splitlines()[0][:200])
                return None
            try:
                banner = consent_mod.summarise(self._detect_banner(page))
            except PlaywrightError:
                banner = None
            shot = self._screenshot(page, final)
            info["chat_widgets"] += self._chat_frames(page)
            axe = a11y.scan(page) if self.accessibility else None
            cookies = ctx.cookies()
            visited_at = now_iso()
        finally:
            ctx.close()
        rec = self._record(url, final, resp, rank, reason, info, storage, cookies, requests, shot)
        rec.update(consent=banner, visited_at=visited_at, accessibility=axe)
        return rec

    @staticmethod
    def _chat_frames(page: Any) -> list[dict[str, Any]]:
        """Chat widgets living in iframes (often cross-origin): their visible text, read through Playwright."""
        out = []
        for frame in page.frames[1:]:
            if len(out) >= 5 or not CHAT_FRAME.search(f"{frame.url} {frame.name}"):
                continue
            try:
                text = frame.evaluate(FRAME_TEXT_JS)
            except Exception:
                text = None
            out.append({"tag": "iframe-document", "id": "", "class": "", "title": frame.name or "", "aria_label": "",
                        "src": frame.url[:300], "visible": None, "w": None, "h": None, "text": text})
        return out

    def _screenshot(self, page: Any, url: str) -> str | None:
        name = f"pre-{len(self.pages) + 1:02d}-{slugify(urlsplit(url).path)[:60] or 'home'}.png"
        try:
            page.screenshot(path=str(self.shots_dir / name), full_page=False, timeout=10000)
            return f"{self.shots_rel}/{name}"
        except Exception:
            return None

    def _record(self, url, final, resp, rank, reason, info, storage, cookies, requests, shot) -> dict[str, Any]:
        https = final.startswith("https://")
        third: dict[str, dict[str, Any]] = {}
        first_party_count = 0
        insecure: list[str] = []
        for req_url, rtype in requests:
            u = urlsplit(req_url)
            if u.scheme not in ("http", "https"):
                continue
            if https and u.scheme == "http":
                insecure.append(req_url[:300])
            if web_rules.first_party(u.hostname, self.site):
                first_party_count += 1
                continue
            h = third.setdefault(u.hostname, {"host": u.hostname, "count": 0, "sample_url": req_url[:300],
                                              "resource_types": []})
            h["count"] += 1
            if rtype not in h["resource_types"]:
                h["resource_types"].append(rtype)
        for h in third.values():
            rule = web_rules.lookup_host(h["host"])
            h.update(vendor=rule.vendor if rule else None, category=rule.category if rule else None,
                     signal=rule.key if rule else None, country=rule.country if rule else None)

        forms = []
        for f in info["forms"]:
            kind, personal = web_rules.classify_form(f, final)
            forms.append({**f, "kind": kind, "personal_data": personal})

        legal_links, external = [], []
        seen_legal: set[tuple[str, tuple[str, ...]]] = set()
        for link in info["links"]:
            href = link["href"]
            u = urlsplit(href)
            if u.scheme not in ("http", "https"):
                continue
            if not web_rules.same_site(u.hostname, self.site):
                if len(external) < MAX_EXTERNAL_LINKS:
                    external.append({"href": href[:300], "text": link["text"], "in_footer": link["in_footer"],
                                     "img_src": link["img_src"]})
                continue
            target = normalize_url(href)
            if page_key(target) == page_key(final):
                continue  # "#" links, cookie-settings toggles, self links
            types = link_legal_types(link["text"], target, link["in_footer"])
            if types and (target, tuple(types)) not in seen_legal:
                seen_legal.add((target, tuple(types)))
                legal_links.append({"href": target, "text": link["text"], "types": types,
                                    "in_footer": link["in_footer"]})
            elif types and link["in_footer"]:  # also linked from the footer, after an in-page link (CK-08, CK-23)
                for known in legal_links:
                    if known["href"] == target and known["types"] == types:
                        known["in_footer"] = True
            if not web_rules.NON_HTML_EXT.search(u.path):
                self.enqueue(target, *link_rank(link["text"], target, link["in_footer"]))

        hsts = resp.headers.get("strict-transport-security") if resp else None
        own_types = legal_pages.classify(unquote(urlsplit(final).path), *([info["h1"] or info["title"]]
                                                                       if reason.startswith("legal") else []))
        cap = TEXT_CAP_LEGAL if (own_types or rank < web_rules.RANK_FOOTER or reason == "contact") else TEXT_CAP_OTHER
        consumer_links = [{"href": link["href"][:300], "text": link["text"], "in_footer": link["in_footer"],
                           "img_src": link["img_src"]} for link in info["links"] if CONSUMER_LINK.search(link["href"])]
        return {
            "url": final,
            **({"requested_url": url} if page_key(url) != page_key(final) else {}),
            "status": resp.status if resp else None,
            "title": info["title"][:200],
            "h1": info["h1"],
            "lang": info["lang"],
            "priority": {"rank": rank, "reason": reason},
            "screenshot": shot,
            "headers": {"strict-transport-security": hsts},
            "cookies": [cookie_record(c) for c in cookies],
            "local_storage": storage.get("local") or [],
            "session_storage": storage.get("session") or [],
            "third_party_requests": sorted(third.values(), key=lambda h: h["host"]),
            "first_party_requests": first_party_count,
            "insecure_requests": insecure[:20],
            "insecure_refs": info["insecure_refs"],
            "forms": forms,
            "legal_links": legal_links,
            "external_links": external,
            "footer_link_count": sum(1 for link in info["links"] if link["in_footer"]),
            "consumer_links": consumer_links[:20],
            "text": info["text"][:cap],
            "footer_text": info["footer_text"],
            "buttons": info["buttons"],
            "struck_prices": info["struck_prices"],
            "images": info["images"],
            "chat_widgets": info["chat_widgets"],
        }

    # --- probes -----------------------------------------------------------------------------------
    def _probe(self, url: str, **kw: Any) -> dict[str, Any]:
        rec: dict[str, Any] = {"url": url}
        try:
            r = self._probe_ctx.request.get(url, timeout=10000, fail_on_status_code=False, **kw)
            rec.update(status=r.status, final_url=r.url, content_type=r.headers.get("content-type"),
                       location=r.headers.get("location"))
            if r.status == 200 and kw.get("max_redirects") != 0:
                rec["body"] = r.text()[:16000]
        except Exception as e:
            rec["error"] = str(e).splitlines()[0][:200]
        return rec

    def probes(self, site_url: str) -> dict[str, Any]:
        out = {"security_txt": self._probe(origin(site_url) + "/.well-known/security.txt")}
        if site_url.startswith("https://"):
            out["http_redirect"] = self._probe("http://" + urlsplit(site_url).netloc + "/", max_redirects=0)
        return out

    # --- run --------------------------------------------------------------------------------------
    def run(self) -> dict[str, Any]:
        started = now_iso()
        self.shots_dir.mkdir(parents=True, exist_ok=True)
        self._probe_ctx = self.session.new_context()
        try:
            self.enqueue(self.start_url, -1, "start")
            attempts = 0
            while self._queue and len(self.pages) < self.max_pages and attempts < self.max_pages * 3:
                rank, _, url, reason = heapq.heappop(self._queue)
                if attempts:
                    time.sleep(self._delay_for(url))
                attempts += 1
                rec = self.visit(url, rank, reason)
                if rec:
                    self.pages.append(rec)
            site_url = self.pages[0]["url"] if self.pages else self.start_url
            probes = self.probes(site_url)
        finally:
            self._probe_ctx.close()
        consent = (consent_mod.ConsentPasses(self, cookie_record).run(self.pages, self.consent_pages)
                   if self.pages else {"manager": None, "passes_run": False, "note": "no page could be crawled"})
        return {
            **self.session.meta(),
            "start_url": self.start_url,
            "started_at": started,
            "finished_at": now_iso(),
            "max_pages": self.max_pages,
            "pages_crawled": len(self.pages),
            "pass": "pre-consent",
            "passes": ["pre-consent", *(["reject", "accept"] if consent.get("passes_run") else [])],
            "exit_ip_country": None,
            "consent_manager": (consent.get("manager") or {}).get("id") if consent.get("passes_run") else None,
            "consent": consent,
            "robots": list(self.robots.values()),
            "pages": self.pages,
            "skipped": self.skipped,
            "blocked_submissions": self.blocked,
            "not_queued": [{"url": u, "reason": "max pages reached", "priority": {"rank": r, "reason": why}}
                           for r, _, u, why in sorted(self._queue)][:MAX_SKIPPED],
            "probes": probes,
        }


def cookie_record(c: dict[str, Any]) -> dict[str, Any]:
    expires = c.get("expires", -1)
    return {
        "name": c["name"],
        "domain": c["domain"],
        "path": c["path"],
        "expires": (datetime.fromtimestamp(expires, timezone.utc).isoformat(timespec="seconds")
                    if expires and expires > 0 else "session"),
        "httpOnly": c.get("httpOnly", False),
        "secure": c.get("secure", False),
        "sameSite": c.get("sameSite"),
    }


# --- signals --------------------------------------------------------------------------------------

def build_signals(meta: dict[str, Any]) -> tuple[list[Signal], dict[str, Any]]:
    """Map the crawl record to web signals, plus aggregated web_meta fields."""
    site = urlsplit(meta["start_url"]).hostname
    found: dict[str, Signal] = {}

    def add(key: str, category: str, ev: Evidence) -> None:
        s = found.setdefault(key, Signal(key, category, "web"))
        s.evidence.append(ev)

    # legal pages: visited pages and same-site links
    legal: dict[tuple[str, str], Evidence] = {}
    for p in meta["pages"]:
        texts = [unquote(urlsplit(p["url"]).path)]
        if p["priority"]["reason"].startswith("legal"):
            texts.append(p["h1"] or p["title"])
        for t in legal_pages.classify(*texts):
            legal[(t, page_key(p["url"]))] = Evidence("url", p["url"], {
                "how": "visited", "text": p["h1"] or p["title"], "status": p["status"],
                "screenshot": p["screenshot"], "template": legal_pages.LEGAL_PAGE_TYPES[t].template})
    for p in meta["pages"]:
        for link in p["legal_links"]:
            for t in link["types"]:
                legal.setdefault((t, page_key(link["href"])), Evidence("url", link["href"], {
                    "how": "linked", "text": link["text"], "found_on": p["url"], "in_footer": link["in_footer"],
                    "template": legal_pages.LEGAL_PAGE_TYPES[t].template}))
    for (t, _), ev in sorted(legal.items(), key=lambda kv: kv[0]):
        add(f"legal_page.{t}", "legal_page", ev)

    # forms (one evidence per distinct form, listing every page it appears on)
    forms: dict[tuple, Evidence] = {}
    for p in meta["pages"]:
        for f in p["forms"]:
            if f["kind"] == "search" or not f["personal_data"]:
                continue
            fields = [x for x in f["fields"] if x["type"] not in ("hidden", "submit", "button", "reset", "image")]
            sig_id = (f["kind"], urlsplit(f["action"]).path, tuple(x["name"] for x in fields))
            if sig_id in forms:
                forms[sig_id].detail["pages"].append(p["url"])
                continue
            forms[sig_id] = Evidence("form", p["url"], {
                "kind": f["kind"], "action": f["action"], "method": f["method"],
                "fields": [x["name"] for x in fields],
                "field_types": {x["name"]: x["type"] for x in fields if x["name"]},
                "checkboxes": [{"name": x["name"], "label": x["label"], "checked": x["checked"]}
                               for x in fields if x["type"] in ("checkbox", "radio")],
                "submit_texts": f["submit_texts"], "in_footer": f["in_footer"],
                "screenshot": p["screenshot"], "pages": [p["url"]]})
            add(f"forms.{f['kind']}", "forms", forms[sig_id])

    # third-party hosts
    hosts: dict[str, dict[str, Any]] = {}
    for p in meta["pages"]:
        for h in p["third_party_requests"]:
            agg = hosts.setdefault(h["host"], {k: h[k] for k in ("host", "vendor", "category", "country", "signal",
                                                                 "sample_url")} | {"pages": []})
            agg["pages"].append(p["url"])
    consent = meta.get("consent") or {}
    for h in hosts.values():
        h["passes"] = ["pre-consent"]
    for rec in consent.get("accept_pass") or []:  # loaded only once the visitor accepts
        for h in rec.get("third_party_requests") or []:
            agg = hosts.setdefault(h["host"], {k: h[k] for k in ("host", "vendor", "category", "country", "signal",
                                                                 "sample_url")} | {"pages": [], "passes": []})
            agg.setdefault("accept_pages", []).append(rec["url"])
            if "accept" not in agg["passes"]:
                agg["passes"].append("accept")
    for h in hosts.values():
        if h["signal"]:
            pre = bool(h["pages"])
            add(h["signal"], h["category"], Evidence("request", (h["pages"] or h["accept_pages"])[0], {
                "host": h["host"], "vendor": h["vendor"], "country": h["country"], "sample_url": h["sample_url"],
                "pre_consent": pre, "pages": h["pages"] or h["accept_pages"],
                **({} if pre else {"after": "accept"})}))

    # cookies
    cookies: dict[tuple, dict[str, Any]] = {}
    for p in meta["pages"]:
        for c in p["cookies"]:
            k = (c["name"], c["domain"], c["path"])
            if k in cookies:
                cookies[k]["pages"].append(p["url"])
                continue
            first_party = web_rules.first_party(c["domain"].lstrip("."), site)
            cls, vendor = web_rules.classify_cookie(c["name"], c["domain"], first_party)
            cls = cookies_mod.signal_class(c["name"], c["domain"], site, cls)
            cookies[k] = {**c, "first_party": first_party, "class": cls,
                          "vendor": vendor.vendor if vendor else None, "first_seen_on": p["url"], "pages": [p["url"]]}
            detail = {**c, "class": cls, "first_party": first_party, "vendor": vendor.vendor if vendor else None,
                      "pre_consent": True}
            add(f"cookies.{cls}", "cookies", Evidence("cookie", p["url"], detail))
            if vendor:
                add(vendor.key, vendor.category, Evidence("cookie", p["url"], detail))

    accept_cookies = cookies_mod.aggregate(
        [(r["url"], r.get("observed_at"), r.get("cookies") or []) for r in consent.get("accept_pass") or []
         if (r.get("choice") or {}).get("method")], site)
    for c in accept_cookies:
        if (c["name"], c["domain"], c["path"]) in cookies:
            continue
        first_party = web_rules.first_party(c["domain"].lstrip("."), site)
        cls, vendor = web_rules.classify_cookie(c["name"], c["domain"], first_party)
        cls = cookies_mod.signal_class(c["name"], c["domain"], site, cls)
        detail = {k: c[k] for k in ("name", "domain", "path", "expires", "httpOnly", "secure", "sameSite")}
        detail.update({"class": cls, "first_party": first_party, "vendor": vendor.vendor if vendor else None,
                       "pre_consent": False, "after": "accept"})
        add(f"cookies.{cls}", "cookies", Evidence("cookie", c["first_seen_on"], detail))
        if vendor:
            add(vendor.key, vendor.category, Evidence("cookie", c["first_seen_on"], detail))
    reject_cookies = cookies_mod.aggregate(
        [(r["url"], r.get("observed_at"), r.get("cookies") or []) for r in consent.get("reject_pass") or []
         if (r.get("choice") or {}).get("method")], site)
    visited = {p["url"]: p.get("visited_at") for p in meta["pages"]}
    pre_cookies = []
    for c in cookies.values():
        info = cookies_mod.enrich(c, site, visited.get(c["first_seen_on"]))
        pre_cookies.append({**c, **{k: info.get(k) for k in ("provider", "purpose", "category", "category_source",
                                                             "note", "duration")}})

    storage: dict[str, dict[str, list[str]]] = {"local": {}, "session": {}}
    for p in meta["pages"]:
        for kind in ("local", "session"):
            for key in p[f"{kind}_storage"]:
                storage[kind].setdefault(key, []).append(p["url"])

    aggregates = {
        "pre_consent_cookies": pre_cookies,
        "post_consent_cookies": accept_cookies if consent.get("passes_run") else None,
        "post_reject_cookies": reject_cookies if consent.get("passes_run") else None,
        "cookie_inventory": cookies_mod.inventory(pre_cookies, accept_cookies if consent.get("passes_run") else None),
        "pre_consent_storage": {k: [{"key": key, "pages": v} for key, v in d.items()] for k, d in storage.items()},
        "third_party_hosts": sorted(hosts.values(), key=lambda h: h["host"]),
        "legal_pages": {s.key.split(".", 1)[1]: sorted({e.location for e in s.evidence})
                        for s in found.values() if s.category == "legal_page"},
    }
    return list(found.values()), aggregates


# --- checks ---------------------------------------------------------------------------------------

def run_checks(out: OutputDir, web_meta: dict[str, Any], signals: list[dict[str, Any]]) -> dict[str, Any]:
    """Evaluate CK-01…CK-23 and write legal/.lexora/checks.json. CK-13 compares with the ANAF data
    already in legal/profile.yaml (company.*), when there is any."""
    results = checks_mod.run_all(checks_mod.CheckInput(web_meta, signals, profile=prof.load(out.profile)))
    return checks_mod.write(out.work / "checks.json", results, web_meta["start_url"], web_meta.get("browser"))


def recheck(out: OutputDir) -> dict[str, Any]:
    """Re-run the checks on the last crawl (signals.web.json) without crawling again, e.g. after anaf.py."""
    path = out.signals("web")
    if not path.exists():
        return {"error": f"no saved crawl at {path}: run the crawl first (without --checks-only)"}
    doc = json.loads(path.read_text(encoding="utf-8"))
    checks_doc = run_checks(out, doc["web_meta"], doc["signals"])
    return {"rechecked": str(path), "checks_written_to": str(out.work / "checks.json"),
            "checks": {c["id"]: c["result"] for c in checks_doc["checks"]},
            "check_summaries": {c["id"]: c["summary"] for c in checks_doc["checks"] if c["result"] != "pass"}}


# --- CLI --------------------------------------------------------------------------------------------

def crawl(url: str, out: OutputDir, max_pages: int, browser: str = "chromium",
          checks_only: bool = False, delay_s: float = 0.5, keep_profile: bool = False,
          consent_pages: int = 10, accessibility: bool = True) -> dict[str, Any]:
    shots = out.work / "shots"
    if shots.exists():
        shutil.rmtree(shots)  # screenshots from a previous crawl would be stale evidence
    options = {"keep_profile": keep_profile} if browser == "morrow" else {}
    with open_browser(browser, target=url, **options) as session:
        exit_info = egress.lookup(session)
        meta = Crawler(session, url, max_pages, shots, delay_s=delay_s, consent_pages=consent_pages,
                       accessibility=accessibility).run()
    egress.merge(meta, exit_info)
    signals, aggregates = build_signals(meta)
    web_meta = {**meta, **aggregates}
    checks_doc = run_checks(out, web_meta, [asdict(s) for s in signals])
    summary: dict[str, Any] = {
        "browser": meta["browser"],
        "browser_version": meta.get("browser_version"),
        "pages_crawled": meta["pages_crawled"],
        "pages": [p["url"] for p in meta["pages"]],
        "checks_written_to": str(out.work / "checks.json"),
        "checks": {c["id"]: c["result"] for c in checks_doc["checks"]},
        "check_summaries": {c["id"]: c["summary"] for c in checks_doc["checks"] if c["result"] != "pass"},
        "screenshots": str(shots),
        "exit_ip_country": meta["exit_ip_country"],
        **({"warnings": meta["warnings"]} if meta["warnings"] else {}),
        **({"morrow_profile": meta["morrow_profile"], "morrow_profile_kept": meta["morrow_profile_kept"]}
           if "morrow_profile" in meta else {}),
        "consent_manager": (meta["consent"].get("manager") or {}).get("label") if meta["consent_manager"] else None,
        "consent_passes": {"run": bool(meta["consent"].get("passes_run")),
                           "pages": len(meta["consent"].get("priority_pages") or []),
                           **({"note": meta["consent"]["note"]} if meta["consent"].get("note") else {})},
    }
    if not meta["pages"]:
        summary["error"] = f"could not load {meta['start_url']}: " + "; ".join(
            f"{s['reason']}: {s.get('error', '')}" for s in meta["skipped"][:3])
        return summary
    inv = aggregates["cookie_inventory"]
    summary["cookie_inventory"] = {
        "total": len(inv),
        "by_category": {cat: sorted({c["name"] for c in inv if c["category"] == cat}) for cat in cookies_mod.CATEGORIES},
        "uncategorised": sorted({c["name"] for c in inv if not c["category"]}),
    }
    if not checks_only:
        write(out.signals("web"), signals, target=meta["start_url"], extra={"web_meta": web_meta})
        summary["written_to"] = str(out.signals("web"))
        profile = prof.load(out.profile)
        mgr = meta["consent"].get("manager") or {}
        changed = cookies_mod.merge_into_profile(
            profile, cookies_mod.profile_items(inv), mgr.get("label") if mgr.get("id") in consent_mod.CMP_LABELS
            and mgr.get("id") != "generic" else None)
        if changed:
            prof.save(out.profile, profile)
            summary["profile_updated"] = {"path": str(out.profile), **changed}
    summary["signals"] = {s.key: sorted({e.location for e in s.evidence}) for s in sorted(signals, key=lambda s: s.key)}
    summary["legal_pages"] = aggregates["legal_pages"]
    summary["third_party_hosts"] = [h["host"] for h in aggregates["third_party_hosts"]]
    summary["skipped"] = len(meta["skipped"])
    return summary


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("url", nargs="?", help="site to crawl (not needed with --recheck)")
    ap.add_argument("--max-pages", type=int, default=30)
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--browser", default=None, choices=sorted(BACKENDS),
                    help="browser backend (default: morrow when MORROW_URL and MORROW_API_KEY are set, else chromium)")
    ap.add_argument("--keep-profile", action="store_true",
                    help="Morrow: keep the crawl's profile afterwards (its name is printed) instead of deleting it")
    ap.add_argument("--checks-only", action="store_true",
                    help="write checks.json only; leave signals.web.json and documents untouched")
    ap.add_argument("--delay", type=float, default=0.5,
                    help="seconds between page loads (robots.txt Crawl-delay wins, max 10)")
    ap.add_argument("--consent-pages", type=int, default=10,
                    help="priority pages loaded again in the reject and accept passes (default 10)")
    ap.add_argument("--no-axe", action="store_true", help="skip the axe-core accessibility scan (CK-20 inconclusive)")
    ap.add_argument("--recheck", action="store_true",
                    help="re-run the website checks on the last crawl (legal/.lexora/signals.web.json) without "
                         "crawling, e.g. after anaf.py; the URL is not visited")
    args = ap.parse_args(argv)
    if args.recheck:
        summary = recheck(OutputDir.at(args.out).ensure())
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if "error" in summary else 0
    if not args.url:
        ap.error("the URL to crawl is required (unless --recheck)")
    url = args.url if "://" in args.url else "https://" + args.url
    if urlsplit(url).scheme not in ("http", "https") or not urlsplit(url).hostname:
        print(f"Not a website URL: {args.url}", file=sys.stderr)
        return 1
    if args.max_pages < 1:
        print("--max-pages must be at least 1", file=sys.stderr)
        return 1
    try:
        browser, note = select_backend(args.browser)
    except BrowserUnavailable as e:
        print(str(e), file=sys.stderr)
        return 2
    if note:
        print(note, file=sys.stderr)
    if args.keep_profile and browser != "morrow":
        print("--keep-profile only applies to Morrow; ignored.", file=sys.stderr)
    out = OutputDir.at(args.out).ensure()
    try:
        summary = crawl(url, out, args.max_pages, browser, args.checks_only, max(args.delay, 0.0),
                        keep_profile=args.keep_profile, consent_pages=max(args.consent_pages, 1),
                        **({"accessibility": False} if args.no_axe else {}))
    except BrowserUnavailable as e:
        print(str(e), file=sys.stderr)
        return 2
    if note:
        summary["browser_note"] = note
    for w in summary.get("warnings", []):
        print(f"Warning: {w}", file=sys.stderr)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if "error" in summary else 0


if __name__ == "__main__":
    sys.exit(main())
