# Sources: terms-and-conditions (Termeni și condiții generali de utilizare a site-ului)

Inventory: 001 (Terms and Conditions), 002 (Terms of Use), 006 (Website Disclaimer), 007 (Copyright Notice), 013 (Language and Governing Law Notice), 099/100 (Account Suspension / Termination, user side), 137 (Recommendation System Transparency Notice, via the ranking-parameters section), 140 (User-Generated Content Terms). Sales-specific terms are in `terms-of-sale`; partner-side terms in `platform-business-terms`; detailed review and moderation rules in `review-moderation-policy`. Last legal check: 2026-12-21.

## Sources

| URL | Retrieved | What was taken |
|---|---|---|
| https://legislatie.just.ro/Public/DetaliiDocument/37075 | 2026-12-21 | Legea 365/2002 consolidated at 08.10.2024. Art. 5: identification (the template refers to the legal-notice page). Art. 6 alin. (1)-(2): commercial communications only with prior express consent, clearly identifiable, sender identified. Art. 11-15: the provider-liability framework, now largely superseded by the DSA. |
| https://legislatie.just.ro/Public/DetaliiDocument/88290 | 2026-12-21 | Legea 363/2007 art. 7 alin. (6): review-verification disclosure. Annex 1 pct. 26-27: fake reviews. |
| https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf | 2026-12-21 | ANCOM is the Digital Services Coordinator (Legea 50/2024 art. 14). DSA obligations for intermediary services and online platforms. |
| https://lawinsider.com/ro/contracts/6EdKPD1pbOV | 2026-12-21 | Typical RO website terms (updated 15.06.2024): "Conținutul site-ului este destinat uzului personal…", copyright prohibition list, "Nu garantăm că informațiile sunt exacte…", update clause. Wording adapted and modernised. |
| https://artizandelegal.substack.com/p/31-cum-creezi-termenii-si-conditiile | 2026-12-21 | Practitioner checklist of sections: acceptance, scope, privacy, IP, user obligations, liability, governing law, complaints. |
| https://www.emag.ro/help/termeni-si-conditii/ | 2026-12-21 | Benchmark for corrective measures on site misuse, IP clause, and reviews/comments rules. |
| https://intercom.help/SellaviRO/ro/articles/12276458-pagina-termeni-și-condiții-șablon | 2026-12-21 | Template wording for modification of terms and applicable law. |

