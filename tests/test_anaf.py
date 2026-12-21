import json
import os
import re
from pathlib import Path

import pytest

import anaf
from lexlib import profile as prof
from lexlib.paths import OutputDir

DATA = Path(__file__).parent / "data"


@pytest.mark.parametrize("raw", ["14399840", "RO14399840", " ro 14399840 "])
def test_normalize_accepts_valid_cui(raw):
    assert anaf.normalize_cui(raw) == 14399840


@pytest.mark.parametrize("raw", ["14399841", "abc", "1", ""])
def test_normalize_rejects_invalid_cui(raw):
    with pytest.raises(anaf.AnafError):
        anaf.normalize_cui(raw)


def test_parse_found_maps_identity_with_comma_below():
    result = anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840)
    c = result["company"]
    assert c["legal_name"] == "DANTE INTERNATIONAL SA"
    assert c["cui"] == "14399840"
    assert c["reg_com"].startswith("J")
    assert c["caen"] == "4754"
    assert c["vat_payer"] is True
    assert "Virtuții" in c["address"] and "București" in c["address"]
    assert c["address"].endswith("cod poștal 060787")  # ANAF sends 60787: the leading zero is restored
    assert not any(ch in json.dumps(c, ensure_ascii=False) for ch in "şţŞŢ")


def test_parse_not_found_raises():
    with pytest.raises(anaf.AnafError, match="nu a fost găsit"):
        anaf.parse(json.loads((DATA / "anaf_notfound.json").read_text()), 12)


def test_store_keeps_user_provided_fields(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    p = {}
    prof.set_field(p, "company.address", "Adresa corectată", "user-provided")
    prof.save(out.profile, p)
    result = anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840)
    stored = anaf.store(out, result)
    assert stored["company"]["address"] == "Adresa corectată"
    assert stored["_provenance"]["company.legal_name"] == "observed:anaf"


@pytest.mark.live
@pytest.mark.skipif(not os.environ.get("LEXORA_LIVE"), reason="set LEXORA_LIVE=1 to call ANAF")
def test_live_lookup():
    """The real ANAF API for a well-known public CUI: identity fields parse into the shapes we store."""
    result = anaf.parse(anaf.fetch(14399840), 14399840)
    c, status = result["company"], result["status"]
    assert c["cui"] == "14399840"
    assert c["legal_name"] == "DANTE INTERNATIONAL SA"
    # ONRC numbers: old J40/372/2002 or, since 2024, J + year + 6-digit number + check digits.
    assert re.fullmatch(r"J\d{2}/\d+/\d{4}|J\d{4}\d{6}\d{2,3}", c["reg_com"]), c["reg_com"]
    assert re.fullmatch(r"\d{4}", c["caen"])
    assert isinstance(c["vat_payer"], bool)
    assert c["legal_form"]
    for address in (c["address"], c["fiscal_address"]):
        assert "București" in address and "nr. " in address
        assert not re.search(r"[şţŞŢ]", address)
    postal = re.search(r"cod poștal (\S+)", c["address"])
    assert postal is None or re.fullmatch(r"\d{6}", postal.group(1))
    assert status["checked_on"] and isinstance(status["inactive"], bool)
    assert isinstance(status["deregistered"], bool) and status["registration"]
