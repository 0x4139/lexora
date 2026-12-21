---
name: lexora
description: Generate the Romanian / EU legal documents a website needs (legal notice / informații despre companie, and — as the MVP grows — privacy and cookie policies, terms and conditions, ANPC/withdrawal information, DPA, ROPA…) from what its codebase or live site actually does, as PDFs in Romanian. Use when the user asks for legal documents, GDPR / cookie compliance, termeni și condiții, politica de confidențialitate, ANPC, or "run Lexora" for a Romanian or EU site, codebase or URL, usually with a company CUI.
---

# Lexora

Lexora turns evidence about a website into Romanian legal documents. You (the agent) drive
a pipeline of small scripts; every stage writes a file under the target project's `legal/`
folder, so any stage can be re-run on its own.

**Status (MVP in progress).** Available now: code scan, website crawl (pre-consent, reject and
accept passes) with all 23 website checks CK-01–CK-23 (cookies, trackers
and the consent banner; third-party transfers; SAL / ODR links; the withdrawal function; company
identification against ANAF; reduced prices; legal-guarantee notice; forms; HTTPS; security.txt;
axe-core accessibility scan; AI chatbot disclosure; language and footer links of legal pages)
with a Website checks section in the compliance report, the observed cookie inventory,
ANAF company lookup, assessment of all 222 document types with the compliance report, the
intake interview for every template field (`intake.py`), profile answers, and generation of
**every applicable document that has a bundled template** (`templates/ro/`: legal notice,
terms, terms of sale, withdrawal information and form, returns, shipping, legal guarantee,
disputes, privacy and cookie policies, newsletter notice, SaaS / subscription terms,
acceptable use, review & moderation policy, platform business terms, accessibility, AI
transparency, vulnerability disclosure, ROPA, breach / DSAR procedures, retention policy,
DPA…) as Markdown, one PDF each, `all-documents.pdf` and the `[DE COMPLETAT]` gap list in the
compliance report. Crawls run on Morrow when configured, else local Chromium. Coming next (see issues on
github.com/0x4139/lexora): fetching templates at run
time for applicable documents with no bundled template, English output. If the user asks for
something not yet available, say so plainly and do what is available.

## Ground rules

- **Never invent facts.** Company data comes from ANAF or the user. Anything unknown stays a
  visible `[DE COMPLETAT: <field>]` marker in the document. Do not "fill in" plausible values.
- **Label provenance.** Values from scans are `observed`, from ANAF `observed:anaf`, from
  the user `user-provided`, computed by `intake.py` `derived`, anything you infer
  `assumption` (only when the user agrees).
- **Drafts, not advice.** Tell the user the documents need review by a qualified lawyer.
- **Romanian by default**, with comma-below diacritics (ș ț).

## Running the scripts

`LEXORA` is this skill's folder (the directory containing this SKILL.md). Run every script
with `uv run` from the **target project's root**, so outputs land in `./legal/`:

```bash
uv run "$LEXORA/scripts/<script>.py" ...
```

Each script prints JSON describing what it did. Requirements: `uv`, and Pango for PDFs
(if `render.py` fails on a missing pango/gobject library, tell the user the install
command for their OS: `brew install pango`, `sudo apt install libpango-1.0-0 libpangoft2-1.0-0`,
`sudo pacman -S pango`).

## Workflow

1. **Understand the target.** A local codebase (default: the current project), a website
   URL, or both. Run step 2 for a codebase, step 2b for a URL, or both — their signals
   merge automatically (every `legal/.lexora/signals.*.json` is read downstream).
