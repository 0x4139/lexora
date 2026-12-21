---
slug: privacy-policy
title: Politica de confidențialitate
inventory_ids: ["014", "015", "016", "020", "021", "022", "025", "027", "046", "047", "058", "122"]
document_type: public
legal_basis:
  - "Regulamentul (UE) 2016/679 (GDPR) art. 5, 6, 7, 8, 9, 12, 13, 14, 15-22, 26, 28, 44-49, 77, 79"
  - "Legea nr. 190/2018 (art. 3, art. 4)"
  - "Legea nr. 506/2004 art. 4 alin. (5)-(6), art. 12 (forma consolidată la 22.11.2026)"
  - "Regulamentul (UE) 2024/1689 (AI Act) art. 50 — doar dacă business.ai_features"
  - "Regulamentul (UE) 2022/2065 (DSA) art. 16, 17, 20 — doar dacă signals.ugc sau business.marketplace"
  - "Legea nr. 506/2004 art. 12 alin. (1) — prospectarea comercială a firmelor (business.b2b_prospecting)"
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/203151
    retrieved: 2026-12-21
    used_for: Legea nr. 190/2018 — art. 3 (date genetice/biometrice/sănătate în decizii automatizate) și art. 4 (garanțiile pentru prelucrarea CNP)
  - url: https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32016R0679
    retrieved: 2026-12-21
    used_for: formularea oficială în limba română a art. 7, 8, 12-22 GDPR (elementele obligatorii ale informării și denumirea drepturilor)
  - url: https://www.dataprotection.ro/?page=contact&lang=ro
    retrieved: 2026-12-21
    used_for: datele de contact ale ANSPDCP (adresă, telefon, fax, e-mail)
  - url: https://www.dataprotection.ro/?page=Plangeri_pagina_principala
    retrieved: 2026-12-21
    used_for: modalitatea de depunere a plângerii la ANSPDCP și termenul de admisibilitate de 45 de zile
  - url: https://www.certsign.ro/ro/document/politica-de-confidentialitate/
    retrieved: 2026-12-21
    used_for: model românesc de formulare pentru drepturi, transferuri (clauze contractuale standard) și criterii de păstrare
  - url: https://www.sumup.com/ro-ro/confidentialitate/
    retrieved: 2026-12-21
    used_for: structura „scop — temei juridic — interes legitim”, formularea despre opoziția la marketing și despre minori
  - url: https://www.edpb.europa.eu/system/files/2025-02/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_ro.pdf
    retrieved: 2026-12-21
    used_for: descrierea pixelilor de urmărire și a tehnologiilor similare (secțiunile de analiză și publicitate)
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "formulări pentru dovada acceptării documentelor, comunicările legate de serviciu, autentificarea prin furnizori externi, datele prelucrate ca persoană împuternicită, platformele cu Parteneri și Cereri de ofertă, profilurile create din surse publice, prospectarea firmelor, sesizările DSA, copiile de siguranță și recenziile după ștergerea contului"
last_legal_check: 2026-12-21
---

# Politica de confidențialitate

**Versiunea:** {{ doc.version }}
**Data intrării în vigoare:** {{ doc.effective_date }}

Prezenta Politică de confidențialitate („Politica”) explică modul în care **{{ company.legal_name }}** prelucrează datele cu caracter personal ale persoanelor care vizitează site-ul **{{ site.url }}** („Site-ul”) sau care interacționează cu noi prin intermediul acestuia. Politica reprezintă informarea prevăzută la art. 12–14 din Regulamentul (UE) 2016/679 privind protecția persoanelor fizice în ceea ce privește prelucrarea datelor cu caracter personal și privind libera circulație a acestor date („GDPR”) și se aplică împreună cu Legea nr. 190/2018 privind măsuri de punere în aplicare a GDPR și cu Legea nr. 506/2004 privind prelucrarea datelor cu caracter personal și protecția vieții private în sectorul comunicațiilor electronice.

Vă rugăm să citiți cu atenție această Politică. Dacă aveți întrebări, ne puteți contacta oricând folosind datele din secțiunea 1.

## 1. Cine suntem și cum ne puteți contacta

Operatorul datelor dumneavoastră cu caracter personal este:

- **Denumire:** {{ company.legal_name }} („Operatorul” sau „noi”)
- **Sediul social:** {{ company.address }}
- **Nr. de ordine în Registrul Comerțului:** {{ company.reg_com }}
- **Cod unic de înregistrare:** {{ company.cui }}
- **Adresă de corespondență:** {{ contact.address | default(company.address) }}
- **Telefon:** {{ contact.phone }}
- **E-mail pentru solicitări privind datele personale:** {{ contact.privacy_email | default(contact.email) }}

{% if dpo.appointed %}
Am desemnat un responsabil cu protecția datelor (DPO), pe care îl puteți contacta direct pentru orice întrebare privind prelucrarea datelor dumneavoastră și pentru exercitarea drepturilor prevăzute de GDPR:

- **Responsabil cu protecția datelor:** {{ dpo.name }}
- **E-mail:** {{ dpo.email }}
- **Adresă de corespondență:** {{ contact.address | default(company.address) }}, cu mențiunea „În atenția responsabilului cu protecția datelor”
{% else %}
Nu am desemnat un responsabil cu protecția datelor în sensul art. 37 din GDPR. Pentru orice întrebare privind datele dumneavoastră ne puteți scrie la adresa **{{ contact.privacy_email | default(contact.email) }}**.
{% endif %}

## 2. Cui se aplică această Politică

Politica se aplică datelor cu caracter personal ale persoanelor fizice care:

- vizitează Site-ul;
{% if signals.contact_form -%}
- ne transmit mesaje prin formularul de contact, prin e-mail sau telefonic;
{% endif -%}
{% if signals.accounts -%}
- își creează și utilizează un cont pe Site;
{% endif -%}
{% if business.sells_goods or business.sells_digital or business.saas or business.subscriptions -%}
- plasează comenzi, încheie contracte sau se abonează la serviciile noastre ori acționează ca reprezentanți sau persoane de contact ale clienților persoane juridice;
{% endif -%}
{% if signals.newsletter -%}
- se abonează la newsletter sau la alte comunicări comerciale;
{% endif -%}
{% if signals.ugc or signals.reviews -%}
- publică pe Site recenzii, comentarii sau alt conținut ori ne semnalează conținut pe care îl consideră ilegal;
{% endif -%}
{% if business.marketplace -%}
- acționează în numele firmelor care își prezintă activitatea pe Site („Partenerii”), ca reprezentanți, utilizatori ai conturilor de Partener, membri ai echipei sau specialiști prezentați în profilul Partenerului;
{% endif -%}
{% if marketplace.lead_requests -%}
- transmit, prin Site, cereri de ofertă sau de informații către Partenerii prezentați pe Site;
{% endif -%}
{% if marketplace.unclaimed_profiles -%}
- figurează, ca titulari sau persoane de contact, în profilurile de firmă create de noi din surse publice;
{% endif -%}
{% if business.b2b_prospecting -%}
- sunt persoane de contact ale firmelor cărora le putem adresa o ofertă, înainte de încheierea oricărui contract;
{% endif -%}
{% if business.ai_features or signals.ai -%}
- utilizează funcționalitățile bazate pe inteligență artificială disponibile pe Site;
{% endif -%}
- ne contactează pentru exercitarea drepturilor prevăzute de GDPR.

