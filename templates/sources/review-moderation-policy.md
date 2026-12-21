# Sources: review-moderation-policy (Politica de recenzii și moderare)

Template: `templates/ro/review-moderation-policy.md`. Inventory: 131 Content Moderation Policy, 132 Illegal Content Reporting Procedure, 133 Notice and Action Policy, 134 Content Appeals Procedure, 135 User Complaints Procedure, 139 Review and Rating Policy, 143 Community Guidelines. Generate when `signals.reviews` or `signals.ugc` is true. It is referenced from `terms-and-conditions` (§ „Acceptarea Termenilor”) and `platform-business-terms` through `links.review_policy`. Last legal check: 2026-12-21.

## Sources

| # | Source | Retrieved | What was taken |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocument/88290 (Legea 363/2007, consolidated 27.03.2026) | 2026-12-21 | **Art. 7 alin. (6)**: where a trader gives access to consumer reviews, information on whether and how it ensures that the published reviews come from consumers who actually used or bought the product is material information. **Anexa nr. 1 pct. 26**: stating that reviews come from consumers who used or bought the product without taking reasonable and proportionate steps to check it is a practice that is unfair in all circumstances. **Pct. 27**: submitting or commissioning fake reviews or endorsements, or misrepresenting consumer reviews or social endorsements. (Numbering verified on the consolidated text; the Directive numbers them Annex I pt. 23b and 23c.) |
| 2 | http://publications.europa.eu/resource/celex/32022R2065 (DSA, RO) | 2026-12-21 | art. 6 (hosting liability), 8 (no general monitoring), 9-10 (orders), 11-12 (points of contact), **14** (T&C must describe restrictions, moderation tools incl. algorithmic decision-making and human review, internal complaint rules; art. 14(2) notice of significant changes), 15 (transparency reports; micro/small exempt), **16** (notice elements, anonymous notices for Directive 2011/93 art. 3-7 offences, confirmation, decision to notifier), **17** (statement of reasons content), 18 (criminal offences threatening life or safety), 19 (micro/small exemption from Section 3), **20** (internal complaints: free, at least 6 months, not solely automated, qualified staff), 21 (certified out-of-court bodies), 22 (trusted flaggers), 23 (misuse, after prior warning; criteria), 24 (platform transparency), 53 (complaint to the Digital Services Coordinator). |
| 3 | https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:52021XC1229(05) | 2026-12-21 | Commission UCPD Guidance (2021/C 526/01), section on consumer reviews: "reasonable and proportionate steps", disclosure of incentivised reviews, no suppression of negative reviews, clear information on how reviews are processed and how the average is calculated. Not re-read in full in this run; cited for the approach. |
| 4 | https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf | 2026-12-21 | ANCOM as Romanian Digital Services Coordinator (Legea 50/2024); ANPC position on reviews in e-commerce. |
| 5 | Private lawyer-drafted reference documents supplied by the project owner (October–November 2026) | — | Structure and base wording (see "Reference drafts comparison"). |

## Mandatory-element checklist

| Element | Legal basis | Template section | Applicability |
|---|---|---|---|
| Access to all reviews (positive and negative) | Legea 363/2007 art. 7 alin. (6) | §5 | Mandatory where reviews are shown |
| Whether and how reviews are verified | Legea 363/2007 art. 7 alin. (6) | §2 (`reviews.verified`, `reviews.verification_measures[]`) | Mandatory where reviews are shown |
| No "verified" claim without reasonable and proportionate checks | Legea 363/2007 Anexa 1 pct. 26 | §2 (the `elif` branch says reviews are not presented as verified) | Mandatory |
| Ban on fake / commissioned reviews and misrepresentation | Legea 363/2007 Anexa 1 pct. 27 | §4 (f)-(h), §6 last paragraph | Mandatory |
| Disclosure of incentivised reviews | UCPD Guidance 2021/C 526/01; Legea 363/2007 art. 7 | §2 „Recenzii stimulate” (`reviews.incentives`) | Mandatory if incentives exist |
| How the average rating is computed | UCPD Guidance (transparency) | §5 | Recommended |
| Moderation policy, tools, algorithmic decisions, human review | DSA art. 14(1) | §7 (`moderation.timing`, `service.automated_moderation`) | Mandatory for hosting services |
| Notice-and-action mechanism and notice content | DSA art. 16(1)-(2) | §6 | Mandatory for hosting services |
| Confirmation of receipt; decision to notifier | DSA art. 16(4)-(5) | §6, §8 | Mandatory |
| Statement of reasons (measure, facts, automation, legal or contractual ground, redress) | DSA art. 17(1), (3) | §8 | Mandatory for hosting services |
| Notification of offences threatening life or safety | DSA art. 18 | §11 | Mandatory |
| Internal complaint system, ≥ 6 months, not solely automated | DSA art. 20 | §9 (`moderation.appeal_response_days`) | Mandatory for online platforms (not micro/small, DSA art. 19); offered to all as good practice |
| Out-of-court dispute settlement information | DSA art. 21 | §9 | Mandatory for online platforms (not micro/small) |
| Priority to trusted flaggers | DSA art. 22 | §6 (only if `not company.small_enterprise`) | Online platforms (not micro/small) |
| Misuse: suspension after prior warning | DSA art. 23 | §10 | Online platforms (not micro/small); harmless for others |
| Single point of contact, languages | DSA art. 11-12 | §11 | Mandatory for intermediary services |
| Transparency reports | DSA art. 15, 24 | §13 (only if `not company.small_enterprise`) | Not micro/small |
| Right to complain to the Digital Services Coordinator (ANCOM) | DSA art. 53; Legea 50/2024 | §9 | Information, recommended |
| Notice of significant changes to the policy | DSA art. 14(2) | §14 / §13 | Mandatory |

