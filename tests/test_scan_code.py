import json
import re
import time
from pathlib import Path

import pytest
import yaml

import scan_code
from lexlib import code_rules, processors

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
FIXTURE = FIXTURES / "shop"

EXPECTED = {
    "shop": {
        "forms.contact", "forms.login", "forms.newsletter", "analytics.google_analytics", "payments.stripe",
        "accounts.next_auth", "newsletter.mailchimp", "ai.openai",
    },
    "wordpress": {
        "ecommerce.woocommerce", "payments.netopia", "newsletter.mailchimp", "consent.complianz",
        "shipping.fan_courier", "invoicing.smartbill", "forms.contact", "analytics.google_tag_manager",
        "embeds.google_fonts", "advertising.meta_pixel", "chat.smartsupp", "ugc.comments",
    },
    "django": {
        "accounts.django_allauth", "ai.anthropic", "analytics.plausible", "email.sendgrid", "error_tracking.sentry",
        "hosting.aws", "hosting.hetzner", "payments.euplatesc", "reviews.own", "ugc.reviews", "uploads.python",
        "uploads.s3",
    },
    "rails": {
        "accounts.devise", "ai.openai", "analytics.microsoft_clarity", "chat.crisp", "consent.cookiebot",
        "email.mailgun", "error_tracking.bugsnag", "invoicing.oblio", "shipping.sameday", "ugc.comments",
        "uploads.cloudinary", "uploads.rails",
    },
    "go": {
        "accounts.password_hashing", "ai.openai", "api.graphql", "api.openapi", "email.aws_ses", "embeds.hcaptcha",
        "embeds.mapbox", "embeds.youtube", "error_tracking.sentry", "hosting.aws", "payments.payu", "payments.stripe",
        "shipping.cargus", "uploads.go",
    },
    "saas": {
        "accounts.next_auth", "ai.openai", "ai.vercel_ai_sdk", "api.openapi", "email.postmark",
        "error_tracking.sentry", "forms.login", "hosting.vercel", "payments.stripe", "subscriptions.stripe_billing",
    },
}

# Every category the issue / spec asks the scanner to cover.
CATEGORIES = {
    "payments", "analytics", "advertising", "newsletter", "email", "ai", "chat", "accounts", "uploads", "ugc",
    "reviews", "subscriptions", "api", "embeds", "error_tracking", "hosting", "consent", "ecommerce", "invoicing",
    "shipping",
}


def keys(path: Path) -> set[str]:
    return {s.key for s in scan_code.scan(path)}


# ------------------------------------------------------------------------- fixtures

def test_fixture_shop_signals_exact():
    assert keys(FIXTURE) == EXPECTED["shop"]


@pytest.mark.parametrize("name", ["wordpress", "django", "rails", "go", "saas"])
def test_multi_language_fixture_signals_exact(name):
    assert keys(FIXTURES / name) == EXPECTED[name]


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_signal_has_file_line_evidence_and_excerpt(name):
    root = FIXTURES / name
    for s in scan_code.scan(root):
        assert s.evidence, s.key
        assert len({e.location for e in s.evidence}) == len(s.evidence), s.key
        for e in s.evidence:
            path, line = e.location.rsplit(":", 1)
            lines = (root / path).read_text(encoding="utf-8").splitlines()
            assert 1 <= int(line) <= len(lines), e.location
            assert e.detail["excerpt"], (s.key, e.location)
            assert e.detail["excerpt"].rstrip("…").strip()[:20] in lines[int(line) - 1], (s.key, e.location)


def test_fixture_readmes_list_the_expected_signals():
    for name, expected in EXPECTED.items():
        readme = (FIXTURES / name / "README.md").read_text(encoding="utf-8")
        assert set(re.findall(r"^\| `([\w.]+)` \|", readme, re.M)) == expected, name


