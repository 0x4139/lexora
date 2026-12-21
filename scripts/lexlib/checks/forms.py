"""CK-16 (consent hygiene of forms) and CK-17 (where and how forms are posted).

Input: ``web_meta.pages[*].forms`` from the pre-consent pass — fields with type, name, label
and ``checked`` state, ``action`` (absolute; ``action_attr`` false when the form has none, i.e.
it is usually sent by script), ``method``, and the form's surroundings: ``near_links`` /
``near_text`` (the smallest enclosing block under 1500 characters). Forms are never submitted.
Search and login forms are left out; forms inside third-party iframes are not inspected.
"""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import unquote, urlsplit

from lexlib import legal_pages, web_rules
from lexlib.checks import CheckInput, CheckResult, check, result
from lexlib.checks.common import MAX_EV, norm, shot
from lexlib.signals import Evidence

MARKETING = re.compile(r"newsletter|marketing|\boferte?\b|ofertel|promot|promo\b|\babon(are|ez|eaz|ati|ament)|"
                       r"comunicar\w* (comerciale|de marketing)|noutat|reclam|publicitar|\bsms\b|"
                       r"\bnews\b|special offers|promotional")
TERMS = re.compile(r"termen|conditii|\bterms\b|regulament|\bt ?c\b")
PRIVACY_TEXT = re.compile(r"confidentialitat|date(le|lor)? (cu caracter )?personal|prelucr\w* (a )?datelor|\bgdpr\b|"
                          r"\bprivacy\b|data protection|personal data")
SKIP_KINDS = ("search", "login")


def personal_forms(inp: CheckInput) -> list[tuple[dict[str, Any], dict[str, Any], list[str]]]:
    """(first page, form, all pages) for each distinct form that collects personal data."""
    out: dict[tuple, tuple[dict[str, Any], dict[str, Any], list[str]]] = {}
    for p in inp.pages:
        for f in p.get("forms") or []:
            if not f.get("personal_data") or f.get("kind") in SKIP_KINDS:
                continue
            names = tuple(x.get("name") for x in f.get("fields") or [] if x.get("type") not in ("hidden", "submit"))
            key = (f.get("kind"), urlsplit(f.get("action") or "").path, names)
            if key in out:
                out[key][2].append(p["url"])
            else:
                out[key] = (p, f, [p["url"]])
    return list(out.values())


def _form_ref(f: dict[str, Any]) -> str:
    ident = f"#{f['id']}" if f.get("id") else (f".{f['class'].split()[0]}" if f.get("class") else f"[{f.get('index', 0)}]")
    return f"{f.get('kind')} form {ident}"


def _privacy_link(f: dict[str, Any]) -> dict[str, Any] | None:
    """A privacy-policy link inside the form (e.g. in a checkbox label) or in the block around it."""
    for link in f.get("near_links") or []:
        if "privacy_policy" in legal_pages.classify(link.get("text") or "", unquote(urlsplit(link.get("href") or "").path)):
            return link
    return None


