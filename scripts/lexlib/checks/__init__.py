"""Website compliance checks (CK-01 … CK-23, see the spec's "Website compliance checks").

A check is a pure function of the crawl output: it receives a ``CheckInput`` (the
crawl's ``web_meta`` plus the web signals, and ``legal/profile.yaml`` for the ANAF data
CK-13 compares with) and returns a ``CheckResult``. Register
it with ``@check("CK-xx")`` in a module of this package; ``run_all`` imports every
module here, so adding a check never touches the crawler.

``legal/.lexora/checks.json`` schema (written by crawl.py, read by the report)::

    {
      "schema_version": 1,
      "generated_at": "2026-12-21T10:00:00+00:00",
      "target": "https://site.ro/",               # crawl start URL
      "browser": "chromium-local",                # same as web_meta.browser
      "checks": [
        {
          "id": "CK-19",
          "title": "security.txt present and valid (RFC 9116)",
          "result": "pass" | "fail" | "inconclusive" | "not_applicable",
          "summary": "one line, human readable (English)",
          "evidence": [{"type": "url" | "header" | "cookie" | "request" | "form" | "screenshot" | "html",
                        "location": "<url>", "detail": {...}}],
          "legal_basis": ["RFC 9116", ...],
          "inventory_ids": ["011", ...]
        }
      ],
      "not_run": ["CK-01", ...]                   # catalog checks with no implementation yet
    }

Heuristic checks answer ``inconclusive`` when unsure, never a guessed ``pass``.
A check that raises is reported as ``inconclusive`` with the error in ``summary``.
"""

from __future__ import annotations

import importlib
import json
import pkgutil
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from lexlib.signals import Evidence

RESULTS = ("pass", "fail", "inconclusive", "not_applicable")
SCHEMA_VERSION = 1


@dataclass(frozen=True)
class CheckSpec:
    id: str
    title: str
    legal_basis: tuple[str, ...]
    inventory_ids: tuple[str, ...]


def _spec(id: str, title: str, basis: list[str], inv: list[str]) -> tuple[str, CheckSpec]:
    return id, CheckSpec(id, title, tuple(basis), tuple(inv))


CATALOG: dict[str, CheckSpec] = dict([
    _spec("CK-01", "No non-essential cookies / local storage before consent",
          ["Legea 506/2004 art. 4 alin. (5)"], ["052", "054", "055"]),
    _spec("CK-02", "No requests to tracking/advertising hosts before consent",
          ["Legea 506/2004 art. 4 alin. (5)", "GDPR art. 6"], ["052", "057", "059"]),
    _spec("CK-03", "Consent banner present when non-essential cookies/trackers exist",
          ["Legea 506/2004 art. 4"], ["052"]),
    _spec("CK-04", "Reject-all on the first layer with prominence comparable to accept-all",
          ["Legea 506/2004 art. 4 alin. (5^2)-(5^6) (Legea 219/2026)", "EDPB Cookie Banner Taskforce report"],
          ["052", "053"]),
    _spec("CK-05", "Reject works: no non-essential cookies/trackers after rejecting",
          ["Legea 506/2004 art. 4 alin. (5)"], ["053", "060"]),
    _spec("CK-06", "No pre-ticked non-essential categories in the settings layer",
          ["Legea 506/2004 (Legea 219/2026)", "GDPR art. 4(11), 7"], ["053"]),
    _spec("CK-07", "Consent settings can be reopened from every page",
          ["GDPR art. 7(3)", "Legea 506/2004 (Legea 219/2026)"], ["053", "060"]),
    _spec("CK-08", "Cookie policy and privacy policy linked from the banner and footer",
          ["GDPR art. 12-13", "Legea 506/2004 art. 4"], ["014", "051"]),
    _spec("CK-09", "Third-party hosts mapped to vendor and country (transfers outside the EEA)",
          ["GDPR art. 13(1)(e)-(f), 44-49"], ["028", "030", "057"]),
    _spec("CK-10", "SAL pictogram present and linking to https://reclamatiisal.anpc.ro",
          ["OG 38/2015", "Ordinul ANPC 449/2022 (modificat prin Ordinul 270/2026)"], ["084"]),
    _spec("CK-11", "No stale SOL/ODR link (ec.europa.eu/consumers/odr)",
          ["Regulamentul (UE) 2024/3228"], ["084", "085"]),
    _spec("CK-12", "Online withdrawal function „retrageți-vă din contract aici” reachable",
          ["OUG 34/2014 art. 11^1 (OUG 18/2026)"], ["069"]),
    _spec("CK-13", "Company identification on the site, matching ANAF",
          ["Legea 365/2002 art. 5"], ["003", "004", "005"]),
    _spec("CK-14", "Reduced prices show the prior lowest price of the last 30 days",
          ["HG 947/2000 art. 4^1", "Directiva 98/6/CE art. 6a"], ["080"]),
    _spec("CK-15", "EU harmonised legal-guarantee notice on shops selling goods",
          ["Regulamentul (UE) 2025/1960", "OUG 34/2014"], ["071"]),
    _spec("CK-16", "Forms: privacy info near the form, no pre-ticked marketing consent, separate from T&C",
          ["GDPR art. 7, 13", "Legea 506/2004 art. 12"], ["015", "016", "017"]),
    _spec("CK-17", "Forms posted over HTTPS, first-party or to a third-party processor",
          ["GDPR art. 32", "GDPR art. 28"], ["015", "028"]),
    _spec("CK-18", "HTTPS everywhere, HSTS header, no mixed content",
          ["GDPR art. 32"], ["011", "191"]),
    _spec("CK-19", "security.txt present and valid (RFC 9116), Expires in the future",
          ["RFC 9116", "OUG 155/2024 art. 36 (bună practică)"], ["011", "215", "218"]),
    _spec("CK-20", "Automated accessibility scan (WCAG 2.1 AA); accessibility statement linked",
          ["Legea 232/2022", "EN 301 549"], ["010", "146", "147"]),
    _spec("CK-21", "AI chatbot widget discloses that the user is talking to an AI",
          ["Regulamentul (UE) 2024/1689 art. 50 alin. (1)"], ["155"]),
    _spec("CK-22", "Legal pages in Romanian",
          ["Legea 500/2004", "OUG 34/2014"], ["013"]),
    _spec("CK-23", "Legal pages reachable from the footer of every crawled page",
          ["Legea 365/2002 art. 5", "OUG 34/2014 art. 6"], ["003", "004"]),
])


