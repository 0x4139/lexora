"""CK-13: company identification on the site (Legea 365/2002 art. 5), compared with ANAF.

Reads the text of the crawled pages (``pages[*].text`` and ``footer_text``) and finds the CUI /
CIF, the trade-register number (old ``J40/372/2002`` and new ``J2002000372404`` formats, also
inside an EUID), a contact e-mail, a labelled registered-office address, and whether the
company name appears. Compared with ``company.*`` in ``legal/profile.yaml`` (stored by
``anaf.py``); each field is a match, a mismatch (the site shows a different value) or missing.
Without ANAF data in the profile the values are reported, not compared (``inconclusive``):
run ``anaf.py`` and then ``crawl.py --recheck``.
"""

from __future__ import annotations

import re
from typing import Any

from lexlib.checks import CheckInput, CheckResult, check, result
from lexlib.checks.common import MAX_EV, fold, home, norm, page_text, shot
from lexlib.signals import Evidence

CUI = re.compile(r"\b(?:c\.?\s?u\.?\s?i\.?|c\.?\s?i\.?\s?f\.?|cod(?: unic)?(?: de)? (?:inregistrare|identificare)(?: fiscala)?|"
                 r"cod fiscal|vat(?: no\.?| number| id)?|cod tva|nr\.? (?:de )?inregistrare fiscala)\s*(?:nr\.?)?\s*[:.\-]?\s*"
                 r"(ro\s?)?(\d{2,10})\b")
VAT_ID = re.compile(r"\bro\s?(\d{6,10})\b")
REG_OLD = re.compile(r"\b([jfc])\s?(\d{1,2})\s?/\s?(\d{1,8})\s?/\s?(\d{4})\b")
REG_NEW = re.compile(r"\b([jfc])\s?(\d{4})(\d{6})(\d{2,3})\b")
EMAIL = re.compile(r"[a-z0-9._%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}")
ADDRESS_LABEL = re.compile(r"\b(?:sediu(?:l)?(?: social)?|adresa(?: sediului| sediu| de corespondenta)?|"
                           r"registered (?:office|address)|head office)\s*[:\-]\s*(.{10,160}?)(?:\||\n|$|;|\bcui\b|"
                           r"\bc\.u\.i|\bj\d|\be-?mail|\btel)")
STREET_PREFIX = {"str", "strada", "sos", "soseaua", "bd", "bdul", "b", "dul", "bulevardul", "calea", "aleea", "piata",
                 "splaiul", "intrarea", "drumul", "sat", "comuna", "nr", "numarul"}
LEGAL_FORMS = {"sc", "srl", "sa", "pfa", "ii", "if", "snc", "scs", "sca", "s", "r", "l", "a", "ltd", "srl-d", "d"}


def parse_reg(value: str) -> tuple[str, int, int, int | None] | None:
    """('j', year, number, county) from either trade-register format; None if neither parses."""
    v = fold(value).replace(" ", "")
    m = REG_OLD.search(v)
    if m:
        return m.group(1), int(m.group(4)), int(m.group(3)), int(m.group(2))
    m = REG_NEW.search(v)
    if m:
        return m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)[:2])
    return None


def same_reg(a: str, b: str) -> bool:
    pa, pb = parse_reg(a), parse_reg(b)
    if pa and pb:
        return pa[:3] == pb[:3] and (pa[3] is None or pb[3] is None or pa[3] == pb[3])
    return re.sub(r"\W", "", fold(a)) == re.sub(r"\W", "", fold(b))


def _cui(value: Any) -> str:
    return re.sub(r"\D", "", str(value or "")).lstrip("0")


def extract(text: str) -> dict[str, list[str]]:
    t = fold(text)
    cuis = [m.group(2) for m in CUI.finditer(t)] + [m.group(1) for m in VAT_ID.finditer(t)]
    regs = [m.group(0) for m in REG_OLD.finditer(t)] + [m.group(0) for m in REG_NEW.finditer(t)]
    addresses = [m.group(1).strip(" ,") for m in ADDRESS_LABEL.finditer(t)]
    return {"cui": list(dict.fromkeys(_cui(c) for c in cuis)), "reg_com": list(dict.fromkeys(r.upper() for r in regs)),
            "email": list(dict.fromkeys(EMAIL.findall(t))), "address": list(dict.fromkeys(addresses))}


def street_key(address: str) -> tuple[list[str], str | None]:
    """Distinctive street words and the street number of an ANAF address ('Șos. Virtuții, nr. 148, …')."""
    parts = [x.strip() for x in fold(address).split(",") if x.strip()]
    if not parts:
        return [], None
    words = [w for w in norm(parts[0]).split() if w not in STREET_PREFIX and not w.isdigit()]
    m = re.search(r"\bnr\.?\s*(\d+[a-z]?)\b", fold(address)) or re.search(r"\b(\d+[a-z]?)\b", parts[0])
    return words, (m.group(1) if m else None)


def address_on_site(address: str, text: str) -> bool:
    words, number = street_key(address)
    if not words:
        return False
    t = norm(text)
    for m in re.finditer(r"\b" + re.escape(" ".join(words)) + r"\b", t):
        if number is None or re.search(r"\b" + re.escape(number) + r"\b", t[m.end(): m.end() + 40]):
            return True
    return False


