# Website-checks fixture: compliant twin

The compliant twin of `fixtures/site-violations/` (same third party). `tests/test_consent.py` serves
it over HTTP for CK-01–CK-08; `tests/test_site_checks_crawl.py` serves it over HTTPS with HSTS
(`serve_fixture_site("site-compliant", https=True)`, test-only certificate in `tests/data/`) and
expects every one of CK-09–CK-23 to pass. `banner.js`:

- loads nothing non-essential before a choice (only the server's `PHPSESSID`);
- first layer: „Refuz toate”, „Accept toate” and „Setări”, same size and style;
- links to the cookie and privacy policies in the banner (and the footer);
- settings layer: „Strict necesare” ticked and disabled, preferences / statistics / marketing unticked;
- „Refuz toate” really refuses; „Accept toate” loads `tracker.js` (`_ga`, statistici), `pixel.js`
  (`_fbp`, marketing) and sets `pll_language` (preferințe) and `fixture_ab` (in no table: its
  category must stay unknown);
- „Setări cookie-uri” in every footer reopens the banner.

Every page's footer links the terms, privacy and cookie policies, the accessibility statement and
„Retrageți-vă din contract aici”, shows the SAL pictogram linking to https://reclamatiisal.anpc.ro
and the company identification (MAGAZIN TEST S.R.L., a fictitious company: its CUI 18547291
deliberately fails the checksum, so it belongs to no real company). The product page shows the
30-day lowest price next to the struck-through price and the legal-guarantee notice; the contact
and withdrawal forms link the privacy policy and leave the newsletter box unticked; the home page
has an AI chat widget that says it is an AI; all legal pages are in Romanian;
`/.well-known/security.txt` is valid.