Legal texts cited from memory of their standard wording and **not re-fetched** in this run (verify before publication): Legea 8/1996 (copyright), Legea 84/1998 (trademarks), Legea 193/2000 (unfair terms), Legea 506/2004 art. 12 (e-mail marketing consent), Codul civil art. 1203 (non-standard clauses) and art. 1351 (force majeure), CPC art. 113 alin. (1) pct. 8 and art. 126 alin. (2) (consumer forum; checked indirectly via CCR Decision 8/2016 commentary at https://legeaz.net/monitorul-oficial-170-2016/decizie-ccr-8-2016-art-113-ncpc), and DSA articles 6, 11, 12, 14, 16, 17.

## Mandatory / recommended elements checklist

| Element | Legal basis | Template section | Status |
|---|---|---|---|
| Provider identification accessible from the T&C | Legea 365/2002 art. 5 | Despre noi (plus a link to legal-notice) | Mandatory (the info itself lives in legal-notice) |
| Commercial communications only with prior consent; clearly identified; opt-out | Legea 365/2002 art. 6; Legea 506/2004 art. 12 | Comunicări comerciale (conditional `signals.newsletter`) | Mandatory if a newsletter exists |
| Review-verification disclosure | Legea 363/2007 art. 7 alin. (6) | Recenzii (conditional `signals.reviews`, DE COMPLETAT) | Mandatory if reviews are shown |
| T&C information on content-moderation policies, procedures and tools (algorithmic and human review) | DSA art. 14 alin. (1) | Conținutul publicat de Utilizatori (DE COMPLETAT) | Mandatory for intermediary/hosting services |
| Notice-and-action mechanism | DSA art. 16 | Same section | Mandatory for hosting services |
| Statement of reasons on restriction | DSA art. 17 | Same section | Mandatory for hosting services |
| Single points of contact (authorities, recipients) and languages | DSA art. 11, 12 | Same section; also legal-notice | Mandatory for intermediary services |
| Copyright notice and IP reservation | Legea 8/1996; Legea 84/1998 | Drepturi de proprietate intelectuală | Recommended (inventory 007) |
| Disclaimer on informational content | General civil law | Informațiile de pe Site | Recommended (inventory 006) |
| Third-party links | General civil law | Link-uri către alte site-uri | Recommended |
| No limitation of consumer rights; unfair-terms safeguard | Legea 193/2000; OUG 34/2014 art. 25 | Răspundere | Mandatory in substance (otherwise the clauses are void) |
| Governing law; consumer protection of habitual residence | Reg. (CE) 593/2008 art. 6 | Legea aplicabilă | Mandatory in substance for consumers |
| Language notice | OUG 34/2014 art. 6 alin. (7) (Romanian for contractual info) | Legea aplicabilă, limba… | Recommended (inventory 013) |
| Consumer forum at the consumer's domicile; B2B forum clause needs express acceptance | CPC art. 113 alin. (1) pct. 8, art. 126 alin. (2); Codul civil art. 1203 | Legea aplicabilă… | Mandatory in substance |
| ANPC / SAL information | OG 38/2015 art. 19; Ordinul ANPC 449/2022 | Legea aplicabilă… (conditional `business.b2c`) | Mandatory for B2C traders |

## Recent legal changes

- **DSA** (Reg. (UE) 2022/2065) has applied to all intermediary services since 17.02.2024. **Legea 50/2024** (in force 18.04.2024) designates ANCOM as Digital Services Coordinator and amends Legea 365/2002. The UGC section was written to DSA art. 11-17 rather than the older Legea 365 art. 11-15 regime.
- **ODR/SOL discontinued** on 20.07.2025 (Reg. (UE) 2024/3228; Ordinul ANPC 270/2026), so there is no SOL link.

## Open points for legal review

1. **Is a shop with reviews or comments a "hosting service" under the DSA?** If yes, art. 11-17 apply to that part of the site. Art. 20 (internal complaint-handling system) applies only to *online platforms* that are not micro or small enterprises. The template does not promise an art. 20 system. Confirm the classification for each client.
2. **UGC licence** ("neexclusivă, gratuită, pe întreaga durată de protecție, pentru întreaga lume"): under Legea 8/1996 the scope of an assignment or licence must be expressly stated. Confirm that click-wrap acceptance of this licence is sufficient and that the scope suits the client.
3. **Moderation description** comes from `moderation.timing` and `service.automated_moderation`; with no value it renders as a visible gap on purpose. It is a factual statement that must reflect the real process (DSA art. 14).
4. The liability exclusions are intentionally narrow and keep liability for intent and gross negligence (Civil Code art. 1355 alin. (1) prohibits excluding liability for intentional or gross-negligence damage; this was not re-verified in this run).
5. The 15-day prior notice of changes to account holders is a commercial commitment, not a statutory requirement for general website terms.

## Additions from the reference-draft comparison (2026-12-21)

New legal sources verified in this run: Legea 363/2007 consolidated at 27.03.2026 (art. 7 alin. (4^1) ranking information, alin. (6) reviews; Anexa 1 pct. 24 paid ranking, pct. 26-27 reviews) and OUG 34/2014 consolidated (art. 2 pct. 17-18, art. 3 alin. (1^1), art. 6^1). DSA art. 18, 20, 21, 23, 27 and OUG 141/2021 art. 18 were cited from the official texts' known numbering and not re-fetched.

New checklist rows:

| Element | Legal basis | Template section | Status |
|---|---|---|---|
| Electronic contracting info for the account contract (steps, storage, error correction, language, codes of conduct) | Legea 365/2002 art. 8 | Contul de utilizator → Încheierea contractului | Mandatory when accounts exist |
| Withdrawal right from a free consumer account contract paid with personal data, online withdrawal function, model form | OUG 34/2014 art. 3 alin. (1^1), art. 9, art. 11^1; Anexa B | Contul de utilizator; final model form (`accounts.consumer_withdrawal`) | See open point 6 |
| Platform role; not a party to contracts with partners | Civil law; OUG 34/2014 art. 6^1 lit. d) | Ce este Site-ul… (`business.marketplace`) | Recommended / mandatory for marketplaces |
| Marketplace information: trader status, consumer rights, split of obligations | OUG 34/2014 art. 6^1 lit. b)-d) | idem (`marketplace.transactions`, `marketplace.obligations_split`) | Mandatory for online marketplaces |
| Main ranking parameters and their relative importance | Legea 363/2007 art. 7 alin. (4^1); OUG 34/2014 art. 6^1 lit. a); DSA art. 27 | idem (`ranking.parameters[]`, `ranking.page_url`, `ranking.options`) | Mandatory where users can search offers from several traders |
| Paid placement clearly disclosed | Legea 363/2007 Anexa 1 pct. 24 | idem (`ranking.paid`, `ranking.paid_label`) | Mandatory if paid placement exists |
| Review verification and fake-review ban | Legea 363/2007 art. 7 alin. (6), Anexa 1 pct. 26-27 | Recenzii (`reviews.*`) | Mandatory if reviews are shown |
| Moderation timing and tools | DSA art. 14(1) | Moderarea… (`moderation.timing`, `service.automated_moderation`) | Mandatory for hosting services |
| Internal complaints (6 months), ODS, ANCOM, misuse | DSA art. 20, 21, 23, 53 | Moderarea… | Online platforms (not micro/small) |
| Right to terminate after a negative change of a digital service | OUG 141/2021 art. 18 | Modificarea Termenilor (`signals.accounts` + `business.b2c`) | Mandatory for consumer digital services |
| Complaint response time; SAL information on a durable medium | OG 38/2015; Ordinul ANPC 449/2022 | Legea aplicabilă… (`complaints.response_days`) | Mandatory for B2C traders |