def name_on_site(name: str, text: str) -> bool:
    words = [w for w in norm(name).split() if w not in LEGAL_FORMS]
    return bool(words) and re.search(r"\b" + re.escape(" ".join(words)) + r"\b", norm(text)) is not None


@check("CK-13")
def company_identification(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-13", "inconclusive", "no page could be crawled")
    found: dict[str, dict[str, str]] = {"cui": {}, "reg_com": {}, "email": {}, "address": {}}  # value -> first page
    texts: list[tuple[dict[str, Any], str]] = []
    for p in inp.pages:
        text = page_text(p)
        texts.append((p, text))
        for k, values in extract(text).items():
            for v in values:
                found[k].setdefault(v, p["url"])
    company = (inp.profile or {}).get("company") or {}
    anaf = {k: company.get(k) for k in ("legal_name", "cui", "reg_com", "address")} if company.get("cui") else {}
    labels = {"legal_name": "company name", "cui": "CUI", "reg_com": "trade-register number (J)",
              "address": "registered office", "email": "contact e-mail"}
    status: dict[str, str] = {}
    ev: list[Evidence] = []

    def add(field: str, st: str, location: str, **detail: Any) -> None:
        status[field] = st
        ev.append(Evidence("html", location, {"field": field, "status": st, **detail}))

    start = home(inp)["url"]
    first_page = lambda d: next(iter(d.values()), start)  # noqa: E731
    # CUI
    on_site = list(found["cui"])
    if anaf.get("cui"):
        want = _cui(anaf["cui"])
        if want in found["cui"]:
            add("cui", "match", found["cui"][want], on_site=want, anaf=want)
        elif on_site:
            add("cui", "mismatch", first_page(found["cui"]), on_site=on_site[:5], anaf=want)
        else:
            add("cui", "missing", start, anaf=want)
    elif on_site:
        add("cui", "found", first_page(found["cui"]), on_site=on_site[:5])
    else:
        add("cui", "missing", start)
    # trade-register number
    regs = list(found["reg_com"])
    if anaf.get("reg_com"):
        hit = next((r for r in regs if same_reg(r, anaf["reg_com"])), None)
        if hit:
            add("reg_com", "match", found["reg_com"][hit], on_site=hit, anaf=anaf["reg_com"])
        elif regs:
            add("reg_com", "mismatch", first_page(found["reg_com"]), on_site=regs[:5], anaf=anaf["reg_com"])
        else:
            add("reg_com", "missing", start, anaf=anaf["reg_com"])
    elif regs:
        add("reg_com", "found", first_page(found["reg_com"]), on_site=regs[:5])
    else:
        add("reg_com", "missing", start)
    # registered office
    labelled = list(found["address"])
    if anaf.get("address"):
        where = next((p["url"] for p, t in texts if address_on_site(anaf["address"], t)), None)
        if where:
            add("address", "match", where, anaf=anaf["address"])
        elif labelled:
            add("address", "mismatch", first_page(found["address"]), on_site=labelled[:3], anaf=anaf["address"],
                note="if this is a shop or correspondence address, the registered office must be shown too")
        else:
            add("address", "missing", start, anaf=anaf["address"])
    elif labelled:
        add("address", "found", first_page(found["address"]), on_site=labelled[:3])
    else:
        add("address", "missing", start)
    # company name (only comparable with ANAF)
    if anaf.get("legal_name"):
        where = next((p["url"] for p, t in texts if name_on_site(anaf["legal_name"], t)), None)
        if where:
            add("legal_name", "match", where, anaf=anaf["legal_name"])
        else:
            add("legal_name", "missing", start, anaf=anaf["legal_name"],
                note="the ANAF name does not appear on the crawled pages")
    # contact e-mail
    if found["email"]:
        add("email", "found", first_page(found["email"]), on_site=list(found["email"])[:5])
    else:
        add("email", "missing", start)

    mismatch = [f for f, s in status.items() if s == "mismatch"]
    missing = [f for f, s in status.items() if s == "missing"]
    shots = shot(start, inp.pages[0].get("screenshot"), "start page")
    if mismatch or missing:
        parts = []
        if mismatch:
            by_field = {e.detail["field"]: e.detail for e in ev}
            parts.append("differs from ANAF: " + ", ".join(
                f"{labels[f]} (site: {'; '.join(map(str, by_field[f]['on_site']))[:80]}, ANAF: {by_field[f]['anaf']})"
                for f in mismatch))
        if missing:
            parts.append("not found on the crawled pages: " + ", ".join(labels[f] for f in missing))
        return result("CK-13", "fail", "company identification incomplete or wrong — " + "; ".join(parts),
                      (ev + shots)[:MAX_EV])
    if not anaf:
        return result("CK-13", "inconclusive", "CUI, trade-register number, registered office and e-mail found on the "
                                               "site but not compared with ANAF (no company data in profile.yaml: run "
                                               "anaf.py, then crawl.py --recheck)", ev[:MAX_EV])
    return result("CK-13", "pass", "name, CUI, trade-register number and registered office match ANAF; contact "
                                   "e-mail shown", ev[:MAX_EV])
