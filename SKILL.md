---
name: lexora
description: Generate the Romanian / EU legal documents a website needs (legal notice / informații despre companie, and — as the MVP grows — privacy and cookie policies, terms and conditions, ANPC/withdrawal information, DPA, ROPA…) from what its codebase or live site actually does, as PDFs in Romanian. Use when the user asks for legal documents, GDPR / cookie compliance, termeni și condiții, politica de confidențialitate, ANPC, or "run Lexora" for a Romanian or EU site, codebase or URL, usually with a company CUI.
---

# Lexora

Lexora turns evidence about a website into Romanian legal documents. You (the agent) drive
a pipeline of small scripts; every stage writes a file under the target project's `legal/`
folder, so any stage can be re-run on its own.

**Status (MVP in progress).** Available now: code scan, ANAF company lookup, the intake
interview for every template field (`intake.py`), profile answers, generation and PDF
rendering of the **Legal Notice** (`legal-notice`). Coming next (see issues on
github.com/0x4139/lexora): assessment of all 222 document types, website crawl, the other
22 templates. If the user asks for something not yet available, say so plainly and do what
is available.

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
   URL, or both. Website crawling is not available yet: if only a URL is given, say so and
   continue with company data and the questions below.
2. **Scan the codebase** (when there is one):
   `uv run "$LEXORA/scripts/scan_code.py" .`
   Summarise the signals for the user (e.g. "contact form in app/contact/page.tsx:5,
   Stripe payments, Google Analytics").
3. **Identify the company.** Ask for the CUI if not given, then:
   `uv run "$LEXORA/scripts/anaf.py" <CUI>`
   Show the result as a short table (denumire, CUI, Reg. Com., sediu social, CAEN, TVA) and
   ask the user to confirm. Relay any `warnings` (inactive / deregistered company). If the
   user corrects something, store the correction with `profile_set.py` (step 4) — it is
   never overwritten by later ANAF lookups. On an `error`, show it and ask for the CUI again.
4. **Ask only for what is missing.** Run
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
5. **Generate:** `uv run "$LEXORA/scripts/generate.py"` (all available documents) or
   `--only legal-notice`.
6. **Render PDFs:** `uv run "$LEXORA/scripts/render.py"`.
7. **Report.** List the PDFs written (full paths), the remaining `[DE COMPLETAT]` gaps per
   document, and remind the user the documents are drafts for legal review. `legal/profile.yaml`
   holds their answers — suggest committing it so the next run doesn't ask again.

## Re-runs

`legal/profile.yaml` persists answers and ANAF data. On a re-run, re-scan, run `intake.py`
(it asks only about new gaps, e.g. the newsletter questions when the scan now finds a
newsletter form), regenerate and re-render. To regenerate a single document use
`generate.py --only <slug>`.
