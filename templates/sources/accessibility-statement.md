# Sources: accessibility-statement (Declarație de accesibilitate)

Inventory: 010 Accessibility Statement, 146 European Accessibility Act Compliance Statement, 147 Information on Accessibility of Services (Annex V EAA), 149 Accessibility Feedback and Complaint Procedure, 151 Disproportionate Burden Assessment, 152 Microenterprise Exemption Note. Researched 2026-12-21.

## Sources

| # | URL | Type | What I took from it |
|---|---|---|---|
| 1 | https://legislatie.just.ro/Public/DetaliiDocument/257778 | Official text of Legea 232/2022 (MO 743/25.07.2022; no amendments recorded as of 21.12.2026) | art. 2(3) (covered services: a) electronic communications, b) audiovisual access, c) consumer banking, d) e-books and dedicated software, e) e-commerce); art. 2(6) (exempt content: pre-recorded media and office files published before 28.06.2025, third-party content, archives); art. 3 pt. 12 (microenterprise: <10 employees and turnover **or** balance sheet ≤ €2M), pt. 22 (e-commerce service); **art. 4(5)** (microenterprises providing services are exempt); **art. 13** (service providers: prepare the Annex 5 information, explain how the service meets the requirements, make it public in written and oral form, accessible to persons with disabilities, keep it while the service is offered; keep up with changes); **art. 14** (fundamental alteration / disproportionate burden: own assessment under Annex 6, results kept 5 years (alin. 3), renewed when the service changes, at the authority's request and at least every 5 years (alin. 5), not available if accessibility funding was received (alin. 6), authority informed, except microenterprises (alin. 7)); art. 13(2) lit. e)–g) (inform the authority immediately of non-conformity, corrective action, cooperation); **art. 19** (authorities); art. 23 (monitoring complaints); **art. 26** (consumers and associations may go to court or to the competent authorities); **art. 27** (fines, e.g. 7.000–15.000 lei for art. 13(2) lit. a)–d)); art. 29 (transition: services may keep using products already in use until 28.06.2030). |
| 2 | https://legeaz.net/monitorul-oficial-743-2022/lege-232-2022 | Mirror of the MO text | Full text of Annex 1 (incl. pt. 4 lit. g, e-commerce: information on accessibility of products sold, accessible identification, authentication and payment), Annex 5 (information on services), Annex 6 (disproportionate burden criteria). |
| 3 | https://commission.europa.eu/accessibility-statement_ro | EC accessibility statement (RO) | Structure and RO phrasing: compliance status, test date and method, inaccessible content with alternatives, feedback with a response time, technical specifications. |
| 4 | https://www.deque.com/blog/en-301-549-v4-1-1-is-final-what-changed-what-it-means-and-what-you-should-do/ | Industry analysis | EN 301 549 v4.1.1 published 2.9.2026 with an EAA annex (ZB). Its citation in the OJ as a harmonised standard is **not confirmed**. |
| 5 | https://greculawyers.ro/accesibilitate-digitala-legea-232-2022/ | RO law firm commentary | Practical reading that ADR supervises e-commerce services and the microenterprise exemption. |
| 6 | https://accessible-eu-centre.ec.europa.eu/content-corner/digital-library/lege-nr-232-din-19-iulie-2022-privind-cerintele-de-accesibilitate-aplicabile-produselor-si_en | AccessibleEU library | Confirms Legea 232/2022 as Romania's EAA transposition. |

## Competent authorities (Legea 232/2022 art. 19), verified from the law text

| Service | Authority | Template branch (`accessibility.service_type`) |
|---|---|---|
| E-commerce services; e-books and dedicated software; websites and mobile apps of passenger transport services | **ADR** (Autoritatea pentru Digitalizarea României) | default / `transport` |
| Electronic communications services (incl. emergency communications) | **ANCOM** | `comunicatii_electronice` |
| Consumer banking services (and products a–d) | **ANPC** | `bancar` |
| Audiovisual media access services | **CNA** | `audiovizual` |
| Transport information, self-service terminals, e-ticketing | MTI / Ministerul Economiei | `transport` |

The brief asked "ANPC / ANCOM / ADR". The answer is that a typical Lexora client (online shop or SaaS with checkout) falls under **ADR**, not ANPC. ANPC covers only consumer banking among services.

