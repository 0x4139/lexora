"""Cookie inventory for the cookie policy (issue #7): name, provider, purpose, category, duration.

Categories are the cookie policy's four (templates/ro/cookie-policy.md, catalog/fields.yaml
``cookies[].category``): ``necesare``, ``preferințe``, ``statistici``, ``marketing``.

A category comes from the known-cookie table below or, for a cookie set on a known
analytics / advertising vendor's own domain, from that vendor (lexlib.web_rules.HOSTS).
Anything else gets ``category: None`` with a note — never a guess. In ``legal/profile.yaml``
an unknown cookie is written without ``category`` / ``purpose``, so ``intake.py`` asks for them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from lexlib import web_rules

CATEGORIES = ("necesare", "preferințe", "statistici", "marketing")
NON_ESSENTIAL = {"preferințe", "statistici", "marketing"}
PROVENANCE = "observed:web"


@dataclass(frozen=True)
class KnownCookie:
    pattern: str  # regex on the cookie (or storage key) name
    category: str  # one of CATEGORIES
    provider: str | None  # vendor; None = the site itself (first party)
    purpose: str  # Romanian phrase for the cookie policy table
    domain: str | None = None  # only when set on this domain (or a subdomain), e.g. "fr" on facebook.com


_CONSENT = "reține opțiunile exprimate în bannerul de cookie-uri"
_SESSION = "menține sesiunea de navigare a vizitatorului"

KNOWN_COOKIES: list[KnownCookie] = [
    # Google Analytics / Ads
    KnownCookie(r"^_ga$", "statistici", "Google Analytics", "distinge vizitatorii unici, pentru statistici de utilizare"),
    KnownCookie(r"^_ga_", "statistici", "Google Analytics", "păstrează starea sesiunii pentru statisticile Google Analytics 4"),
    KnownCookie(r"^_gid$", "statistici", "Google Analytics", "distinge vizitatorii, pentru statistici zilnice"),
    KnownCookie(r"^_gat", "statistici", "Google Analytics", "limitează frecvența cererilor către Google Analytics"),
    KnownCookie(r"^_gcl_", "marketing", "Google Ads", "măsoară conversiile generate de reclamele Google Ads"),
    KnownCookie(r"^(IDE|test_cookie|__gads|__gpi|__gsas|DSID)$", "marketing", "Google Ads",
                "afișează reclame relevante și măsoară eficiența campaniilor"),
    KnownCookie(r"^(NID|1P_JAR|AEC)$", "marketing", "Google", "reține preferințe și afișează reclame Google personalizate",
                domain="google.com"),
    # Meta
    KnownCookie(r"^_fbp$", "marketing", "Meta (Facebook Pixel)",
                "identifică browserul pentru publicitate și măsurarea conversiilor"),
    KnownCookie(r"^_fbc$", "marketing", "Meta (Facebook Pixel)", "reține ultimul clic pe o reclamă Meta"),
    KnownCookie(r"^(fr|datr|sb)$", "marketing", "Meta (Facebook)", "afișează reclame Meta personalizate",
                domain="facebook.com"),
    # TikTok, LinkedIn, Microsoft
    KnownCookie(r"^(_ttp|_tt_enable_cookie|ttcsid.*)$", "marketing", "TikTok Pixel",
                "măsoară conversiile și personalizează reclamele TikTok"),
    KnownCookie(r"^(li_sugr|li_fat_id|bcookie|lidc|UserMatchHistory|AnalyticsSyncHistory|_li_)", "marketing",
                "LinkedIn Insight Tag", "măsoară conversiile și personalizează reclamele LinkedIn"),
    KnownCookie(r"^(_uetsid|_uetvid)$", "marketing", "Microsoft Advertising",
                "măsoară conversiile generate de reclamele Microsoft (Bing)"),
    KnownCookie(r"^MUID$", "marketing", "Microsoft", "identifică browserul pentru serviciile Microsoft (Clarity, Bing Ads)"),
    KnownCookie(r"^_clck$", "statistici", "Microsoft Clarity", "păstrează identificatorul vizitatorului în Microsoft Clarity"),
    KnownCookie(r"^(_clsk|CLID|SM|ANONCHK)$", "statistici", "Microsoft Clarity",
                "grupează afișările de pagină într-o sesiune Microsoft Clarity"),
    # Hotjar
    KnownCookie(r"^_hj", "statistici", "Hotjar", "analizează modul de navigare (hărți termice, înregistrări de sesiune)"),
    # YouTube embeds
    KnownCookie(r"^(YSC|VISITOR_INFO1_LIVE|VISITOR_PRIVACY_METADATA|__Secure-YEC|LOGIN_INFO|PREF)$", "marketing",
                "YouTube", "reține vizualizările videoclipurilor încorporate și personalizează reclamele",
                domain="youtube.com"),
    # Stripe
    KnownCookie(r"^__stripe_(mid|sid)$", "necesare", "Stripe", "previne frauda la plățile online"),
    # consent managers (consent-state cookies are strictly necessary)
    KnownCookie(r"^CookieConsent$", "necesare", "Cookiebot", _CONSENT),
    KnownCookie(r"^(OptanonConsent|OptanonAlertBoxClosed)$", "necesare", "OneTrust", _CONSENT),
    KnownCookie(r"^cookieyes-consent$", "necesare", "CookieYes", _CONSENT),
    KnownCookie(r"^cookielawinfo", "necesare", "CookieYes (CookieLawInfo)", _CONSENT),
    KnownCookie(r"^cmplz_", "necesare", "Complianz", _CONSENT),
    KnownCookie(r"^borlabs-cookie$", "necesare", "Borlabs Cookie", _CONSENT),
    KnownCookie(r"^(euconsent(-v2)?|__tcfapi.*|addtl_consent)$", "necesare", None,
                "păstrează opțiunile de consimțământ în formatul IAB TCF"),
    KnownCookie(r"^(cookie_?consent|cookieconsent_status|cookie_?notice_?accepted|cookies_?accepted|"
                r"consent_?(status|choice|preferences)?|cookie_?preferences)$", "necesare", None, _CONSENT),
    # sessions, security, load balancing
    KnownCookie(r"^(PHPSESSID|JSESSIONID|ASP\.NET_SessionId|ASPSESSIONID\w*|laravel_session|connect\.sid|"
                r"sessionid|session|ci_session|SESS[0-9a-f]+|SSESS[0-9a-f]+)$", "necesare", None, _SESSION),
    KnownCookie(r"^(XSRF-TOKEN|csrftoken|_csrf|csrf_token|__RequestVerificationToken)$", "necesare", None,
                "protejează formularele împotriva atacurilor CSRF"),
    KnownCookie(r"^(__cf_bm|cf_clearance|_cfuvid|__cflb)$", "necesare", "Cloudflare",
                "protejează site-ul împotriva traficului automat și echilibrează încărcarea"),
    KnownCookie(r"^(AWSALB|AWSALBCORS|AWSELB|AWSELBCORS)$", "necesare", "Amazon Web Services",
                "echilibrează încărcarea serverelor"),
    # WordPress / WooCommerce
    KnownCookie(r"^wordpress_logged_in_", "necesare", None, "menține utilizatorul autentificat în cont"),
    KnownCookie(r"^(wordpress_sec_|wordpress_[0-9a-f]{32}$)", "necesare", None, "autentificare securizată în cont"),
    KnownCookie(r"^wordpress_test_cookie$", "necesare", None, "verifică dacă browserul acceptă cookie-uri"),
    KnownCookie(r"^wp-settings-", "preferințe", None, "reține preferințele de afișare ale utilizatorului autentificat"),
    KnownCookie(r"^(woocommerce_cart_hash|woocommerce_items_in_cart)$", "necesare", None,
                "reține conținutul coșului de cumpărături"),
    KnownCookie(r"^wp_woocommerce_session_", "necesare", None, "păstrează sesiunea de cumpărături (coșul)"),
    KnownCookie(r"^woocommerce_recently_viewed$", "preferințe", None, "reține produsele vizualizate recent"),
    KnownCookie(r"^sbjs_", "statistici", "WooCommerce (Order Attribution)", "atribuie comenzile sursei de trafic"),
    KnownCookie(r"^(pll_language|wp-wpml_current_language|_icl_current_language)$", "preferințe", None,
                "reține limba aleasă"),
    # other shop platforms
    KnownCookie(r"^PrestaShop-", "necesare", None, "păstrează sesiunea și coșul de cumpărături"),
    KnownCookie(r"^(frontend|frontend_cid|form_key|mage-cache-sessid|mage-cache-storage)$", "necesare", None,
                "păstrează sesiunea și coșul de cumpărături"),
    KnownCookie(r"^(_shopify_y|_shopify_s|_shopify_sa_t|_shopify_sa_p)$", "statistici", "Shopify",
                "statistici despre vizitele în magazin"),
    KnownCookie(r"^(_secure_session_id|secure_customer_sig|cart_sig)$", "necesare", "Shopify",
                "păstrează sesiunea și coșul de cumpărături"),
    KnownCookie(r"^(localization|cart_currency)$", "preferințe", "Shopify", "reține țara, limba și moneda alese"),
]

_COMPILED = [(re.compile(k.pattern), k) for k in KNOWN_COOKIES]
_CATEGORY_BY_VENDOR = {"analytics": "statistici", "advertising": "marketing"}


def _on_domain(cookie_domain: str, domain: str) -> bool:
    d = (cookie_domain or "").lstrip(".").lower()
    return d == domain or d.endswith("." + domain)


def describe(name: str, domain: str, site: str) -> dict[str, Any]:
    """Provider, purpose and category of a cookie (or storage key, with ``domain=""``)."""
    first_party = not domain or web_rules.first_party(domain.lstrip("."), site)
    own = web_rules.site_host(site)
    for rx, k in _COMPILED:
        if rx.search(name) and (k.domain is None or _on_domain(domain, k.domain)):
            return {"category": k.category, "provider": k.provider or own, "purpose": k.purpose,
                    "first_party": first_party, "category_source": "known cookie"}
    vendor = None if first_party else web_rules.lookup_host(domain.lstrip("."))
    if vendor and vendor.category in _CATEGORY_BY_VENDOR:
        return {"category": _CATEGORY_BY_VENDOR[vendor.category], "provider": vendor.vendor, "purpose": None,
                "first_party": False, "category_source": f"set on {vendor.vendor}'s domain ({vendor.category})",
                "note": "purpose not known: describe it from the vendor's cookie list"}
    provider = vendor.vendor if vendor else (own if first_party else domain.lstrip("."))
    return {"category": None, "provider": provider, "purpose": None, "first_party": first_party,
            "category_source": None,
            "note": "unknown cookie: category and purpose not determined (check the consent manager's cookie list "
                    "or ask the site owner)"}


CLASS_BY_CATEGORY = {"necesare": "necessary", "preferințe": "functional", "statistici": "analytics",
                     "marketing": "advertising"}


def signal_class(name: str, domain: str, site: str, cls: str) -> str:
    """The ``cookies.<class>`` signal class: web_rules' class, else the one implied by this table."""
    if cls != "unclassified":
        return cls
    return CLASS_BY_CATEGORY.get(describe(name, domain, site)["category"] or "", "unclassified")


