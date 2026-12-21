"""CK-01 … CK-08: cookies, trackers and the consent banner (issue #7).

Inputs (all in ``web_meta``, written by crawl.py):

- ``pages[*]``: the pre-consent pass — ``cookies``, ``local_storage`` / ``session_storage``,
  ``third_party_requests``, ``legal_links``, ``screenshot`` and ``consent`` (the banner as
  detected on that page: cmp, banner, first-layer controls, banner links, reopen controls).
- ``pre_consent_cookies``: distinct pre-consent cookies with ``category`` (lexlib.cookies).
- ``consent``: ``manager``, ``passes_run``, ``note``, ``reject_pass`` / ``accept_pass`` (one record
  per priority page: first-layer measurements, the click, cookies / storage / requests after it)
  and ``settings_layer`` (toggles of the settings layer, read untouched).

Heuristics answer ``inconclusive`` when unsure; a guessed ``pass`` is never returned.
"""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import urlsplit

from lexlib import cookies as ck
from lexlib.checks import CheckInput, CheckResult, check, result
from lexlib.signals import Evidence

TRACKING = {"analytics", "advertising"}
TAG_MANAGERS = {"analytics.google_tag_manager"}
MAX_EV = 20


# --- shared helpers ---------------------------------------------------------------------------------

def _consent(inp: CheckInput) -> dict[str, Any]:
    return inp.meta.get("consent") or {}


def _banner(inp: CheckInput) -> bool:
    return bool(_consent(inp).get("passes_run"))


def _site(inp: CheckInput) -> str:
    return urlsplit(inp.meta.get("start_url") or (inp.pages[0]["url"] if inp.pages else "")).hostname or ""


def _cookie_ev(c: dict[str, Any], where: str, **extra: Any) -> Evidence:
    return Evidence("cookie", where, {k: c.get(k) for k in ("name", "domain", "category", "provider", "expires",
                                                           "category_source") if k in c} | extra)


def _pre_cookies(inp: CheckInput) -> list[dict[str, Any]]:
    """Pre-consent cookies with a category (aggregate if present, else from the pages)."""
    agg = inp.meta.get("pre_consent_cookies")
    if agg is not None:
        return [c if "category" in c else {**c, **ck.describe(c["name"], c["domain"], _site(inp))} for c in agg]
    return ck.aggregate([(p["url"], p.get("visited_at"), p.get("cookies") or []) for p in inp.pages], _site(inp))


def _pre_storage(inp: CheckInput) -> list[dict[str, Any]]:
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for p in inp.pages:
        for kind in ("local", "session"):
            for key in p.get(f"{kind}_storage") or []:
                out.setdefault((kind, key), {"key": key, "storage": kind, "first_seen_on": p["url"],
                                             **ck.describe(key, "", _site(inp))})
    return list(out.values())


def _pre_trackers(inp: CheckInput) -> list[tuple[dict[str, Any], dict[str, Any]]]:
    return [(p, h) for p in inp.pages for h in p.get("third_party_requests") or [] if h.get("category") in TRACKING]


def _non_essential_pre(inp: CheckInput) -> tuple[list[dict[str, Any]], list[tuple[dict, dict]]]:
    cookies = [c for c in _pre_cookies(inp) if c.get("category") in ck.NON_ESSENTIAL]
    return cookies, _pre_trackers(inp)


def _no_banner(inp: CheckInput, cid: str, what: str) -> CheckResult:
    """Shared answer when the reject / accept passes could not run."""
    cookies, trackers = _non_essential_pre(inp)
    note = _consent(inp).get("note") or "no consent banner detected"
    if not inp.pages:
        return result(cid, "inconclusive", "no page could be crawled")
    if cookies or trackers:
        return result(cid, "inconclusive", f"{what} could not be tested: no consent banner detected, the reject and "
                                           "accept passes were skipped (see CK-03)",
                      [Evidence("url", inp.pages[0]["url"], {"consent_manager": None, "note": note})])
    return result(cid, "not_applicable", f"no consent banner and no non-essential cookies or trackers before "
                                         f"consent, so {what} does not apply",
                  [Evidence("url", inp.pages[0]["url"], {"consent_manager": None, "note": note})])


def _shot(where: str, path: str | None, what: str) -> list[Evidence]:
    return [Evidence("screenshot", where, {"path": path, "shows": what})] if path else []


# --- colour maths for CK-04 ---------------------------------------------------------------------------

