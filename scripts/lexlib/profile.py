"""legal/profile.yaml: everything known about the business, with provenance.

Layout: plain nested mappings that templates read directly (``company.legal_name``),
plus a flat ``_provenance`` map from dotted field path to where the value came from:
``observed:anaf``, ``observed:code``, ``observed:web``, ``user-provided`` or ``assumption``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROVENANCE_KEY = "_provenance"


def load(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def save(path: Path, profile: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        yaml.safe_dump(profile, allow_unicode=True, sort_keys=False, width=100),
        encoding="utf-8",
    )


def set_field(profile: dict[str, Any], dotted: str, value: Any, provenance: str) -> None:
    node = profile
    *parents, leaf = dotted.split(".")
    for key in parents:
        node = node.setdefault(key, {})
    node[leaf] = value
    profile.setdefault(PROVENANCE_KEY, {})[dotted] = provenance


def get_field(profile: dict[str, Any], dotted: str, default: Any = None) -> Any:
    node: Any = profile
    for key in dotted.split("."):
        if not isinstance(node, dict) or key not in node:
            return default
        node = node[key]
    return node
