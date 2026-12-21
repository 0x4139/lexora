# Fixture: online shop

A deliberately small Next.js-style online shop used to test Lexora's code scan and the
full pipeline. It is not runnable; it only has to *look* like a real codebase.

Known integrations (tests assert these are detected):

| Signal | Where |
|---|---|
| `forms.contact` | `app/contact/page.tsx` |
| `analytics.google_analytics` | `app/layout.tsx` |
| `payments.stripe` | `package.json`, `app/checkout/page.tsx` |