def parse_color(value: str | None) -> tuple[float, float, float, float] | None:
    """'rgb(1, 2, 3)' / 'rgba(1, 2, 3, 0.5)' / 'rgb(1 2 3 / 50%)' -> (r, g, b, a); None if unknown."""
    if not value:
        return None
    m = re.match(r"rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:\s*[,/]\s*([\d.]+)(%?))?\s*\)", value.strip())
    if not m:
        return None
    a = 1.0 if m.group(4) is None else float(m.group(4)) / (100 if m.group(5) else 1)
    return float(m.group(1)), float(m.group(2)), float(m.group(3)), a


def _luminance(rgb: tuple[float, float, float]) -> float:
    def ch(v: float) -> float:
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg: str | None, bg: str | None) -> float | None:
    """WCAG contrast ratio between two CSS colours (foreground alpha blended over the background)."""
    f, b = parse_color(fg), parse_color(bg)
    if not f or not b:
        return None
    fr = tuple(f[i] * f[3] + b[i] * (1 - f[3]) for i in range(3))
    l1, l2 = sorted((_luminance(fr), _luminance(b[:3])), reverse=True)
    return round((l1 + 0.05) / (l2 + 0.05), 2)


def prominence(accept: dict[str, Any] | None, reject: dict[str, Any] | None) -> tuple[str, list[str], dict[str, Any]]:
    """Compare reject-all with accept-all on the first layer: (pass|fail|inconclusive, reasons, metrics)."""
    if not reject:
        return "fail", ["no reject-all control on the banner's first layer"], {}
    if not reject.get("in_viewport") or reject.get("covered"):
        why = "covered by another element" if reject.get("in_viewport") else "outside the visible screen"
        return "fail", [f"reject-all control is {why} when the banner opens"], {}
    if not accept:
        return "inconclusive", ["accept-all control not identified, nothing to compare with"], {}
    ra, rr = accept["rect"], reject["rect"]
    area = (rr["w"] * rr["h"]) / max(ra["w"] * ra["h"], 1)
    font = reject["font_size"] / accept["font_size"] if reject.get("font_size") and accept.get("font_size") else None
    weight_gap = (accept.get("font_weight") or 400) - (reject.get("font_weight") or 400)
    c_acc, c_rej = contrast(accept.get("color"), accept.get("background")), contrast(reject.get("color"), reject.get("background"))
    f_acc = contrast(accept.get("background"), accept.get("banner_background"))
    f_rej = contrast(reject.get("background"), reject.get("banner_background"))
    m = {"area_ratio": round(area, 2), "font_size_ratio": round(font, 2) if font else None,
         "text_contrast_accept": c_acc, "text_contrast_reject": c_rej,
         "fill_contrast_accept": f_acc, "fill_contrast_reject": f_rej,
         "font_weight_accept": accept.get("font_weight"), "font_weight_reject": reject.get("font_weight")}
    fails, doubts = [], []
    if area < 0.5:
        fails.append(f"reject-all is much smaller than accept-all (area ratio {area:.2f})")
    elif area < 0.8:
        doubts.append(f"reject-all is smaller than accept-all (area ratio {area:.2f})")
    if font is None:
        doubts.append("font size not measured")
    elif font < 0.75:
        fails.append(f"reject-all text is much smaller (font-size ratio {font:.2f})")
    elif font < 0.9:
        doubts.append(f"reject-all text is smaller (font-size ratio {font:.2f})")
    if c_rej is None or c_acc is None or reject.get("background_image") or accept.get("background_image"):
        doubts.append("text contrast not measurable (background image or unknown colour)")
    elif c_rej < 3 <= c_acc:
        fails.append(f"reject-all text has low contrast ({c_rej}:1, accept-all {c_acc}:1)")
    elif c_rej < 4.5 and c_rej < c_acc:  # equally low on both buttons is a WCAG matter (CK-20), not prominence
        doubts.append(f"reject-all text contrast {c_rej}:1 is below 4.5:1 (accept-all {c_acc}:1)")
    if f_acc is not None and f_rej is not None and f_acc >= 1.5 and f_rej < 1.15:
        doubts.append("accept-all is a highlighted button, reject-all is not (EDPB: assessed case by case)")
    if weight_gap >= 300:
        doubts.append("accept-all text is much bolder")
    if fails:
        return "fail", fails + doubts, m
    if doubts:
        return "inconclusive", doubts, m
    return "pass", [], m


