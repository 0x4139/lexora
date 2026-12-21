"""CK-10, CK-11, CK-12, CK-14, CK-15: consumer-protection elements of a shop's pages.

Inputs (``web_meta.pages[*]``, pre-consent pass): ``consumer_links`` and ``external_links``
(links to anpc.ro / the old EU ODR platform, with the image inside the link), ``images``
(images whose alt / src / title mention SAL, ANPC, litigii, garanție …), ``buttons`` and
``legal_links`` (control texts), ``struck_prices`` (struck-through prices with the text around
them), ``text``. Whether the site sells online comes from ``common.shop_evidence``.

The crawler never logs in and never goes through checkout, so a control that only exists in the
account area or the order flow is not seen: the checks say so (``inconclusive``) instead of failing.
"""

from __future__ import annotations

import re
from datetime import date
from typing import Any
from urllib.parse import urlsplit

from lexlib.checks import CheckInput, CheckResult, check, result
from lexlib.checks.common import MAX_EV, home, has_account_area, legal_types_found, norm, page_text, shop_evidence, shot
from lexlib.signals import Evidence

SAL_HOST = "reclamatiisal.anpc.ro"
OLD_SAL = re.compile(r"anpc\.ro/(ce-este-sal|sal\b|wp-content/.*sal)|anpc\.ro/?$", re.I)
ODR = re.compile(r"(?:webgate\.)?ec\.europa\.eu/(?:consumers/)?odr", re.I)
WITHDRAWAL_FN = re.compile(r"\bretrage(ti)? va din contract aici\b|\bretrage te din contract aici\b|"
                           r"\bwithdraw from (the )?contract here\b")
WITHDRAWAL_LIKE = re.compile(r"\bretrage\w* (\w+ ){0,2}(din|de la) contract|\bretragere (din|de la) contract|"
                             r"\bexercit\w* (\w+ )?dreptul\w* de retragere|\bwithdraw (from )?(the |your )?contract|"
                             r"\banuleaza (contractul|comanda)|\bcancel (the |your )?(contract|order)\b|"
                             r"\bformular\w* (online )?de retragere\b")
PRIOR_PRICE = re.compile(r"\b30 (de )?zile\b|\bultimele 30\b|\bcel mai (mic|scazut) pret|\bpretul (cel mai )?(mic|scazut)|"
                         r"\bpret(ul)? (minim|anterior|de referinta)\b|\blowest price\b|\bprior price\b|"
                         r"\bprevious price\b|\b30 days?\b")
PRICE = re.compile(r"\d[\d.,]*\s?(lei|ron|eur|€)\b|(lei|ron|€)\s?\d", re.I)
LEGAL_GUARANTEE = re.compile(r"\bgaranti(a|e|ei) legal(a|e)\b( de conformitate)?|\blegal guarantee\b|"
                             r"\bnotific\w* armonizat\w*|\bharmoni[sz]ed notice\b")
TWO_YEARS = re.compile(r"\b(minimum |cel putin |de )?(2|doi|doua) ani\b|\b(2|two) years?\b|\b24 (de )?luni\b")
WITHDRAWAL_FN_SINCE = date(2026, 6, 19)  # OUG 34/2014 art. 11^1 (OUG 18/2026)
GUARANTEE_NOTICE_SINCE = date(2026, 9, 27)  # Directive (EU) 2024/825; Regulation (EU) 2025/1960


def _links(p: dict[str, Any]) -> list[dict[str, Any]]:
    """External links of a page incl. consumer-body links kept beyond the external-link cap, de-duplicated."""
    seen, out = set(), []
    for link in (p.get("consumer_links") or []) + (p.get("external_links") or []):
        key = (link.get("href"), link.get("img_src"))
        if key not in seen:
            seen.add(key)
            out.append(link)
    return out


# --- CK-10 SAL pictogram -----------------------------------------------------------------------------------