## Mandatory-element checklist

| Element | Legal basis | Where in template |
|---|---|---|
| General description of the service in accessible formats | Legea 232/2022 Annex 5 lit. a) | §1 |
| Descriptions and explanations needed to understand how the service works | Annex 5 lit. b) | §2 |
| How the service meets the accessibility requirements of Annex 1 | Annex 5 lit. c); art. 13(2) | §3 |
| E-commerce specific requirements (information on accessibility of products sold, accessible identification, security, payment) | Annex 1 pt. 4 lit. g) | §3 (if e-commerce) |
| Information available in written and oral form, accessible to persons with disabilities | art. 13(2) | §7 (oral and alternative formats on request) |
| Keep information for as long as the service is offered; monitor changes | art. 13(2)–(3) | §3, §6 |
| Disproportionate burden: documented assessment, reassessed every 5 years | art. 14; Annex 6 | §5 (`accessibility.burden_exceptions`) |
| Exempt content (pre-2025 files, third-party content, archives) | art. 2(6) | §5 |
| Microenterprise exemption | art. 3 pt. 12, art. 4(5) | intro (if `accessibility.microenterprise`) |
| Complaint route and competent authority; right to go to court | art. 19, 23, 26 | §8 |
| Operational (not in the statement): inform the authority immediately of non-conformity and of any reliance on the disproportionate-burden exception | art. 13(2) lit. e), art. 14(7) | Lexora compliance report, not the public page |

## Recent legal changes

- **Legea 232/2022 applies since 28.06.2025.** No amendments are recorded on legislatie.just.ro as of 21.12.2026.
- **EN 301 549 v4.1.1** was published on 2.9.2026. OJ citation is unconfirmed, so the template default stays **v3.2.1 / WCAG 2.1 AA** (the version cited under the Web Accessibility Directive). Update `accessibility.standard` once v4.1.1 is cited.

## Uncertain points / needs legal review

1. **Transposition quirk in art. 4(5).** The Romanian text exempts microenterprises from the requirements in "alin. (3)". In the law that paragraph covers urban transport services, whereas in the Directive (art. 4(5)) it refers to the general services requirement. The intended meaning (all service microenterprises are exempt) is clear from the Directive. A lawyer should confirm that ADR reads it that way.
2. **Is a SaaS product itself in scope?** Legea 232/2022 covers "e-commerce services" (art. 3 pt. 22: services provided at a distance, via websites and mobile apps, by electronic means, at the request of a consumer, with a view to concluding a consumer contract). A B2B-only SaaS is likely out of scope. A B2C SaaS is in scope at least for its sign-up and checkout journey. Whether the core application features are covered is debated. Set `accessibility.in_scope` per client after review.
3. **Microenterprise test.** The template takes the user's word (`accessibility.microenterprise`). The thresholds (fewer than 10 employees; turnover or balance sheet ≤ €2M) must be checked against the latest annual accounts.
4. **Oral form of the information** (art. 13(2)): the template offers it on request by phone or email. Whether a "request" model is enough, rather than e.g. an audio version, is not settled.
5. **Response time.** The law sets no deadline for answering accessibility feedback. The default of 15 working days follows the EC statement and common practice (the Web Accessibility Directive, which does not apply to private companies, uses "reasonable" time).

## Placeholders used

`company.legal_name`, `company.address`, `site.*`, `contact.email`, `contact.phone`, `contact.address`, `contact.complaints_email`, `business.sells_goods`, `business.sells_digital`, `business.subscriptions`, `service.name`, `service.description`, `doc.*`; new: `accessibility.in_scope`, `accessibility.microenterprise`, `accessibility.review_date`, `accessibility.has_mobile_app`, `accessibility.main_functions`, `accessibility.help_url`, `accessibility.standard`, `accessibility.features[]`, `accessibility.technologies`, `accessibility.status`, `accessibility.known_issues[]` (`.issue`, `.workaround`, `.fix_date`), `accessibility.burden_exceptions[]` (`.element`, `.justification`, `.assessment_date`), `accessibility.assessment_date`, `accessibility.assessment_method`, `accessibility.contact_email`, `accessibility.response_days`, `accessibility.service_type`.
