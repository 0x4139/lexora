"""Tracer bullet (#2): codebase + CUI -> Legal Notice Markdown + PDF."""

import json
from pathlib import Path

from pypdf import PdfReader

import anaf
import generate
import render
import scan_code
from lexlib.paths import OutputDir
from lexlib.templating import Renderer, Template

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(__file__).parent / "data"


def run_pipeline(tmp_path):
    out = OutputDir.at(tmp_path / "legal").ensure()
    scan_code.main([str(ROOT / "fixtures" / "shop"), "--out", str(out.root)])
    anaf.store(out, anaf.parse(json.loads((DATA / "anaf_found.json").read_text()), 14399840))
    assert generate.main(["--out", str(out.root), "--only", "legal-notice"]) == 0
    assert render.main(["--out", str(out.root)]) == 0
    return out


def test_legal_notice_markdown_has_identity_and_visible_gaps(tmp_path):
    out = run_pipeline(tmp_path)
    md = (out.md / "informatii-despre-companie.md").read_text()
    assert "DANTE INTERNATIONAL SA" in md and "J2002000372404" in md and "RO14399840" in md
    assert "[DE COMPLETAT: contact.email]" in md
    assert "{{" not in md and "{%" not in md
    manifest = json.loads((out.work / "generated.json").read_text())["legal-notice"]
    assert set(manifest["gaps"]) >= {"contact.email", "contact.phone", "company.share_capital"}
    assert manifest["inventory_ids"] == ["003", "004", "005"]


def test_legal_notice_pdf_renders_diacritics(tmp_path):
    out = run_pipeline(tmp_path)
    text = PdfReader(out.root / "informatii-despre-companie.pdf").pages[0].extract_text()
    for word in ["Informații", "Comerțului", "București", "înregistrare", "Adresă"]:
        assert word in text
    assert "DE COMPLETAT" in text


def test_all_romanian_diacritics_render(tmp_path):
    md = tmp_path / "d.md"
    md.write_text("# Diacritice\n\năâîșț ĂÂÎȘȚ\n", encoding="utf-8")
    render.render_file(md, tmp_path / "d.pdf", "Test SRL")
    text = PdfReader(tmp_path / "d.pdf").pages[0].extract_text()
    assert "ăâîșț" in text and "ĂÂÎȘȚ" in text


def test_missing_values_become_named_gaps_not_errors():
    r = Renderer()
    tpl = Template("t", {}, "{{ a.b.c }} {{ x }} {% if y.z %}no{% endif %}{{ n | default(14) }}"
                   "{% for p in items %}{{ p }}{% endfor %}", Path("t.md"))
    # an unknown list loops once over an unknown item (a visible gap); a known empty list renders nothing
    assert r.render(tpl, {"a": {"b": {}}}) == "[DE COMPLETAT: a.b.c] [DE COMPLETAT: x] 14[DE COMPLETAT: items[]]\n"
    assert r.unique_gaps() == ["a.b.c", "x", "items[]"]
    assert r.render(tpl, {"a": {"b": {}}, "items": []}) == "[DE COMPLETAT: a.b.c] [DE COMPLETAT: x] 14\n"
    rows = Template("t", {}, "|a|\n|-|\n{% for p in procs %}| {{ p.name }} |\n{% endfor %}", Path("t.md"))
    assert r.render(rows, {}) == "|a|\n|-|\n| [DE COMPLETAT: procs[].name] |\n"


def test_pdf_header_shows_company(tmp_path):
    out = run_pipeline(tmp_path)
    text = PdfReader(out.root / "informatii-despre-companie.pdf").pages[0].extract_text()
    assert text.count("DANTE INTERNATIONAL SA") >= 3  # table, copyright line, running header


def test_profile_set_fills_gaps_with_user_provenance(tmp_path):
    import profile_set
    out = run_pipeline(tmp_path)
    profile_set.main(["contact.email=office@exemplu.ro", "site.url=https://exemplu.ro", "--out", str(out.root)])
    generate.main(["--out", str(out.root)])
    md = (out.md / "informatii-despre-companie.md").read_text()
    assert "office@exemplu.ro" in md and "[DE COMPLETAT: contact.email]" not in md
    from lexlib import profile as prof
    assert prof.load(out.profile)["_provenance"]["contact.email"] == "user-provided"
