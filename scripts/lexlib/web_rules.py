"""Detection rules for the web crawl (issue #6; issue #8 extends the tables).

- HOSTS: third-party request host -> vendor signal (``<category>.<vendor>``).
- COOKIES: cookie name -> vendor signal and/or cookie class.
- Link priority and unsafe-URL patterns used to order and guard the crawl.
- Form classification for ``forms.<kind>`` signals.

The crawl engine (crawl.py) only calls the functions at the bottom; extending
coverage means adding rows to the tables.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class HostRule:
    key: str  # signal key, e.g. "analytics.google_analytics"
    category: str  # analytics | advertising | payments | embeds | chat | ai | consent | newsletter | cdn | security
    vendor: str
    country: str | None = None  # processor location, used later for processors[] / transfers


# Matched against the request hostname and every parent domain ("a.b.c.com" -> "b.c.com" -> "c.com").
HOSTS: dict[str, HostRule] = {
    # analytics
    "google-analytics.com": HostRule("analytics.google_analytics", "analytics", "Google Analytics", "IE/US"),
    "analytics.google.com": HostRule("analytics.google_analytics", "analytics", "Google Analytics", "IE/US"),
    "googletagmanager.com": HostRule("analytics.google_tag_manager", "analytics", "Google Tag Manager", "IE/US"),
    "hotjar.com": HostRule("analytics.hotjar", "analytics", "Hotjar", "MT"),
    "hotjar.io": HostRule("analytics.hotjar", "analytics", "Hotjar", "MT"),
    "clarity.ms": HostRule("analytics.microsoft_clarity", "analytics", "Microsoft Clarity", "US"),
    # advertising
    "doubleclick.net": HostRule("advertising.google_ads", "advertising", "Google Ads", "IE/US"),
    "googleadservices.com": HostRule("advertising.google_ads", "advertising", "Google Ads", "IE/US"),
    "googlesyndication.com": HostRule("advertising.google_ads", "advertising", "Google Ads", "IE/US"),
    "connect.facebook.net": HostRule("advertising.meta_pixel", "advertising", "Meta Pixel", "IE/US"),
    "www.facebook.com": HostRule("advertising.meta_pixel", "advertising", "Meta Pixel", "IE/US"),
    "analytics.tiktok.com": HostRule("advertising.tiktok_pixel", "advertising", "TikTok Pixel", "IE/SG"),
    "snap.licdn.com": HostRule("advertising.linkedin_insight", "advertising", "LinkedIn Insight Tag", "IE/US"),
    "px.ads.linkedin.com": HostRule("advertising.linkedin_insight", "advertising", "LinkedIn Insight Tag", "IE/US"),
    "bat.bing.com": HostRule("advertising.microsoft_ads", "advertising", "Microsoft Advertising", "US"),
    "criteo.com": HostRule("advertising.criteo", "advertising", "Criteo", "FR"),
    "criteo.net": HostRule("advertising.criteo", "advertising", "Criteo", "FR"),
    # payments
    "js.stripe.com": HostRule("payments.stripe", "payments", "Stripe", "IE/US"),
    "api.stripe.com": HostRule("payments.stripe", "payments", "Stripe", "IE/US"),
    "stripe.network": HostRule("payments.stripe", "payments", "Stripe", "IE/US"),
    "paypal.com": HostRule("payments.paypal", "payments", "PayPal", "LU/US"),
    "paypalobjects.com": HostRule("payments.paypal", "payments", "PayPal", "LU/US"),
    "netopia-payments.com": HostRule("payments.netopia", "payments", "Netopia Payments", "RO"),
    "mobilpay.ro": HostRule("payments.netopia", "payments", "Netopia Payments", "RO"),
    "euplatesc.ro": HostRule("payments.euplatesc", "payments", "EuPlătesc", "RO"),
    # embeds / fonts (IP transfer to the provider)
    "fonts.googleapis.com": HostRule("embeds.google_fonts", "embeds", "Google Fonts", "US"),
    "fonts.gstatic.com": HostRule("embeds.google_fonts", "embeds", "Google Fonts", "US"),
    "maps.googleapis.com": HostRule("embeds.google_maps", "embeds", "Google Maps", "US"),
    "youtube.com": HostRule("embeds.youtube", "embeds", "YouTube", "IE/US"),
    "youtube-nocookie.com": HostRule("embeds.youtube", "embeds", "YouTube", "IE/US"),
    "ytimg.com": HostRule("embeds.youtube", "embeds", "YouTube", "IE/US"),
    "player.vimeo.com": HostRule("embeds.vimeo", "embeds", "Vimeo", "US"),
    # consent managers
    "cookiebot.com": HostRule("consent.cookiebot", "consent", "Cookiebot", "DK"),
    "cookielaw.org": HostRule("consent.onetrust", "consent", "OneTrust", "US"),
    "onetrust.com": HostRule("consent.onetrust", "consent", "OneTrust", "US"),
    "cookieyes.com": HostRule("consent.cookieyes", "consent", "CookieYes", "GB"),
    # chat
    "intercom.io": HostRule("chat.intercom", "chat", "Intercom", "US"),
    "tawk.to": HostRule("chat.tawk", "chat", "tawk.to", "US"),
    "crisp.chat": HostRule("chat.crisp", "chat", "Crisp", "FR"),
    "driftt.com": HostRule("chat.drift", "chat", "Drift", "US"),
    "tidio.co": HostRule("chat.tidio", "chat", "Tidio", "PL/US?"),
    "zopim.com": HostRule("chat.zendesk", "chat", "Zendesk Chat", "US"),
    "zdassets.com": HostRule("chat.zendesk", "chat", "Zendesk", "US"),
    "livechatinc.com": HostRule("chat.livechat", "chat", "LiveChat", "PL/US?"),
    # AI assistants / chatbots (CK-21)
    "chatbase.co": HostRule("ai.chatbase", "ai", "Chatbase", "US?"),
    "botpress.cloud": HostRule("ai.botpress", "ai", "Botpress", "CA"),
    "voiceflow.com": HostRule("ai.voiceflow", "ai", "Voiceflow", "CA"),
    "landbot.io": HostRule("ai.landbot", "ai", "Landbot", "ES"),
    # newsletter / e-mail marketing
    "list-manage.com": HostRule("newsletter.mailchimp", "newsletter", "Mailchimp", "US"),
    "chimpstatic.com": HostRule("newsletter.mailchimp", "newsletter", "Mailchimp", "US"),
    "mailerlite.com": HostRule("newsletter.mailerlite", "newsletter", "MailerLite", "LT"),
    "klaviyo.com": HostRule("newsletter.klaviyo", "newsletter", "Klaviyo", "US"),
    "brevo.com": HostRule("newsletter.brevo", "newsletter", "Brevo", "FR"),
    "sibautomation.com": HostRule("newsletter.brevo", "newsletter", "Brevo", "FR"),
    # security / CDN
    "recaptcha.net": HostRule("security.recaptcha", "security", "Google reCAPTCHA", "US"),
    "hcaptcha.com": HostRule("security.hcaptcha", "security", "hCaptcha", "US"),
    "cdnjs.cloudflare.com": HostRule("cdn.cloudflare", "cdn", "Cloudflare", "US"),
    "cdn.jsdelivr.net": HostRule("cdn.jsdelivr", "cdn", "jsDelivr", "PL/US"),
    "unpkg.com": HostRule("cdn.unpkg", "cdn", "unpkg (Cloudflare)", "US"),
}


@dataclass(frozen=True)
class CookieRule:
    pattern: str  # regex on the cookie name
    cookie_class: str  # necessary | analytics | advertising | functional
    vendor_key: str | None = None  # a HOSTS key whose rule this cookie also evidences


COOKIES: list[CookieRule] = [
    CookieRule(r"^(_ga($|_)|_gid$|_gat)", "analytics", "google-analytics.com"),
    CookieRule(r"^(_gcl_|IDE$|test_cookie$|__gads|__gpi)", "advertising", "doubleclick.net"),
    CookieRule(r"^(_fbp|_fbc|fr)$", "advertising", "connect.facebook.net"),
    CookieRule(r"^_hj", "analytics", "hotjar.com"),
    CookieRule(r"^(_clck|_clsk|CLID|MUID)$", "analytics", "clarity.ms"),
    CookieRule(r"^(_ttp|_tt_enable_cookie)$", "advertising", "analytics.tiktok.com"),
    CookieRule(r"^(li_|bcookie|lidc|UserMatchHistory|AnalyticsSyncHistory)", "advertising", "snap.licdn.com"),
    CookieRule(r"^(_uetsid|_uetvid)$", "advertising", "bat.bing.com"),
    CookieRule(r"^(__stripe_mid|__stripe_sid)$", "necessary", "js.stripe.com"),
    # consent-state cookies are necessary by definition
    CookieRule(r"^(CookieConsent|OptanonConsent|OptanonAlertBoxClosed|cookieyes-consent|cmplz_|cookielawinfo|"
               r"euconsent|borlabs-cookie)", "necessary"),
    # sessions, CSRF, load balancers, bot protection, carts
    CookieRule(r"^(PHPSESSID|JSESSIONID|ASP\.NET_SessionId|laravel_session|XSRF-TOKEN|csrftoken|_csrf|sessionid|"
               r"session|connect\.sid|__Host-|__Secure-|__cf_bm|cf_clearance|_cfuvid|AWSALB|AWSALBCORS|"
               r"wp_woocommerce_session_|woocommerce_|wordpress_|wp-settings|PrestaShop-|frontend$|form_key$)",
               "necessary"),
]

# cookie class implied by a host rule's category, for cookies set by a known third-party domain
_CLASS_BY_CATEGORY = {"analytics": "analytics", "advertising": "advertising", "consent": "necessary",
                      "security": "necessary", "payments": "necessary"}


# --- helpers -----------------------------------------------------------------------------------

def norm(text: str) -> str:
    """Lowercase, strip diacritics, turn URL separators into spaces: 'Politică-Cookies' -> 'politica cookies'."""
    t = re.sub(r"([a-z])([A-Z])", r"\1 \2", text or "")  # camelCase paths: termeniSiConditii
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[\s\-_/.+%?=&#:]+", " ", t).strip()


def site_host(host: str | None) -> str:
    """Host used for the same-site comparison: lowercase, no port, no leading 'www.'."""
    h = (host or "").lower().split(":")[0].rstrip(".")
    return h[4:] if h.startswith("www.") else h


def same_site(host_a: str | None, host_b: str | None) -> bool:
    """Crawl scope: the same host, www. and apex treated as one."""
    return bool(host_a) and site_host(host_a) == site_host(host_b)


def first_party(host: str | None, site: str | None) -> bool:
    """Requests and cookies: the site's own host or one of its subdomains (cdn.site.ro)."""
    h, s = site_host(host), site_host(site)
    return bool(h) and (h == s or h.endswith("." + s))


