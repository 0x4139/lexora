# Sources and legal checklist: newsletter-notice

Template: `templates/ro/newsletter-notice.md`. Inventory entries covered: 017 Privacy Notice – Newsletter, 111 Newsletter Privacy Notice, 112 Marketing Consent Notice (Annex A–E), 113 Direct Marketing Policy (§8), 114 Unsubscribe Policy / Mechanism (§7, Annex G), 115 Email Communication Policy (§6). Everything was retrieved on 2026-12-21.

## Sources

| # | URL | Type | What was taken |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocument/56973 | Official RO text, Legea 506/2004 consolidated at 22.11.2026 | **Art. 12(1):** commercial communications by e-mail, fax, automated calling "sau prin orice altă metodă care folosește serviciile de comunicații electronice destinate publicului" need prior express consent. **Art. 12(2):** the soft opt-in, which requires an address "obținută în mod direct … cu ocazia vânzării … unui produs sau serviciu", only "produse sau servicii similare", and the chance to object "printr-un mijloc simplu și gratuit … atât la obținerea adresei …, cât și cu ocazia fiecărui mesaj". **Art. 12(3):** hiding the sender's identity is banned and a valid address for stop requests is required. **Art. 12(4):** (1) and (3) also apply to legal persons. **Art. 13(1)(q) and (2):** a fine of 5.000–100.000 lei, or up to 2% of turnover. |
| 2 | https://legislatie.just.ro/Public/DetaliiDocument/77218 | Official RO text, Legea 365/2002 (republished, consolidated 08.10.2024) | **Art. 6(1):** commercial communications by e-mail are banned unless the recipient gave prior express consent. **Art. 6(2)(a)–(d):** communications must be clearly identifiable, the sender identified, promotional offers clearly identifiable with accessible conditions, and contests and games likewise. |
| 3 | Romanian GDPR text (EUR-Lex RO) | Official EU text | Art. 7(1)–(4): demonstrating consent, keeping it distinct from other matters, withdrawal "la fel de simplu ca acordarea", no conditionality. Art. 21(2)–(3): absolute right to object to direct marketing. Art. 21(4): the right must be shown separately. Art. 8: age 16. |
| 4 | https://www.matheson.com/insights/cjeu-clarifies-direct-marketing-rules-under-eprivacy-directive/ (with https://cm.twobirds.com/en/insights/2025/understanding-soft-opt-in-when-free-deals-count-as-consent-under-eprivacy-rules and https://viewpoints.reedsmith.com/post/102luvt/ecj-rules-on-soft-opt-in-for-freemium-newsletters-no-separate-gdpr-legal-basis-r) | Law-firm summaries of **CJEU 13.11.2025, C-654/23 Inteligo Media v ANSPDCP** | (a) An editorial newsletter whose underlying purpose is commercial counts as direct marketing. (b) A free account that is part of a strategy leading to paid content can be a "sale" under art. 13(2) ePrivacy (art. 12(2) of the RO law). (c) Where art. 13(2) is met, GDPR art. 6(1) does not apply as a separate requirement (art. 95 GDPR), though the other GDPR duties still apply. (d) The exception must be read strictly. The Court's own text was **not read**: EUR-Lex and Curia blocked automated retrieval. |
| 5 | https://www.edpb.europa.eu/system/files/2025-02/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_ro.pdf | EDPB Guidelines 2/2023 v2.0, RO | Para. 47–51: tracking pixels and tracking links in e-mails trigger art. 5(3) (art. 4(5) of the RO law), which is why §5 makes open and click tracking consent-based. |
| 6 | https://www.avocatnet.ro/articol_53860/Comunic%C4%83rile-comerciale-prin-po%C8%99t%C4%83-electronic%C4%83-Probleme-juridice-asociate.html | RO legal publisher | How Romanian practice reads the cumulative conditions (consent under L. 365/2002 art. 6, the soft-opt-in conditions under L. 506/2004 art. 12(2)), and the broad meaning of "poștă electronică" (L. 506/2004 art. 2(1)(g)), which covers more than e-mail. |
| 7 | https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/legal-grounds-processing-data/can-data-received-third-party-be-used-marketing_ro | European Commission (RO) | Third-party lists: the source must be able to prove specific consent to sharing for marketing, and no one who has objected may be contacted. This is the basis for the "nu cumpărăm liste" commitment in §8. |
| 8 | https://www.sumup.com/ro-ro/confidentialitate/ | Live RO policy | The wording separating marketing from mandatory service communications ("Nu puteți renunța la primirea acestor comunicări"), adapted in §6. |
| 9 | https://commission.europa.eu/privacy-policy-websites-managed-european-commission/privacy-statement-management-subscription-europa-newsletters_ro | European Commission newsletter privacy statement (RO) | Overall structure of a stand-alone newsletter notice. The page rendered mostly navigation when fetched, so it had little influence on the wording. |

## Mandatory-element checklist

