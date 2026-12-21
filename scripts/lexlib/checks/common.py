"""Helpers shared by the website checks CK-09 … CK-23 (no checks are registered here)."""

from __future__ import annotations

import re
import unicodedata
from typing import Any
from urllib.parse import unquote, urlsplit

from lexlib import legal_pages, web_rules
from lexlib.checks import CheckInput
from lexlib.signals import Evidence

MAX_EV = 20
norm = web_rules.norm

ADD_TO_CART = re.compile(r"\badauga (in|in cos|la cos|in cosul)\b|\badauga produsul\b|\badd to (cart|basket|bag)\b|"
                         r"\bcumpara (acum|produsul)\b|\bbuy now\b|\bcomanda acum\b|\bin cos\b")
SHOP_SIGNALS = ("forms.checkout", "legal_page.terms_of_sale", "legal_page.returns", "legal_page.withdrawal",
                "legal_page.shipping")


def fold(text: str | None) -> str:
    """Lowercase without diacritics, punctuation kept (unlike ``norm``): 'J40/372/2002' stays parseable."""
    t = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in t if not unicodedata.combining(c)).lower()


def shot(where: str, path: str | None, what: str) -> list[Evidence]:
    return [Evidence("screenshot", where, {"path": path, "shows": what})] if path else []


def page_types(p: dict[str, Any]) -> list[str]:
    """Legal page types of a crawled page itself (URL path, and its heading when reached as a legal link)."""
    texts = [unquote(urlsplit(p["url"]).path)]
    if (p.get("priority") or {}).get("reason", "").startswith("legal"):
        texts.append(p.get("h1") or p.get("title") or "")
    return legal_pages.classify(*texts)


def footer_types(p: dict[str, Any]) -> set[str]:
    """Legal page types linked from a page's footer, plus the page's own types (a page never links itself)."""
    found = {t for link in p.get("legal_links") or [] if link.get("in_footer") for t in link.get("types") or []}
    return found | set(page_types(p))


def page_text(p: dict[str, Any]) -> str:
    return " ".join(x for x in (p.get("text") or "", p.get("footer_text") or "") if x)


def signal_keys(inp: CheckInput) -> set[str]:
    return {s["key"] for s in inp.signals}


def legal_types_found(inp: CheckInput) -> set[str]:
    """Every legal page type seen: visited or linked (same as the legal_page.* signals)."""
    types = {k.split(".", 1)[1] for k in signal_keys(inp) if k.startswith("legal_page.")}
    for p in inp.pages:
        types |= set(page_types(p))
        types |= {t for link in p.get("legal_links") or [] for t in link.get("types") or []}
    return types


def shop_evidence(inp: CheckInput) -> list[Evidence]:
    """Signs that the site sells online to consumers (cart, checkout, add-to-cart, payments, sales terms)."""
    ev: list[Evidence] = []
    for p in inp.pages:
        reason = (p.get("priority") or {}).get("reason", "")
        if reason in ("cart", "checkout"):
            ev.append(Evidence("url", p["url"], {"sign": f"{reason} page"}))
        for b in p.get("buttons") or []:
            if ADD_TO_CART.search(norm(b.get("text") or "")):
                ev.append(Evidence("html", p["url"], {"sign": "add-to-cart control", "text": b["text"]}))
                break
    for s in inp.meta.get("skipped") or []:
        if s.get("reason", "").startswith("unsafe") and re.search(r"cart|cos", s.get("url", ""), re.I):
            ev.append(Evidence("url", s["url"], {"sign": "add-to-cart link (not followed)"}))
            break
    for s in inp.signals:
        if s["key"] in SHOP_SIGNALS or s["key"].startswith("payments."):
            loc = (s.get("evidence") or [{}])[0].get("location") or ""
            ev.append(Evidence("url", loc, {"sign": f"signal {s['key']}"}))
    return ev[:6]


ACCOUNT_TEXT = re.compile(r"^(contul meu|contul tau|intra(ti)? in cont|autentific(are|a-te|ati-va)|conectare|"
                          r"log ?in|sign ?in|my account|cont nou|creeaza cont)\b")
ACCOUNT_PATH = re.compile(r"/(user/login|login|signin|sign-in|account|my-account|contul-meu|cont|autentificare)$")


def has_account_area(inp: CheckInput) -> bool:
    """A login or account area exists: a login/registration form, a signup page, or a link to the account."""
    keys = signal_keys(inp)
    if {"forms.login", "forms.registration"} & keys or any(
            (p.get("priority") or {}).get("reason") == "signup" for p in inp.pages):
        return True
    return any(ACCOUNT_TEXT.search(norm(b.get("text") or ""))
               or ACCOUNT_PATH.search(urlsplit(b.get("href") or "").path.rstrip("/"))
               for p in inp.pages for b in p.get("buttons") or [])


def home(inp: CheckInput) -> dict[str, Any]:
    return inp.pages[0]
