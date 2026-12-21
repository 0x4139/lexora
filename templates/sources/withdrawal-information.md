# Sources: withdrawal-information (Informații privind dreptul de retragere)

Inventory: 067 (Right of Withdrawal Information), 069 (Online Withdrawal Mechanism). Last legal check: 2026-12-21.

## Sources

| URL | Retrieved | What was taken |
|---|---|---|
| https://legislatie.just.ro/Public/DetaliiDocument/158913 | 2026-12-21 | OUG 34/2014 consolidated at 27.03.2026: art. 6 alin. (1) lit. h)-k) and alin. (4); art. 9-16; **art. 11^1** (full text); Annex part A ("Model de instrucțiuni privind retragerea"), including **pct. 3 as amended by OUG 18/2026**. The template's §1 and §3 reproduce the model wording with the completion instructions applied (pct. 1 a)-e), 2, 3, 4, 5 a)-c)). |
| https://legislatie.just.ro/Public/DetaliiDocumentAfis/308474 | 2026-12-21 | OUG 18/2026: preamble (transposes Directive (EU) 2023/2673 and Directive (EU) 2024/825); art. III-IV (application dates); art. V (repeals OG 85/2004 from 19.06.2026). |
| https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf | 2026-12-21 | ANPC guide, 2026 edition, pct. 5.2.1-5.2.7. Taken: goods must be returned within 14 days of *communicating* the withdrawal, and withdrawal cannot be conditioned on returning the goods within the 14-day period; the packaging may be opened (EU CRD Guidance 2021/C 525/01 pct. 5.5.4); partial withdrawal from multi-item orders; refund postponement rules. **Note:** the guide (published 06.07.2026) does not discuss art. 11^1 / the withdrawal button. |
| https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf | 2026-12-21 | Real-world June 2026 implementation by ABOUT YOU: the Annex A pct. 3 sentence ("Vă puteți exercita dreptul de retragere și online la …") is inserted directly into the instructions. We used the same approach. |
| https://www.apple.com/legal/internet-services/itunes/ro/rightofwithdrawal-ro.pdf | 2026-12-21 | Example of a step-by-step description of an online withdrawal flow (account → order → confirm) and of the confirmation e-mail content. |
| https://trusted.ro/2026/08/04/cum-pot-implementa-magazinele-online-functia-de-retragere-din-contract-modificare-prin-oug-18-2026/ | 2026-12-21 | Implementation practice: placement in the footer, returns page and account; guest orders; no mandatory reason field; pre-fill for logged-in users. A secondary source, used only for UX wording. |
| https://www.avocatnet.ro/articol_71661/ | 2026-12-21 | Confirms that the function applies from 19.06.2026 to distance contracts concluded through an online interface, not only financial services. A secondary source. |

## Official texts relied on (verbatim extracts)

**Art. 11^1 OUG 34/2014** (introduced by OUG 18/2026 art. II pct. 13, applicable from 19.06.2026):
> (1) În cazul contractelor la distanță încheiate prin intermediul unei interfețe online, profesionistul se asigură că există posibilitatea retragerii din contract a consumatorului utilizând o funcție de retragere. (2) Profesionistul are obligația etichetării funcției de retragere din contract prin utilizarea mesajului «retrageți-vă din contract aici» sau a unei formulări similare, lipsită de ambiguitate, într-un mod ușor de citit, disponibilă în permanență pe toată durata perioadei de retragere, afișată în mod vizibil pe interfața online și ușor accesibilă consumatorului. (3) … declarații online de retragere … (4) … a) numele său; b) detalii de identificare a contractului …; c) detalii privind mijlocul electronic prin care confirmarea retragerii va fi trimisă consumatorului. (5) … funcției de confirmare. (6) … «confirmați retragerea». (7) … confirmare de primire a retragerii pe un suport durabil, inclusiv conținutul acesteia, precum și data și ora transmiterii acesteia. (8) … dacă a trimis declarația de retragere online … înainte de expirarea perioadei respective.

**Annex A pct. 3 (as amended by OUG 18/2026 art. II pct. 21):**
> «Vă puteți exercita dreptul de retragere și online la [introduceți adresa de internet …]. Dacă utilizați această funcție online, vă vom transmite, fără întârzieri nejustificate, o confirmare de primire a retragerii pe un suport durabil (de exemplu, prin e-mail), incluzând conținutul acesteia, precum și data și ora transmiterii acesteia».

**Art. 6 alin. (1) lit. h)** (as amended by OUG 18/2026 pct. 8, applicable from 19.06.2026) now also requires "informații cu privire la existența și amplasarea funcției de retragere prevăzute la art. 11^1".

## Mandatory elements checklist

