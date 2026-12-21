# Sources and legal checklist: cookie-policy

Template: `templates/ro/cookie-policy.md`. Inventory entries covered: 051 Cookie Policy, 054 Cookie Inventory, 055 Cookie Classification Register (the tables grouped by category), 057 Third-Party Tracking Disclosure, 059 Advertising Tracking Disclosure, 060 Consent Withdrawal Procedure, 121 Personalised Advertising Disclosure. Everything was retrieved on 2026-12-21.

## Sources

| # | URL | Type | What was taken |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocument/56973 | Official RO text, Legea 506/2004 consolidated at **22.11.2026** | Verbatim text of art. 4(5) as amended, (5^1)–(5^6) and (6), plus art. 13(1)(i) and (2) for sanctions. The template paraphrases these closely. |
| 2 | https://legislatie.just.ro/Public/DetaliiDocument/316363 | Official RO text, **Legea nr. 219/2026** (MO nr. 964 of 19.11.2026) | The new banner rules: refusal at the same level as "accept all", not less visible; detailed settings kept separate and unable to replace first-layer refusal; no pre-ticked boxes or toggles on by default; no misleading wording or design; withdrawal at any time and at least as simple as giving consent; proof of consent and of when it was given. Also art. II: a 120-day compliance period. |
| 3 | https://www.edpb.europa.eu/system/files/2025-02/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_ro.pdf | EDPB Guidelines 2/2023 v2.0 (adopted 7.10.2024), RO version | The "similar technologies" list in §2: tracking pixels and links (para. 47–51), local processing and local storage (para. 44, 52–53), IP-only tracking (para. 54–56), unique identifiers. The core point taken: art. 5(3) applies whatever the technology, even when storage is not persistent. |
| 4 | https://www.edpb.europa.eu/system/files/documents/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf | EDPB Cookie Banner Taskforce report (18.01.2023) | Practice types A (no reject on the first layer), B (pre-ticked boxes), D/E (deceptive colours and contrast), H (legitimate interest cannot ground cookies, para. 24), I (cookies wrongly classed as essential), K (withdrawal must be easily accessible, for example an icon or a link in a visible standard place, para. 32–35). |
| 5 | https://europa.eu/youreurope/business/dealing-with-customers/data-protection/online-privacy/index_ro.htm | European Commission, Your Europe (RO) | Romanian wording for exempt cookies ("echilibrarea încărcării", input and authentication cookies) and for consent-based ones (social-plugin tracking, third-party advertising); "la fel de ușor să respingă … pe cât … să le accepte". |
| 6 | https://commission.europa.eu/cookies-policy_ro | European Commission cookie policy (RO) | Definitions of session vs persistent and first- vs third-party cookies, and the table columns (name, purpose, duration). |
| 7 | https://www.pluxee.ro/sites/g/files/jclxxe416/files/2026-02/Politica%20de%20cookies%20publicata%20pe%2005.07.2024.pdf | Live policy of a RO company (Pluxee România, published 05.07.2024) | Structure by category (strictly necessary, functional, audience measurement, targeting) and the RO description of pixels and SDKs. **Not followed:** its claim that aggregated analytics "may not be subject to consent". Romania has no statutory audience-measurement exemption (see uncertain point 3). |
| 8 | https://www.edpb.europa.eu (Guidelines 05/2020 on consent, RO) | EDPB | Consent must be specific and granular per purpose. Closing a banner or scrolling is not consent. |
| 9 | Secondary: https://startupcafe.ro/noile-reguli-pe-internetul-romanesc-un-avocat-explica-modificarile-aduse-de-legea-nr-219-2026-111683 (D&B David și Baias, 11.12.2026); https://www.legal500.com/intelligence/romania/privacy/upcoming-changes-to-romanian-cookie-consent-framework (Kinstellar, 5.05.2026) | Law-firm commentary | These confirmed how practitioners read Legea 219/2026 and the legislative history: proposal L256/2026 in the Senate, PL-x 455/2026 in the Chamber. They also state the application date of 22.11.2026 and a compliance deadline of 22.03.2027. |
| 10 | Browser help pages, checked to resolve with HTTP 200: support.google.com/chrome/answer/95647?hl=ro, support.mozilla.org/kb/clear-cookies-and-site-data-firefox, support.apple.com/ro-ro/guide/safari/sfri11471/mac, support.microsoft.com/ro-ro/edge/manage-cookies-in-microsoft-edge-view-allow-block-delete-and-use, tools.google.com/dlpage/gaoptout?hl=ro, youronlinechoices.com/ro/ | Vendor documentation | §7 browser instructions. The **amended art. 4(5)(b) requires them** whenever third parties store or access information. |