def lookup_host(host: str) -> HostRule | None:
    h = (host or "").lower().split(":")[0]
    parts = h.split(".")
    for i in range(len(parts)):
        rule = HOSTS.get(".".join(parts[i:]))
        if rule:
            return rule
    return None


def classify_cookie(name: str, domain: str, first_party: bool) -> tuple[str, HostRule | None]:
    """Return (cookie class, vendor rule or None). Class: necessary|analytics|advertising|functional|unclassified."""
    for rule in COOKIES:
        if re.search(rule.pattern, name):
            return rule.cookie_class, HOSTS.get(rule.vendor_key) if rule.vendor_key else None
    if not first_party:
        vendor = lookup_host(domain.lstrip("."))
        if vendor:
            return _CLASS_BY_CATEGORY.get(vendor.category, "functional"), vendor
    return "unclassified", None


# --- crawl ordering and guards -----------------------------------------------------------------

# Lower rank = visited earlier. Legal pages come from lexlib.legal_pages; footer links rank next.
RANK_LEGAL, RANK_FOOTER, RANK_OTHER = 0, 1, 9
PRIORITY: list[tuple[int, str, re.Pattern[str]]] = [
    (2, "contact", re.compile(r"\bcontact|contacteaza|\bsuport\b|\bsupport\b|asistenta clienti|customer service")),
    (3, "signup", re.compile(r"regist|sign ?up|inregistr|creeaza (un )?cont|cont nou|create (an )?account|my account|"
                             r"contul meu|\bcont\b|\baccount\b|autentific|\blog ?in\b|sign ?in|newsletter|abonare")),
    (4, "cart", re.compile(r"\bcart\b|\bcos\b|cosul|cos de cumparaturi|basket|shopping bag")),
    (5, "checkout", re.compile(r"checkout|finalizare|finalizeaza|\bplata\b|\bcomanda\b|place order")),
]