def test_contact_form_evidence_points_at_form():
    s = next(s for s in scan_code.scan(FIXTURE) if s.key == "forms.contact")
    assert s.evidence[0].location == "app/contact/page.tsx:5"
    assert {"email", "message", "name", "phone"} <= set(s.evidence[0].detail["fields"])


def test_vendor_evidence_carries_vendor_and_country():
    s = next(s for s in scan_code.scan(FIXTURE) if s.key == "payments.stripe")
    manifest = next(e for e in s.evidence if e.type == "manifest")
    assert manifest.location == "package.json:10"
    assert manifest.detail == {"excerpt": '"stripe": "17.4.0",', "dependency": "stripe", "ecosystem": "npm",
                               "vendor": "Stripe", "country": "IE/US"}


def test_wordpress_plugins_detected_from_header_without_scanning_plugin_code():
    signals = {s.key: s for s in scan_code.scan(FIXTURES / "wordpress")}
    ev = signals["payments.netopia"].evidence[0]
    assert ev.location == "wp-content/plugins/netopia-payments/netopia-payments.php:3"
    assert ev.detail["wordpress_plugin"] == "netopia-payments"
    # PayPal URL inside woocommerce/includes, Stripe in uploads/, OpenAI in wp-includes: all skipped
    assert not {"payments.paypal", "payments.stripe", "ai.openai"} & set(signals)


def test_secrets_are_redacted_from_excerpts():
    s = next(s for s in scan_code.scan(FIXTURES / "go") if s.key == "payments.stripe")
    excerpts = [e.detail["excerpt"] for e in s.evidence]
    assert 'stripe.Key = "sk_test_…"' in excerpts
    assert not any("DUMMYFIXTURE" in x for x in excerpts)


# --------------------------------------------------------------- manifests and files

def test_manifest_parsers_across_ecosystems(tmp_path):
    (tmp_path / "requirements.txt").write_text("# deps\nDjango==5.1\nstripe>=10 ; python_version>'3'\n-e .\n")
    (tmp_path / "py").mkdir()
    (tmp_path / "py" / "pyproject.toml").write_text(
        '[tool.poetry.dependencies]\npython = "^3.12"\nmailchimp3 = "^3.0"\n[tool.poetry.group.dev.dependencies]\nsentry-sdk = "*"\n')
    (tmp_path / "pipenv").mkdir()
    (tmp_path / "pipenv" / "Pipfile").write_text('[packages]\nopenai = "*"\n')
    (tmp_path / "composer.json").write_text(json.dumps(
        {"require": {"wpackagist-plugin/woocommerce": "^9", "laravel/breeze": "^2"}, "require-dev": {"sentry/sentry": "*"}}))
    (tmp_path / "go.mod").write_text("module x\n\nrequire github.com/clerk/clerk-sdk-go/v2 v2.1.0\n")
    (tmp_path / "Gemfile").write_text('gem "stripe"\ngem "devise", "~> 4.9"\n')
    signals = {s.key: s for s in scan_code.scan(tmp_path)}
    assert set(signals) == {"payments.stripe", "newsletter.mailchimp", "error_tracking.sentry", "ai.openai",
                            "ecommerce.woocommerce", "accounts.laravel_auth", "accounts.clerk", "accounts.devise"}
    stripe_locations = {e.location for e in signals["payments.stripe"].evidence}
    assert stripe_locations == {"requirements.txt:3", "Gemfile:1"}
    assert signals["accounts.clerk"].evidence[0].location == "go.mod:3"


