# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Look up a Romanian company by CUI in the public ANAF registry and store it in legal/profile.yaml.

Usage:
    uv run scripts/anaf.py 12345678 [--out legal] [--dry-run]

Prints the identity found (JSON) so the agent can show it to the operator for
confirmation. Fields are stored with provenance ``observed:anaf``; fields the
operator has already set by hand (``user-provided``) are never overwritten.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from typing import Any

from lexlib import profile as prof
from lexlib.paths import OutputDir
from lexlib.text import comma_below

ANAF_URL = "https://webservicesp.anaf.ro/api/PlatitorTvaRest/v9/tva"


class AnafError(Exception):
    pass


def normalize_cui(raw: str) -> int:
    digits = re.sub(r"^\s*RO\s*", "", raw.strip(), flags=re.I)
    if not re.fullmatch(r"\d{2,10}", digits):
        raise AnafError(f"„{raw}” nu este un CUI valid (2–10 cifre, opțional cu prefixul RO).")
    if not _checksum_ok(digits):
        raise AnafError(f"CUI {digits} nu trece verificarea cifrei de control.")
    return int(digits)


def _checksum_ok(cui: str) -> bool:
    key = "753217532"
    body, control = cui[:-1].zfill(9), int(cui[-1])
    total = sum(int(a) * int(b) for a, b in zip(body, key)) * 10
    return total % 11 % 10 == control


def fetch(cui: int, on: date | None = None, timeout: float = 20) -> dict[str, Any]:
    payload = json.dumps([{"cui": cui, "data": (on or date.today()).isoformat()}]).encode()
    req = urllib.request.Request(ANAF_URL, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        raise AnafError(f"Serviciul ANAF nu a răspuns corect: {e}") from e


def _postal_code(raw: Any) -> str:
    """Romanian postal codes have 6 digits; ANAF drops the leading zero of Bucharest's (060787 → 60787)."""
    code = str(raw).strip()
    return code.zfill(6) if code.isdigit() and len(code) == 5 else code


def _address(a: dict[str, Any], p: str) -> str:
    """Compose an address from ANAF's prefixed fields (p='s' registered office, 'd' fiscal)."""
    parts = [
        a.get(f"{p}denumire_Strada", ""),
        f"nr. {a[f'{p}numar_Strada']}" if a.get(f"{p}numar_Strada") else "",
        a.get(f"{p}detalii_Adresa", ""),
        a.get(f"{p}denumire_Localitate", ""),
    ]
    judet = a.get(f"{p}denumire_Judet", "")
    if judet and "BUCUREȘTI" not in comma_below(judet).upper():
        parts.append(f"jud. {judet.title()}")
    if a.get(f"{p}cod_Postal"):
        parts.append(f"cod poștal {_postal_code(a[f'{p}cod_Postal'])}")
    return comma_below(", ".join(x.strip() for x in parts if x and x.strip()))


def parse(response: dict[str, Any], cui: int) -> dict[str, Any]:
    found = response.get("found") or []
    if not found:
        raise AnafError(f"CUI {cui} nu a fost găsit în registrul ANAF.")
    f = found[0]
    g = f["date_generale"]
    inactive = f.get("stare_inactiv", {})
    company = {
        "legal_name": comma_below(g["denumire"].strip()),
        "cui": str(g["cui"]),
        "reg_com": g.get("nrRegCom") or None,
        "address": _address(f.get("adresa_sediu_social", {}), "s") or comma_below(g.get("adresa", "")),
        "fiscal_address": _address(f.get("adresa_domiciliu_fiscal", {}), "d") or None,
        "caen": g.get("cod_CAEN") or None,
        "vat_payer": bool(f.get("inregistrare_scop_Tva", {}).get("scpTVA")),
        "legal_form": comma_below(g.get("forma_juridica", "")) or None,
    }
    status = {
        "registration": comma_below(g.get("stare_inregistrare", "")),
        "inactive": bool(inactive.get("statusInactivi")),
        "deregistered": bool(inactive.get("dataRadiere")),
        "checked_on": g.get("data"),
    }
    return {"company": {k: v for k, v in company.items() if v not in (None, "")}, "status": status}


def store(out: OutputDir, result: dict[str, Any]) -> dict[str, Any]:
    profile = prof.load(out.profile)
    provenance = profile.get(prof.PROVENANCE_KEY, {})
    for key, value in result["company"].items():
        dotted = f"company.{key}"
        if provenance.get(dotted) == "user-provided":
            continue
        prof.set_field(profile, dotted, value, "observed:anaf")
    profile.setdefault("meta", {})["anaf_checked_on"] = result["status"]["checked_on"]
    prof.save(out.profile, profile)
    return profile


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cui")
    ap.add_argument("--out", help="output folder (default: ./legal)")
    ap.add_argument("--dry-run", action="store_true", help="print only, don't write profile.yaml")
    args = ap.parse_args(argv)
    try:
        cui = normalize_cui(args.cui)
        result = parse(fetch(cui), cui)
    except AnafError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1
    warnings = []
    if result["status"]["inactive"]:
        warnings.append("Contribuabilul figurează ca INACTIV în registrul ANAF.")
    if result["status"]["deregistered"]:
        warnings.append("Societatea figurează ca RADIATĂ.")
    result["warnings"] = warnings
    if not args.dry_run:
        out = OutputDir.at(args.out).ensure()
        store(out, result)
        result["written_to"] = str(out.profile)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
