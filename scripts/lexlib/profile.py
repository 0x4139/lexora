"""legal/profile.yaml: everything known about the business, with provenance.

Layout: plain nested mappings that templates read directly (``company.legal_name``),
plus a flat ``_provenance`` map from dotted field path to where the value came from:
``observed:anaf``, ``observed:code``, ``observed:web``, ``user-provided``, ``assumption`` or
``derived`` (computed by scripts/intake.py from other known values, e.g. ``consent.has_marketing``
from ``cookies[]`` or ``signals.newsletter`` from the scan; recomputed on every intake run and
never overwriting a value from another source).

``_skipped`` lists dotted fields the user chose not to answer ("don't know" / "not applicable"):
they stay unset, so documents show the template's fallback or a ``[DE COMPLETAT]`` marker, and
intake does not ask them again.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROVENANCE_KEY = "_provenance"
SKIPPED_KEY = "_skipped"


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


def has_field(profile: dict[str, Any], dotted: str) -> bool:
    """True if the field is present, even with an empty value (an answer of "none" counts)."""
    node: Any = profile
    for key in dotted.split("."):
        if not isinstance(node, dict) or key not in node:
            return False
        node = node[key]
    return True


def unset_field(profile: dict[str, Any], dotted: str) -> None:
    """Remove a field and its provenance; empty parent mappings are removed too."""
    *parents, leaf = dotted.split(".")
    chain = [profile]
    for key in parents:
        node = chain[-1].get(key)
        if not isinstance(node, dict):
            return
        chain.append(node)
    chain[-1].pop(leaf, None)
    for key, parent in zip(reversed(parents), reversed(chain[:-1])):
        if parent.get(key) == {}:
            del parent[key]
    profile.get(PROVENANCE_KEY, {}).pop(dotted, None)
