---
slug: accessibility-statement
title: Declarație de accesibilitate
inventory_ids: ["010", "146", "147", "149", "151", "152"]
document_type: public
legal_basis: ["Legea 232/2022 privind cerințele de accesibilitate aplicabile produselor și serviciilor, art. 2 alin. (3) și (6), art. 3 pct. 12 și 22, art. 4 alin. (1) și (5), art. 13, art. 14, art. 19, art. 23, art. 26, art. 27, Anexa nr. 1 pct. 3 și 4 lit. g), Anexa nr. 5, Anexa nr. 6", "Directiva (UE) 2019/882 (Actul european privind accesibilitatea), Anexa V", "OUG 34/2014 art. 16^1 alin. (9) (informații în format accesibil, servicii financiare)", "Regulamentul (UE) 2024/1689 art. 50 alin. (5) (informațiile de transparență trebuie să respecte cerințele de accesibilitate)"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/257778
    retrieved: 2026-12-21
    used_for: "textul Legii 232/2022 (formă neschimbată de la publicare, fără modificări consemnate la 21.12.2026) — domeniul de aplicare, scutirea microîntreprinderilor, obligațiile furnizorilor de servicii (art. 13), sarcina disproporționată (art. 14), autoritățile desemnate (art. 19), sancțiunile (art. 27)"
  - url: https://legeaz.net/monitorul-oficial-743-2022/lege-232-2022
    retrieved: 2026-12-21
    used_for: "textul integral al anexelor nr. 1, 5 și 6 (informațiile privind serviciile care respectă cerințele de accesibilitate; criteriile sarcinii disproporționate)"
  - url: https://commission.europa.eu/accessibility-statement_ro
    retrieved: 2026-12-21
    used_for: "structura și formulările unei declarații de accesibilitate în limba română (nivel de conformitate, data testării, conținut inaccesibil, feedback cu termen de răspuns, specificații tehnice)"
  - url: https://www.deque.com/blog/en-301-549-v4-1-1-is-final-what-changed-what-it-means-and-what-you-should-do/
    retrieved: 2026-12-21
    used_for: "stadiul standardului EN 301 549 v4.1.1 (publicat la 2 septembrie 2026, cu anexa ZB de corespondență cu Actul european privind accesibilitatea; citarea în JOUE neconfirmată)"
  - url: https://greculawyers.ro/accesibilitate-digitala-legea-232-2022/
    retrieved: 2026-12-21
    used_for: "interpretarea practică a competenței ADR pentru serviciile de comerț electronic și a scutirii microîntreprinderilor"
last_legal_check: 2026-12-21
---

# Declarație de accesibilitate

Versiunea {{ doc.version }}, actualizată la {{ accessibility.review_date | default(doc.effective_date) }}.

{{ company.legal_name }} („noi”) se angajează să facă site-ul {{ site.url }}{% if service.name %} și serviciul {{ service.name }}{% endif %} (împreună, „Serviciul”) accesibile tuturor persoanelor, inclusiv persoanelor cu dizabilități și persoanelor în vârstă.{% if accessibility.in_scope and not accessibility.microenterprise %} Această declarație cuprinde informațiile prevăzute la art. 13 alin. (2) și în Anexa nr. 5 la Legea nr. 232/2022 privind cerințele de accesibilitate aplicabile produselor și serviciilor, care transpune Directiva (UE) 2019/882 (Actul european privind accesibilitatea), și face parte din condițiile generale ale Serviciului.{% endif %}

{% if accessibility.microenterprise %}Suntem o microîntreprindere în sensul art. 3 pct. 12 din Legea nr. 232/2022 (sub 10 angajați și o cifră de afaceri anuală sau un total al bilanțului de cel mult echivalentul în lei a 2 milioane de euro). Microîntreprinderile care furnizează servicii sunt scutite de obligația de a respecta cerințele de accesibilitate și de obligațiile conexe (art. 4 alin. (5) din lege). Cu toate acestea, ne străduim în mod voluntar să facem Serviciul accesibil și publicăm această declarație pentru a vă informa despre stadiul accesibilității și despre modul în care ne puteți semnala problemele.
{% elif not accessibility.in_scope %}Serviciul nu face parte din categoriile de servicii destinate consumatorilor enumerate la art. 2 alin. (3) din Legea nr. 232/2022. Publicăm totuși această declarație, în mod voluntar, pentru a vă informa despre stadiul accesibilității și despre modul în care ne puteți semnala problemele.
{% endif %}

## 1. Descrierea generală a Serviciului

{{ service.description | default(site.name) }}

Serviciul poate fi folosit dintr-un browser web actual, pe calculator, tabletă sau telefon mobil{% if accessibility.has_mobile_app %}, precum și prin aplicațiile mobile pentru Android și iOS{% endif %}. Funcțiile principale sunt: {{ accessibility.main_functions }}.

## 2. Cum funcționează Serviciul

Pentru a vă ajuta să folosiți Serviciul, inclusiv cu tehnologii de asistare:

- paginile au o structură consecventă: meniul principal se află în partea de sus, informațiile legale și de contact în subsolul fiecărei pagini, iar fiecare pagină are un titlu unic și un titlu principal care descrie conținutul;
- un link „Salt la conținutul principal” permite ocolirea meniului;
- formularele (de înregistrare, de comandă, de contact) au etichete vizibile și instrucțiuni, iar erorile sunt semnalate în text, nu doar prin culoare, cu indicarea modului de corectare;
{% if business.sells_goods or business.sells_digital or business.subscriptions %}- procesul de comandă se desfășoară în pași numerotați, iar înainte de plasarea comenzii vi se afișează un rezumat pe care îl puteți verifica și corecta;
{% endif %}- informațiile importante sunt formulate într-un limbaj clar, iar documentația de ajutor este disponibilă la {{ accessibility.help_url | default(site.url) }}.

## 3. Cum respectă Serviciul cerințele de accesibilitate

Am proiectat și testăm Serviciul în raport cu standardul **{{ accessibility.standard | default("EN 301 549 v3.2.1, care include Ghidurile de accesibilitate pentru conținutul web (WCAG) 2.1, nivelul AA") }}**, pentru ca Serviciul să fie perceptibil, operabil, inteligibil și robust. În prezent, Serviciul oferă următoarele caracteristici de accesibilitate:

{% for f in accessibility.features %}- {{ f }}{% if loop.last %}.{% else %};{% endif %}
{% endfor %}
{% if business.sells_goods or business.sells_digital or business.subscriptions %}
Pentru funcțiile de comerț electronic (Anexa nr. 1 pct. 4 lit. g) la Legea nr. 232/2022):