{% if business.processor %}
**Datele pe care le prelucrăm în numele clienților noștri.** Atunci când clienții noștri folosesc serviciile noastre pentru a prelucra datele propriilor vizitatori, cumpărători, utilizatori sau corespondenți, operatorul acestor date este clientul, care stabilește scopurile și mijloacele prelucrării. În această situație acționăm ca persoană împuternicită (art. 28 din GDPR): prelucrăm datele numai în numele clientului și potrivit instrucțiunilor sale documentate, în condițiile contractului încheiat cu acesta{% if links.dpa %} și ale [acordului de prelucrare a datelor]({{ links.dpa }}){% endif %}. Prezenta Politică nu descrie aceste prelucrări. Cererile privind aceste date, inclusiv cele de acces, de rectificare sau de ștergere, se adresează clientului respectiv, ale cărui date de identificare sunt afișate pe site-ul sau în serviciul acestuia; dacă primim o asemenea cerere, o putem transmite clientului vizat și îl asistăm, în limitele contractului, pentru a vă răspunde. Serviciile externe pe care clientul le conectează cu propriile conturi (de exemplu, procesatori de plăți, curieri, programe de facturare sau instrumente de marketing) prelucrează datele ca furnizori ai clientului, iar informarea privind aceste prelucrări revine clientului. Pentru propriile noastre scopuri, precum securitatea serviciului, prevenirea abuzurilor și facturarea, prelucrăm un număr limitat de date în calitate de operator, în condițiile prezentei Politici.

{% endif %}
În cuprinsul Politicii, termenii „date cu caracter personal”, „prelucrare”, „operator”, „persoană împuternicită de operator”, „destinatar”, „consimțământ” și „creare de profiluri” au înțelesul prevăzut la art. 4 din GDPR.

## 3. Principiile pe care le respectăm

Prelucrăm datele dumneavoastră în mod legal, echitabil și transparent, numai în scopuri determinate, explicite și legitime, limitându-ne la datele necesare pentru aceste scopuri. Ne străduim să păstrăm datele exacte și actualizate, nu le păstrăm mai mult decât este necesar și le protejăm prin măsuri tehnice și organizatorice adecvate (art. 5 din GDPR). **Nu vindem datele dumneavoastră cu caracter personal.**

## 4. Ce date prelucrăm, în ce scopuri și pe ce temei juridic

Tabelul de mai jos prezintă, pentru fiecare scop al prelucrării, temeiul juridic prevăzut la art. 6 alin. (1) din GDPR și categoriile de date prelucrate. Detalii suplimentare pentru fiecare activitate se regăsesc în secțiunea 5.

{% if purposes %}
| Scopul prelucrării | Temeiul juridic | Categorii de date |
|---|---|---|
{% for p in purposes -%}
| {{ p.purpose }} | {{ p.legal_basis }} | {{ p.data_categories }} |
{% endfor %}

{% for p in purposes -%}
{% if p.legitimate_interest %}
- **Interesul legitim urmărit pentru scopul „{{ p.purpose }}”:** {{ p.legitimate_interest }}
{% endif %}
{%- endfor %}
{% else %}
[DE COMPLETAT: scopurile prelucrării, temeiul juridic (art. 6 alin. (1) GDPR) și categoriile de date pentru fiecare scop]
{% endif %}

Atunci când temeiul juridic este interesul nostru legitim (art. 6 alin. (1) lit. f) din GDPR), am evaluat în prealabil că acest interes nu prevalează asupra intereselor, drepturilor și libertăților dumneavoastră. Puteți solicita informații despre această evaluare folosind datele de contact din secțiunea 1 și vă puteți opune oricând prelucrării, în condițiile descrise în secțiunea 12.

Nu prelucrăm în mod intenționat categorii speciale de date cu caracter personal (de exemplu, date privind sănătatea, originea rasială sau etnică, opiniile politice, convingerile religioase), în sensul art. 9 din GDPR. Vă rugăm să nu ne transmiteți astfel de date prin formulare sau mesaje, cu excepția cazului în care acest lucru este strict necesar pentru solicitarea dumneavoastră.

## 5. Detalii privind activitățile de prelucrare

### Vizitarea Site-ului

Atunci când accesați Site-ul, serverele pe care este găzduit acesta înregistrează automat anumite date tehnice: adresa IP, data și ora accesării, paginile solicitate, adresa paginii de proveniență, tipul și versiunea browserului, sistemul de operare și eventualele erori apărute („jurnale de server”). Prelucrăm aceste date în baza interesului nostru legitim de a asigura funcționarea, securitatea și integritatea Site-ului, de a preveni atacurile informatice și utilizarea abuzivă și de a remedia erorile (art. 6 alin. (1) lit. f) din GDPR).

Informații despre modulele cookie și tehnologiile similare utilizate pe Site găsiți în [Politica de cookie-uri]({{ links.cookie_policy }}).
{% if cookieless_tools %}

Folosim și următoarele instrumente care, potrivit configurării noastre, nu plasează module cookie și nu stochează informații în browserul dumneavoastră:

{% for t in cookieless_tools -%}
- **{{ t.name }}**{% if t.provider %} (furnizor: {{ t.provider }}){% endif %} — {{ t.purpose }}; date prelucrate: {{ t.data }}{% if t.legal_basis %}; temei juridic: {{ t.legal_basis }}{% endif %}.
{% endfor %}
{% endif %}

{% if signals.contact_form %}
### Formularul de contact și corespondența cu noi

Atunci când ne contactați prin formularul de pe Site, prin e-mail sau telefonic, prelucrăm datele pe care ni le furnizați: numele și prenumele, adresa de e-mail, numărul de telefon (dacă îl indicați), conținutul mesajului și orice alte informații pe care alegeți să ni le comunicați, precum și data și ora transmiterii.

Folosim aceste date pentru a vă răspunde și pentru a gestiona solicitarea dumneavoastră. Temeiul juridic este:

- efectuarea demersurilor necesare, la cererea dumneavoastră, înainte de încheierea unui contract sau executarea unui contract (art. 6 alin. (1) lit. b) din GDPR), atunci când solicitarea privește produsele sau serviciile noastre;
- interesul nostru legitim de a răspunde corespondenței primite și de a păstra evidența comunicărilor (art. 6 alin. (1) lit. f) din GDPR), în celelalte cazuri.

Câmpurile marcate ca obligatorii în formular sunt necesare pentru a vă putea răspunde; fără ele nu vom putea da curs solicitării.
{% endif %}

{% if signals.accounts %}
### Contul de utilizator

