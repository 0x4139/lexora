# Fixture: online shop

A deliberately small Next.js-style online shop used to test Lexora's code scan and the
full pipeline. It is not runnable; it only has to *look* like a real codebase.

Known integrations (`tests/test_scan_code.py` asserts exactly these signals are detected):

| Signal | Where |
|---|---|
| `forms.contact` | `app/contact/page.tsx` |
| `forms.login` | `app/cont/page.tsx` (account sign-in) |
| `forms.newsletter` | `app/components/NewsletterForm.tsx` |
| `analytics.google_analytics` | `app/layout.tsx` |
| `payments.stripe` | `package.json`, `app/checkout/page.tsx` |
| `accounts.next_auth` | `package.json`, `app/api/auth/[...nextauth]/route.ts` |
| `newsletter.mailchimp` | `package.json`, `app/api/newsletter/route.ts` |
| `ai.openai` | `package.json`, `app/api/asistent/route.ts` |

Processors pre-filled in `legal/profile.yaml`: Stripe, Google Analytics, Mailchimp (Intuit), OpenAI.
