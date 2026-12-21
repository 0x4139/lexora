---
title: Lexora MVP — scan a codebase or website, generate the applicable RO/EU legal documents as PDF
date_created: 2026-12-21
status: draft
---

## Problem Statement

A company running a website, online shop or SaaS in Romania has to publish (and keep internally) a set of legal and compliance documents whose applicability depends on what the site actually does: whether it sells to consumers, sets tracking cookies, runs a newsletter, uses AI, takes payments, hosts user content, and so on. The master list of candidate documents is long (222 entries, see `docs/inventory.md`), most of them are not applicable to any given business, and the ones that are must contain exact company identity data and accurate descriptions of the processing the site really performs.

Today, working this out means a person manually auditing the site, deciding what applies, hunting for Romanian templates, and filling them in by hand — slow, inconsistent, and prone to invented or stale details.

## Solution

Lexora is an **agent skill** that a coding agent (Claude Code, Codex; Antigravity best-effort) runs against a target project. Given a **codebase**, a **live website URL**, or **both**, it:

1. Scans the codebase and/or crawls the website and records what the site does, with evidence for every finding.
2. Identifies the company from its **CUI** via the public ANAF API, then asks the user in chat only for what can't be detected, and stores the answers so later runs don't re-ask.
3. Assesses **all 222 inventory entries**, giving each a status, a reason, and evidence.
4. Generates the applicable documents in **Romanian** (English on request) from bundled templates found online, or — when no bundled template exists — from a template the agent finds on the web at run time.
5. Renders everything to **PDF**: one PDF per document, a combined bundle, and a compliance report, plus the Markdown sources so the pages can be published on the website.

It is an internal MVP. Template licensing and copyright are explicitly not a concern for this phase.

## User Stories

**Running it**

1. As an operator, I want to install Lexora as a skill in Claude Code or Codex, so that I can run it from the agent I already use.
2. As an operator, I want to point Lexora at a local codebase, so that documents are based on what the code actually does.
3. As an operator, I want to point Lexora at a website URL with no codebase, so that I can cover plain sites (e.g. WordPress) I don't have source for.
4. As an operator, I want to give both a codebase and a URL, so that static and runtime evidence are combined in one assessment.
5. As an operator, I want all outputs written to a `legal/` folder in the target project, so that they live next to the site they describe.

**Codebase scan**

6. As an operator, I want the scanner to work on any language/framework, so that I don't need a per-stack plugin.
7. As an operator, I want dependency manifests and source code searched for known services (payments, analytics, ad pixels, newsletter/email providers, AI SDKs, chat widgets, auth, file uploads, maps, error tracking, hosting/CDN), so that third-party processors and data flows are found automatically.
8. As an operator, I want detected forms, account/registration flows, checkout/cart, subscriptions, user-generated content, reviews and public APIs reported, so that the matching documents get triggered.
9. As a reviewer, I want every code finding to carry a file:line location and a short excerpt, so that I can verify it.

**Website crawl**

10. As an operator, I want the crawl to run on my Morrow instance (configured via `MORROW_URL` and `MORROW_API_KEY`), so that sites with bot protection can still be crawled.
11. As an operator without Morrow, I want the crawl to fall back to a local headless Chromium, so that the skill works anywhere; the report states which browser was used.
12. As an operator, if Morrow env vars are missing, I want the skill to show me the `docker run` command and ask, rather than starting containers on its own.
13. As an operator, I want each crawl to use a fresh Morrow profile (locale `ro-RO`, timezone `Europe/Bucharest`) that is deleted afterwards, so that remembered consent never contaminates results; `--keep-profile` keeps it for debugging.
14. As an operator, I want to optionally set `MORROW_PROXY` for a Romanian/EU exit, and be warned in the report when the exit IP is outside the EU, because banners may differ for non-EU visitors.
15. As an operator, I want the crawl limited to the same domain and at most 30 pages, prioritising footer/legal links, contact, signup, cart and checkout, and respecting `robots.txt`.
16. As an operator, I want the crawler never to submit forms or complete purchases, so that crawling has no side effects.
17. As a reviewer, I want a **pre-consent pass** that records cookies and third-party requests made before any interaction, so that tracking without consent is flagged as a finding (Law 506/2004).
18. As a reviewer, I want a **post-consent pass** that clicks "Accept" on known consent managers (OneTrust, Cookiebot, CookieYes, Complianz, Termly) to capture the full cookie inventory; if no known banner is found, the pass is skipped and the report says so.
19. As a reviewer, I want each crawl finding to carry the page URL and, where relevant, the cookie attributes, request host, or a screenshot path.
20. As a reviewer, I want legal pages already present on the site detected and marked `ALREADY_EXISTS` with their URL (new versions are still generated).

**Company identity and intake**

21. As an operator, I want to give only the CUI and have legal name, trade register number, address, CAEN code and VAT status filled from ANAF, so that identity data is exact.
22. As an operator, I want to confirm the ANAF data before it is used, so that stale registry data can be corrected.
23. As an operator, I want the agent to ask in chat only the questions the scan and ANAF couldn't answer (e.g. B2C vs B2B, DPO, retention periods, contact email/phone, complaint channel), so that intake is short.
24. As an operator, I want my answers saved to `legal/profile.yaml` and reused on re-runs, so that I'm not asked twice.

