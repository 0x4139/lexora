# Sources: platform-business-terms (Termeni și condiții pentru Parteneri)

Template: `templates/ro/platform-business-terms.md`. Inventory: 126 Marketplace Terms and Conditions (business side), 127 Seller Agreement, 128 Seller Code of Conduct (content requirements), 129 Seller Verification Policy and 130 Trader Traceability Information (only when `marketplace.transactions`), 144 Account Verification Policy, 145 Seller Ranking and Search Disclosure, 099/100 Account Suspension / Termination Policy (business accounts). 098 Developer Terms was considered and is **not** covered (no API/developer programme in scope). Generate when `business.marketplace` is true, i.e. the site lets third-party businesses ("Parteneri") present offers to users — a directory, listing platform, lead-generation site or marketplace. Last legal check: 2026-12-21.

## Sources

| # | Source | Retrieved | What was taken |
|---|---|---|---|
| 1 | https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32019R1150 (Regulation (EU) 2019/1150, P2B) | 2026-12-21 | Romanian terminology („servicii de intermediere online”, „utilizatori comerciali”, „suport durabil”, „clasament”) and every mandatory element listed below. Article content cited from the official text; the EUR-Lex HTML could not be fetched by the automated tool in this run, so the article contents were checked against the EUR-Lex summary and the reviewer should re-read art. 3-12 once. |
| 2 | https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:52020XC1208(01) | 2026-12-21 | Commission Guidelines on ranking transparency (2020/C 424/01): describe the main parameters and the reasons for their relative importance, how remuneration influences ranking; no duty to disclose algorithms (art. 5(6)). Cited for approach, not re-read in full. |
| 3 | http://publications.europa.eu/resource/celex/32022R2065 (DSA) | 2026-12-21 | art. 17 (statement of reasons, also required by DSA for content restrictions), art. 20 (complaints within 6 months), art. 29 (micro/small exemption from Section 4), art. 30 (trader traceability: data list, best-efforts verification, suspension, 6-month retention after the relationship ends, public display), art. 31 (compliance by design), art. 32 (right to information). |
| 4 | https://legislatie.just.ro/Public/DetaliiDocument/158913 (OUG 34/2014 consolidated) | 2026-12-21 | art. 2 pct. 17-18 (definitions of „piață online” and „furnizor de piață online”), art. 6^1 lit. a)-d) (ranking parameters, trader status, consumer rights do not apply to non-traders, split of obligations). |
| 5 | https://legislatie.just.ro/Public/DetaliiDocument/88290 (Legea 363/2007, consolidated 27.03.2026) | 2026-12-21 | art. 7 alin. (4^1) (ranking information for consumers), Anexa 1 pct. 24 (paid placement must be disclosed), pct. 27 (fake reviews). |
| 6 | https://eur-lex.europa.eu/eli/reg/2023/988/eng and https://webgate.ec.europa.eu/safety/consumers/consumers_safety_gate/obligationsForBusinesses/documents/Q&A.pdf | 2026-12-21 | GPSR art. 19 (distance-sales product information: manufacturer / responsible person, product identification, warnings and safety information) and art. 22 (online marketplace duties). Secondary summaries only; a consolidated version dated 29.05.2026 exists on EUR-Lex and was not read. |
| 7 | Private lawyer-drafted reference documents supplied by the project owner (October–November 2026) | — | Structure and base wording (see "Reference drafts comparison"). |

## Mandatory-element checklist (P2B unless stated)

