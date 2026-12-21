# Sources and legal checklist: privacy-policy

Template: `templates/ro/privacy-policy.md`. Inventory entries covered: 014 Privacy Policy, 015 Contact forms, 016 Registration, 020 Customers, 022 Website visitors, 025 AI processing, 027 Data from third parties, 046 DPO contact, 047 Data subject rights, 058 Analytics notice, 122 Profiling / automated decision-making. Everything was retrieved on 2026-12-21.

## Sources

| # | URL | Type | What was taken |
|---|---|---|---|
| 1 | https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32016R0679 (Romanian GDPR text, read from a local copy of the official RO HTML) | Official EU text | The exact Romanian wording of art. 7, 8, 13, 14 and 22: "identitatea și datele de contact ale operatorului", "existența dreptului de a solicita … accesul …, rectificarea sau ștergerea … restricționarea prelucrării … dreptul de a se opune … portabilitatea datelor", "dreptul de a depune o plângere în fața unei autorități de supraveghere", "proces decizional automatizat incluzând crearea de profiluri". The rights headings in §12 follow the GDPR's official RO titles. |
| 2 | https://legislatie.just.ro/Public/DetaliiDocument/203151 | Official RO text (Legea 190/2018, consolidated 01.12.2019) | Art. 3: genetic, biometric and health data may be used for automated decisions or profiling only with explicit consent or an express legal provision. Art. 4(2): four safeguards for processing the CNP on legitimate interest (TOMs, a DPO, retention limits, training). Art. 5 (employee monitoring) is out of scope for a public website notice. |
| 3 | https://legislatie.just.ro/Public/DetaliiDocument/56973 | Official RO text (Legea 506/2004, consolidated 22.11.2026) | Art. 4(5)–(6) (cookie consent, cross-referenced from the analytics and advertising sections) and art. 12 (newsletter section). |
| 4 | https://www.dataprotection.ro/?page=contact&lang=ro and https://www.dataprotection.ro/?page=Plangeri_pagina_principala | ANSPDCP (official) | Contact details checked on the live page: B-dul G-ral. Gheorghe Magheru 28-30, sector 1, cod poștal 010336, București; tel. +40.318.059.211 / +40.318.059.212; fax +40.318.059.602; anspdcp@dataprotection.ro. ANSPDCP decides on complaint admissibility within 45 days (art. 21 of Legea 102/2005, republished). ANSPDCP also expects the data subject to have contacted the controller first, which is where the "contact us first" wording in §13 comes from. |
| 5 | https://www.certsign.ro/ro/document/politica-de-confidentialitate/ (PDF, version May 2025) | Live policy of an established RO company (qualified trust service provider) | The Romanian phrasing of the rights list, the transfer section ("clauze contractuale standard … decizii … privind caracterul adecvat … informații … pot fi furnizate la cerere"), the retention criteria (prescription period, financial and fiscal archiving), and art. 19 notification of recipients. |
| 6 | https://www.sumup.com/ro-ro/confidentialitate/ (updated 27.03.2025) | Live policy (EU fintech, RO version) | The "scop → temei juridic → interes legitim" structure, the wording that says which data are mandatory and what happens if they are not provided, the opt-out from marketing, and the line between marketing and service communications. |
| 7 | https://www.edpb.europa.eu/system/files/2025-02/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_ro.pdf | EDPB Guidelines 2/2023 v2.0 (adopted 7.10.2024), RO | The terms "pixel de urmărire", "linkuri de urmărire" and "identificatori online" in the analytics and advertising sections. |
| 8 | https://www.edpb.europa.eu/system/files/documents/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf | EDPB Cookie Banner Taskforce report (18.01.2023) | Para. 24: legitimate interest cannot be the basis for placing or reading cookies, and if art. 5(3) is breached the subsequent processing cannot comply with the GDPR. The analytics and advertising sections therefore say consent. |
| 9 | Secondary: https://www.wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law-blog/20251201-european-court-of-justice-to-review-challenge-to-eu-us-data-privacy-framework, https://iapp.org/news/a/european-general-court-dismisses-latombe-challenge-upholds-eu-us-data-privacy-framework | Law-firm / IAPP commentary | The EU-US DPF is still valid. The General Court dismissed T-553/23 Latombe on 3.09.2025, and the appeal C-703/25 P is pending, so the template names the DPF only "pentru destinatarii certificați". |

