"""Consent banners: detection of the consent manager, and the reject / accept passes (issue #7).

The crawl runs three passes (spec, "Website compliance checks"):

- **pre-consent** (crawl.py): every page loaded and left untouched. ``detect(page)`` runs on
  each one and stores what the banner looks like in ``page["consent"]``.
- **reject** and **accept** (``ConsentPasses``): each priority page is loaded again in a
  *fresh* browser context (no cookies, no storage: consent state never leaks between passes
  or pages), the reject-all / accept-all control is clicked, and the page is reloaded so the
  site's behaviour with that choice on record is captured (cookies, storage, requests made
  after the click, a screenshot, and whether consent settings can be reopened).
- a **settings probe**: the start page once more in a fresh context, the settings /
  preferences layer opened (when the banner has one) and its category toggles read, untouched.

Known consent managers are recognised by their DOM and scripts (OneTrust, Cookiebot,
CookieYes, Complianz, Termly); any other banner by its Romanian / English button texts
("Refuz toate", "Respinge", "Accept toate", "Acceptă", "Doar necesare", "Reject all",
"Accept all", …) inside an element that talks about cookies or consent. If no banner is
found the reject / accept passes are skipped and ``web_meta.consent.note`` says why.

The browser is only ever used through ``BrowserSession.new_context()`` (lexlib.browser), so
the passes work on any backend.
"""

from __future__ import annotations

import re
import time
from datetime import datetime, timezone
from typing import Any, Callable
from urllib.parse import unquote, urlsplit

from lexlib import legal_pages, web_rules
from lexlib.text import slugify

# --- patterns (matched against web_rules.norm()-ed text: lowercase, no diacritics) ---------------

PATTERNS: dict[str, str] = {
    # "only necessary" counts as reject-all (EDPB Cookie Banner Taskforce report, point 3)
    "reject": r"^(refuz|refuza|refuzati|refuzi|respinge|respingeti|resping|reject|decline|deny|refuse|disagree)\b|"
              r"\b(doar|numai) (cele )?(strict )?(necesare|esentiale)\b|"
              r"\bonly (the )?(strictly )?(necessary|essential|required)\b|\b(necessary|essential) (cookies )?only\b|"
              r"^continu(a|ati|e) fara (a accepta|acceptare|accept|consimtamant)|^continue without accept|"
              r"^nu (accept|sunt de acord|multumesc)\b|^no thanks\b",
    "save": r"\b(salveaz|salvati|save|confirm|confirma|confirmati)|"
            r"\baccept(a|ati)? (selectia|selectate|selectatele|cele selectate)\b|\baccept selected\b|"
            r"\b(accept|allow) selection\b|\bpermite selectia\b",
    "accept": r"^(accept|accepta|acceptati|accepti|accepto)\b|^(allow|permite|permiteti) (all|toate|tot|cookie)|"
              r"^(sunt de acord|de acord|agree|i agree|am inteles|inteleg|got it|ok|okay|da sunt de acord)\b",
    "all": r"\b(toate|tot|totul|all)\b",
    "settings": r"\b(setari|setarile|preferinte|preferintele|personaliz|configur|gestion|administr|manage|"
                r"settings|preferences|customi[sz]e|options|optiuni|detalii|details)",
    "reopen": r"\b(setari|setarile|preferinte|preferintele|gestion\w*|administr\w*|modific\w*|schimb\w*|"
              r"configur\w*|personaliz\w*)( \w+){0,2} (cookie|cookies|consimtamant\w*|confidentialitat\w*)|"
              r"\b(cookie|cookies|consent|privacy) (settings|preferences|choices)\b|\bmanage (cookie|consent)|"
              r"\bprivacy choices\b|\bretrage\w* (\w+ )?consimtamant|\bchange (your )?consent|\bcookie uri setari",
    "cookie": r"cookie|consimtamant|\bconsent|\bgdpr\b|confidentialitat|\bprivacy\b|\btracking\b|urmarire",
}

NECESSARY_TOGGLE = re.compile(r"necesar|esential|strict|obligatori|necessary|essential|required|tehnic|technical")
NON_ESSENTIAL_TOGGLE = re.compile(
    r"statistic|analiz|analytic|performan|masurare|measurement|marketing|publicit|reclam|advertis|targeting|"
    r"tintire|personaliz|preferint|preference|functional|social|third|terti|video|youtube|comportament")

