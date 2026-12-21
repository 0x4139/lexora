"""Crawl rules without a browser: ordering, guards, legal pages, cookies, hosts, forms."""

import pytest

import crawl
from lexlib import browser, legal_pages, web_rules


@pytest.mark.parametrize("text,url,reason", [
    ("Politica de confidențialitate", "https://s.ro/p", "legal:privacy_policy"),
    ("Privacy Policy", "https://s.ro/privacy", "legal:privacy_policy"),
    ("", "https://s.ro/termeni-si-conditii", "legal:terms"),
    ("Contactează-ne", "https://s.ro/x", "contact"),
    ("Creează cont", "https://s.ro/x", "signup"),
    ("Sign up", "https://s.ro/x", "signup"),
    ("Coșul meu", "https://s.ro/x", "cart"),
    ("Cart", "https://s.ro/x", "cart"),
    ("Finalizează comanda", "https://s.ro/x", "checkout"),
    ("", "https://s.ro/checkout", "checkout"),
    ("Blog", "https://s.ro/blog", "link"),
])
def test_link_rank(text, url, reason):
    assert crawl.link_rank(text, url, in_footer=False)[1] == reason


def test_footer_links_rank_right_after_legal():
    assert crawl.link_rank("Despre noi", "https://s.ro/despre", in_footer=True) == (web_rules.RANK_FOOTER, "footer")
    assert crawl.link_rank("Cookies", "https://s.ro/c", in_footer=True)[0] == web_rules.RANK_LEGAL


@pytest.mark.parametrize("texts,expected", [
    (["Politica de utilizare cookie-uri"], ["cookie_policy"]),
    (["Termeni și condiții de vânzare"], ["terms_of_sale"]),
    (["Terms of Sale"], ["terms_of_sale"]),
    (["Termeni și condiții"], ["terms"]),
    (["Terms of Service"], ["terms"]),
    (["Politica de retur"], ["returns"]),
    (["Returns & refunds"], ["returns"]),
    (["Formular de retragere"], ["withdrawal"]),
    (["Livrare și transport"], ["shipping"]),
    (["Garanție"], ["warranty"]),
    (["Informații despre companie"], ["legal_notice"]),
    (["Impressum"], ["legal_notice"]),
    (["ANPC"], ["anpc"]),
    (["Soluționarea alternativă a litigiilor"], ["anpc"]),
    (["Declarație de accesibilitate"], ["accessibility"]),
    (["Accessibility statement"], ["accessibility"]),
    (["/politica-de-confidentialitate"], ["privacy_policy"]),
    (["Produse"], []),
    (["Despre noi"], []),
])
def test_legal_page_classification(texts, expected):
    assert legal_pages.classify(*texts) == expected


def test_legal_page_types_point_at_bundled_templates():
    from lexlib import TEMPLATES_DIR
    for name, spec in legal_pages.LEGAL_PAGE_TYPES.items():
        assert (TEMPLATES_DIR / f"{spec.template}.md").exists(), name


@pytest.mark.parametrize("url", [
    "https://s.ro/?add-to-cart=12", "https://s.ro/cart/add/5", "https://s.ro/cos/adauga-in-cos/3",
    "https://s.ro/logout", "https://s.ro/account/sign-out", "https://s.ro/x?action=remove",
])
def test_unsafe_urls_never_followed(url):
    assert web_rules.UNSAFE_URL.search(url)


def test_safe_urls_followed():
    for url in ["https://s.ro/cos", "https://s.ro/checkout", "https://s.ro/cart", "https://s.ro/contul-meu"]:
        assert not web_rules.UNSAFE_URL.search(url)


def test_host_lookup_matches_parent_domains():
    assert web_rules.lookup_host("region1.google-analytics.com").key == "analytics.google_analytics"
    assert web_rules.lookup_host("connect.facebook.net").key == "advertising.meta_pixel"
    assert web_rules.lookup_host("stats.g.doubleclick.net").category == "advertising"
    assert web_rules.lookup_host("cdn.example.org") is None


