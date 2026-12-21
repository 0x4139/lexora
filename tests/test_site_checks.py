"""CK-09 … CK-23 (except CK-18/19, see test_checks.py) on synthetic crawl data (no browser)."""

from __future__ import annotations

from datetime import date

import pytest

from lexlib import a11y, checks
from lexlib.checks import consumer, identity, site

SITE = "https://magazin.ro/"
RO_TEXT = ("Această politică explică modul în care prelucrăm datele cu caracter personal ale clienților și ale "
           "vizitatorilor site-ului. Prelucrăm datele pentru a încheia contractele și pentru a răspunde "
           "solicitărilor trimise prin formularul de contact, iar datele sunt păstrate atât timp cât este necesar "
           "scopului pentru care au fost colectate. Aveți dreptul de acces, de rectificare și de ștergere a datelor "
           "dumneavoastră, precum și dreptul de a depune o plângere la autoritatea de supraveghere.")
EN_TEXT = ("This website uses cookies to improve your experience and to show you relevant offers. By continuing to "
           "browse the site you agree to the use of cookies. You can change the settings of your browser at any "
           "time to refuse cookies, but some parts of the website may not work as expected. We use analytics and "
           "advertising cookies from our partners, which may process your data for their own purposes as well.")
ADD_TO_CART = [{"text": "Adaugă în coș", "tag": "button", "href": None, "in_footer": False}]


def setup_module(_):
    checks._load_modules()


def page(path="", reason="link", **kw):
    rank = -1 if reason == "start" else 0 if reason.startswith("legal") else 9
    return {"url": SITE + path, "priority": {"rank": rank, "reason": reason}, "screenshot": f".lexora/shots/{path or 'home'}.png",
            "legal_links": [], "external_links": [], "consumer_links": [], "buttons": [], "forms": [], "images": [],
            "chat_widgets": [], "struck_prices": [], "text": "", "footer_text": "", "footer_link_count": 0, "lang": "ro",
            "h1": "", "title": "", **kw}


def run(cid, pages, signals=(), profile=None, **meta):
    m = {"start_url": SITE, "pages": pages, **meta}
    return checks.REGISTRY[cid](checks.CheckInput(m, [{"key": k, "evidence": [{"location": SITE}]} for k in signals],
                                                  profile=profile or {}))


def link(href, text="", img=None, footer=True):
    return {"href": href, "text": text, "img_src": img, "in_footer": footer}


def legal(path, text, types, footer=True):
    return {"href": SITE + path, "text": text, "types": types, "in_footer": footer}


def test_all_checks_registered():
    assert set(checks.REGISTRY) == set(checks.CATALOG)


def test_every_check_is_inconclusive_without_pages():
    for cid, fn in checks.REGISTRY.items():
        if cid in ("CK-19",):
            continue
        assert fn(checks.CheckInput({"pages": [], "probes": {}})).result == "inconclusive", cid


# --- CK-09 ------------------------------------------------------------------------------------------------

def host(name, vendor, country, passes=("pre-consent",)):
    return {"host": name, "vendor": vendor, "country": country, "category": "embeds", "pages": [SITE], "passes": list(passes)}


POLICY_NO_TRANSFER = page("politica-de-confidentialitate", "legal:privacy_policy", text=RO_TEXT)
POLICY_TRANSFER = page("politica-de-confidentialitate", "legal:privacy_policy",
                       text=RO_TEXT + " Datele pot fi transferate în SUA în baza clauzelor contractuale standard.")


@pytest.mark.parametrize("hosts,pages,expected,needle", [
    ([], [page(reason="start")], "not_applicable", "no third-party host"),
    ([host("cdn.netopia.ro", "Netopia", "RO")], [page(reason="start")], "pass", "EEA"),
    ([host("x.unknown.io", None, None)], [page(reason="start")], "inconclusive", "unknown vendor"),
    ([host("fonts.googleapis.com", "Google Fonts", "US")], [page(reason="start"), POLICY_NO_TRANSFER], "fail",
     "does not mention transfers"),
    ([host("fonts.googleapis.com", "Google Fonts", "US")], [page(reason="start"), POLICY_TRANSFER], "inconclusive",
     "mentions transfers"),
    ([host("www.google-analytics.com", "Google Analytics", "IE/US", ("accept",))], [page(reason="start")],
     "inconclusive", "no privacy policy page"),
    # a silent cookie policy is not the privacy notice: no fail until the privacy policy itself was read
    ([host("fonts.googleapis.com", "Google Fonts", "US")],
     [page(reason="start"), page("politica-cookies", "legal:cookie_policy", text=RO_TEXT)], "inconclusive",
     "cookie policy does not mention"),
])
def test_ck09(hosts, pages, expected, needle):
    r = run("CK-09", pages, third_party_hosts=hosts)
    assert r.result == expected and needle in r.summary, r.summary
    if hosts:
        assert r.evidence[0].detail["vendor"] == hosts[0]["vendor"] and "transfer" in r.evidence[0].detail