def _plural(n: int, one: str, few: str) -> str:
    """Romanian counting: 1 an, 2 ani, 20 de ani, 101 ani."""
    if n == 1:
        return f"1 {one}"
    return f"{n} de {few}" if n % 100 == 0 or n % 100 >= 20 else f"{n} {few}"


def duration_ro(expires: str | None, observed_at: str | None) -> str | None:
    """Lifetime as the cookie policy writes it: „sesiune”, „30 de minute”, „1 zi”, „13 luni”, „2 ani”."""
    if not expires or expires == "session":
        return "sesiune"
    if not observed_at:
        return None
    try:
        secs = (datetime.fromisoformat(expires) - datetime.fromisoformat(observed_at)).total_seconds()
    except ValueError:
        return None
    if secs <= 0:
        return "expirat"
    minutes, hours, days = secs / 60, secs / 3600, secs / 86400
    if minutes < 59.5:
        return _plural(max(1, round(minutes)), "minut", "minute")
    if hours < 23.5:
        return _plural(round(hours), "oră", "ore")
    if days < 27.5:
        return _plural(round(days), "zi", "zile")
    years = days / 365.25
    if years >= 0.97 and abs(years - round(years)) < 0.04:
        return _plural(round(years), "an", "ani")
    return _plural(round(days / 30.44), "lună", "luni")


