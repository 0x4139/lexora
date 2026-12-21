# Consent fixture: violations

Served by `tests/site_server.py` (`serve_fixture_site("site-violations")`) for `tests/test_consent.py`.
`__THIRD_PARTY__` is replaced with the `fixtures/thirdparty/` origin (a different host).
`banner.js` is a small generic (non-CMP) banner with deliberate violations:

- `tracker.js` in `<head>` on every page: `_ga`, local/session storage and a collector request
  before any choice (CK-01, CK-02) and after rejecting (CK-05);
- first layer offers only „Accept toate” and a small „Setări” link, no reject-all (CK-04);
- the settings layer has „Statistici” pre-ticked (CK-06); its „Refuz toate” records the refusal
  but the tracker keeps loading (CK-05);
- no way to reopen the settings after choosing (CK-07);
- no policy links in the banner (CK-08).

Accepting also loads `pixel.js` (`_fbp`). `fixtures/site-compliant/` is the compliant twin.
