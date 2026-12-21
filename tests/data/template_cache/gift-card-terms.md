---
slug: gift-card-terms
title: Termeni și condiții privind cardurile cadou
inventory_ids: ["086"]
document_type: public
legal_basis: ["Codul civil art. 1203", "Legea 363/2007 art. 6-7", "OUG 34/2014 art. 6 și art. 9"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/175630
    retrieved: 2026-12-21
    used_for: Codul civil art. 1203 (clauzele standard neuzuale trebuie acceptate expres)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/88290
    retrieved: 2026-12-21
    used_for: Legea 363/2007 art. 6-7 (informarea completă privind valoarea, valabilitatea și restricțiile de utilizare)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: OUG 34/2014 (dreptul de retragere pentru cardurile cadou cumpărate online)
last_legal_check: 2026-12-21
---

# Termeni și condiții privind cardurile cadou

**Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}**

## 1. Emitentul

Cardurile cadou sunt emise de {{ company.legal_name }}, cu sediul în {{ company.address }}, CUI {{ company.cui }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }} („Societatea”), și pot fi folosite pe {{ site.name }} ({{ site.url }}).

## 2. Valoare și valabilitate

Cardurile cadou sunt disponibile în următoarele valori: {{ gift_cards.values }}. Un card cadou este valabil {{ gift_cards.validity_months }} luni de la data cumpărării. Data expirării este afișată pe card și în e-mailul de confirmare.

{% if gift_cards.partial_use %}Valoarea cardului poate fi folosită în mai multe comenzi, până la epuizare.{% else %}Valoarea cardului se folosește într-o singură comandă; diferența neutilizată nu se restituie în bani.{% endif %}

## 3. Utilizare

Cardul cadou nu poate fi schimbat pe bani și nu poate fi folosit pentru cumpărarea altor carduri cadou. În caz de pierdere sau furt: [DE COMPLETAT: condițiile de blocare și înlocuire a cardului].

{% if business.b2c %}## 4. Dreptul de retragere

Dacă ați cumpărat cardul cadou online, vă puteți retrage din contract în termen de 14 zile de la cumpărare, fără a indica motivul, cât timp cardul nu a fost folosit, scriindu-ne la {{ contact.email }}.
{% endif %}
## Contact

Pentru întrebări privind cardurile cadou ne puteți scrie la {{ contact.email }}.
