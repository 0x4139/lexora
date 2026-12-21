---
name: lexora
description: Generate the Romanian / EU legal documents a website needs (legal notice / informații despre companie, and — as the MVP grows — privacy and cookie policies, terms and conditions, ANPC/withdrawal information, DPA, ROPA…) from what its codebase or live site actually does, as PDFs in Romanian. Use when the user asks for legal documents, GDPR / cookie compliance, termeni și condiții, politica de confidențialitate, ANPC, or "run Lexora" for a Romanian or EU site, codebase or URL, usually with a company CUI.
---

# Lexora

Lexora turns evidence about a website into Romanian legal documents. You (the agent) drive
a pipeline of small scripts; every stage writes a file under the target project's `legal/`
folder, so any stage can be re-run on its own.

**Status (MVP in progress).** Available now: code scan, ANAF company lookup, profile answers,
assessment of all 222 document types with the compliance report, generation and PDF
rendering of the **Legal Notice** (`legal-notice`). Coming next (see issues on
github.com/0x4139/lexora): intake questions, website crawl, the other 22 templates. If the user asks for something not yet
available, say so plainly and do what is available.

## Ground rules

- **Never invent facts.** Company data comes from ANAF or the user. Anything unknown stays a
  visible `[DE COMPLETAT: <field>]` marker in the document. Do not "fill in" plausible values.
- **Label provenance.** Values from scans are `observed`, from ANAF `observed:anaf`, from
  the user `user-provided`, anything you infer `assumption` (only when the user agrees).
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
4. **Ask only for what is missing.** Run the generator once, read the `gaps` it reports, and
   ask the user for those values in one grouped message (e.g. site URL, public e-mail,
   phone, share capital). Store answers with:
   `uv run "$LEXORA/scripts/profile_set.py" site.url=https://exemplu.ro contact.email=office@exemplu.ro company.share_capital="200 lei"`
   Field names are the placeholders in `$LEXORA/templates/CONVENTIONS.md`. If the user
   doesn't know a value, leave it — the marker stays in the document.
5. **Assess all 222 document types:** `uv run "$LEXORA/scripts/assess.py"`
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

`legal/profile.yaml` persists answers, ANAF data and escalations. On a re-run, re-scan, skip
questions already answered, re-assess, regenerate, re-render and rebuild the report. To regenerate a single document use
`generate.py --only <slug>`.