def test_hosting_from_config_files(tmp_path):
    (tmp_path / "vercel.json").write_text('{\n  "rewrites": []\n}\n')
    (tmp_path / "netlify.toml").write_text('[build]\ncommand = "npm run build"\n')
    (tmp_path / "wrangler.toml").write_text('name = "site"\n')
    (tmp_path / "Dockerfile").write_text("FROM europe-docker.pkg.dev/proj/img:1\n")
    (tmp_path / ".github" / "workflows").mkdir(parents=True)
    (tmp_path / ".github" / "workflows" / "deploy.yml").write_text("steps:\n  - uses: digitalocean/action-doctl@v2\n")
    (tmp_path / "infra").mkdir()
    (tmp_path / "infra" / "main.tf").write_text('provider "azurerm" {\n  features {}\n}\n')
    signals = {s.key: s for s in scan_code.scan(tmp_path)}
    assert set(signals) == {"hosting.vercel", "hosting.netlify", "hosting.cloudflare", "hosting.gcp",
                            "hosting.digitalocean", "hosting.azure"}
    assert signals["hosting.vercel"].evidence[0].location == "vercel.json:2"
    assert signals["hosting.digitalocean"].evidence[0].location == ".github/workflows/deploy.yml:2"


def test_env_files_never_read_but_env_examples_are_without_values(tmp_path):
    (tmp_path / ".env").write_text("OPENAI_API_KEY=sk-proj-realsecretvalue123456\n")
    (tmp_path / ".env.example").write_text("# keys\nRESEND_API_KEY=re_change_me\n")
    signals = {s.key: s for s in scan_code.scan(tmp_path)}
    assert set(signals) == {"email.resend"}
    assert signals["email.resend"].evidence[0].detail["excerpt"] == "RESEND_API_KEY=…"


# ------------------------------------------------------------------ evidence bounds

def test_evidence_is_bounded_and_deduplicated(tmp_path):
    for i in range(20):
        (tmp_path / f"f{i}.js").write_text("\n".join(f"fetch('https://api.stripe.com/v1/x{j}'); // api.stripe.com"
                                                       for j in range(30)))
    (s,) = scan_code.scan(tmp_path)
    locations = [e.location for e in s.evidence]
    assert len(locations) == scan_code.MAX_EVIDENCE == len(set(locations))
    per_file: dict[str, int] = {}
    for loc in locations:
        per_file[loc.rsplit(":", 1)[0]] = per_file.get(loc.rsplit(":", 1)[0], 0) + 1
    assert max(per_file.values()) <= scan_code.MAX_EVIDENCE_PER_FILE


def test_long_lines_are_excerpted_around_the_match(tmp_path):
    (tmp_path / "bundle.js").write_text("var a=1;" * 500 + "load('https://js.stripe.com/v3');" + "var b=2;" * 500)
    (s,) = scan_code.scan(tmp_path)
    excerpt = s.evidence[0].detail["excerpt"]
    assert "js.stripe.com" in excerpt and len(excerpt) <= scan_code.EXCERPT_LEN + 2


# ---------------------------------------------------------------------- rule table

def test_rules_cover_every_category():
    assert {r.category for r in code_rules.RULES_BY_KEY.values()} == CATEGORIES


@pytest.mark.parametrize("ecosystem", code_rules.ECOSYSTEMS)
def test_dependency_rules_for_every_ecosystem(ecosystem):
    exact = code_rules.DEPENDENCIES_BY_ECOSYSTEM[ecosystem].values()
    prefixes = [r for _, r in code_rules.DEPENDENCY_PREFIXES[ecosystem]]
    covered = {r.category for r in [*exact, *prefixes]}
    assert {"payments", "ai", "accounts", "error_tracking", "api", "hosting"} <= covered, covered
    assert covered & {"newsletter", "email"}


def test_rule_table_is_consistent():
    for key, rule in code_rules.RULES_BY_KEY.items():
        assert rule.key == key and key.startswith(rule.category + ".")
        assert rule.purpose, key
        if rule.vendor:
            assert rule.country, key
    for rx, _ in code_rules.PATTERNS:
        re.compile(rx, re.I)
    for _, needles in ((r, n) for _, r, n in scan_code._PATTERNS):
        assert needles is None or min(map(len, needles)) >= 3


