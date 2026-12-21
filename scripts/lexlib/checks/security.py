"""CK-18 (HTTPS, HSTS, mixed content) and CK-19 (security.txt, RFC 9116).

Both read what the crawler recorded: ``web_meta.pages[*]`` (scheme, response headers,
insecure requests/references) and ``web_meta.probes`` (``security_txt``, ``http_redirect``).
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from lexlib.checks import CheckInput, CheckResult, check, result
from lexlib.signals import Evidence


@check("CK-18")
def https_everywhere(inp: CheckInput) -> CheckResult:
    pages = inp.pages
    if not pages:
        return result("CK-18", "inconclusive", "no page could be crawled")
    problems: list[Evidence] = []
    for p in pages:
        if p["url"].startswith("http://"):
            problems.append(Evidence("url", p["url"], {"issue": "page served over plain HTTP"}))
    https_pages = [p for p in pages if p["url"].startswith("https://")]
    if https_pages:
        first = https_pages[0]
        hsts = (first.get("headers") or {}).get("strict-transport-security")
        m = re.search(r"max-age\s*=\s*\"?(\d+)", hsts or "", re.I)
        if not hsts or not m or int(m.group(1)) == 0:
            problems.append(Evidence("header", first["url"], {"issue": "no Strict-Transport-Security (HSTS) header",
                                                              "strict-transport-security": hsts}))
    redirect = inp.probes.get("http_redirect")
    if redirect and not redirect.get("error"):
        location = redirect.get("location") or ""
        if not (300 <= (redirect.get("status") or 0) < 400 and location.startswith("https://")):
            problems.append(Evidence("url", redirect["url"], {"issue": "plain-HTTP address does not redirect to HTTPS",
                                                              "status": redirect.get("status"), "location": location}))
    for p in https_pages:
        insecure = (p.get("insecure_requests") or []) + (p.get("insecure_refs") or [])
        if insecure:
            problems.append(Evidence("request", p["url"], {"issue": "mixed content (http:// resources on an https page)",
                                                           "resources": insecure[:10]}))
    if problems:
        issues = sorted({e.detail["issue"] for e in problems})
        return result("CK-18", "fail", "; ".join(issues), problems[:20])
    hsts = (https_pages[0].get("headers") or {}).get("strict-transport-security")
    return result("CK-18", "pass", f"all {len(pages)} crawled pages on HTTPS, HSTS set, no mixed content",
                  [Evidence("header", https_pages[0]["url"], {"strict-transport-security": hsts})])


def parse_security_txt(body: str) -> dict[str, list[str]]:
    """Field name (lowercase) -> values. Ignores comments and an OpenPGP cleartext signature."""
    fields: dict[str, list[str]] = {}
    in_signature = False
    for raw in body.splitlines():
        line = raw.strip()
        if line.startswith("-----BEGIN PGP SIGNATURE"):
            in_signature = True
        if in_signature or not line or line.startswith("#") or line.startswith("-----") or line.startswith("Hash:"):
            if line.startswith("-----END PGP SIGNATURE"):
                in_signature = False
            continue
        if ":" in line:
            name, value = line.split(":", 1)
            fields.setdefault(name.strip().lower(), []).append(value.strip())
    return fields


def _parse_expires(value: str) -> datetime | None:
    try:
        dt = datetime.fromisoformat(value.strip().replace("z", "Z"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


@check("CK-19")
def security_txt(inp: CheckInput, now: datetime | None = None) -> CheckResult:
    probe: dict[str, Any] | None = inp.probes.get("security_txt")
    if not probe:
        return result("CK-19", "inconclusive", "security.txt was not probed")
    url = probe.get("final_url") or probe["url"]
    if probe.get("error"):
        return result("CK-19", "inconclusive", f"could not fetch security.txt: {probe['error']}",
                      [Evidence("url", probe["url"], {"error": probe["error"]})])
    detail: dict[str, Any] = {"status": probe.get("status"), "content_type": probe.get("content_type")}
    if probe.get("status") != 200:
        return result("CK-19", "fail", f"/.well-known/security.txt not found (HTTP {probe.get('status')})",
                      [Evidence("url", probe["url"], detail)])
    problems: list[str] = []
    if not url.startswith("https://"):
        problems.append("not served over HTTPS")
    if not (probe.get("content_type") or "").lower().startswith("text/plain"):
        problems.append(f"Content-Type is {probe.get('content_type')!r}, not text/plain")
    fields = parse_security_txt(probe.get("body") or "")
    detail["fields"] = {k: v for k, v in fields.items() if k in ("contact", "expires", "policy", "preferred-languages",
                                                                 "canonical", "encryption", "acknowledgments", "hiring")}
    if not fields.get("contact"):
        problems.append("no Contact field")
    expires = fields.get("expires", [])
    now = now or datetime.now(timezone.utc)
    note = ""
    if len(expires) != 1:
        problems.append("Expires must appear exactly once" if expires else "no Expires field")
    else:
        dt = _parse_expires(expires[0])
        if dt is None:
            problems.append(f"Expires is not an RFC 3339 date: {expires[0]!r}")
        elif dt <= now:
            problems.append(f"expired on {expires[0]}")
        elif (dt - now).days > 366:
            note = " (Expires is more than a year away; RFC 9116 recommends less)"
    ev = [Evidence("url", url, detail)]
    if problems:
        return result("CK-19", "fail", "security.txt invalid: " + "; ".join(problems), ev)
    return result("CK-19", "pass", "security.txt present and valid, Expires in the future" + note, ev)