| Element | Legal basis | Where in the template |
|---|---|---|
| Prior, express consent for marketing by e-mail or SMS | Legea 506/2004 art. 12(1); Legea 365/2002 art. 6(1); GDPR art. 6(1)(a) | §3, Annex A and C |
| Consent request distinct from other matters; never pre-ticked; not a condition for a contract | GDPR art. 7(2), 7(4); art. 4(11) | §3 "Consimțământul", Annex intro |
| Being able to demonstrate consent | GDPR art. 7(1) | §2 (proof data), §3, §10 (`newsletter.proof_retention`) |
| Withdrawal at any time, as easy as giving consent, informed of this beforehand | GDPR art. 7(3), 13(2)(c) | §3, §7, Annex A and D |
| Soft opt-in: only customers, only similar products, objection offered at collection **and** in every message, free | Legea 506/2004 art. 12(2); CJEU C-654/23 | §3 (`newsletter.soft_opt_in`), Annex E and G |
| Sender identity not hidden; valid address for stop requests | Legea 506/2004 art. 12(3); Legea 365/2002 art. 5 and 6(2)(b) | §6, Annex G |
| Commercial communication clearly identifiable; promotions and contests with clear conditions | Legea 365/2002 art. 6(2)(a), (c), (d) | §6 |
| Legal persons covered | Legea 506/2004 art. 12(4) | §3 (`business.b2b`) |
| Absolute right to object to direct marketing, shown separately | GDPR art. 21(2)–(4) | §11 blockquote, §8 |
| Open and click tracking only with consent | Legea 506/2004 art. 4(5); EDPB 2/2023 para. 47–51 | §5 (`newsletter.tracking`), Annex B |
| All art. 13 elements: controller, DPO, purposes, bases, recipients, transfers, retention, rights, complaint, whether data are mandatory | GDPR art. 13(1)–(2) | §1, §2, §3, §9, §10, §11 |
| Age threshold | GDPR art. 8 | §4 |
| Processor contract with the e-mail service provider | GDPR art. 28 | §9 (`newsletter.provider`) |

## Recent changes (verified 2026-12-21)

- **CJEU C-654/23 Inteligo Media (13.11.2025).** A Romanian preliminary reference on avocatnet.ro's freemium newsletter, which ANSPDCP had fined. It widens the soft opt-in, since a free account linked to a paid offer can count as a "sale", and makes art. 12(2) a stand-alone basis. The template stays conservative: the soft opt-in is used only for customers who bought something, and consent remains the main basis. Widen it only after legal review.
- **Legea 219/2026** amended Legea 506/2004 art. 4 and 13(1)(i) on cookies. It did **not** amend art. 12. Its rules on withdrawal "cel puțin la fel de simplă" and on proof of consent apply to terminal-access operations, which include e-mail tracking pixels (see §5).

## Uncertain points for legal review

1. **Legea 365/2002 art. 6(1) vs Legea 506/2004 art. 12(2).** Art. 6(1) of L. 365/2002 bans commercial e-mail without prior express consent and has **no** soft-opt-in exception. The exception exists only in L. 506/2004 art. 12(2), which opens with "Fără a aduce atingere prevederilor alin. (1)" and transposes Directive 2002/58 art. 13(2). The usual reading is that 506/2004 is the later, special law, consistent with C-654/23, but confirm before enabling `newsletter.soft_opt_in`.
2. **C-654/23 reasoning** comes from secondary sources. Confirm the operative part on curia.europa.eu (the site blocked automated fetch).
3. **Legal basis for keeping proof of consent and the suppression list.** The template uses art. 6(1)(c) with art. 7(1) and art. 21(3). Many controllers use art. 6(1)(f) instead. Either is defensible; choose one consistently with the ROPA.
4. **E-mail tracking pixels.** EDPB 2/2023 confirms art. 5(3) applies. Whether consent to the newsletter can include open tracking, or a separate consent is needed, is not settled in Romania. The template uses a separate, optional checkbox (Annex B), which is the safest reading. I did not verify CNIL's 2025 work on e-mail tracking pixels in this session.
5. **When unsubscribing takes effect.** No Romanian statutory deadline exists; the template says "fără întârziere". Mailbox-provider bulk-sender rules (one-click List-Unsubscribe, RFC 8058, honoured within about 2 days) are industry requirements and were not verified this session. The template's one-click wording fits them.
6. **SMS and the soft opt-in.** Art. 12(2) speaks of "adresa de poștă electronică". Legea 506/2004 art. 2(1)(g) defines "poștă electronică" broadly, so it arguably covers SMS. The template does not apply the soft opt-in to SMS (§8, Annex C, consent only). Confirm if a client wants SMS soft opt-in.
7. **Marketing by phone with a human operator** is outside art. 12(1), and the GDPR plus the right to object would govern it. It is not covered by this notice.
8. **Default retention for proof of consent** (`newsletter.proof_retention`) is left to the client. Practitioners commonly use the 3-year general prescription period (Codul civil art. 2517) after unsubscribing.
9. **Age 16:** see `sources/privacy-policy.md`, point 1 (the "majorat digital" bill is unverified).
