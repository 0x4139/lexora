"""Exit-IP country of a crawl, and the warning when it is outside the EU/EEA.

Sites can show EU visitors a different consent banner, cookies and content than visitors
from elsewhere, so a crawl that exits outside the EU/EEA may not show what a Romanian visitor
sees. ``lookup(session)`` returns the fields merged into ``web_meta``:

- ``exit_ip_country``: ISO 3166-1 alpha-2 code, or ``None`` when unknown;
- ``exit_ip_source``: where it came from (Morrow's proxy check, or the geo-IP URL);
- ``warnings``: a non-EU/EEA exit warning (empty otherwise).

The country comes from ``session.exit_hint`` when the backend already knows it (Morrow with
``MORROW_PROXY``: ``/api/v1/proxy/check``), else from loading a geo-IP endpoint *in the
crawl browser itself* (so it goes through the same network path / proxy as the crawl).
``LEXORA_GEOIP_URL`` overrides the endpoints (comma-separated) or disables the lookup (``off``).
Only the country is recorded, never the IP address.
"""

from __future__ import annotations

import os
from typing import Any
from urllib.parse import urlsplit

GEOIP_URLS = ("https://api.country.is/", "https://ipapi.co/json/")
ENV_GEOIP = "LEXORA_GEOIP_URL"
TIMEOUT_MS = 8000

# EU member states + EEA (Iceland, Liechtenstein, Norway); EL is the EU's code for Greece.
EU_EEA = frozenset(
    "AT BE BG HR CY CZ DK EE FI FR DE GR EL HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO".split()
)


def geoip_urls() -> list[str]:
    raw = os.environ.get(ENV_GEOIP)
    if raw is None:
        return list(GEOIP_URLS)
    if raw.strip().lower() in ("", "off", "0", "false", "no"):
        return []
    return [u.strip() for u in raw.split(",") if u.strip()]


def _country(doc: Any) -> str | None:
    if not isinstance(doc, dict):
        return None
    for key in ("country", "country_code", "countryCode"):
        v = doc.get(key)
        if isinstance(v, str) and len(v.strip()) == 2 and v.strip().isalpha():
            return v.strip().upper()
    return None


def warnings_for(country: str | None) -> list[str]:
    if not country or country.upper() in EU_EEA:
        return []
    return [f"The crawl exited from an IP in {country.upper()}, outside the EU/EEA: the site may show "
            "non-EU visitors a different consent banner, cookies or content, so these results may not match "
            "what a Romanian visitor sees. Re-crawl from an EU exit (e.g. Morrow with MORROW_PROXY set to a "
            "Romanian/EU proxy)."]


def result(country: str | None, source: str | None, error: str | None = None) -> dict[str, Any]:
    out: dict[str, Any] = {"exit_ip_country": country, "exit_ip_source": source, "warnings": warnings_for(country)}
    if error:
        out["exit_ip_error"] = error
    return out


def lookup(session: Any) -> dict[str, Any]:
    """Exit-IP country for this browser session; never raises (unknown → ``None``)."""
    hint = getattr(session, "exit_hint", None) or {}
    country = _country({"country": hint.get("country")})
    if country:
        return result(country, hint.get("source") or "backend")
    urls = geoip_urls()
    if not urls:
        return result(None, None, f"geo-IP lookup disabled ({ENV_GEOIP})")
    errors: list[str] = []
    try:
        ctx = session.new_context()
    except Exception as e:
        return result(None, None, f"geo-IP lookup failed: {str(e).splitlines()[0][:200] if str(e) else repr(e)}")
    try:
        page = ctx.new_page()
        for url in urls:
            host = urlsplit(url).hostname or url
            try:
                resp = page.goto(url, wait_until="load", timeout=TIMEOUT_MS)
                if resp is None or resp.status != 200:
                    errors.append(f"{host}: HTTP {resp.status if resp else '?'}")
                    continue
                country = _country(resp.json())
                if country:
                    return result(country, host)
                errors.append(f"{host}: no country in the answer")
            except Exception as e:
                errors.append(f"{host}: {str(e).splitlines()[0][:150] if str(e) else repr(e)}")
    finally:
        try:
            ctx.close()
        except Exception:
            pass
    return result(None, None, "geo-IP lookup failed: " + "; ".join(errors))


def merge(meta: dict[str, Any], info: dict[str, Any]) -> dict[str, Any]:
    """Merge a lookup result into web_meta, appending to any existing ``warnings``."""
    warnings = list(meta.get("warnings") or []) + [w for w in info.get("warnings", []) if w not in (meta.get("warnings") or [])]
    meta.update({k: v for k, v in info.items() if k != "warnings"})
    meta["warnings"] = warnings
    return meta
