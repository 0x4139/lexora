# Sources: ai-transparency (Notă de transparență privind utilizarea inteligenței artificiale)

Inventory: 153 AI Transparency Notice, 155 Chatbot Disclosure, 156 AI-Generated Content Labelling Policy, 157 Deepfake Disclosure, 158 Emotion Recognition / Biometric Categorisation Notice, 160 Automated Decision-Making Notice (GDPR art. 22). Researched 2026-12-21.

## Sources

| # | URL | Type | What I took from it |
|---|---|---|---|
| 1 | http://publications.europa.eu/resource/celex/32024R1689 (Cellar, RO; EUR-Lex blocks automated access) | AI Act, official RO text | art. 3 pt. 3–4 (furnizor / implementator); **art. 50(1)** (providers: people are informed they interact with an AI system, unless obvious); **50(2)** (providers of generative systems: machine-readable marking, detectable as artificially generated; exception for assistive standard editing / no substantial change); **50(3)** (deployers of emotion recognition or biometric categorisation: inform the persons exposed; GDPR applies); **50(4)** (deployers: disclose deepfakes, with the artistic/satirical/fictional carve-out; disclose AI-generated or manipulated text published to inform the public on matters of public interest, unless human review / editorial responsibility); **50(5)** (clear and distinguishable, at the latest at first interaction or exposure, accessible); art. 85 (complaint to a market surveillance authority); art. 99(4) (fines up to €15M or 3% for art. 50 breaches). |
| 2 | http://publications.europa.eu/resource/celex/32026R1744 | Reg. (EU) 2026/1744 ("Regulamentul omnibus în domeniul digital privind IA"), 8.7.2026, OJ L 24.7.2026, in force 27.7.2026 | **Art. 50 was not postponed**: it applies from **2.8.2026**. New transitional rule in art. 111: providers of generative AI systems placed on the market **before 2.8.2026** have until **2.12.2026** to comply with art. 50(2). Art. 50(7) amended (codes of practice / implementing acts). Art. 4 (AI literacy) changed to a duty to "take measures to support" literacy. New art. 4a (special categories of data for bias detection). New art. 5(1)(ba)–(bb) prohibitions from 2.12.2026. High-risk rules postponed (Annex III: 2.12.2027; Annex I: 2.8.2028). |
| 3 | https://commission.europa.eu/news-and-media/news/safer-and-more-transparent-ai-2026-08-02_ro | European Commission (RO), 2.8.2026 | RO phrasing for chatbot, AI agent and avatar disclosures; visible labels; the EU icon set for AI-generated content. |
| 4 | https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content | European Commission | Code of Practice on marking and labelling AI-generated content: final 10.6.2026, voluntary. Multi-layer marking: metadata/provenance (e.g. C2PA) plus watermarks, and visible labels. |
| 5 | https://www.gtlaw.com/en/insights/2026/6/deepfakes-chatbots-ai-generated-text-european-commission-details-transparency-obligations-under-the-ai-act | Law-firm summary | Commission guidelines on art. 50 (adopted 20.7.2026, C/2026/6005): "obvious" interaction test, when assistive editing is exempt, editorial-responsibility test for public-interest text. |
| 6 | https://www.zarinacrm.ro/model-informare-chatbot-ai/ | RO practitioner model (Nov. 2026) | RO welcome message, permanent label, human handoff, privacy section. |
| 7 | https://proton.me/ro/lumo/ai/transparency | Live AI transparency page in RO | RO terminology for limits, training data and supply-chain roles. |

## Mandatory-element checklist

