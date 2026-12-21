import os

import sentry_sdk

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "allauth",
    "allauth.account",
    "magazin",
]

sentry_sdk.init(dsn=os.environ.get("SENTRY_DSN"), send_default_pii=False)
EMAIL_BACKEND = "sendgrid_backend.SendgridBackend"
SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY")
