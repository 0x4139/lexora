<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="Lexora" width="520">
  </picture>
</p>

<p align="center">
  <b>Point an AI coding agent at your codebase or website.<br>Get the Romanian &amp; EU legal documents it actually needs — as PDFs, in Romanian, with evidence.</b>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#what-you-get">Output</a> ·
  <a href="#website-checks">Website checks</a> ·
  <a href="#documents">Documents</a> ·
  <a href="spec/spec-design-lexora-mvp.md">Spec</a>
</p>

> [!NOTE]
> **Status: MVP.** Scan, crawl, ANAF lookup, assessment, intake, generation (Romanian, English on request) and PDFs work as described here — see [Agent support](#agent-support) for what has been verified in which agent, and [Known limitations](#known-limitations). Follow the [MVP epic](https://github.com/0x4139/lexora/issues/1).

> [!WARNING]
> Lexora produces **drafts for review by a qualified lawyer**, not legal advice. Every uncertain conclusion is flagged `NEEDS_LEGAL_REVIEW` and every unknown value is left as a visible `[DE COMPLETAT: …]` marker — nothing is invented.

---

## What it does

Lexora is an **agent skill** for Claude Code, Codex and Antigravity. You tell your agent "run Lexora", and it:

```mermaid
flowchart LR
    A[Codebase] --> S[Scan<br/>file:line evidence]
    B[Website URL] --> C[Crawl<br/>Morrow or headless Chromium]
    S --> I
    C --> I
    D[CUI] --> N[ANAF lookup] --> I[Intake<br/>asks only what's missing]
    I --> X[Assess all 222<br/>document types]
    X --> G[Generate<br/>Romanian templates]
    G --> P[PDFs + compliance report]
```

1. **Scans your code** (any language) for what the site does — payments, analytics, ad pixels, newsletter, accounts, AI features, user content, subscriptions… — with file:line evidence.
2. **Crawls your live site** (optional, or instead of code) with a real browser: cookies before and after consent, third-party requests, forms, existing legal pages, and [23 compliance checks](#website-checks).
3. **Identifies the company from its CUI** via the public ANAF API (name, J-number, registered office, CAEN, VAT status), then asks you in chat only what it couldn't detect — and remembers the answers.
4. **Assesses all 222 document types** in the [RO/EU inventory](docs/inventory.md): `REQUIRED`, `CONDITIONAL`, `NOT_APPLICABLE`, `NEEDS_VERIFICATION`, `ALREADY_EXISTS` or `NEEDS_LEGAL_REVIEW` — each with a reason, evidence and legal basis.
5. **Generates only what applies**, in Romanian (English on request), from templates built on current law (Legea 219/2026 cookie rules, the 2026 withdrawal button, ANPC Ordinul 270/2026, AI Act art. 50…).
6. **Renders PDFs**: one per document, a bundle, and a compliance report.

## Requirements

| | |
|---|---|
| **An agent** | [Claude Code](https://claude.com/claude-code), [Codex CLI](https://developers.openai.com/codex), or [Antigravity](https://antigravity.google) (best-effort) |
| **uv** | Runs the helper scripts with their dependencies, no virtualenv to manage — [install uv](https://docs.astral.sh/uv/getting-started/installation/) |
| **Pango** | Needed by WeasyPrint for PDF rendering — macOS `brew install pango`, Debian/Ubuntu `sudo apt install libpango-1.0-0 libpangoft2-1.0-0`, Arch `sudo pacman -S pango` |
| **Morrow** *(optional)* | Persistent, fingerprint-resistant browser for crawling sites with bot protection — [jekyo/morrow](https://github.com/jekyo/morrow). Without it, Lexora uses a local headless Chromium. |

## Install

One line, for every agent at once (needs `git`; Lexora's scripts run with [`uv`](https://docs.astral.sh/uv/)):

```bash
curl -fsSL https://raw.githubusercontent.com/0x4139/lexora/main/install.sh | bash
```

The repository **is** the skill (`SKILL.md` at the root). The installer clones it to `~/.local/share/lexora` and links it into the skills folders agents read; re-run it to update (`git pull`). It never replaces a folder it did not create.

| Agent | Skills folder linked | Status |
|---|---|---|
| Claude Code | `~/.claude/skills/lexora` | verified end to end |
| Codex CLI | `~/.agents/skills/lexora` | skill discovery verified |
| Gemini CLI, Cursor, OpenCode, Droid, Pi | `~/.agents/skills/lexora` (the shared folder they read) | documented path, not verified |
| Antigravity | `~/.gemini/config/skills/lexora` (only if `~/.gemini` exists) | documented path, not verified |

**Just this project** (commit it so your team gets it too): `.agents/skills/lexora`, with `.claude/skills/lexora` linked to it.

```bash
curl -fsSL https://raw.githubusercontent.com/0x4139/lexora/main/install.sh | bash -s -- --project
```

<details>
<summary>Manual install (one agent, no script)</summary>

```bash
git clone https://github.com/0x4139/lexora ~/.claude/skills/lexora          # Claude Code
git clone https://github.com/0x4139/lexora ~/.agents/skills/lexora          # Codex, Gemini CLI, Cursor, OpenCode…
git clone https://github.com/0x4139/lexora ~/.gemini/config/skills/lexora   # Antigravity
```

Codex also still reads `~/.codex/skills/`; Gemini CLI also `~/.gemini/skills/`; Cursor also `~/.cursor/skills/`.
</details>

**For the local-Chromium crawler fallback** (one-time):

```bash
uvx --from 'playwright==1.60.*' playwright install chromium
```

### Optional: Morrow for crawling

```bash
docker run -d --name morrow -e MORROW_API_KEY=change-me \
  -v morrow-data:/data -p 3000:3000 ghcr.io/jekyo/morrow:latest

export MORROW_URL=http://localhost:3000
export MORROW_API_KEY=change-me
export MORROW_PROXY=http://user:pass@ro.proxy.example:8000   # optional: Romanian/EU exit IP
```

Lexora creates a fresh profile per crawl (`lexora-<domain>-<timestamp>`, locale `ro-RO`, timezone `Europe/Bucharest`) and deletes it afterwards, so remembered consent never skews results. If `MORROW_URL` is set but unreachable, Lexora tells you instead of starting containers itself. Morrow is worth it for shops behind bot protection: in testing, a large Romanian retailer answered local headless Chromium with HTTP 410 and served the same pages normally through Morrow.

## Usage

Open your agent and ask in plain language. Lexora triggers on requests about legal documents, GDPR, cookie policies, terms and conditions, ANPC or compliance for Romanian/EU sites.

### A local codebase

From the project's root:

```text
> Run Lexora on this codebase. Our CUI is 12345678.
```

The agent scans the code, confirms the ANAF data with you, asks a few questions (B2C or B2B? return period? DPO? contact for privacy requests?), then writes everything to `./legal/`.

### A live website (no code needed)

From any folder — outputs go to `./legal/`:

```text
> Use Lexora to generate the legal documents for https://magazin-exemplu.ro, CUI 12345678.
```

Works for WordPress, Shopify, Wix or any site you don't have source for. The crawl stays on the same domain, visits at most 30 pages (legal, contact, signup, cart and checkout pages first), respects `robots.txt`, and never submits a form or places an order.

### Both

```text
> Run Lexora on this repo and also crawl the production site https://magazin-exemplu.ro. CUI 12345678.
```

Static and runtime evidence are merged: e.g. the code shows Stripe and Mailchimp, the crawl shows Meta Pixel firing before consent.

### More examples

```text
> Run Lexora again — we added a newsletter and an AI chat assistant.
> Lexora: regenerate only the privacy policy and cookie policy.
> Lexora: also produce English versions.
> Lexora: just run the website checks on https://magazin-exemplu.ro, don't generate documents.
> Lexora: crawl with --keep-profile so I can inspect the Morrow profile afterwards.
```

Re-runs reuse `legal/profile.yaml`, so you're only asked about what changed.

### Running the steps by hand

Every stage is a standalone script you can run with `uv` (the agent uses the same ones). `$LEXORA` is where you cloned the repo. Each prints JSON on stdout; `12345678` stands for your CUI (the check digit is verified before ANAF is called).

```bash
uv run $LEXORA/scripts/anaf.py 12345678                      # company identity → legal/profile.yaml
uv run $LEXORA/scripts/scan_code.py .                        # → legal/.lexora/signals.code.json
uv run $LEXORA/scripts/crawl.py https://magazin-exemplu.ro   # → legal/.lexora/signals.web.json + checks.json
uv run $LEXORA/scripts/assess.py                             # → legal/.lexora/assessment.json
uv run $LEXORA/scripts/intake.py                             # → the questions still open, grouped
uv run $LEXORA/scripts/profile_set.py business.b2c=true contact.email=office@magazin-exemplu.ro
uv run $LEXORA/scripts/generate.py --lang ro                 # → legal/md/*.md (--only privacy-policy,… for a subset)
uv run $LEXORA/scripts/render.py                             # → legal/*.pdf + legal/all-documents.pdf
uv run $LEXORA/scripts/report.py                             # → legal/compliance-report.pdf
```

English versions (on request) are translated from the generated Romanian documents by the agent;
the scripts around that translation are deterministic:

```bash
uv run $LEXORA/scripts/generate.py --lang en                 # = translate.py prepare → legal/.lexora/translate.en.json
#   … the agent writes legal/md/en/<slug>.md for each job …
uv run $LEXORA/scripts/translate.py check                    # validates them, records them in generated.json
uv run $LEXORA/scripts/render.py                             # → legal/privacy-policy.pdf, … + legal/all-documents-en.pdf
```

`check` rejects a translation that fills, drops or translates a `[DE COMPLETAT: …]` marker, lacks the
notice that the Romanian version prevails (for consumers in Romania), cites a Romanian act without its
official Romanian name and an English gloss on first use (`Legea nr. 365/2002 (Law no. 365/2002 on
electronic commerce)`), changes the headings or tables, or leaves passages in Romanian.

Useful crawl flags: `--max-pages 30`, `--keep-profile`, `--browser morrow|chromium`, `--checks-only`, `--no-axe`, `--recheck` (re-run the checks on the saved crawl without visiting the site, e.g. after `anaf.py`), `--delay 0.5`, `--consent-pages 10`.

Run-time templates (documents with no bundled template that the agent adapted from online sources, cached in `legal/.lexora/templates/`) are validated with:

```bash
uv run $LEXORA/scripts/template_check.py                     # the project's cache; --bundled adds templates/ro/
```

## What you get

```text
legal/
├── compliance-report.pdf        # all 222 types: status, reason, evidence, legal basis
│                                # + website checks + every [DE COMPLETAT] gap
├── all-documents.pdf            # cover page + contents + every generated document
├── all-documents-en.pdf         # the same in English (only if English was requested)
├── politica-de-confidentialitate.pdf
├── politica-de-cookie-uri.pdf
├── termeni-si-conditii-de-vanzare.pdf
├── formular-standard-de-retragere.pdf
├── …                            # one PDF per generated document
├── privacy-policy.pdf, …        # English versions, named in English (only if requested)
├── security.txt                 # with the vulnerability disclosure policy: publish at /.well-known/security.txt
├── md/                          # Markdown sources — publish them as web pages (md/en/: English)
├── profile.yaml                 # your answers + ANAF data; commit it
└── .lexora/                     # signals, checks, assessment, screenshots, run-time template cache
```

Every fact in the report is labelled **observed** (scan/crawl), **user-provided** or **assumption**. Example report lines (simplified):

```text
REQUIRED          068 Standard Withdrawal Form
                  B2C sales of physical goods (observed: Stripe checkout, src/checkout/Pay.tsx:42;
                  user-provided: business.b2c = true) — OUG 34/2014 art. 6 alin. (1) lit. h), Anexa B
NOT_APPLICABLE    126 Marketplace Terms and Conditions
                  No third-party sellers detected; user-provided: business.marketplace = false
FAIL  CK-05       Reject doesn't work — _fbp, _ga set after clicking "Refuz toate" on /
                  (screenshot .lexora/shots/home-reject.png) — Legea 506/2004 art. 4 alin. (5)
```

## Website checks

When a URL is given, Lexora loads each priority page three times in fresh browser contexts — **before consent**, after **reject all**, after **accept all** — and reports each check as `pass`, `fail`, `inconclusive` or `not_applicable` with evidence. Heuristic checks say `inconclusive` rather than guess.

| ID | Check | Basis |
|---|---|---|
| CK-01 | Non-essential cookies / storage set before consent | Legea 506/2004 art. 4 (5) |
| CK-02 | Tracking / ad requests before consent | Legea 506/2004 art. 4 (5); GDPR art. 6 |
| CK-03 | Consent banner present when needed | Legea 506/2004 art. 4 |
| CK-04 | "Refuz toate" on the first layer, as prominent as "Accept toate" | Legea 219/2026; EDPB banner taskforce |
| CK-05 | Reject actually works | Legea 506/2004 art. 4 (5) |
| CK-06 | No pre-ticked categories | Legea 219/2026; GDPR art. 7 |
| CK-07 | Consent settings can be reopened on every page | GDPR art. 7(3) |
| CK-08 | Cookie & privacy policy linked from banner and footer | GDPR art. 13 |
| CK-09 | Third-party hosts → vendor & country; transfers outside the EEA | GDPR art. 13, 44–49 |
| CK-10 | SAL pictogram linking to reclamatiisal.anpc.ro | OG 38/2015; Ordinul ANPC 449/2022, 270/2026 |
| CK-11 | No stale SOL/ODR link (platform closed 20.07.2025) | Reg. (EU) 2024/3228 |
| CK-12 | „Retrageți-vă din contract aici” withdrawal function | OUG 34/2014 art. 11^1 |
| CK-13 | Company identification present and matching ANAF | Legea 365/2002 art. 5 |
| CK-14 | Price reductions show the 30-day prior lowest price | HG 947/2000 art. 4^1 |
| CK-15 | EU harmonised legal-guarantee notice (shops) | Reg. (EU) 2025/1960 |
| CK-16 | Forms: privacy notice nearby, no pre-ticked marketing consent | GDPR art. 7, 13; Legea 506/2004 art. 12 |
| CK-17 | Forms posted over HTTPS, and to which host | GDPR art. 28, 32 |
| CK-18 | HTTPS, HSTS, no mixed content | GDPR art. 32 |
| CK-19 | Valid, unexpired `/.well-known/security.txt` | RFC 9116 |
| CK-20 | Accessibility scan (axe-core, WCAG 2.1 AA) + statement linked | Legea 232/2022 |
| CK-21 | AI chatbot discloses it's an AI | AI Act art. 50(1) |
| CK-22 | Legal pages in Romanian | Legea 500/2004 |
| CK-23 | Legal pages linked from every footer | Legea 365/2002 art. 5 |

The crawler never logs in, submits a form or goes through checkout, so anything only reachable there (e.g. a withdrawal button inside the account area) comes back `inconclusive`. CK-13 compares the site with the ANAF data in `legal/profile.yaml`: look the company up first, or re-run the checks on the saved crawl with `crawl.py --recheck`. CK-20 runs the bundled [axe-core](https://github.com/dequelabs/axe-core) (MPL-2.0) in each page (`--no-axe` skips it); automated rules catch only part of WCAG. The compliance report lists the checks grouped by result, with evidence, legal basis and screenshots.

## Documents

Generated when applicable. Each template lists its sources, a mandatory-element checklist and open legal points in [`templates/sources/`](templates/sources/).

| Public | Internal (GDPR) |
|---|---|
| Informații de identificare (legal notice) · Termeni și condiții · Termeni de vânzare · Informații privind dreptul de retragere · Formular de retragere · Retur și rambursare · Livrare · Garanția legală de conformitate · Soluționarea reclamațiilor (ANPC/SAL) · Politica de confidențialitate · Politica de cookie-uri · Notă newsletter · Termeni SaaS · Utilizare acceptabilă · Termeni abonament · Declarație de accesibilitate · Transparență AI · Divulgarea vulnerabilităților + `security.txt` | Registrul activităților de prelucrare (ROPA) · Procedura incidente de securitate + registru · Procedura cereri persoane vizate (DSAR) · Politica și calendarul de retenție · Acord de prelucrare a datelor (DPA, clauzele UE 2021/915) |

Also bundled: a review & moderation policy and platform (P2B) business terms. The other ~190 inventory entries get a status in the report; for applicable ones without a bundled template, the agent can find one online during the run, adapt it and cache it in `legal/.lexora/templates/` (flagged for legal review, checked with `template_check.py`).

## Configuration

| Variable | Purpose |
|---|---|
| `MORROW_URL` | Morrow base URL, e.g. `http://localhost:3000`. Unset → local headless Chromium. |
| `MORROW_API_KEY` | Morrow API key. |
| `MORROW_PROXY` | Optional proxy for the crawl profile; use a Romanian/EU exit. The report warns if the exit IP is outside the EU. |
| `LEXORA_GEOIP_URL` | Where the crawl looks up its exit-IP country, through the crawl browser (default `https://api.country.is/`, then `https://ipapi.co/json/`; comma-separated list). `off` disables the lookup. With `MORROW_PROXY`, Morrow's proxy check supplies the country instead. |
| `LEXORA_CHROMIUM` | Path to a system Chromium/Chrome for the local crawler, instead of Playwright's build. |

## Repository layout

```text
SKILL.md            # the workflow the agent follows
install.sh          # one-line installer (links the clone into agents' skills folders)
scripts/            # anaf, scan_code, crawl, assess, intake, profile_set, generate, translate,
                    # render, report, template_check (uv, PEP 723)
catalog/            # 222-entry inventory, applicability rules, field registry, EN glossary
templates/ro/       # Romanian Jinja2 templates
templates/sources/  # sources + legal checklists per template
templates/CONVENTIONS.md
docs/inventory.md   # the RO/EU document inventory
spec/               # MVP spec
fixtures/, tests/   # fixture codebases and sites; `uv run pytest`
assets/             # logo
```

Tests: `uv run pytest` (headless Chromium tests skip without a browser). Opt-in: `LEXORA_LIVE=1 uv run pytest -m live` calls the real ANAF API; `MORROW_URL=… MORROW_API_KEY=… uv run pytest -m morrow` crawls through a Morrow started on the host network (see `tests/test_crawl_morrow.py`).

## Contributing templates

Read [`templates/CONVENTIONS.md`](templates/CONVENTIONS.md): Romanian with comma-below diacritics (ș ț), Jinja2 placeholders from the shared vocabulary only, front matter with `inventory_ids`, `legal_basis` and `sources`, and a matching `templates/sources/<slug>.md` with the mandatory-element checklist.

## Agent support

| Agent | Status |
|---|---|
| Claude Code | **Verified end to end** (2.1.x, headless `claude -p`, skill in `.claude/skills/` as a symlink to `.agents/skills/lexora`): scan → ANAF → assess → intake → generate → PDFs → compliance report on the fixture shop. |
| Codex CLI | **Skill discovery verified** (0.177: lists `lexora` from the project's `.agents/skills/`, also through a symlink; also reads `~/.agents/skills/` and `~/.codex/skills/`). A full headless run (`codex exec`) has not been done yet. |
| Antigravity | **Not verified end to end** (not installed on the test machine). Its [docs](https://antigravity.google/docs/skills) list `<workspace>/.agents/skills/` and the global `~/.gemini/config/skills/` (the App and CLI also read `~/.agents/skills/`). |

## Known limitations

Found when crawling real Romanian shops:

- **Bot protection.** Some shops refuse local headless Chromium outright (the crawl then says `no page could be crawled`); use [Morrow](#optional-morrow-for-crawling).
- **A crawl is a sample.** With `--max-pages 10` the privacy policy, a product page or the guarantee page may not be among the pages visited; checks that depend on them say `inconclusive` rather than guess, so prefer the default 30 pages.
- **CK-14** fails a struck-through price when no „cel mai mic preț din ultimele 30 de zile” wording is found next to it; it cannot see whether the struck price *is* that lowest price.
- **Partial answers, partial bundle.** While a question such as `business.b2c` is open, documents that depend on it are not generated, and a generated document may still refer to one of them (e.g. returns → legal guarantee).

## Not yet covered

Judging the *text* of your existing legal pages, tracking law changes automatically, NIS2/DORA/ISMS programmes, and anything behind a login or checkout. See the [roadmap issues](https://github.com/0x4139/lexora/issues).
