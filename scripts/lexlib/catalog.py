"""The 222-entry document catalog (catalog/inventory.yaml) and its rules (catalog/rules.yaml)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from lexlib import REPO_ROOT, TEMPLATES_DIR
from lexlib.templating import read_template

CATALOG_DIR = REPO_ROOT / "catalog"


def load_entries(path: Path | None = None) -> list[dict[str, Any]]:
    data = yaml.safe_load((path or CATALOG_DIR / "inventory.yaml").read_text(encoding="utf-8"))
    return data["entries"]


def load_rules(path: Path | None = None) -> dict[str, Any]:
    return yaml.safe_load((path or CATALOG_DIR / "rules.yaml").read_text(encoding="utf-8"))


def template_ids(templates_dir: Path = TEMPLATES_DIR) -> dict[str, list[str]]:
    """Template slug -> the inventory ids its front matter says it covers."""
    out: dict[str, list[str]] = {}
    for p in sorted(templates_dir.glob("*.md")):
        tpl = read_template(p)
        out[tpl.slug] = [str(i) for i in tpl.meta.get("inventory_ids", [])]
    return out
