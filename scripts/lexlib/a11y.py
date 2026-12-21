"""Automated accessibility scan with axe-core, run by the crawler on each page (check CK-20).

axe-core (MPL-2.0, ``scripts/assets/axe/``) is injected into the page with ``page.evaluate``
(not a ``<script>`` tag, so the site's Content-Security-Policy cannot block it) and run with the
WCAG 2.0 / 2.1 level A and AA rules only (``runOnly`` tags), violations only. The page record
gets::

    "accessibility": {"engine": "axe-core 4.13.0", "standard": "WCAG 2.1 AA",
                      "counts": {"critical": 1, "serious": 0, "moderate": 2, "minor": 0},   # rules
                      "nodes": {"critical": 3, ...},                                        # elements
                      "violations": [{"id": "image-alt", "impact": "critical", "help": "...",
                                      "help_url": "...", "wcag": ["wcag2a", "wcag111"],
                                      "nodes": 3, "targets": ["img.logo", ...]}]}

or ``{"engine": ..., "error": "..."}`` when the scan could not run. Automated rules find only
part of the WCAG failures; zero violations is not a conformance statement.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Any

from lexlib import ASSETS_DIR

AXE_VERSION = "4.13.0"
AXE_PATH = ASSETS_DIR / "axe" / "axe.min.js"
ENGINE = f"axe-core {AXE_VERSION}"
STANDARD = "WCAG 2.1 AA"
WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]
IMPACTS = ("critical", "serious", "moderate", "minor")
MAX_VIOLATIONS = 30
TIMEOUT_MS = 20000

RUN_JS = r"""async ([tags, timeoutMs, maxViolations]) => {
  if (!window.axe || typeof window.axe.run !== 'function') return { error: 'axe-core did not load in the page' };
  const timeout = new Promise((_, reject) => setTimeout(() => reject(new Error('axe-core timed out')), timeoutMs));
  try {
    const r = await Promise.race([window.axe.run(document, {
      runOnly: { type: 'tag', values: tags }, resultTypes: ['violations'] }), timeout]);
    return { violations: r.violations.slice(0, maxViolations).map(v => ({
      id: v.id, impact: v.impact || 'minor', help: v.help, help_url: v.helpUrl,
      wcag: (v.tags || []).filter(t => t.startsWith('wcag')), nodes: v.nodes.length,
      targets: v.nodes.slice(0, 3).map(n => [].concat(n.target || []).join(' ').slice(0, 200)) })),
      total: r.violations.length };
  } catch (e) { return { error: String((e && e.message) || e).slice(0, 200) }; }
}"""


@lru_cache(maxsize=1)
def _source() -> str | None:
    try:
        return AXE_PATH.read_text(encoding="utf-8")
    except OSError:
        return None


def summarise(raw: dict[str, Any]) -> dict[str, Any]:
    """Counts by impact (rules and affected elements) from the in-page result."""
    out: dict[str, Any] = {"engine": ENGINE, "standard": STANDARD}
    if raw.get("error"):
        return {**out, "error": raw["error"]}
    violations = raw.get("violations") or []
    counts = {k: 0 for k in IMPACTS}
    nodes = {k: 0 for k in IMPACTS}
    for v in violations:
        impact = v.get("impact") if v.get("impact") in IMPACTS else "minor"
        counts[impact] += 1
        nodes[impact] += v.get("nodes") or 0
    order = {k: i for i, k in enumerate(IMPACTS)}
    return {**out, "counts": counts, "nodes": nodes,
            "violations": sorted(violations, key=lambda v: (order.get(v.get("impact"), 9), v.get("id", "")))}


def scan(page: Any) -> dict[str, Any]:
    """Inject axe-core into a loaded page and run the WCAG 2.1 A/AA rules."""
    src = _source()
    if src is None:
        return {"engine": ENGINE, "standard": STANDARD, "error": f"axe-core not found at {AXE_PATH}"}
    try:
        page.evaluate("() => {\n" + src + "\n;return !!window.axe;\n}")
        raw = page.evaluate(RUN_JS, [WCAG_TAGS, TIMEOUT_MS, MAX_VIOLATIONS])
    except Exception as e:  # navigation mid-scan, CSP-less but broken page, closed target…
        return {"engine": ENGINE, "standard": STANDARD, "error": str(e).splitlines()[0][:200]}
    return summarise(raw or {"error": "no result"})
