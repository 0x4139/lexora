# Fixture: B2B SaaS (Next.js)

A deliberately small Next.js-style online service for businesses ("Exemplu Docs": customers upload
documents, an AI assistant summarises them). Used by the scan tests and, with the complete answer set
in `fixtures/profiles/saas/answers.yaml`, by the end-to-end template tests (`tests/test_templates.py`).
It is not runnable; it only has to *look* like a real codebase.

| Signal | Where |
|---|---|
| `accounts.next_auth` | `package.json`, `app/api/auth/[...nextauth]/route.ts` |
| `forms.login` | `app/login/page.tsx` |
| `payments.stripe` | `package.json`, `app/api/billing/route.ts` |
| `subscriptions.stripe_billing` | `app/api/billing/route.ts` (`mode: "subscription"`, billing portal) |
| `ai.vercel_ai_sdk` | `package.json` (`ai`) |
| `ai.openai` | `package.json` (`@ai-sdk/openai`) |
| `api.openapi` | `openapi.yaml` |
| `email.postmark` | `package.json`, `lib/email.ts` |
| `error_tracking.sentry` | `package.json`, `sentry.client.config.ts` |
| `hosting.vercel` | `vercel.json` |

Processors pre-filled in `legal/profile.yaml`: OpenAI, Postmark (ActiveCampaign), Sentry (Functional
Software), Stripe, Vercel.
