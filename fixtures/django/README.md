# Fixture: Django shop (Python)

| Signal | Where |
|---|---|
| `accounts.django_allauth` | `pyproject.toml`, `magazin/settings.py` |
| `ai.anthropic` | `pyproject.toml`, `magazin/views.py` |
| `analytics.plausible` | `templates/base.html` |
| `email.sendgrid` | `pyproject.toml`, `magazin/settings.py` |
| `error_tracking.sentry` | `pyproject.toml`, `magazin/settings.py` |
| `hosting.aws` | `pyproject.toml` (boto3) |
| `hosting.hetzner` | `infra/main.tf` |
| `payments.euplatesc` | `templates/checkout.html` |
| `reviews.own` | `magazin/models.py` (`Review` model) |
| `ugc.reviews` | `magazin/models.py` (`Review` model) |
| `uploads.python` | `magazin/models.py` (`ImageField`) |
| `uploads.s3` | `magazin/views.py` (presigned URL) |