| Element | Legal basis | Template section |
|---|---|---|
| Plain and intelligible T&C | art. 3(1)(a) | whole document; „Părțile și acceptarea Termenilor” |
| T&C easily available at all stages, including pre-contract | art. 3(1)(b) | „Părțile și acceptarea Termenilor” (`links.business_terms`) |
| Grounds for suspension, termination or restriction | art. 3(1)(c) | „Restricționarea, suspendarea și încetarea” → „Motive” |
| Additional distribution channels and affiliate programmes | art. 3(1)(d) | „Obiectul contractului…” (`p2b.other_channels`) |
| General information on effects of T&C on IP ownership and control | art. 3(1)(e) | „Conținutul Partenerului” → „Licența asupra Conținutului”; „Proprietatea intelectuală” |
| Changes: durable medium, ≥ 15 days notice, longer if adaptations needed; right to terminate (effective within 15 days); waiver by clear affirmative action; exceptions | art. 3(2)-(4) | „Modificarea Termenilor și a Serviciilor” (`p2b.change_notice_days`) |
| Identity of the business user visible | art. 3(5) | „Obiectul contractului…” |
| Statement of reasons for restriction/suspension, before or when it takes effect | art. 4(1), (5) | „Motivarea” |
| Termination: reasons and ≥ 30 days notice; exceptions | art. 4(2), (4) | „Încetarea pentru încălcări”; „Durata și încetarea contractului” (`p2b.termination_notice_days`) |
| Opportunity to clarify facts; reinstatement incl. data access | art. 4(3) | „Clarificare și repunere” |
| Main ranking parameters and reasons for their relative importance | art. 5(1), (5) | „Clasarea Partenerilor” (`ranking.parameters[]`) |
| Possibility to influence ranking against remuneration and its effects | art. 5(3) | idem (`ranking.paid`, `ranking.paid_description`) |
| Ancillary goods and services | art. 6 | „Tratamentul diferențiat, serviciile auxiliare…” (`p2b.ancillary_services`) |
| Differentiated treatment (own offers / controlled businesses) | art. 7 | idem (`p2b.differentiated_treatment`) |
| No retroactive changes | art. 8(a) | „Modificarea Termenilor…” |
| Conditions for termination by the business user | art. 8(b) | „Durata și încetarea contractului” |
| Access to information after termination | art. 8(c) | „Accesul la date” |
| Data access description (provider, business user, aggregated, third parties) | art. 9 | „Accesul la date” (`p2b.data_access_details`) |
| Restrictions on offering different conditions elsewhere (parity) and grounds | art. 10 | „Tratamentul diferențiat…” (`p2b.parity_clauses`) |
| Internal complaint-handling system: free, scope, swift handling, individual outcome | art. 11(1)-(3) | „Reclamațiile și medierea” |
| Annual information on complaint handling | art. 11(4) | idem (only if `not company.small_enterprise`) |
| At least two mediators named; good faith; reasonable share of costs | art. 12(1), (3), (4) | idem (`p2b.mediators[]`; small enterprises exempt, art. 12(7)) |
| Trader traceability (marketplaces with distance contracts) | DSA art. 30 | „Înregistrarea…” → „Trasabilitatea Partenerilor” (`marketplace.transactions`) |
| Pre-contractual, compliance and product-safety information by design | DSA art. 31; GPSR art. 19, 22; OUG 34/2014 art. 6, 6^1 | „Conținutul Partenerului” (`marketplace.transactions`) |
| Paid placement visibly marked | Legea 363/2007 Anexa 1 pct. 24 | „Planurile…” → „Promovarea plătită” |
| Electronic contracting information (steps, storage, error correction, language, codes of conduct) | Legea 365/2002 art. 8 | „Înregistrarea…” → „Încheierea contractului” |
| Express acceptance of non-standard clauses | Codul civil art. 1203 | „Anexă — Clauze acceptate în mod expres” |
| No exclusion of liability for intent, gross negligence, personal injury | Codul civil art. 1355 | „Răspunderea” |

## Reference drafts comparison

The private reference drafts include partner (business-user) terms for a listing platform with free and paid profiles, quote requests, reviews and paid promotion. Adopted, in generalised form:

- the role clause (intermediation only; no sale, no collection of money, not a party), the "no guaranteed results" clause and the visible partner identity;
- account creation by an authorised business user with personal liability for exceeding authority, evidence of authority on request, team access, and verification in public registers;
- unclaimed profiles created from public data and their claim/removal procedure;
- content requirements (real prices with taxes, reference price for discounts, own photos without other platforms' marks, non-discriminatory job ads, advertorials labelled as advertising, no duplicate profiles, own-site links only) and the obligation to inform team members whose data are published;
- the content licence limited to the contract term plus 12 months for promotional materials and the brand-mention opt-out;
- lead-handling obligations of the partner as independent controller (purpose limitation, no marketing without consent, security, breach notice, indemnity);
- the ranking clause with parameters in order of importance and a reason for each, paid influence, same parameters for all and no own brands;
- graduated measures, statement of reasons on a durable medium before or at the time of the measure, 30-day termination notice with the art. 4(4) exceptions, 6-month contestation, reinstatement;
- free internal complaint system and willingness to mediate; 15-day change notice with the right to terminate and waiver by affirmative action; non-retroactivity;
- liability cap (12 months of fees), indemnity, confidentiality (3 years), data-access description, the "independent controllers, not joint controllers, not processor" clause, IP, force majeure (15-day notice, 60-day termination right), assignment, entire agreement.

Changed or added relative to the reference drafts: art. 12 requires **at least two named mediators** (the reference only offered mediation with a mediator chosen by agreement, which suffices only for small enterprises) — now `p2b.mediators[]` with a small-enterprise fallback; explicit art. 3(1)(d), 6, 7, 10 disclosures with honest "unknown" markers; art. 4(3) data restoration; art. 11(4) annual publication; DSA art. 30-31 and GPSR art. 19 for real marketplaces; an art. 1203 annex for non-standard clauses; all site-specific features (multiple sites, credits, slots, bidding campaigns, sector annexes) were generalised or dropped.

## Open points for legal review

1. **Romanian P2B enforcement.** A draft emergency ordinance designated the Competition Council (Consiliul Concurenței) as the competent authority; whether it was adopted and its number were **not verified**. The template does not name an authority.
2. **Small-enterprise exemptions** (`company.small_enterprise`): P2B art. 11(5) and 12(7) exempt small enterprises from internal complaints and mediators; DSA art. 29 exempts micro/small marketplaces from art. 30-32. The template keeps the complaint system for everyone and only switches the mediator wording; if the flag is unknown, the stricter branch is rendered (mediator gap marker).
3. **Unclaimed profiles built from public data** raise GDPR (art. 14, legitimate interest) and unfair-competition questions (presenting non-members as listed). Confirm the balancing test and the claim/removal deadline.
4. **Non-refund of prepaid amounts** on termination by the partner is common B2B practice but may be scrutinised as an unfair term between professionals (Codul civil art. 1203 annex mitigates enforceability risk, not substance).
5. **Indemnity and liability cap** must be accepted expressly (art. 1203). The annex lists them; confirm the click-wrap mechanism.
6. **GPSR art. 19/22 wording** is based on secondary summaries and the Commission Q&A; a consolidated GPSR text dated 29.05.2026 exists and should be checked.
7. **Ranking parameters, data access and differentiated treatment** are factual statements; the generator renders a visible gap marker when they are unknown instead of a default "none".

## Placeholders used

Existing: `company.*`, `site.*`, `contact.email`, `contact.phone`, `contact.address`, `links.terms`, `links.privacy_policy`, `subscription.pricing_url`, `subscription.plans[]`, `subscription.renewal_reminder_days`, `subscription.payment_grace_days`, `service.liability_cap_months`, `complaints.response_days`, `business.codes_of_conduct`, `signals.reviews`, `reviews.owner_reply`, `doc.*`.
New (added to CONVENTIONS): `company.small_enterprise`, `contact.partners_email`, `links.business_terms`, `links.review_policy`, `marketplace.transactions`, `marketplace.lead_requests`, `marketplace.unclaimed_profiles`, `marketplace.lead_response_days`, `marketplace.obligations_split`, `ranking.parameters[]` (`.parameter`, `.reason`), `ranking.paid`, `ranking.paid_description`, `ranking.page_url`, `p2b.change_notice_days`, `p2b.termination_notice_days`, `p2b.mediators[]` (`.name`, `.contact`), `p2b.other_channels`, `p2b.ancillary_services`, `p2b.differentiated_treatment`, `p2b.parity_clauses`, `p2b.data_access_details`.