# Known consent-management platforms: DOM selectors and script URL patterns.
CMPS: list[dict[str, Any]] = [
    {"id": "onetrust", "label": "OneTrust",
     "banner": ["#onetrust-banner-sdk"], "present": ["#onetrust-consent-sdk"],
     "accept": ["#onetrust-accept-btn-handler"], "reject": ["#onetrust-reject-all-handler"],
     "settings": ["#onetrust-pc-btn-handler"],
     "layer": ["#onetrust-pc-sdk"],
     "layer_reject": [".ot-pc-refuse-all-handler"], "layer_save": [".save-preference-btn-handler"],
     "layer_accept": ["#accept-recommended-btn-handler"],
     "reopen": ["#ot-sdk-btn", ".ot-sdk-show-settings", "#ot-sdk-btn-floating", ".ot-floating-button"],
     "scripts": r"cookielaw\.org|onetrust\.com|otSDKStub|otBannerSdk"},
    {"id": "cookiebot", "label": "Cookiebot",
     "banner": ["#CybotCookiebotDialog"], "present": ["#CybotCookiebotDialog", "#CookiebotWidget"],
     "accept": ["#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll", "#CybotCookiebotDialogBodyButtonAccept"],
     "reject": ["#CybotCookiebotDialogBodyButtonDecline"],
     "settings": ["#CybotCookiebotDialogBodyLevelButtonCustomize", "#CybotCookiebotDialogNavDetails"],
     "layer": ["#CybotCookiebotDialog"],
     "layer_reject": ["#CybotCookiebotDialogBodyButtonDecline"],
     "layer_save": ["#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowallSelection",
                    "#CybotCookiebotDialogBodyButtonAcceptSelected"],
     "layer_accept": ["#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"],
     "reopen": ["#CookiebotWidget", "a[href*='Cookiebot.renew']", "[onclick*='Cookiebot.renew']"],
     "scripts": r"consent\.cookiebot\.(com|eu)|cookiebot\.com/uc\.js"},
    {"id": "cookieyes", "label": "CookieYes",
     "banner": [".cky-consent-container", ".cky-consent-bar"], "present": [".cky-consent-container", ".cky-modal"],
     "accept": [".cky-btn-accept"], "reject": [".cky-btn-reject"], "settings": [".cky-btn-customize"],
     "layer": [".cky-preference-center", ".cky-modal"],
     "layer_reject": [".cky-modal .cky-btn-reject", ".cky-preference-center .cky-btn-reject"],
     "layer_save": [".cky-btn-preferences"], "layer_accept": [".cky-modal .cky-btn-accept"],
     "reopen": [".cky-btn-revisit-wrapper", ".cky-btn-revisit"],
     "scripts": r"cdn-cookieyes\.com|cookieyes\.com"},
    {"id": "complianz", "label": "Complianz",
     "banner": [".cmplz-cookiebanner:not(.cmplz-hidden)"], "present": [".cmplz-cookiebanner", "#cmplz-cookiebanner-container"],
     "accept": [".cmplz-cookiebanner .cmplz-accept"], "reject": [".cmplz-cookiebanner .cmplz-deny"],
     "settings": [".cmplz-cookiebanner .cmplz-view-preferences"],
     "layer": [".cmplz-cookiebanner"],
     "layer_reject": [".cmplz-cookiebanner .cmplz-deny"], "layer_save": [".cmplz-cookiebanner .cmplz-save-preferences"],
     "layer_accept": [".cmplz-cookiebanner .cmplz-accept"],
     "reopen": ["#cmplz-manage-consent .cmplz-manage-consent", ".cmplz-manage-consent", ".cmplz-show-banner"],
     "scripts": r"complianz|cmplz"},
    {"id": "termly", "label": "Termly",
     "banner": ["#termly-code-snippet-support [data-tid='banner-container']", "[data-tid='banner-container']",
                "#termly-code-snippet-support"], "present": ["#termly-code-snippet-support"],
     "accept": ["[data-tid='banner-accept']"], "reject": ["[data-tid='banner-decline']"],
     "settings": ["[data-tid='banner-manage-preferences']", "[data-tid='banner-preferences']"],
     "layer": ["[data-tid='preference-modal']", "#termly-code-snippet-support"],
     "layer_reject": ["[data-tid='preference-modal-decline']"], "layer_save": ["[data-tid='preference-modal-save']"],
     "layer_accept": ["[data-tid='preference-modal-accept']"],
     "reopen": [".termly-display-preferences", "a[href*='displayPreferenceModal']",
                "[onclick*='displayPreferenceModal']"],
     "scripts": r"app\.termly\.io"},
]
CMP_LABELS = {c["id"]: c["label"] for c in CMPS} | {"generic": "generic banner"}

# --- in-page detection ------------------------------------------------------------------------------

