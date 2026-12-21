"""Detection rules for the code scan.

Every third-party service or feature is declared once, with ``service(...)``, and lands in
the lookup tables the engine in scan_code.py uses:

- DEPENDENCIES_BY_ECOSYSTEM / DEPENDENCY_PREFIXES: package names in manifests
  (npm package.json, composer.json, PyPI requirements*.txt / pyproject.toml / Pipfile,
  Ruby Gemfile, Go go.mod). A name ending in ``*`` is a prefix (``@sentry/*``).
- PATTERNS: regexes over source files (case-insensitive unless a part says ``(?-i:...)``).
- WP_PLUGINS: regexes over a WordPress plugin's folder slug and its ``Plugin Name:`` header
  (``wp-content/plugins/<slug>``, or ``wpackagist-plugin/<slug>`` in composer.json).
- FILES: (path regex, content regex or None) for config files such as vercel.json,
  terraform, Dockerfiles, GitHub workflows, OpenAPI specs and GraphQL schemas.

Each rule yields a signal key ``<category>.<provider>``. Categories match the template
flags in templates/CONVENTIONS.md (``signals.<category>``): payments, analytics,
advertising, newsletter (marketing e-mail), email (transactional e-mail), ai, chat,
accounts, uploads, ugc, reviews, subscriptions, api, embeds, error_tracking, hosting,
consent (cookie consent managers), ecommerce, invoicing, shipping. The ``forms`` category
comes from the form detector in scan_code.py.

``vendor`` is the processor name used to pre-fill ``processors[]`` (None for libraries that
run in-house and send data nowhere, e.g. next-auth or multer). ``purpose`` is a short
English phrase. ``country`` is where the vendor processes data, as best known: ISO codes,
``IE/US`` = EU entity with transfers to the US, ``region-dependent`` = chosen by the
customer, a trailing ``?`` = not verified, confirm with the user.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    key: str
    category: str
    vendor: str | None = None  # processor name, pre-fills processors[]; None = no third party
    country: str | None = None
    purpose: str | None = None


ECOSYSTEMS = ("npm", "composer", "pypi", "gem", "go")

DEPENDENCIES_BY_ECOSYSTEM: dict[str, dict[str, Rule]] = {e: {} for e in ECOSYSTEMS}
DEPENDENCY_PREFIXES: dict[str, list[tuple[str, Rule]]] = {e: [] for e in ECOSYSTEMS}
DEPENDENCIES: dict[str, Rule] = {}  # flat view over all ecosystems (normalised names)
PATTERNS: list[tuple[str, Rule]] = []
WP_PLUGINS: list[tuple[str, Rule]] = []
FILES: list[tuple[str, str | None, Rule]] = []
RULES_BY_KEY: dict[str, Rule] = {}


def normalize(ecosystem: str, name: str) -> str:
    n = name.strip().lower()
    if ecosystem == "pypi":
        n = re.sub(r"[-_.]+", "-", n)
    elif ecosystem == "go":
        n = re.sub(r"/v\d+$", "", n)
    return n


def service(key: str, vendor: str | None, purpose: str, country: str | None, *,
            npm=(), composer=(), pypi=(), gem=(), go=(), wp=(), src=(), files=()) -> Rule:
    if key in RULES_BY_KEY:
        raise ValueError(f"duplicate rule key {key}")
    rule = Rule(key, key.split(".", 1)[0], vendor, country, purpose)
    RULES_BY_KEY[key] = rule
    for eco, names in (("npm", npm), ("composer", composer), ("pypi", pypi), ("gem", gem), ("go", go)):
        for raw in names:
            if raw.endswith("*"):
                DEPENDENCY_PREFIXES[eco].append((normalize(eco, raw[:-1]), rule))
            else:
                n = normalize(eco, raw)
                DEPENDENCIES_BY_ECOSYSTEM[eco][n] = rule
                DEPENDENCIES.setdefault(n, rule)
    if src:
        PATTERNS.append(("|".join(f"(?:{s})" for s in src), rule))
    WP_PLUGINS.extend((w, rule) for w in wp)
    FILES.extend((path_rx, content_rx, rule) for path_rx, content_rx in files)
    return rule


def match_dependency(ecosystem: str, name: str) -> Rule | None:
    n = normalize(ecosystem, name)
    table = DEPENDENCIES_BY_ECOSYSTEM[ecosystem]
    if n in table:
        return table[n]
    if ecosystem == "go":  # a sub-package of a known module
        parts = n.split("/")
        for i in range(len(parts) - 1, 1, -1):
            parent = "/".join(parts[:i])
            if parent in table:
                return table[parent]
    for prefix, rule in DEPENDENCY_PREFIXES[ecosystem]:
        if n.startswith(prefix):
            return rule
    return None


# Paths used by several hosting rules.
TF = r"\.tf$"
WORKFLOW = r"(^|/)\.github/workflows/[^/]+\.ya?ml$"
DOCKER = r"(^|/)(Dockerfile[^/]*|[^/]*\.dockerfile|docker-compose[^/]*\.ya?ml|compose\.ya?ml)$"

# --------------------------------------------------------------------------- payments
service("payments.stripe", "Stripe", "online card payments", "IE/US",
        npm=["stripe", "@stripe/*"], composer=["stripe/stripe-php"], pypi=["stripe", "dj-stripe"],
        gem=["stripe", "stripe-rails"], go=["github.com/stripe/stripe-go"],
        wp=[r"^woocommerce-gateway-stripe$", r"stripe"],
        src=[r"js\.stripe\.com", r"api\.stripe\.com", r"checkout\.stripe\.com", r"\bloadStripe\(",
             r"new\s+Stripe\(", r"\\Stripe\\", r"\bStripe::", r"\bstripe\.Key\s*=", r"STRIPE_[A-Z_]*KEY"])
service("payments.netopia", "NETOPIA Payments (mobilPay)", "online card payments", "RO",
        composer=["netopia/payment", "netopia/payment2"],
        wp=[r"netopia", r"mobilpay"],
        src=[r"mobilpay\.ro", r"netopia-payments\.com", r"\bmobilpay\b", r"\bnetopia\b"])
service("payments.euplatesc", "EuPlătesc", "online card payments", "RO",
        wp=[r"eu-?pl[aă]tesc"],
        src=[r"euplatesc\.ro", r"\beuplatesc\b"])
service("payments.payu", "PayU", "online card payments", "RO/NL?",
        composer=["openpayu/openpayu"],
        wp=[r"\bpayu\b"],
        src=[r"secure\.(snd\.)?payu\.(ro|com)", r"\bpayu\.ro\b", r"\bpayu\b"])
service("payments.paypal", "PayPal", "online payments", "LU/US",
        npm=["@paypal/*", "paypal-rest-sdk"],
        composer=["paypal/rest-api-sdk-php", "paypal/paypal-checkout-sdk", "paypal/paypal-server-sdk"],
        pypi=["paypalrestsdk", "paypal-checkout-serversdk", "paypal-server-sdk"],
        gem=["paypal-sdk-rest", "paypal-checkout-sdk"], go=["github.com/plutov/paypal"],
        wp=[r"paypal"],
        src=[r"paypal\.com/sdk/js", r"paypalobjects\.com", r"api(-m)?\.(sandbox\.)?paypal\.com", r"paypal\.Buttons\("])
service("payments.revolut", "Revolut", "online payments", "LT/GB",
        npm=["@revolut/*"], wp=[r"revolut"],
        src=[r"merchant\.revolut\.com", r"\bRevolutCheckout\b"])
service("payments.braintree", "Braintree (PayPal)", "online card payments", "LU/US",
        npm=["braintree", "braintree-web", "braintree-web-drop-in"], composer=["braintree/braintree_php"],
        pypi=["braintree"], gem=["braintree"], go=["github.com/braintree-go/braintree-go"],
        wp=[r"braintree"], src=[r"js\.braintreegateway\.com", r"braintree\.dropin"])
service("payments.adyen", "Adyen", "online card payments", "NL",
        npm=["@adyen/*"], composer=["adyen/php-api-library"], pypi=["adyen"], gem=["adyen-ruby-api-library"],
        go=["github.com/adyen/adyen-go-api-library"], wp=[r"adyen"],
        src=[r"checkoutshopper-(live|test)\.adyen\.com", r"\bAdyenCheckout\("])
service("payments.mollie", "Mollie", "online payments", "NL",
        npm=["@mollie/*"], composer=["mollie/mollie-api-php", "mollie/laravel-mollie"], pypi=["mollie-api-python"],
        gem=["mollie-api-ruby"], wp=[r"mollie"], src=[r"api\.mollie\.com"])
service("payments.klarna", "Klarna", "buy-now-pay-later payments", "SE",
        wp=[r"klarna"], src=[r"\.klarna\.com", r"\bKlarna\.Payments\b"])
service("payments.bt_ipay", "Banca Transilvania (iPay)", "online card payments", "RO",
        wp=[r"\bbt-?ipay\b", r"banca-?transilvania"], src=[r"ecclients\.btrl\.ro"])
service("payments.twispay", "Twispay", "online card payments", "RO",
        wp=[r"twispay"], src=[r"\btwispay\.com"])
service("payments.woopayments", "WooPayments (Automattic / Stripe)", "online card payments", "US",
        wp=[r"^woocommerce-payments$"])

# -------------------------------------------------------------------------- analytics
service("analytics.google_analytics", "Google Analytics", "web analytics", "IE/US",
        npm=["react-ga", "react-ga4", "vue-gtag", "ga-4-react", "@analytics/google-analytics"],
        wp=[r"^google-site-kit$", r"google-analytics", r"^ga-google-analytics$", r"monsterinsights"],
        src=[r"googletagmanager\.com/gtag/js", r"gtag\(\s*['\"]config['\"]\s*,\s*['\"]G-",
             r"google-analytics\.com/(analytics|ga)\.js", r"(?-i:\bUA-\d{4,}-\d+\b)", r"<GoogleAnalytics\b"])
service("analytics.google_tag_manager", "Google Tag Manager", "tag management", "IE/US",
        npm=["react-gtm-module", "@analytics/google-tag-manager"],
        wp=[r"google-tag-manager", r"^duracelltomi-google-tag-manager$", r"\bgtm4wp\b"],
        src=[r"googletagmanager\.com/(gtm\.js|ns\.html)", r"(?-i:['\"]GTM-[A-Z0-9]{4,}['\"])", r"<GoogleTagManager\b"])
service("analytics.plausible", "Plausible Analytics", "privacy-friendly web analytics", "EE/DE",
        npm=["plausible-tracker", "next-plausible", "@plausible-analytics/*"], wp=[r"plausible"],
        src=[r"plausible\.io/(js|api)"])
service("analytics.matomo", "Matomo", "web analytics (self-hosted or Matomo Cloud)", "self-hosted or DE (Matomo Cloud)",
        npm=["@datapunt/matomo-tracker-react", "@jonkoops/matomo-tracker-react", "vue-matomo", "ngx-matomo-client"],
        pypi=["django-matomo"], wp=[r"matomo", r"wp-piwik"],
        src=[r"\bmatomo\.(js|php)\b", r"\bpiwik\.(js|php)\b", r"_paq\.push\(", r"\.matomo\.cloud"])
service("analytics.hotjar", "Hotjar (Contentsquare)", "heatmaps and session recordings", "MT/IE",
        npm=["react-hotjar", "@hotjar/*"], wp=[r"hotjar"],
        src=[r"static\.hotjar\.com", r"\bhjid\b", r"\bhotjar\.init\("])
service("analytics.microsoft_clarity", "Microsoft Clarity", "heatmaps and session recordings", "US",
        npm=["@microsoft/clarity", "react-microsoft-clarity"], wp=[r"clarity"],
        src=[r"clarity\.ms/tag", r"\bclarity\(\s*['\"](set|identify|consent|event)"])
service("analytics.posthog", "PostHog", "product analytics", "US/EU (region-dependent)",
        npm=["posthog-js", "posthog-node", "posthog-react-native"], composer=["posthog/posthog-php"],
        pypi=["posthog"], gem=["posthog-ruby"], go=["github.com/posthog/posthog-go"], wp=[r"posthog"],
        src=[r"\bposthog\.init\(", r"\.posthog\.com"])
service("analytics.mixpanel", "Mixpanel", "product analytics", "US (EU residency optional)",
        npm=["mixpanel-browser", "mixpanel"], composer=["mixpanel/mixpanel-php"], pypi=["mixpanel"],
        gem=["mixpanel-ruby"], go=["github.com/mixpanel/mixpanel-go"],
        src=[r"cdn\.mxpnl\.com", r"\bmixpanel\.init\(", r"api(-eu)?\.mixpanel\.com"])
service("analytics.segment", "Segment (Twilio)", "customer data platform", "US (EU region optional)",
        npm=["@segment/*", "analytics-node"], composer=["segmentio/analytics-php"],
        pypi=["segment-analytics-python", "analytics-python"], gem=["analytics-ruby"],
        go=["github.com/segmentio/analytics-go"], src=[r"cdn\.segment\.com", r"analytics\.load\(\s*['\"]"])
service("analytics.amplitude", "Amplitude", "product analytics", "US (EU region optional)",
        npm=["@amplitude/*", "amplitude-js"], pypi=["amplitude-analytics"],
        src=[r"cdn\.amplitude\.com", r"\bamplitude\.init\(", r"api2?\.amplitude\.com"])
service("analytics.vercel", "Vercel Analytics", "web analytics and performance metrics", "US",
        npm=["@vercel/analytics", "@vercel/speed-insights"], src=[r"/_vercel/insights/"])
service("analytics.cloudflare", "Cloudflare Web Analytics", "web analytics", "US",
        src=[r"static\.cloudflareinsights\.com"])
service("analytics.jetpack", "Jetpack (Automattic)", "site statistics and WordPress services", "US",
        wp=[r"^jetpack$"], src=[r"stats\.wp\.com"])

# ------------------------------------------------------------------------ advertising
service("advertising.meta_pixel", "Meta Platforms (Meta Pixel)", "advertising conversion tracking", "IE/US",
        npm=["react-facebook-pixel", "facebook-nodejs-business-sdk"], composer=["facebook/php-business-sdk"],
        pypi=["facebook-business"], gem=["facebook-ruby-business-sdk"],
        wp=[r"facebook-for-woocommerce", r"official-facebook-pixel", r"pixelyoursite", r"meta-pixel", r"facebook-pixel"],
        src=[r"connect\.facebook\.net/[^'\"\s]*/fbevents\.js", r"\bfbq\(\s*['\"]init['\"]",
             r"facebook\.com/tr\?id=", r"graph\.facebook\.com/v[\d.]+/\d+/events"])
service("advertising.tiktok_pixel", "TikTok Pixel", "advertising conversion tracking", "IE/US/SG",
        wp=[r"tiktok"], src=[r"analytics\.tiktok\.com", r"\bttq\.(load|track|page)\("])
service("advertising.google_ads", "Google Ads", "advertising conversion tracking and remarketing", "IE/US",
        wp=[r"google-ads"],
        src=[r"gtag\(\s*['\"]config['\"]\s*,\s*['\"]AW-", r"googleadservices\.com", r"\bdoubleclick\.net",
             r"(?-i:['\"]AW-\d{6,}['\"])"])
service("advertising.google_adsense", "Google AdSense", "display advertising", "IE/US",
        wp=[r"adsense"], src=[r"pagead2\.googlesyndication\.com", r"\badsbygoogle\b"])
service("advertising.linkedin_insight", "LinkedIn Insight Tag", "advertising conversion tracking", "IE/US",
        wp=[r"linkedin-insight"], src=[r"snap\.licdn\.com", r"_linkedin_partner_id", r"px\.ads\.linkedin\.com"])
service("advertising.pinterest_tag", "Pinterest Tag", "advertising conversion tracking", "IE/US",
        wp=[r"pinterest-for-woocommerce", r"pinterest-tag"], src=[r"s\.pinimg\.com/ct/", r"\bpintrk\("])
service("advertising.criteo", "Criteo", "retargeting advertising", "FR",
        wp=[r"criteo"], src=[r"static\.criteo\.net", r"dynamic\.criteo\.com", r"\bcriteo_q\b"])
service("advertising.microsoft_ads", "Microsoft Advertising (UET)", "advertising conversion tracking", "US",
        src=[r"bat\.bing\.com", r"\buetq\b"])
service("advertising.x_pixel", "X (Twitter) Pixel", "advertising conversion tracking", "IE/US",
        src=[r"static\.ads-twitter\.com", r"\btwq\(\s*['\"]"])
service("advertising.2performant", "2Performant", "affiliate marketing tracking", "RO",
        wp=[r"2performant"], src=[r"2performant\.com", r"\b2performant\b"])
service("advertising.profitshare", "Profitshare", "affiliate marketing tracking", "RO",
        wp=[r"profitshare"], src=[r"profitshare\.ro", r"\bprofitshare\b"])

# --------------------------------------------------------- newsletter (marketing e-mail)
service("newsletter.mailchimp", "Mailchimp (Intuit)", "newsletter e-mail marketing", "US",
        npm=["@mailchimp/*", "mailchimp-api-v3"], composer=["drewm/mailchimp-api", "mailchimp/marketing"],
        pypi=["mailchimp3", "mailchimp-marketing"], gem=["gibbon", "mailchimp-marketing"],
        go=["github.com/hanzoai/gochimp3"], wp=[r"mailchimp", r"^mc4wp"],
        src=[r"list-manage\.com", r"chimpstatic\.com", r"api\.mailchimp\.com",
             r"MAILCHIMP_[A-Z_]*KEY"])
service("newsletter.brevo", "Brevo (Sendinblue)", "newsletter e-mail marketing", "FR",
        npm=["@getbrevo/*", "sib-api-v3-sdk", "sib-api-v3-typescript"],
        composer=["sendinblue/api-v3-sdk", "getbrevo/brevo-php"],
        pypi=["sib-api-v3-sdk", "brevo-python"], gem=["sib-api-v3-sdk", "brevo"], wp=[r"brevo", r"sendinblue", r"^mailin$"],
        src=[r"api\.brevo\.com", r"api\.sendinblue\.com", r"sibforms\.com", r"\bsendinblue\b", r"BREVO_[A-Z_]*KEY"])
service("newsletter.mailerlite", "MailerLite", "newsletter e-mail marketing", "LT/US?",
        npm=["@mailerlite/*", "mailerlite-api-v2-node"], composer=["mailerlite/mailerlite-php", "mailerlite/mailerlite-api-v2-php-sdk"],
        pypi=["mailerlite", "mailerlite-api-v2-python"], wp=[r"mailerlite"],
        src=[r"connect\.mailerlite\.com", r"assets\.mailerlite\.com", r"\bmailerlite\b"])
service("newsletter.klaviyo", "Klaviyo", "e-mail and SMS marketing", "US",
        npm=["klaviyo-api"], composer=["klaviyo/api"], pypi=["klaviyo-api"], gem=["klaviyo-api-sdk"],
        wp=[r"klaviyo"], src=[r"static\.klaviyo\.com", r"a\.klaviyo\.com", r"\bklaviyo\b"])
service("newsletter.mailjet", "Mailjet", "e-mail marketing and sending", "FR",
        npm=["node-mailjet"], composer=["mailjet/mailjet-apiv3-php"], pypi=["mailjet-rest"], gem=["mailjet"],
        go=["github.com/mailjet/mailjet-apiv3-go"], wp=[r"mailjet"], src=[r"api\.mailjet\.com"])
service("newsletter.convertkit", "Kit (ConvertKit)", "newsletter e-mail marketing", "US",
        wp=[r"convertkit"], src=[r"api\.convertkit\.com", r"\bconvertkit\b", r"api\.kit\.com"])
service("newsletter.activecampaign", "ActiveCampaign", "e-mail marketing automation", "US",
        wp=[r"activecampaign"], src=[r"\.activehosted\.com", r"api-us1\.com"])
service("newsletter.hubspot", "HubSpot", "CRM and marketing automation", "US/DE?",
        npm=["@hubspot/*"], composer=["hubspot/api-client"], pypi=["hubspot-api-client"], gem=["hubspot-api-client"],
        wp=[r"^leadin$", r"hubspot"], src=[r"js\.hs-scripts\.com", r"js\.hsforms\.net", r"api\.hubapi\.com"])

# ------------------------------------------------------------ email (transactional)
service("email.sendgrid", "SendGrid (Twilio)", "transactional e-mail delivery", "US",
        npm=["@sendgrid/*"], composer=["sendgrid/sendgrid"], pypi=["sendgrid"], gem=["sendgrid-ruby"],
        go=["github.com/sendgrid/sendgrid-go"], wp=[r"sendgrid"], src=[r"api\.sendgrid\.com", r"SENDGRID_API_KEY"])
service("email.mailgun", "Mailgun (Sinch)", "transactional e-mail delivery", "US (EU region optional)",
        npm=["mailgun.js", "mailgun-js"], composer=["mailgun/mailgun-php"], pypi=["mailgun"], gem=["mailgun-ruby"],
        go=["github.com/mailgun/mailgun-go"], wp=[r"mailgun"], src=[r"api\.(eu\.)?mailgun\.net", r"MAILGUN_[A-Z_]*KEY"])
service("email.resend", "Resend", "transactional e-mail delivery", "US",
        npm=["resend"], composer=["resend/resend-php", "resend/resend-laravel"], pypi=["resend"], gem=["resend"],
        go=["github.com/resend/resend-go"], src=[r"api\.resend\.com", r"RESEND_API_KEY", r"new\s+Resend\("])
service("email.postmark", "Postmark (ActiveCampaign)", "transactional e-mail delivery", "US",
        npm=["postmark"], composer=["wildbit/postmark-php"], pypi=["postmarker"], gem=["postmark", "postmark-rails"],
        go=["github.com/keighl/postmark"], wp=[r"postmark"], src=[r"api\.postmarkapp\.com", r"POSTMARK_[A-Z_]*TOKEN"])
service("email.aws_ses", "Amazon Web Services (SES)", "transactional e-mail delivery", "region-dependent",
        npm=["@aws-sdk/client-ses", "@aws-sdk/client-sesv2"], gem=["aws-sdk-ses", "aws-sdk-sesv2"],
        go=["github.com/aws/aws-sdk-go-v2/service/ses", "github.com/aws/aws-sdk-go-v2/service/sesv2"],
        wp=[r"wp-ses", r"amazon-ses"],
        src=[r"email(-smtp)?\.[a-z0-9-]+\.amazonaws\.com", r"client\(\s*['\"]ses(v2)?['\"]", r"new\s+SES(v2)?Client\("])

# --------------------------------------------------------------------------------- ai
service("ai.openai", "OpenAI", "AI model API (text / chat generation)", "US",
        npm=["openai", "@ai-sdk/openai", "@langchain/openai"], composer=["openai-php/client", "openai-php/laravel"],
        pypi=["openai", "langchain-openai"], gem=["ruby-openai", "openai"],
        go=["github.com/sashabaranov/go-openai", "github.com/openai/openai-go"], wp=[r"openai", r"chatgpt", r"^ai-engine$"],
        src=[r"api\.openai\.com", r"from\s+['\"]openai['\"]", r"\bfrom\s+openai\s+import\b", r"\bimport\s+openai\b",
             r"new\s+OpenAI\(", r"OpenAI::Client", r"OPENAI_API_KEY"])
service("ai.anthropic", "Anthropic", "AI model API (text / chat generation)", "US",
        npm=["@anthropic-ai/*", "@ai-sdk/anthropic", "@langchain/anthropic"], pypi=["anthropic", "langchain-anthropic"],
        gem=["anthropic"], go=["github.com/anthropics/anthropic-sdk-go"], composer=["anthropic-ai/sdk"],
        src=[r"api\.anthropic\.com", r"\bfrom\s+anthropic\s+import\b", r"\bimport\s+anthropic\b",
             r"new\s+Anthropic\(", r"ANTHROPIC_API_KEY"])
service("ai.google_genai", "Google (Gemini API / Vertex AI)", "AI model API (text / chat generation)", "US",
        npm=["@google/generative-ai", "@google/genai", "@ai-sdk/google", "@ai-sdk/google-vertex",
             "@langchain/google-genai", "@google-cloud/vertexai"],
        pypi=["google-generativeai", "google-genai", "google-cloud-aiplatform", "langchain-google-genai"],
        go=["github.com/google/generative-ai-go", "google.golang.org/genai"],
        src=[r"generativelanguage\.googleapis\.com", r"aiplatform\.googleapis\.com", r"GEMINI_API_KEY"])
service("ai.mistral", "Mistral AI", "AI model API (text / chat generation)", "FR",
        npm=["@mistralai/*", "@ai-sdk/mistral", "@langchain/mistralai"], pypi=["mistralai", "langchain-mistralai"],
        src=[r"api\.mistral\.ai", r"MISTRAL_API_KEY"])
service("ai.cohere", "Cohere", "AI model API (text generation / embeddings)", "CA/US",
        npm=["cohere-ai", "@ai-sdk/cohere", "@langchain/cohere"], pypi=["cohere", "langchain-cohere"],
        go=["github.com/cohere-ai/cohere-go"], src=[r"api\.cohere\.(ai|com)", r"CO_API_KEY|COHERE_API_KEY"])
service("ai.replicate", "Replicate", "hosted AI model inference", "US",
        npm=["replicate"], pypi=["replicate"], go=["github.com/replicate/replicate-go"],
        src=[r"api\.replicate\.com", r"REPLICATE_API_TOKEN"])
service("ai.huggingface", "Hugging Face", "hosted AI model inference", "US",
        npm=["@huggingface/inference"], pypi=["huggingface-hub"],
        src=[r"api-inference\.huggingface\.co", r"router\.huggingface\.co", r"HF_TOKEN|HUGGINGFACEHUB_API_TOKEN"])
service("ai.vercel_ai_sdk", None, "AI features via the Vercel AI SDK (provider detected separately)", None,
        npm=["ai", "@ai-sdk/*"])
service("ai.langchain", None, "AI features via LangChain (provider detected separately)", None,
        npm=["langchain", "@langchain/*"], pypi=["langchain", "langchain-core", "langchain-community", "langgraph"],
        go=["github.com/tmc/langchaingo"])
service("ai.local_models", None, "AI models run in-house", None,
        pypi=["transformers", "sentence-transformers", "llama-cpp-python", "ollama"], npm=["@xenova/transformers", "@huggingface/transformers", "ollama"])

# ------------------------------------------------------------------------------- chat
service("chat.intercom", "Intercom", "live chat and customer messaging", "US (EU region optional)",
        npm=["@intercom/*", "react-use-intercom"], gem=["intercom"], wp=[r"intercom"],
        src=[r"widget\.intercom\.io", r"\bintercomSettings\b", r"Intercom\(\s*['\"]boot"])
service("chat.crisp", "Crisp", "live chat", "FR",
        npm=["crisp-sdk-web"], wp=[r"crisp"], src=[r"client\.crisp\.chat", r"\$crisp\b", r"CRISP_WEBSITE_ID"])
service("chat.tawk_to", "tawk.to", "live chat", "US?",
        npm=["@tawk.to/*"], wp=[r"tawk"], src=[r"embed\.tawk\.to", r"\bTawk_API\b"])
service("chat.tidio", "Tidio", "live chat and chatbot", "PL/US?",
        wp=[r"tidio"], src=[r"code\.tidio\.co", r"\btidioChatApi\b"])
service("chat.zendesk", "Zendesk", "customer support chat", "US/IE?",
        npm=["react-zendesk"], wp=[r"zendesk", r"zopim"], src=[r"static\.zdassets\.com", r"\bzE\(\s*['\"]", r"\.zopim\.com"])
service("chat.smartsupp", "Smartsupp", "live chat", "CZ",
        wp=[r"smartsupp"], src=[r"smartsuppchat\.com", r"\b_smartsupp\b"])
service("chat.livechat", "LiveChat (Text S.A.)", "live chat", "PL/US?",
        npm=["@livechat/*"], wp=[r"^wp-live-chat-software-for-wordpress$", r"livechat"],
        src=[r"cdn\.livechatinc\.com", r"__lc\.license"])

# --------------------------------------------------------------------------- accounts
service("accounts.next_auth", None, "user sign-in (NextAuth.js / Auth.js)", None,
        npm=["next-auth", "@auth/*"], src=[r"from\s+['\"]next-auth(/[\w-]+)*['\"]", r"\bNextAuth\("])
service("accounts.auth0", "Auth0 (Okta)", "user authentication", "US (EU tenant optional)",
        npm=["@auth0/*", "auth0", "auth0-js"], composer=["auth0/auth0-php", "auth0/login", "auth0/symfony"],
        pypi=["auth0-python"], gem=["omniauth-auth0", "auth0"], go=["github.com/auth0/go-auth0"],
        wp=[r"auth0"], src=[r"\.auth0\.com", r"AUTH0_(DOMAIN|CLIENT_ID|SECRET)"])
service("accounts.clerk", "Clerk", "user authentication", "US",
        npm=["@clerk/*"], pypi=["clerk-backend-api"], go=["github.com/clerk/clerk-sdk-go"],
        src=[r"\.clerk\.accounts\.dev", r"CLERK_SECRET_KEY", r"<ClerkProvider\b"])
service("accounts.firebase_auth", "Firebase Authentication (Google)", "user authentication", "US",
        src=[r"firebase/auth\b", r"firebase\.auth\(\)", r"from\s+firebase_admin\s+import\s+[\w, ]*\bauth\b",
             r"\bsignInWithEmailAndPassword\("])
service("accounts.supabase_auth", "Supabase", "user authentication", "US (region-dependent)",
        src=[r"supabase\.auth\.(sign|get)", r"\.auth\.signInWith(Password|OAuth|Otp)\("])
service("accounts.devise", None, "user accounts (Devise)", None,
        gem=["devise"], src=[r"\bdevise_for\b", r"\bdevise\s+:database_authenticatable"])
service("accounts.rails_auth", None, "user accounts (Rails authentication)", None,
        gem=["omniauth", "sorcery", "rodauth-rails", "clearance"], src=[r"\bhas_secure_password\b"])
service("accounts.laravel_auth", None, "user accounts (Laravel authentication)", None,
        composer=["laravel/breeze", "laravel/jetstream", "laravel/fortify", "laravel/sanctum", "laravel/ui", "laravel/passport",
                  "laravel/socialite"],
        src=[r"Auth::(attempt|routes)\(", r"Illuminate\\Foundation\\Auth\\"])
service("accounts.django_allauth", None, "user accounts (django-allauth)", None,
        pypi=["django-allauth"], src=[r"['\"]allauth(\.account)?['\"]", r"allauth\.urls"])
service("accounts.django_auth", None, "user accounts (Django authentication)", None,
        src=[r"\bUserCreationForm\b", r"django\.contrib\.auth\.urls", r"\bauth_views\.LoginView\b"])
service("accounts.python_auth", None, "user accounts (Python web framework)", None,
        pypi=["flask-login", "flask-security", "flask-security-too", "fastapi-users", "authlib", "djangorestframework-simplejwt"])
service("accounts.passport", None, "user sign-in (Passport.js)", None,
        npm=["passport", "passport-*"], src=[r"passport\.authenticate\("])
service("accounts.node_auth", None, "user accounts (Node.js)", None,
        npm=["lucia", "better-auth", "@supabase/auth-helpers-nextjs", "express-session", "iron-session"])
service("accounts.go_auth", None, "user accounts (Go)", None,
        go=["github.com/markbates/goth", "github.com/gorilla/sessions", "github.com/golang-jwt/jwt", "github.com/alexedwards/scs"])
service("accounts.password_hashing", None, "user passwords stored (hashed)", None,
        npm=["bcrypt", "bcryptjs", "argon2", "@node-rs/argon2", "@node-rs/bcrypt"], pypi=["bcrypt", "argon2-cffi", "passlib"],
        gem=["bcrypt"],
        src=[r"bcrypt\.GenerateFromPassword\(", r"\bpassword_hash\(", r"\bmake_password\(", r"\bgenerate_password_hash\("])
service("accounts.wordpress", None, "user accounts (WordPress registration / login)", None,
        wp=[r"ultimate-member", r"buddypress", r"profile-builder", r"^user-registration$", r"wp-members", r"^woocommerce-memberships$"],
        src=[r"\b(wp_insert_user|wp_create_user|register_new_user|wp_signon)\(", r"\bwp_registration_url\("])

# ---------------------------------------------------------------------------- uploads
service("uploads.multer", None, "file uploads (multer)", None, npm=["multer"], src=[r"\bmulter\(\s*\{"])
service("uploads.node_multipart", None, "file uploads (Node.js)", None,
        npm=["formidable", "busboy", "express-fileupload", "@fastify/multipart", "react-dropzone", "@uppy/*", "filepond"])
service("uploads.s3", "Amazon Web Services (S3)", "file storage", "region-dependent",
        npm=["@aws-sdk/s3-request-presigner", "@aws-sdk/s3-presigned-post"],
        src=[r"\bgetSignedUrl\(", r"\bcreatePresignedPost\(", r"\bgenerate_presigned_(url|post)\(", r"\bPresign(PutObject|GetObject)\(",
             r"\bpresigned_url\(", r"\bcreatePresignedRequest\("])
service("uploads.uploadthing", "UploadThing (Ping Labs)", "file uploads and storage", "US",
        npm=["uploadthing", "@uploadthing/*"], src=[r"\.uploadthing\.com", r"\bcreateUploadthing\("])
service("uploads.cloudinary", "Cloudinary", "image / file storage and delivery", "US",
        npm=["cloudinary", "next-cloudinary", "@cloudinary/*", "cloudinary-core"], composer=["cloudinary/cloudinary_php"],
        pypi=["cloudinary"], gem=["cloudinary"], go=["github.com/cloudinary/cloudinary-go"], wp=[r"cloudinary"],
        src=[r"res\.cloudinary\.com", r"api\.cloudinary\.com", r"CLOUDINARY_URL"])
service("uploads.file_input", None, "file uploads (HTML file input)", None,
        src=[r"<input\b[^>]*\btype=[\"'{]?\s*[\"']?file\b"])
service("uploads.php", None, "file uploads (PHP)", None,
        src=[r"\bmove_uploaded_file\(", r"\$_FILES\b", r"\$request->file\(", r"\bwp_handle_upload\(", r"\bmedia_handle_upload\("])
service("uploads.python", None, "file uploads (Python)", None,
        src=[r"\bmodels\.(FileField|ImageField)\(", r"\brequest\.FILES\b", r"\brequest\.files\b", r"\bUploadFile\b"])
service("uploads.rails", None, "file uploads (Rails)", None,
        gem=["carrierwave", "shrine", "paperclip", "kt-paperclip"], src=[r"\bhas_(one|many)_attached\b"])
service("uploads.go", None, "file uploads (Go)", None, src=[r"\.FormFile\(", r"\.ParseMultipartForm\("])

# -------------------------------------------------------------------- ugc and reviews
service("ugc.comments", None, "user comments published on the site", None,
        wp=[r"wpdiscuz"],
        src=[r"(?-i:\bclass\s+(Post|Product|Blog)?Comment\b)", r"(?-i:\btype\s+Comment\s+struct\b)",
             r"(?-i:\bmodel\s+Comment\s*\{)", r"create_table\s*\(?\s*:comments\b",
             r"CREATE\s+TABLE\s+(IF\s+NOT\s+EXISTS\s+)?[`\"']?comments\b", r"Schema::create\(\s*['\"]comments['\"]",
             r"\b(comments_template|comment_form|wp_list_comments)\("])
service("ugc.reviews", None, "user reviews published on the site", None,
        src=[r"(?-i:\bclass\s+(Product)?Review\b)", r"(?-i:\btype\s+(Product)?Review\s+struct\b)",
             r"(?-i:\bmodel\s+(Product)?Review\s*\{)", r"create_table\s*\(?\s*:(product_)?reviews\b",
             r"CREATE\s+TABLE\s+(IF\s+NOT\s+EXISTS\s+)?[`\"']?(product_)?reviews\b",
             r"Schema::create\(\s*['\"](product_)?reviews['\"]"])
service("ugc.disqus", "Disqus", "hosted comments", "US",
        npm=["disqus-react", "vue-disqus"], wp=[r"disqus"], src=[r"\.disqus\.com/embed\.js", r"\bdisqus_config\b", r"<DiscussionEmbed\b"])
service("ugc.akismet", "Akismet (Automattic)", "comment and form spam filtering", "US",
        wp=[r"^akismet$"], pypi=["akismet"], src=[r"rest\.akismet\.com"])
service("reviews.own", None, "customer reviews collected and shown by the site", None,
        src=[r"(?-i:\bclass\s+(Product)?Review\b)", r"(?-i:\btype\s+(Product)?Review\s+struct\b)",
             r"(?-i:\bmodel\s+(Product)?Review\s*\{)", r"create_table\s*\(?\s*:(product_)?reviews\b",
             r"CREATE\s+TABLE\s+(IF\s+NOT\s+EXISTS\s+)?[`\"']?(product_)?reviews\b",
             r"Schema::create\(\s*['\"](product_)?reviews['\"]"])
service("reviews.trustpilot", "Trustpilot", "customer review collection and widgets", "DK",
        wp=[r"trustpilot"], src=[r"widget\.trustpilot\.com", r"invitejs\.trustpilot\.com", r"\btrustpilot\b"])
service("reviews.trusted_shops", "Trusted Shops", "customer reviews and trustmark", "DE",
        wp=[r"trusted-?shops"], src=[r"widgets\.trustedshops\.com", r"\btrustedshops\b"])
service("reviews.yotpo", "Yotpo", "customer review collection and widgets", "US/IL?",
        wp=[r"yotpo"], src=[r"staticw2\.yotpo\.com", r"cdn-widgetsrepository\.yotpo\.com"])

# ---------------------------------------------------------------------- subscriptions
service("subscriptions.stripe_billing", "Stripe", "subscription billing", "IE/US",
        composer=["laravel/cashier"], gem=["pay"],
        src=[r"subscriptions\.create\(", r"billingPortal\.sessions", r"mode:\s*['\"]subscription['\"]",
             r"\bsubscription_data\b", r"Stripe::Subscription\b", r"stripe\.Subscription\.", r"\\Stripe\\Subscription\b"])
service("subscriptions.paddle", "Paddle", "subscription billing (merchant of record)", "GB",
        npm=["@paddle/*"], composer=["laravel/cashier-paddle", "paddlehq/paddle-php-sdk"], pypi=["paddle-python-sdk"],
        wp=[r"paddle"], src=[r"cdn\.paddle\.com", r"\bPaddle\.(Setup|Initialize|Checkout)\b"])
service("subscriptions.lemon_squeezy", "Lemon Squeezy", "subscription billing (merchant of record)", "US",
        npm=["@lemonsqueezy/*"], composer=["lmsqueezy/laravel"], wp=[r"lemon-?squeezy"],
        src=[r"api\.lemonsqueezy\.com", r"app\.lemonsqueezy\.com", r"\.lemonsqueezy\.com/checkout"])
service("subscriptions.chargebee", "Chargebee", "subscription billing", "US/EU (region-dependent)",
        npm=["chargebee", "chargebee-typescript"], composer=["chargebee/chargebee-php"], pypi=["chargebee"],
        gem=["chargebee"], go=["github.com/chargebee/chargebee-go"], src=[r"js\.chargebee\.com", r"\.chargebee\.com/api"])
service("subscriptions.woocommerce_subscriptions", None, "recurring subscriptions (WooCommerce Subscriptions)", None,
        wp=[r"^woocommerce-subscriptions$", r"subscriptions-for-woocommerce"])

# -------------------------------------------------------------------------------- api
service("api.openapi", None, "public API documented with OpenAPI / Swagger", None,
        npm=["swagger-ui-express", "@nestjs/swagger", "swagger-jsdoc", "@fastify/swagger", "express-openapi-validator"],
        composer=["darkaonline/l5-swagger", "zircote/swagger-php", "nelmio/api-doc-bundle", "api-platform/core"],
        pypi=["drf-spectacular", "drf-yasg", "fastapi", "flask-smorest", "connexion"], gem=["rswag", "grape-swagger"],
        go=["github.com/swaggo/swag", "github.com/swaggo/http-swagger", "github.com/getkin/kin-openapi"],
        files=[(r"(^|/)(openapi|swagger)[^/]*\.(ya?ml|json)$", r"^\s*[\"']?(openapi|swagger)[\"']?\s*:")])
service("api.graphql", None, "public GraphQL API", None,
        npm=["@apollo/server", "apollo-server", "apollo-server-express", "graphql-yoga", "type-graphql", "@nestjs/graphql",
             "graphql-http", "mercurius"],
        composer=["webonyx/graphql-php", "nuwave/lighthouse", "rebing/graphql-laravel"],
        pypi=["graphene", "graphene-django", "strawberry-graphql", "ariadne"], gem=["graphql"],
        go=["github.com/99designs/gqlgen", "github.com/graphql-go/graphql", "github.com/graph-gophers/graphql-go"],
        wp=[r"wp-graphql"],
        files=[(r"\.(graphql|graphqls|gql)$", r"\b(extend\s+)?type\s+(Query|Mutation)\b")])
service("api.wordpress_rest", None, "custom public WordPress REST API endpoints", None,
        src=[r"\bregister_rest_route\("])

# ----------------------------------------------------------------- embeds (maps, video…)
service("embeds.google_maps", "Google Maps", "embedded maps", "US",
        npm=["@react-google-maps/api", "@vis.gl/react-google-maps", "@googlemaps/*", "google-map-react", "vue3-google-map"],
        pypi=["googlemaps"], gem=["google-maps"], go=["googlemaps.github.io/maps"], wp=[r"google-?maps", r"^wp-google-maps$"],
        src=[r"maps\.googleapis\.com", r"google\.com/maps/embed", r"maps\.google\.com/maps", r"<GoogleMap\b"])
service("embeds.mapbox", "Mapbox", "embedded maps", "US",
        npm=["mapbox-gl", "@mapbox/*", "react-map-gl"], src=[r"api\.mapbox\.com", r"mapboxgl\.accessToken"])
service("embeds.openstreetmap", "OpenStreetMap Foundation (tile servers)", "embedded map tiles", "GB",
        src=[r"tile\.openstreetmap\.org"])
service("embeds.youtube", "YouTube (Google)", "embedded videos", "IE/US",
        npm=["react-youtube", "lite-youtube-embed"], wp=[r"youtube"],
        src=[r"youtube(-nocookie)?\.com/embed", r"youtube\.com/iframe_api", r"<YouTubeEmbed\b", r"<lite-youtube\b"])
service("embeds.vimeo", "Vimeo", "embedded videos", "US",
        npm=["@vimeo/*"], wp=[r"vimeo"], src=[r"player\.vimeo\.com"])
service("embeds.recaptcha", "Google reCAPTCHA", "spam protection (CAPTCHA)", "US",
        npm=["react-google-recaptcha", "react-google-recaptcha-v3", "vue-recaptcha"], composer=["google/recaptcha"],
        pypi=["django-recaptcha"], gem=["recaptcha"], wp=[r"recaptcha"],
        src=[r"google\.com/recaptcha", r"recaptcha/api\.js", r"\bgrecaptcha\b", r"\bg-recaptcha\b"])
service("embeds.hcaptcha", "hCaptcha (Intuition Machines)", "spam protection (CAPTCHA)", "US",
        npm=["@hcaptcha/*"], pypi=["django-hcaptcha"], wp=[r"hcaptcha"],
        src=[r"(js\.)?hcaptcha\.com/1/api\.js", r"\bh-captcha\b"])
service("embeds.cloudflare_turnstile", "Cloudflare Turnstile", "spam protection (CAPTCHA)", "US",
        npm=["@marsidev/react-turnstile"], wp=[r"turnstile"], src=[r"challenges\.cloudflare\.com/turnstile"])
service("embeds.google_fonts", "Google Fonts", "web fonts loaded from Google servers", "US",
        wp=[r"google-?fonts"], src=[r"fonts\.googleapis\.com", r"fonts\.gstatic\.com"])
service("embeds.adobe_fonts", "Adobe Fonts", "web fonts loaded from Adobe servers", "US",
        src=[r"use\.typekit\.net"])
service("embeds.facebook", "Meta Platforms (social plugins)", "embedded social media content", "IE/US",
        src=[r"connect\.facebook\.net/[^'\"\s]*/sdk\.js", r"\bfb-page\b", r"\bfb-like\b"])
service("embeds.instagram", "Meta Platforms (Instagram embeds)", "embedded social media content", "IE/US",
        wp=[r"instagram-feed"], src=[r"instagram\.com/embed\.js"])
service("embeds.x", "X (Twitter) embeds", "embedded social media content", "IE/US",
        src=[r"platform\.twitter\.com/widgets\.js"])

# ------------------------------------------------------------------- error tracking
service("error_tracking.sentry", "Sentry (Functional Software)", "error tracking", "US (EU region optional)",
        npm=["@sentry/*", "raven-js"], composer=["sentry/sentry", "sentry/sentry-laravel", "sentry/sdk", "sentry/sentry-symfony"],
        pypi=["sentry-sdk", "raven"], gem=["sentry-ruby", "sentry-rails", "sentry-raven"], go=["github.com/getsentry/sentry-go"],
        wp=[r"sentry"], src=[r"browser\.sentry-cdn\.com", r"ingest\.([a-z]+\.)?sentry\.io", r"\bSentry\.init\(", r"\bsentry_sdk\.init\("])
service("error_tracking.bugsnag", "Bugsnag (SmartBear)", "error tracking", "US",
        npm=["@bugsnag/*"], composer=["bugsnag/bugsnag", "bugsnag/bugsnag-laravel"], pypi=["bugsnag"], gem=["bugsnag"],
        go=["github.com/bugsnag/bugsnag-go"], src=[r"\bBugsnag\.start\(", r"notify\.bugsnag\.com"])
service("error_tracking.rollbar", "Rollbar", "error tracking", "US",
        npm=["rollbar"], composer=["rollbar/rollbar", "rollbar/rollbar-laravel"], pypi=["rollbar"], gem=["rollbar"],
        go=["github.com/rollbar/rollbar-go"], src=[r"api\.rollbar\.com", r"cdn\.rollbar\.com"])
service("error_tracking.datadog", "Datadog", "monitoring and real-user monitoring (RUM)", "US/EU (site-dependent)",
        npm=["@datadog/*", "dd-trace"], composer=["datadog/dd-trace"], pypi=["ddtrace", "datadog"], gem=["ddtrace", "datadog"],
        go=["github.com/datadog/dd-trace-go", "gopkg.in/datadog/dd-trace-go.v1"],
        src=[r"datadoghq\.(com|eu)", r"\bDD_RUM\b", r"\bdatadogRum\.init\("])
service("error_tracking.logrocket", "LogRocket", "session replay and error tracking", "US",
        npm=["logrocket", "logrocket-react"], src=[r"cdn\.(lr-ingest|logrocket)\.(io|com)", r"\bLogRocket\.init\("])
service("error_tracking.newrelic", "New Relic", "application performance monitoring", "US (EU region optional)",
        npm=["newrelic", "@newrelic/*"], pypi=["newrelic"], gem=["newrelic_rpm"],
        go=["github.com/newrelic/go-agent"], src=[r"js-agent\.newrelic\.com", r"bam\.(eu01\.)?nr-data\.net"])

# ---------------------------------------------------------------------- hosting / CDN
service("hosting.vercel", "Vercel", "website hosting and CDN", "US (global edge)",
        npm=["vercel", "@vercel/node", "@vercel/blob", "@vercel/kv", "@vercel/postgres", "@vercel/og"],
        files=[(r"(^|/)vercel\.json$", None), (WORKFLOW, r"vercel-action|\bvercel\s+(deploy|--prod)")])
service("hosting.netlify", "Netlify", "website hosting and CDN", "US (global edge)",
        npm=["netlify-cli", "@netlify/*"],
        files=[(r"(^|/)netlify\.toml$", None), (WORKFLOW, r"actions-netlify|\bnetlify\s+deploy")])
service("hosting.cloudflare", "Cloudflare", "hosting, CDN and DDoS protection", "US (global edge)",
        npm=["wrangler", "@cloudflare/*", "@opennextjs/cloudflare"], go=["github.com/cloudflare/cloudflare-go"],
        files=[(r"(^|/)wrangler\.(toml|json|jsonc)$", None), (TF, r"provider\s+\"cloudflare\"|cloudflare/cloudflare"),
               (WORKFLOW, r"cloudflare/(wrangler|pages)-action")])
service("hosting.cdnjs", "cdnjs (Cloudflare)", "third-party CDN for scripts and styles", "US (global edge)",
        src=[r"cdnjs\.cloudflare\.com"])
service("hosting.jsdelivr", "jsDelivr", "third-party CDN for scripts and styles", "global (multi-CDN)?",
        src=[r"cdn\.jsdelivr\.net"])
service("hosting.unpkg", "unpkg", "third-party CDN for scripts and styles", "US (global edge)?",
        src=[r"\bunpkg\.com/"])
service("hosting.aws", "Amazon Web Services", "cloud infrastructure", "region-dependent",
        npm=["aws-sdk", "@aws-sdk/*", "aws-cdk-lib", "serverless"], pypi=["boto3", "aws-cdk-lib", "zappa"],
        gem=["aws-sdk", "aws-sdk-*"], composer=["aws/aws-sdk-php", "aws/aws-sdk-php-laravel"],
        go=["github.com/aws/aws-sdk-go", "github.com/aws/aws-sdk-go-v2", "github.com/aws/aws-lambda-go"],
        files=[(TF, r"provider\s+\"aws\"|hashicorp/aws"), (r"(^|/)serverless\.ya?ml$", r"name:\s*aws\b"),
               (r"(^|/)(amplify\.ya?ml|cdk\.json|samconfig\.toml|appspec\.ya?ml)$", None),
               (DOCKER, r"public\.ecr\.aws|\.dkr\.ecr\.[a-z0-9-]+\.amazonaws\.com"), (WORKFLOW, r"aws-actions/")])
service("hosting.gcp", "Google Cloud Platform", "cloud infrastructure", "region-dependent",
        npm=["@google-cloud/*"], pypi=["google-cloud-storage", "google-cloud-firestore", "google-cloud-run"],
        go=["cloud.google.com/go"],
        files=[(TF, r"provider\s+\"google(-beta)?\"|hashicorp/google"), (r"(^|/)app\.ya?ml$", r"^runtime:\s*\w+"),
               (r"(^|/)cloudbuild\.ya?ml$", None), (DOCKER, r"\bgcr\.io/|-docker\.pkg\.dev/"),
               (WORKFLOW, r"google-github-actions/")])
service("hosting.azure", "Microsoft Azure", "cloud infrastructure", "region-dependent",
        npm=["@azure/*"], pypi=["azure-storage-blob", "azure-identity"], composer=["microsoft/azure-storage-blob"],
        go=["github.com/azure/azure-sdk-for-go"],
        files=[(TF, r"provider\s+\"azurerm\"|hashicorp/azurerm"),
               (r"(^|/)(azure-pipelines\.ya?ml|staticwebapp\.config\.json|host\.json)$", None),
               (DOCKER, r"\.azurecr\.io"), (WORKFLOW, r"azure/(webapps-deploy|static-web-apps-deploy|login)")])
service("hosting.hetzner", "Hetzner Online", "servers / cloud hosting", "DE/FI",
        go=["github.com/hetznercloud/hcloud-go"], pypi=["hcloud"],
        files=[(TF, r"provider\s+\"hcloud\"|hetznercloud/hcloud"), (WORKFLOW, r"hetzner")])
service("hosting.digitalocean", "DigitalOcean", "cloud hosting", "US (region-dependent)",
        go=["github.com/digitalocean/godo"],
        files=[(TF, r"provider\s+\"digitalocean\"|digitalocean/digitalocean"), (r"(^|/)\.do/[^/]+\.ya?ml$", None),
               (DOCKER, r"registry\.digitalocean\.com"), (WORKFLOW, r"digitalocean/action-doctl")])
service("hosting.fly", "Fly.io", "application hosting", "US (region-dependent)",
        files=[(r"(^|/)fly\.toml$", None)])
service("hosting.render", "Render", "application hosting", "US (region-dependent)",
        files=[(r"(^|/)render\.ya?ml$", r"^services:")])
service("hosting.heroku", "Heroku (Salesforce)", "application hosting", "US (EU region optional)",
        files=[(r"(^|/)heroku\.yml$", None), (WORKFLOW, r"heroku-deploy|git\.heroku\.com")])
service("hosting.firebase", "Firebase (Google)", "backend platform and hosting", "US",
        npm=["firebase", "firebase-admin", "reactfire", "@angular/fire"], pypi=["firebase-admin"],
        go=["firebase.google.com/go"], composer=["kreait/firebase-php", "kreait/laravel-firebase"],
        files=[(r"(^|/)firebase\.json$", None)])
service("hosting.supabase", "Supabase", "database and backend platform", "US (region-dependent)",
        npm=["@supabase/supabase-js", "@supabase/ssr"], pypi=["supabase"], go=["github.com/supabase-community/supabase-go"],
        src=[r"\.supabase\.co\b"])

# ----------------------------------------------------- consent (cookie consent managers)
service("consent.cookiebot", "Cookiebot (Usercentrics)", "cookie consent management", "DK/DE",
        npm=["@cookiebot/*"], wp=[r"cookiebot"], src=[r"consent\.cookiebot\.(com|eu)", r"\bCookiebot\.(consent|renew|show)"])
service("consent.onetrust", "OneTrust", "cookie consent management", "US/EU?",
        wp=[r"onetrust"], src=[r"cdn\.cookielaw\.org", r"\bOptanonWrapper\b", r"\bonetrust\b"])
service("consent.cookieyes", "CookieYes", "cookie consent management", "GB",
        wp=[r"^cookie-law-info$", r"cookieyes"], src=[r"cdn-cookieyes\.com", r"\bcookieyes\b"])
service("consent.complianz", None, "cookie consent management (Complianz, self-hosted)", None,
        wp=[r"complianz"], src=[r"\bcmplz_"])
service("consent.termly", "Termly", "cookie consent management", "US",
        wp=[r"termly"], src=[r"app\.termly\.io", r"\btermly\b"])
service("consent.klaro", None, "cookie consent management (Klaro, self-hosted)", None,
        npm=["klaro"], src=[r"\bklaro(\.min)?\.js", r"\bklaroConfig\b"])
service("consent.vanilla_cookieconsent", None, "cookie consent management (vanilla-cookieconsent, self-hosted)", None,
        npm=["vanilla-cookieconsent"], src=[r"\bCookieConsent\.run\(", r"cookieconsent(\.umd)?(\.min)?\.js"])
service("consent.usercentrics", "Usercentrics", "cookie consent management", "DE",
        npm=["@usercentrics/*"], wp=[r"usercentrics"], src=[r"app\.usercentrics\.eu", r"\.usercentrics\.eu"])
service("consent.iubenda", "iubenda", "cookie consent management", "IT",
        wp=[r"iubenda"], src=[r"cdn\.iubenda\.com", r"\b_iub\b"])
service("consent.cookie_notice", "Hu-manity.co (Cookie Compliance)", "cookie consent management", "US?",
        wp=[r"^cookie-notice$"])
service("consent.gdpr_cookie_compliance", None, "cookie consent management (GDPR Cookie Compliance plugin)", None,
        wp=[r"^gdpr-cookie-compliance$"])

# --------------------------------------------------------------- e-commerce platforms
service("ecommerce.woocommerce", None, "online shop (WooCommerce, self-hosted)", None,
        npm=["@woocommerce/woocommerce-rest-api"], composer=["automattic/woocommerce"], pypi=["woocommerce"], gem=["woocommerce_api"],
        wp=[r"^woocommerce$"], src=[r"\bWC\(\)->", r"\bwc_get_product\(", r"\bwc_get_order\("])
service("ecommerce.shopify", "Shopify", "online shop platform", "IE/CA",
        npm=["@shopify/*"], composer=["shopify/shopify-api"], pypi=["shopifyapi"], gem=["shopify_api", "shopify_app"],
        go=["github.com/bold-commerce/go-shopify"],
        src=[r"cdn\.shopify\.com", r"\.myshopify\.com", r"\{\{\s*content_for_header\s*\}\}"],
        files=[(r"(^|/)shopify\.(theme|app)\.toml$", None), (r"(^|/)layout/theme\.liquid$", None)])
service("ecommerce.magento", None, "online shop (Magento / Adobe Commerce)", None,
        composer=["magento/*"], src=[r"Magento\\Framework\\"],
        files=[(r"(^|/)app/etc/env\.php$", None), (r"(^|/)registration\.php$", r"ComponentRegistrar::register")])
service("ecommerce.prestashop", None, "online shop (PrestaShop)", None,
        composer=["prestashop/*"], src=[r"\b_PS_VERSION_\b"])
service("ecommerce.opencart", None, "online shop (OpenCart)", None,
        composer=["opencart/opencart"], src=[r"namespace\s+Opencart\\"],
        files=[(r"(^|/)(catalog|admin)/controller/.+\.php$", r"extends\s+(\\Opencart\\System\\Engine\\)?Controller\b")])
service("ecommerce.shopware", None, "online shop (Shopware)", None, composer=["shopware/*"])
service("ecommerce.sylius", None, "online shop (Sylius)", None, composer=["sylius/sylius", "sylius/*"])
service("ecommerce.medusa", None, "online shop (Medusa)", None, npm=["@medusajs/*"])
service("ecommerce.saleor", None, "online shop (Saleor)", None, pypi=["saleor"], npm=["@saleor/*"])
service("ecommerce.solidus", None, "online shop (Solidus / Spree)", None, gem=["solidus", "spree", "solidus_core", "spree_core"])
service("ecommerce.bigcommerce", "BigCommerce", "online shop platform", "US",
        npm=["@bigcommerce/*"], src=[r"\.mybigcommerce\.com", r"api\.bigcommerce\.com"])
service("ecommerce.gomag", "Gomag", "online shop platform", "RO", src=[r"gomagcdn\.ro", r"\bgomag\.ro"])
service("ecommerce.merchantpro", "MerchantPro", "online shop platform", "RO", src=[r"merchantpro\.(com|ro)"])

# --------------------------------------------------------------------------- invoicing
service("invoicing.smartbill", "SmartBill (Intelligent IT)", "invoicing", "RO",
        wp=[r"smartbill"], src=[r"ws\.smartbill\.ro", r"\bsmartbill\.ro", r"\bsmartbill"])
service("invoicing.oblio", "Oblio (Oblio Software)", "invoicing", "RO",
        wp=[r"\boblio"], src=[r"oblio\.eu", r"\boblio\b"])
service("invoicing.fgo", "FGO", "invoicing", "RO",
        wp=[r"\bfgo\b"], src=[r"api\.fgo\.ro", r"\bfgo\.ro\b", r"(?-i:\bFgo(Client|Api)\b)"])
service("invoicing.facturis", "Facturis", "invoicing", "RO",
        wp=[r"facturis"], src=[r"facturis-online\.ro", r"\bfacturis\b"])

# ------------------------------------------------------------------- shipping (couriers)
service("shipping.fan_courier", "FAN Courier", "parcel delivery", "RO",
        wp=[r"fan-?courier", r"\bfancourier"], src=[r"fancourier\.ro", r"selfawb\.ro", r"\bfan[-_ ]?courier\b"])
service("shipping.sameday", "Sameday Courier (Delivery Solutions)", "parcel and locker delivery", "RO",
        composer=["sameday-courier/php-sdk"], wp=[r"sameday"],
        src=[r"\bsameday\.ro", r"\bsameday[-_ ]?courier\b", r"(?-i:\bSameday(Client|Api|Courier)?\b)"])
service("shipping.cargus", "Cargus", "parcel delivery", "RO",
        wp=[r"cargus"], src=[r"urgentcargus", r"\bcargus\.ro", r"\bcargus\b"])
service("shipping.dpd", "DPD Romania", "parcel delivery", "RO",
        wp=[r"\bdpd\b"], src=[r"api\.dpd\.ro", r"\bdpd\.ro\b", r"\bdpdgroup\.com", r"\bdpd[-_ ](romania|courier|shipping)\b"])
service("shipping.gls", "GLS Romania", "parcel delivery", "RO",
        wp=[r"\bgls\b"], src=[r"api\.mygls\.ro", r"\bmygls\.ro\b", r"\bgls-group\.(eu|com)", r"\bgls[-_ ](romania|courier|shipping)\b"])
service("shipping.dhl", "DHL", "parcel delivery", "DE",
        wp=[r"\bdhl\b"], src=[r"api(-eu|-sandbox)?\.dhl\.com", r"express\.api\.dhl\.com"])
service("shipping.innoship", "Innoship", "multi-courier shipping platform", "RO",
        wp=[r"innoship"], src=[r"api\.innoship\.(io|com|ro)", r"\binnoship\b"])

# Lookup order (match_dependency): exact names win over prefixes; among prefixes the
# earlier service wins, so specific services are declared before generic SDK families.

# WordPress form-builder plugins: the forms themselves are rendered at run time, so the
# plugin is the only code evidence of a contact form.
FORMS_CONTACT = Rule("forms.contact", "forms", None, None, "contact form")
WP_PLUGINS.extend((rx, FORMS_CONTACT) for rx in [
    r"^contact-form-7$", r"^wpforms(-lite)?$", r"^ninja-forms$", r"^gravityforms$", r"^fluentform$", r"^formidable$",
    r"^forminator$", r"^everest-forms$",
])


# ------------------------------------------------------------------- Romanian wording
# ``purpose`` and ``country`` above are English (scan output, the agent's summary). Pre-filled
# ``processors[]`` entries are printed in Romanian documents (privacy policy, ROPA, DPA), so they
# use these translations instead (``purpose_ro`` / ``country_ro``). tests/test_scan_code.py fails
# if a vendor's purpose has no translation.
PURPOSES_RO: dict[str, str] = {
    "AI model API (text / chat generation)": "funcționalități de inteligență artificială (generare de text și conversație)",
    "AI model API (text generation / embeddings)": "funcționalități de inteligență artificială (generare și analiză de text)",
    "CRM and marketing automation": "gestionarea relației cu clienții și automatizarea marketingului",
    "advertising conversion tracking": "măsurarea conversiilor din campaniile publicitare",
    "advertising conversion tracking and remarketing": "măsurarea conversiilor din campaniile publicitare și remarketing",
    "affiliate marketing tracking": "urmărirea vânzărilor prin programe de afiliere",
    "application hosting": "găzduirea aplicației",
    "application performance monitoring": "monitorizarea performanței aplicației",
    "backend platform and hosting": "platformă de servicii backend și găzduire",
    "buy-now-pay-later payments": "plata în rate (cumpără acum, plătește mai târziu)",
    "cloud hosting": "găzduire în cloud",
    "cloud infrastructure": "infrastructură cloud (servere și stocare)",
    "comment and form spam filtering": "filtrarea mesajelor nesolicitate (spam) din comentarii și formulare",
    "cookie consent management": "gestionarea consimțământului pentru cookie-uri",
    "customer data platform": "centralizarea datelor despre clienți (platformă de date despre clienți)",
    "customer review collection and widgets": "colectarea și afișarea recenziilor clienților",
    "customer reviews and trustmark": "colectarea recenziilor clienților și afișarea mărcii de încredere",
    "customer support chat": "asistență pentru clienți prin chat",
    "database and backend platform": "bază de date și servicii backend",
    "display advertising": "afișarea de reclame",
    "e-mail and SMS marketing": "transmiterea mesajelor de marketing prin e-mail și SMS",
    "e-mail marketing and sending": "transmiterea mesajelor de marketing și a altor e-mailuri",
    "e-mail marketing automation": "automatizarea campaniilor de marketing prin e-mail",
    "embedded map tiles": "afișarea hărților încorporate",
    "embedded maps": "afișarea hărților încorporate",
    "embedded social media content": "afișarea conținutului încorporat din rețelele sociale",
    "embedded videos": "afișarea videoclipurilor încorporate",
    "error tracking": "monitorizarea erorilor tehnice",
    "file storage": "stocarea fișierelor",
    "file uploads and storage": "încărcarea și stocarea fișierelor",
    "heatmaps and session recordings": "hărți termice și înregistrarea sesiunilor de navigare",
    "hosted AI model inference": "rularea modelelor de inteligență artificială pe serverele furnizorului",
    "hosted comments": "găzduirea comentariilor",
    "hosting, CDN and DDoS protection": "găzduire, rețea de livrare a conținutului (CDN) și protecție împotriva atacurilor DDoS",
    "image / file storage and delivery": "stocarea și livrarea imaginilor și fișierelor",
    "invoicing": "emiterea facturilor",
    "live chat": "asistență pentru clienți prin chat",
    "live chat and chatbot": "asistență pentru clienți prin chat și asistent virtual",
    "live chat and customer messaging": "asistență pentru clienți prin chat și mesaje",
    "monitoring and real-user monitoring (RUM)": "monitorizarea funcționării și a performanței site-ului",
    "multi-courier shipping platform": "gestionarea expedierilor prin mai multe firme de curierat",
    "newsletter e-mail marketing": "transmiterea newsletterului",
    "online card payments": "procesarea plăților online cu cardul",
    "online payments": "procesarea plăților online",
    "online shop platform": "platforma magazinului online",
    "parcel and locker delivery": "livrarea coletelor la adresă și în lockere",
    "parcel delivery": "livrarea coletelor",
    "privacy-friendly web analytics": "statistici de trafic fără identificarea vizitatorilor",
    "product analytics": "analiza utilizării produsului",
    "retargeting advertising": "publicitate personalizată (retargeting)",
    "servers / cloud hosting": "servere și găzduire în cloud",
    "session replay and error tracking": "înregistrarea sesiunilor de navigare și monitorizarea erorilor",
    "site statistics and WordPress services": "statistici de trafic și servicii pentru WordPress",
    "spam protection (CAPTCHA)": "protecția împotriva spamului și a roboților (CAPTCHA)",
    "subscription billing": "facturarea abonamentelor",
    "subscription billing (merchant of record)": "facturarea și încasarea abonamentelor (comerciant înregistrat)",
    "tag management": "gestionarea etichetelor (scripturilor) de pe site",
    "third-party CDN for scripts and styles": "livrarea scripturilor și a stilurilor prin rețeaua de livrare a conținutului (CDN) a unui terț",
    "transactional e-mail delivery": "transmiterea e-mailurilor tranzacționale (confirmări, notificări)",
    "user authentication": "autentificarea utilizatorilor",
    "web analytics": "statistici de trafic pe site",
    "web analytics (self-hosted or Matomo Cloud)": "statistici de trafic pe site",
    "web analytics and performance metrics": "statistici de trafic și măsurarea performanței site-ului",
    "web fonts loaded from Adobe servers": "încărcarea fonturilor de pe serverele Adobe",
    "web fonts loaded from Google servers": "încărcarea fonturilor de pe serverele Google",
    "website hosting and CDN": "găzduirea site-ului și rețea de livrare a conținutului (CDN)",
}

# English qualifiers inside ``country`` values; ISO codes stay as they are (lexlib/fields.py reads
# them to decide transfers outside the EEA).
_COUNTRY_RO = [
    ("self-hosted or DE (Matomo Cloud)", "pe serverele proprii sau DE (Matomo Cloud)"),
    ("(EU region optional)", "(regiune UE disponibilă opțional)"),
    ("(EU residency optional)", "(stocare în UE disponibilă opțional)"),
    ("(EU tenant optional)", "(instanță în UE disponibilă opțional)"),
    ("(region-dependent)", "(în funcție de regiunea aleasă)"),
    ("(site-dependent)", "(în funcție de site)"),
    ("(global edge)", "(rețea globală de servere)"),
    ("global (multi-CDN)", "global (mai multe rețele CDN)"),
    ("region-dependent", "în funcție de regiunea aleasă"),
]


def purpose_ro(rule: Rule) -> str | None:
    """The rule's purpose in Romanian (None if it has none or no translation yet)."""
    return PURPOSES_RO.get(rule.purpose or "")


def country_ro(country: str | None) -> str | None:
    """``country`` with its English qualifiers in Romanian (``US (global edge)`` -> ``US (rețea globală de servere)``)."""
    if not country:
        return country
    for en, ro in _COUNTRY_RO:
        country = country.replace(en, ro)
    return country