## Mandatory-element checklist

| Element | Legal basis | Where in the template |
|---|---|---|
| Identity and contact details of the controller | GDPR art. 13(1)(a), 14(1)(a) | §1 |
| DPO contact details, where applicable | GDPR art. 13(1)(b), 14(1)(b), 37(7) | §1 (`dpo.*`), §12 |
| Purposes and legal basis | GDPR art. 13(1)(c), 14(1)(c) | §4 table (`purposes[]`) and the §5 activity sections |
| Legitimate interests pursued | GDPR art. 13(1)(d), 14(2)(b) | §4 (`purposes[].legitimate_interest`) and the §5 activity sections |
| Categories of data (required when data are collected indirectly) | GDPR art. 14(1)(d) | §4, §5, "Date pe care nu le-am obținut direct" |
| Recipients or categories of recipients | GDPR art. 13(1)(e), 14(1)(e) | §8 (categories plus the `processors[]` table) |
| Third-country transfers, adequacy or safeguards, and how to obtain a copy | GDPR art. 13(1)(f), 14(1)(f), 44–49 | §9 (`transfers.outside_eea`) and the "Garanții" column in §8 |
| Retention period or the criteria for it | GDPR art. 13(2)(a), 14(2)(a) | §10 (`retention[]` plus criteria) |
| Rights: access, rectification, erasure, restriction, objection, portability | GDPR art. 13(2)(b), 14(2)(c), 15–21 | §12 |
| Right to withdraw consent | GDPR art. 7(3), 13(2)(c), 14(2)(d) | §12, plus the per-activity sections |
| Right to lodge a complaint with a supervisory authority | GDPR art. 13(2)(d), 14(2)(e), 77 | §13 (ANSPDCP details) |
| Whether providing data is statutory or contractual, and the consequences of not providing it | GDPR art. 13(2)(e) | §6, plus the contact, orders and newsletter sections |
| Automated decision-making and profiling: logic, significance, consequences | GDPR art. 13(2)(f), 14(2)(g), 22 | §7 (`automated_decisions.*`) |
| Source of the data | GDPR art. 14(2)(f) | "Date pe care nu le-am obținut direct" (`indirect_sources[]`) |
| When indirect-collection information is given (1 month / first contact) | GDPR art. 14(3) | same section |
| Information before any further processing for a new purpose | GDPR art. 13(3), 14(4) | §15 |
| Right to object, shown clearly and separately | GDPR art. 21(4) | §12 blockquote |
| Concise, transparent, plain language; response within 1 month + 2; free; identity checks | GDPR art. 12(1), (3), (5), (6) | §12 "Cum vă exercitați drepturile" |
| Notifying recipients of rectification or erasure | GDPR art. 19 | §12 |
| Essence of the joint-controller arrangement (ad pixels) | GDPR art. 26(2); CJEU C-40/17 Fashion ID | "Publicitate personalizată și remarketing" |
| Children: parental consent below 16 (Romania has not used the art. 8 derogation) | GDPR art. 8 | §14 (`business.children_users`) |
| Safeguards for CNP processing on legitimate interest | Legea 190/2018 art. 4(2) | "Prelucrarea codului numeric personal" (`business.processes_cnp`) |
| Health, genetic or biometric data in automated decisions | Legea 190/2018 art. 3(1) | §7 |
| Cookie and analytics consent before setting | Legea 506/2004 art. 4(5) | analytics and advertising sections, which link to the cookie policy |
| Marketing e-mail consent and the soft opt-in | Legea 506/2004 art. 12 | newsletter section (full detail in `newsletter-notice`) |
| Disclosing interaction with an AI system | Regulamentul (UE) 2024/1689 art. 50(1) | AI section (`business.ai_features` / `signals.ai`) |