Pentru crearea și administrarea contului pe Site prelucrăm adresa de e-mail, numele și prenumele, parola (stocată exclusiv sub forma unui cod criptografic din care nu poate fi recuperată — „hash”), numărul de telefon și adresele de livrare sau facturare (dacă le salvați), istoricul activității în cont și setările contului, precum și date tehnice privind autentificarea (data, ora și adresa IP a conectărilor, tipul browserului și al dispozitivului).
{% if accounts.social_login %}

Dacă alegeți să vă autentificați printr-un furnizor extern de identitate ({{ accounts.social_login }}), primim de la acesta numai datele de bază pe care ni le transmite cu acordul dumneavoastră, respectiv numele, adresa de e-mail și, dacă există, fotografia de profil. Nu primim parola contului dumneavoastră la acel furnizor.
{% endif %}
{% if business.saas or business.marketplace %}

Titularul unui cont poate invita alte persoane să folosească contul în numele său. Pentru aceste persoane prelucrăm adresa de e-mail, numele, rolul acordat și identitatea celui care a făcut invitația, date care ne sunt furnizate de titularul contului, în temeiul interesului legitim al nostru și al titularului de a permite persoanelor invitate să lucreze în cont (art. 6 alin. (1) lit. f) din GDPR). Titularul contului vede datele persoanelor invitate în contul său.
{% endif %}

Temeiul juridic este executarea contractului privind utilizarea contului, încheiat prin acceptarea termenilor și condițiilor Site-ului (art. 6 alin. (1) lit. b) din GDPR), iar pentru datele de autentificare și prevenirea accesului neautorizat, interesul nostru legitim de a asigura securitatea conturilor (art. 6 alin. (1) lit. f) din GDPR), inclusiv prin mesajele de securitate transmise la conectarea de pe un dispozitiv nou.

**Dovada acceptării documentelor contractuale.** Atunci când acceptați termenii și condițiile sau o versiune nouă a acestora, păstrăm versiunea acceptată, data și ora acceptării, împrejurarea în care a avut loc acceptarea și date tehnice care permit asocierea acceptării cu contul dumneavoastră. Le prelucrăm în temeiul interesului nostru legitim de a putea dovedi încheierea contractului și conținutul acestuia (art. 6 alin. (1) lit. f) din GDPR) și le păstrăm pe durata contractului și ulterior, pe durata termenului general de prescripție.

**Comunicările legate de serviciu.** Vă transmitem prin e-mail sau prin notificări în cont comunicările necesare furnizării serviciului, cum ar fi confirmările, facturile, mesajele de securitate, notificările privind modificarea termenilor{% if signals.ugc or signals.reviews %} și deciziile de moderare{% endif %}, în temeiul executării contractului (art. 6 alin. (1) lit. b) din GDPR). Aceste mesaje nu sunt comunicări comerciale și nu pot fi oprite prin dezabonare cât timp aveți un cont.

Puteți actualiza oricând datele din cont și puteți solicita închiderea contului{% if contact.privacy_email %} la adresa {{ contact.privacy_email }}{% endif %} sau din setările contului, dacă această opțiune este disponibilă. La închiderea contului, datele sunt șterse sau anonimizate, cu excepția celor pe care suntem obligați să le păstrăm potrivit legii (de exemplu, documentele financiar-contabile aferente comenzilor).
{% endif %}

{% if business.sells_goods or business.sells_digital or business.saas or business.subscriptions %}
### Comenzi, contracte și relația cu clienții

Pentru preluarea, procesarea și livrarea comenzilor, pentru prestarea serviciilor contractate și pentru relația cu clienții prelucrăm: numele și prenumele, adresa de e-mail, numărul de telefon, adresa de livrare și de facturare, produsele sau serviciile comandate, valoarea comenzii, metoda de plată aleasă și statusul plății, istoricul comenzilor, corespondența privind comanda, precum și, pentru clienții persoane juridice, datele de identificare ale reprezentanților sau ale persoanelor de contact.

Temeiurile juridice sunt:

- **executarea contractului** sau efectuarea demersurilor premergătoare încheierii acestuia (art. 6 alin. (1) lit. b) din GDPR) — pentru preluarea comenzii, livrare, prestarea serviciilor, gestionarea returnărilor și a garanțiilor;
- **îndeplinirea unei obligații legale** (art. 6 alin. (1) lit. c) din GDPR) — pentru emiterea și arhivarea facturilor și a celorlalte documente financiar-contabile, potrivit Legii contabilității nr. 82/1991 și Legii nr. 227/2015 privind Codul fiscal, inclusiv pentru transmiterea facturilor în sistemul național RO e-Factura administrat de Agenția Națională de Administrare Fiscală, în condițiile legii, precum și pentru soluționarea reclamațiilor consumatorilor și îndeplinirea obligațiilor privind dreptul de retragere și garanția de conformitate;
- **interesul nostru legitim** (art. 6 alin. (1) lit. f) din GDPR) — pentru prevenirea fraudelor, recuperarea creanțelor și constatarea, exercitarea sau apărarea drepturilor noastre în instanță.

Furnizarea datelor marcate ca obligatorii la plasarea comenzii este o cerință necesară pentru încheierea contractului; în lipsa lor nu putem procesa comanda.

{% if signals.payments %}
Plățile online cu cardul sunt procesate de furnizori specializați de servicii de plată (indicați în secțiunea 8). Nu avem acces la datele complete ale cardului dumneavoastră și nu le stocăm; primim doar confirmarea plății și informații limitate despre tranzacție (de exemplu, ultimele cifre ale cardului și statusul tranzacției).
{% endif %}
{% endif %}

{% if signals.newsletter %}
### Newsletter și comunicări comerciale

Dacă vă abonați la newsletter, prelucrăm adresa de e-mail{% if newsletter.sms %}, numărul de telefon{% endif %} și, după caz, numele și preferințele dumneavoastră, pentru a vă transmite comunicări comerciale. Temeiul juridic este consimțământul dumneavoastră (art. 6 alin. (1) lit. a) din GDPR și art. 12 alin. (1) din Legea nr. 506/2004), pe care îl puteți retrage oricând, fără a afecta legalitatea prelucrării efectuate până la retragere, folosind linkul de dezabonare inclus în fiecare mesaj.
{% if newsletter.soft_opt_in %}

Clienților care ne-au furnizat adresa de e-mail cu ocazia unei achiziții le putem transmite comunicări comerciale despre produse sau servicii similare, fără consimțământ prealabil, în condițiile art. 12 alin. (2) din Legea nr. 506/2004, numai dacă nu s-au opus la momentul colectării adresei; vă puteți opune gratuit și oricând, inclusiv prin linkul din fiecare mesaj.
{% endif %}

Detalii complete găsiți în Nota de informare privind abonarea la newsletter, prezentată în formularul de abonare.
{% endif %}

{% if marketplace.lead_requests %}
### Cererile de ofertă transmise Partenerilor

