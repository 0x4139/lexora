"""Pre-fill ``processors[]`` in legal/profile.yaml from detected third-party services.

A separate step from the scan itself: ``scan_code.py`` calls :func:`prefill` after writing
the signals (skip it with ``--no-processors``). Any source of signals that uses the keys in
``code_rules`` (e.g. the web crawl) can call it too.

Each pre-filled entry is ``{name, purpose, purpose_en, country, provenance: observed:code, signals: [...]}``:
``purpose`` and ``country`` in Romanian, as the documents print them (``code_rules.PURPOSES_RO``),
``purpose_en`` the rule's English phrase.
Rules, so a re-scan never destroys the user's work:

- entries whose provenance is not ``observed:code`` (user-provided, assumption, observed:web,
  or none) are never modified or removed, and a detected vendor with the same name
  (case-insensitive) is not added again;
- existing ``observed:code`` entries keep their values (the user may have refined them);
  only their ``signals`` list is refreshed. They are dropped when the vendor is no longer
  detected. To pin a pre-filled entry, change its provenance to ``user-provided``.
"""

from __future__ import annotations

from typing import Any, Iterable

from lexlib import code_rules
from lexlib.signals import Signal

OBSERVED = "observed:code"


def _key(sig: Signal | dict[str, Any]) -> str:
    return sig.key if isinstance(sig, Signal) else sig["key"]


def _join(values: list[str]) -> str:
    return "; ".join(dict.fromkeys(v for v in values if v))


def from_signals(signals: Iterable[Signal | dict[str, Any]]) -> list[dict[str, Any]]:
    """One entry per vendor (several signals of one vendor are merged), sorted by name."""
    by_vendor: dict[str, dict[str, list[str]]] = {}
    for key in sorted({_key(s) for s in signals}):
        rule = code_rules.RULES_BY_KEY.get(key)
        if rule is None or not rule.vendor:
            continue
        v = by_vendor.setdefault(rule.vendor, {"purpose": [], "purpose_en": [], "country": [], "signals": []})
        v["purpose"].append(code_rules.purpose_ro(rule) or rule.purpose or "")
        v["purpose_en"].append(rule.purpose or "")
        v["country"].append(code_rules.country_ro(rule.country) or "")
        v["signals"].append(key)
    return [
        {"name": name, "purpose": _join(v["purpose"]), "purpose_en": _join(v["purpose_en"]),
         "country": _join(v["country"]) or None,
         "provenance": OBSERVED, "signals": v["signals"]}
        for name, v in sorted(by_vendor.items(), key=lambda kv: kv[0].lower())
    ]


def prefill(profile: dict[str, Any], signals: Iterable[Signal | dict[str, Any]]) -> dict[str, Any]:
    """Merge detected vendors into ``profile["processors"]`` in place; return a summary."""
    detected = {d["name"].lower(): d for d in from_signals(signals)}
    existing = profile.get("processors")
    if existing is None:
        existing = []
    if not isinstance(existing, list):
        return {"added": [], "removed": [], "kept": [], "changed": False,
                "skipped": "processors in profile.yaml is not a list; left untouched"}

    def name_of(e: Any) -> str:
        return str(e.get("name") or "").lower() if isinstance(e, dict) else ""

    others = {name_of(e) for e in existing if not (isinstance(e, dict) and e.get("provenance") == OBSERVED)}
    result: list[Any] = []
    added: list[str] = []
    removed: list[str] = []
    kept: list[str] = []
    changed = False
    for e in existing:
        if isinstance(e, dict) and e.get("provenance") == OBSERVED:
            d = detected.get(name_of(e))
            if d is None or name_of(e) in others or name_of(e) in {name_of(r) for r in result}:
                removed.append(e.get("name"))
                changed = True
                continue
            if e.get("signals") != d["signals"]:
                e["signals"] = d["signals"]
                changed = True
        elif name_of(e) in detected:
            kept.append(e.get("name"))
        result.append(e)
    present = {name_of(e) for e in result}
    for key, d in detected.items():
        if key not in present:
            result.append(d)
            added.append(d["name"])
            changed = True
    if result or "processors" in profile:
        profile["processors"] = result
    return {"added": added, "removed": removed, "kept": kept, "changed": changed}