## Recent changes verified (as of 2026-12-21)

- **Legea nr. 219/2026** (MO nr. 964 of 19.11.2026) amended Legea 506/2004 art. 4(5)(b) and added art. 4(5^2)–(5^6). The consolidated version is dated 22.11.2026 on legislatie.just.ro. It is relevant here only because the analytics and advertising sections cross-refer to it; the detail is in `sources/cookie-policy.md`.
- **CJEU C-654/23 Inteligo Media (13.11.2025)** concerns marketing e-mail and the soft opt-in. A Romanian reference: ANSPDCP v avocatnet.ro. See `sources/newsletter-notice.md`.
- **EU-US DPF** is still valid. The General Court dismissed the Latombe challenge on 3.09.2025, and the appeal C-703/25 P is pending before the Court of Justice. If the Court of Justice annuls the DPF, §9 and every `processors[].transfer_mechanism = DPF` must be revisited.

## Open points for legal review

1. **"Majoratul digital" bill** (Senate adoption reported October 2025; the CES opinion of 25.02.2026 analyses a proposal). I could not verify whether it passed the Chamber of Deputies or was published in the Monitorul Oficial. The template uses the GDPR art. 8 default of 16 years, and that age is the same in the bill. If the law is in force, §14 may need a verifiable-parental-consent mechanism and a ban on profiling-based ads to minors.
2. **AI Act art. 50 timing.** Art. 50 obligations apply from 2.08.2026 under Regulation 2024/1689. I did not verify whether the Digital Omnibus on AI deferred or changed any art. 50 obligation. The AI section only discloses that the user is interacting with AI, which the GDPR's fairness principle supports anyway.
3. **Retention periods** are not hard-coded; they come from `retention[]`. The general 3-year prescription period (Codul civil art. 2517) is cited as a criterion. Accounting retention under Legea 82/1991 art. 25 (registers and supporting documents, 5 or 10 years depending on the document) must be confirmed per client.
4. **CNP on invoices / RO e-Factura B2C.** My understanding, which I did not re-check in this session, is that B2C invoices have been reported in RO e-Factura since 2025 and that the CNP is optional (it can be replaced by a conventional code). Whether a given shop actually collects the CNP decides `business.processes_cnp`. If it does, on legitimate interest, Legea 190/2018 art. 4(2)(b) **requires a DPO**, and `dpo.appointed` should then be true. The generator or assessment should flag this combination.
5. **`purposes[]` and the narrative must agree.** The activity sections state the usual legal basis for each activity. Whoever fills `purposes[]` must keep the two consistent, or edit the narrative.
6. **Joint controllership with ad platforms.** The template says "putem avea calitatea de operatori asociați". Meta and Google publish controller addenda; the real role depends on the platform terms the client accepted.
7. **Judicial remedy.** The template says only "instanța judecătorească competentă" (GDPR art. 79). Romanian law does not set out a dedicated venue in Legea 190/2018. Confirm the venue for the action against the controller and for the action against ANSPDCP (contencios administrativ, art. 78).
8. **DPO statement.** When `dpo.appointed` is false, the template states only that no DPO is appointed. It does not justify that choice: whether art. 37 GDPR or Legea 190/2018 art. 4 requires one must be assessed separately.

## Additions from the reference-draft comparison (2026-12-21)

New checklist rows:

| Element | Legal basis | Where in the template |
|---|---|---|
| Data processed as processor on behalf of customers: who the controller is, where to send requests | GDPR art. 28; art. 12(1) (transparency) | §2 „Datele pe care le prelucrăm în numele clienților noștri” (`business.processor`), §12 |
| Lead forwarding to listed businesses; their role as independent controllers | GDPR art. 13(1)(e), 4 pct. 7 | „Cererile de ofertă transmise Partenerilor” (`marketplace.lead_requests`), §8 |
| Partner representatives and team members published in profiles | GDPR art. 6(1)(b)/(f), 14 | „Partenerii și persoanele care acționează în numele acestora” (`business.marketplace`) |
| Profiles built from public sources; art. 14 information within one month; objection | GDPR art. 6(1)(f), 14(3), 21 | „Profilurile de firmă create din surse publice” (`marketplace.unclaimed_profiles`) |
| B2B prospecting from public sources; no electronic marketing without prior consent | GDPR art. 6(1)(f), 14, 21; Legea 506/2004 art. 12 alin. (1) | „Firmele cărora le adresăm oferte” (`business.b2b_prospecting`) |
| DSA notices and moderation data | DSA art. 16, 17, 20; GDPR art. 6(1)(c) | „Sesizările privind conținutul ilegal și moderarea” (`signals.ugc` / `signals.reviews`) |
| Proof of acceptance of contractual documents | GDPR art. 6(1)(f) | „Contul de utilizator” |
| Transactional (service) messages are not marketing | Legea 506/2004 art. 12; Legea 365/2002 art. 6 | „Contul de utilizator” |
| Security and audit logs | GDPR art. 6(1)(f), 32 | „Securitatea, jurnalele și prevenirea abuzurilor” |
| Tools that do not store or read information on the device | Legea 506/2004 art. 4 alin. (5)-(6) (scope) | „Vizitarea Site-ului” (`cookieless_tools[]`) |
| Backup retention after deletion | GDPR art. 5(1)(e), 13(2)(a) | §10 (`security.backup_retention`) |
| Ranking is not an art. 22 decision; human review of automated moderation | GDPR art. 22; DSA art. 20(6) | §7 (`business.marketplace`, `service.automated_moderation`) |

## Reference drafts comparison

Two private lawyer-drafted privacy policies (October–November 2026) were compared with this template: one for a SaaS website builder acting both as controller and as processor for its customers, one for a multi-site directory with business partners, quote requests and reviews. Our template was already more complete on the core GDPR art. 13/14 list (DPO, joint controllership for ad pixels, CNP safeguards, children, AI, ANSPDCP contact details, art. 19 notifications), so the drafts were merged in, not substituted. Adopted, generalised and made conditional:

- the controller/processor split and the "send your request to the customer, we may forward it and assist" rule (`business.processor`);
- the per-audience approach (visitors, account holders, partner representatives, people in public-source profiles, prospects) as extra bullets in §2 and dedicated subsections;
- quote requests forwarded to partners as independent controllers, with the partner's contractual purpose limitation;
- profiles created from public sources and B2B prospecting, both with a documented legitimate-interest balancing sentence, art. 14(3) timing and a suppression list after objection;
- social login data, invited team members, proof of acceptance of the T&C, transactional messages that cannot be unsubscribed from while the account exists;
- security/audit logs that record field names rather than values, CAPTCHA-type anti-bot checks, cookieless first-party statistics (as `cookieless_tools[]`), backup retention, reviews kept anonymised after account deletion, e-invoicing through RO e-Factura, rectification from account settings, the "ranking is not an automated decision" statement.

Not adopted: site-specific vendors, retention figures, AI summarisation of prospects' social-media profiles (too specific; covered generically by `processors[]` and `ai_*` fields), and multi-site annexes.

## Further open points for legal review (from the comparison)

9. **Cookieless statistics on legitimate interest.** A first-party counter that hashes IP and user agent into a daily identifier stores nothing on the device, but EDPB Guidelines 2/2023 read art. 5(3) ePrivacy broadly (e.g. information the browser is instructed to send). The template only describes such tools when listed in `cookieless_tools[]` and lets the profile state the legal basis; confirm per tool.
10. **Public-source profiles and prospecting.** The legitimate-interest assessments in these sections are generic; an actual LIA (inventory 041) should exist for each client using them.
11. **Prospecting by phone.** The template forbids electronic marketing without consent but allows a first phone contact on legitimate interest; check the client against any opt-out register and Legea 506/2004 art. 12 as amended.