Atunci când transmiteți, prin formularul de pe Site, o cerere de ofertă sau de informații către un Partener, prelucrăm numele, numărul de telefon, adresa de e-mail, mesajul dumneavoastră și detaliile cerute de formular, precum și data transmiterii. Folosim aceste date pentru a transmite cererea Partenerului căruia i-ați adresat-o, în temeiul executării contractului privind utilizarea Site-ului, la solicitarea dumneavoastră (art. 6 alin. (1) lit. b) din GDPR), și pentru a verifica cererile și a preveni cererile false, repetate sau abuzive, inclusiv, după caz, prin contactarea dumneavoastră, în temeiul interesului nostru legitim de a proteja Partenerii și Site-ul (art. 6 alin. (1) lit. f) din GDPR).

Cererea, inclusiv datele dumneavoastră de contact, este transmisă numai Partenerului căruia i-ați adresat-o. Din acel moment, Partenerul prelucrează datele primite în calitate de **operator independent** și răspunde pentru prelucrările sale. Prin termenii aplicabili Partenerilor le impunem acestora să folosească datele numai pentru a vă răspunde și pentru încheierea și executarea contractului solicitat și să nu vă transmită comunicări comerciale fără acordul dumneavoastră. Pentru exercitarea drepturilor cu privire la prelucrările efectuate de Partener vă puteți adresa direct acestuia, iar orice abatere ne-o puteți semnala folosind datele de contact din secțiunea 1.
{% endif %}

{% if business.marketplace %}
### Partenerii și persoanele care acționează în numele acestora

Cu privire la persoanele care acționează în numele unui Partener prelucrăm: datele de identificare și de contact ale reprezentanților și ale utilizatorilor contului de Partener (nume, funcție, adresă de e-mail, număr de telefon, date de autentificare) și, atunci când o solicităm, dovada împuternicirii; datele de facturare ale Partenerului, inclusiv, pentru persoanele fizice autorizate și întreprinderile individuale, codul de identificare fiscală și adresa; datele privind utilizarea contului, serviciile contractate și plățile; comunicările cu noi, inclusiv reclamațiile și contestațiile; informațiile obținute din registre publice, precum registrul comerțului, pentru verificarea Partenerului.

Folosim aceste date pentru încheierea și executarea contractului cu Partenerul (art. 6 alin. (1) lit. b) din GDPR, atunci când Partenerul este o persoană fizică, respectiv interesul nostru legitim de a gestiona relația contractuală, atunci când prelucrăm datele reprezentanților unei persoane juridice — art. 6 alin. (1) lit. f) din GDPR), pentru verificarea eligibilității Partenerului și a împuternicirii reprezentanților săi (interesul nostru legitim de a asigura seriozitatea Partenerilor prezentați pe Site), pentru facturare și arhivare (obligație legală — art. 6 alin. (1) lit. c) din GDPR) și pentru constatarea, exercitarea sau apărarea drepturilor noastre.

Datele membrilor echipei sau ale specialiștilor pe care Partenerul alege să le publice în profilul său (de exemplu, nume, funcție, calificări, fotografie) sunt publice și sunt afișate la cererea Partenerului, care răspunde pentru informarea acestor persoane și pentru temeiul publicării. La cererea persoanei vizate sau a Partenerului, eliminăm aceste date din profil.
{% endif %}

{% if marketplace.unclaimed_profiles %}
### Profilurile de firmă create din surse publice

Pentru a oferi un director cât mai complet, creăm profiluri pentru firmele din domeniile acoperite de Site, folosind informații disponibile public (de exemplu, denumirea, adresa, numărul de telefon, adresa de e-mail de contact, site-ul, programul și categoria de activitate), preluate din site-ul firmei, din registrele publice și din hărțile sau directoarele online. Atunci când firma este o persoană fizică autorizată sau când datele de contact privesc o persoană fizică, aceste informații sunt date cu caracter personal.

Prelucrăm aceste date în temeiul interesului nostru legitim de a oferi un director complet și util și al interesului firmelor de a fi găsite de clienți (art. 6 alin. (1) lit. f) din GDPR). Am evaluat că acest interes nu prevalează asupra drepturilor dumneavoastră, întrucât datele sunt deja publice, sunt folosite în scopul pentru care au fost publicate, adică pentru contactarea firmei de către clienți, și vă puteți opune oricând prelucrării. Vă informăm despre existența profilului, despre sursa datelor și despre prezenta Politică la prima comunicare cu dumneavoastră și cel târziu în termen de o lună de la crearea profilului (art. 14 alin. (3) din GDPR). Puteți solicita oricând corectarea datelor sau eliminarea profilului, la adresa {{ contact.privacy_email | default(contact.email) }}.
{% endif %}

{% if business.b2b_prospecting %}
### Firmele cărora le adresăm oferte

Prelucrăm datele firmelor cărora le putem adresa o ofertă și ale persoanelor de contact ale acestora (de exemplu, denumirea firmei, site-ul, codul fiscal, localitatea, numele și funcția persoanei de contact, numărul de telefon și adresa de e-mail profesională, starea discuțiilor și notițele echipei noastre). Datele provin din surse publice, precum site-ul firmei, registrele publice, hărțile și directoarele online sau profilurile profesionale publice, ori din cererea pe care ne-ați transmis-o dumneavoastră.

Folosim aceste date pentru a lua legătura cu firma, pentru a pregăti și a prezenta o ofertă și pentru a ține evidența discuțiilor, în temeiul interesului nostru legitim de a ne dezvolta activitatea prin abordarea firmelor care ar putea avea nevoie de serviciile noastre (art. 6 alin. (1) lit. f) din GDPR). Considerăm că interesele și drepturile dumneavoastră nu prevalează asupra acestui interes, întrucât datele provin din surse publice, privesc în principal firme și activitatea lor profesională, nu sunt folosite în alt scop și vă puteți opune oricând prelucrării. Vă informăm despre prezenta Politică, despre sursa datelor și despre dreptul de opoziție la prima luare de contact și cel târziu în termen de o lună de la obținerea datelor (art. 14 alin. (3) din GDPR).

**Nu vă transmitem comunicări comerciale prin e-mail, SMS sau alte mijloace de comunicații electronice fără acordul dumneavoastră prealabil și expres** (art. 12 alin. (1) din Legea nr. 506/2004). Dacă vă opuneți prelucrării, ștergem datele despre firmă și păstrăm, cât timp este necesar pentru a nu vă mai contacta, numai informațiile minime care ne permit să respectăm această opțiune.
{% endif %}

{% if signals.analytics %}
### Analiza traficului și a utilizării Site-ului

Pentru a înțelege modul în care este utilizat Site-ul și pentru a-l îmbunătăți, folosim instrumente de analiză care colectează, prin module cookie sau tehnologii similare, date precum: identificatori online ai dispozitivului sau ai browserului, adresa IP (după caz, trunchiată sau pseudonimizată), paginile vizitate, durata vizitei, sursa traficului, tipul dispozitivului și al browserului, precum și localizarea aproximativă (la nivel de țară sau oraș).

