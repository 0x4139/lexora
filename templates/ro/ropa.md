---
slug: ropa
title: Evidența activităților de prelucrare a datelor cu caracter personal
inventory_ids: ["033", "203"]
document_type: internal
legal_basis: ["GDPR art. 30", "GDPR art. 5 alin. (2)", "GDPR art. 24", "GDPR art. 32 alin. (1)", "GDPR art. 49 alin. (1) al doilea paragraf", "Legea 190/2018"]
sources:
  - url: https://publications.europa.eu/resource/celex/02016R0679-20160504.RON.xhtml
    retrieved: 2026-12-21
    used_for: textul oficial în limba română (versiunea consolidată, cu rectificarea din JO L 127/2018) al art. 30 alin. (1)-(5) RGPD; denumirea rubricilor obligatorii
  - url: https://www.dataprotection.ro/?page=IntrebariFrecvente1
    retrieved: 2026-12-21
    used_for: poziția ANSPDCP — nu există model oficial de registru; evidența se ține în scris, inclusiv în format electronic, operatorul alege modalitatea
  - url: https://www.edpb.europa.eu/system/files/2023-10/edpb_guidelines_202007_controllerprocessor_final_ro.pdf
    retrieved: 2026-12-21
    used_for: delimitarea rolurilor de operator și persoană împuternicită pentru secțiunea art. 30 alin. (2)
  - url: https://www.legiscope.com/blog/model-registru-evidenta-prelucrarilor-rgpd.html
    retrieved: 2026-12-21
    used_for: structura practică a fișei de activitate (identificator, versiune, legături interne), reguli de actualizare și control al modificărilor
  - url: https://www.edpb.europa.eu/system/files/documents/2024-04/edpb_guidelines_202201_data_subject_rights_access_v2_ro.pdf
    retrieved: 2026-12-21
    used_for: utilizarea evidenței ca sursă pentru răspunsurile la cererile de acces (art. 15)
last_legal_check: 2026-12-21
---

# Evidența activităților de prelucrare a datelor cu caracter personal

**Operator:** {{ company.legal_name }}
**Temei:** articolul 30 din Regulamentul (UE) 2016/679 al Parlamentului European și al Consiliului din 27 aprilie 2016 privind protecția persoanelor fizice în ceea ce privește prelucrarea datelor cu caracter personal și privind libera circulație a acestor date și de abrogare a Directivei 95/46/CE (Regulamentul general privind protecția datelor, denumit în continuare „RGPD”)
**Versiunea:** {{ doc.version }}
**Data intrării în vigoare:** {{ doc.effective_date }}
**Clasificare:** document intern — se pune la dispoziția Autorității Naționale de Supraveghere a Prelucrării Datelor cu Caracter Personal la cererea acesteia

---

## 1. Informații generale despre operator

Potrivit art. 30 alin. (1) lit. (a) RGPD, evidența cuprinde numele și datele de contact ale operatorului și, după caz, ale operatorului asociat, ale reprezentantului operatorului și ale responsabilului cu protecția datelor.

| Rubrică | Informație |
|---|---|
| Denumirea operatorului | {{ company.legal_name }} |
| Cod unic de înregistrare (CUI) | {{ company.cui }} |
| Număr de ordine în Registrul Comerțului | {{ company.reg_com }} |
| EUID | {{ company.euid }} |
| Sediul social | {{ company.address }} |
| Reprezentant legal | {{ company.representative }} |
| Adresa de corespondență | {{ contact.address }} |
| Telefon | {{ contact.phone }} |
| E-mail general | {{ contact.email }} |
| E-mail pentru protecția datelor | {{ contact.privacy_email }} |
| Site | {{ site.url }} |
{% if dpo.appointed %}| Responsabil cu protecția datelor (RPD) | {{ dpo.name }}, {{ dpo.email }} |
{% else %}| Responsabil cu protecția datelor (RPD) | Nu a fost desemnat un RPD. Punctul de contact pentru protecția datelor este {{ contact.privacy_email }}. |
{% endif %}| Reprezentant în Uniune (art. 27 RGPD) | Nu este cazul — operatorul este stabilit în România. |

**Operatori asociați.** Dacă {{ company.legal_name }} stabilește scopurile și mijloacele unei prelucrări împreună cu un alt operator, identitatea și datele de contact ale operatorului asociat, precum și acordul încheiat potrivit art. 26 RGPD, se menționează în fișa activității de prelucrare respective (secțiunea 3.2).

## 2. Reguli privind ținerea evidenței

2.1. Prezenta evidență se formulează în scris, inclusiv în format electronic, potrivit art. 30 alin. (3) RGPD, și se pune la dispoziția autorității de supraveghere, la cererea acesteia, potrivit art. 30 alin. (4) RGPD.