## Reference drafts comparison

Two private lawyer-drafted general terms (October–November 2026) were compared: terms for visitors and users of a directory platform with partner profiles, quote requests and reviews, and terms of a SaaS website builder (whose SaaS-specific parts overlap with `saas-terms` and were not merged here). Per the brief, the platform material was integrated as conditional sections rather than as a separate template:

- `business.marketplace`: definitions (Partener, Profil, Conținutul Partenerului, Listare promovată), the platform's role and non-party clause, partner labels are not endorsements (`marketplace.labels`), ranking parameters with reasons, marking of promoted listings, partner content belongs to partners, liability carve-outs for partner products and contracts;
- `marketplace.lead_requests`: quote requests, no guarantee of a reply, partner as independent controller, verification and refusal of abusive requests, ban on using requests for prospecting or scraping;
- `signals.accounts`: free account contract of indefinite duration, minimum age, one personal account, social login, Legea 365/2002 art. 8 contracting steps and the codes-of-conduct statement, free closure, the consumer withdrawal right with the online withdrawal function and a model form, service vs commercial messages, 15-day notice of changes with the OUG 141/2021 art. 18 termination right, 30-day notice before shutting the service;
- `signals.ugc` / `signals.reviews`: a stronger UGC licence (host, reproduce, adapt for formatting or moderation, anonymised after account deletion), detailed review rules, a full DSA notice → reasons → appeal → ODS chain with a 6-month appeal window and a response-time placeholder, misuse suspension;
- general: personal-injury carve-out in the liability clause, user liability, force majeure, severability, assignment, no partnership, complaint response time and SAL information on a durable medium.

Kept from our template because the drafts were weaker or silent: consumer forum (CPC art. 113), the B2B forum clause with art. 1203 acceptance, governing-law protection for consumers resident in other member states, the copyright notice, and the ODR removal (no SOL link).

## Further open points for legal review (from the comparison)

6. **Withdrawal from a free account.** OUG 34/2014 art. 3 alin. (1^1) extends the ordinance to digital services supplied against personal data, **except** where the data are processed only to supply the service or to meet legal obligations. A free account whose data are used only to run the account may therefore be outside the withdrawal regime; an account whose data also feed marketing or analytics is inside it. The section renders only when `accounts.consumer_withdrawal` is true; decide per client. Whether art. 11^1 (withdrawal button) applies to such free contracts is not settled.
7. **Marketplace vs directory.** `marketplace.transactions` selects the art. 6^1 marketplace wording. A directory that only forwards quote requests is arguably not an "online marketplace" (no distance contract concluded through it) but still must disclose ranking parameters under Legea 363/2007 art. 7 alin. (4^1) if users search offers from several businesses.
8. **DSA art. 27** applies to online platforms using recommender systems; micro and small enterprises are exempt under art. 19. The template cites it alongside the consumer-law ranking rule.