# Never follow these: they change server state (cart, session) even over GET.
UNSAFE_URL = re.compile(
    r"add[-_]?to[-_]?cart|adauga[-_]?(in[-_]?)?cos|/cart/(add|clear|change|update|remove)|[?&](add|add-to-cart|action|"
    r"remove_item|removeitem|empty[-_]?cart)=|logout|log-out|sign-?out|delogare|deconectare|/wp-login\.php|"
    r"buy[-_]?now|cumpara[-_]?acum|unsubscribe|dezabonare", re.I)

NON_HTML_EXT = re.compile(
    r"\.(pdf|jpe?g|png|gif|svg|webp|avif|ico|zip|rar|7z|gz|docx?|xlsx?|pptx?|odt|csv|mp[34]|avi|mov|webm|"
    r"css|js|mjs|json|xml|txt|woff2?|ttf|eot|exe|dmg|apk)$", re.I)


# --- forms ---------------------------------------------------------------------------------------

PERSONAL_TYPES = {"email", "tel", "password"}
PERSONAL_NAME = re.compile(r"e ?mail|phone|telefon|\bname\b|\bnume\b|prenume|first ?name|last ?name|adresa|address|"
                           r"\bcnp\b|\bcity\b|oras|judet|postal|zip|birth|nastere")