def test_ck09_marks_adequacy_and_dpf():
    r = run("CK-09", [page(reason="start")], third_party_hosts=[host("a.co", "A", "US"), host("b.co", "B", "SG")])
    transfer = {e.detail["host"]: e.detail["transfer"] for e in r.evidence}
    assert "adequacy decision if DPF-certified" in transfer["a.co"] and "no adequacy decision" in transfer["b.co"]


# --- CK-10 / CK-11 ------------------------------------------------------------------------------------------

SAL = link("https://reclamatiisal.anpc.ro/", "Soluționarea alternativă a litigiilor", SITE + "sal.png")


@pytest.mark.parametrize("pages,expected,needle", [
    ([page(reason="start", external_links=[SAL])], "pass", "start page"),
    ([page(reason="start"), page("contact", external_links=[SAL])], "inconclusive", "not on the start"),
    ([page(reason="start", external_links=[link("https://reclamatiisal.anpc.ro/", "SAL")])], "inconclusive", "text link"),
    ([page(reason="start", external_links=[link("https://anpc.ro/ce-este-sal/", "ANPC SAL", SITE + "sal.png")],
           buttons=ADD_TO_CART)], "fail", "not to https://reclamatiisal"),
    ([page(reason="start", buttons=ADD_TO_CART)], "fail", "sells to consumers"),
    ([page(reason="start", external_links=[link("https://anpc.ro/", "ANPC", SITE + "logo-anpc.png")])], "inconclusive",
     "no sign of online sales"),
])
def test_ck10(pages, expected, needle):
    r = run("CK-10", pages)
    assert r.result == expected and needle in r.summary, r.summary


def test_ck11():
    odr = link("https://ec.europa.eu/consumers/odr/main/?event=main.home2.show", "SOL")
    assert run("CK-11", [page(reason="start", external_links=[odr])]).result == "fail"
    r = run("CK-11", [page(reason="start"), page("anpc", text="Platforma SOL: https://ec.europa.eu/consumers/odr")])
    assert r.result == "fail" and r.evidence[0].detail["text_mention"]
    assert run("CK-11", [page(reason="start", external_links=[SAL])]).result == "pass"


# --- CK-12 ----------------------------------------------------------------------------------------------------

WITHDRAW = legal("retragere", "Retrageți-vă din contract aici", ["withdrawal"])


@pytest.mark.parametrize("pages,signals,expected,needle", [
    ([page(reason="start", legal_links=[WITHDRAW], buttons=ADD_TO_CART)], (), "pass", "Retrageți-vă din contract aici"),
    ([page(reason="start", buttons=[{"text": "Retrageți-vă din contract aici", "tag": "button"}])], (), "pass", "found"),
    ([page(reason="start", buttons=ADD_TO_CART, legal_links=[legal("f", "Formular de retragere", ["withdrawal"])])],
     (), "inconclusive", "Formular de retragere"),
    ([page(reason="start", buttons=ADD_TO_CART)], ("forms.login",), "inconclusive", "account area"),
    # a login link is enough to know there is an account area the crawler cannot see
    ([page(reason="start", buttons=ADD_TO_CART + [{"text": "Contul meu", "tag": "a", "href": SITE + "user/login"}])],
     (), "inconclusive", "account area"),
    ([page(reason="start", buttons=ADD_TO_CART + [{"text": "Intră în cont", "tag": "a", "href": SITE + "x"}])],
     (), "inconclusive", "account area"),
    ([page(reason="start", buttons=ADD_TO_CART)], (), "fail", "sells online"),
    ([page(reason="start")], (), "not_applicable", "no sign"),
])
def test_ck12(pages, signals, expected, needle):
    r = run("CK-12", pages, signals)
    assert r.result == expected and needle in r.summary, r.summary