2.2. Evidența se ține indiferent de aplicabilitatea eventualelor excepții prevăzute la art. 30 alin. (5) RGPD, ca mijloc prin care {{ company.legal_name }} demonstrează respectarea principiilor prevăzute la art. 5 alin. (1) RGPD („responsabilitate”, art. 5 alin. (2) și art. 24 RGPD).

2.3. Evidența se actualizează înainte de începerea oricărei activități noi de prelucrare și ori de câte ori se modifică un scop, un temei juridic, o categorie de date, un destinatar, un transfer, un termen de stocare sau o măsură de securitate. Independent de acestea, evidența se revizuiește integral cel puțin o dată pe an.

2.4. Fiecare modificare se consemnează în istoricul versiunilor (secțiunea 6), cu indicarea datei, a conținutului modificării și a persoanei care a aprobat-o.

2.5. Evidența este corelată cu Politica de confidențialitate (art. 13 și 14 RGPD), cu Politica și calendarul de retenție a datelor și cu Procedura de soluționare a cererilor persoanelor vizate. Informațiile din evidență se folosesc la întocmirea răspunsurilor la cererile de acces formulate în temeiul art. 15 RGPD.

## 3. Evidența activităților de prelucrare desfășurate în calitate de operator (art. 30 alin. (1) RGPD)

### 3.1. Sinteza activităților de prelucrare

Coloanele corespund art. 30 alin. (1) lit. (b) — scopurile prelucrării și lit. (c) — categoriile de persoane vizate și categoriile de date cu caracter personal. Temeiul juridic se indică potrivit art. 6 și, după caz, art. 9 sau art. 10 RGPD.

| Nr. | Activitatea / scopul prelucrării | Temeiul juridic | Categorii de persoane vizate | Categorii de date cu caracter personal |
|---|---|---|---|---|
{% for p in purposes %}| {{ loop.index }} | {{ p.purpose }} | {{ p.legal_basis }} | {{ p.data_subjects }} | {{ p.data_categories }} |
{% endfor %}

### 3.2. Fișele activităților de prelucrare

{% for p in purposes %}
#### Activitatea nr. {{ loop.index }} — {{ p.purpose }}

| Rubrică (art. 30 alin. (1) RGPD) | Conținut |
|---|---|
| Scopul prelucrării — lit. (b) | {{ p.purpose }} |
| Temeiul juridic (art. 6, 9 sau 10 RGPD) | {{ p.legal_basis }} |
| Categorii de persoane vizate — lit. (c) | {{ p.data_subjects }} |
| Categorii de date cu caracter personal — lit. (c) | {{ p.data_categories }} |
| Categorii de destinatari — lit. (d) | Conform secțiunii 3.3 (destinatarii care prestează servicii pentru această activitate). |
| Transferuri către țări terțe sau organizații internaționale — lit. (e) | Conform secțiunii 3.4. |
| Termene-limită preconizate pentru ștergere — lit. (f) | Conform secțiunii 3.5 și Politicii de retenție a datelor. |
| Măsuri tehnice și organizatorice de securitate — lit. (g) | Conform secțiunii 3.6. |

{% endfor %}

### 3.3. Categorii de destinatari (art. 30 alin. (1) lit. (d) RGPD)

Datele cu caracter personal sunt sau pot fi divulgate următorilor destinatari, inclusiv persoane împuternicite de operator care prelucrează date în numele {{ company.legal_name }} în temeiul unui contract încheiat potrivit art. 28 RGPD:

| Destinatar | Scopul / serviciul prestat | Țara în care sunt prelucrate datele |
|---|---|---|
{% for p in processors %}| {{ p.name }} | {{ p.purpose }} | {{ p.country }} |
{% endfor %}

Pe lângă destinatarii de mai sus, datele pot fi comunicate autorităților și instituțiilor publice (de exemplu, Agenția Națională de Administrare Fiscală, instanțele judecătorești, organele de urmărire penală, Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal), numai atunci când legea impune sau permite acest lucru, precum și consultanților profesionali (avocați, experți contabili, auditori) supuși obligației de confidențialitate.

### 3.4. Transferuri de date cu caracter personal către țări terțe sau organizații internaționale (art. 30 alin. (1) lit. (e) RGPD)

Pentru fiecare transfer se indică țara terță și mecanismul prevăzut în capitolul V RGPD (decizie de constatare a nivelului adecvat de protecție potrivit art. 45, garanții adecvate potrivit art. 46 — de exemplu clauzele contractuale standard aprobate prin Decizia de punere în aplicare (UE) 2021/914 a Comisiei —, reguli corporatiste obligatorii potrivit art. 47 sau, în mod excepțional, derogările prevăzute la art. 49).

