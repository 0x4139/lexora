"""CK-09: third-party hosts mapped to vendor and country; transfers outside the EEA.

Input: ``web_meta.third_party_hosts`` (every third-party host contacted in the pre-consent and
accept passes, with ``vendor`` / ``country`` from ``web_rules.HOSTS``), and the text of the
crawled privacy / cookie policy pages. A country such as ``IE/US`` means an EU entity of a
group that also processes in the US, so it counts as a possible transfer.

- ``pass``: every host is mapped to a vendor located in the EEA;
- ``fail``: data goes to vendors outside the EEA and the crawled privacy / cookie policy never
  mentions transfers outside the EEA (GDPR art. 13(1)(f));
- ``inconclusive``: hosts with an unknown vendor/country, or transfers the policy may cover
  (it mentions third-country transfers: check it names these vendors and the safeguard);
- ``not_applicable``: no third-party host was contacted.

The evidence lists vendor and country per host: they are the candidates for ``processors[]``.
"""

from __future__ import annotations

import re
from typing import Any

from lexlib.checks import CheckInput, CheckResult, check, result
from lexlib.checks.common import MAX_EV, norm, page_text, page_types
from lexlib.signals import Evidence

EEA = {"AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "EL", "HU", "IE", "IT", "LV", "LT",
       "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE", "IS", "LI", "NO"}
# Commission adequacy decisions (GDPR art. 45); US only for organisations certified under the EU-US DPF.
ADEQUACY = {"AD", "AR", "CA", "FO", "GG", "IL", "IM", "JP", "JE", "NZ", "KR", "CH", "GB", "UY", "US"}
TRANSFER_TEXT = re.compile(
    r"tar(a|i|ile) terte?|in afara (see|spatiului economic european|uniunii europene|ue\b)|"
    r"transfer\w*( \w+){0,12} (sua|statele unite|tari terte|in afara)|\bsua\b|statele unite|"
    r"clauze(le)? contractuale standard|standard contractual clauses|data privacy framework|\bdpf\b|"
    r"decizi\w* (\w+ )?(de )?(caracter )?adecvat|adequacy decision|third countr|outside the (eea|european|eu\b)")


def countries(value: str | None) -> list[str]:
    return [c.strip().upper().rstrip("?") for c in re.split(r"[/,; ]+", value or "") if c.strip()]


def _hosts(inp: CheckInput) -> list[dict[str, Any]]:
    agg = inp.meta.get("third_party_hosts")
    if agg is not None:
        return agg
    out: dict[str, dict[str, Any]] = {}
    for p in inp.pages:
        for h in p.get("third_party_requests") or []:
            out.setdefault(h["host"], {**h, "pages": [], "passes": ["pre-consent"]})["pages"].append(p["url"])
    return list(out.values())


@check("CK-09")
def third_party_transfers(inp: CheckInput) -> CheckResult:
    if not inp.pages:
        return result("CK-09", "inconclusive", "no page could be crawled")
    hosts = _hosts(inp)
    if not hosts:
        return result("CK-09", "not_applicable", f"no third-party host contacted on the {len(inp.pages)} crawled pages "
                                                 "(before consent or after accepting)")
    ev: list[Evidence] = []
    unknown, transfers, eea = [], [], []
    for h in sorted(hosts, key=lambda x: x["host"]):
        cs = countries(h.get("country"))
        outside = [c for c in cs if c not in EEA]
        where = (h.get("pages") or h.get("accept_pages") or [inp.pages[0]["url"]])[0]
        detail = {"host": h["host"], "vendor": h.get("vendor"), "category": h.get("category"), "country": h.get("country"),
                  "passes": h.get("passes"), "pages": len(h.get("pages") or h.get("accept_pages") or [])}
        if not h.get("vendor") or not cs:
            unknown.append(h)
            detail["transfer"] = "unknown vendor/country"
        elif outside:
            transfers.append((h, outside))
            detail["transfer"] = "outside the EEA: " + ", ".join(
                f"{c} ({'adequacy decision' + (' if DPF-certified' if c == 'US' else '') if c in ADEQUACY else 'no adequacy decision'})"
                for c in outside)
        else:
            eea.append(h)
            detail["transfer"] = "none (EEA)"
        ev.append(Evidence("request", where, detail))
    policies = [p for p in inp.pages if {"privacy_policy", "cookie_policy"} & set(page_types(p))]
    mention = next(((p, m.group(0)) for p in policies for m in [TRANSFER_TEXT.search(norm(page_text(p)))] if m), None)
    vendors = sorted({f"{h.get('vendor') or h['host']} ({h.get('country')})" for h, _ in transfers})
    # the transfer disclosure belongs in the privacy notice (GDPR art. 13(1)(f)): a cookie policy that is silent
    # proves nothing while the privacy policy was not crawled
    privacy_seen = any("privacy_policy" in page_types(p) for p in policies)
    if transfers and privacy_seen and not mention:
        return result("CK-09", "fail", f"data goes outside the EEA ({', '.join(vendors)}) but the privacy/cookie policy "
                                       "does not mention transfers to third countries (GDPR art. 13(1)(f), 44-49)",
                      (ev + [Evidence("url", p["url"], {"policy": page_types(p), "mentions_transfers": False})
                             for p in policies[:3]])[:MAX_EV])
    if transfers:
        why = (f"the privacy policy mentions transfers („{mention[1][:60]}” on {mention[0]['url']}): check it names these "
               "vendors and the safeguard" if mention else "no privacy policy page was crawled to check the disclosure"
               + (" (the crawled cookie policy does not mention transfers)" if policies else ""))
        return result("CK-09", "inconclusive", f"transfers outside the EEA: {', '.join(vendors)}; {why}", ev[:MAX_EV])
    if unknown:
        return result("CK-09", "inconclusive", f"{len(unknown)} third-party host(s) with unknown vendor/country: "
                                               + ", ".join(h["host"] for h in unknown[:8]), ev[:MAX_EV])
    return result("CK-09", "pass", f"{len(eea)} third-party host(s), all vendors located in the EEA: "
                                   + ", ".join(sorted({f"{h['vendor']} ({h['country']})" for h in eea})), ev[:MAX_EV])