@check("CK-16")
def form_consent(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-16", "inconclusive", "no page could be crawled")
    forms = personal_forms(inp)
    if not forms:
        return result("CK-16", "not_applicable", f"no form collecting personal data on the {len(inp.pages)} crawled "
                                                 "pages (search/login forms and forms inside third-party frames "
                                                 "are not inspected)")
    fails: list[Evidence] = []
    doubts: list[Evidence] = []
    ok: list[Evidence] = []
    problems: list[str] = []
    doubt_notes: list[str] = []
    for p, f, pages in forms:
        ref = _form_ref(f)
        base = {"form": ref, "action": f.get("action"), "pages": pages[:5]}
        bad = False
        boxes = [x for x in f.get("fields") or [] if x.get("type") == "checkbox"]
        for b in boxes:
            label = norm(f"{b.get('label')} {b.get('name')}")
            if MARKETING.search(label) and TERMS.search(label) and re.search(r"\baccept|\bsunt de acord|\bagree", label):
                fails.append(Evidence("form", p["url"], {**base, "checkbox": b.get("name"), "label": b.get("label"),
                                                        "checked": b.get("checked"),
                                                        "issue": "marketing consent bundled with accepting the terms"}))
                problems.append(f"marketing consent bundled with the terms in the {ref} on {p['url']}")
                bad = True
            elif MARKETING.search(label) and b.get("checked"):
                fails.append(Evidence("form", p["url"], {**base, "checkbox": b.get("name"), "label": b.get("label"),
                                                        "checked": True, "issue": "pre-ticked marketing/newsletter consent"}))
                problems.append(f"pre-ticked „{(b.get('label') or b.get('name'))[:60]}” in the {ref} on {p['url']}")
                bad = True
        link = _privacy_link(f)
        if link:
            ok.append(Evidence("form", p["url"], {**base, "privacy_link": link.get("href"), "privacy_link_text": link.get("text")}))
        elif PRIVACY_TEXT.search(norm(f"{f.get('near_text')} {' '.join(x.get('label') or '' for x in boxes)}")):
            doubts.append(Evidence("form", p["url"], {**base, "issue": "privacy information mentioned near the form, "
                                                                       "but no link to the privacy policy recognised",
                                                     "near_text": (f.get("near_text") or "")[:300]}))
            doubt_notes.append(f"the {ref} on {p['url']} mentions data protection but links no privacy policy")
        else:
            fails.append(Evidence("form", p["url"], {**base, "issue": "no privacy information or link near the form",
                                                    "near_text": (f.get("near_text") or "")[:300],
                                                    "fields": [x.get("name") for x in f.get("fields") or []][:12]}))
            problems.append(f"no privacy policy link near the {ref} on {p['url']}")
            bad = True
        if bad and p.get("screenshot") and not any(e.type == "screenshot" and e.location == p["url"] for e in fails):
            fails += shot(p["url"], p.get("screenshot"), f"page with the {ref}")
    if fails:
        return result("CK-16", "fail", "; ".join(problems + doubt_notes), (fails + doubts)[:MAX_EV])
    if doubts:
        return result("CK-16", "inconclusive", "; ".join(doubt_notes), (doubts + ok)[:MAX_EV])
    return result("CK-16", "pass", f"{len(forms)} form(s) collecting personal data: privacy policy linked next to each, "
                                   "no pre-ticked or bundled marketing consent", ok[:MAX_EV])


@check("CK-17")
def form_transport(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-17", "inconclusive", "no page could be crawled")
    forms = personal_forms(inp)
    if not forms:
        return result("CK-17", "not_applicable", f"no form collecting personal data on the {len(inp.pages)} crawled pages")
    site = urlsplit(inp.meta.get("start_url") or inp.pages[0]["url"]).hostname
    insecure: list[Evidence] = []
    ev: list[Evidence] = []
    third: list[str] = []
    scripted = 0
    for p, f, pages in forms:
        action = f.get("action") or p["url"]
        u = urlsplit(action)
        page_https = p["url"].startswith("https://")
        by_script = f.get("action_attr") is False
        scripted += by_script
        first = web_rules.first_party(u.hostname, site)
        vendor = None if first else web_rules.lookup_host(u.hostname or "")
        detail = {"form": _form_ref(f), "method": f.get("method"), "action": action, "pages": pages[:5],
                  "destination": "first-party" if first else "third-party",
                  **({"vendor": vendor.vendor, "country": vendor.country} if vendor else {}),
                  **({"note": "no action attribute: probably sent by script, destination not visible"} if by_script else {})}
        if u.scheme == "http" or not page_https:
            insecure.append(Evidence("form", p["url"], {**detail, "issue": "personal data sent over plain HTTP"
                                                        if u.scheme == "http" else "form on a plain-HTTP page"}))
        else:
            ev.append(Evidence("form", p["url"], detail))
        if not first:
            third.append(f"{u.hostname} ({vendor.vendor})" if vendor else f"{u.hostname} (unknown processor)")
    dest = (f"; third-party destinations: {', '.join(sorted(set(third)))} (a processor: check the DPA, GDPR art. 28)"
            if third else "; all first-party")
    if insecure:
        return result("CK-17", "fail", f"{len(insecure)} form(s) with personal data not protected by HTTPS "
                                       f"(e.g. {insecure[0].detail['form']} on {insecure[0].location})" + dest,
                      (insecure + ev)[:MAX_EV])
    note = f"; {scripted} sent by script (destination not visible)" if scripted else ""
    return result("CK-17", "pass", f"{len(forms)} form(s) with personal data posted over HTTPS" + dest + note, ev[:MAX_EV])
