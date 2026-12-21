---
name: lexora
description: Generate the Romanian / EU legal documents a website needs (legal notice / informații despre companie, and — as the MVP grows — privacy and cookie policies, terms and conditions, ANPC/withdrawal information, DPA, ROPA…) from what its codebase or live site actually does, as PDFs in Romanian. Use when the user asks for legal documents, GDPR / cookie compliance, termeni și condiții, politica de confidențialitate, ANPC, or "run Lexora" for a Romanian or EU site, codebase or URL, usually with a company CUI.
---

# Lexora

Lexora turns evidence about a website into Romanian legal documents. You (the agent) drive
a pipeline of small scripts; every stage writes a file under the target project's `legal/`
folder, so any stage can be re-run on its own.

**Status (MVP in progress).** Available now: code scan, website crawl (pre-consent pass,
local headless Chromium) with the first website checks (CK-18 HTTPS, CK-19 security.txt),
ANAF company lookup, assessment of all 222 document types with the compliance report, the
intake interview for every template field (`intake.py`), profile answers, and generation of
**every applicable document that has a bundled template** (`templates/ro/`: legal notice,
terms, terms of sale, withdrawal information and form, returns, shipping, legal guarantee,
disputes, privacy and cookie policies, newsletter notice, SaaS / subscription terms,
acceptable use, review & moderation policy, platform business terms, accessibility, AI
transparency, vulnerability disclosure, ROPA, breach / DSAR procedures, retention policy,
DPA…) as Markdown, one PDF each, `all-documents.pdf` and the `[DE COMPLETAT]` gap list in the
compliance report, and **English versions on request** (you translate the Romanian output; scripts
prepare and check the translation and render the PDFs). Coming next (see issues on github.com/0x4139/lexora): consent
reject/accept passes and the other website checks, Morrow browser, fetching templates at run
time for applicable documents with no bundled template. If the user asks for
something not yet available, say so plainly and do what is available.

## Ground rules

- **Never invent facts.** Company data comes from ANAF or the user. Anything unknown stays a
  visible `[DE COMPLETAT: <field>]` marker in the document. Do not "fill in" plausible values.
- **Label provenance.** Values from scans are `observed`, from ANAF `observed:anaf`, from
  the user `user-provided`, computed by `intake.py` `derived`, anything you infer
  `assumption` (only when the user agrees).
- **Drafts, not advice.** Tell the user the documents need review by a qualified lawyer.
- **Romanian by default**, with comma-below diacritics (ș ț). English only when the user asks
  (step 8b): always translated from the generated Romanian text, and the Romanian version prevails.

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
   If it exits with code 2 (no Chromium), show the install command it printed
   (`uvx --from 'playwright==1.60.*' playwright install chromium`) and ask before running it.
   If the user only wants the website checks ("don't generate documents"), run it with
   `--checks-only`, report `checks.json`, and stop — skip steps 3–6.
3. **Identify the company.** Ask for the CUI if not given, then:
   `uv run "$LEXORA/scripts/anaf.py" <CUI>`
   Show the result as a short table (denumire, CUI, Reg. Com., sediu social, CAEN, TVA) and
   ask the user to confirm. Relay any `warnings` (inactive / deregistered company). If the
   user corrects something, store the correction with `profile_set.py` (step 5) — it is
   never overwritten by later ANAF lookups. On an `error`, show it and ask for the CUI again.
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
     and is not asked again. **Never invent a value.**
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
   (all 222 entries grouped by status with reason, evidence, provenance and legal basis, then every
   unresolved `[DE COMPLETAT]` value per generated document with the question that resolves it,
   applicable documents without a template, and entries awaiting verification).
8b. **English versions (only when the user asks for English).** After steps 6–7 (the Romanian
   documents must exist):
   1. **Prepare:** `uv run "$LEXORA/scripts/generate.py" --lang en` (same as
      `translate.py prepare`; `--only privacy-policy,…` for some documents). It generates nothing
      in Romanian; it writes `legal/.lexora/translate.en.json` and prints it: `notice`, `rules`,
      `terms` (glossary) and one job per document whose English version is missing or out of date
      (`translate.py prepare --all` for every document). Each job has `source` and `target`
      (paths under `legal/`, target `md/en/<slug>.md`), `gaps` (markers + counts), `citations`
      (each act with `gloss`; `keep_romanian_name`), `headings` and `table_rows`.
   2. **Translate each job yourself**, one file at a time: read `source`, write `target`. Follow
      `rules` — in short:
      - faithful legal translation: same obligations, conditions, deadlines and amounts; nothing
        added, dropped, summarised or "improved"; formal register, "you" for the reader;
      - every `[DE COMPLETAT: …]` marker copied **verbatim**, as many times as in `gaps` — never
        fill, translate or drop one, even if you think you know the value;
      - the `notice` word for word as its own paragraph right under the `# Title`;
      - Romanian acts (`keep_romanian_name: true`) keep their official Romanian name with the
        English `gloss` in parentheses **on first use** — `Legea nr. 365/2002 (Law no. 365/2002
        on electronic commerce)` — and the Romanian name alone afterwards; write a gloss when it is
        `null`. EU acts by their official English name (`Regulation (EU) 2016/679`);
      - same headings at the same levels, same tables and rows, lists, links (translate the link
        text, keep the URL); company name, addresses, identifiers, e-mails, URLs, dates and
        amounts unchanged; use `terms` for recurring legal vocabulary (operator → controller…).
   3. **Check:** `uv run "$LEXORA/scripts/translate.py" check`. It validates every target against its
      Romanian source (markers, notice, act names + gloss, headings, tables, untranslated Romanian)
      and records the valid ones under `en` in `legal/.lexora/generated.json`. For each document
      under `invalid`, fix what its `errors` say and run `check` again; `missing` = not written yet.
   4. **Render:** `uv run "$LEXORA/scripts/render.py"` → the English PDFs next to the Romanian ones,
      named by template slug (`legal/privacy-policy.pdf`, `legal/legal-notice.pdf`; `-en` is added
      only if the name is already taken), and `legal/all-documents-en.pdf` (English cover, contents,
      every English document). Then `report.py`: the compliance report lists the English versions.
   When the Romanian text of a document changes later (new answers, `generate.py --only …`), its
   English version becomes **stale**: `generate.py` lists it under `english_outdated`, `render.py`
   skips it (`english.skipped`) and leaves it out of `all-documents-en.pdf`. Re-run
   `generate.py --lang en` — it prepares just those — translate, `check`, `render.py`.
9. **Report.** List the PDFs written (full paths: each document, `all-documents.pdf`, the
   compliance report, and the English PDFs if made), the documents flagged for legal review, the remaining `[DE COMPLETAT]` gaps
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