**Assessment**

25. As a reviewer, I want every one of the 222 inventory entries to receive exactly one status from: `REQUIRED`, `CONDITIONAL`, `NOT_APPLICABLE`, `NEEDS_VERIFICATION`, `ALREADY_EXISTS`, `NEEDS_LEGAL_REVIEW`, so that coverage is complete.
26. As a reviewer, I want each status to come with a reason, the evidence behind it, and the legal basis, so that I can audit the conclusion.
27. As a reviewer, I want every fact labelled by provenance — **observed** (scan/crawl), **user-provided**, or **assumption** — so that I know what to double-check.

**Generation**

28. As an operator, I want documents generated only for applicable entries within the MVP generation scope (website-facing documents plus ROPA, breach procedure, DSAR procedure, retention policy and DPA), so that I don't get a pile of irrelevant paperwork.
29. As an operator, I want related inventory entries consolidated into one document where one document legally suffices (e.g. withdrawal information inside Terms of Sale), so that the output set is coherent.
30. As an operator, I want documents in Romanian by default and in English when I ask, so that consumer-facing texts meet Romanian-language requirements.
31. As a reviewer, I want any value that is unknown rendered as a visible `[DE COMPLETAT: <what>]` marker, never invented, so that gaps are obvious.
32. As a maintainer, I want ~20 core templates bundled in the repo, each recording its source URL, so that generation is repeatable.
33. As an operator, when an applicable document has no bundled template, I want the agent to search the web for one at run time, adapt it, and save it to a local template cache with its source URL, so that coverage grows without blocking the run.

**Output**

34. As an operator, I want one PDF per generated document, an `all-documents.pdf` bundle with a cover page, and a `compliance-report.pdf`, so that I can hand them over directly.
35. As an operator, I want the Markdown source of each document kept next to the PDFs, so that I can publish them as web pages.
36. As a reviewer, I want PDFs to render Romanian diacritics (ă â î ș ț) correctly.

## Implementation Decisions

**Form factor.** A single agent skill (a `SKILL.md` with the end-to-end workflow, plus helper scripts). Not an MCP server. Helper scripts are Python, run through `uv` with inline (PEP 723) dependency declarations so there is no install step. The skill must be loadable by Claude Code and Codex; Antigravity is best-effort.

**Pipeline.** Five stages, each producing a file in the target project's `legal/` folder so any stage can be re-run independently:

| Stage | Input | Output |
|---|---|---|
| Scan (code) | codebase path | `legal/.lexora/signals.code.json` |
| Crawl (web) | URL | `legal/.lexora/signals.web.json` (+ screenshots) |
| Intake | CUI, signals, chat answers | `legal/profile.yaml` |
| Assess | signals + profile + catalog | `legal/.lexora/assessment.json` |
| Generate + render | assessment + profile + templates | `legal/*.md`, `legal/*.pdf`, `legal/all-documents.pdf`, `legal/compliance-report.pdf` |

**Signal contract.** Code scan and web crawl emit the same shape, so everything downstream is source-agnostic. Trimmed to the decision-rich part:

```yaml
signals:
  - key: payments.stripe          # dotted: <category>.<provider-or-feature>
    category: payments            # payments|analytics|advertising|newsletter|ai|auth|forms|ugc|subscriptions|api|chat|hosting|cookies|legal_page|...
    source: code | web
    provenance: observed
    evidence:
      - type: source_code | url | cookie | request | form | screenshot | html
        location: "src/checkout.ts:42" | "https://site.ro/checkout"
        detail: { ... }           # excerpt, cookie attributes, request host, form field names
web_meta:                         # crawl only
  browser: morrow | chromium-local
  exit_ip_country: RO
  consent_manager: cookiebot | null
  pre_consent_cookies: [...]
  post_consent_cookies: [...]
```

**Document catalog.** `docs/inventory.md` is converted to a machine-readable catalog of all 222 entries, using the metadata shape from section 14 of the inventory (id, name, category, jurisdictions, applicability triggers, legal_basis, document_type public/internal, requires, template reference), plus: `generate` (in MVP generation scope or not) and `consolidated_into` (the document id it is merged into, if any).

**Company lookup.** ANAF public VAT-payer API (`POST https://webservicesp.anaf.ro/api/PlatitorTvaRest/v9/tva`, body `[{"cui": <int>, "data": "YYYY-MM-DD"}]`, no auth) supplies `denumire`, `nrRegCom`, `adresa`, `cod_CAEN`, `scpTVA`, registration state. Verified working on 2026-12-21. Results are shown to the user for confirmation and stored in `profile.yaml` with provenance `observed:anaf`.

**Intake.** Conducted by the agent in chat, driven by a fixed list of profile fields; a field is asked only if not already present in `profile.yaml` and not derivable from signals/ANAF. Answers are written back with provenance `user-provided`.

