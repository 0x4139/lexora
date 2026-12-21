"""Detection rules for the code scan.

Two kinds:
- DEPENDENCIES: package names in manifests (package.json, composer.json, requirements*.txt,
  pyproject.toml, Gemfile, go.mod) -> signal.
- PATTERNS: regexes over source files -> signal.

Each rule yields a signal key ``<category>.<provider>``. Issue #5 extends this table to
every category in the spec; the engine in scan_code.py does not change.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    key: str
    category: str
    vendor: str | None = None  # processor name, used to pre-fill processors[] later
    country: str | None = None


DEPENDENCIES: dict[str, Rule] = {
    "stripe": Rule("payments.stripe", "payments", "Stripe", "IE/US"),
    "@stripe/stripe-js": Rule("payments.stripe", "payments", "Stripe", "IE/US"),
    "@stripe/react-stripe-js": Rule("payments.stripe", "payments", "Stripe", "IE/US"),
    "stripe/stripe-php": Rule("payments.stripe", "payments", "Stripe", "IE/US"),
}

PATTERNS: list[tuple[str, Rule]] = [
    (r"googletagmanager\.com/gtag/js|gtag\(\s*['\"]config['\"]\s*,\s*['\"]G-", Rule("analytics.google_analytics", "analytics", "Google Analytics", "IE/US")),
    (r"js\.stripe\.com", Rule("payments.stripe", "payments", "Stripe", "IE/US")),
]