## Mandatory-element checklist

| Element | Legal basis | Where in the template |
|---|---|---|
| Prior consent for storing or accessing information on the terminal | Legea 506/2004 art. 4(5)(a); Dir. 2002/58 art. 5(3) | §3 |
| Information given before consent, clear and complete, in plain language and easily accessible | Legea 506/2004 art. 4(5)(b)(i) | the whole document; §3 |
| Purpose of the processing and how to withdraw consent | Legea 506/2004 art. 4(5)(b)(ii) | §4, §5 (purpose per cookie), "Retragerea" |
| For third parties: their general purpose, plus how to use browser settings to delete information or refuse third-party access | Legea 506/2004 art. 4(5)(b), last paragraph (as amended by L. 219/2026) | §6 and §7 |
| Exemptions: transmission only, or strictly necessary for a service the user expressly asked for | Legea 506/2004 art. 4(6)(a)–(b) | §3, "Cookie-uri strict necesare" |
| Refusal at the same level as "accept all" on the first layer, no less visible or accessible | Legea 506/2004 art. 4(5^2) | §4 |
| Detailed settings separate from, and not replacing, first-layer refusal | Legea 506/2004 art. 4(5^3) | §4 |
| No pre-ticked boxes or default-on toggles; no misleading wording; no design that makes refusal harder | Legea 506/2004 art. 4(5^4)(a)–(c) | §4 |
| Withdrawal at any time through an easily accessible mechanism, at least as simple as consenting | Legea 506/2004 art. 4(5^5); GDPR art. 7(3) | §4 (`consent.withdraw_method`) |
| Proof of consent and of when it was given | Legea 506/2004 art. 4(5^6); GDPR art. 7(1) | §4 "Dovada consimțământului" |
| Granular consent per purpose or category | GDPR art. 4(11), art. 6(1)(a); EDPB 05/2020 | §4, §5 |
| Cookie inventory: name, provider, purpose, duration, grouped by category | Legea 506/2004 art. 4(5)(b); GDPR art. 13 | §5 (`cookies[]`) |
| Similar technologies covered | EDPB 2/2023 | §2 |
| Personalised advertising and profiling disclosure | GDPR art. 13(1)(c), art. 21(2) | "Cookie-uri de marketing" |
| Joint controllership with third-party tag providers | GDPR art. 26; CJEU C-40/17 Fashion ID | §6 |
| Third-country transfers | GDPR art. 13(1)(f) | §6 (links to the privacy policy) |
| Rights and the complaint to ANSPDCP | GDPR art. 13(2)(b), (d); art. 77 | §8 |

## Recent changes (verified 2026-12-21)

- **Legea nr. 219/2026**, adopted 19.11.2026, published in MO nr. 964 of 19.11.2026. Verified on legislatie.just.ro: both the act itself and the consolidated Legea 506/2004 showing "(la 22-11-2026 … modificată/completată de Legea nr. 219/2026)". What it changes:
  - It rewrites art. 4(5)(b) (the information required before consent, including third parties and browser settings).
  - It adds art. 4(5^2)–(5^6), the banner rules listed above.
  - It amends art. 13(1)(i), so breaches of art. 4(5) and (5^2)–(5^6) are contraventions. Under art. 13(2), the fine is **5.000–100.000 lei**, or **up to 2% of turnover** for companies with turnover above 5.000.000 lei. ANSPDCP finds and sanctions these contraventions (art. 13(5)).
  - **Transitional period** (art. II): 120 days from entry into force. With entry into force on 22.11.2026, that is about **22.03.2027**. As of today, sites are inside the grace period for the new banner rules. The old consent requirement in art. 4(5)(a) still applies, and ANSPDCP has been fining under it in 2025–2026: a law firm, an AI-tools directory, a property-management platform and a political campaign website, as reported by startupcafe.ro and profit.ro.
