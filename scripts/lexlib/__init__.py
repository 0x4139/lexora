"""Shared helpers for the Lexora stage scripts.

Every stage script adds its own directory to ``sys.path`` (Python does this for
the script being run), so ``import lexlib`` works under ``uv run scripts/<x>.py``.
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = REPO_ROOT / "templates" / "ro"
ASSETS_DIR = Path(__file__).resolve().parents[1] / "assets"