def test_ck12_and_ck15_before_their_dates():
    inp = checks.CheckInput({"pages": [page(reason="start", buttons=ADD_TO_CART)]})
    assert consumer.withdrawal_function(inp, today=date(2026, 6, 1)).result == "not_applicable"
    assert consumer.guarantee_notice(inp, today=date(2026, 9, 1)).result == "not_applicable"


# --- CK-13 ----------------------------------------------------------------------------------------------------

ANAF = {"company": {"legal_name": "MAGAZIN TEST SRL", "cui": "18547291", "reg_com": "J2015001234408",
                    "address": "Str. Exemplului, nr. 10, Sector 1 Mun. București"}}
GOOD_FOOTER = ("MAGAZIN TEST S.R.L. · CUI RO18547291 · J40/1234/2015 · Sediul social: Str. Exemplului nr. 10, "
               "Sector 1, București · office@magazin-test.ro")


def test_reg_com_formats_compare():
    assert identity.same_reg("J40/1234/2015", "J2015001234408")
    assert identity.same_reg("j 40 / 1234 / 2015", "J40/1234/2015")
    assert not identity.same_reg("J40/1234/2016", "J2015001234408")
    assert not identity.same_reg("J12/1234/2015", "J2015001234408")  # other county


def test_ck13_pass_with_anaf():
    r = run("CK-13", [page(reason="start", footer_text=GOOD_FOOTER)], profile=ANAF)
    assert r.result == "pass", r.summary
    assert {e.detail["field"]: e.detail["status"] for e in r.evidence} == {
        "cui": "match", "reg_com": "match", "address": "match", "legal_name": "match", "email": "found"}


def test_ck13_reports_each_mismatch():
    footer = "Magazin Test · C.U.I. 99999990 · Nr. Reg. Com. J40/999/2010 · Adresa: Calea Victoriei 1, București"
    r = run("CK-13", [page(reason="start", footer_text=footer)], profile=ANAF)
    status = {e.detail["field"]: e.detail["status"] for e in r.evidence if e.type == "html"}
    assert r.result == "fail" and status == {"cui": "mismatch", "reg_com": "mismatch", "address": "mismatch",
                                             "legal_name": "match", "email": "missing"}
    for needle in ("CUI (site: 99999990, ANAF: 18547291)", "J40/999/2010", "registered office", "contact e-mail"):
        assert needle in r.summary


def test_ck13_without_anaf():
    assert run("CK-13", [page(reason="start", footer_text=GOOD_FOOTER)]).result == "inconclusive"
    r = run("CK-13", [page(reason="start", footer_text="Magazin Test, office@magazin-test.ro")])
    assert r.result == "fail" and "CUI" in r.summary and "trade-register" in r.summary


# --- CK-14 / CK-15 -------------------------------------------------------------------------------------------

def struck(ctx):
    return [{"text": "129 lei", "tag": "del", "class": "", "context": ctx}]


@pytest.mark.parametrize("pages,expected", [
    ([page("p", struck_prices=struck("Preț: 129 lei 99 lei Cel mai mic preț din ultimele 30 de zile: 119 lei"))], "pass"),
    ([page("p", struck_prices=struck("Preț: 129 lei 99 lei -23%"))], "fail"),
    ([page("p", text="Preț: 99 lei")], "not_applicable"),
    ([page("p", text="Despre noi")], "inconclusive"),
])
def test_ck14(pages, expected):
    assert run("CK-14", pages).result == expected


@pytest.mark.parametrize("p,expected", [
    (page("p", buttons=ADD_TO_CART, images=[{"src": "g.png", "alt": "Garanția legală de conformitate: minimum 2 ani"}]),
     "pass"),
    (page("p", buttons=ADD_TO_CART, text="Beneficiați de garanția legală de conformitate de 2 ani."), "pass"),
    (page("p", buttons=ADD_TO_CART, text="Produsele beneficiază de garanție legală."), "inconclusive"),
    (page("p", buttons=ADD_TO_CART, text="Produs bun."), "fail"),
    (page("p", text="Blog"), "not_applicable"),
])
def test_ck15(p, expected):
    assert run("CK-15", [p]).result == expected