@check("CK-10")
def sal_pictogram(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-10", "inconclusive", "no page could be crawled")
    start = home(inp)
    pictos, text_links, old = [], [], []
    for p in inp.pages:
        for link in _links(p):
            href = link.get("href") or ""
            host = (urlsplit(href).hostname or "").lower()
            if host == SAL_HOST:
                (pictos if link.get("img_src") else text_links).append((p, link))
            elif OLD_SAL.search(href) and re.search(r"\bsal\b|litigi", norm(f"{link.get('text')} {link.get('img_src')}")):
                old.append((p, link))
        for im in p.get("images") or []:  # a pictogram linking elsewhere (e.g. the old anpc.ro/ce-este-sal page)
            if im.get("href") and OLD_SAL.search(im["href"]) and re.search(r"\bsal\b|litigi", norm(f"{im['alt']} {im['src']}")):
                old.append((p, {"href": im["href"], "img_src": im["src"], "text": im["alt"]}))

    def ev(p: dict[str, Any], link: dict[str, Any], **extra: Any) -> Evidence:
        return Evidence("html", p["url"], {"href": link.get("href"), "img_src": link.get("img_src"),
                                           "text": link.get("text"), "in_footer": link.get("in_footer"), **extra})

    shop = shop_evidence(inp)
    if old and not pictos:
        return result("CK-10", "fail", f"the SAL link points to {old[0][1]['href']}, not to https://{SAL_HOST} "
                                       "(Ordinul ANPC 449/2022 as amended by Ordinul 270/2026)",
                      [ev(p, link, issue="outdated target") for p, link in old[:5]]
                      + shot(old[0][0]["url"], old[0][0].get("screenshot"), "page with the outdated SAL link"))
    if pictos:
        on_home = [x for x in pictos if x[0]["url"] == start["url"]]
        evidence = [ev(p, link) for p, link in (on_home or pictos)[:5]]
        if on_home:
            return result("CK-10", "pass", f"SAL pictogram linking to https://{SAL_HOST} on the start page"
                                           f" (and {len({p['url'] for p, _ in pictos})} crawled pages in all)",
                          evidence + shot(start["url"], start.get("screenshot"), "start page"))
        return result("CK-10", "inconclusive", f"SAL pictogram found on {pictos[0][0]['url']} but not on the start "
                                               "page; ANPC expects it in a visible place on the home page", evidence)
    if text_links:
        p, link = text_links[0]
        return result("CK-10", "inconclusive", f"a text link to https://{SAL_HOST} („{link.get('text')}”) but no "
                                               "pictogram image inside it (it may be a CSS background: check by eye)",
                      [ev(p, link) for p, link in text_links[:5]] + shot(p["url"], p.get("screenshot"), "page"))
    if not shop:
        return result("CK-10", "inconclusive", f"no SAL pictogram or link to https://{SAL_HOST} on the "
                                               f"{len(inp.pages)} crawled pages, and no sign of online sales; if the "
                                               "company sells to consumers the pictogram is required (OG 38/2015)",
                      [Evidence("url", start["url"], {"sal_link": None})])
    return result("CK-10", "fail", f"no SAL pictogram linking to https://{SAL_HOST} on the {len(inp.pages)} crawled "
                                   "pages of a site that sells to consumers",
                  [Evidence("url", start["url"], {"sal_link": None, "footer_text": (start.get("footer_text") or "")[:300]})]
                  + shop[:3] + shot(start["url"], start.get("screenshot"), "start page without the SAL pictogram"))


# --- CK-11 stale ODR link -----------------------------------------------------------------------------------

@check("CK-11")
def no_odr_link(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-11", "inconclusive", "no page could be crawled")
    hits: list[Evidence] = []
    for p in inp.pages:
        for link in _links(p):
            if ODR.search(link.get("href") or ""):
                hits.append(Evidence("html", p["url"], {"href": link["href"], "text": link.get("text"),
                                                        "img_src": link.get("img_src"), "in_footer": link.get("in_footer")}))
        m = ODR.search(page_text(p))
        if m and not any(e.location == p["url"] for e in hits):
            hits.append(Evidence("html", p["url"], {"text_mention": m.group(0)}))
    if hits:
        pages = sorted({e.location for e in hits})
        return result("CK-11", "fail", f"link to the closed EU ODR platform (ec.europa.eu/consumers/odr, closed "
                                       f"20.07.2025) on {len(pages)} page(s), e.g. {pages[0]}; remove it and refer to "
                                       "SAL/ANPC instead",
                      (hits + shot(hits[0].location, next((p.get("screenshot") for p in inp.pages
                                                           if p["url"] == hits[0].location), None),
                                   "page with the ODR link"))[:MAX_EV])
    return result("CK-11", "pass", f"no link to the closed EU ODR platform on the {len(inp.pages)} crawled pages",
                  [Evidence("url", home(inp)["url"], {"odr_links": 0, "pages_checked": len(inp.pages)})])


# --- CK-12 withdrawal function ----------------------------------------------------------------------------------

@check("CK-12")
def withdrawal_function(inp: CheckInput, today: date | None = None) -> CheckResult:
    if not inp.pages:
        return result("CK-12", "inconclusive", "no page could be crawled")
    if (today or date.today()) < WITHDRAWAL_FN_SINCE:
        return result("CK-12", "not_applicable", "the online withdrawal function is required from 19.06.2026")
    exact, similar = [], []
    for p in inp.pages:
        controls = [(b.get("text") or "", "button" if b.get("tag") != "a" else "link", b.get("href"))
                    for b in p.get("buttons") or []]
        controls += [(link.get("text") or "", "link", link.get("href")) for link in p.get("legal_links") or []]
        for text, kind, href in controls:
            t = norm(text)
            if WITHDRAWAL_FN.search(t):
                exact.append(Evidence("html", p["url"], {"control": kind, "text": text, "href": href}))
            elif WITHDRAWAL_LIKE.search(t):
                similar.append(Evidence("html", p["url"], {"control": kind, "text": text, "href": href}))
    shop = shop_evidence(inp)
    if exact:
        pages = sorted({e.location for e in exact})
        return result("CK-12", "pass", f"„{exact[0].detail['text']}” control found on {len(pages)} of the "
                                       f"{len(inp.pages)} crawled pages", exact[:MAX_EV])
    if not shop:
        return result("CK-12", "not_applicable", "no sign that contracts are concluded on the site (no cart, "
                                                 "checkout, add-to-cart or payment provider seen)",
                      [Evidence("url", home(inp)["url"], {"shop_signs": []})])
    if similar:
        return result("CK-12", "inconclusive", f"a withdrawal control labelled „{similar[0].detail['text']}”; "
                                               "OUG 34/2014 art. 11^1 requires „retrageți-vă din contract aici” or "
                                               "an equally unambiguous wording: check it leads to the online function",
                      similar[:MAX_EV] + shop[:3])
    if has_account_area(inp):
        return result("CK-12", "inconclusive", "no „retrageți-vă din contract aici” control on the "
                                               f"{len(inp.pages)} crawled pages; it may only be in the account area "
                                               "(not crawled: the crawler never logs in)", shop[:5])
    start = home(inp)
    return result("CK-12", "fail", "no „retrageți-vă din contract aici” withdrawal function on the "
                                   f"{len(inp.pages)} crawled pages of a site that sells online",
                  shop[:5] + [Evidence("url", start["url"], {"withdrawal_function": None})]
                  + shot(start["url"], start.get("screenshot"), "start page"))


# --- CK-14 30-day prior price --------------------------------------------------------------------------------

@check("CK-14")
def prior_price(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-14", "inconclusive", "no page could be crawled")
    recs = [(p, r) for p in inp.pages for r in p.get("struck_prices") or []]
    if not recs:
        priced = [p for p in inp.pages if PRICE.search(p.get("text") or "")]
        if priced:
            return result("CK-14", "not_applicable", f"no struck-through or reduced prices on the {len(priced)} "
                                                     "crawled pages that show prices",
                          [Evidence("url", priced[0]["url"], {"struck_prices": 0})])
        return result("CK-14", "inconclusive", "no product prices on the crawled pages (product pages may not have "
                                               "been reached)", [Evidence("url", home(inp)["url"], {"prices": 0})])
    ok, missing = [], []
    for p, r in recs:
        ev = Evidence("html", p["url"], {"struck_price": r["text"], "element": r.get("tag"), "class": r.get("class"),
                                         "context": r.get("context")})
        (ok if PRIOR_PRICE.search(norm(r.get("context") or "")) else missing).append((p, ev))
    if missing:
        p0 = missing[0][0]
        return result("CK-14", "fail", f"{len(missing)} reduced price(s) without the lowest price of the last 30 days "
                                       f"(e.g. „{missing[0][1].detail['struck_price']}” on {p0['url']})",
                      ([e for _, e in missing] + shot(p0["url"], p0.get("screenshot"), "reduced price"))[:MAX_EV])
    return result("CK-14", "pass", f"all {len(ok)} reduced prices state a prior/lowest price of the last 30 days "
                                   "(the value itself is not verified)", [e for _, e in ok][:MAX_EV])


# --- CK-15 harmonised legal-guarantee notice ---------------------------------------------------------------------

@check("CK-15")
def guarantee_notice(inp: CheckInput, today: date | None = None) -> CheckResult:
    if not inp.pages:
        return result("CK-15", "inconclusive", "no page could be crawled")
    if (today or date.today()) < GUARANTEE_NOTICE_SINCE:
        return result("CK-15", "not_applicable", "the harmonised legal-guarantee notice is required from 27.09.2026")
    shop = shop_evidence(inp)
    if not shop:
        return result("CK-15", "not_applicable", "no sign that goods are sold on the site (no cart, checkout, "
                                                 "add-to-cart or payment provider seen)",
                      [Evidence("url", home(inp)["url"], {"shop_signs": []})])
    strong, weak = [], []
    for p in inp.pages:
        for im in p.get("images") or []:
            t = norm(f"{im.get('alt')} {im.get('title')}")
            if LEGAL_GUARANTEE.search(t):
                ev = Evidence("html", p["url"], {"image": im.get("src"), "alt": im.get("alt"), "in_footer": im.get("in_footer")})
                (strong if TWO_YEARS.search(t) or "armoniz" in t or "harmoni" in t else weak).append(ev)
        text = norm(page_text(p))
        for m in LEGAL_GUARANTEE.finditer(text):
            window = text[max(m.start() - 200, 0): m.end() + 300]
            ev = Evidence("html", p["url"], {"text": window[:400]})
            (strong if TWO_YEARS.search(window) else weak).append(ev)
            break
    if strong:
        pages = sorted({e.location for e in strong})
        return result("CK-15", "pass", f"legal-guarantee notice (2-year legal guarantee of conformity) shown on "
                                       f"{len(pages)} page(s), e.g. {pages[0]} (its design is not compared with the "
                                       "Regulation (EU) 2025/1960 model: check it by eye)",
                      strong[:MAX_EV])
    if weak or "warranty" in legal_types_found(inp):
        return result("CK-15", "inconclusive", "the legal guarantee is mentioned (or a guarantee page exists) but the "
                                               "harmonised notice of Regulation (EU) 2025/1960 was not recognised",
                      weak[:10] + shop[:3])
    start = home(inp)
    return result("CK-15", "fail", f"no notice of the 2-year legal guarantee of conformity on the {len(inp.pages)} "
                                   "crawled pages of a shop (harmonised notice, Regulation (EU) 2025/1960)",
                  shop[:5] + shot(start["url"], start.get("screenshot"), "start page"))