| Destinatar | Țara terță | Mecanismul de transfer (capitolul V RGPD) |
|---|---|---|
{% for p in processors %}{% if p.transfer_mechanism %}| {{ p.name }} | {{ p.country }} | {{ p.transfer_mechanism }} |
{% endif %}{% endfor %}

Pentru transferurile întemeiate pe art. 49 alin. (1) al doilea paragraf RGPD, documentația care dovedește existența unor garanții adecvate se anexează la prezenta evidență.

### 3.5. Termene-limită preconizate pentru ștergerea diferitelor categorii de date (art. 30 alin. (1) lit. (f) RGPD)

| Categoria de date | Termenul de stocare | Temeiul / criteriul de stabilire a termenului |
|---|---|---|
{% for r in retention %}| {{ r.data_category }} | {{ r.period }} | {{ r.basis }} |
{% endfor %}

La expirarea termenelor, datele se șterg sau se anonimizează potrivit Politicii și calendarului de retenție a datelor.

### 3.6. Descrierea generală a măsurilor tehnice și organizatorice de securitate (art. 30 alin. (1) lit. (g) și art. 32 alin. (1) RGPD)

{{ company.legal_name }} aplică următoarele măsuri tehnice și organizatorice, stabilite ținând seama de stadiul actual al dezvoltării, de costurile implementării, de natura, domeniul de aplicare, contextul și scopurile prelucrării, precum și de riscurile pentru drepturile și libertățile persoanelor fizice:

{% for m in security.measures %}- {{ m }}
{% endfor %}

{% if business.processor %}
## 4. Evidența categoriilor de activități de prelucrare desfășurate în calitate de persoană împuternicită de operator (art. 30 alin. (2) RGPD)

În măsura în care {{ company.legal_name }} prelucrează date cu caracter personal în numele clienților săi, în calitate de persoană împuternicită de operator, se ține prezenta evidență separată.

### 4.1. Persoana împuternicită de operator — art. 30 alin. (2) lit. (a)

| Rubrică | Informație |
|---|---|
| Denumire | {{ company.legal_name }} |
| Sediul social | {{ company.address }} |
| Date de contact | {{ contact.privacy_email }} |
{% if dpo.appointed %}| Responsabil cu protecția datelor | {{ dpo.name }}, {{ dpo.email }} |
{% endif %}

### 4.2. Operatorii în numele cărora se acționează și categoriile de activități de prelucrare — art. 30 alin. (2) lit. (a) și (b)

| Operator (denumire și date de contact) | Categorii de activități de prelucrare desfășurate în numele operatorului |
|---|---|
{% for c in controllers %}| {{ c.name }} — {{ c.contact }} | {{ c.activities }} |
{% endfor %}

### 4.3. Transferuri către țări terțe sau organizații internaționale — art. 30 alin. (2) lit. (c)

Transferurile efectuate în cadrul serviciilor prestate operatorilor, inclusiv prin intermediul altor persoane împuternicite (subcontractanți), sunt următoarele:

| Subcontractant | Țara terță | Mecanismul de transfer (capitolul V RGPD) |
|---|---|---|
{% for p in processors %}{% if p.transfer_mechanism %}| {{ p.name }} | {{ p.country }} | {{ p.transfer_mechanism }} |
{% endif %}{% endfor %}

### 4.4. Măsuri tehnice și organizatorice de securitate — art. 30 alin. (2) lit. (d)

Se aplică măsurile descrise în secțiunea 3.6, completate cu măsurile convenite cu fiecare operator în anexa III la acordul de prelucrare a datelor încheiat potrivit art. 28 RGPD.
{% endif %}

## 5. Responsabilități

5.1. Conducerea {{ company.legal_name }} aprobă evidența și modificările acesteia și răspunde pentru ținerea ei.

5.2. Fiecare responsabil de proces (vânzări, marketing, resurse umane, contabilitate, IT) informează fără întârziere persoana care ține evidența cu privire la orice activitate de prelucrare nouă sau modificată.

{% if dpo.appointed %}5.3. Responsabilul cu protecția datelor, {{ dpo.name }}, oferă consiliere și monitorizează actualizarea evidenței, potrivit art. 39 RGPD.
{% else %}5.3. Persoana desemnată intern pentru protecția datelor (contact: {{ contact.privacy_email }}) coordonează actualizarea evidenței.
{% endif %}

## 6. Istoricul versiunilor

| Versiunea | Data | Descrierea modificării | Aprobat de |
|---|---|---|---|
| {{ doc.version }} | {{ doc.effective_date }} | Întocmirea / actualizarea evidenței | {{ company.representative }} |

---

Întocmit și aprobat pentru {{ company.legal_name }}

{{ company.representative }}

Data: {{ doc.effective_date }}