# --- CK-16 / CK-17 --------------------------------------------------------------------------------------------

def form(boxes=(), near_links=(), near_text="", action=SITE + "contact-submit", kind="contact", action_attr=True):
    fields = [{"type": "email", "name": "email", "label": "E-mail", "checked": None}]
    fields += [{"type": "checkbox", "name": n, "label": label, "checked": c} for n, label, c in boxes]
    return {"index": 0, "id": "f", "class": "", "kind": kind, "personal_data": True, "action": action, "method": "post",
            "action_attr": action_attr, "fields": fields, "near_links": list(near_links), "near_text": near_text}


PRIVACY = {"href": SITE + "politica-de-confidentialitate", "text": "Politica de confidențialitate"}


@pytest.mark.parametrize("f,expected,needle", [
    (form([("nl", "Vreau newsletter", False)], [PRIVACY]), "pass", "privacy policy linked"),
    (form([("nl", "Vreau să primesc oferte", True)], [PRIVACY]), "fail", "pre-ticked"),
    (form([("t", "Accept termenii și condițiile și newsletterul", False)], [PRIVACY]), "fail", "bundled"),
    (form([]), "fail", "no privacy policy link"),
    (form([], near_text="Datele personale sunt prelucrate conform GDPR."), "inconclusive", "links no privacy policy"),
])
def test_ck16(f, expected, needle):
    r = run("CK-16", [page("contact", forms=[f])])
    assert r.result == expected and needle in r.summary, r.summary


def test_ck16_ignores_search_and_login_forms():
    assert run("CK-16", [page(forms=[{**form(), "kind": "search"}, {**form(), "kind": "login"}])]).result == "not_applicable"


def test_ck17():
    r = run("CK-17", [page("c", forms=[form(near_links=[PRIVACY])])])
    assert r.result == "pass" and "all first-party" in r.summary
    r = run("CK-17", [page("c", forms=[form(action="https://magazin.us21.list-manage.com/subscribe/post")])])
    assert r.result == "pass" and "Mailchimp" in r.summary and r.evidence[0].detail["destination"] == "third-party"
    r = run("CK-17", [page("c", forms=[form(action="http://magazin.ro/contact-submit")])])
    assert r.result == "fail" and "plain HTTP" in r.evidence[0].detail["issue"]
    r = run("CK-17", [{**page("c", forms=[form(action="http://magazin.ro/c", action_attr=False)]), "url": "http://magazin.ro/c"}])
    assert r.result == "fail"
    assert run("CK-17", [page()]).result == "not_applicable"


# --- CK-20 ------------------------------------------------------------------------------------------------------

def axe(*violations):
    return a11y.summarise({"violations": [{"id": i, "impact": imp, "nodes": n, "help": i} for i, imp, n in violations]})


def test_axe_summary_counts_by_impact():
    s = axe(("image-alt", "critical", 3), ("color-contrast", "serious", 5), ("label", "critical", 1))
    assert s["counts"] == {"critical": 2, "serious": 1, "moderate": 0, "minor": 0}
    assert s["nodes"]["critical"] == 4 and s["violations"][0]["impact"] == "critical"


ACC = legal("accesibilitate", "Declarație de accesibilitate", ["accessibility"])


@pytest.mark.parametrize("pages,expected,needle", [
    ([page(reason="start", accessibility=axe(), legal_links=[ACC])], "pass", "no WCAG"),
    ([page(reason="start", accessibility=axe(("image-alt", "critical", 1)), legal_links=[ACC])], "fail", "critical 1"),
    ([page(reason="start", accessibility=axe())], "fail", "no accessibility statement"),
    ([page(reason="start", accessibility={"engine": a11y.ENGINE, "error": "boom"}, legal_links=[ACC])], "inconclusive", "boom"),
    ([page(reason="start", accessibility=None, legal_links=[ACC])], "inconclusive", "not run"),
])
def test_ck20(pages, expected, needle):
    r = run("CK-20", pages)
    assert r.result == expected and needle in r.summary, r.summary


