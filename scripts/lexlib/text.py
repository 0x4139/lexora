"""Romanian text helpers."""

from __future__ import annotations

import re
import unicodedata

# ANAF and many legacy sources still use cedilla forms; Romanian orthography uses comma-below.
_CEDILLA = str.maketrans({"ş": "ș", "ţ": "ț", "Ş": "Ș", "Ţ": "Ț"})


def comma_below(s: str) -> str:
    return s.translate(_CEDILLA)


def slugify(s: str) -> str:
    """'Politica de confidențialitate' -> 'politica-de-confidentialitate'."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