# --- the checks ---------------------------------------------------------------------------------------

@check("CK-01")
def no_cookies_before_consent(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-01", "inconclusive", "no page could be crawled")
    cookies = _pre_cookies(inp)
    storage = _pre_storage(inp)
    bad = [c for c in cookies if c.get("category") in ck.NON_ESSENTIAL]
    bad_storage = [s for s in storage if s.get("category") in ck.NON_ESSENTIAL]
    unknown = [c for c in cookies if not c.get("category")]
    unknown_storage = [s for s in storage if not s.get("category")]
    shot = _shot(inp.pages[0]["url"], inp.pages[0].get("screenshot"), "page before any consent choice")
    if bad or bad_storage:
        ev = [_cookie_ev(c, c.get("first_seen_on") or inp.pages[0]["url"], pre_consent=True) for c in bad]
        ev += [Evidence("html", s["first_seen_on"], {"storage": s["storage"], "key": s["key"],
                                                    "category": s["category"], "provider": s["provider"]})
               for s in bad_storage]
        names = ", ".join(sorted({f"{c['name']} ({c['category']})" for c in bad} |
                                 {f"{s['key']} ({s['category']}, {s['storage']}Storage)" for s in bad_storage}))
        return result("CK-01", "fail", f"non-essential cookies/storage set before consent: {names}",
                      (ev + shot)[:MAX_EV])
    if unknown or unknown_storage:
        ev = [_cookie_ev(c, c.get("first_seen_on") or inp.pages[0]["url"], pre_consent=True) for c in unknown]
        ev += [Evidence("html", s["first_seen_on"], {"storage": s["storage"], "key": s["key"], "category": None})
               for s in unknown_storage]
        names = ", ".join(sorted({c["name"] for c in unknown} | {s["key"] for s in unknown_storage}))
        return result("CK-01", "inconclusive", f"unclassified cookies/storage before consent ({names}): check whether "
                                               "they are strictly necessary", ev[:MAX_EV])
    necessary = sorted({c["name"] for c in cookies})
    return result("CK-01", "pass", "only strictly necessary cookies before consent"
                  + (f" ({', '.join(necessary)})" if necessary else " (none at all)"),
                  ([_cookie_ev(c, c.get("first_seen_on") or inp.pages[0]["url"]) for c in cookies] + shot)[:MAX_EV])


@check("CK-02")
def no_trackers_before_consent(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-02", "inconclusive", "no page could be crawled")
    hits = _pre_trackers(inp)
    by_host: dict[str, tuple[dict, list[str]]] = {}
    for p, h in hits:
        by_host.setdefault(h["host"], (h, []))[1].append(p["url"])
    ev = [Evidence("request", pages[0], {"host": h["host"], "vendor": h.get("vendor"), "category": h.get("category"),
                                         "sample_url": h.get("sample_url"), "pre_consent": True,
                                         "pages": len(pages)}) for h, pages in by_host.values()]
    real = [h for h, _ in by_host.values() if h.get("signal") not in TAG_MANAGERS]
    if real:
        names = ", ".join(sorted({h.get("vendor") or h["host"] for h in real}))
        return result("CK-02", "fail", f"tracking/advertising requests before consent: {names}", ev[:MAX_EV])
    if by_host:
        return result("CK-02", "inconclusive", "a tag manager loads before consent; it may only fire tags after "
                                               "consent (check its consent mode settings)", ev[:MAX_EV])
    third = sorted({h["host"] for p in inp.pages for h in p.get("third_party_requests") or []})
    return result("CK-02", "pass", f"no requests to known tracking/advertising hosts before consent on "
                                   f"{len(inp.pages)} pages" + (f" (other third parties: {', '.join(third[:8])})"
                                                                if third else ""),
                  [Evidence("url", inp.pages[0]["url"], {"third_party_hosts": third[:20]})])


@check("CK-03")
def banner_present(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-03", "inconclusive", "no page could be crawled")
    c = _consent(inp)
    mgr = c.get("manager")
    home = inp.pages[0]
    if _banner(inp):
        found = next((p for p in inp.pages if (p.get("consent") or {}).get("banner")), home)
        b = (found.get("consent") or {}).get("banner") or {}
        return result("CK-03", "pass", f"consent banner shown before consent ({mgr['label']})",
                      [Evidence("html", found["url"], {"consent_manager": mgr["id"], "how": mgr.get("how"),
                                                      "selector": b.get("selector"), "text": (b.get("text") or "")[:300]})]
                      + _shot(found["url"], found.get("screenshot"), "consent banner"))
    cookies, trackers = _non_essential_pre(inp)
    note = c.get("note") or "no consent banner detected"
    notice = next(((p, p["consent"]["notice"]) for p in inp.pages if (p.get("consent") or {}).get("notice")), None)
    ev = [_cookie_ev(x, x.get("first_seen_on") or home["url"], pre_consent=True) for x in cookies[:8]]
    ev += [Evidence("request", p["url"], {"host": h["host"], "vendor": h.get("vendor"), "category": h.get("category")})
           for p, h in trackers[:8]]
    if not cookies and not trackers:
        return result("CK-03", "not_applicable", "no consent banner, and no non-essential cookies or trackers "
                                                 "were observed (only the pre-consent pass could run)",
                      [Evidence("url", home["url"], {"note": note})])
    if notice:
        return result("CK-03", "inconclusive", "a cookie notice is shown but no accept/reject control was recognised",
                      [Evidence("html", notice[0]["url"], notice[1])] + ev + _shot(notice[0]["url"],
                                                                                 notice[0].get("screenshot"), "notice"))
    return result("CK-03", "fail", "no consent banner although non-essential cookies/trackers are used",
                  (ev + _shot(home["url"], home.get("screenshot"), "page without a consent banner"))[:MAX_EV])


@check("CK-04")
def reject_on_first_layer(inp: CheckInput) -> CheckResult:
    if not _banner(inp):
        return _no_banner(inp, "CK-04", "the reject-all control")
    recs = [r for r in _consent(inp).get("reject_pass") or [] if r.get("banner_before") and r.get("first_layer")]
    if not recs:
        return result("CK-04", "inconclusive", "the banner did not show again in the reject pass; first layer not measured")
    rec = recs[0]
    controls = rec["first_layer"].get("controls") or {}
    outcome, reasons, metrics = prominence(controls.get("accept"), controls.get("reject"))
    ev = [Evidence("html", rec["url"], {"control": k, **{f: v.get(f) for f in ("text", "selector", "rect", "in_viewport",
                                                                              "covered", "font_size", "font_weight",
                                                                              "color", "background")}})
          for k, v in controls.items() if v]
    ev.append(Evidence("html", rec["url"], {"banner": (rec["first_layer"].get("banner") or {}).get("selector"),
                                            "viewport": rec["first_layer"].get("viewport"), **metrics}))
    ev += _shot(rec["url"], rec.get("screenshot_banner"), "banner first layer")
    if outcome == "fail" and not controls.get("reject"):
        via = (rec.get("choice") or {}).get("method")
        if via and via.startswith("settings_layer"):
            reasons.append("rejecting takes an extra click through the settings layer")
    summary = {"pass": "reject-all is on the first layer, visible, and as prominent as accept-all "
                       f"(area ratio {metrics.get('area_ratio')}, font-size ratio {metrics.get('font_size_ratio')}, "
                       f"contrast {metrics.get('text_contrast_reject')}:1)"}.get(outcome, "; ".join(reasons))
    return result("CK-04", outcome, summary, ev)


def _after_choice_problems(rec: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    return ([c for c in rec.get("cookies_enriched") or [] if c.get("category") in ck.NON_ESSENTIAL],
            [h for h in rec.get("third_party_requests") or [] if h.get("category") in TRACKING],
            [c for c in rec.get("cookies_enriched") or [] if not c.get("category")])


@check("CK-05")
def reject_works(inp: CheckInput) -> CheckResult:
    if not _banner(inp):
        return _no_banner(inp, "CK-05", "rejecting")
    site = _site(inp)
    recs = _consent(inp).get("reject_pass") or []
    done = [r for r in recs if (r.get("choice") or {}).get("method") and not r.get("error")]
    if not done:
        why = next(((r.get("choice") or {}).get("note") or (r.get("choice") or {}).get("error") or r.get("error")
                    for r in recs), "no reject pass record")
        return result("CK-05", "inconclusive", f"could not reject on any page: {why} (see CK-04)",
                      [Evidence("url", r["url"], {"choice": r.get("choice"), "error": r.get("error")}) for r in recs[:5]])
    fails: list[Evidence] = []
    unknown: list[Evidence] = []
    stuck: list[str] = []
    for r in done:
        r = {**r, "cookies_enriched": [ck.enrich(c, site, r.get("observed_at")) for c in r.get("cookies") or []]}
        bad, trackers, unk = _after_choice_problems(r)
        fails += [_cookie_ev(c, r["url"], after="reject", method=r["choice"]["method"]) for c in bad]
        fails += [Evidence("request", r["url"], {"host": h["host"], "vendor": h.get("vendor"), "category": h["category"],
                                                 "sample_url": h.get("sample_url"), "after": "reject"}) for h in trackers]
        unknown += [_cookie_ev(c, r["url"], after="reject") for c in unk]
        if r.get("banner_after_click"):
            stuck.append(r["url"])
        if bad or trackers:
            fails += _shot(r["url"], r.get("screenshot"), "page reloaded after rejecting")
    clicked = done[0]["choice"]
    how = f"„{(clicked.get('control') or {}).get('text')}” ({clicked['method'].replace('_', ' ')})"
    if fails:
        names = sorted({e.detail.get("name") or e.detail.get("vendor") or e.detail.get("host")
                        for e in fails if e.type in ("cookie", "request")})
        return result("CK-05", "fail", f"after clicking {how}: non-essential cookies/trackers still set: "
                                       f"{', '.join(names)}", fails[:MAX_EV])
    if stuck:
        return result("CK-05", "inconclusive", f"the banner stayed open after clicking {how} on {stuck[0]}; "
                                               "the click may not have registered",
                      [Evidence("url", u, {"banner_after_click": True}) for u in stuck[:5]])
    if unknown:
        return result("CK-05", "inconclusive", f"after clicking {how}: unclassified cookies remain "
                                               f"({', '.join(sorted({e.detail['name'] for e in unknown}))})",
                      unknown[:MAX_EV])
    return result("CK-05", "pass", f"after clicking {how} on {len(done)} pages, only strictly necessary cookies "
                                   "and no tracking requests",
                  [Evidence("url", r["url"], {"after": "reject", "cookies": [c["name"] for c in r.get("cookies") or []],
                                              "third_party_hosts": [h["host"] for h in r.get("third_party_requests") or []]})
                   for r in done[:10]] + _shot(done[0]["url"], done[0].get("screenshot"), "page after rejecting"))


@check("CK-06")
def no_preticked_categories(inp: CheckInput) -> CheckResult:
    if not _banner(inp):
        return _no_banner(inp, "CK-06", "the settings layer")
    probe = _consent(inp).get("settings_layer") or {}
    url = probe.get("url") or inp.pages[0]["url"]
    toggles = [dict(t, layer="settings") for t in probe.get("toggles") or []] + \
              [dict(t, layer="first") for t in probe.get("first_layer_toggles") or []]
    shot = _shot(url, probe.get("screenshot"), "settings layer as opened")
    if not toggles:
        if probe.get("settings_control") and not probe.get("opened"):
            return result("CK-06", "inconclusive", f"could not open the settings layer: {probe.get('error')}",
                          [Evidence("html", url, {"settings_control": probe.get("settings_control")})])
        if probe.get("opened"):
            return result("CK-06", "inconclusive", "settings layer opened but no category toggles were recognised",
                          [Evidence("html", url, {"settings_control": probe.get("settings_control"),
                                                  "scope": probe.get("scope")})] + shot)
        return result("CK-06", "not_applicable", "the banner has no settings layer or category toggles "
                                                 "(only accept/reject)",
                      [Evidence("url", url, {"settings_control": None})])
    ev = [Evidence("html", url, {k: t.get(k) for k in ("label", "checked", "disabled", "category", "selector", "layer")})
          for t in toggles]
    pre = [t for t in toggles if t["checked"] and t.get("category") == "non_essential"]
    unsure = [t for t in toggles if t["checked"] and not t.get("category") and not t.get("disabled")]
    if pre:
        return result("CK-06", "fail", "pre-ticked non-essential categories: "
                      + ", ".join(f"„{t['label'][:60]}”" for t in pre), (ev + shot)[:MAX_EV])
    if unsure:
        return result("CK-06", "inconclusive", "pre-ticked categories whose purpose was not recognised: "
                      + ", ".join(f"„{t['label'][:60]}”" for t in unsure), (ev + shot)[:MAX_EV])
    if not any(t.get("category") == "non_essential" for t in toggles):
        return result("CK-06", "inconclusive", "no non-essential category toggle recognised in the settings layer",
                      (ev + shot)[:MAX_EV])
    return result("CK-06", "pass", f"{sum(1 for t in toggles if t.get('category') == 'non_essential')} non-essential "
                                   "categories, none pre-ticked", (ev + shot)[:MAX_EV])


@check("CK-07")
def settings_reopenable(inp: CheckInput) -> CheckResult:
    if not _banner(inp):
        return _no_banner(inp, "CK-07", "reopening the consent settings")
    c = _consent(inp)
    after = {r["url"]: r.get("reopen") or [] for r in (c.get("reject_pass") or []) + (c.get("accept_pass") or [])
             if r.get("choice", {}).get("method")}
    widget_cmp = {x["how"] for v in after.values() for x in v if x.get("how", "").startswith("cmp:")}
    ok: list[Evidence] = []
    missing: list[dict[str, Any]] = []
    for p in inp.pages:
        found = ((p.get("consent") or {}).get("reopen") or []) + after.get(p["url"], [])
        if found:
            ok.append(Evidence("html", p["url"], {"text": found[0]["text"], "selector": found[0]["selector"],
                                                  "how": found[0]["how"]}))
        elif widget_cmp and (p.get("consent") or {}).get("cmp") and f"cmp:{p['consent']['cmp']}" in widget_cmp:
            ok.append(Evidence("html", p["url"], {"how": f"{p['consent']['cmp']} floating widget (seen after the choice "
                                                         "on priority pages; this page loads the same CMP)"}))
        else:
            missing.append(p)
    if missing:
        ev = [Evidence("url", p["url"], {"reopen_control": None}) for p in missing[:10]]
        ev += _shot(missing[0]["url"], missing[0].get("screenshot"), "page without a way to reopen consent settings")
        return result("CK-07", "fail", f"no link/button to reopen the consent settings on {len(missing)} of "
                                       f"{len(inp.pages)} pages (e.g. {missing[0]['url']})", ev + ok[:5])
    first = ok[0].detail
    return result("CK-07", "pass", f"consent settings can be reopened on all {len(inp.pages)} pages "
                                   f"(e.g. „{first.get('text') or first.get('how')}”)", ok[:MAX_EV])


@check("CK-08")
def policies_linked(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-08", "inconclusive", "no page could be crawled")
    home = inp.pages[0]
    problems, notes, ev = [], [], []
    for t, name in (("cookie_policy", "cookie policy"), ("privacy_policy", "privacy policy")):
        link = next((x for x in home.get("legal_links") or [] if x.get("in_footer") and t in x["types"]), None)
        if link:
            ev.append(Evidence("url", home["url"], {"where": "footer", "type": t, "href": link["href"],
                                                    "text": link["text"]}))
        else:
            problems.append(f"no {name} link in the footer")
    if _banner(inp):
        recs = [r for r in _consent(inp).get("reject_pass") or [] if r.get("first_layer", {}).get("banner")]
        det = recs[0]["first_layer"] if recs else (home.get("consent") or {})
        where = recs[0]["url"] if recs else home["url"]
        types = {t for link in det.get("links") or [] for t in link.get("types") or []}
        for link in det.get("links") or []:
            if link.get("types"):
                ev.append(Evidence("html", where, {"where": "banner", "types": link["types"], "href": link["href"],
                                                   "text": link["text"]}))
        if not types & {"cookie_policy", "privacy_policy"}:
            problems.append("the banner links neither the cookie policy nor the privacy policy")
            ev.append(Evidence("html", where, {"where": "banner", "links": det.get("links") or [],
                                               "banner": (det.get("banner") or {}).get("selector")}))
            ev += _shot(where, recs[0].get("screenshot_banner") if recs else home.get("screenshot"), "banner")
        else:
            missing = [n for t, n in (("cookie_policy", "cookie policy"), ("privacy_policy", "privacy policy"))
                       if t not in types]
            if missing:
                notes.append(f"the banner does not link the {missing[0]}")
    else:
        notes.append("no consent banner detected, only the footer was checked")
    if problems:
        return result("CK-08", "fail", "; ".join(problems + notes), ev[:MAX_EV])
    return result("CK-08", "pass", "cookie and privacy policies linked from the "
                  + ("banner and the footer" if _banner(inp) else "footer")
                  + (f" ({'; '.join(notes)})" if notes else ""), ev[:MAX_EV])