DETECT_JS = r"""(cfg) => {
  const RX = {}; for (const [k, v] of Object.entries(cfg.patterns)) RX[k] = new RegExp(v);
  const norm = s => (s || '').replace(/([a-z])([A-Z])/g, '$1 $2').normalize('NFKD').replace(/\p{M}/gu, '')
    .toLowerCase().replace(/[\s\-_/.+%?=&#:]+/g, ' ').trim();
  const txt = el => ((el.innerText || el.textContent || '') + '').replace(/\s+/g, ' ').trim();
  const labelOf = el => { const t = txt(el); return t && /\p{L}/u.test(t) ? t :
    (el.getAttribute('aria-label') || el.getAttribute('title') || el.value || t || ''); };  // icon buttons: aria-label
  const qs = (sel, root) => { try { return (root || document).querySelector(sel); } catch (e) { return null; } };
  const qsa = (sel, root) => { try { return Array.from((root || document).querySelectorAll(sel)); } catch (e) { return []; } };
  const shown = el => {
    if (!el || !el.isConnected) return false;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false;
    for (let a = el; a && a.nodeType === 1; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) === 0) return false;
    }
    return true;
  };
  const desc = el => {
    const tag = el.tagName.toLowerCase();
    if (el.id) return tag + '#' + el.id;
    const cls = (el.getAttribute('class') || '').trim().split(/\s+/).filter(c => c && !c.startsWith('data-')).slice(0, 3);
    let s = tag + (cls.length ? '.' + cls.join('.') : '');
    const p = el.parentElement;
    if (p && p !== document.body) s = (p.id ? p.tagName.toLowerCase() + '#' + p.id : p.tagName.toLowerCase()) + ' > ' + s;
    return s;
  };
  const bgOf = el => {
    for (let a = el; a && a.nodeType === 1; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.backgroundImage && s.backgroundImage !== 'none') return { color: s.backgroundColor, image: true };
      const m = (s.backgroundColor || '').match(/[\d.]+/g);
      if (m && (m.length < 4 || parseFloat(m[3]) >= 0.5)) return { color: s.backgroundColor, image: false };
    }
    return { color: 'rgb(255, 255, 255)', image: false };
  };
  const CLICK = 'button, a, [role=button], [role=link], input[type=button], input[type=submit], [onclick], [tabindex]:not([tabindex="-1"])';
  const navLink = el => {
    if (el.tagName !== 'A') return false;
    const href = el.getAttribute('href') || '';
    if (!href || href.startsWith('#') || /^javascript:/i.test(href)) return false;
    try { const u = new URL(el.href); return u.pathname !== location.pathname || u.host !== location.host; } catch (e) { return false; }
  };
  const kindOf = el => {
    const t = norm(labelOf(el)); if (!t || t.length > 60) return null;
    if (RX.reject.test(t)) return 'reject';
    if (RX.save.test(t)) return 'save';
    if (RX.accept.test(t)) return 'accept';
    if (RX.settings.test(t) && !navLink(el)) return 'settings';
    return null;
  };
  const innermost = els => els.filter(el => !els.some(o => o !== el && el.contains(o)));
  const controlsIn = (root, extra) => {
    const out = {};
    const els = innermost(qsa(CLICK, root).filter(shown).filter(el => !extra || !extra.includes(el)));
    for (const el of els) {
      const k = kindOf(el); if (!k) continue;
      if (k === 'accept' && out.accept && !RX.all.test(norm(labelOf(out.accept))) && RX.all.test(norm(labelOf(el)))) out.accept = el;
      if (!out[k]) out[k] = el;
    }
    return out;
  };
  const info = (el, banner) => {
    const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const inView = r.width > 0 && cx >= 0 && cy >= 0 && cx <= innerWidth && cy <= innerHeight;
    const top = inView ? document.elementFromPoint(cx, cy) : null;
    const covered = inView && !(top && (top === el || el.contains(top) || top.contains(el)));
    const bg = bgOf(el); const bb = banner ? bgOf(banner) : { color: null, image: false };
    return { text: labelOf(el).slice(0, 120), selector: desc(el), tag: el.tagName.toLowerCase(),
             rect: { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) },
             in_viewport: inView, covered, font_size: parseFloat(s.fontSize) || null,
             font_weight: parseInt(s.fontWeight, 10) || null, color: s.color, background: bg.color,
             background_image: bg.image, banner_background: bb.color, banner_background_image: bb.image };
  };
  const positioned = el => {
    const s = getComputedStyle(el);
    return s.position === 'fixed' || s.position === 'sticky' || /dialog/.test(el.getAttribute('role') || '') ||
      el.getAttribute('aria-modal') === 'true' || el.tagName === 'DIALOG' ||
      /cookie|consent|gdpr|\bcmp\b|banner/i.test((el.id || '') + ' ' + (el.getAttribute('class') || ''));
  };
  const containerOf = el => {
    let first = null;
    for (let a = el.parentElement; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
      const t = norm(txt(a)); if (t.length > 4000) break;
      if (!RX.cookie.test(t)) continue;
      if (!first) first = a;
      if (positioned(a)) return a;
    }
    return first;
  };
  const toggleLabel = el => {
    let t = '';
    if (el.labels && el.labels.length) t = Array.from(el.labels).map(txt).join(' ');
    if (!t) t = el.getAttribute('aria-label') || '';
    if (!t && el.getAttribute('aria-labelledby')) t = el.getAttribute('aria-labelledby').split(/\s+/).map(id => { const x = document.getElementById(id); return x ? txt(x) : ''; }).join(' ');
    if (!t) { const l = el.closest('label'); if (l) t = txt(l); }
    for (let a = el.parentElement; !t && a && a !== document.body; a = a.parentElement) { const x = txt(a); if (x) t = x.length <= 200 ? x : ''; if (x) break; }
    return (t || el.getAttribute('name') || el.id || '').slice(0, 200);
  };
  const toggles = (root) => {
    const out = [];
    for (const el of qsa('input[type=checkbox], [role=switch], [role=checkbox]', root)) {
      const f = el.closest('form');
      if (f && qsa('input[type=email], input[type=text], input[type=tel], textarea', f).length) continue;
      const rendered = shown(el) || (el.labels && Array.from(el.labels).some(shown)) || shown(el.parentElement);
      if (!rendered) continue;
      const label = toggleLabel(el);
      const context = norm(label + ' ' + (el.closest('section, li, fieldset, div') ? txt(el.closest('section, li, fieldset, div')).slice(0, 300) : ''));
      if (!root && !RX.cookie.test(context) && !cfg.categoryRx.test(context)) continue;
      const checked = el.tagName === 'INPUT' ? !!el.checked : el.getAttribute('aria-checked') === 'true';
      const disabled = !!el.disabled || el.getAttribute('aria-disabled') === 'true';
      el.setAttribute('data-lexora-toggle', String(out.length));
      out.push({ index: out.length, label, name: el.getAttribute('name') || el.id || '', checked, disabled, selector: desc(el) });
    }
    return out;
  };
  cfg.categoryRx = new RegExp(cfg.category);

  for (const el of qsa('[data-lexora-control]')) el.removeAttribute('data-lexora-control');
  const mark = (el, kind) => { if (el) el.setAttribute('data-lexora-control', kind); };

  // --- known CMPs --------------------------------------------------------------------------------
  let cmp = null, how = null, banner = null;
  for (const c of cfg.cmps) {
    const present = c.banner.concat(c.present).map(s => qs(s)).find(Boolean);
    const script = Array.from(document.scripts).find(s => s.src && new RegExp(c.scripts, 'i').test(s.src));
    if (!present && !script) continue;
    cmp = c; how = present ? 'selector ' + c.banner.concat(c.present).find(s => qs(s)) : 'script ' + script.src.slice(0, 200);
    banner = c.banner.map(s => qs(s)).find(el => el && shown(el)) || null;
    break;
  }

  if (cfg.mode === 'layer') {
    const scope = cmp ? (cmp.layer.map(s => qs(s)).find(el => el && shown(el)) || null) : null;
    const pick = (sels) => (sels || []).map(s => qsa(s).find(shown)).find(Boolean) || null;
    const first = qsa('[data-lexora-first]');
    const ctrls = controlsIn(scope || document, first);
    const layer = { reject: (cmp && pick(cmp.layer_reject)) || ctrls.reject || null,
                    save: (cmp && pick(cmp.layer_save)) || ctrls.save || null,
                    accept: (cmp && pick(cmp.layer_accept)) || ctrls.accept || null };
    mark(layer.reject, 'layer-reject'); mark(layer.save, 'layer-save'); mark(layer.accept, 'layer-accept');
    return { mode: 'layer', cmp: cmp ? cmp.id : null, scope: scope ? desc(scope) : null,
             toggles: toggles(scope), controls: Object.fromEntries(Object.entries(layer).map(([k, el]) => [k, el ? info(el, scope) : null])) };
  }

  // --- banner and its first-layer controls ----------------------------------------------------------
  let controls = {};
  if (banner) {
    const pick = (sels) => sels.map(s => qsa(s).find(shown)).find(Boolean) || null;
    const byText = controlsIn(banner);
    controls = { accept: pick(cmp.accept) || byText.accept || null, reject: pick(cmp.reject) || byText.reject || null,
                 settings: pick(cmp.settings) || byText.settings || null };
  } else {
    const cands = innermost(qsa(CLICK).filter(shown)).map(el => [el, kindOf(el)]).filter(([, k]) => k === 'accept' || k === 'reject');
    const groups = new Map();
    for (const [el] of cands) { const c = containerOf(el); if (c) groups.set(c, (groups.get(c) || 0) + 1); }
    let best = null, n = 0;
    for (const [c, k] of groups) if (k > n) { best = c; n = k; }
    if (best) {
      banner = best; how = (how ? how + '; ' : '') + 'button text';
      const byText = controlsIn(banner);
      controls = { accept: byText.accept || null, reject: byText.reject || null, settings: byText.settings || null };
    }
  }
  for (const el of qsa('[data-lexora-first]')) el.removeAttribute('data-lexora-first');
  for (const [k, el] of Object.entries(controls)) if (el) { mark(el, k); el.setAttribute('data-lexora-first', '1'); }

  // a cookie notice we could not read (no recognised buttons)
  let notice = null;
  if (!banner) {
    const el = qsa('body *').find(e => shown(e) && positioned(e) && (() => { const t = norm(txt(e)); return t.length > 20 && t.length < 1500 && RX.cookie.test(t); })());
    if (el) notice = { selector: desc(el), text: txt(el).slice(0, 300) };
  }

  // persistent controls to reopen the consent settings (outside the banner)
  const reopen = [];
  for (const el of innermost(qsa(CLICK).filter(shown))) {
    if (banner && banner.contains(el)) continue;
    const t = norm(labelOf(el));
    if (t && t.length <= 80 && RX.reopen.test(t)) reopen.push({ text: labelOf(el).slice(0, 120), selector: desc(el), how: 'text' });
  }
  for (const c of cfg.cmps) for (const s of c.reopen) for (const el of qsa(s)) {
    if (shown(el) && !(banner && banner.contains(el)) && !reopen.some(r => r.selector === desc(el)))
      reopen.push({ text: labelOf(el).slice(0, 120), selector: desc(el), how: 'cmp:' + c.id });
  }

  const links = banner ? qsa('a[href]', banner).filter(a => !a.hasAttribute('data-lexora-control')).map(a => ({ href: a.href, text: labelOf(a).slice(0, 200) })) : [];
  return {
    mode: 'first', cmp: cmp ? cmp.id : (banner ? 'generic' : null), how,
    banner: banner ? { visible: true, selector: desc(banner), text: txt(banner).slice(0, 500) } : null,
    controls: Object.fromEntries(Object.entries(controls).map(([k, el]) => [k, el ? info(el, banner) : null])),
    first_layer_toggles: banner ? toggles(banner) : [],
    links, notice, reopen: reopen.slice(0, 20),
    viewport: { width: innerWidth, height: innerHeight },
  };
}"""