Aceste instrumente sunt activate **numai după ce v-ați exprimat consimțământul** prin bannerul de cookie-uri, potrivit art. 4 alin. (5) din Legea nr. 506/2004. Temeiul juridic al prelucrării ulterioare a datelor este consimțământul dumneavoastră (art. 6 alin. (1) lit. a) din GDPR). Vă puteți retrage oricând consimțământul din setările de cookie-uri, la fel de simplu cum l-ați acordat. Furnizorii instrumentelor de analiză sunt indicați în secțiunea 8 și în Politica de cookie-uri.
{% endif %}

{% if signals.advertising %}
### Publicitate personalizată și remarketing

Cu consimțământul dumneavoastră, exprimat prin bannerul de cookie-uri, utilizăm module cookie, pixeli de urmărire și tehnologii similare ale unor parteneri de publicitate pentru a vă afișa, pe Site și pe alte site-uri sau rețele sociale, reclame adaptate intereselor dumneavoastră, pentru a măsura eficiența campaniilor noastre și pentru a crea audiențe publicitare. În acest scop pot fi prelucrate: identificatori online, adresa IP, informații despre paginile vizitate și acțiunile efectuate pe Site (de exemplu, adăugarea unui produs în coș sau finalizarea unei comenzi), precum și informații despre dispozitiv și browser.

Această activitate implică **crearea de profiluri** în scop publicitar, care nu produce efecte juridice asupra dumneavoastră și nu vă afectează în mod similar într-o măsură semnificativă. Temeiul juridic este consimțământul dumneavoastră (art. 4 alin. (5) din Legea nr. 506/2004 și art. 6 alin. (1) lit. a) din GDPR). Dacă refuzați sau vă retrageți consimțământul, veți vedea în continuare reclame, dar acestea nu vor mai fi personalizate pe baza activității dumneavoastră pe Site.

În ceea ce privește colectarea și transmiterea datelor prin pixelii sau instrumentele partenerilor de publicitate, putem avea calitatea de **operatori asociați** împreună cu partenerul respectiv, în sensul art. 26 din GDPR; pentru prelucrările ulterioare efectuate de partener în scopuri proprii, acesta este operator independent, iar informațiile despre prelucrare se regăsesc în politica sa de confidențialitate. La cerere, vă punem la dispoziție elementele esențiale ale acordului dintre operatorii asociați. Partenerii de publicitate sunt indicați în secțiunea 8 și în Politica de cookie-uri.
{% endif %}

{% if signals.ugc or signals.reviews %}
### Recenzii, comentarii și alt conținut publicat

Dacă publicați pe Site recenzii, comentarii, evaluări sau alt conținut, prelucrăm numele sau pseudonimul afișat, conținutul publicat, data publicării, eventualele răspunsuri la acesta și, după caz, informația că sunteți client verificat. Conținutul publicat este vizibil public{% if signals.reviews %}; recenziile sunt afișate împreună cu {{ reviews.display_name | default("prenumele și inițiala numelui de familie ale autorului") }} și cu data publicării{% endif %}. Temeiul juridic este executarea contractului privind utilizarea Site-ului (art. 6 alin. (1) lit. b) din GDPR), interesul nostru legitim de a menține un sistem de evaluare corect, de a modera conținutul și de a verifica autenticitatea recenziilor (art. 6 alin. (1) lit. f) din GDPR) și, pentru soluționarea sesizărilor și a contestațiilor, obligațiile care ne revin potrivit Regulamentului (UE) 2022/2065 privind serviciile digitale (art. 6 alin. (1) lit. c) din GDPR). Vă rugăm să nu includeți în conținutul publicat date personale ale altor persoane sau date sensibile.
{% if reviews.anonymised_on_deletion %}

După ștergerea contului, recenziile publicate rămân afișate fără elementele care permit identificarea autorului, pentru a păstra integritatea sistemului de evaluare.
{% endif %}

### Sesizările privind conținutul ilegal și moderarea

Dacă ne semnalați un conținut pe care îl considerați ilegal sau contrar termenilor Site-ului, prelucrăm numele și adresa dumneavoastră de e-mail, motivele sesizării, conținutul semnalat și corespondența aferentă; prelucrăm, de asemenea, datele autorului conținutului vizat. Folosim aceste date pentru a analiza sesizarea, pentru a hotărî măsurile necesare, pentru a comunica decizia celor implicați și pentru a soluționa eventualele contestații, în temeiul obligațiilor care ne revin potrivit art. 16, 17 și 20 din Regulamentul (UE) 2022/2065 (art. 6 alin. (1) lit. c) din GDPR) și al interesului nostru legitim de a menține Site-ul sigur (art. 6 alin. (1) lit. f) din GDPR). Identitatea persoanei care face sesizarea nu este comunicată autorului conținutului, cu excepția cazurilor în care acest lucru este strict necesar sau este cerut de lege. În cazurile prevăzute de lege, comunicăm autorităților competente informațiile privind conținutul ilegal și persoanele implicate.
{% endif %}

{% if business.ai_features or signals.ai %}
### Funcționalități bazate pe inteligență artificială

Site-ul pune la dispoziție funcționalități bazate pe sisteme de inteligență artificială (de exemplu, asistent virtual, generare sau recomandare de conținut). Atunci când le utilizați, vă informăm în mod clar că interacționați cu un sistem de inteligență artificială. Prelucrăm datele pe care le introduceți (întrebări, texte, fișiere încărcate), răspunsurile generate și date tehnice privind utilizarea, în scopul furnizării funcționalității solicitate, al asigurării securității și al prevenirii utilizării abuzive.

Temeiul juridic este executarea contractului privind utilizarea serviciului (art. 6 alin. (1) lit. b) din GDPR) și interesul nostru legitim de a asigura securitatea și buna funcționare a serviciului (art. 6 alin. (1) lit. f) din GDPR). Datele pot fi prelucrate de furnizorul modelului de inteligență artificială, în calitate de persoană împuternicită, conform secțiunii 8.

{% if ai.trains_on_user_data %}
Utilizăm datele introduse de dumneavoastră și pentru îmbunătățirea și antrenarea modelelor sau a funcționalităților noastre, numai cu consimțământul dumneavoastră prealabil (art. 6 alin. (1) lit. a) din GDPR), pe care îl puteți retrage oricând din setări sau la adresa {{ contact.privacy_email | default(contact.email) }}.
{% else %}
Nu folosim datele introduse de dumneavoastră pentru antrenarea modelelor de inteligență artificială, iar contractele încheiate cu furnizorii noștri nu le permit acestora să folosească datele în acest scop.
{% endif %}

Rezultatele generate de sistemele de inteligență artificială pot conține erori; vă recomandăm să le verificați înainte de a vă baza pe ele. Vă rugăm să nu introduceți în aceste funcționalități date sensibile sau date personale ale altor persoane.
{% endif %}

{% if business.processes_cnp %}
### Prelucrarea codului numeric personal (CNP)

