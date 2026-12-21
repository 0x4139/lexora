# Sources: shipping-delivery (Politica de livrare)

Inventory: 065 Shipping and Delivery Policy, 077 Backorder Policy, 078 Product Availability Information. Researched 2026-12-21.

## Sources

| # | URL | Type | What I took from it |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocument/158913 | Official consolidated text of OUG 34/2014 | art. 18 (30-day delivery default, additional period, immediate termination when the date is essential, refund within **7 days**), art. 20 (risk), art. 6(1)(e) and (g), art. 6(6), art. 8(2), art. 19^1, art. 22. |
| 2 | https://legislatie.just.ro/Public/DetaliiDocument/308474 | OUG 18/2026 | New art. 6(1)(g): delivery information must include "dacă sunt disponibile, modalitățile de livrare ecologice" (**applies from 27.09.2026**, art. IV(2)); art. 19^1 on payment-method fees, sanctioned with 5.000–15.000 lei (art. 28(5)(ff), applies from 19.06.2026). |
| 3 | https://www.anpc.ro/uploads/article-attachments/GHID-comert-online-final-06.07.2026[1].pdf | ANPC online-commerce guide, 2026 | §4.5: the seller answers to the buyer for late delivery, non-delivery and transport damage, and has recourse against the postal or courier provider (OUG 13/2013 art. 33(2)). The template's liability sentence is based on this. |
| 4 | https://europa.eu/youreurope/citizens/consumers/shopping/shipping-delivery/faq/index_ro.htm | EU Your Europe (RO) | Consumer-facing phrasing of the 30-day rule and the additional period. |
| 5 | https://www.codulcivil.ro/art-1274-riscul-in-contractul-translativ-de-proprietate | Civil Code art. 1274 | B2B risk rule: risk stays with the party obliged to deliver until handover, "în lipsă de stipulație contrară". The B2B clause is drafted as that contrary stipulation. |
| 6 | https://www.emag.ro/help/termeni-si-conditii/ | Live T&C (eMAG) | Ownership transfers on delivery after payment; Romania-only delivery; 7-day refund when an item cannot be delivered. |
| 7 | https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf | Live T&C (ABOUT YOU, June 2026) | Clause that consumers should report visible transport damage at delivery, while omitting to do so does not affect their legal rights. |

## Mandatory-element checklist

| Element | Legal basis | Where in template |
|---|---|---|
| Delivery arrangements and the date by which the trader undertakes to deliver | OUG 34/2014 art. 6(1)(g) | "Modalități de livrare…", "Termenele de livrare" |
| Eco-friendly delivery options, if available | art. 6(1)(g) as amended by OUG 18/2026 (from 27.09.2026) | "Modalități de livrare…" (`delivery.eco_options`) |
| All delivery and transport costs shown before the order, clearly and prominently right before ordering | art. 6(1)(e), art. 8(2) | "Costurile de livrare" |
| Consumer does not bear costs they were not informed of | art. 6(6) | idem |
| Delivery without undue delay, at most 30 days unless agreed otherwise | art. 18(1); Directive 2011/83 art. 18 | "Termenele de livrare" |
| Additional period, then termination; immediate termination if the date is essential or the trader refuses to deliver | art. 18(2)-(3) | idem |
| Refund within 7 days of termination | art. 18(4) | idem; "Disponibilitatea produselor" |
| Risk passes when the consumer takes physical possession | art. 20; Directive 2011/83 art. 20 | "Transferul riscului…" |
| No pre-ticked paid extras | art. 22 | "Costurile de livrare" |
| Payment-method fees capped at cost | art. 19^1 | idem |
| Non-discriminatory access for EU customers | Regulation (EU) 2018/302 art. 4 | "Zonele de livrare" |
| Complaint-handling policy referenced | art. 6(1)(g) | Contact (and the consumer-disputes doc) |

## Recent legal changes (verified)

- OUG 18/2026: eco-friendly delivery options must be disclosed where available (27.09.2026), and payment-method fees are now explicitly sanctioned (19.06.2026).
- No change to art. 18 or art. 20 since OUG 34/2014 was adopted (art. 19 was repealed earlier).

## Uncertain points / needs legal review

1. **B2B risk clause.** It puts risk on the professional buyer from handover to the first carrier when we organise transport at the buyer's request. This relies on the suppletive nature of Civil Code art. 1274. Check it against the business's actual Incoterms or commercial practice.
2. **Ownership clause** ("se transferă la momentul livrării, cu condiția achitării integrale a prețului"). This is contractual, a retention-of-title style clause. Under the Civil Code (art. 1674), ownership passes at contract conclusion unless agreed otherwise. The clause is common market practice (eMAG §14.1). For B2B, enforceability against third parties may need registration in the AEGRM (Arhiva Electronică de Garanții Reale Mobiliare). Not verified.
3. **Delivery placeholders are free text.** `delivery.zones`, `delivery.carriers`, `delivery.times` and `delivery.costs` are rendered as single strings. If the generator models them as lists or tables, adapt the template; it currently assumes text.
4. **Refusing a parcel at delivery.** See note 2 in sources/returns-refunds.md.
5. **Cross-border delivery and customs** (non-EU zones) are not covered. Add a clause if `delivery.zones` includes non-EU countries (customs duties and import VAT are the buyer's responsibility, IOSS, and so on).

## Placeholders used

`company.*` (legal_name, address, reg_com, cui), `site.name`, `site.url`, `contact.complaints_email`, `contact.phone`, `contact.address`, `delivery.zones`, `delivery.carriers`, `delivery.times`, `delivery.costs`, `delivery.eco_options` (already in CONVENTIONS.md), `payments.methods`, `business.b2c`, `business.b2b`, `business.marketplace`, `doc.version`, `doc.effective_date`.