| Element | Legal basis | Where in template | Who is bound |
|---|---|---|---|
| Inform people they interact with an AI system (chatbot), at the latest at the first interaction | AI Act art. 50(1), (5) | "Când discutați cu un sistem de IA" + welcome message | Provider of the system. A business that only deploys a third-party chatbot is not formally bound by 50(1), but must make sure the disclosure appears; the template does it in any case. |
| Machine-readable marking of synthetic audio, image, video and text | art. 50(2) | "Conținutul generat sau modificat de IA" | Provider of the generative system (from 2.8.2026; 2.12.2026 for systems already on the market) |
| Inform persons exposed to emotion recognition / biometric categorisation | art. 50(3) | "Recunoașterea emoțiilor…" (if `ai.emotion_or_biometric`) | Deployer |
| Disclose deepfakes; disclose AI-generated public-interest text without editorial review | art. 50(4) | "Conținutul publicat de noi" + user responsibility paragraph | Deployer |
| Clear, distinguishable, accessible, at first interaction or exposure | art. 50(5) | applies to all disclosures | All |
| No prohibited practices | art. 5 (+ (ba)–(bb) from 2.12.2026) | table section | All |
| GDPR transparency: purposes, legal bases, recipients (processors), transfers, retention, rights, complaint to ANSPDCP | GDPR art. 13–14 | "Datele cu caracter personal…" | Controller |
| Automated decisions with legal or similarly significant effects: information, logic, consequences, right to human intervention | GDPR art. 13(2)(f), 22 | "Decizii automatizate" | Controller |
| Training on customer data: legal basis and opt-out | GDPR art. 6, 21 | "Antrenarea modelelor" | Controller |

## Recent legal changes (verified from the OJ text)

- **Reg. (EU) 2026/1744** (in force 27.7.2026): art. 50 kept at **2.8.2026**. Generative systems already on the market got a grace period until **2.12.2026** for art. 50(2). High-risk deadlines moved. New prohibitions (ba)–(bb) from 2.12.2026.
- **Commission guidelines on art. 50** (20.7.2026, C/2026/6005) and the **Code of Practice** (10.6.2026) are soft law. The template follows them: C2PA-style metadata plus watermarks, visible "Generat cu IA" label, EU icon.

## Uncertain points / needs legal review

1. **Romanian market surveillance authority for the AI Act is not designated by law.** A Government memorandum of 12.03.2026 proposed ANCOM, as reported. I found no adopted act. The template therefore says "autoritatea de supraveghere a pieței competentă în România" without a name. Update it once the designation is published.
2. **Provider vs deployer.** Most Lexora clients integrate third-party models (e.g. via API) under their own brand. If they place a system on the market under their own name, they may be a *provider* for art. 50(1)–(2), not only a deployer. The `ai_systems[].role` field must be set per system after review.
3. **Copyright in AI outputs.** The template says purely machine-generated output may not be protected under Legea 8/1996 (which protects the author's original intellectual creation). I did not cite a specific article and found no Romanian case law. Have a lawyer check the wording.
4. **Retention and transfer clauses** depend on the model provider's terms (zero data retention, EU region). The defaults are generic. Lexora should pull them from the scanned processor list.
5. **Personalised pricing.** If AI is used to personalise prices for consumers, OUG 34/2014 art. 6(1)(e^1) requires telling the consumer before the contract. The template lists it as a legal basis but has no dedicated clause. Add one when the scan detects dynamic pricing.
6. **AI Act art. 4 (AI literacy)** is an internal duty, softened by Reg. 2026/1744. It is not reflected in this public notice.

## Placeholders used

`company.legal_name`, `site.*`, `contact.email`, `contact.privacy_email`, `dpo.appointed`, `dpo.email`, `business.b2c`, `doc.*`, `links.privacy_policy`, `links.terms`, `service.name`; new: `ai_systems[]` (`.name`, `.purpose`, `.model_provider`, `.role`), `ai.chatbot`, `ai.chatbot_topics`, `ai.human_response_time`, `ai.generative`, `ai.content_types`, `ai.marking_method`, `ai.deepfakes`, `ai.public_interest_text`, `ai.emotion_or_biometric`, `ai.emotion_or_biometric_description`, `ai.human_oversight`, `ai.personal_data`, `ai.transfers_outside_eea`, `ai.retention`, `ai.training_basis`. Reused from the shared vocabulary (also used by the privacy policy): `ai.trains_on_user_data`, `automated_decisions.exists`, `automated_decisions.description`, so a single scan answer drives both documents.
