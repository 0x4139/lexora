# Website-checks fixture: late banner

Served by `tests/site_server.py` (`serve_fixture_site("site-late-banner")`) for `tests/test_consent.py`.
Many real consent banners are injected by script some time after the page's `load` event, and their
buttons only start working once the consent script has bound its handlers. `banner.js` does both:
the banner appears 1.5 s after load and its „Accept toate” / „Refuz toate” buttons do nothing for
another second. The crawler must still find the banner and its choices must still stick.