def test_prefilter_literals_never_hide_a_match():
    samples = {
        r"secure\.(snd\.)?payu\.(ro|com)": "https://secure.snd.payu.com/x",
        r"(?-i:\bclass\s+(Post|Product|Blog)?Comment\b)": "class BlogComment(models.Model)",
        r"(?:js\.stripe\.com)|(?:\bloadStripe\()": "LOADSTRIPE(",
    }
    for rx, text in samples.items():
        assert re.search(rx, text, re.I)
        assert any(n in text.lower() for n in scan_code.required_literals(rx)), rx


@pytest.mark.parametrize("ecosystem,name,key", [
    ("go", "github.com/stripe/stripe-go/v81", "payments.stripe"),
    ("go", "github.com/aws/aws-sdk-go-v2/service/s3", "hosting.aws"),
    ("npm", "@ai-sdk/openai", "ai.openai"),
    ("npm", "@ai-sdk/xai", "ai.vercel_ai_sdk"),
    ("npm", "@sentry/nextjs", "error_tracking.sentry"),
    ("pypi", "Sentry_SDK", "error_tracking.sentry"),
    ("composer", "laravel/cashier", "subscriptions.stripe_billing"),
    ("gem", "aws-sdk-s3", "hosting.aws"),
])
def test_match_dependency(ecosystem, name, key):
    assert code_rules.match_dependency(ecosystem, name).key == key


# --------------------------------------------------------------------- performance

def test_large_repo_scans_fast_and_skips_vendor_dirs(tmp_path):
    body = "\n".join(f"export function f{i}(x: number) {{ return x * {i}; }} // helper {i}" for i in range(120))
    for d in range(30):
        src = tmp_path / "src" / f"module{d}"
        src.mkdir(parents=True)
        for f in range(100):
            (src / f"file{f}.ts").write_text(body)
    (tmp_path / "src" / "module0" / "pay.ts").write_text("import Stripe from 'stripe';\nnew Stripe(key);\n")
    for skipped in ("node_modules/openai", "vendor/mailgun", "dist", "build", ".next/server", "__pycache__"):
        d = tmp_path / skipped
        d.mkdir(parents=True)
        for f in range(50):
            (d / f"x{f}.js").write_text("fetch('https://api.openai.com'); fetch('https://api.mailgun.net');\n" + body)
    start = time.perf_counter()
    signals = scan_code.scan(tmp_path)
    elapsed = time.perf_counter() - start
    assert {s.key for s in signals} == {"payments.stripe"}
    assert elapsed < 60, f"scan of 3,300 files took {elapsed:.1f}s"


def test_skips_dependency_dirs(tmp_path):
    (tmp_path / "node_modules" / "x").mkdir(parents=True)
    (tmp_path / "node_modules" / "x" / "f.html").write_text('<form><input type="email"></form>')
    assert scan_code.scan(tmp_path) == []


# ----------------------------------------------------------------------- processors

def test_processors_from_shop_signals():
    entries = processors.from_signals(scan_code.scan(FIXTURE))
    assert [e["name"] for e in entries] == ["Google Analytics", "Mailchimp (Intuit)", "OpenAI", "Stripe"]
    stripe = entries[-1]
    assert stripe == {"name": "Stripe", "purpose": "procesarea plăților online cu cardul",
                      "purpose_en": "online card payments", "country": "IE/US",
                      "provenance": "observed:code", "signals": ["payments.stripe"]}
    assert all(e["purpose"] and e["country"] for e in entries)


