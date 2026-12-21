# Sources: legal-notice (Informații despre companie)

Inventory: 003 (Legal Notice / Imprint), 004 (Company Identification Information), 005 (Contact Information). Last legal check: 2026-12-21.

## Sources

| URL | Retrieved | What was taken |
|---|---|---|
| https://legislatie.just.ro/Public/DetaliiDocument/37075 | 2026-12-21 | Legea 365/2002 (republished), consolidated at 08.10.2024. Art. 5 alin. (1) lit. a)-j) is the list of general information. Alin. (2): displayed "într-o formă clară, vizibil și permanent". Alin. (3), introduced by Legea 50/2024 from 18.04.2024: information must be kept up to date and usable by public authorities for receiving communications. |
| https://legeaz.net/legea-31-1990/art-74 | 2026-12-21 | Legea 31/1990 art. 74. Alin. (1): denumire, formă juridică, sediu social, nr. registrul comerțului, CUI. Alin. (3): capital social for an SRL; subscribed and paid-up capital for an SA or SCA. **Alin. (5): the same information must be published on the company's own website.** Secondary source; the wording matches the ONRC consolidated text. |
| https://legislatie.just.ro/Public/DetaliiDocument/158913 | 2026-12-21 | OUG 34/2014 art. 6 alin. (1) lit. b)-d): identity, registered office, telephone, e-mail and complaints address. Lit. c) (OUG 58/2022): other online means must preserve correspondence on a durable medium with date and time. |
| https://legislatie.just.ro/Public/DetaliiDocument/257649 | 2026-12-21 | Ordinul ANPC 449/2022 consolidated at 19.05.2026. Art. 2: SAL pictogram (250×50 px) on the homepage of sites selling or taking orders, linked to https://reclamatiisal.anpc.ro, downloadable from https://anpc.ro. |
| https://legislatie.just.ro/Public/DetaliiDocumentAfis/310590 | 2026-12-21 | Ordinul ANPC 270/2026 (M. Of. 420/19.05.2026). Issued "având în vedere Regulamentul (UE) 2024/3228". Replaces the pictogram annexes and drops the SOL pictogram and link. |
| https://www.anpc.ro/contact | 2026-12-21 | ANPC headquarters address (Bd. Aviatorilor nr. 72, sector 1, București) and Telefonul Consumatorului 021 9551. |
| https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf | 2026-12-21 | ANCOM is the Digital Services Coordinator under Legea 50/2024 art. 14. DSA obligations of intermediary services. SAL and ECC România roles. |
| https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf | 2026-12-21 | Layout reference for an "Informații privind ofertantul" block in Romanian (June 2026). |

## Mandatory elements checklist

| Element | Legal basis | In template |
|---|---|---|
| Name / legal name | Legea 365/2002 art. 5 alin. (1) lit. a); Legea 31/1990 art. 74 alin. (1), (5); OUG 34/2014 art. 6 alin. (1) lit. b) | Yes |
| Legal form | Legea 31/1990 art. 74 alin. (1) | Implicit in `company.legal_name` (e.g. "… SRL"). See open points |
| Registered office | Legea 365/2002 art. 5 lit. b); Legea 31/1990 art. 74; OUG 34/2014 art. 6 lit. c) | Yes |
| Telephone, e-mail, other direct contact details | Legea 365/2002 art. 5 lit. c); OUG 34/2014 art. 6 lit. c) | Yes |
| Complaints address, if different | OUG 34/2014 art. 6 alin. (1) lit. d) | Yes (`contact.address`, `contact.complaints_email`) |
| Trade register number | Legea 365/2002 art. 5 lit. d); Legea 31/1990 art. 74 alin. (1) | Yes |
| EUID | Recommended, not verified as mandatory. Secondary sources say a legal note treats references to the register number as including EUID. This was not checked against the official text | Conditional (`company.euid`) |
| Fiscal registration code (CUI) | Legea 365/2002 art. 5 lit. e); Legea 31/1990 art. 74 alin. (1) | Yes, plus the VAT code when `company.vat_payer` |
| Share capital | Legea 31/1990 art. 74 alin. (3), (5) | Yes. For an SA or SCA, both subscribed and paid-up capital (open point) |
| Authorising authority, if the activity needs authorisation | Legea 365/2002 art. 5 lit. f) | Conditional (`company.supervisory_authority`, new placeholder) |
| Regulated profession: title, issuing state, professional body, rules | Legea 365/2002 art. 5 lit. g) | Conditional (`company.regulated_profession`, new placeholder) |
| Prices with VAT inclusion/exemption; delivery costs | Legea 365/2002 art. 5 lit. h), i) | "Prețuri" section (conditional on selling) |
| Clear, visible, permanent display; kept up to date | Legea 365/2002 art. 5 alin. (2)-(3) | Generator/site responsibility (footer link on every page) |
| DSA single points of contact (authorities and recipients) | Reg. (UE) 2022/2065 art. 11, 12 | Conditional on `signals.ugc` |
| SAL information (ANPC) | OG 38/2015 art. 19; Ordinul ANPC 449/2022 art. 2 | Conditional on `business.b2c`. The **pictogram itself must be on the homepage**; this page is not enough |
| GDPR controller identity and DPO contact | GDPR art. 13 alin. (1) lit. a)-b) | Yes (privacy contact, DPO when `dpo.appointed`) |

## Recent legal changes (verified)

- **EU ODR (SOL) platform discontinued.** Regulation (EU) 2024/3228 repealed Regulation (EU) 524/2013 with effect from **20.07.2025**; complaint submission stopped on 20.03.2025 (EP Legislative Observatory summary: https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1800145). The art. 14 obligation to link to the ODR platform no longer exists. **Romania followed up with Ordinul ANPC 270/2026** (in force 19.05.2026), which removed SOL from the pictogram rules. Templates therefore contain **no SOL/ODR link**. Sites still showing the old SOL pictogram should remove it.
- **Legea 50/2024** (DSA implementation) added art. 5 alin. (3) to Legea 365/2002 (up-to-date contact details usable by authorities) and designated ANCOM as Digital Services Coordinator.

## Open points for legal review

- The EUR-Lex text of Reg. 2024/3228 could not be fetched directly (the site blocked automated access). Its content was confirmed through the EP OEIL summary and ANPC Order 270/2026, which cites the regulation.
- **Legal form and SA capital**: if the company is an SA or SCA, Legea 31/1990 art. 74 alin. (3) requires *both* subscribed and paid-up capital. `company.share_capital` is a single string, so the operator must enter both values for an SA. Branches must also state the registering trade-register office and the branch number (art. 74 alin. (4)). The template does not cover branches.
- Whether the DSA single point of contact applies when the only user-generated content is product reviews. A shop that hosts reviews is arguably a hosting service for that content. The template shows the section whenever `signals.ugc` is true.
- The ANPC address and phone number are hard-coded (they are public-authority data, not company data). Re-verify them periodically.
