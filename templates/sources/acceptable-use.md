# Sources: acceptable-use (Politica de utilizare acceptabilă)

Inventory: 009 Acceptable Use Policy, 095 Content Moderation Policy, 096 Notice and Action Procedure (DSA). Researched 2026-12-21.

## Sources

| # | URL | Type | What I took from it |
|---|---|---|---|
| 1 | http://publications.europa.eu/resource/celex/32022R2065 (Cellar; EUR-Lex blocks automated access) | DSA, official RO text | art. 6 (hosting liability exemption), 8 (no general monitoring obligation), **14** (T&C must describe restrictions, moderation policies, algorithmic decision-making, human review, internal complaints), **16** (notice elements: reasons, exact location/URL, name and email, good-faith statement; anonymous notices allowed for offences under Directive 2011/93 art. 3–7; confirmation of receipt; decision and redress information), **17** (statement of reasons), **18** (notify suspected criminal offences threatening life or safety), 20 (internal complaint system, ≥6 months), 21 (out-of-court dispute settlement), **23** (suspension for misuse, after prior warning). |
| 2 | http://publications.europa.eu/resource/celex/32026R1744 | Reg. (EU) 2026/1744 (AI digital omnibus) | New art. 5(1)(ba) (AI-generated non-consensual intimate imagery) and (bb) (child sexual abuse material) prohibitions, applicable **from 2.12.2026**. Used for the AI-features section. |
| 3 | http://publications.europa.eu/resource/celex/32024R1689 | AI Act | art. 5 (prohibited practices), art. 50(4) (deployer duty to disclose deepfakes). |
| 4 | https://www.neolo.com/romania/tos/ | Live RO hosting T&C | Structure of the AUP part: malware, spam, DDoS, unauthorised access. |
| 5 | https://lumadock.com/legal/acceptable-use-policy?language=romanian | Live AUP in Romanian | Wording for resource abuse, scanning, mass mailing. |
| 6 | https://www.spaceship.com/ro/legal/hosting-aup/ | Live AUP (RO translation) | Abuse-reporting procedure and enforcement steps. |
| 7 | Codul penal art. 360–365, 374 (legislatie.just.ro, Legea 286/2009) | Statute (cited, not re-downloaded for this task) | Offences against computer systems and data (illegal access, illegal interception, data and system integrity, misuse of devices); child pornography (art. 374). |
| 8 | Legea 506/2004 art. 12 | Statute (cited from another agent's download in this session) | Unsolicited commercial communications need prior consent. Legea 219/2026 (MO 964/19.11.2026) amended art. 4 (cookies), not art. 12. |

## Mandatory-element checklist

| Element | Legal basis | Where in template |
|---|---|---|
| Restrictions on use, in clear and plain language | DSA art. 14(1) | §1–§4 (+ §5 AI) |
| Content moderation policies, tools, algorithmic decisions and human review | DSA art. 14(1) | "Cum aplicăm această politică" |
| Single point of contact / notice mechanism, electronic | DSA art. 11, 12, 16(1) | "Raportarea conținutului ilegal…" |
| Notice elements (reasons, URL, name/email, good-faith statement) | DSA art. 16(2) | idem (bullet list) |
| Anonymous notices for child sexual abuse offences | DSA art. 16(2)(c), Directive 2011/93 art. 3–7 | idem |
| Confirmation of receipt, decision, redress | DSA art. 16(4)–(6) | idem |
| Statement of reasons for restrictions | DSA art. 17 | "Cum aplicăm…" |
| Notification of offences threatening life or safety | DSA art. 18 | "Raportarea…" |
| Internal complaint system (≥6 months), out-of-court dispute settlement | DSA art. 20, 21 (online platforms only) | "Contestații" |
| Suspension for misuse after warning | DSA art. 23 (online platforms only) | conditional on `signals.ugc` |
| Spam ban | Legea 506/2004 art. 12 | §3 |
| AI misuse (prohibited practices, deepfake disclosure) | AI Act art. 5, 50(4); Reg. 2026/1744 | §5 (if `business.ai_features`) |

## Recent legal changes (verified)

- **Reg. (EU) 2026/1744** (OJ L 24.7.2026, in force 27.7.2026) adds AI Act art. 5(1)(ba)–(bb), applicable **2.12.2026**.
- **Legea 219/2026** amended Legea 506/2004 (cookies, art. 4). It does not affect the spam rule used here (seen in another agent's research; I did not read the full text myself).

## Uncertain points / needs legal review

1. **DSA micro and small enterprise exemption.** Under DSA art. 19, online platforms that are micro or small enterprises are exempt from Section 3 (incl. art. 20, 21, 23). The template still offers internal complaints and mentions out-of-court bodies, as good practice. This is harmless, but a reviewer may want to drop it for tiny B2B SaaS that are mere hosting services, not platforms. Art. 14, 16, 17 and 18 apply to all hosting providers.
2. **Romanian Digital Services Coordinator.** The template names **ANCOM** as DSC under Legea 50/2024. I did not re-verify this for the task, nor whether any amendment changed it.
3. **Codul penal article numbers** (360–365, 374) are cited from general knowledge, not from a fresh download of the consolidated code.
4. **"Fair use" limits** (`service.usage_limits`) must match the actual plan descriptions. A consumer-facing limit that is not disclosed before the contract could be an unfair or misleading term (Legea 193/2000, Legea 363/2007).
5. **Terrorist content orders** (Reg. 2021/784) need a 1-hour removal process only if the provider actually receives removal orders. The template only mentions the category.

## Placeholders used

`company.legal_name`, `company.cui`, `site.*`, `contact.email`, `business.ai_features`, `signals.ugc`, `doc.*`; new: `contact.abuse_email`, `service.name`, `service.report_url`, `service.automated_moderation`, `service.usage_limits[]` (`.resource`, `.limit`), `links.vulnerability_disclosure`, `links.terms`.

## Reference drafts comparison

A private lawyer-drafted SaaS terms document (November 2026) with an acceptable-use section was compared. Adopted, generalised: the ban on fake or paid reviews (now tied to Legea 363/2007 Anexa 1 pct. 26-27), the ban on collecting special-category data, full card data or passwords through customer forms unless agreed in writing, the ban on disproportionate resource use, and a fuller rule for commercial e-mail (identified sender, valid reply address, working unsubscribe link, prompt handling of opt-outs; Legea 365/2002 art. 6 alin. (1)). Not adopted: card-scheme prohibited-goods lists and a blanket pornography ban (business choices, not legal requirements).