2. **Scan the codebase** (when there is one):
   `uv run "$LEXORA/scripts/scan_code.py" .`
   Summarise the signals for the user (e.g. "contact form in app/contact/page.tsx:5,
   Stripe payments, Google Analytics").
   The scan reads JS/TS, PHP (incl. WordPress plugins), Python, Ruby and Go manifests and
   source, and skips dependency/build folders. Signal keys are `<category>.<provider>`, with
   categories payments, analytics, advertising, newsletter, email, ai, chat, accounts,
   uploads, ugc, reviews, subscriptions, api, embeds, error_tracking, hosting, consent,
   ecommerce, invoicing, shipping and forms.
   **Processors pre-fill (separate step, on by default).** After writing the signals the scan
   adds every detected third-party vendor to `processors[]` in `legal/profile.yaml`
   (`name`, `purpose`, `country`, `provenance: observed:code`, `signals`). Entries with any
   other provenance (the user's) are never changed, and a vendor already listed under the
   same name is not added again; pre-filled entries are dropped when the vendor is no longer
   detected. `--no-processors` skips this step. Show the list to the user: purposes are short
   English phrases (translate them for the Romanian documents), a country ending in `?` is
   unverified, and non-EEA countries mean a transfer to confirm. When the user corrects or
   confirms an entry, edit it in `legal/profile.yaml` and set its provenance to
   `user-provided` so later scans leave it alone.
2b. **Crawl the website** (when there is a URL):
   `uv run "$LEXORA/scripts/crawl.py" https://exemplu.ro` (`--max-pages 30` by default)
   It visits same-site pages only (legal/footer links, contact, signup, cart, checkout
   first), respects robots.txt, never submits forms or adds to cart, and writes
   `legal/.lexora/signals.web.json`, `legal/.lexora/checks.json` and screenshots in
   `legal/.lexora/shots/`. Summarise for the user: browser used (`browser` in the output —
   mention it in your report), existing legal pages found (`legal_pages`), cookies and
   third-party hosts loaded **before consent**, forms, and any `fail` check with its summary.
   **Consent passes.** If a consent banner is found (`consent_manager`: OneTrust, Cookiebot,
   CookieYes, Complianz, Termly or a generic banner recognised by its „Refuz toate” / „Accept
   toate” buttons), each priority page is loaded again in a fresh browser context after clicking
   reject-all, and in another after clicking accept-all; the settings layer is opened once to
   read its category toggles. If no banner is found the passes are skipped — say so, quoting
   `consent_passes.note`.
   **Website checks.** Present CK-01–CK-23 as a short table (check, result, one-line summary),
   failures first (`checks` and `check_summaries` in the output). For each `fail` give the
   evidence from `legal/.lexora/checks.json` (cookie or host, page URL, element or button text,
   form, screenshot path) and its `legal_basis` — e.g. Legea 506/2004 art. 4 alin. (5) as amended
   by Legea 219/2026 for the consent checks („Refuz toate” as prominent as „Accept toate” on the
   first layer, no pre-ticked boxes, withdrawal as easy as consent). Explain `inconclusive` as
   "could not be decided automatically, check by hand", never as a pass; the crawler never logs in,
   submits forms or checks out, so whatever lives only there (account-area withdrawal button,
   checkout page) is `inconclusive`. Notes per check:
   - CK-09 lists each third-party host with vendor and country; non-EEA vendors are transfers to
     confirm. Offer to add vendors missing from `processors[]` (with the user's confirmation; set
     provenance `user-provided` once confirmed).
   - CK-13 compares the site's CUI, Reg. Com. number, registered office and name with the ANAF
     data in `legal/profile.yaml`, listing each mismatch. If ANAF was not looked up before the
     crawl it says `inconclusive`: after step 3 run `uv run "$LEXORA/scripts/crawl.py" --recheck`
     (re-evaluates the checks on the saved crawl, no browsing).
   - CK-20 gives axe-core (WCAG 2.1 A/AA) violation counts by impact per page; say that automated
     rules find only part of the problems and that micro-enterprises providing services are exempt
     from Legea 232/2022. `--no-axe` skips the scan (CK-20 then `inconclusive`).
   - CK-12 („retrageți-vă din contract aici”, since 19.06.2026) and CK-15 (harmonised
     legal-guarantee notice, since 27.09.2026) apply to shops; CK-21 to AI chat widgets.
   **Cookie inventory.** `cookie_inventory` (cookies seen before consent and after accepting)
   pre-fills `cookies[]` in `legal/profile.yaml` (provenance `observed:web`; entries the user
   gave are never overwritten) and `consent.manager` for a known CMP. Cookies listed under
   `uncategorised` have no category or purpose: `intake.py` asks for them — never guess.
   If it exits with code 2 (no Chromium), show the install command it printed
   (`uvx --from 'playwright==1.60.*' playwright install chromium`) and ask before running it.
   **Browser.** With `MORROW_URL` and `MORROW_API_KEY` set, the crawl runs on Morrow (`browser:
   "morrow"`) in a throwaway profile (`lexora-<domain>-<timestamp>`, ro-RO, Europe/Bucharest,
   `MORROW_PROXY` if set) that is deleted afterwards; otherwise on local Chromium, and the output
   has a `browser_note` — mention once that Morrow (README "Optional: Morrow for crawling") copes
   better with bot protection. `--browser morrow|chromium` overrides; `--keep-profile` keeps the
   Morrow profile and prints its name (`morrow_profile`). If Morrow is set but unreachable or
   rejects the key, the crawl exits with code 2 and prints the setup steps (`docker run …`):
   show them and ask whether to fix Morrow or re-run with `--browser chromium`. **Never start
   Docker or Morrow yourself.**
   **Exit country.** `exit_ip_country` is where the crawl's traffic exited. If the output has
   `warnings` (exit outside the EU/EEA), tell the user the site may show non-EU visitors a
   different banner/cookies, so findings may not match what Romanian visitors see, and suggest
   re-crawling from an EU exit (`MORROW_PROXY` with a Romanian/EU proxy).
   If the user only wants the website checks ("don't generate documents"), run it with
   `--checks-only`, report `checks.json`, and stop — skip steps 3–6.
3. **Identify the company.** Ask for the CUI if not given, then:
   `uv run "$LEXORA/scripts/anaf.py" <CUI>`
   Show the result as a short table (denumire, CUI, Reg. Com., sediu social, CAEN, TVA) and
   ask the user to confirm. Relay any `warnings` (inactive / deregistered company). If the
   user corrects something, store the correction with `profile_set.py` (step 5) — it is
   never overwritten by later ANAF lookups. On an `error`, show it and ask for the CUI again.
   If the site was crawled before this step, run `uv run "$LEXORA/scripts/crawl.py" --recheck`
   so CK-13 compares the site's identification with ANAF.
4. **Assess all 222 document types:** `uv run "$LEXORA/scripts/assess.py"`
   It writes `legal/.lexora/assessment.json` (one status per entry: REQUIRED, CONDITIONAL,
   NOT_APPLICABLE, NEEDS_VERIFICATION, ALREADY_EXISTS, NEEDS_LEGAL_REVIEW, each with reason,
   evidence, provenance and legal basis) and prints a summary. Then:
   - `needs_verification_fields` lists the profile fields whose answers decide the
     NEEDS_VERIFICATION entries. Ask the user for them in one grouped message (yes/no questions
     mostly; the wording is in `$LEXORA/catalog/rules.yaml` under each fact's `question`), store
     answers with `profile_set.py` and re-run `assess.py`. Unknown stays unknown.
   - Read the REQUIRED and NEEDS_LEGAL_REVIEW entries. Statuses come from the deterministic rules
     in `$LEXORA/catalog/` — don't change them by hand. If your review finds a conclusion
     uncertain or high-impact, escalate it with a reason (only to NEEDS_LEGAL_REVIEW or
     NEEDS_VERIFICATION); it is stored in `legal/profile.yaml` and kept on re-runs:
     `uv run "$LEXORA/scripts/assess.py" --escalate 040=NEEDS_LEGAL_REVIEW:"Large-scale health data"`
     (`--clear-escalation 040` removes it; add `--provenance user-provided` when the user asked for it).
   - Summarise for the user: counts per status, the REQUIRED documents, anything for legal review.
5. **Ask only for what is missing.** Run
   `uv run "$LEXORA/scripts/intake.py"` (optionally `--docs legal-notice,privacy-policy`; by
   default it covers exactly the documents `generate.py` will produce from the assessment — else
   those of the last generation, else all templates).
   It reads the templates, drops every field already in `legal/profile.yaml`, from ANAF or
   the scan, computes what can be derived (e.g. `signals.*`, `consent.has_marketing`,
   `transfers.outside_eea` — written with provenance `derived`) and prints the remaining
   `questions`, grouped (`group` / `title`). Then:
   - Ask **one message per round**, group by group, in the user's language. Each question has
     `question`, `type` (`values` for enums, `item_fields` / `items` for lists), `hint`,
     `used_in`. Ask the non-`optional` ones; list the `optional` ones briefly with their
     `default` ("I'll use X unless you say otherwise").
   - When a question has a `default`, **propose it** (with its `default_note`, e.g. the
     statutory 14-day withdrawal period); do not ask open-ended and do not apply it silently.
     Proposed URLs (`links.*`) and the processor list from the scan are proposals too.
   - Store answers: `uv run "$LEXORA/scripts/profile_set.py" business.b2c=true returns.period_days=14 contact.email=office@exemplu.ro`
     (values are YAML: lists as `'payments.methods=[card online, ramburs]'`, lists of objects
     as `'processors=[{name: Stripe, purpose: procesarea plăților, country: IE/US}]'`).
   - If the user doesn't know or it doesn't apply, record that instead of guessing:
     `uv run "$LEXORA/scripts/intake.py" --skip company.euid,returns.bulky_cost_estimate`.
     The field stays unset (the document shows `[DE COMPLETAT]` or the template's fallback)
     and is not asked again. **Never invent a value.** A few text fields (the `p2b.*` partner
     disclosures) tell "none" from "unknown": when the user says there is none, store an empty
     string (`'p2b.parity_clauses=""'`) so the document states it; skipping leaves a gap.
   - Run `intake.py` again: questions that depended on the answers (`pending`, e.g. returns
     questions once `business.b2c` is true) come up now. Repeat until `questions` is empty.
   - If `company.cui` is asked (`not_asked.needs_anaf`), run `anaf.py` (step 3) rather than
     asking for the other company fields. `not_asked.per_contract` (DPA counterparty) is
     filled per contract, not at intake.
6. **Generate:** `uv run "$LEXORA/scripts/generate.py"`. It picks the documents from the
   assessment — catalog entries in the MVP scope (website-facing documents plus ROPA, breach
   procedure, DSAR procedure, retention policy, DPA) that are REQUIRED, CONDITIONAL or
   ALREADY_EXISTS — and consolidates them: each template is generated once, listing every
   inventory id it covers (`inventory_ids` in `legal/.lexora/generated.json`). Then:
   - **NEEDS_LEGAL_REVIEW** entries are generated too, flagged `needs_legal_review`: tell the user
     those drafts must go to a lawyer before use.
   - **NEEDS_VERIFICATION** entries are *not* generated (`waiting`, with the open questions in
     `notes`): ask them, store the answers, re-run `assess.py` and `generate.py`.
   - **NOT_APPLICABLE** entries are never generated; documents generated earlier that no longer
     apply are removed.
   - `no_template`: applicable documents with no bundled template yet — say so; they get an
     assessment status only for now.
   Derived values (`signals.*`, `consent.has_*`, `transfers.outside_eea`) are recomputed first,
   so a re-scan is reflected even without a new intake (user answers are never overwritten).
   `--only privacy-policy,cookie-policy` regenerates just those and keeps the others.
7. **Render PDFs:** `uv run "$LEXORA/scripts/render.py"` → one PDF per document in `legal/`,
   named after its Romanian title (`politica-de-confidentialitate.pdf`), and `legal/all-documents.pdf`:
   cover page (company identity, date, document list), table of contents, then every document —
   public ones first, internal ones (ROPA, procedures, DPA) after, labelled "Document intern".
   Only documents whose Markdown changed are re-rendered (`--force` re-renders all); the bundle is
   always rebuilt.
8. **Compliance report:** `uv run "$LEXORA/scripts/report.py"` → `legal/compliance-report.pdf`
   (all 222 entries grouped by status with reason, evidence, provenance and legal basis, then the
   website checks grouped by result with evidence and screenshots when the site was crawled, then every
   unresolved `[DE COMPLETAT]` value per generated document with the question that resolves it,
   applicable documents without a template, and entries awaiting verification).
9. **Report.** List the PDFs written (full paths: each document, `all-documents.pdf`, the
   compliance report), the documents flagged for legal review, the remaining `[DE COMPLETAT]` gaps
   per document (offer to ask the questions now, then `generate.py --only <those documents>` +
   `render.py`), and remind the user the documents are drafts for legal review.
   `legal/profile.yaml` holds their answers — suggest committing it so the next run doesn't ask again.

## Re-runs

`legal/profile.yaml` persists answers, ANAF data and escalations. On a re-run, re-scan /
re-crawl, re-assess, run `intake.py` (it asks only about new gaps, e.g. the newsletter questions when
the scan now finds a newsletter form), regenerate, re-render and rebuild the report.

To change only some documents (e.g. "just the privacy and cookie policy" after a new answer), no
scan or crawl is needed: `profile_set.py …`, then
`generate.py --only privacy-policy,cookie-policy`, `render.py` (re-renders those two and rebuilds
`all-documents.pdf`) and `report.py`. Template slugs are the file names in `$LEXORA/templates/ro/`.