Prelucrăm codul numeric personal numai în situațiile în care acesta este necesar potrivit legii sau pentru scopul declarat (de exemplu, [DE COMPLETAT: situațiile concrete în care se prelucrează CNP-ul]). Atunci când prelucrarea CNP-ului se întemeiază pe interesul legitim, aplicăm garanțiile prevăzute la art. 4 alin. (2) din Legea nr. 190/2018: măsuri tehnice și organizatorice adecvate pentru reducerea la minimum a datelor și asigurarea securității acestora, desemnarea unui responsabil cu protecția datelor, termene de stocare stabilite în funcție de natura datelor și scopul prelucrării și instruirea periodică a persoanelor care prelucrează aceste date.
{% endif %}

{% if indirect_sources %}
### Date pe care nu le-am obținut direct de la dumneavoastră

În anumite situații primim date despre dumneavoastră din alte surse, după cum urmează:

| Categorii de date | Sursa |
|---|---|
{% for s in indirect_sources -%}
| {{ s.data_categories }} | {{ s.source }} |
{% endfor %}

Scopurile și temeiurile juridice ale acestor prelucrări sunt cele indicate în secțiunea 4. Vă informăm cu privire la aceste prelucrări într-un termen rezonabil, dar nu mai târziu de o lună de la obținerea datelor sau, dacă datele sunt folosite pentru a comunica cu dumneavoastră, cel târziu la momentul primei comunicări (art. 14 alin. (3) din GDPR).
{% endif %}

### Securitatea, jurnalele și prevenirea abuzurilor

Pentru a proteja Site-ul{% if signals.accounts %}, conturile utilizatorilor{% endif %} și datele pe care le prelucrăm, păstrăm jurnale tehnice (de exemplu, jurnalele serverului{% if signals.accounts %} și jurnalul acțiunilor efectuate în conturi, care arată cine a făcut o schimbare administrativă sau financiară, când și de la ce adresă IP{% endif %}) și folosim mecanisme de limitare a încercărilor de autentificare și de deosebire a vizitatorilor reali de programele automate. Temeiul juridic este interesul nostru legitim de a asigura securitatea serviciului și de a preveni fraudele, spamul și alte abuzuri (art. 6 alin. (1) lit. f) din GDPR), precum și obligațiile de securitate care ne revin potrivit art. 32 din GDPR. Acolo unde este posibil, jurnalele înregistrează numai faptul că o informație a fost modificată, nu și valoarea acesteia.

## 6. Sunteți obligat să ne furnizați datele?

Furnizarea datelor este voluntară. Totuși, anumite date sunt necesare pentru încheierea sau executarea unui contract ori sunt cerute de lege (de exemplu, datele necesare emiterii facturii). Datele obligatorii sunt marcate ca atare în formulare. Dacă nu ni le furnizați, nu vom putea da curs solicitării dumneavoastră, încheia contractul sau presta serviciul respectiv. Refuzul de a vă exprima consimțământul pentru prelucrările bazate pe consimțământ (de exemplu, newsletter, cookie-uri de analiză sau de marketing) nu are nicio consecință asupra accesului la Site sau la serviciile noastre, cu excepția faptului că nu veți beneficia de funcționalitatea respectivă.

## 7. Decizii individuale automatizate și crearea de profiluri

{% if automated_decisions.exists %}
Luăm următoarele decizii bazate exclusiv pe prelucrarea automată a datelor, inclusiv crearea de profiluri, care produc efecte juridice asupra dumneavoastră sau vă afectează în mod similar într-o măsură semnificativă:

{{ automated_decisions.description }}

Aceste decizii sunt luate numai în cazurile permise de art. 22 alin. (2) din GDPR (necesitatea pentru încheierea sau executarea unui contract, autorizarea prin lege ori consimțământul dumneavoastră explicit). Aveți dreptul de a obține intervenție umană din partea noastră, de a vă exprima punctul de vedere și de a contesta decizia, scriindu-ne la {{ contact.privacy_email | default(contact.email) }}. Nu utilizăm în aceste decizii date genetice, biometrice sau privind sănătatea decât cu consimțământul dumneavoastră explicit, în condițiile art. 3 din Legea nr. 190/2018.
{% else %}
Nu luăm decizii bazate exclusiv pe prelucrarea automată a datelor, inclusiv crearea de profiluri, care să producă efecte juridice asupra dumneavoastră sau să vă afecteze în mod similar într-o măsură semnificativă, în sensul art. 22 din GDPR.{% if signals.advertising %} Crearea de profiluri în scop publicitar descrisă în secțiunea „Publicitate personalizată și remarketing” nu are asemenea efecte și se realizează numai cu consimțământul dumneavoastră.{% endif %}
{% endif %}
{% if business.marketplace %}

Ordinea de afișare a rezultatelor și a profilurilor pe Site{% if ranking.paid %} și afișarea listărilor promovate{% endif %} sunt procese automate care nu produc efecte juridice asupra dumneavoastră și nu vă afectează în mod similar într-o măsură semnificativă; parametrii lor principali sunt descriși în termenii și condițiile Site-ului{% if ranking.page_url %} și în pagina [{{ ranking.page_url }}]({{ ranking.page_url }}){% endif %}.
{% endif %}
{% if service.automated_moderation %}

Folosim instrumente automate pentru a semnala conținutul sau activitatea care pot încălca legea ori termenii Site-ului (de exemplu, spam, conținut duplicat sau trafic artificial). Măsurile care rezultă din aceste semnale pot fi oricând reexaminate, la cererea dumneavoastră, de o persoană din echipa noastră, prin mijloacele indicate în secțiunea 12.
{% endif %}

## 8. Cui transmitem datele

Datele dumneavoastră sunt accesate numai de personalul nostru autorizat, care are obligația de confidențialitate, și pot fi transmise următoarelor categorii de destinatari, numai în măsura necesară scopurilor descrise:

- **persoane împuternicite** care prestează servicii în numele nostru (găzduire și infrastructură IT, e-mail, asistență pentru clienți, contabilitate{% if signals.analytics %}, analiză statistică{% endif %}{% if signals.newsletter %}, transmiterea newsletterului{% endif %}{% if signals.payments %}, procesarea plăților{% endif %}{% if business.ai_features or signals.ai %}, furnizarea modelelor de inteligență artificială{% endif %}), cu care am încheiat contracte potrivit art. 28 din GDPR și care au obligația de a prelucra datele numai conform instrucțiunilor noastre;
{% if marketplace.lead_requests -%}
- **Partenerii** cărora le adresați cereri de ofertă sau de informații, care devin operatori independenți ai datelor primite, conform secțiunii „Cererile de ofertă transmise Partenerilor”;
{% endif -%}
{% if business.saas or business.marketplace -%}
- **titularul contului** în care ați fost invitat, care vede datele dumneavoastră de utilizator al contului;
{% endif -%}
{% if business.sells_goods -%}
- **firme de curierat și transport**{% if delivery.carriers %} ({{ delivery.carriers }}){% endif %}, pentru livrarea comenzilor;
{% endif -%}
{% if signals.advertising -%}
- **parteneri de publicitate**, care pot acționa ca operatori asociați sau operatori independenți, conform secțiunii „Publicitate personalizată și remarketing”;
{% endif -%}
- **consultanți profesionali** (avocați, auditori, experți contabili), care au o obligație legală sau contractuală de confidențialitate;
- **autorități și instituții publice** (de exemplu, Agenția Națională de Administrare Fiscală, Autoritatea Națională pentru Protecția Consumatorilor, instanțe judecătorești, organe de urmărire penală), atunci când avem obligația legală de a le transmite date sau pentru apărarea drepturilor noastre;
- **un eventual succesor**, în cazul unei reorganizări, fuziuni sau vânzări a afacerii, cu respectarea garanțiilor prevăzute de lege.

