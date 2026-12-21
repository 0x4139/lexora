# Template conventions

Every bundled template is a Romanian Markdown file with Jinja2 placeholders, rendered by the Lexora generator from `legal/profile.yaml` + scan signals. A value the generator cannot resolve is rendered as a visible `[DE COMPLETAT: <descriere>]` marker — templates never hard-code example company data.

## File layout

```
templates/
  ro/<doc-slug>.md          # the template (Romanian)
  sources/<doc-slug>.md     # research notes: sources, mandatory-element checklist, legal basis
```

## Front matter (required in every `ro/*.md`)

```yaml
---
slug: privacy-policy
title: Politica de confidențialitate
inventory_ids: ["014", "022", "047"]      # entries in docs/inventory.md this document covers
document_type: public                       # public | internal
legal_basis: ["GDPR art. 13", "GDPR art. 14", "Legea 190/2018"]
sources:
  - url: https://...
    retrieved: 2026-12-21
    used_for: structura și formularea secțiunii X
last_legal_check: 2026-12-21
---
```

## Language rules

- Romanian with correct diacritics, **comma-below** forms: ș ț Ș Ț (never cedilla ş ţ).
- Formal register, second-person plural for addressing users ("dumneavoastră"), defined terms capitalised and defined once ("Vânzătorul", "Utilizatorul", "Site-ul").
- Cite legislation by its Romanian name and number, e.g. "Ordonanța de urgență a Guvernului nr. 34/2014", "Regulamentul (UE) 2016/679 (GDPR)".

## Placeholder vocabulary

Use only these names; if a template needs a field that is not here, add it to this list in the same change, and to `catalog/fields.yaml` (question, type, default — the intake interview asks from it; `tests/test_intake.py` fails on a placeholder without an entry).

