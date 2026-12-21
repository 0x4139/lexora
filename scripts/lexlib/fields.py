"""The field registry (catalog/fields.yaml): what each profile field means and how to get it.

Used by scripts/intake.py to turn template gaps into grouped questions, to compute
derived values (``consent.has_marketing`` from ``cookies[]``, ``signals.*`` from scan
signals, …) and to propose defaults (``links.*`` from ``site.url``, processors from the
scan) that the user confirms. Nothing here invents a value: derivations only restate
known facts, proposals are shown to the user and written only when accepted.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml

from . import REPO_ROOT

REGISTRY_PATH = REPO_ROOT / "catalog" / "fields.yaml"
NOT_ASKED_SOURCES = {"derived", "generator", "per_contract"}


@dataclass
class Registry:
    groups: dict[str, str]
    fields: dict[str, dict[str, Any]]

    def entry(self, path: str) -> dict[str, Any] | None:
        """Registry entry for a dotted path; list items as ``processors[].name`` or ``security.scope[]``."""
        if "[]" not in path:
            return self.fields.get(path)
        base, _, rest = path.partition("[]")
        parent = self.fields.get(base)
        if parent is None or parent.get("type") != "list":
            return None
        rest = rest.lstrip(".")
        if not rest:  # list of scalars
            return {"type": parent.get("items", "string"), "group": parent["group"]} if "items" in parent else None
        item = (parent.get("item_fields") or {}).get(rest)
        return None if item is None else {"group": parent["group"], **item}

    def group_order(self, group: str) -> int:
        keys = list(self.groups)
        return keys.index(group) if group in keys else len(keys)


def load_registry(path: Path = REGISTRY_PATH) -> Registry:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return Registry(groups=data.get("groups") or {}, fields=data.get("fields") or {})


# Fields a run-time template (legal/.lexora/templates/) needs beyond the vocabulary, same format as
# catalog/fields.yaml. Kept with the template cache so the project carries its own extensions.
PROJECT_FIELDS = Path("templates") / "fields.yaml"


def project_fields_path(work_dir: Path) -> Path:
    return work_dir / PROJECT_FIELDS


def load_project_registry(work_dir: Path | None, base: Registry | None = None) -> Registry:
    """catalog/fields.yaml plus the project's ``legal/.lexora/templates/fields.yaml``, if any.

    Project entries only add fields and groups: they never replace a catalog entry (the
    template checker reports such clashes). A file that does not parse is ignored here; the
    checker reports it."""
    base = base or load_registry()
    path = project_fields_path(work_dir) if work_dir is not None else None
    if path is None or not path.is_file():
        return base
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return base
    if not isinstance(data, dict):
        return base
    groups = dict(base.groups)
    for k, v in (data.get("groups") or {}).items():
        groups.setdefault(k, v)
    fields = dict(base.fields)
    for k, v in (data.get("fields") or {}).items():
        if k not in fields and isinstance(v, dict):
            fields[k] = v
    return Registry(groups=groups, fields=fields)


# --- derivations ------------------------------------------------------------------

def signal_matches(signal: dict[str, Any], pattern: str) -> bool:
    key = signal.get("key", "")
    return key == pattern or key.startswith(pattern + ".") or signal.get("category") == pattern


_EEA = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "EL", "HU", "IE", "IT", "LV",
    "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE", "IS", "LI", "NO",
    "EU", "UE", "EEA", "SEE",
}
_NAMES = {
    # Romanian and English names people commonly write instead of ISO codes
    "ROMANIA": "RO", "GERMANIA": "DE", "GERMANY": "DE", "IRLANDA": "IE", "IRELAND": "IE",
    "FRANTA": "FR", "FRANCE": "FR", "OLANDA": "NL", "NETHERLANDS": "NL", "TARILE DE JOS": "NL",
    "BELGIA": "BE", "BELGIUM": "BE", "AUSTRIA": "AT", "ITALIA": "IT", "ITALY": "IT", "SPANIA": "ES",
    "SPAIN": "ES", "SUEDIA": "SE", "SWEDEN": "SE", "FINLANDA": "FI", "FINLAND": "FI", "POLONIA": "PL",
    "POLAND": "PL", "LUXEMBURG": "LU", "LUXEMBOURG": "LU", "DANEMARCA": "DK", "DENMARK": "DK",
    "UNIUNEA EUROPEANA": "EU", "EUROPEAN UNION": "EU", "SPATIUL ECONOMIC EUROPEAN": "EEA",
    "SUA": "US", "USA": "US", "STATELE UNITE": "US", "UNITED STATES": "US",
    "MAREA BRITANIE": "GB", "REGATUL UNIT": "GB", "UNITED KINGDOM": "GB", "UK": "GB",
    "ELVETIA": "CH", "SWITZERLAND": "CH", "INDIA": "IN", "CANADA": "CA", "ISRAEL": "IL", "JAPONIA": "JP", "JAPAN": "JP",
}


def _plain(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).upper().strip()


def country_outside_eea(country: Any) -> bool | None:
    """True if any listed country is outside the EEA, False if all are inside, None if unsure."""
    if not isinstance(country, str) or not country.strip():
        return None
    verdicts = []
    for token in re.split(r"[/,;()]|\s+(?:SI|AND)\s+", _plain(country)):
        token = token.strip(" .")
        if not token:
            continue
        code = _NAMES.get(token, token)
        if code in _EEA:
            verdicts.append(False)
        elif re.fullmatch(r"[A-Z]{2}", code) or token in _NAMES:
            verdicts.append(True)
        else:
            verdicts.append(None)
    if True in verdicts:
        return True
    if verdicts and all(v is False for v in verdicts):
        return False
    return None


def derive(entry: dict[str, Any], get, signals: list[dict[str, Any]] | None) -> tuple[bool, Any]:
    """Compute a derived value. ``get(path) -> (known, value)``. Returns (computed, value)."""
    rule = entry.get("derive") or {}
    if "signals" in rule:
        if signals is None:
            return False, None
        return True, any(signal_matches(s, p) for s in signals for p in rule["signals"])
    if "any_item" in rule:
        known, items = get(rule["any_item"])
        if not known or not isinstance(items, list):
            return False, None
        return True, any(isinstance(i, dict) and i.get(rule["field"]) == rule["equals"] for i in items)
    if "outside_eea" in rule:
        known, items = get(rule["outside_eea"])
        if not known or not isinstance(items, list):
            return False, None
        verdicts = [country_outside_eea(i.get(rule["field"])) if isinstance(i, dict) else None for i in items]
        if True in verdicts:
            return True, True
        if all(v is False for v in verdicts):
            return True, False
        return False, None
    return False, None


def derive_inputs(entry: dict[str, Any]) -> list[str]:
    rule = entry.get("derive") or {}
    return [rule[k] for k in ("any_item", "outside_eea") if k in rule]


# --- proposals --------------------------------------------------------------------

_FMT = re.compile(r"\{([a-z_][\w.]*)\}")


def propose(entry: dict[str, Any], get, signals: list[dict[str, Any]] | None, today: date | None = None) -> Any:
    """A default to propose to the user, computed from known values; None if none applies."""
    rule = entry.get("propose")
    value: Any = None
    if rule:
        if "format" in rule:
            parts = {}
            for name in _FMT.findall(rule["format"]):
                known, v = get(name)
                if not known or v in (None, ""):
                    parts = None
                    break
                parts[name] = str(v).rstrip("/") if name.endswith("url") else str(v)
            if parts is not None:
                value = _FMT.sub(lambda m: parts[m.group(1)], rule["format"])
        elif "same_as" in rule:
            known, v = get(rule["same_as"])
            value = v if known else None
        elif "host_of" in rule:
            known, v = get(rule["host_of"])
            if known and isinstance(v, str) and v:
                host = urlparse(v if "//" in v else f"//{v}").hostname or ""
                value = host.removeprefix("www.") or None
        elif "today_plus_days" in rule:
            d = (today or date.today()) + timedelta(days=int(rule["today_plus_days"]))
            fmt = rule.get("date_format", "%d.%m.%Y")
            value = f"{d.isoformat()}T00:00:00Z" if fmt == "rfc3339" else d.strftime(fmt)
        elif "signal_vendors" in rule and signals:
            value = vendors_from_signals(signals, rule["signal_vendors"]) or None
        elif "signals" in rule and signals:
            # only a detection is evidence: nothing found proposes nothing (the scan can miss things)
            value = True if any(signal_matches(s, p) for s in signals for p in rule["signals"]) else None
        elif "signal_vendor" in rule and signals:
            names = [v["name"] for v in vendors_from_signals(
                [s for s in signals if signal_matches(s, rule["signal_vendor"])], {})]
            value = ", ".join(names) or None
    if value is None and "default" in entry:
        value = entry["default"]
    if value is not None and entry.get("type") == "list" and not isinstance(value, list):
        value = [value]
    return value


def vendors_from_signals(signals: list[dict[str, Any]], purposes: dict[str, str]) -> list[dict[str, Any]]:
    """Processors seen by the scan (vendor + country in the evidence), one per vendor."""
    out: dict[str, dict[str, Any]] = {}
    for s in signals:
        for ev in s.get("evidence") or []:
            d = ev.get("detail") or {}
            vendor = d.get("vendor")
            if not vendor or vendor in out:
                continue
            item: dict[str, Any] = {"name": vendor}
            if s.get("category") in purposes:
                item["purpose"] = purposes[s["category"]]
            if d.get("country"):
                item["country"] = d["country"]
            out[vendor] = item
    return list(out.values())
