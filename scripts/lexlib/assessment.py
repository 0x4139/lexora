"""Assessment: every catalog entry gets exactly one status, with reason, evidence, provenance
and legal basis. Deterministic: the same catalog, rules, profile and signals give the same result.

Precedence per entry:
1. an escalation recorded by the agent in profile.yaml (``assessment.escalations.<id>``),
   only to NEEDS_LEGAL_REVIEW or NEEDS_VERIFICATION, always with a reason;
2. ALREADY_EXISTS when a ``legal_page.<type>`` signal maps to the entry (see catalog/rules.yaml);
3. the entry's rule: applicability false -> NOT_APPLICABLE, unknown -> NEEDS_VERIFICATION,
   true -> NEEDS_LEGAL_REVIEW (entry has ``review``), REQUIRED (``mandatory: required`` or a true
   ``required_if``) or CONDITIONAL.

NON_COMPLIANT, PARTIALLY_COMPLIANT and OUTDATED are out of scope for the MVP and never produced.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from lexlib import profile as prof

STATUSES = (
    "REQUIRED", "CONDITIONAL", "NOT_APPLICABLE", "NEEDS_VERIFICATION", "ALREADY_EXISTS", "NEEDS_LEGAL_REVIEW",
)
ESCALATION_STATUSES = ("NEEDS_LEGAL_REVIEW", "NEEDS_VERIFICATION")
PROVENANCES = ("observed", "user-provided", "assumption")
ESCALATIONS_FIELD = "assessment.escalations"

EEA = set(
    "AT BE BG HR CY CZ DK EE FI FR DE GR EL HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO EU EEA".split()
)
SOURCE_NAMES = {"code": "code scan", "web": "website crawl"}


def normalise_provenance(raw: str | None) -> str | None:
    """observed:anaf / observed:code / observed:web -> observed; unknown labels -> assumption."""
    if raw is None:
        return None
    if raw.startswith("observed"):
        return "observed"
    return raw if raw in PROVENANCES else "assumption"


def weakest(provenances) -> str:
    """The least certain provenance among those given (assumption < user-provided < observed)."""
    known = [p for p in provenances if p]
    return min(known, key=PROVENANCES[::-1].index) if known else "assumption"


def _truthy(v: Any) -> bool:
    if isinstance(v, (list, dict, str)):
        return bool(v.strip() if isinstance(v, str) else v)
    return bool(v) if isinstance(v, bool) else True


def _fmt(v: Any) -> str:
    if isinstance(v, bool):
        return str(v).lower()
    if isinstance(v, (list, dict)):
        return f"{len(v)} item(s)"
    s = str(v)
    return s if len(s) <= 60 else s[:57] + "..."


def _dedupe(items):
    return list(dict.fromkeys(items))


@dataclass
class Fact:
    name: str
    label: str
    value: bool | None
    provenance: str | None
    how: str
    evidence: list[dict[str, Any]] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)

    def explain(self) -> str:
        state = {True: "yes", False: "no", None: "unknown"}[self.value]
        return f"{self.label}: {state} ({self.how})"


def load_signal_docs(work_dir: Path) -> list[dict[str, Any]]:
    """Every signals.*.json in the work dir, with its file name (one per source: code, web)."""
    docs = []
    for p in sorted(work_dir.glob("signals.*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        docs.append({"file": p.name, "source": p.stem.split(".", 1)[1], "target": doc.get("target"),
                     "signals": doc.get("signals", [])})
    return docs


def _matches(selector: str, signal: dict[str, Any]) -> bool:
    key = signal.get("key", "")
    if "." in selector:
        return key == selector or key.startswith(selector + ".")
    return signal.get("category") == selector or key.split(".", 1)[0] == selector


def _outside_eea(signal: dict[str, Any]) -> bool:
    for ev in signal.get("evidence", []):
        country = str((ev.get("detail") or {}).get("country") or "")
        codes = [c.strip().upper() for c in country.replace(",", "/").split("/") if c.strip()]
        if any(c not in EEA for c in codes):
            return True
    return False


def _signal_evidence(s: dict[str, Any]) -> dict[str, Any]:
    return {"type": "signal", "ref": s["key"], "source": s.get("source"),
            "locations": [e.get("location") for e in s.get("evidence", [])][:5],
            "provenance": normalise_provenance(s.get("provenance", "observed"))}


class Assessor:
    def __init__(self, entries: list[dict[str, Any]], rules: dict[str, Any], profile: dict[str, Any],
                 signal_docs: list[dict[str, Any]]):
        self.entries = entries
        self.ids = {e["id"] for e in entries}
        self.rules = rules
        self.fact_specs: dict[str, Any] = rules.get("facts", {})
        self.profile = profile
        self.prov: dict[str, str] = profile.get(prof.PROVENANCE_KEY) or {}
        self.docs = signal_docs
        self.signals = [s for d in signal_docs for s in d["signals"]]
        self.sources = [d["source"] for d in signal_docs]
        self._facts: dict[str, Fact] = {}
        self.warnings: list[str] = []
        self.legal_pages, self.unmapped_pages = self._index_legal_pages()
        self.escalations = self._load_escalations()

    # --- facts -------------------------------------------------------------------------------
    def fact(self, name: str) -> Fact:
        if name not in self._facts:
            if name not in self.fact_specs:
                raise KeyError(f"Unknown fact '{name}' (define it in catalog/rules.yaml)")
            self._facts[name] = self._eval_fact(name, self.fact_specs[name])
        return self._facts[name]

    def _profile_evidence(self, path: str, value: Any, raw: str) -> dict[str, Any]:
        return {"type": "profile", "ref": path, "value": value if not isinstance(value, (list, dict)) else _fmt(value),
                "source": raw, "provenance": normalise_provenance(raw)}

    def _sources_text(self) -> str:
        return " and ".join(SOURCE_NAMES.get(s, s) for s in self.sources)

    def _eval_fact(self, name: str, spec: dict[str, Any]) -> Fact:
        label = spec.get("label", name)
        path = spec.get("profile")
        if path:
            v = prof.get_field(self.profile, path)
            # A value intake derived from an earlier scan restates signals: with scan output present, the
            # signals themselves decide, so a re-scan is never outvoted by a stale derived copy.
            stale = self.prov.get(path) == "derived" and spec.get("signals") and self.docs
            if v is not None and not stale:
                raw = self.prov.get(path, "user-provided")
                return Fact(name, label, _truthy(v), normalise_provenance(raw), f"{path} = {_fmt(v)}, {raw}",
                            [self._profile_evidence(path, v, raw)])
        if "sector" in spec:
            sectors = prof.get_field(self.profile, "business.sectors")
            if sectors is not None:
                raw = self.prov.get("business.sectors", "user-provided")
                listed = sectors if isinstance(sectors, list) else [sectors]
                return Fact(name, label, spec["sector"] in listed, normalise_provenance(raw),
                            f"business.sectors = {', '.join(map(str, listed)) or 'none'}, {raw}",
                            [self._profile_evidence("business.sectors", sectors, raw)])
            caen = prof.get_field(self.profile, "company.caen")
            if caen:
                raw = self.prov.get("company.caen", "observed:anaf")
                ev = [self._profile_evidence("company.caen", caen, raw)]
                if any(str(caen).startswith(p) for p in spec.get("caen", [])):
                    return Fact(name, label, True, normalise_provenance(raw), f"main CAEN code {caen}, {raw}", ev)
                return Fact(name, label, False, "assumption",
                            f"main CAEN code {caen} ({raw}) is outside this sector", ev)
        selectors = spec.get("signals") or []
        matched = [s for s in self.signals if any(_matches(sel, s) for sel in selectors)]
        if spec.get("signals_outside_eea"):
            matched += [s for s in self.signals if _outside_eea(s) and s not in matched]
        if spec.get("scanned") and self.docs:
            ev = [{"type": "scan", "ref": d["file"], "source": d["source"], "locations": [d.get("target") or ""],
                   "provenance": "observed"} for d in self.docs]
            return Fact(name, label, True, "observed", f"{self._sources_text()} of {self.docs[0].get('target')}", ev)
        if matched:
            ev = [_signal_evidence(s) for s in matched]
            how = "detected: " + ", ".join(f"{e['ref']} at {', '.join(e['locations'][:2])}" for e in ev)
            return Fact(name, label, True, weakest(e["provenance"] for e in ev), how, ev)
        if "from" in spec:
            value, names = self.expr(spec["from"])
            parts = [self.fact(n) for n in names]
            own = [path] if path and value is None else []
            missing = _dedupe(own + [m for f in parts for m in f.missing])
            ev = [{"type": "unanswered", "ref": m, "source": "profile.yaml", "locations": [], "provenance": "assumption"}
                  for m in own] + [e for f in parts for e in f.evidence]
            return Fact(name, label, value,
                        weakest(f.provenance for f in parts) if value is not None else None,
                        "; ".join(f.explain() for f in parts), ev, missing)
        detectable = bool(selectors or spec.get("signals_outside_eea"))
        if detectable and self.docs and spec.get("undetected", "false") == "false":
            ev = [{"type": "absence", "ref": ", ".join(selectors) or "vendor countries", "source": d["source"],
                   "locations": [d["file"]], "provenance": "assumption"} for d in self.docs]
            return Fact(name, label, False, "assumption", f"not detected by the {self._sources_text()}", ev)
        missing = [path] if path else (["business.sectors"] if "sector" in spec else [])
        how = "not detected, cannot be ruled out" if detectable and self.docs else "unknown"
        ev = [{"type": "unanswered", "ref": m, "source": "profile.yaml", "locations": [], "provenance": "assumption"}
              for m in missing]
        return Fact(name, label, None, None, how + (f"; {', '.join(missing)} not set" if missing else ""), ev, missing)

    # --- expressions ------------------------------------------------------------------------
    def expr(self, e: Any) -> tuple[bool | None, list[str]]:
        """Evaluate an applicability expression: (value, names of the facts that decided it)."""
        if isinstance(e, str):
            if e.startswith("!"):
                v, names = self.expr(e[1:])
                return (None if v is None else not v), names
            return self.fact(e).value, [e]
        if isinstance(e, list):
            return self._combine("all", e)
        if isinstance(e, dict) and len(e) == 1:
            (op, args), = e.items()
            if op == "not":
                v, names = self.expr(args)
                return (None if v is None else not v), names
            if op in ("any", "all"):
                return self._combine(op, args)
        raise ValueError(f"Bad applicability expression: {e!r}")

    def _combine(self, op: str, items: list[Any]) -> tuple[bool | None, list[str]]:
        results = [self.expr(i) for i in items]

        def names(rs):
            return _dedupe(n for _, ns in rs for n in ns)

        decisive = False if op == "all" else True
        hit = [r for r in results if r[0] is decisive]
        if hit:
            return decisive, names(hit)
        unknown = [r for r in results if r[0] is None]
        if unknown:
            return None, names(unknown)
        return (not decisive), names(results)

    # --- legal pages, escalations -----------------------------------------------------------
    def _index_legal_pages(self) -> tuple[dict[str, list[dict[str, Any]]], list[str]]:
        mapping = self.rules.get("legal_pages") or {}
        aliases = self.rules.get("legal_page_aliases") or {}
        leads = {e["template"]: e["id"] for e in self.entries if e.get("template") and not e.get("consolidated_into")}
        index: dict[str, list[dict[str, Any]]] = {}
        unmapped: list[str] = []
        for s in self.signals:
            key = s.get("key", "")
            if not (key.startswith("legal_page.") or s.get("category") == "legal_page"):
                continue
            kind = key.split(".", 1)[1] if "." in key else ""
            kind = kind.strip().lower().replace("_", "-")
            kind = aliases.get(kind, kind)
            ids = mapping.get(kind) or ([kind] if kind in self.ids else []) or ([leads[kind]] if kind in leads else [])
            if not ids:
                unmapped.append(key)
                continue
            page = {"key": key, "source": s.get("source"),
                    "urls": [ev.get("location") for ev in s.get("evidence", []) if ev.get("location")]}
            for i in ids:
                index.setdefault(str(i), []).append(page)
        return index, _dedupe(unmapped)

    def _load_escalations(self) -> dict[str, dict[str, Any]]:
        raw = prof.get_field(self.profile, ESCALATIONS_FIELD) or {}
        out = {}
        for k, v in raw.items():
            eid = str(k).zfill(3)
            if not isinstance(v, dict) or v.get("status") not in ESCALATION_STATUSES or not v.get("reason"):
                self.warnings.append(f"Ignored escalation {eid}: needs status NEEDS_LEGAL_REVIEW or "
                                     f"NEEDS_VERIFICATION and a reason")
                continue
            if eid not in self.ids:
                self.warnings.append(f"Ignored escalation {eid}: no such catalog entry")
                continue
            src = self.prov.get(f"{ESCALATIONS_FIELD}.{eid}", "assumption")
            out[eid] = {"status": v["status"], "reason": str(v["reason"]), "source": src,
                        "provenance": normalise_provenance(src)}
        return out

    # --- entries ----------------------------------------------------------------------------
    def assess_entry(self, e: dict[str, Any]) -> dict[str, Any]:
        value, names = self.expr(e["applicability"])
        facts = [self.fact(n) for n in names]
        why = "; ".join(f.explain() for f in facts)
        missing: list[str] = []
        if value is False:
            status, reason = "NOT_APPLICABLE", f"Not applicable: {why}."
        elif value is None:
            missing = _dedupe(m for f in facts for m in f.missing)
            status = "NEEDS_VERIFICATION"
            reason = f"Cannot decide yet: {why}." + (f" Answer in profile.yaml: {', '.join(missing)}." if missing else "")
        elif e.get("review"):
            status, reason = "NEEDS_LEGAL_REVIEW", f"Applies: {why}. Needs legal review: {e['review']}"
        elif e.get("mandatory") == "required":
            status, reason = "REQUIRED", f"Required: {why}."
        elif e.get("required_if") is not None:
            cv, cnames = self.expr(e["required_if"])
            cfacts = [self.fact(n) for n in cnames if n not in names]
            facts += cfacts
            cwhy = "; ".join(self.fact(n).explain() for n in cnames)
            if cv is True:
                status, reason = "REQUIRED", f"Required: {why}; {cwhy}."
            else:
                status = "CONDITIONAL"
                reason = f"Applies: {why}. Mandatory only if: {cwhy}."
                if cv is None:
                    missing = _dedupe(m for f in cfacts for m in f.missing)
        elif e.get("mandatory") == "recommended":
            status, reason = "CONDITIONAL", f"Applies: {why}. Recommended good practice rather than a strict legal obligation."
        else:
            status, reason = "CONDITIONAL", f"Applies: {why}. Whether it is mandatory depends on the circumstances in the legal basis."

        evidence = _dedupe_evidence(ev for f in facts for ev in f.evidence)
        provenance = weakest(f.provenance for f in facts)
        result: dict[str, Any] = {
            "id": e["id"], "name": e["name"], "category": e.get("category"), "document_type": e.get("document_type"),
            "status": status, "reason": reason, "provenance": provenance, "evidence": evidence,
            "legal_basis": e.get("legal_basis", []), "missing_fields": missing,
            "rule_status": status, "rule_reason": reason,
            "template": e.get("template"), "consolidated_into": e.get("consolidated_into"),
            "generate": bool(e.get("generate")), "urls": [], "escalation": None,
        }
        pages = self.legal_pages.get(e["id"])
        if pages:
            urls = _dedupe(u for p in pages for u in p["urls"])
            result.update(status="ALREADY_EXISTS", urls=urls, provenance="observed",
                reason=f"Existing page found: {', '.join(urls) or ', '.join(p['key'] for p in pages)}. "
                       f"By the rules alone: {status}.",
                evidence=[{"type": "legal_page", "ref": p["key"], "source": p["source"], "locations": p["urls"],
                           "provenance": "observed"} for p in pages] + evidence)
        esc = self.escalations.get(e["id"])
        if esc:
            result.update(status=esc["status"], provenance=esc["provenance"], escalation=esc,
                          reason=f"Escalated: {esc['reason']} (before escalation: {result['status']}.)",
                          evidence=[{"type": "escalation", "ref": f"{ESCALATIONS_FIELD}.{e['id']}",
                                     "source": esc["source"], "locations": [], "value": esc["reason"],
                                     "provenance": esc["provenance"]}] + result["evidence"])
        assert result["status"] in STATUSES, result["status"]
        return result

    def run(self) -> dict[str, Any]:
        entries = [self.assess_entry(e) for e in self.entries]
        summary = {s: sum(1 for r in entries if r["status"] == s) for s in STATUSES}
        missing: dict[str, list[str]] = {}
        for r in entries:
            for m in r["missing_fields"]:
                missing.setdefault(m, []).append(r["id"])
        return {
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "inputs": {"signals": [{"file": d["file"], "source": d["source"], "target": d.get("target"),
                                    "count": len(d["signals"])} for d in self.docs]},
            "summary": summary,
            "missing_fields": missing,
            "unmapped_legal_pages": self.unmapped_pages,
            "warnings": self.warnings,
            "facts": {n: {"value": f.value, "provenance": f.provenance, "how": f.how, "missing": f.missing}
                      for n, f in sorted(self._facts.items())},
            "entries": entries,
        }


def _dedupe_evidence(items) -> list[dict[str, Any]]:
    seen, out = set(), []
    for ev in items:
        k = (ev["type"], ev["ref"], ev.get("source"))
        if k not in seen:
            seen.add(k)
            out.append(ev)
    return out