def _cfg(mode: str) -> dict[str, Any]:
    return {"mode": mode, "patterns": PATTERNS, "cmps": CMPS,
            "category": NECESSARY_TOGGLE.pattern + "|" + NON_ESSENTIAL_TOGGLE.pattern}


def detect(page: Any, mode: str = "first") -> dict[str, Any]:
    """Run the in-page detector. ``mode="first"``: banner, first-layer controls, links, reopen
    controls. ``mode="layer"``: the settings layer's toggles and its reject / save / accept."""
    out = page.evaluate(DETECT_JS, _cfg(mode))
    if mode == "first":
        for link in out.get("links", []):
            u = urlsplit(link["href"])
            link["types"] = legal_pages.classify(link["text"], unquote(u.path)) if u.scheme in ("http", "https") else []
        for t in out.get("first_layer_toggles", []):
            t["category"] = toggle_category(t["label"])
    else:
        for t in out.get("toggles", []):
            t["category"] = toggle_category(t["label"])
    return out


def toggle_category(label: str) -> str | None:
    """'necessary' | 'non_essential' | None (unrecognised) for a consent-category toggle."""
    t = web_rules.norm(label)
    if NECESSARY_TOGGLE.search(t):
        return "necessary"
    if NON_ESSENTIAL_TOGGLE.search(t):
        return "non_essential"
    return None


