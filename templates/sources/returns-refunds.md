# Sources: returns-refunds (Politica de retur și rambursare)

Inventory: 066 Returns and Refunds Policy, 102 Refund Policy (paid services). Researched 2026-12-21.

Related documents: the standard withdrawal form and the right-of-withdrawal information are separate templates in the core set. This policy still reproduces the Part B model form as an annex, so it also works on its own. If the generator ships the separate form, the annex can be dropped.

## Sources

| # | URL | Type | What I took from it |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocument/158913 | Official consolidated text of OUG 34/2014 (latest consolidation 27.03.2026) | Exact wording of art. 6(1)(h)-(k), 9, 10, 11, 11^1, 12-16, 18(4), 24, 25. Art. 11^1 is applicable from 19.06.2026 (OUG 18/2026 art. IV(1)). |
| 2 | https://legislatie.just.ro/Public/DetaliiDocument/308474 | Official text of OUG 18/2026 (M. Of. nr. 236 din 26.03.2026) | The withdrawal-function article; new annex A pt. 3 wording ("Vă puteți exercita dreptul de retragere și online la [...]"); sanction for art. 11^1 of **5.000–15.000 lei** (new art. 28(5)(z) OUG 34/2014); application dates in art. III–IV. |
| 3 | https://legeaz.net/monitorul-oficial-427-2014/oug-34-2014-drepturile/anexa | OUG 34/2014 annex (as published in M. Of. 427/2014) | Verbatim model instructions (part A), including completion notes 1–6, and the model withdrawal form (part B). The policy text follows these formulations. |
| 4 | https://www.anpc.ro/uploads/article-attachments/GHID-comert-online-final-06.07.2026[1].pdf | ANPC, *Ghid de bune practici privind piața produselor și serviciilor comercializate online*, 2026 edition (launched 7 July 2026; not a normative act) | §4.4 and §5.2: refunds after 14 days only "without undue delay" once goods or proof arrive; "costul direct" excludes administrative, handling or restocking fees; opening the packaging is not by itself grounds for compensation; protective film should be removed only if strictly needed; the model form must always be provided even if an online option exists; partial withdrawal from multi-item orders. |
| 5 | https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf | Live T&C of a large shop selling in Romania (ABOUT YOU outlet, version 16.06.2026) | A real-world example already updated for the online withdrawal function, a voluntary 31-day extended return period alongside the legal 14 days, and refunds for cash on delivery. |
| 6 | https://www.emag.ro/help/termeni-si-conditii/ | Live T&C of Romania's largest e-commerce operator | Refund-by-payment-method practice (card, transfer, COD to IBAN, voucher only as an option); 7-day refund when a product cannot be delivered; marketplace split. |
| 7 | https://europa.eu/youreurope/citizens/consumers/shopping/returns/index_ro.htm | EU Your Europe (RO) | Consumer-facing phrasing check. |

## Mandatory-element checklist (B2C distance sales)

| Element | Legal basis | Where in template |
|---|---|---|
| Trader identity (name, address, contact) | OUG 34/2014 art. 6(1)(b)-(d) | "Cine suntem…", Contact, Annex |
| Existence of the withdrawal right, 14-day term, start of the term by contract type | art. 6(1)(h), art. 9(1)-(2) | "Termenul de retragere" |
| How to withdraw: unambiguous statement or model form | art. 11(1), annex A | "Cum vă exercitați…" |
| Model withdrawal form (part B) | art. 6(1)(h), annex B | Annex |
| **Existence and location of the online withdrawal function**, its "retrageți-vă din contract aici" label, the "confirmați retragerea" confirmation step, and an acknowledgment on a durable medium with content, date and time | art. 6(1)(h) as amended, art. 11^1 (from 19.06.2026) | "Cum vă exercitați…", point 1 |
| Deadline met if the statement is sent before expiry | art. 11(2), art. 11^1(8) | idem |
| Who bears the return cost; cost estimate for goods that cannot be posted | art. 6(1)(i), art. 14(2) | "Returnarea produselor" |
| Consumer returns the goods within 14 days of the withdrawal | art. 14(1) | idem |
| Liability for diminished value | art. 14(3)-(4) | idem |
| Refund of all payments incl. standard delivery, within 14 days, same means, no fees | art. 13(1)-(3) | "Rambursarea" |
| Right to withhold the refund until goods or proof of dispatch arrive | art. 13(4) | idem (only when `returns.seller_collects` is false) |
| Services: proportional payment if performance began at the consumer's request | art. 6(1)(j), art. 14(5) | "Servicii și conținut digital" |
| Exceptions or loss of the right | art. 6(1)(k), art. 16 | "Excepții" |
| Digital content after withdrawal: retrieving user content, blocking access | art. 13(6)-(9), 14(2^1) | "Servicii și conținut digital" |
| No waiver of consumer rights | art. 25 | Contact section |

## Recent legal changes (verified)

- **OUG 18/2026** (M. Of. 236/26.03.2026) transposes Directives (EU) 2023/2673 and 2024/825. For this document:
  - art. 11^1 OUG 34/2014 (withdrawal function on online interfaces) **applies since 19.06.2026**. The labels "retrageți-vă din contract aici" and "confirmați retragerea" are prescribed wording ("sau o formulare similară, lipsită de ambiguitate" for the first). The fine is 5.000–15.000 lei per art. 28(5)(z). Press reports of fines "up to 100.000 lei" are **not** supported by the text.
  - art. 6(1)(h) now requires information on the "existența și amplasarea funcției de retragere".
  - Annex A pt. 3 was replaced with new wording for the online option (in force since publication; not listed in art. III/IV).
- The withdrawal rules themselves (14 days, refund, costs) are unchanged since OUG 58/2022.

## Uncertain points / needs legal review

1. **Partial withdrawal and delivery cost.** The template refunds standard delivery "în măsura în care acesta a fost plătit pentru produsele respective". This follows the Commission's CRD guidance logic, but OUG 34/2014 is silent on it. Review the wording.
2. **Refusing a COD parcel** (shipping-delivery template): we treat refusal as withdrawal only if accompanied by a statement, and we retain the direct return cost only if the consumer was told they bear it. Some Romanian shops charge both shipping legs; that practice is risky and is not reproduced here.
3. **Voluntary extended period (`returns.period_days` > 14):** the template applies the legal rules to the extended period too. A shop that wants different conditions for the extension (for example, unused goods in original packaging, as ABOUT YOU does) must change the wording, and must keep the legal 14-day rules intact.
4. **Withdrawal function implementation** is a UI obligation (it must be permanently available, visible and easy to access). The policy text alone does not satisfy art. 11^1. Lexora should check the site has the function and flag its absence in the compliance report.
5. The annex adds an optional "Numărul comenzii" line to the official part B form. This is harmless, but some reviewers prefer the verbatim form.
6. The 7-day refund for products that become unavailable is an analogy to art. 18(4). The law does not set a specific term for trader-initiated cancellation.

## Placeholders used

`company.legal_name`, `company.address`, `company.reg_com`, `company.cui`, `site.name`, `site.url`, `contact.complaints_email`, `contact.phone`, `contact.address`, `returns.period_days`, `returns.cost_borne_by`, `returns.address`, `returns.refund_method`, `returns.withdrawal_url`, `returns.seller_collects`, `returns.bulky_cost_estimate` (these three were already added to CONVENTIONS.md by the concurrent withdrawal-template work; reused here), `business.b2c`, `business.b2b`, `business.sells_digital`, `business.saas`, `business.subscriptions`, `business.marketplace`, `doc.version`, `doc.effective_date`.
