# Sources: subscription-terms (Termenii abonamentului)

Inventory: 075 Subscription Cancellation Policy, 101 Subscription and Billing Terms, 102 Auto-Renewal Disclosure. Researched 2026-12-21.

## Sources

| # | URL | Type | What I took from it |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocumentAfis/307805 | OUG 34/2014, consolidated (incl. OUG 18/2026) | art. 6(1)(e) (total price, incl. per billing period for indefinite contracts), (h) (withdrawal conditions; existence and location of the withdrawal function), **(o)** (duration, conditions for termination of indefinite or auto-renewing contracts), (p) (minimum duration); **art. 8(2)** (order button: "comandă ce implică o obligație de plată"); 8(7) (confirmation on a durable medium); **8(8)** (express request + acknowledgement for services that start during the withdrawal period); 9(2)(a) (14 days from conclusion for services); 13; **14(2^1)** (consumer stops using the digital service); **14(5)** (proportional payment); **16 lit. a)** (fully performed services, with prior express consent and acknowledgement); **16 lit. m)** (digital content not on a tangible medium: consent + acknowledgement + confirmation); Annex part A pt. 6 wording and part B (model form). |
| 2 | https://legislatie.just.ro/Public/DetaliiDocumentAfis/308474 | OUG 18/2026 (MO 236/26.03.2026) | Exact text of **art. 11^1**: function labelled «retrageți-vă din contract aici» or similar unambiguous wording, available throughout the period (alin. 1–2); online declaration with name, contract identification, electronic confirmation channel (alin. 3–4); «confirmați retragerea» (alin. 5–6); acknowledgement on a durable medium with content, date and time (alin. 7); timely if sent before expiry (alin. 8). Application date **19.06.2026**. Fine: art. 28(5) lit. z), 5.000–15.000 lei. |
| 3 | https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf | ANPC, Ghid comerț online (06.07.2026) | "Capcana abonamentului" (subscription traps): clear information before the order, a separate site section for subscription and cancellation terms, no artificial obstacles to cancellation. |
| 4 | https://infocons.ro/legea-nr-1932000-privind-clauzele-abuzive-din-contractele-incheiate-intre-profesionisti-si-consumatori/ | Legea 193/2000 | Annex lit. a) (unilateral changes only with notice and a right to terminate), d) (tacit renewal), j), p) (price increase without a right to cancel), s). |
| 5 | https://legislatie.just.ro/Public/DetaliiDocument/250054 | OUG 141/2021 | art. 13–18 (remedies, refund within 14 days, changes to the digital service). |
| 6 | https://commission.europa.eu/law/law-topic/consumer-protection-law/review-eu-consumer-law_en | European Commission | Digital Fairness Act proposal (11.11.2026): consent before a free trial converts to paid, renewal reminders, easy cancellation. **Not law.** These were used only as optional good practice (reminder emails, cancellation path). |
| 7 | https://www.smartbill.ro/termeni-si-conditii | Live RO SaaS T&C | Monthly auto-renewal wording, price-change communication. Rejected: notice "de maximum 15 zile". |

## Mandatory-element checklist

| Element | Legal basis | Where in template |
|---|---|---|
| Total price per billing period, VAT, extra costs | OUG 34/2014 art. 6(1)(e); Legea 363/2007 | §1 |
| Duration, auto-renewal and how to terminate | OUG 34/2014 art. 6(1)(o), (p) | §5, §7 |
| Order button with the statutory wording | OUG 34/2014 art. 8(2) | §2 |
| Confirmation on a durable medium | OUG 34/2014 art. 8(7) | §2 |
| Free trial: price after the trial, conversion date | OUG 34/2014 art. 6(1)(e); Legea 363/2007 (misleading omissions) | §3 |
| Unilateral price change only with notice + right to cancel | Legea 193/2000 Annex lit. a), p); Civil Code art. 1203 (B2B) | §6 |
| Express request + acknowledgement to start the service within 14 days | OUG 34/2014 art. 8(8), 16 lit. a) | §8.2 (checkbox text) |
| Proportional payment on withdrawal | OUG 34/2014 art. 14(5) | §8.4 |
| Withdrawal function "retrageți-vă din contract aici" + "confirmați retragerea" + acknowledgement with date and time | OUG 34/2014 art. 11^1 (from 19.06.2026) | §8.3 |
| Information on the existence and location of the withdrawal function | OUG 34/2014 art. 6(1)(h) as amended | §8.3 |
| Model withdrawal form | OUG 34/2014 Annex part B | Annex at the end of §8 |
| Separately sold digital content: consent, acknowledgement, confirmation (loss of withdrawal right) | OUG 34/2014 art. 16 lit. m), art. 7(2), 8(7) | §8.5 (if `business.sells_digital`) |
| Refund within 14 days by the same payment means | OUG 34/2014 art. 13; OUG 141/2021 art. 16 | §8.4, §9 |
| Late payment interest (B2B) | OG 13/2011 | §4 |
| Complaints and ADR | OG 38/2015 | last section |

## Recent legal changes (verified)

- **OUG 18/2026**: withdrawal function (art. 11^1), new art. 6(1)(h) wording and Annex A pt. 3, applicable **19.06.2026**. Templates published before that date need the button and the new information.
- **Digital Fairness Act**: Commission proposal of 11.11.2026, not adopted. Nothing in the template depends on it.
- **EU ODR platform closed** on 20.07.2025.

## Uncertain points / needs legal review

1. **SaaS is a digital service, not digital content.** The template applies art. 8(8) + 16 lit. a) + 14(5) to the subscription. It uses art. 16 lit. m) only for separately sold digital content. A reviewer should confirm this classification for products that bundle downloads (templates, e-books).
2. **Free trial converting to paid.** The template says one withdrawal right runs from the start of the trial, provided the consumer was clearly told at the start that the trial converts to paid. This follows **CJEU C-565/22 (Sofatutor, 2024)**, quoted from memory and not re-read. Verify it.
3. **Price-change notice period.** Romanian law sets no fixed period for B2C. The template uses 30 days by default (`subscription.price_change_notice_days`), plus a right to cancel without cost. This comes from Legea 193/2000 Annex lit. a) and p) and ANPC practice, and is not a statutory number.
4. **Renewal reminder for annual plans.** It is not mandatory in Romania (Legea 193/2000 lit. d) only requires that tacit renewal not be imposed with an unreasonably early cancellation deadline). It is included as good practice and in anticipation of the DFA.
5. **Withdrawal function inside the account.** art. 11^1 does not say whether the function may sit behind a login, and I found no ANPC guidance on this. The template points to `returns.withdrawal_url` and, if accounts exist, also to the billing section of the account. A publicly reachable page with a contract-identification field is the safer implementation.
6. **e-Factura (B2C).** From memory, RO e-Factura has also covered B2C invoices since 2025 (not re-verified for this task). The template only says "după caz". Check the current thresholds and exemptions with an accountant.

## Placeholders used

`company.*`, `contact.*`, `site.*`, `business.b2c`, `business.b2b`, `business.sells_digital`, `payments.methods`, `doc.*`, `returns.withdrawal_url`, `links.terms`; new: `subscription.plans[]` (`.name`, `.price`, `.billing_period`, `.description`), `subscription.pricing_url`, `subscription.trial_days`, `subscription.trial_reminder_days`, `subscription.renewal_reminder_days`, `subscription.annual_plans`, `subscription.price_change_notice_days`, `subscription.cancellation_path`, `subscription.payment_grace_days`, `subscription.prorated_refunds`, `service.free_plan`, `service.digital_content_examples`.
