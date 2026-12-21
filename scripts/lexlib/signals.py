"""The signal contract shared by the code scan and the web crawl (see the spec).

A signal says "the site does X", with evidence. Downstream stages only ever see
this shape, never the scanner or crawler internals.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class Evidence:
    type: str  # source_code | url | cookie | request | form | screenshot | html | manifest
    location: str  # "src/checkout.ts:42" or "https://site.ro/checkout"
    detail: dict[str, Any] = field(default_factory=dict)


@dataclass
class Signal:
    key: str  # dotted, e.g. "payments.stripe", "forms.contact"
    category: str
    source: str  # code | web
    provenance: str = "observed"
    evidence: list[Evidence] = field(default_factory=list)


def write(path: Path, signals: list[Signal], target: str, extra: dict[str, Any] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "target": target,
        "signals": [asdict(s) for s in sorted(signals, key=lambda s: s.key)],
        **(extra or {}),
    }
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")


def load_all(work_dir: Path) -> list[dict[str, Any]]:
    """All signals from every signals.*.json in the work dir (code and web merged)."""
    out: list[dict[str, Any]] = []
    for p in sorted(work_dir.glob("signals.*.json")):
        out.extend(json.loads(p.read_text(encoding="utf-8")).get("signals", []))
    return out


def category_flags(signals: list[dict[str, Any]]) -> dict[str, bool]:
    """Template view: ``signals.<category>`` is true when any signal of that category exists.

    Forms are exposed per kind too, so ``signals.contact_form`` works for key ``forms.contact``.
    """
    flags: dict[str, bool] = {}
    for s in signals:
        flags[s["category"]] = True
        if s["category"] == "forms":
            flags[s["key"].split(".", 1)[1] + "_form"] = True
    return flags
