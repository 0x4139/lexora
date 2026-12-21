# Consent fixture: compliant twin

The compliant twin of `fixtures/site-violations/` (same pages, same third party). `banner.js`:

- loads nothing non-essential before a choice (only the server's `PHPSESSID`);
- first layer: „Refuz toate”, „Accept toate” and „Setări”, same size and style;
- links to the cookie and privacy policies in the banner (and the footer);
- settings layer: „Strict necesare” ticked and disabled, preferences / statistics / marketing unticked;
- „Refuz toate” really refuses; „Accept toate” loads `tracker.js` (`_ga`, statistici), `pixel.js`
  (`_fbp`, marketing) and sets `pll_language` (preferințe) and `fixture_ab` (in no table: its
  category must stay unknown);
- „Setări cookie-uri” in every footer reopens the banner.