FORM_KINDS: list[tuple[str, re.Pattern[str]]] = [
    ("newsletter", re.compile(r"newsletter|subscribe|\babon(are|ez|eaz|ati|ament)")),
    ("registration", re.compile(r"regist|sign ?up|creeaza (un )?cont|inregistr|create (an )?account|cont nou")),
    ("login", re.compile(r"log ?in|sign ?in|autentific")),
    ("checkout", re.compile(r"checkout|billing|facturare|livrare|shipping|finalizeaz|plaseaza comanda|place order")),
    ("contact", re.compile(r"contact|message|mesaj|intrebare|question")),
]


# hidden textareas that CAPTCHA widgets add to the form they protect (reCAPTCHA, hCaptcha, Turnstile)
CAPTCHA_FIELD = re.compile(r"^(g-recaptcha|h-captcha|cf-turnstile)-response$")


def classify_form(form: dict[str, Any], page_url: str) -> tuple[str, bool]:
    """Return (kind, collects_personal_data) for a form record captured by the crawler."""
    fields = [f for f in form.get("fields", []) if f.get("type") not in ("hidden", "submit", "button", "reset", "image")
              and not CAPTCHA_FIELD.match(f.get("name") or "")]
    types = [f.get("type") or f.get("tag") for f in fields]
    blob = norm(" ".join([form.get("id", ""), form.get("name", ""), form.get("class", ""), form.get("action", ""),
                          " ".join(form.get("submit_texts", [])), form.get("text", "")[:300]]
                         + [f.get("name", "") + " " + f.get("label", "") for f in fields]))
    personal = any(t in PERSONAL_TYPES or t == "textarea" for t in types) or any(
        PERSONAL_NAME.search(norm(f.get("name", "") + " " + f.get("label", ""))) for f in fields)
    if "search" in types or (not personal and all(norm(f.get("name", "")) in ("q", "s", "search", "query", "cauta",
                                                                              "term", "keyword") for f in fields)):
        return "search", False
    passwords = types.count("password")
    if passwords >= 2:
        return "registration", True
    visible = [t for t in types if t not in ("checkbox", "radio")]
    for text in (blob, norm(page_url)):  # the form's own words first, the page URL as a fallback
        for kind, rx in FORM_KINDS:
            if not rx.search(text):
                continue
            if kind == "newsletter" and (len(visible) > 4 or "textarea" in types or passwords):
                continue  # e.g. a contact form with a newsletter opt-in box
            if kind == "login" and not passwords:
                continue
            if text is not blob and not personal:
                continue
            return kind, personal or kind in ("registration", "login", "newsletter")
    if passwords:
        return "login", True
    if "textarea" in types:
        return "contact", True
    return "other", personal