def banner_found(det: dict[str, Any] | None) -> bool:
    """A banner we can act on: a visible banner with an accept or reject control."""
    return bool(det and det.get("banner") and ((det.get("controls") or {}).get("accept")
                                               or (det.get("controls") or {}).get("reject")))


def summarise(det: dict[str, Any] | None) -> dict[str, Any] | None:
    """Compact form for page records: what was found, not the measurements."""
    if det is None:
        return None
    controls = det.get("controls") or {}
    return {
        "cmp": det.get("cmp"), "how": det.get("how"),
        "banner": det.get("banner"),
        "controls": {k: ({"text": v["text"], "selector": v["selector"]} if v else None) for k, v in controls.items()},
        "links": det.get("links", []), "notice": det.get("notice"), "reopen": det.get("reopen", []),
    }


# --- the passes -----------------------------------------------------------------------------------

def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _err(e: Exception) -> str:
    return (str(e).splitlines() or [type(e).__name__])[0][:200]


def third_party_hosts(requests: list[tuple[str, str]], site: str) -> list[dict[str, Any]]:
    """Aggregate (url, resource_type) requests by third-party host, with the vendor mapping."""
    third: dict[str, dict[str, Any]] = {}
    for req_url, rtype in requests:
        u = urlsplit(req_url)
        if u.scheme not in ("http", "https") or web_rules.first_party(u.hostname, site):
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
    return sorted(third.values(), key=lambda h: h["host"])


