---
slug: legal-notice
title: Informații despre companie
inventory_ids: ["003", "004", "005"]
document_type: public
legal_basis: ["Legea 365/2002 art. 5", "Legea 31/1990 art. 74 alin. (1), (3) și (5)", "OUG 34/2014 art. 6 alin. (1) lit. b)-d)", "OG 38/2015 art. 19", "Ordinul ANPC nr. 449/2022 art. 2 (modificat prin Ordinul ANPC nr. 270/2026)", "Regulamentul (UE) 2022/2065 (DSA) art. 11 și 12", "Regulamentul (UE) 2016/679 (GDPR) art. 13 alin. (1) lit. a) și b)"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/37075
    retrieved: 2026-12-21
    used_for: lista informațiilor generale obligatorii (art. 5 alin. (1) lit. a)-j)), condiția de afișare clară, vizibilă și permanentă (alin. (2)) și obligația de actualizare (alin. (3), introdus prin Legea 50/2024)
  - url: https://legeaz.net/legea-31-1990/art-74
    retrieved: 2026-12-21
    used_for: art. 74 din Legea 31/1990 - mențiunile obligatorii (denumire, formă juridică, sediu, nr. registrul comerțului, CUI, capital social) și obligația publicării lor pe pagina de internet proprie (alin. (5))
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: OUG 34/2014 art. 6 alin. (1) lit. b)-d) - identitatea, sediul, telefonul, e-mailul și adresa pentru reclamații
  - url: https://legislatie.just.ro/Public/DetaliiDocument/257649
    retrieved: 2026-12-21
    used_for: Ordinul ANPC nr. 449/2022 consolidat la 19.05.2026 - pictograma SAL (250x50 px) cu link către https://reclamatiisal.anpc.ro, pe prima pagină a site-ului; eliminarea referirilor la platforma SOL
  - url: https://legislatie.just.ro/Public/DetaliiDocumentAfis/310590
    retrieved: 2026-12-21
    used_for: Ordinul ANPC nr. 270/2026 (M. Of. nr. 420 din 19.05.2026) - modificarea Ordinului 449/2022 ca urmare a Regulamentului (UE) 2024/3228
  - url: https://www.anpc.ro/contact
    retrieved: 2026-12-21
    used_for: datele de contact ale ANPC (sediul central, Telefonul Consumatorului 021 9551)
  - url: https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf
    retrieved: 2026-12-21
    used_for: exemplu de secțiune „Informații privind ofertantul” într-un magazin online cu public românesc (iunie 2026)
last_legal_check: 2026-12-21
---

# Informații despre companie

Site-ul {{ site.url }} este operat de:

## Date de identificare

| | |
|---|---|
| Denumire | **{{ company.legal_name }}** |
| Sediul social | {{ company.address }} |
| Nr. de ordine în Registrul Comerțului | {{ company.reg_com }} |
{% if company.euid %}| Identificator unic la nivel european (EUID) | {{ company.euid }} |
{% endif %}| Cod unic de înregistrare (CUI) | {{ company.cui }} |
| Cod de înregistrare în scopuri de TVA | {% if company.vat_payer %}RO{{ company.cui }}{% else %}Societatea nu este înregistrată în scopuri de TVA{% endif %} |
| Capital social | {{ company.share_capital }} |
{% if company.caen %}| Activitate principală (cod CAEN) | {{ company.caen }} |
{% endif %}
## Date de contact

| | |
|---|---|
| Adresă de corespondență | {{ contact.address | default(company.address) }} |
| Telefon | {{ contact.phone }} |
| E-mail | {{ contact.email }} |
{% if contact.complaints_email %}| Reclamații, retururi și retragere din contract | {{ contact.complaints_email }} |
{% endif %}{% if contact.privacy_email %}| Protecția datelor cu caracter personal | {{ contact.privacy_email }} |
{% endif %}{% if dpo.appointed %}| Responsabil cu protecția datelor | {{ dpo.name }}, {{ dpo.email }} |
{% endif %}
Reclamațiile pot fi transmise prin poștă la adresa de corespondență de mai sus sau prin e-mail. Corespondența transmisă prin e-mail este păstrată pe un suport durabil, cu data și ora transmiterii.
{% if company.supervisory_authority %}
## Autorizare

Activitatea desfășurată prin intermediul Site-ului este supusă unui regim de autorizare. Autoritatea competentă: {{ company.supervisory_authority }}.
{% endif %}{% if company.regulated_profession %}
## Profesie reglementată

{{ company.regulated_profession }}
{% endif %}{% if business.sells_goods or business.sells_digital %}
## Prețuri

Prețurile afișate pe Site sunt exprimate în lei (RON){% if company.vat_payer %} și includ TVA în cota legală{% else %}; Societatea nu este înregistrată în scopuri de TVA, iar prețurile afișate sunt prețuri finale{% endif %}. Costurile de livrare nu sunt incluse în preț, cu excepția cazului în care se indică altfel, și sunt afișate separat înainte de plasarea comenzii. Detalii se regăsesc în Termenii și condițiile de vânzare.
{% endif %}{% if signals.ugc %}
## Punct unic de contact (Regulamentul privind serviciile digitale)

Punctul unic de contact pentru autoritățile statelor membre, Comisia Europeană, Comitetul european pentru servicii digitale și destinatarii serviciului, în sensul art. 11 și 12 din Regulamentul (UE) 2022/2065, este: {{ contact.email }}. Limbile de comunicare acceptate: română și engleză.
{% endif %}{% if business.b2c %}
## Protecția consumatorilor

Autoritatea Națională pentru Protecția Consumatorilor (ANPC)
Bulevardul Aviatorilor nr. 72, sector 1, București
Telefonul Consumatorului: 021 9551 · https://anpc.ro

Soluționarea alternativă a litigiilor (SAL): consumatorii se pot adresa Direcției de soluționare alternativă a litigiilor din cadrul ANPC, prin platforma https://reclamatiisal.anpc.ro.
{% endif %}
## Drepturi de autor

© {{ company.legal_name }}. Conținutul Site-ului este protejat de Legea nr. 8/1996 privind dreptul de autor și drepturile conexe. Condițiile de utilizare sunt descrise în Termenii și condițiile generali de utilizare a site-ului.

Informații actualizate la {{ doc.effective_date }}.