- **Legislative history:** the Senate rejected L256/2026 in June 2026, and the Chamber, as decision-making chamber, adopted PL-x 455/2026 (per the cdep.ro legislative tracker). This affects nothing in the template.
- **EU Digital Omnibus (Commission proposal, November 2025):** the proposal to move cookie rules into GDPR art. 88a/88b, adding exemptions for aggregate audience measurement and security, is **not adopted**. Secondary sources report the Council's 21.10.2026 general approach dropped art. 88a/88b in favour of amending ePrivacy art. 5(3), and that the Parliament has no position yet. I did not verify this against Council or EP primary documents. Nothing in the template depends on it.

## Open points for legal review

1. **Computing the 120-day deadline:** 22.11.2026 + 120 calendar days = 22.03.2027. Confirm the computation method; the start date comes from the legislatie.just.ro consolidation.
2. **Art. 4(5^1)** ("acordul … poate fi dat și prin utilizarea setărilor aplicației de navigare") is still in force next to the new rules. Under the GDPR consent standard, browser defaults are generally not valid consent (CJEU C-673/17 Planet49; EDPB 05/2020). The template does not rely on browser settings as consent and mentions them only for deletion and blocking.
3. **No audience-measurement exemption in Romania.** Unlike France (CNIL), Romanian law has no consent exemption for analytics. The template treats all statistics cookies as consent-based. A legal reviewer could take a different view for strictly first-party, aggregated, non-shared measurement under art. 4(6)(b), but the narrow wording "strict necesare … solicitat în mod expres" makes that risky.
4. **How long consent lasts and when to ask again:** not set by Romanian law. CNIL practice (re-ask after refusal not sooner than about 6 months; cookie lifetime 13 months) was not re-verified this session and is not binding in Romania. That is why `consent.validity` is a placeholder.
5. **"Closing the banner is not consent"** (§4) is EDPB and CNIL doctrine. Legea 219/2026 does not address it. It is safe, but confirm the client's CMP actually behaves this way.
6. **The template describes a compliant banner** (Accept / Refuse on the same layer, Settings, nothing pre-ticked). The operator must make sure the live banner matches. Lexora's crawl findings (pre-consent cookies, missing reject button) should be checked against this text before publishing.
7. **Cookie walls and "pay or OK"** are not addressed, because the template states that refusing does not block access. If a client uses a consent-or-pay model, this needs legal review (CJEU C-252/21 Meta v Bundeskartellamt; EDPB Opinion 08/2024).
8. **ANSPDCP guidance on Legea 219/2026:** I found no ANSPDCP communiqué or guide on the new rules as of today. Check dataprotection.ro again before the 22.03.2027 deadline.
9. **Category filtering:** the template expects the generator to set `consent.has_preferences`, `consent.has_statistics` and `consent.has_marketing` from `cookies[]`. Cookie `.category` values must match exactly: `necesare`, `preferințe` (with diacritics), `statistici`, `marketing`.

## Reference drafts comparison

Two private lawyer-drafted cookie policies (October–November 2026) were compared with this template. Ours was already stronger on the Legea 219/2026 banner rules (first-layer refusal, no pre-ticked boxes, withdrawal as easy as consent, proof of consent) and on third-party/joint-controller wording, so it was kept. Adopted, generalised and made conditional:

- an explicit statement that closing the banner without a choice equals refusal and that only strictly necessary cookies are then set;
- a retention period for the proof-of-consent log (`consent.proof_retention`, default: the 3-year general limitation period) and the log content (random ID, choice, banner version, page);
- the reminder that choices are made separately per browser and per device, and that local storage persists until cleared;
- a table of tools that work without cookies or device storage (`cookieless_tools[]`), with the commitment to ask for consent if that changes;
- for platforms whose customers build or run their own sites on the service (`business.processor`): the policy does not cover customers' sites; each customer is responsible for its own cookies and consent;
- for listing platforms (`business.marketplace`): partners cannot set cookies through the site, and partner sites have their own policies.

Not adopted: site-specific cookie names, durations and a 365-day consent validity (ours keeps `consent.validity`, typically 6 months).

## Further open points for legal review (from the comparison)

10. **Retention of the consent log.** Legea 506/2004 art. 4 alin. (5^6) requires proof of consent but sets no period; 3 years (limitation period) or the 36 months seen in the reference drafts are both defensible. Confirm per client.
11. **"Cookieless" tools.** Anti-bot challenges and fingerprint-like hashing may still fall within art. 5(3) ePrivacy under EDPB Guidelines 2/2023 if they make the browser compute or send information for tracking. Only list tools in `cookieless_tools[]` after a technical check.