STORAGE_JS = r"""() => {
  const keys = s => { try { return Object.keys(s); } catch (e) { return null; } };
  return { local: keys(window.localStorage), session: keys(window.sessionStorage) };
}"""

# crawl ranks that get the reject / accept passes: start page, legal pages, footer links, contact, signup,
# cart, checkout (web_rules.PRIORITY); ordinary links (RANK_OTHER) only get the pre-consent pass
PRIORITY_RANKS = {-1, web_rules.RANK_LEGAL, web_rules.RANK_FOOTER, *(rank for rank, _, _ in web_rules.PRIORITY)}


class ConsentPasses:
    """Runs the reject pass, the accept pass and the settings probe for a crawl.

    ``crawler`` provides ``session`` (lexlib.browser.BrowserSession), ``site``, ``shots_dir``,
    ``shots_rel``, ``goto_timeout_ms``, ``settle_ms``, ``_guard`` (read-only route handler)
    and ``_delay_for(url)``; ``cookie_record`` turns a Playwright cookie into the crawl's record.
    """

    BANNER_WAIT_S = 4.0
    RETRY_CLICK_S = 1.0

    def __init__(self, crawler: Any, cookie_record: Callable[[dict[str, Any]], dict[str, Any]]):
        self.c = crawler
        self.cookie_record = cookie_record

    # --- helpers ---------------------------------------------------------------------------------
    def _settle(self, page: Any) -> None:
        from playwright.sync_api import Error as PlaywrightError
        try:
            page.wait_for_load_state("load", timeout=self.c.goto_timeout_ms)
            page.wait_for_load_state("networkidle", timeout=self.c.settle_ms)
        except PlaywrightError:
            pass

    def _detect(self, page: Any, mode: str = "first", wait_s: float = 0.0) -> dict[str, Any] | None:
        """Detect, polling up to ``wait_s`` for a banner that renders late (CMP scripts load async)."""
        from playwright.sync_api import Error as PlaywrightError
        deadline = time.monotonic() + wait_s
        det = None
        while True:
            try:
                det = detect(page, mode)
            except PlaywrightError:  # navigation in progress (a CMP reloading the page)
                self._settle(page)
                det = None
            if (mode == "first" and banner_found(det)) or mode != "first" or time.monotonic() >= deadline:
                return det
            time.sleep(0.4)

    def _click(self, page: Any, mark: str) -> str | None:
        from playwright.sync_api import Error as PlaywrightError
        loc = page.locator(f'[data-lexora-control="{mark}"]').first
        try:
            loc.click(timeout=5000)
            return None
        except PlaywrightError:
            try:
                loc.click(timeout=3000, force=True)  # an overlay intercepting pointer events
                return None
            except PlaywrightError as e:
                return _err(e)

    def _shot(self, page: Any, name: str) -> str | None:
        try:
            page.screenshot(path=str(self.c.shots_dir / name), full_page=False, timeout=10000)
            return f"{self.c.shots_rel}/{name}"
        except Exception:
            return None

    def _open(self, url: str) -> tuple[Any, Any, list[tuple[str, str, str]], dict[str, str]]:
        ctx = self.c.session.new_context()  # fresh: no cookies, no storage, no consent state
        requests: list[tuple[str, str, str]] = []
        phase = {"now": "before"}
        ctx.on("request", lambda r: requests.append((r.url, r.resource_type, phase["now"])))
        ctx.route("**/*", self.c._guard)
        try:
            page = ctx.new_page()
            page.on("dialog", lambda d: d.dismiss())
            page.goto(url, wait_until="load", timeout=self.c.goto_timeout_ms)
        except Exception:
            ctx.close()
            raise
        self._settle(page)
        return ctx, page, requests, phase

    def _open_settings(self, page: Any) -> tuple[dict[str, Any] | None, str | None]:
        """Click the first layer's settings control and read the settings layer."""
        err = self._click(page, "settings")
        if err:
            return None, err
        self._settle(page)
        time.sleep(0.3)  # layer animations
        return self._detect(page, "layer"), None

    # --- one page, one pass --------------------------------------------------------------------
    def choice_pass(self, kind: str, url: str, index: int) -> dict[str, Any]:
        """Load ``url`` fresh, click reject-all / accept-all, reload, and record the result."""
        from playwright.sync_api import Error as PlaywrightError

        slug = slugify(urlsplit(url).path)[:50] or "home"
        rec: dict[str, Any] = {"url": url, "pass": kind}
        try:
            ctx, page, requests, phase = self._open(url)
        except PlaywrightError as e:
            return {**rec, "error": f"load failed: {_err(e)}"}
        try:
            det = self._detect(page, wait_s=self.BANNER_WAIT_S)
            rec["banner_before"] = banner_found(det)
            rec["first_layer"] = det
            if kind == "reject":
                rec["screenshot_banner"] = self._shot(page, f"{kind}-{index:02d}-{slug}-banner.png")
            choice = self._choose(page, kind, det)
            rec["choice"] = choice
            if choice.get("method"):
                phase["now"] = "after"
                self._settle(page)
                after = self._detect(page)
                if (choice["method"] == "first_layer" and banner_found(after)
                        and ((after or {}).get("controls") or {}).get(kind)):
                    # banners injected by script can be clickable before their handlers are bound: a click that
                    # changed nothing is tried once more, as a visitor would
                    time.sleep(self.RETRY_CLICK_S)
                    if not self._click(page, kind):
                        choice["retried"] = True
                        self._settle(page)
                        after = self._detect(page)
                rec["banner_after_click"] = bool(after and after.get("banner"))
                try:
                    page.reload(wait_until="load", timeout=self.c.goto_timeout_ms)
                except PlaywrightError as e:
                    rec["reload_error"] = _err(e)
                self._settle(page)
                reloaded = self._detect(page)
                rec["banner_after_reload"] = bool(reloaded and reloaded.get("banner"))
                rec["reopen"] = (reloaded or {}).get("reopen", [])
            try:
                storage = page.evaluate(STORAGE_JS)
            except PlaywrightError:
                storage = {}
            rec["observed_at"] = _now()
            rec["screenshot"] = self._shot(page, f"{kind}-{index:02d}-{slug}.png")
            rec["cookies"] = [self.cookie_record(c) for c in ctx.cookies()]
            rec["local_storage"] = storage.get("local") or []
            rec["session_storage"] = storage.get("session") or []
            rec["third_party_requests"] = third_party_hosts(
                [(u, t) for u, t, ph in requests if ph == "after"], self.c.site)
        except Exception as e:  # a page that misbehaves must not sink the crawl
            rec["error"] = _err(e)
        finally:
            ctx.close()
        return rec

    def _choose(self, page: Any, kind: str, det: dict[str, Any] | None) -> dict[str, Any]:
        """Click reject-all / accept-all: on the first layer if it is there, else via the settings layer."""
        controls = (det or {}).get("controls") or {}
        if controls.get(kind):
            err = self._click(page, kind)
            return {"method": None if err else "first_layer", "control": _brief(controls[kind]),
                    **({"error": err} if err else {})}
        if not controls.get("settings"):
            return {"method": None, "note": f"no {kind}-all control on the first layer and no settings control"}
        layer, err = self._open_settings(page)
        if err or not layer:
            return {"method": None, "note": "could not open the settings layer", **({"error": err} if err else {})}
        lc = layer.get("controls") or {}
        if lc.get(kind):
            err = self._click(page, f"layer-{kind}")
            return {"method": None if err else "settings_layer", "control": _brief(lc[kind]),
                    "via": _brief(controls["settings"]), **({"error": err} if err else {})}
        if lc.get("save"):
            # untick (reject) or tick (accept) every optional category, then save
            want = kind == "accept"
            for t in layer.get("toggles", []):
                if t["disabled"] or t["category"] == "necessary" or t["checked"] == want:
                    continue
                try:
                    page.locator(f'[data-lexora-toggle="{t["index"]}"]').first.click(timeout=3000, force=True)
                except Exception:
                    pass
            err = self._click(page, "layer-save")
            return {"method": None if err else "settings_layer_save", "control": _brief(lc["save"]),
                    "via": _brief(controls["settings"]), **({"error": err} if err else {})}
        return {"method": None, "note": f"no {kind}-all or save control in the settings layer"}

    def settings_probe(self, url: str) -> dict[str, Any]:
        """Open the settings layer on a fresh load and read its category toggles (untouched)."""
        from playwright.sync_api import Error as PlaywrightError

        rec: dict[str, Any] = {"url": url}
        try:
            ctx, page, _, _ = self._open(url)
        except PlaywrightError as e:
            return {**rec, "error": f"load failed: {_err(e)}"}
        try:
            det = self._detect(page, wait_s=self.BANNER_WAIT_S)
            rec["first_layer_toggles"] = (det or {}).get("first_layer_toggles", [])
            settings = ((det or {}).get("controls") or {}).get("settings")
            rec["settings_control"] = _brief(settings) if settings else None
            if settings:
                layer, err = self._open_settings(page)
                rec["opened"] = bool(layer) and not err
                if err:
                    rec["error"] = err
                if layer:
                    rec["toggles"] = layer.get("toggles", [])
                    rec["layer_controls"] = {k: _brief(v) if v else None for k, v in (layer.get("controls") or {}).items()}
                    rec["scope"] = layer.get("scope")
                rec["screenshot"] = self._shot(page, "settings-layer.png")
            else:
                rec["opened"] = False
        except Exception as e:
            rec["error"] = _err(e)
        finally:
            ctx.close()
        return rec

    # --- all of it -------------------------------------------------------------------------------
    def run(self, pages: list[dict[str, Any]], max_pages: int) -> dict[str, Any]:
        """Decide whether a banner exists, then run the passes on the priority pages."""
        dets = [(p, p.get("consent")) for p in pages]
        with_banner = [(p, d) for p, d in dets if banner_found(d)]
        known = next(((p, d) for p, d in dets if d and d.get("cmp") not in (None, "generic")), None)
        out: dict[str, Any] = {"manager": None, "passes_run": False, "note": None, "priority_pages": [],
                               "reject_pass": [], "accept_pass": [], "settings_layer": None}
        if not with_banner:
            notice = next(((p, d["notice"]) for p, d in dets if d and d.get("notice")), None)
            if known:
                out["manager"] = {"id": known[1]["cmp"], "label": CMP_LABELS[known[1]["cmp"]], "how": known[1]["how"],
                                  "found_on": known[0]["url"]}
            out["note"] = (
                f"no consent banner with a recognisable accept / reject control was found on the {len(pages)} "
                "crawled page(s) (looked for OneTrust, Cookiebot, CookieYes, Complianz, Termly and Romanian / English "
                "button texts such as „Refuz toate”, „Accept toate”, „Doar necesare”); the reject and accept passes "
                "were skipped" + (f". A cookie notice without recognised buttons is shown on {notice[0]['url']}: "
                                  f"„{notice[1]['text'][:120]}”" if notice else "")
                + (f". {CMP_LABELS[known[1]['cmp']]} is loaded but showed no banner" if known else ""))
            return out
        first_p, first_d = with_banner[0]
        mgr = known or (first_p, first_d)
        out["manager"] = {"id": mgr[1]["cmp"], "label": CMP_LABELS[mgr[1]["cmp"]], "how": mgr[1]["how"],
                          "found_on": mgr[0]["url"]}
        priority = [p["url"] for p in pages if p["priority"]["rank"] in PRIORITY_RANKS][:max_pages]
        if pages[0]["url"] not in priority:
            priority = [pages[0]["url"], *priority][:max_pages]
        out["priority_pages"] = priority
        out["passes_run"] = True
        first = True
        for kind in ("reject", "accept"):
            for i, url in enumerate(priority, 1):
                if not first:
                    time.sleep(self.c._delay_for(url))
                first = False
                out[f"{kind}_pass"].append(self.choice_pass(kind, url, i))
        time.sleep(self.c._delay_for(priority[0]))
        out["settings_layer"] = self.settings_probe(priority[0])
        return out


def _brief(ctrl: dict[str, Any] | None) -> dict[str, Any] | None:
    return {"text": ctrl["text"], "selector": ctrl["selector"]} if ctrl else None