def enrich(cookie: dict[str, Any], site: str, observed_at: str | None) -> dict[str, Any]:
    """A crawl cookie record plus provider / purpose / category / duration."""
    info = describe(cookie["name"], cookie.get("domain", ""), site)
    return {**cookie, **info, "duration": duration_ro(cookie.get("expires"), observed_at)}


def aggregate(records: list[tuple[str, str | None, list[dict[str, Any]]]], site: str) -> list[dict[str, Any]]:
    """[(page url, observed_at, cookie records)] -> distinct enriched cookies with the pages they were on."""
    out: dict[tuple, dict[str, Any]] = {}
    for url, observed_at, cookies in records:
        for c in cookies:
            k = (c["name"], c["domain"], c["path"])
            if k in out:
                if url not in out[k]["pages"]:
                    out[k]["pages"].append(url)
                continue
            out[k] = {**enrich(c, site, observed_at), "first_seen_on": url, "pages": [url]}
    return list(out.values())


def inventory(pre: list[dict[str, Any]], accept: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
    """Distinct cookies (by name and domain) from the pre-consent and accept passes."""
    out: dict[tuple, dict[str, Any]] = {}
    for seen_in, cookies in (("pre-consent", pre), ("accept", accept or [])):
        for c in cookies:
            k = (c["name"], c["domain"].lstrip("."))
            if k in out:
                if seen_in not in out[k]["seen_in"]:
                    out[k]["seen_in"].append(seen_in)
                continue
            out[k] = {key: c.get(key) for key in ("name", "domain", "provider", "purpose", "category", "duration",
                                                  "first_party", "category_source", "note", "first_seen_on")}
            out[k]["seen_in"] = [seen_in]
    return sorted(out.values(), key=lambda c: (CATEGORIES.index(c["category"]) if c["category"] else 9, c["name"]))


def profile_items(inv: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """``cookies[]`` items for legal/profile.yaml; unknown category / purpose left out so intake asks."""
    items: list[dict[str, Any]] = []
    seen: set[str] = set()
    for c in inv:
        if c["name"] in seen:
            continue
        seen.add(c["name"])
        item: dict[str, Any] = {"name": c["name"], "provider": c["provider"]}
        if c.get("purpose"):
            item["purpose"] = c["purpose"]
        if c.get("category"):
            item["category"] = c["category"]
        if c.get("duration"):
            item["duration"] = c["duration"]
        item["provenance"] = PROVENANCE
        items.append(item)
    return items


def merge_into_profile(profile: dict[str, Any], items: list[dict[str, Any]], manager_label: str | None) -> dict[str, Any]:
    """Pre-fill ``cookies[]`` (and ``consent.manager``) with what the crawl observed.

    Never overwrites the user's answers: if ``cookies`` came from anyone else (``user-provided``,
    ``assumption``…) every existing entry is kept and only cookies it doesn't name are appended;
    if it came from an earlier crawl, the earlier observed entries are replaced by this crawl's.
    """
    from lexlib import profile as prof

    prov = profile.setdefault(prof.PROVENANCE_KEY, {})
    existing = profile.get("cookies") if isinstance(profile.get("cookies"), list) else None
    changed: dict[str, Any] = {}
    if existing is None:
        if items:
            prof.set_field(profile, "cookies", items, PROVENANCE)
            changed["cookies"] = {"added": len(items), "kept": 0}
    else:
        ours = prov.get("cookies") == PROVENANCE
        kept = [c for c in existing if not (ours and isinstance(c, dict) and c.get("provenance") == PROVENANCE)]
        names = {c.get("name") for c in kept if isinstance(c, dict)}
        added = [i for i in items if i["name"] not in names]
        merged = kept + added
        if merged != existing:
            profile["cookies"] = merged
            if ours or not kept:
                prov["cookies"] = PROVENANCE
            changed["cookies"] = {"added": len(added), "kept": len(kept)}
    ours_or_unset = not prof.has_field(profile, "consent.manager") or prov.get("consent.manager") == PROVENANCE
    if manager_label and ours_or_unset and prof.get_field(profile, "consent.manager") != manager_label:
        prof.set_field(profile, "consent.manager", manager_label, PROVENANCE)
        changed["consent.manager"] = manager_label
    return changed