## Recent legal changes

- Legea 363/2007 was amended to transpose Directive (EU) 2019/2161 (Omnibus): art. 7 alin. (4^1)-(4^2), (6) and Anexa 1 pct. 24, 26, 27 are in the consolidated text of 27.03.2026.
- DSA applies to all intermediary services since 17.02.2024; Legea 50/2024 designates ANCOM as Digital Services Coordinator.

## Reference drafts comparison

The private reference drafts include a stand-alone review and moderation policy for a listing platform. Adopted, in generalised form:

- the overall structure (who may post, how provenance is ensured, what a review contains, what is forbidden, the reviewed party's reply, display and average rating, flagging, moderation, reasons, appeals, liability, changes);
- the "we do not verify each experience individually, but we take these measures" formulation, which keeps the art. 7 alin. (6) disclosure honest when there is no purchase check, and the rule that a summary of the measures is shown next to the reviews;
- one review per experience, the ban on multiple accounts, and the conflict-of-interest ban (the reviewed business, its staff and relatives, competitors);
- the list of forbidden content and behaviours (unprovable criminal accusations, review-for-advantage, threats of negative reviews, coordinated campaigns);
- graduated measures, including hiding a review "under verification" and removing only the offending text while keeping the rating;
- the rule that hidden reviews are excluded from the average and that paid plans do not influence reviews;
- the 6-month appeal window, review by a person who did not take the first decision, and a fixed response time (here a placeholder with a 15-working-day default).

Added beyond the reference drafts: incentivised-review disclosure, the explicit Anexa 1 pct. 26/27 wording, anonymous notices for child sexual abuse offences, trusted flaggers, misuse criteria (art. 23(3)), orders from authorities (art. 9-10), ANCOM complaint (art. 53), transparency reporting (art. 15/24) conditional on company size, and conditionals for shops that are not marketplaces (the shop itself replies to reviews).

## Open points for legal review

1. **Is the site an "online platform"?** A shop or directory that publishes user reviews at the request of users is a hosting service and, if dissemination to the public is not a minor ancillary feature, an online platform (DSA art. 3 lit. (i)). Reviews on a product page are often argued to be ancillary. The template applies the platform rules (art. 20-23) to everyone as good practice; confirm per client.
2. **Micro and small enterprises** (`company.small_enterprise`, Recommendation 2003/361/EC: < 50 staff and turnover or balance sheet ≤ €10M) are exempt from DSA Section 3 (art. 19) and art. 15. The template still offers appeals but omits trusted-flagger priority and transparency reports when the flag is true. If the flag is unknown, the conservative branch (not small) is rendered.
3. **Display name and anonymisation on account deletion** (`reviews.display_name`, `reviews.anonymised_on_deletion`): keeping reviews after deletion is based on legitimate interest; confirm the balancing test and that the remaining text does not identify the author.
4. **Partial removal (keeping the rating, removing text)** changes a user's content; confirm it is acceptable under the UGC licence in the terms.
5. **Appeal response time** (`moderation.appeal_response_days`, default 15 working days) is a commitment; the DSA only requires "timely" handling.
6. **Commission UCPD Guidance** was cited, not re-read in full in this run.

## Placeholders used

Existing: `company.legal_name`, `company.cui`, `site.url`, `doc.*`, `links.terms`, `links.privacy_policy`, `contact.email`, `contact.abuse_email`, `service.min_age`, `service.report_url`, `service.automated_moderation`, `signals.accounts`, `signals.reviews`, `signals.ugc`, `business.marketplace`.
New (added to CONVENTIONS): `company.small_enterprise`, `links.business_terms`, `reviews.verified`, `reviews.verification_measures[]`, `reviews.subject`, `reviews.rating_scale`, `reviews.display_name`, `reviews.sort_order`, `reviews.sort_options`, `reviews.owner_reply`, `reviews.incentives`, `moderation.timing`, `moderation.appeal_response_days`, `ranking.paid`.
