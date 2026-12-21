"""Contract between the crawler (#6) and the assessment (#3): every legal-page type the
crawler can emit must map to the inventory entries the crawler says it covers."""

import json

import assess
from lexlib.legal_pages import LEGAL_PAGE_TYPES
from lexlib.paths import OutputDir


def test_every_crawler_legal_page_type_yields_already_exists(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    signals = [{
        "key": f"legal_page.{t}", "category": "legal_page", "source": "web", "provenance": "observed",
        "evidence": [{"type": "url", "location": f"https://exemplu.ro/{t}", "detail": {"how": "visited"}}],
    } for t in LEGAL_PAGE_TYPES]
    out.signals("web").write_text(json.dumps({"signals": signals}), encoding="utf-8")
    result = assess.assess(out)
    assert result["unmapped_legal_pages"] == []
    entries = {e["id"]: e for e in result["entries"]}
    for t, spec in LEGAL_PAGE_TYPES.items():
        for inv_id in spec.inventory_ids:
            assert entries[inv_id]["status"] == "ALREADY_EXISTS", (t, inv_id, entries[inv_id]["status"])
