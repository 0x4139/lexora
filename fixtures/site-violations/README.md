# Website-checks fixture: violations

Served by `tests/site_server.py` (`serve_fixture_site("site-violations")`, plain HTTP) for
`tests/test_consent.py` (CK-01–CK-08) and `tests/test_site_checks_crawl.py` (CK-09–CK-23).
`__THIRD_PARTY__` is replaced with the `fixtures/thirdparty/` origin (a different host) and
`__THIRD_PARTY_PORT__` with its port. `banner.js` is a small generic (non-CMP) banner with
deliberate violations:

- `tracker.js` in `<head>` on every page: `_ga`, local/session storage and a collector request
  before any choice (CK-01, CK-02) and after rejecting (CK-05);
- first layer offers only „Accept toate” and a small „Setări” link, no reject-all (CK-04);
- the settings layer has „Statistici” pre-ticked (CK-06); its „Refuz toate” records the refusal
  but the tracker keeps loading (CK-05);
- no way to reopen the settings after choosing (CK-07);
- no policy links in the banner (CK-08).

Accepting also loads `pixel.js` (`_fbp`). The pages add, for CK-09–CK-23:

- a stylesheet from `fonts.localhost` (mapped by the test to a US vendor) and a privacy policy that
  never mentions transfers outside the EEA (CK-09);
- no SAL pictogram, but a „Platforma SOL” link to the closed EU ODR platform (CK-10, CK-11);
- a shop („Adaugă în coș”) with no „retrageți-vă din contract aici” control and no legal-guarantee
  notice (CK-12, CK-15), and a struck-through price without the 30-day lowest price (CK-14);
- a footer with a CUI and J-number that differ from the test's ANAF data, no registered office (CK-13);
- a contact form with a pre-ticked newsletter box, a box bundling the terms with the newsletter and
  no privacy-policy link, posted over plain HTTP (CK-16, CK-17); no `/.well-known/security.txt` (CK-19);
- an image without `alt`, a low-contrast banner link, no accessibility statement (CK-20);
- an AI chat widget (`#ai-chatbot.chatbot-widget`) whose open panel never says it is an AI (CK-21);
- the cookie policy in English, `lang="en"`, with no Romanian version (CK-22);
- no terms page anywhere, and a product page whose footer has only „Contact” (CK-23).

`fixtures/site-compliant/` is the compliant twin.
