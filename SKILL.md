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
intake interview for every template field (`intake.py`), profile answers, generation and PDF
rendering of the **Legal Notice** (`legal-notice`). Coming next (see issues on
github.com/0x4139/lexora): consent reject/accept passes and the other website checks, Morrow
browser, the other templates. If the user asks for something not yet available, say so
plainly and do what is available.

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
   default it covers the documents of the assessment / last generation, else all templates).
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
6. **Generate:** `uv run "$LEXORA/scripts/generate.py"` (all available documents) or
   `--only legal-notice`.
7. **Render PDFs:** `uv run "$LEXORA/scripts/render.py"`.
8. **Compliance report:** `uv run "$LEXORA/scripts/report.py"` → `legal/compliance-report.pdf`
   (all 222 entries grouped by status with reason, evidence, provenance and legal basis).
9. **Report.** List the PDFs written (full paths, including the compliance report), the remaining
   `[DE COMPLETAT]` gaps per document, and remind the user the documents are drafts for legal
   review. `legal/profile.yaml` holds their answers — suggest committing it so the next run
   doesn't ask again.

## Re-runs

`legal/profile.yaml` persists answers, ANAF data and escalations. On a re-run, re-scan /
re-crawl, re-assess, run `intake.py` (it asks only about new gaps, e.g. the newsletter
questions when the scan now finds a newsletter form), regenerate, re-render and rebuild the
report. To regenerate a single document use
`generate.py --only <slug>`.