@dataclass
class CheckInput:
    meta: dict[str, Any]  # the crawl's web_meta (pages, probes, browser, …)
    signals: list[dict[str, Any]] = field(default_factory=list)  # web signals (asdict form)
    profile: dict[str, Any] = field(default_factory=dict)  # legal/profile.yaml (CK-13 reads company.* from ANAF)

    @property
    def pages(self) -> list[dict[str, Any]]:
        return self.meta.get("pages", [])

    @property
    def probes(self) -> dict[str, Any]:
        return self.meta.get("probes", {})


@dataclass
class CheckResult:
    id: str
    title: str
    result: str
    summary: str
    evidence: list[Evidence] = field(default_factory=list)
    legal_basis: list[str] = field(default_factory=list)
    inventory_ids: list[str] = field(default_factory=list)


def result(check_id: str, outcome: str, summary: str, evidence: list[Evidence] | None = None) -> CheckResult:
    """Build a result, filling title / legal basis / inventory ids from the catalog."""
    if outcome not in RESULTS:
        raise ValueError(f"{check_id}: result must be one of {RESULTS}, got {outcome!r}")
    spec = CATALOG[check_id]
    return CheckResult(spec.id, spec.title, outcome, summary, list(evidence or []),
                       list(spec.legal_basis), list(spec.inventory_ids))


CheckFn = Callable[[CheckInput], CheckResult]
REGISTRY: dict[str, CheckFn] = {}


def check(check_id: str) -> Callable[[CheckFn], CheckFn]:
    if check_id not in CATALOG:
        raise KeyError(f"{check_id} is not in the check catalog")

    def register(fn: CheckFn) -> CheckFn:
        REGISTRY[check_id] = fn
        return fn

    return register


def _load_modules() -> None:
    for mod in pkgutil.iter_modules(__path__):
        importlib.import_module(f"{__name__}.{mod.name}")


def run_all(inp: CheckInput) -> list[CheckResult]:
    _load_modules()
    out: list[CheckResult] = []
    for cid in sorted(REGISTRY):
        try:
            out.append(REGISTRY[cid](inp))
        except Exception as e:  # a broken heuristic must not sink the crawl
            out.append(result(cid, "inconclusive", f"check failed to run: {type(e).__name__}: {e}"))
    return out


def write(path: Path, results: list[CheckResult], target: str, browser: str | None) -> dict[str, Any]:
    path.parent.mkdir(parents=True, exist_ok=True)
    ran = {r.id for r in results}
    doc = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "target": target,
        "browser": browser,
        "checks": [asdict(r) for r in sorted(results, key=lambda r: r.id)],
        "not_run": [cid for cid in CATALOG if cid not in ran],
    }
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
    return doc