def test_ck20_evidence_has_counts_per_page():
    pages = [page(reason="start", accessibility=axe(("label", "critical", 2))), page("b", accessibility=axe())]
    ev = [e for e in run("CK-20", pages).evidence if "violations_by_impact" in e.detail]
    assert {e.location: e.detail["violations_by_impact"]["critical"] for e in ev} == {SITE: 1, SITE + "b": 0}


# --- CK-21 ------------------------------------------------------------------------------------------------------

def widget(text, cls="chatbot-widget", visible=True):
    return {"tag": "aside", "id": "chat", "class": cls, "title": "", "aria_label": "", "src": None, "visible": visible,
            "text": text}


@pytest.mark.parametrize("w,expected", [
    (widget("Asistent virtual (AI): bună, cu ce vă pot ajuta?"), "pass"),
    (widget("Bună! Sunt un chatbot. Cu ce vă pot ajuta?", cls="widget"), "pass"),
    (widget("Bună! Ai nevoie de ajutor? Scrie-ne aici și îți răspundem."), "fail"),  # Romanian „ai” is not „AI”
    (widget("Chat", visible=True), "inconclusive"),
    (widget("Bună! Ai o întrebare? Scrie-ne.", cls="live-chat"), "inconclusive"),  # human or AI: unknown
])
def test_ck21(w, expected):
    assert run("CK-21", [page(reason="start", chat_widgets=[w])]).result == expected


def test_ck21_not_applicable_without_widget():
    assert run("CK-21", [page(reason="start")]).result == "not_applicable"


# --- CK-22 ------------------------------------------------------------------------------------------------------

def test_detect_language():
    assert site.detect_language(RO_TEXT)[0] == "ro"
    assert site.detect_language(EN_TEXT)[0] == "en"
    assert site.detect_language("Politica de confidențialitate")[0] is None


@pytest.mark.parametrize("pages,expected,needle", [
    ([page("politica-de-confidentialitate", "legal:privacy_policy", text=RO_TEXT)], "pass", "Romanian"),
    ([page("politica-cookies", "legal:cookie_policy", text=EN_TEXT, lang="en")], "fail", "cookie_policy (English"),
    ([page("politica-cookies", "legal:cookie_policy", text=EN_TEXT, lang="en"),
      page("ro/politica-cookies", "legal:cookie_policy", text=RO_TEXT)], "pass", "Romanian"),
    ([page("termeni", "legal:terms", text="Termeni")], "inconclusive", "too little text"),
    ([page("despre", text=RO_TEXT)], "inconclusive", "no legal page"),
    ([page("politica-de-confidentialitate", "legal:privacy_policy", text=RO_TEXT, lang="")], "pass", "lang attribute"),
])
def test_ck22(pages, expected, needle):
    r = run("CK-22", pages)
    assert r.result == expected and needle in r.summary, r.summary


# --- CK-23 ------------------------------------------------------------------------------------------------------

FOOT = [legal("politica-de-confidentialitate", "Confidențialitate", ["privacy_policy"]),
        legal("termeni", "Termeni și condiții", ["terms"]), legal("info", "Informații companie", ["legal_notice"])]


def test_ck23_pass_and_own_page_counts():
    pages = [page(reason="start", legal_links=FOOT, footer_link_count=3, buttons=ADD_TO_CART),
             page("politica-de-confidentialitate", "legal:privacy_policy", legal_links=FOOT[1:], footer_link_count=2)]
    r = run("CK-23", pages)
    assert r.result == "pass", r.summary


def test_ck23_cui_in_footer_counts_as_identification():
    pages = [page(reason="start", legal_links=FOOT[:1], footer_link_count=1, footer_text="Magazin SRL, CUI: RO123456")]
    assert run("CK-23", pages).result == "pass"


def test_ck23_fail_lists_missing_per_page():
    pages = [page(reason="start", legal_links=FOOT, footer_link_count=3, buttons=ADD_TO_CART),
             page("produs", legal_links=FOOT[:1], footer_link_count=1)]
    r = run("CK-23", pages)
    assert r.result == "fail" and "1 of 2 pages" in r.summary
    assert r.evidence[0].location == SITE + "produs" and "terms and conditions" in r.evidence[0].detail["missing_in_footer"]


def test_ck23_no_footer_anywhere_is_inconclusive():
    assert run("CK-23", [page(reason="start")]).result == "inconclusive"