- afișăm informațiile privind accesibilitatea produselor și serviciilor vândute, atunci când acestea ne sunt furnizate de operatorul economic responsabil;
- funcțiile de identificare (autentificare), de securitate și de plată furnizate ca parte a Serviciului pot fi folosite de la tastatură și cu cititoare de ecran, au etichete text și nu se bazează exclusiv pe percepția vizuală (de exemplu, nu folosim CAPTCHA exclusiv vizuale fără alternativă);
- metodele de identificare și de plată oferite sunt perceptibile, utilizabile, inteligibile și robuste.
{% endif %}
Accesibilitatea Serviciului se bazează pe următoarele tehnologii: {{ accessibility.technologies | default("HTML, WAI-ARIA, CSS și JavaScript") }}. Serviciul este compatibil cu versiunile actuale ale principalelor browsere și tehnologii de asistare.

Pentru a menține conformitatea, verificăm accesibilitatea la fiecare modificare importantă a Serviciului, instruim echipa care dezvoltă și publică conținut și ținem seama de modificările standardelor aplicabile (art. 13 alin. (3) din Legea nr. 232/2022).

## 4. Stadiul conformității

Serviciul este **{{ accessibility.status }}** cu standardul {{ accessibility.standard | default("EN 301 549 v3.2.1 / WCAG 2.1 nivelul AA") }}.{% if accessibility.status != "conform" %} Problemele cunoscute și alternativele disponibile sunt prezentate în secțiunea 5.{% endif %}

## 5. Conținut care nu este pe deplin accesibil

{% if accessibility.known_issues %}Suntem conștienți de următoarele probleme, la care lucrăm:

| Problemă | Alternativă disponibilă până la remediere | Termen estimat de remediere |
|---|---|---|
{% for i in accessibility.known_issues %}| {{ i.issue }} | {{ i.workaround }} | {{ i.fix_date }} |
{% endfor %}
{% else %}La data ultimei evaluări nu am identificat probleme de accesibilitate care să afecteze funcțiile principale ale Serviciului. Dacă întâlniți o problemă, vă rugăm să ne anunțați (secțiunea 7).
{% endif %}
**Conținut exceptat.** Conform art. 2 alin. (6) din Legea nr. 232/2022, nu intră sub incidența cerințelor de accesibilitate: conținutul media preînregistrat și fișierele de tip birotic publicate înainte de 28 iunie 2025, hărțile și serviciile de cartografiere online (cu condiția furnizării informațiilor esențiale într-un format digital accesibil), conținutul aparținând unor terți care nu este finanțat, elaborat sau controlat de noi, precum și secțiunile care pot fi calificate drept arhive, adică cele care conțin numai conținut neactualizat și needitat după 28 iunie 2025.
{% if accessibility.burden_exceptions %}
**Sarcină disproporționată.** În urma evaluării efectuate conform art. 14 și Anexei nr. 6 la Legea nr. 232/2022, am constatat că asigurarea conformității următoarelor elemente ar impune o sarcină disproporționată. Evaluarea este documentată, se reînnoiește la modificarea Serviciului, la solicitarea autorităților și cel puțin o dată la cinci ani și a fost comunicată autorității competente:

| Element | Justificare | Data evaluării |
|---|---|---|
{% for b in accessibility.burden_exceptions %}| {{ b.element }} | {{ b.justification }} | {{ b.assessment_date }} |
{% endfor %}
{% endif %}

## 6. Pregătirea acestei declarații

Declarația a fost întocmită la {{ accessibility.assessment_date }} pe baza unei {{ accessibility.assessment_method | default("autoevaluări efectuate de echipa noastră, prin teste automate și manuale, inclusiv cu tastatura și cu cititoare de ecran, pe un eșantion reprezentativ de pagini și fluxuri") }}. O revizuim cel puțin o dată pe an și ori de câte ori modificăm semnificativ Serviciul.

## 7. Feedback și date de contact

Dacă întâmpinați dificultăți în folosirea Serviciului, dacă aveți nevoie de informații într-un format alternativ (de exemplu, text simplu, document compatibil cu cititoarele de ecran sau prezentare orală, telefonic) ori dacă doriți să ne transmiteți sugestii, ne puteți contacta:

- e-mail: {{ accessibility.contact_email | default(contact.email) }};
{% if contact.phone %}- telefon: {{ contact.phone }};
{% endif %}- poștă: {{ contact.address | default(company.address) }}.

Vă rugăm să ne indicați pagina sau funcția la care se referă problema și, dacă doriți, tehnologia de asistare folosită. Confirmăm primirea mesajului și vă răspundem în cel mult {{ accessibility.response_days | default(15) }} zile lucrătoare. Dacă nu putem remedia imediat problema, vă oferim informația sau serviciul solicitat pe o cale alternativă accesibilă.

## 8. Reclamații și autoritatea competentă

Dacă nu sunteți mulțumit de răspunsul nostru, ne puteți adresa o reclamație la {{ contact.complaints_email | default(contact.email) }}; o analizăm și vă răspundem în cel mult 30 de zile.

{% if accessibility.in_scope %}De asemenea, puteți sesiza autoritatea de supraveghere desemnată prin art. 19 din Legea nr. 232/2022, care monitorizează plângerile privind neconformitatea serviciilor cu cerințele de accesibilitate (art. 23):

{% if accessibility.service_type == "comunicatii_electronice" %}- **Autoritatea Națională pentru Administrare și Reglementare în Comunicații (ANCOM)** — pentru serviciile de comunicații electronice, https://www.ancom.ro.
{% elif accessibility.service_type == "bancar" %}- **Autoritatea Națională pentru Protecția Consumatorilor (ANPC)** — pentru serviciile bancare destinate consumatorilor, https://anpc.ro.
{% elif accessibility.service_type == "audiovizual" %}- **Consiliul Național al Audiovizualului (CNA)** — pentru serviciile care oferă acces la servicii mass-media audiovizuale, https://www.cna.ro.
{% elif accessibility.service_type == "transport" %}- **Autoritatea pentru Digitalizarea României (ADR)** — pentru site-urile și aplicațiile mobile ale serviciilor de transport de pasageri, https://www.adr.gov.ro; **Ministerul Transporturilor și Infrastructurii** — pentru informațiile privind serviciul de transport și terminalele de autoservire; **Ministerul Economiei** — pentru biletele electronice și serviciile electronice de emitere a biletelor.
{% else %}- **Autoritatea pentru Digitalizarea României (ADR)** — pentru serviciile de comerț electronic, cărțile electronice și software-ul dedicat, https://www.adr.gov.ro.
{% endif %}
Conform art. 26 din Legea nr. 232/2022, vă puteți adresa direct instanțelor judecătorești sau autorității de mai sus; organismele publice, asociațiile, organizațiile sau alte entități juridice private pot face acest lucru în numele sau în sprijinul dumneavoastră, cu acordul dumneavoastră.
{% else %}Pentru aspectele de protecție a consumatorilor, vă puteți adresa și Autorității Naționale pentru Protecția Consumatorilor (ANPC), https://anpc.ro.
{% endif %}