Principalele persoane împuternicite și ceilalți destinatari cărora le transmitem date sunt:

{% if processors %}
| Destinatar | Serviciu / scop | Țara în care sunt prelucrate datele | Garanții pentru transferul în afara SEE |
|---|---|---|---|
{% for p in processors -%}
| {{ p.name }} | {{ p.purpose }} | {{ p.country }} | {{ p.transfer_mechanism | default("Nu este cazul (date prelucrate în SEE)") }} |
{% endfor %}
{% else %}
[DE COMPLETAT: lista persoanelor împuternicite și a destinatarilor — denumire, scop, țara prelucrării, garanții pentru transfer]
{% endif %}

## 9. Transferul datelor în afara Spațiului Economic European

{% if transfers.outside_eea %}
Unii dintre destinatarii indicați în secțiunea 8 prelucrează date în afara Spațiului Economic European (SEE). Efectuăm astfel de transferuri numai dacă este asigurat un nivel adecvat de protecție, potrivit capitolului V din GDPR, pe baza unuia dintre următoarele mecanisme:

- o **decizie a Comisiei Europene privind caracterul adecvat** al nivelului de protecție din țara respectivă (art. 45 din GDPR) — inclusiv, pentru Statele Unite ale Americii, Cadrul UE-SUA privind confidențialitatea datelor (EU-U.S. Data Privacy Framework), în cazul destinatarilor certificați în cadrul acestuia;
- **clauzele contractuale standard** adoptate de Comisia Europeană (art. 46 alin. (2) lit. c) din GDPR), însoțite, după caz, de măsuri suplimentare de protecție;
- în mod excepțional, una dintre derogările prevăzute la art. 49 din GDPR.

Mecanismul aplicabil fiecărui destinatar este indicat în tabelul din secțiunea 8. Puteți obține o copie a garanțiilor adecvate (de exemplu, a clauzelor contractuale standard) scriindu-ne la {{ contact.privacy_email | default(contact.email) }}.
{% else %}
Nu transferăm datele dumneavoastră cu caracter personal în afara Spațiului Economic European. Dacă vom face acest lucru în viitor, vom actualiza Politica și vom asigura garanțiile prevăzute de capitolul V din GDPR.
{% endif %}

## 10. Cât timp păstrăm datele

Păstrăm datele cu caracter personal numai pe durata necesară îndeplinirii scopurilor pentru care au fost colectate sau pe durata impusă de lege, după cum urmează:

{% if retention %}
| Categorie de date | Perioada de păstrare | Justificare |
|---|---|---|
{% for r in retention -%}
| {{ r.data_category }} | {{ r.period }} | {{ r.basis }} |
{% endfor %}
{% else %}
[DE COMPLETAT: perioadele de păstrare pentru fiecare categorie de date și justificarea lor]
{% endif %}

Pentru stabilirea perioadelor de păstrare avem în vedere: durata relației contractuale, termenele legale de arhivare (de exemplu, cele prevăzute de legislația financiar-contabilă), termenul general de prescripție de 3 ani prevăzut de Codul civil pentru eventuale pretenții și, pentru prelucrările bazate pe consimțământ, momentul retragerii acestuia. La expirarea perioadelor de păstrare, datele sunt șterse sau anonimizate ireversibil.{% if security.backup_retention %} Datele șterse se mai păstrează în copiile de siguranță cel mult {{ security.backup_retention }}, după care se șterg odată cu expirarea acestor copii.{% endif %} După ștergerea datelor sau a contului, păstrăm numai datele pe care legea ne obligă să le păstrăm (de exemplu, documentele financiar-contabile) și, în temeiul interesului nostru legitim, informațiile minime necesare pentru a dovedi încheierea contractelor și pentru a respecta opțiunea dumneavoastră de a nu mai fi contactat.

## 11. Cum protejăm datele

Aplicăm măsuri tehnice și organizatorice adecvate pentru a proteja datele împotriva distrugerii, pierderii, modificării, divulgării sau accesului neautorizat (art. 32 din GDPR), printre care:{% if security.measures %}

{% for m in security.measures -%}
- {{ m }};
{% endfor %}
{% else %} criptarea comunicațiilor dintre browser și Site (HTTPS), controlul și limitarea accesului la date pe principiul necesității, autentificarea securizată, copii de siguranță, actualizarea periodică a sistemelor și instruirea personalului.{% endif %}

Furnizorii noștri au obligații contractuale de confidențialitate și securitate. {% if signals.accounts %}Sunteți responsabil pentru păstrarea confidențialității parolei contului dumneavoastră. {% endif %}Transmiterea informațiilor prin internet nu este niciodată complet sigură, însă aplicăm măsurile de mai sus pentru a reduce riscurile. Dacă are loc o încălcare a securității datelor care prezintă un risc ridicat pentru drepturile și libertățile dumneavoastră, vă vom informa fără întârzieri nejustificate, potrivit art. 34 din GDPR.

## 12. Drepturile dumneavoastră

În legătură cu datele dumneavoastră cu caracter personal, beneficiați de următoarele drepturi, prevăzute la art. 15–22 din GDPR:

- **Dreptul de acces** (art. 15) — de a obține confirmarea că prelucrăm sau nu date care vă privesc și, în caz afirmativ, acces la acestea și la informații despre prelucrare, inclusiv o copie a datelor.
- **Dreptul la rectificare** (art. 16) — de a obține corectarea datelor inexacte și completarea datelor incomplete{% if signals.accounts %}; o parte dintre date le puteți corecta direct din setările contului{% endif %}.
- **Dreptul la ștergerea datelor („dreptul de a fi uitat”)** (art. 17) — de a obține ștergerea datelor, de exemplu atunci când acestea nu mai sunt necesare, când v-ați retras consimțământul sau când v-ați opus prelucrării, cu excepția cazurilor în care păstrarea lor este necesară pentru îndeplinirea unei obligații legale sau pentru constatarea, exercitarea sau apărarea unui drept în instanță.
- **Dreptul la restricționarea prelucrării** (art. 18) — de a obține limitarea prelucrării, de exemplu pe perioada în care verificăm exactitatea datelor contestate sau temeinicia opoziției dumneavoastră.
- **Dreptul la portabilitatea datelor** (art. 20) — de a primi datele pe care ni le-ați furnizat într-un format structurat, utilizat în mod curent și care poate fi citit automat și de a solicita transmiterea lor către un alt operator, atunci când prelucrarea se bazează pe consimțământ sau pe un contract și se efectuează prin mijloace automate.
- **Dreptul de opoziție** (art. 21) — vezi mai jos.
- **Dreptul de a nu face obiectul unei decizii bazate exclusiv pe prelucrarea automată**, inclusiv crearea de profiluri, care produce efecte juridice sau vă afectează în mod similar într-o măsură semnificativă (art. 22).
- **Dreptul de a vă retrage consimțământul** în orice moment, atunci când prelucrarea se bazează pe consimțământ (art. 7 alin. (3)), fără a afecta legalitatea prelucrării efectuate pe baza consimțământului înainte de retragerea acestuia. Retragerea este la fel de simplă ca acordarea consimțământului.

