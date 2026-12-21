# Crawl fixture site

A tiny static shop used by `tests/test_crawl.py`, served by a test-local `http.server`
on `127.0.0.1`. `__THIRD_PARTY__` in HTML is replaced at serve time with the origin of a
second server on `localhost` (a different host, so it counts as third-party) that serves
`fixtures/thirdparty/`. No page here is ever fetched from the internet.

- footer legal links (terms, privacy, cookies, returns, ANPC, company info) + contact
- contact form (POST, pre-ticked newsletter box), footer newsletter form, account and checkout forms
- `/privat/` disallowed by robots.txt, an add-to-cart link that must never be followed
- 12 product pages + 3 blog posts, so a small `--max-pages` cuts the crawl
- `/.well-known/security.txt` (valid fields, but served over plain HTTP)
