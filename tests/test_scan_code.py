import json
from pathlib import Path

import scan_code

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "shop"


def test_fixture_shop_signals_exact():
    signals = {s.key: s for s in scan_code.scan(FIXTURE)}
    assert set(signals) == {"forms.contact", "analytics.google_analytics", "payments.stripe"}


def test_every_signal_has_file_line_evidence():
    for s in scan_code.scan(FIXTURE):
        assert s.evidence, s.key
        for e in s.evidence:
            path, line = e.location.rsplit(":", 1)
            assert (FIXTURE / path).exists() and int(line) >= 1


def test_contact_form_evidence_points_at_form():
    s = next(s for s in scan_code.scan(FIXTURE) if s.key == "forms.contact")
    assert s.evidence[0].location == "app/contact/page.tsx:5"
    assert {"email", "message", "name", "phone"} <= set(s.evidence[0].detail["fields"])


def test_skips_dependency_dirs(tmp_path):
    (tmp_path / "node_modules" / "x").mkdir(parents=True)
    (tmp_path / "node_modules" / "x" / "f.html").write_text('<form><input type="email"></form>')
    assert scan_code.scan(tmp_path) == []


def test_main_writes_signal_file(tmp_path):
    out = tmp_path / "legal"
    assert scan_code.main([str(FIXTURE), "--out", str(out)]) == 0
    doc = json.loads((out / ".lexora" / "signals.code.json").read_text())
    assert {s["key"] for s in doc["signals"]} >= {"forms.contact"}
    assert all(s["source"] == "code" and s["provenance"] == "observed" for s in doc["signals"])