def test_cookie_classification():
    assert web_rules.classify_cookie("_ga_ABC123", "magazin.ro", True)[0] == "analytics"
    assert web_rules.classify_cookie("_fbp", ".magazin.ro", True)[1].key == "advertising.meta_pixel"
    assert web_rules.classify_cookie("PHPSESSID", "magazin.ro", True) == ("necessary", None)
    assert web_rules.classify_cookie("xyz", ".doubleclick.net", False)[0] == "advertising"
    assert web_rules.classify_cookie("pref", "magazin.ro", True) == ("unclassified", None)


def _form(fields, **kw):
    return {"fields": [dict(zip(("type", "name", "label"), f)) for f in fields], **kw}


def test_form_classification():
    contact = _form([("text", "name", "Nume"), ("email", "email", ""), ("textarea", "msg", ""),
                     ("checkbox", "newsletter", "Vreau newsletter")])
    assert web_rules.classify_form(contact, "https://s.ro/contact") == ("contact", True)
    news = _form([("email", "email", "")], submit_texts=["Abonează-te"])
    assert web_rules.classify_form(news, "https://s.ro/") == ("newsletter", True)
    assert web_rules.classify_form(_form([("search", "q", "")]), "https://s.ro/")[0] == "search"
    assert web_rules.classify_form(_form([("text", "s", "")]), "https://s.ro/")[0] == "search"
    login = _form([("email", "email", ""), ("password", "pass", "")], submit_texts=["Autentificare"])
    assert web_rules.classify_form(login, "https://s.ro/cont")[0] == "login"
    reg = _form([("email", "email", ""), ("password", "p1", ""), ("password", "p2", "")])
    assert web_rules.classify_form(reg, "https://s.ro/")[0] == "registration"
    qty = _form([("hidden", "product", ""), ("number", "qty", "")])
    assert web_rules.classify_form(qty, "https://s.ro/cos") == ("other", False)


def test_normalize_url():
    assert crawl.normalize_url("HTTPS://Www.Site.RO:443#top") == "https://www.site.ro/"
    assert crawl.normalize_url("http://site.ro:8080/a?b=1#c") == "http://site.ro:8080/a?b=1"


def test_unknown_backend_and_missing_chromium(monkeypatch):
    with pytest.raises(browser.BrowserUnavailable):
        with browser.open_browser("nope"):
            pass
    monkeypatch.setenv("LEXORA_CHROMIUM", "/definitely/not/here")
    assert browser.find_system_chromium() is None
    assert "playwright install chromium" in browser.INSTALL_HINT


def test_camel_case_paths_and_query_links():
    assert legal_pages.classify("/informatiiUtile/termeniSiConditii") == ["terms"]
    assert legal_pages.classify("/info/protectiaDatelorGDPR") == ["privacy_policy"]
    # shop filters: link text with a query string only counts in the footer
    assert crawl.link_legal_types("Livrare în 2-4 săptămâni", "https://s.ro/carti?livrare=2-4", False) == []
    assert crawl.link_legal_types("Livrare", "https://s.ro/carti?livrare=2-4", True) == ["shipping"]
    assert crawl.link_legal_types("Politica de confidențialitate", "https://s.ro/?page_id=3", True) == ["privacy_policy"]


def test_subdomains_are_first_party_for_requests():
    assert web_rules.first_party("cdn4.magazin.ro", "www.magazin.ro")
    assert web_rules.first_party("magazin.ro", "www.magazin.ro")
    assert not web_rules.first_party("magazin.ro.evil.com", "magazin.ro")
    assert not web_rules.first_party("localhost", "127.0.0.1")


def test_newsletter_form_with_captcha_textarea():
    # reCAPTCHA adds a hidden <textarea name="g-recaptcha-response">: still a newsletter form, not a contact form
    form = _form([("text", "name", "Nume și prenume"), ("email", "email", "Email"),
                  ("textarea", "g-recaptcha-response", "")], submit_texts=["Mă abonez!"],
                 action="https://s.ro/newsletter-subscribe-widget")
    assert web_rules.classify_form(form, "https://s.ro/") == ("newsletter", True)


def test_newsletter_form_with_honeypots():
    form = _form([("text", "nameivys", "Nume"), ("email", "emailivys", ""), ("hidden", "list_id", ""),
                  ("text", "name", ""), ("email", "email", "")], submit_texts=["Mă abonez"])
    assert web_rules.classify_form(form, "https://s.ro/lp/livrare")[0] == "newsletter"