| Placeholder | Meaning |
|---|---|
| `company.legal_name` | Denumirea legală (ANAF) |
| `company.cui` | Cod unic de înregistrare |
| `company.reg_com` | Nr. Registrul Comerțului (J…) |
| `company.euid` | EUID, if known |
| `company.address` | Sediul social |
| `company.share_capital` | Capital social |
| `company.vat_payer` | bool — plătitor de TVA |
| `company.caen` | Cod CAEN principal |
| `contact.email` / `contact.phone` / `contact.address` | Contact public |
| `contact.privacy_email` | Email for data-protection requests |
| `contact.complaints_email` | Email for complaints / returns |
| `dpo.appointed` (bool), `dpo.name`, `dpo.email` | Responsabil cu protecția datelor |
| `site.url`, `site.name` | Website |
| `business.b2c`, `business.b2b` | bool — sells to consumers / businesses |
| `business.sells_goods`, `business.sells_digital`, `business.saas`, `business.subscriptions`, `business.marketplace` | bool — business model |
| `business.ai_features` | bool — AI features exposed to users |
| `delivery.zones`, `delivery.carriers`, `delivery.times`, `delivery.costs` | Shipping |
| `returns.period_days` (≥14), `returns.cost_borne_by` (`consumer` / `seller`), `returns.address`, `returns.refund_method` | Returns / withdrawal |
| `payments.methods` | list of payment methods |
| `processors[]` → `.name`, `.purpose`, `.country`, `.transfer_mechanism` | Persoane împuternicite / destinatari |
| `cookies[]` → `.name`, `.provider`, `.purpose`, `.category` (`necesare`/`preferințe`/`statistici`/`marketing`), `.duration` | Cookie inventory |
| `retention[]` → `.data_category`, `.period`, `.basis` | Retention schedule |
| `purposes[]` → `.purpose`, `.legal_basis`, `.data_categories` | Processing purposes |
| `signals.<category>` | bool — category detected by scan (e.g. `signals.newsletter`, `signals.analytics`, `signals.advertising`, `signals.accounts`, `signals.contact_form`, `signals.ugc`) |
| `doc.effective_date`, `doc.version` | Document metadata |
| `purposes[]` → `.legitimate_interest` | Interesul legitim urmărit, when `.legal_basis` is GDPR art. 6(1)(f) (GDPR art. 13(1)(d)) |
| `indirect_sources[]` → `.data_categories`, `.source` | Data not obtained from the data subject, and its source (GDPR art. 14) |
| `transfers.outside_eea` | bool — at least one recipient processes personal data outside the EEA |
| `automated_decisions.exists` (bool), `automated_decisions.description` | Solely automated decisions with legal or similarly significant effects (GDPR art. 22): logic, significance, consequences |
| `ai.trains_on_user_data` | bool — user inputs to AI features are used to train or improve models |
| `business.children_users` | bool — service directed at, or knowingly used by, children under 16 |
| `business.processes_cnp` | bool — the CNP (personal numeric code) is processed (Legea 190/2018 art. 4) |
| `consent.manager`, `consent.withdraw_method`, `consent.validity` | Cookie consent: CMP name; how users reopen cookie settings, as a Romanian phrase (e.g. „linkul «Setări cookie-uri» din subsolul paginii”); how long a choice is kept before asking again (e.g. „6 luni”) |
| `consent.has_preferences`, `consent.has_statistics`, `consent.has_marketing` | bool — derived by `scripts/intake.py`: `cookies[]` has at least one cookie of category `preferințe` / `statistici` / `marketing` |
| `newsletter.provider`, `newsletter.content`, `newsletter.frequency`, `newsletter.proof_retention` | E-mail service provider name; topics as a noun phrase (e.g. „noutăți, oferte și promoții privind produsele noastre”); frequency (e.g. „un mesaj pe săptămână”); how long proof of consent is kept after unsubscribing (e.g. „3 ani”) |
| `newsletter.double_opt_in`, `newsletter.tracking`, `newsletter.soft_opt_in`, `newsletter.sms` | bool — double opt-in; open/click tracking pixels; customers' e-mail addresses used under Legea 506/2004 art. 12(2); SMS marketing |
| `links.privacy_policy`, `links.cookie_policy`, `links.newsletter_notice` | Published URLs of the generated documents, used for cross-links |
| `returns.withdrawal_url` | URL of the online withdrawal function „Retrageți-vă din contract aici” (OUG 34/2014 art. 11^1, mandatory from 19.06.2026 for distance contracts concluded online) |
| `returns.seller_collects` | bool — the seller collects returned goods itself (OUG 34/2014 Anexa A pct. 4-5 a)); refund cannot then be withheld until goods are received |
| `returns.bulky_cost_estimate` | Estimated maximum direct return cost, in lei, for goods that by their nature cannot normally be returned by post (OUG 34/2014 art. 6 alin. (1) lit. i), Anexa A pct. 5 b)); empty if not applicable |
| `company.supervisory_authority` | Name, address and website of the authority that licensed the activity, only if the activity is subject to authorisation (Legea 365/2002 art. 5 lit. f)); empty otherwise |
| `company.regulated_profession` | Regulated profession only: professional title and issuing state, professional body, applicable professional rules and where to access them (Legea 365/2002 art. 5 lit. g)); empty otherwise |
| `business.codes_of_conduct` | list of codes of conduct the trader subscribes to, each with where it can be consulted (OUG 34/2014 art. 6 alin. (1) lit. n); Legea 365/2002 art. 8 alin. (1) lit. e)); empty if none |
| `signals.reviews` | bool — customer reviews are displayed (triggers the Legea 363/2007 art. 7 alin. (6) review-verification disclosure) |
| `delivery.eco_options` | Eco-friendly delivery options offered, if any (OUG 34/2014 art. 6 alin. (1) lit. g), applicable from 27.09.2026); empty if none |
| `business.sells_used_goods` | bool — sells second-hand goods; the legal-guarantee period may then be cut by agreement, but not below 1 year (OUG 140/2021 art. 9 alin. (5)) |
| `warranty.commercial` (bool), `warranty.commercial_duration`, `warranty.commercial_conditions` | The seller offers its own commercial guarantee; its duration (e.g. „3 ani de la livrare”); a short Romanian summary of its scope and conditions (OUG 140/2021 art. 15) |
| `complaints.response_days` | Number of calendar days within which the trader answers complaints (business commitment, no general statutory term); templates use `default(30)` |
| `adr.sector_entity_name`, `adr.sector_entity_url` | Sector-specific SAL entity, if the trader's sector has one (e.g. CSALB for banking); empty means ANPC – Direcția SAL is the competent entity (OG 38/2015 art. 25; Ordinul ANPC 449/2022 art. 3) |
| `company.representative` | Numele și funcția reprezentantului legal / semnatarului (ROPA, proceduri interne, DPA) |
| `purposes[]` → `.data_subjects` | Categoriile de persoane vizate pentru fiecare scop (art. 30 alin. (1) lit. (c) RGPD) |
| `security.measures` | list — măsuri tehnice și organizatorice de securitate (art. 30 alin. (1) lit. (g), art. 32 RGPD; DPA anexa III) |
| `security.incident_contact` | Nume/funcție și contact al coordonatorului incidentelor de securitate |
| `business.processor` | bool — Societatea prelucrează date în numele clienților (persoană împuternicită, art. 28 RGPD); activează evidența art. 30 alin. (2) și rolul de împuternicit în DPA |
| `controllers[]` → `.name`, `.contact`, `.activities` | Operatorii în numele cărora Societatea acționează ca persoană împuternicită (art. 30 alin. (2)) |
| `processors[]` → `.address`, `.contact` | Câmpuri suplimentare: adresa și persoana de contact a împuternicitului/subcontractantului (DPA anexa IV) |
| `counterparty.legal_name`, `counterparty.cui`, `counterparty.address`, `counterparty.contact_person`, `counterparty.email`, `counterparty.security_measures`, `counterparty.subprocessors` | Cealaltă parte a unui DPA (clientul-operator sau furnizorul-împuternicit) |
| `dpa.main_contract`, `dpa.data_subjects`, `dpa.data_categories`, `dpa.sensitive_data`, `dpa.nature`, `dpa.purpose`, `dpa.duration`, `dpa.subprocessor_authorisation` (`specifică`/`generală`), `dpa.subprocessor_notice_period` (text, ex. „30 de zile”), `dpa.breach_notice_period` (text, ex. „48 de ore”) | Descrierea prelucrării și opțiunile DPA (anexa II, clauza 7.7, anexa III) |
| `links.terms`, `links.subscription_terms`, `links.acceptable_use`, `links.ai_transparency`, `links.vulnerability_disclosure`, `links.dpa` | Published URLs of the generated documents, used for cross-links (`links.vulnerability_disclosure` is also the security.txt `Policy` field) |
| `contact.abuse_email` | Address for abuse and illegal-content notices (DSA art. 12, 16); templates fall back to `contact.email` |
| `service.name`, `service.description` | Commercial name of the online service / app (templates fall back to `site.name`) and a one-sentence Romanian description of what it does |
| `service.min_age` | Minimum age to create an account (e.g. 16 or 18) |
| `service.hosting_location` | Where customer data is hosted, as a Romanian phrase (e.g. „Uniunea Europeană (Frankfurt, Germania)”) |
| `service.export_formats`, `service.exportable_data`, `service.export_exclusions` | Data Act art. 25: export formats (e.g. „CSV, JSON”); exhaustive description of exportable data and of data excluded from export (e.g. internal logs) |
| `service.data_extraction_days` (≥30), `service.data_deletion_days` | Data Act art. 25: days the customer keeps access to extract data after termination; days after which data is fully erased |
| `service.availability_target`, `service.status_page_url`, `service.maintenance_window` | Availability commitment (e.g. „99,5%”), status page URL, usual maintenance window (e.g. „între orele 00:00 și 06:00, ora României”) |
| `service.support_channels`, `service.support_hours` | Support channels and hours as Romanian phrases |
| `service.beta_features` | bool — beta / preview features offered (Data Act art. 31 switching exception) |
| `service.liability_cap_months` | B2B only: liability cap expressed as N months of fees paid (Codul civil art. 1203 annex) |
| `service.free_plan` | bool — a free plan exists |
| `service.digital_content_examples` | Digital content sold separately from the subscription (credits, downloadable templates), triggers OUG 34/2014 art. 16 lit. m) wording |
| `service.report_url`, `service.automated_moderation` (bool) | Notice-and-action form URL (DSA art. 16); automated tools used in moderation (DSA art. 14) |
| `service.usage_limits[]` → `.resource`, `.limit` | Fair-use limits per plan resource (e.g. „apeluri API” / „10.000 pe lună”) |
| `subscription.plans[]` → `.name`, `.price`, `.billing_period`, `.description` | Plans; `.price` as displayed incl. currency (B2C: with VAT), `.billing_period` e.g. „lunar” / „anual” |
| `subscription.pricing_url` | URL of the pricing page |
| `subscription.trial_days`, `subscription.trial_reminder_days` | Free-trial length (empty = no trial); days before conversion the reminder is sent (default 3) |
| `subscription.annual_plans` (bool), `subscription.renewal_reminder_days` | Annual billing exists; reminder sent N days before annual renewal (default 30) |
| `subscription.price_change_notice_days` | Notice before a price change takes effect (default 30; Legea 193/2000 Anexa lit. a), p)) |
| `subscription.cancellation_path` | Where to cancel, as a Romanian phrase (e.g. „Cont › Facturare › Anulează abonamentul”) |
| `subscription.payment_grace_days` | Days after a failed payment before access is suspended |
| `subscription.prorated_refunds` | bool — unused prepaid periods are refunded pro rata on cancellation |
| `accessibility.in_scope`, `accessibility.microenterprise` | bool — service covered by Legea 232/2022 (e-commerce, banking, e-books, electronic communications, audiovisual, transport); provider is a microenterprise providing services (<10 employees and turnover or balance sheet ≤ €2M; art. 3 pct. 12, art. 4 alin. (5)) |
| `accessibility.service_type` | Selects the competent authority (Legea 232/2022 art. 19): empty / `comert_electronic` → ADR, `comunicatii_electronice` → ANCOM, `bancar` → ANPC, `audiovizual` → CNA, `transport` → ADR/MTI |
| `accessibility.status` | „conform” / „parțial conform” / „neconform” |
| `accessibility.standard` | Standard tested against (default „EN 301 549 v3.2.1 / WCAG 2.1 nivelul AA”) |
| `accessibility.review_date`, `accessibility.assessment_date`, `accessibility.assessment_method` | Last review of the statement; date and method of the latest assessment (e.g. „autoevaluare”, „audit extern realizat de …”) |
| `accessibility.has_mobile_app` (bool), `accessibility.main_functions`, `accessibility.help_url` | Mobile app exists; main functions of the service as a Romanian phrase; help/FAQ URL |
| `accessibility.features[]`, `accessibility.technologies` | list — accessibility features offered; technologies relied on (e.g. „HTML, WAI-ARIA, CSS, JavaScript”) |
| `accessibility.known_issues[]` → `.issue`, `.workaround`, `.fix_date` | Known non-conformities, the accessible alternative, planned fix date |
| `accessibility.burden_exceptions[]` → `.element`, `.justification`, `.assessment_date` | Elements relying on the disproportionate-burden exception (Legea 232/2022 art. 14, Anexa 6) |
| `accessibility.contact_email`, `accessibility.response_days` | Accessibility feedback address (falls back to `contact.email`); response time in working days (default 15) |
| `ai_systems[]` → `.name`, `.purpose`, `.model_provider`, `.role` | AI features: name, what it does, model / technology provider, our role under AI Act art. 3 (`furnizor` / `implementator`) |
| `ai.chatbot` (bool), `ai.chatbot_topics`, `ai.human_response_time` | AI chatbot / assistant exposed to users (AI Act art. 50(1)); topics it covers; time to answer after human handoff |
| `ai.generative` (bool), `ai.content_types`, `ai.marking_method` | Users can generate synthetic content (art. 50(2)); content types; marking technique (e.g. „metadate C2PA și filigrane digitale”) |
| `ai.deepfakes`, `ai.public_interest_text` | bool — the business itself publishes deepfakes / AI-generated public-interest text without editorial review (art. 50(4)) |
| `ai.emotion_or_biometric` (bool), `ai.emotion_or_biometric_description` | Emotion recognition or biometric categorisation is used (art. 50(3)), and a description |
| `ai.human_oversight` | Romanian sentence describing human oversight of AI outputs (has a default) |
| `ai.personal_data` (bool), `ai.transfers_outside_eea` (bool), `ai.retention`, `ai.training_basis` | AI features process personal data; the AI provider processes it outside the EEA; retention of inputs/outputs; legal basis when `ai.trains_on_user_data` is true |
| `security.scope[]`, `security.out_of_scope[]` | list — systems covered / excluded by the vulnerability disclosure policy |
| `security.contact_email`, `security.contact_url`, `security.encryption_url` | Vulnerability report address (falls back to `contact.email`), report form URL, OpenPGP public key URL |
| `security.ack_days`, `security.triage_days`, `security.disclosure_days` | Working days to acknowledge (default 3) and triage (default 10); coordinated-disclosure window in days (default 90) |
| `security.acknowledgments_url`, `security.bug_bounty_url`, `security.hiring_url`, `security.csaf_url` | Hall of fame, bug bounty programme, security jobs, CSAF provider metadata (RFC 9116 / IANA fields) |
| `security.nis2_entity` | bool — essential or important entity under OUG 155/2024 (art. 36 alin. (4), (7)) |
| `security.report_retention` | How long vulnerability reports are kept (default „3 ani de la închiderea cazului”) |
| `security.expires`, `security.preferred_languages`, `security.canonical_url` | security.txt: RFC 3339 expiry (< 1 year ahead, required), languages (default „ro, en”), canonical URL (default `site.url` + `/.well-known/security.txt`) |

## Syntax

- Values: `{{ company.legal_name }}`
- Conditional sections: `{% if business.b2c %} … {% endif %}`
- Lists: `{% for p in processors %}| {{ p.name }} | {{ p.purpose }} | {{ p.country }} |{% endfor %}`
- Keep logic shallow: conditionals and loops only, no macros or filters beyond `default`.