**Assessment.** Deterministic rules map signals + profile fields to a status per catalog entry, with reasons and evidence references. The agent reviews the result and may escalate entries to `NEEDS_LEGAL_REVIEW` or `NEEDS_VERIFICATION`, recording why. Statuses `NON_COMPLIANT`, `PARTIALLY_COMPLIANT`, `OUTDATED` are not produced in the MVP (see Out of Scope).

**Generation scope.** Generated: website-facing documents that are `REQUIRED`/`CONDITIONAL`/`ALREADY_EXISTS`, plus five internal GDPR documents: ROPA, data breach response procedure, DSAR / data subject rights procedure, data retention policy, DPA. Everything else gets an assessment status only.

**Templates.** ~20 core templates bundled, Romanian, sourced from the web, each with a front-matter header recording `source_url`, `retrieved` date, and the inventory ids it covers. Placeholders reference profile/signal fields; conditional sections switch on profile/signal fields. Core set: Terms and Conditions, Privacy Policy, Cookie Policy (with cookie table), Legal Notice / company identification, Terms of Sale, Right of Withdrawal information, Standard Withdrawal Form (GEO 34/2014 annex), Returns and Refunds, Shipping and Delivery, Legal Guarantee of Conformity, ANPC / SAL / SOL dispute-resolution information, SaaS Terms of Service, Acceptable Use Policy, Subscription cancellation and refund terms, Newsletter privacy notice, DPA, Accessibility Statement, AI Transparency Notice, Data Retention Policy, Data Breach Response Procedure, DSAR Procedure, Vulnerability Disclosure Policy / `security.txt`. Run-time templates the agent finds on the web are cached in the target project under `legal/.lexora/templates/` with the same header.

**No fabrication.** A template placeholder whose value is unknown renders as `[DE COMPLETAT: <field description>]`, visually highlighted in the PDF, and is listed in the compliance report.

**Language.** Romanian by default; English on request (agent translates the generated Romanian text).

**Rendering.** Markdown → HTML → PDF via WeasyPrint (verified on 2026-12-21 to render Romanian diacritics). One stylesheet for all documents. The bundle has a cover page (company identity, date, document list). The compliance report lists all 222 entries grouped by status with reason, evidence, provenance and legal basis, plus the list of `[DE COMPLETAT]` gaps and crawl metadata (browser used, exit country, consent manager, pre-consent trackers).

**Crawler.** Python Playwright pinned to 1.60.x (must match Morrow's `playwright-core 1.60.0`). With Morrow: create profile via `POST /api/v1/profiles` (`locale: ro-RO`, `timezone: Europe/Bucharest`, optional `proxy` from `MORROW_PROXY`), attach with `firefox.connect("ws://<host>/playwright/<profile>?token=<key>")`, delete via `DELETE /api/v1/profiles/<name>` at the end unless `--keep-profile`. Without Morrow: local headless Chromium. Profile name: `lexora-<domain>-<timestamp>`. Max 30 same-domain pages, legal/footer/contact/signup/cart/checkout first, `robots.txt` honoured, no form submission.

## Testing Decisions

Tests assert external behaviour — the files each stage produces — not internal functions.

- **Code-scan path:** a fixture online-shop codebase in `fixtures/` with known integrations (e.g. Stripe, Google Analytics, a newsletter provider, a contact form, user accounts). Expected signals are asserted against `signals.code.json`; the full pipeline is run against it and the assessment checked for the expected statuses (e.g. Terms of Sale and Standard Withdrawal Form `REQUIRED`, Marketplace documents `NOT_APPLICABLE`).
- **Crawl path:** a crawl of a real public Romanian online shop, run with Morrow and with the local Chromium fallback; the report is reviewed manually (pre-consent trackers, consent manager detected, cookie inventory, legal pages found).
- **Company lookup:** a live call with a known public CUI asserts the identity fields are parsed.
- **Rendering:** a PDF containing all Romanian diacritics and a `[DE COMPLETAT]` marker is produced and checked.
- **End-to-end:** each run's outputs are manually reviewed against the compliance report for wrong statuses or invented values.
- **Agents:** the skill is run end-to-end once in Claude Code and once in Codex.

## Out of Scope

- **P1 — Compliance audit of existing documents:** judging whether a site's existing legal pages are `NON_COMPLIANT`, `PARTIALLY_COMPLIANT` or `OUTDATED`. MVP only detects existence.
- **P2 — Legislation monitoring:** tracking amendments and effective dates, and automatically re-assessing when laws or the site change.
- **P3 — Internal compliance programmes:** generating NIS2, DORA, ISMS, business continuity and other section 11–12 documents beyond the five GDPR internal documents in scope (they still receive an assessment status).
- Template licence verification (internal MVP; inventory principle 5 is waived for this phase).
- MCP server packaging.
- Submitting forms, logging in, or crawling authenticated areas.
- Legal sign-off: outputs are drafts for human legal review.

## Further Notes

- The Morrow project lives at https://github.com/jekyo/morrow (REST profiles API, Playwright attach endpoint, MCP at `/mcp`).
- The source inventory, statuses, evidence types and implementation principles are in `docs/inventory.md`; this spec overrides it where they conflict (statuses produced, licensing).
- Romanian-language requirement for consumer information: Law 500/2004 (hence Romanian default).