| Element | Legal basis | Template section |
|---|---|---|
| Existence of the right, 14 days, no reason needed | art. 9 alin. (1); Annex A | §1 |
| Start of the period by contract type (goods, multiple goods, lots, periodic delivery, digital content) | art. 9 alin. (2); Annex A pct. 1 | §1 (conditional on `business.sells_goods` / `sells_digital` / `subscriptions`) |
| Trader name, geographical address, phone, e-mail | art. 6 alin. (1) lit. c), h); Annex A pct. 2 | §2 |
| How to withdraw: unequivocal statement; the model form may be used but is optional | art. 11 alin. (1) | §2 |
| **Existence and location of the online withdrawal function** | art. 6 alin. (1) lit. h) + art. 11^1 (from 19.06.2026); Annex A pct. 3 | §2.1 (`returns.withdrawal_url`) |
| Label "retrageți-vă din contract aici", permanently available during the withdrawal period | art. 11^1 alin. (2) | §2.1 |
| Online declaration fields: name, contract identification, electronic channel for confirmation | art. 11^1 alin. (4) | §2.1 |
| Confirmation button "confirmați retragerea" | art. 11^1 alin. (5)-(6) | §2.1 |
| Acknowledgment on a durable medium with content, date and time | art. 11^1 alin. (7); Annex A pct. 3 | §2.1 |
| Sending the communication before expiry is sufficient | art. 11 alin. (2); art. 11^1 alin. (8) | §2.1, §2.2 |
| Refund of all payments including standard delivery, within 14 days, same payment means, no fees | art. 13 alin. (1)-(3); Annex A | §3 |
| Refund may be withheld until goods (or proof of dispatch) are received, unless the trader collects | art. 13 alin. (4); Annex A pct. 4 | §3 (conditional on `returns.seller_collects`) |
| Return of goods within 14 days / trader collects | art. 14 alin. (1); Annex A pct. 5 a) | Returns subsection |
| Who bears the direct return cost, with an estimate for goods that cannot be returned by post | art. 6 alin. (1) lit. i); art. 14 alin. (2); Annex A pct. 5 b) | Returns subsection (`returns.cost_borne_by`, `returns.bulky_cost_estimate`) |
| Liability only for diminished value from excessive handling | art. 14 alin. (3)-(4); Annex A pct. 5 c) | Returns subsection |
| Digital content: consumer stops using it, trader may block access, user content can be retrieved | art. 13 alin. (6)-(9); art. 14 alin. (2^1) | Digital content subsection |
| Exceptions, or circumstances in which the right is lost | art. 6 alin. (1) lit. k); art. 16 | §4 |
| Proportionate payment for services started during the withdrawal period (services only) | art. 6 alin. (1) lit. j); art. 14 alin. (5); Annex A pct. 6 | Not included (goods and digital content shops). Add for service contracts |
| Romanian language | art. 6 alin. (7) | Yes |
| Ancillary contracts terminate automatically | art. 15 | §3 |
| Computation of time limits (calendar days, non-working last day) | art. 24 | §1 |

## Recent legal changes (verified)

1. **Online withdrawal function: transposed.** Directive (EU) 2023/2673 (art. 11a of Directive 2011/83/EU) is transposed by **OUG nr. 18/2026** (M. Of. nr. 236 din 26.03.2026), which inserts **art. 11^1 into OUG 34/2014**. It applies **from 19.06.2026** (OUG 18/2026 art. IV alin. (1) covers art. II pct. 8 and 13). The article sits in the general Chapter III, so it covers *all* distance contracts concluded through an online interface, not only financial services.
2. Annex A pct. 3 was replaced (the new model sentence on the online function). The consolidated text gives 26.03.2026 as the in-force date of the annex change.
3. OUG 18/2026 also inserted art. 19^1 (no payment-method surcharges above cost, from 19.06.2026) and art. 16^1-16^5 (distance financial services). It repealed OG 85/2004 from 19.06.2026.
4. From **27.09.2026**, OUG 18/2026 pct. 7, 9-12 and 16 (Directive (EU) 2024/825) changed the pre-contractual information requirements (eco-friendly delivery, harmonised legal-guarantee notice, repairability, software updates). These are handled in terms-of-sale, not here.

## Open points for legal review

- **Extended withdrawal period** (`returns.period_days` > 14): the template applies the statutory regime to the whole extended period. Some traders (e.g. ABOUT YOU) instead keep the 14-day statutory right and add a separate contractual "drept de returnare voluntară" with different conditions. Confirm which approach the client wants.
- **Partial withdrawal** from a multi-item order: the ANPC guide says it is possible "convenind în acest sens cu profesionistul". The template states it as allowed, which is more favourable to the consumer. Confirm the client accepts this.
- **Cash-on-delivery refunds**: the law requires the same payment means unless the consumer expressly agrees otherwise. Refunds of COD payments by bank transfer need that agreement (IBAN collected through the form). `returns.refund_method` must not contradict art. 13 alin. (2).
- **Sanctions**: secondary sources quote different fines for breaching art. 11^1 (5,000-15,000 lei, or "up to 100,000 lei"). The amended art. 28 alin. (5) penalty letters for art. 11^1 were **not verified**.
- **ANPC has issued no specific guidance on the withdrawal button** that we could find. The 2026 guide is silent on it, so the UX details (account pre-fill, guest access, optional reason) come from the Directive's recitals and practitioner sources.
- **Contracts concluded before 19.06.2026** whose withdrawal period was still running on that date: it is unclear whether art. 11^1 applies to them. This is irrelevant for new orders.