def test_processor_purposes_and_countries_are_romanian():
    """Pre-filled processors are printed in Romanian documents (privacy policy, ROPA, DPA)."""
    english = re.compile(r"\b(and|or|the|of|for|via|with|loaded|from|optional|dependent|tracking|payments|hosting|"
                         r"self-hosted|global edge|region)\b", re.I)
    for key, rule in code_rules.RULES_BY_KEY.items():
        if not rule.vendor:
            continue
        ro = code_rules.purpose_ro(rule)
        assert ro, f"{key}: add a Romanian purpose for {rule.purpose!r} to code_rules.PURPOSES_RO"
        assert not english.search(ro), (key, ro)
        country = code_rules.country_ro(rule.country)
        assert not english.search(re.sub(r"\([^)]*Cloud\)", "", country)), (key, country)
        codes = lambda c: re.findall(r"\b[A-Z]{2}\b", re.sub(r"\([^)]*\)", "", c))  # noqa: E731
        assert codes(rule.country) == codes(country), key  # ISO codes are kept
    assert code_rules.country_ro("US (global edge)") == "US (rețea globală de servere)"
    (entry,) = processors.from_signals([{"key": "error_tracking.sentry"}])
    assert entry["purpose"] == "monitorizarea erorilor tehnice" and entry["purpose_en"] == "error tracking"
    assert entry["country"] == "US (regiune UE disponibilă opțional)"


def test_processors_merge_signals_of_one_vendor():
    (entry,) = processors.from_signals([{"key": "payments.stripe"}, {"key": "subscriptions.stripe_billing"},
                                        {"key": "accounts.next_auth"}, {"key": "forms.contact"}])
    assert entry["purpose"] == "procesarea plăților online cu cardul; facturarea abonamentelor"
    assert entry["purpose_en"] == "online card payments; subscription billing"
    assert entry["signals"] == ["payments.stripe", "subscriptions.stripe_billing"]


def test_prefill_never_overwrites_user_entries_and_refreshes_observed_ones():
    user_stripe = {"name": "stripe", "purpose": "plăți cu cardul", "country": "IE", "transfer_mechanism": "SCC"}
    web_entry = {"name": "Hotjar (Contentsquare)", "purpose": "x", "country": "MT", "provenance": "observed:web"}
    refined = {"name": "OpenAI", "purpose": "asistent produse", "country": "US", "provenance": "observed:code",
               "transfer_mechanism": "DPF", "signals": ["ai.openai"]}
    stale = {"name": "Crisp", "purpose": "live chat", "country": "FR", "provenance": "observed:code"}
    profile = {"processors": [user_stripe, web_entry, refined, stale]}
    summary = processors.prefill(profile, scan_code.scan(FIXTURE))
    names = [p["name"] for p in profile["processors"]]
    assert names == ["stripe", "Hotjar (Contentsquare)", "OpenAI", "Google Analytics", "Mailchimp (Intuit)"]
    assert profile["processors"][0] is user_stripe and user_stripe == {
        "name": "stripe", "purpose": "plăți cu cardul", "country": "IE", "transfer_mechanism": "SCC"}
    assert profile["processors"][2]["purpose"] == "asistent produse"  # refined observed entry kept as is
    assert summary == {"added": ["Google Analytics", "Mailchimp (Intuit)"], "removed": ["Crisp"],
                       "kept": ["stripe"], "changed": True}
    # idempotent: a second run changes nothing
    assert processors.prefill(profile, scan_code.scan(FIXTURE))["changed"] is False


def test_main_writes_signal_file_and_prefills_profile(tmp_path):
    out = tmp_path / "legal"
    assert scan_code.main([str(FIXTURE), "--out", str(out)]) == 0
    doc = json.loads((out / ".lexora" / "signals.code.json").read_text())
    assert {s["key"] for s in doc["signals"]} == EXPECTED["shop"]
    assert all(s["source"] == "code" and s["provenance"] == "observed" for s in doc["signals"])
    profile = yaml.safe_load((out / "profile.yaml").read_text())
    assert {p["name"] for p in profile["processors"]} == {"Stripe", "Google Analytics", "Mailchimp (Intuit)", "OpenAI"}
    assert all(p["provenance"] == "observed:code" and p["purpose"] and p["country"] for p in profile["processors"])


def test_main_no_processors_flag_leaves_profile_alone(tmp_path):
    out = tmp_path / "legal"
    assert scan_code.main([str(FIXTURE), "--out", str(out), "--no-processors"]) == 0
    assert not (out / "profile.yaml").exists()