> **Dreptul de opoziție.** Aveți dreptul de a vă opune în orice moment, din motive legate de situația dumneavoastră particulară, prelucrării datelor care se întemeiază pe interesul nostru legitim (art. 6 alin. (1) lit. f) din GDPR), inclusiv creării de profiluri pe această bază. În acest caz nu vom mai prelucra datele, cu excepția situației în care demonstrăm motive legitime și imperioase care prevalează asupra intereselor, drepturilor și libertăților dumneavoastră sau în care prelucrarea are drept scop constatarea, exercitarea sau apărarea unui drept în instanță. **Vă puteți opune oricând, fără nicio justificare, prelucrării datelor în scop de marketing direct**, inclusiv creării de profiluri legate de marketingul direct; în acest caz, datele nu vor mai fi prelucrate în acest scop (art. 21 alin. (2) și (3) din GDPR).

**Cum vă exercitați drepturile.** Ne puteți transmite o cerere prin e-mail la **{{ contact.privacy_email | default(contact.email) }}**{% if dpo.appointed %} sau direct responsabilului cu protecția datelor, la **{{ dpo.email }}**{% endif %}, ori prin poștă, la adresa **{{ contact.address | default(company.address) }}**. Pentru a vă proteja datele, este posibil să vă solicităm informații suplimentare necesare confirmării identității dumneavoastră (art. 12 alin. (6) din GDPR).{% if business.processor %} Pentru datele pe care le prelucrăm în numele clienților noștri, vă rugăm să vă adresați clientului respectiv, conform secțiunii 2.{% endif %}

Vă răspundem fără întârzieri nejustificate și în cel mult **o lună** de la primirea cererii. Acest termen poate fi prelungit cu încă două luni, atunci când este necesar, ținând seama de complexitatea și numărul cererilor; în acest caz vă vom informa în termenul inițial de o lună, indicând motivele întârzierii (art. 12 alin. (3) din GDPR). Exercitarea drepturilor este gratuită. Dacă cererile sunt în mod vădit nefondate sau excesive, în special din cauza caracterului lor repetitiv, putem percepe o taxă rezonabilă sau putem refuza să dăm curs cererii (art. 12 alin. (5) din GDPR). Vom comunica fiecărui destinatar căruia i-au fost divulgate datele orice rectificare, ștergere sau restricționare, cu excepția cazului în care acest lucru se dovedește imposibil sau presupune eforturi disproporționate (art. 19 din GDPR).

## 13. Dreptul de a depune o plângere

Dacă considerați că prelucrarea datelor dumneavoastră încalcă legislația privind protecția datelor, aveți dreptul de a depune o plângere la autoritatea de supraveghere (art. 77 din GDPR). Vă încurajăm să ne contactați mai întâi, pentru a putea rezolva împreună situația. În România, autoritatea de supraveghere este:

**Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP)**
B-dul G-ral. Gheorghe Magheru nr. 28-30, sector 1, cod poștal 010336, București, România
Telefon: +40.318.059.211 / +40.318.059.212 · Fax: +40.318.059.602
E-mail: anspdcp@dataprotection.ro · Site: [www.dataprotection.ro](https://www.dataprotection.ro)
Informații privind depunerea plângerilor: [www.dataprotection.ro/?page=Plangeri_pagina_principala](https://www.dataprotection.ro/?page=Plangeri_pagina_principala)

Puteți depune plângerea și la autoritatea de supraveghere din statul membru în care vă aveți reședința obișnuită sau locul de muncă ori în care a avut loc pretinsa încălcare. De asemenea, aveți dreptul de a vă adresa instanței judecătorești competente (art. 79 din GDPR).

## 14. Datele minorilor

{% if business.children_users %}
Anumite servicii ale Site-ului pot fi utilizate și de minori. În cazul serviciilor societății informaționale oferite direct unui copil, atunci când prelucrarea se bazează pe consimțământ, prelucrarea datelor unui copil cu vârsta sub 16 ani este legală numai dacă și în măsura în care consimțământul este acordat sau autorizat de titularul răspunderii părintești (art. 8 din GDPR). Depunem eforturi rezonabile, ținând seama de tehnologiile disponibile, pentru a verifica existența acestei autorizări: [DE COMPLETAT: mecanismul de verificare a vârstei și a acordului părintesc]. Nu folosim datele minorilor pentru publicitate personalizată sau creare de profiluri în scop de marketing.
{% else %}
Site-ul și serviciile noastre nu se adresează persoanelor cu vârsta sub 16 ani.{% if signals.accounts and service.min_age %} Contul poate fi creat numai de persoane care au împlinit vârsta de {{ service.min_age }} ani.{% endif %} Nu colectăm în mod intenționat date ale acestora. Dacă aflăm că am colectat, pe baza consimțământului, date ale unui copil sub 16 ani fără acordul titularului răspunderii părintești (art. 8 din GDPR), le vom șterge fără întârziere. Dacă sunteți părinte sau tutore și considerați că copilul dumneavoastră ne-a furnizat date, vă rugăm să ne contactați la {{ contact.privacy_email | default(contact.email) }}.
{% endif %}

## 15. Modificarea Politicii

Putem actualiza periodic această Politică, de exemplu pentru a reflecta modificări ale legislației sau ale activităților noastre de prelucrare. Versiunea în vigoare este publicată permanent pe Site, cu indicarea datei intrării în vigoare. Actualizăm Politica și înainte de introducerea unor funcționalități noi care implică prelucrarea datelor dumneavoastră. Dacă modificările sunt semnificative, vă vom informa în mod vizibil pe Site{% if signals.accounts %}, printr-o notificare în cont{% endif %} sau, dacă avem datele dumneavoastră de contact, prin e-mail, înainte ca acestea să producă efecte. Dacă intenționăm să prelucrăm datele într-un alt scop decât cel pentru care au fost colectate, vă vom informa în prealabil, potrivit art. 13 alin. (3) și art. 14 alin. (4) din GDPR.

## 16. Legislația aplicabilă

Prezenta Politică este guvernată de Regulamentul (UE) 2016/679 (GDPR), de Legea nr. 190/2018 privind măsuri de punere în aplicare a Regulamentului (UE) 2016/679, de Legea nr. 506/2004 privind prelucrarea datelor cu caracter personal și protecția vieții private în sectorul comunicațiilor electronice și de celelalte dispoziții legale aplicabile din România.

*Ultima actualizare: {{ doc.effective_date }} · Versiunea {{ doc.version }}*
