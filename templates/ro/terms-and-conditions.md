---
slug: terms-and-conditions
title: Termeni și condiții generali de utilizare a site-ului
inventory_ids: ["001", "002", "006", "007", "013", "099", "100", "137", "140"]
document_type: public
legal_basis:
  - "Legea 365/2002 art. 5, 6, 8, 11-15"
  - "Legea 8/1996 privind dreptul de autor și drepturile conexe (inclusiv dreptul sui generis al fabricantului bazei de date)"
  - "Legea 84/1998 privind mărcile și indicațiile geografice"
  - "Legea 193/2000 privind clauzele abuzive"
  - "Legea 363/2007 art. 7 alin. (4^1) și (6), Anexa nr. 1 pct. 24, 26 și 27"
  - "OUG 34/2014 art. 2 pct. 17-18, art. 3 alin. (1^1), art. 6^1, art. 9-11^1 — doar pentru conturi de consumator și piețe online"
  - "OUG 141/2021 art. 18 — modificarea serviciilor digitale furnizate consumatorilor"
  - "Regulamentul (UE) 2022/2065 (DSA) art. 6, 8, 11, 12, 14, 16, 17, 18, 20, 21, 23, 27"
  - "Legea 50/2024"
  - "Legea 506/2004 art. 12"
  - "Codul civil art. 1203, art. 1351, art. 1355"
  - "Codul de procedură civilă art. 113 alin. (1) pct. 8 și art. 126 alin. (2)"
  - "OUG 34/2014 art. 6 alin. (7)"
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/37075
    retrieved: 2026-12-21
    used_for: Legea 365/2002 consolidată (ultima modificare 08.10.2024) - informații generale (art. 5, inclusiv alin. (3) introdus prin Legea 50/2024), comunicări comerciale (art. 6), contractare electronică (art. 7-9)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/88290
    retrieved: 2026-12-21
    used_for: Legea 363/2007 consolidată la 27.03.2026 - art. 7 alin. (4^1) (parametrii principali de clasare), art. 7 alin. (6) (recenziile consumatorilor), Anexa 1 pct. 24 (plata pentru clasare superioară), pct. 26-27 (recenzii neverificate și false)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: OUG 34/2014 consolidată - art. 2 pct. 17-18 (piața online), art. 3 alin. (1^1) (servicii digitale în schimbul datelor cu caracter personal), art. 6^1 (informații suplimentare pe piețele online), art. 11^1 (funcția de retragere)
  - url: https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf
    retrieved: 2026-12-21
    used_for: rolul ANCOM ca coordonator al serviciilor digitale (Legea 50/2024) și obligațiile DSA pentru furnizorii de servicii intermediare
  - url: https://lawinsider.com/ro/contracts/6EdKPD1pbOV
    retrieved: 2026-12-21
    used_for: structura și formulările uzuale românești pentru termeni de utilizare a site-ului (conținut, drepturi de autor, răspundere, obligațiile utilizatorilor, actualizare)
  - url: https://artizandelegal.substack.com/p/31-cum-creezi-termenii-si-conditiile
    retrieved: 2026-12-21
    used_for: lista secțiunilor recomandate (acceptare, proprietate intelectuală, obligațiile utilizatorilor, răspundere, lege aplicabilă, reclamații)
  - url: https://www.emag.ro/help/termeni-si-conditii/
    retrieved: 2026-12-21
    used_for: secțiunile privind utilizarea site-ului, proprietatea intelectuală, recenziile și comentariile utilizatorilor
  - url: https://intercom.help/SellaviRO/ro/articles/12276458-pagina-termeni-și-condiții-șablon
    retrieved: 2026-12-21
    used_for: formulări privind utilizarea site-ului, modificarea termenilor și legea aplicabilă
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "secțiunile condiționale pentru platforme (rolul Societății, Parteneri, Cereri de ofertă, parametrii de clasare, listări promovate), contul (vârstă, cont unic, încheierea contractului, retragerea din contractul gratuit), regulile recenziilor, moderarea și contestațiile DSA, licența asupra conținutului utilizatorilor, răspunderea, comunicările, modificarea termenilor și dispozițiile finale"
last_legal_check: 2026-12-21
---

# Termeni și condiții generali de utilizare a site-ului

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

## Despre noi

Site-ul {{ site.url }}{% if site.name %} („{{ site.name }}”){% endif %} (denumit în continuare „Site-ul”) este administrat de **{{ company.legal_name }}**, cu sediul social în {{ company.address }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }}, cod unic de înregistrare {% if company.vat_payer %}RO{% endif %}{{ company.cui }} (denumită în continuare „Societatea”, „noi”). Datele complete de identificare și de contact ale Societății sunt disponibile în pagina „Informații despre companie”.

Ne puteți contacta la adresa de e-mail {{ contact.email }} sau la telefon {{ contact.phone }}.

## Definiții

Termenii scriși cu majusculă au, în cuprinsul prezentului document, înțelesul de mai jos, atât la singular, cât și la plural.

- **Utilizatorul** – orice persoană care accesează sau utilizează Site-ul, indiferent dacă are sau nu un cont;
- **Consumatorul** – Utilizatorul persoană fizică ce acționează în scopuri din afara activității sale comerciale, industriale, de producție, artizanale sau liberale;
- **Conținutul** – orice text, imagine, grafică, logo, fotografie, material audio sau video, software, bază de date, element de design sau alt material publicat pe Site;
{% if signals.ugc or signals.reviews %}- **Conținutul Utilizatorului** – orice conținut publicat, transmis sau încărcat pe Site de un Utilizator (de exemplu, comentarii, recenzii, întrebări, imagini);
{% endif %}{% if signals.reviews %}- **Recenzia** – evaluarea, sub forma unei note și, după caz, a unui text, publicată de un Utilizator pe Site cu privire la {{ reviews.subject | default("produsele sau serviciile prezentate pe Site") }};
{% endif %}{% if business.marketplace %}- **Partenerul** – persoana juridică sau persoana fizică autorizată care își prezintă pe Site, în calitate de profesionist independent, activitatea, produsele, serviciile, ofertele sau anunțurile, pe baza termenilor aplicabili Partenerilor;
- **Profilul** – pagina publică a unui Partener sau a uneia dintre locațiile acestuia, cuprinzând informațiile publicate de Partener{% if marketplace.unclaimed_profiles %} sau, în cazul profilurilor nerevendicate, informațiile preluate de Societate din surse publice{% endif %};
- **Conținutul Partenerului** – orice informație sau material publicat de un Partener pe Site, inclusiv descrieri, fotografii, program, prețuri, oferte, produse, servicii și anunțuri;
{% endif %}{% if marketplace.lead_requests %}- **Cererea de ofertă** – solicitarea transmisă de un Utilizator unui Partener prin formularul pus la dispoziție pe Site, prin care solicită informații, o ofertă sau contactarea de către Partener;
{% endif %}{% if ranking.paid %}- **Listarea promovată** – afișarea unui Profil sau a unui element de Conținut al Partenerului într-o poziție ori într-o secțiune evidențiată, în schimbul unei sume plătite de Partener Societății, marcată ca atare;
{% endif %}- **Termenii** – prezentul document.

## Acceptarea Termenilor

Prezenții Termeni reglementează accesul la Site și utilizarea acestuia. Prin accesarea și utilizarea Site-ului confirmați că ați citit și ați înțeles Termenii, în forma în vigoare la data accesării. Dacă nu sunteți de acord cu aceștia, vă rugăm să nu utilizați Site-ul.{% if signals.accounts %} Pentru funcționalitățile care presupun crearea unui cont, vă solicităm acceptarea expresă a Termenilor, prin bifarea căsuței dedicate.{% endif %}
{% if business.sells_goods or business.sells_digital %}
Cumpărarea produselor prin intermediul Site-ului este guvernată, în plus, de **Termenii și condițiile de vânzare**, care se acceptă în mod expres la plasarea fiecărei comenzi. În caz de neconcordanță, pentru comenzi au prioritate Termenii și condițiile de vânzare.
{% endif %}
Prelucrarea datelor cu caracter personal și utilizarea modulelor cookie sunt descrise în **Politica de confidențialitate** și în **Politica de cookie-uri**, disponibile pe Site.{% if signals.reviews or signals.ugc %} Regulile detaliate privind publicarea, moderarea și contestarea conținutului sunt cuprinse în **Politica de recenzii și moderare**{% if links.review_policy %} ({{ links.review_policy }}){% endif %}, care face parte integrantă din Termeni.{% endif %}
{% if business.marketplace %}
Raporturile dintre Societate și Parteneri sunt reglementate de **Termenii și condițiile pentru Parteneri**{% if links.business_terms %} ({{ links.business_terms }}){% endif %}, document distinct, care se aplică acestora în calitate de profesioniști.
{% endif %}{% if business.marketplace %}
## Ce este Site-ul și care este rolul Societății

{% if marketplace.transactions %}Site-ul este o piață online, în sensul art. 2 pct. 17 din Ordonanța de urgență a Guvernului nr. 34/2014, prin care Partenerii își oferă produsele sau serviciile, iar Utilizatorii pot încheia contracte la distanță direct cu aceștia. Pentru fiecare ofertă afișăm, înainte ca dumneavoastră să fiți obligat prin contract (art. 6^1 din Ordonanța de urgență a Guvernului nr. 34/2014):

- dacă Partenerul care oferă produsele sau serviciile este sau nu un profesionist, potrivit declarației făcute de acesta Societății;
- atunci când Partenerul nu este profesionist, faptul că drepturile consumatorilor prevăzute de legislația Uniunii Europene privind protecția consumatorilor nu se aplică contractului încheiat cu acesta;
- modul în care obligațiile legate de contract sunt împărțite între Partener și Societate: {{ marketplace.obligations_split }}.

Vânzătorul fiecărui produs sau prestatorul fiecărui serviciu este Partenerul indicat în pagina ofertei, iar contractul se încheie între Utilizator și Partener. Identitatea Partenerului este afișată în mod clar în fiecare ofertă.{% else %}Site-ul este un director online prin care Partenerii își prezintă activitatea, produsele, serviciile, ofertele și anunțurile, iar Utilizatorii le pot consulta{% if marketplace.lead_requests %}, pot transmite Cereri de ofertă{% endif %} și pot contacta Partenerii direct, la datele de contact afișate în Profil.

Societatea pune la dispoziție mijloacele tehnice de publicare a Conținutului Partenerilor și de punere în legătură a Utilizatorilor cu Partenerii. Societatea nu vinde produsele sau serviciile prezentate pe Site, nu încasează sume în numele Partenerilor, nu intermediază încheierea contractelor și nu este parte la acestea. Orice contract de rezervare, de achiziție sau de prestare de servicii se încheie direct între Utilizator și Partener, în condițiile stabilite de Partener, iar executarea acestuia este în sarcina exclusivă a Partenerului. Atunci când Site-ul afișează produse cu legătură către site-ul Partenerului, prețul și condițiile de vânzare aplicabile sunt cele afișate pe site-ul Partenerului la momentul achiziției.{% endif %}

Partenerii acționează ca profesioniști independenți. Societatea nu supervizează, nu controlează și nu garantează activitatea Partenerilor, calitatea, legalitatea sau disponibilitatea produselor și a serviciilor acestora și nici exactitatea Conținutului Partenerului, care este publicat pe răspunderea fiecărui Partener. Societatea nu are o obligație generală de monitorizare a Conținutului Partenerilor (art. 8 din Regulamentul (UE) 2022/2065), însă îl moderează potrivit secțiunii „Moderarea conținutului, sesizările și contestațiile”.
{% if marketplace.labels %}
Mențiunile afișate în Profiluri ({{ marketplace.labels }}) indică nivelul de abonament ales de Partener sau parcurgerea unui anumit proces de înregistrare și nu reprezintă o certificare, o recomandare sau o garanție din partea Societății cu privire la Partener.
{% endif %}
**Cum ordonăm rezultatele.** Ordinea în care Profilurile și Conținutul Partenerilor sunt afișate în rezultatele căutării și în listele de pe Site se stabilește pe baza următorilor parametri principali, enumerați în ordinea importanței lor, împreună cu motivul pentru care contează fiecare (art. 7 alin. (4^1) din Legea nr. 363/2007 și art. 27 din Regulamentul (UE) 2022/2065):

{% if ranking.parameters %}{% for r in ranking.parameters %}{{ loop.index }}. **{{ r.parameter }}**, întrucât {{ r.reason }};
{% endfor %}{% else %}[DE COMPLETAT: parametrii principali de clasare, în ordinea importanței, fiecare cu motivul pentru care contează]
{% endif %}
{% if ranking.page_url %}Descrierea acestor parametri este disponibilă și în pagina [{{ ranking.page_url }}]({{ ranking.page_url }}), accesibilă direct din paginile cu rezultatele căutării.{% endif %}{% if ranking.options %} Puteți modifica ordinea de afișare astfel: {{ ranking.options }}.{% endif %}
{% if ranking.paid %}
**Listările promovate.** Partenerii pot plăti pentru afișarea evidențiată a Profilurilor sau a Conținutului lor. Listările promovate sunt afișate cu mențiunea „{{ ranking.paid_label | default("Promovat") }}” și cu denumirea Partenerului care a plătit afișarea, astfel încât să puteți distinge între rezultatele afișate contra cost și cele afișate exclusiv pe baza parametrilor de mai sus (Legea nr. 363/2007, Anexa nr. 1 pct. 24). Conținutul cu caracter publicitar publicat de Parteneri este marcat ca atare. Plata nu influențează Recenziile și nota medie.
{% endif %}{% endif %}
## Accesul la Site și utilizarea permisă

Accesul la Site este gratuit. Costurile de conectare la internet sunt suportate de Utilizator, potrivit tarifelor furnizorului său de servicii.

Puteți utiliza Site-ul exclusiv în scopuri legale și în conformitate cu prezenții Termeni. Este interzis, în special:

- să utilizați Site-ul într-un mod care încalcă legislația în vigoare sau drepturile terților;
- să încercați să obțineți acces neautorizat la Site, la conturile altor Utilizatori, la servere sau la rețelele conectate la Site ori să exploatați vulnerabilități tehnice ale acestuia;
- să introduceți viruși, programe malițioase sau orice alt cod dăunător ori să perturbați funcționarea Site-ului sau utilizarea acestuia de către alte persoane (inclusiv prin atacuri de tip „denial of service”, cereri repetate sau trafic artificial);
- să extrageți în mod sistematic Conținutul sau date de pe Site prin mijloace automate (roboți, „scraping”, „crawling”), cu excepția motoarelor de căutare care respectă fișierul robots.txt și a cazurilor permise de lege;
- să utilizați Site-ul pentru transmiterea de comunicări comerciale nesolicitate{% if business.marketplace %} sau să folosiți datele de contact ale Partenerilor ori ale altor persoane, obținute prin Site, în alt scop decât cel pentru care au fost publicate, inclusiv pentru culegerea lor în baze de date{% endif %};
- să vă dați drept o altă persoană, să furnizați date false{% if signals.accounts %}, să creați conturi multiple sau să folosiți contul altei persoane{% endif %};
- să afirmați că acționați în numele Societății sau că o declarație a dumneavoastră este aprobată de Societate.

Ne rezervăm dreptul de a restricționa sau suspenda accesul Utilizatorilor care încalcă prezenții Termeni, proporțional cu gravitatea încălcării și cu informarea acestora, în măsura în care legea permite{% if signals.ugc or signals.reviews %}, potrivit secțiunii „Moderarea conținutului, sesizările și contestațiile”{% endif %}, precum și, după caz, de a sesiza autoritățile competente.
{% if signals.accounts %}
## Contul de utilizator

Anumite funcționalități ale Site-ului necesită crearea unui cont. Crearea și utilizarea contului sunt gratuite, cu excepția serviciilor pentru care prețul este indicat în mod expres, iar contractul privind contul se încheie pe durată nedeterminată și încetează prin închiderea contului.

{% if service.min_age %}Contul poate fi creat numai de persoane fizice care au împlinit vârsta de {{ service.min_age }} ani; prin crearea contului declarați că îndepliniți această condiție. {% endif %}Fiecare persoană își poate crea un singur cont. Contul este personal și nu poate fi transferat sau folosit de altă persoană. Vă obligați să furnizați date reale, complete și actualizate pe toată durata utilizării contului și să păstrați confidențialitatea datelor de autentificare. Sunteți responsabil pentru activitatea desfășurată prin contul dumneavoastră și ne veți anunța de îndată, la {{ contact.email }}, dacă suspectați o utilizare neautorizată a acestuia.{% if accounts.social_login %} Vă puteți autentifica și printr-un furnizor extern de identitate ({{ accounts.social_login }}), caz în care se aplică și condițiile furnizorului respectiv.{% endif %}

**Încheierea contractului privind contul** (art. 8 din Legea nr. 365/2002). Contractul se încheie în limba română, prin parcurgerea următoarelor etape tehnice: completarea formularului de înregistrare; verificarea și, după caz, corectarea datelor introduse înainte de trimitere, revenind la câmpurile completate; bifarea căsuței de acceptare a Termenilor; confirmarea adresei de e-mail. Vă confirmăm crearea contului prin e-mail. Termenii în forma acceptată sunt stocați de Societate, pot fi consultați oricând pe Site și pot fi descărcați sau tipăriți. {% if business.codes_of_conduct %}Societatea a aderat la următoarele coduri de conduită, care pot fi consultate prin mijloace electronice: {% for c in business.codes_of_conduct %}{{ c }}{% if not loop.last %}; {% endif %}{% endfor %}.{% else %}La data prezentei versiuni, Societatea nu a declarat aderarea la vreun cod de conduită relevant în sensul art. 8 alin. (1) lit. e) din Legea nr. 365/2002.{% endif %}

Puteți închide oricând contul, fără costuri și fără a fi necesară o justificare, din setările contului sau printr-o solicitare transmisă la {{ contact.email }}. Închiderea contului are ca efect încetarea contractului privind contul și pierderea accesului la istoricul și la conținutul asociat acestuia; ea nu afectează comenzile în curs și nici obligațiile legale de păstrare a anumitor documente.{% if reviews.anonymised_on_deletion %} Recenziile publicate anterior pot rămâne afișate pe Site într-o formă care nu permite identificarea autorului, în condițiile Politicii de confidențialitate.{% endif %}
{% if business.b2c and accounts.consumer_withdrawal %}
**Dreptul de retragere din contractul privind contul.** În calitate de Consumator, aveți dreptul de a vă retrage din contractul privind contul, fără a invoca un motiv și fără costuri, în termen de 14 zile de la crearea acestuia (art. 3 alin. (1^1) și art. 9 din Ordonanța de urgență a Guvernului nr. 34/2014). Vă puteți exercita dreptul folosind funcția „Retrageți-vă din contract aici”{% if accounts.withdrawal_path %}, disponibilă în {{ accounts.withdrawal_path }}{% endif %} pe toată această perioadă (art. 11^1 din Ordonanța de urgență a Guvernului nr. 34/2014), sau printr-o declarație neechivocă transmisă la {{ contact.complaints_email | default(contact.email) }}, pentru care puteți folosi modelul de formular de la sfârșitul prezenților Termeni. Termenul de retragere este respectat dacă trimiteți comunicarea înainte de expirarea celor 14 zile. Vă confirmăm fără întârziere, pe e-mail, primirea declarației de retragere, cu data și ora acesteia. Întrucât contul este gratuit, retragerea nu presupune nicio rambursare, iar efectele ei sunt cele ale închiderii contului. Dreptul de retragere nu afectează dreptul de a închide contul în orice moment.
{% endif %}
Putem suspenda sau închide un cont dacă informațiile furnizate sunt false ori incomplete sau în cazul unei încălcări grave ori repetate a prezenților Termeni, cu informarea titularului și cu indicarea motivelor{% if signals.ugc or signals.reviews %}, potrivit procedurii din secțiunea „Moderarea conținutului, sesizările și contestațiile”{% endif %}, cu excepția cazurilor în care legea ne obligă să acționăm imediat sau ne interzice informarea.
{% endif %}{% if marketplace.lead_requests %}
## Cererile de ofertă și contactarea Partenerilor

Prin formularul de Cerere de ofertă puteți transmite unui Partener o solicitare de informații sau de ofertă, indicând datele cerute de formular și mesajul dumneavoastră. Prin transmiterea Cererii solicitați să fiți contactat de Partener și sunteți de acord ca datele din Cerere să fie transmise acestuia, în scopul de a vă răspunde. Transmiterea Cererilor de ofertă și contactarea Partenerilor sunt gratuite.

Societatea transmite Cererea numai Partenerului căruia îi este adresată și nu garantează că Partenerul va răspunde, termenul în care va răspunde, conținutul răspunsului, prețul sau disponibilitatea. Răspunsul Partenerului, negocierea și încheierea oricărui contract au loc direct între dumneavoastră și Partener. Partenerul prelucrează datele primite în calitate de operator independent și este obligat, prin termenii aplicabili Partenerilor, să le folosească numai pentru a vă răspunde și să nu le folosească în scop de marketing fără acordul dumneavoastră; orice abatere ne-o puteți semnala la {{ contact.email }}.

Putem contacta persoana care a transmis o Cerere pentru a verifica ori a completa informațiile din aceasta și putem refuza transmiterea Cererilor incomplete, vădit false, repetate sau care nu au legătură cu obiectul Site-ului. Este interzisă transmiterea de Cereri în scop de testare, de prospectare comercială, de culegere a datelor de contact ale Partenerilor sau în orice alt scop decât obținerea de informații ori de oferte pentru nevoi proprii.
{% endif %}{% if signals.ugc or signals.reviews %}
## Conținutul publicat de Utilizatori

Conținutul Utilizatorului rămâne al dumneavoastră. Prin publicarea acestuia pe Site, declarați că sunteți titularul drepturilor asupra lui sau că aveți dreptul de a-l publica și că publicarea nu încalcă drepturile altor persoane și acordați Societății o licență neexclusivă, gratuită, valabilă pentru teritoriul întregii lumi și pe durata protecției legale a drepturilor, de a-l găzdui, reproduce, afișa și comunica public pe Site și în canalele de prezentare ale Site-ului, precum și de a-l adapta tehnic în scop de formatare sau de moderare, în legătură cu funcționarea și promovarea Site-ului{% if reviews.anonymised_on_deletion %}, inclusiv după închiderea contului, într-o formă care nu permite identificarea autorului{% endif %}.

Nu este permisă publicarea de conținut ilegal sau contrar Termenilor, inclusiv conținut care: încalcă drepturi de proprietate intelectuală, dreptul la imagine sau dreptul la viață privată; este defăimător, discriminatoriu, obscen ori care incită la ură sau violență; conține date cu caracter personal ale altor persoane fără temei legal; reprezintă publicitate nesolicitată sau cuprinde legături către alte site-uri în afara funcțiilor puse la dispoziție în acest scop; este fals ori înșelător. Fiecare Utilizator răspunde pentru Conținutul pe care îl publică.
{% endif %}{% if signals.reviews %}
## Recenzii

Recenziile reflectă opinia autorilor lor și trebuie să descrie experiența personală, reală și directă a autorului cu {{ reviews.subject | default("produsele sau serviciile evaluate") }}. Recenziile trebuie să fie redactate într-un limbaj civilizat, chiar și atunci când experiența a fost negativă, și nu pot cuprinde date cu caracter personal ale altor persoane, acuzații privind săvârșirea unor infracțiuni care nu pot fi dovedite, publicitate, legături către alte site-uri, coduri promoționale sau date de contact.

**Cum verificăm proveniența recenziilor** (art. 7 alin. (6) din Legea nr. 363/2007). {% if reviews.verified %}Publicăm numai recenzii provenite de la consumatori care au utilizat sau au achiziționat efectiv {{ reviews.subject | default("produsele sau serviciile evaluate") }}, pe care le verificăm astfel:{% elif reviews.verified is defined %}Nu verificăm individual dacă fiecare autor a utilizat sau a achiziționat efectiv {{ reviews.subject | default("produsele sau serviciile evaluate") }}, însă luăm următoarele măsuri rezonabile pentru a limita recenziile neautentice:{% else %}[DE COMPLETAT: reviews.verified — dacă se verifică faptul că recenziile provin de la consumatori care au utilizat sau au achiziționat efectiv produsul ori serviciul] Măsurile pe care le luăm sunt:{% endif %}

{% if reviews.verification_measures %}{% for m in reviews.verification_measures %}- {{ m }};
{% endfor %}{% else %}- [DE COMPLETAT: reviews.verification_measures — măsurile concrete de verificare a recenziilor]
{% endif %}
Nu publicăm și nu comandăm recenzii false, nu prezentăm recenziile în mod înșelător, nu modificăm conținutul recenziilor pentru a le denatura sensul și nu eliminăm recenziile pentru simplul motiv că sunt negative (Legea nr. 363/2007, Anexa nr. 1 pct. 26 și 27). Toate recenziile publicate și nemoderate sunt accesibile, atât cele pozitive, cât și cele negative.{% if reviews.incentives %} Unele recenzii sunt publicate în urma unei invitații însoțite de un avantaj ({{ reviews.incentives }}); acordarea avantajului nu depinde de caracterul pozitiv sau negativ al recenziei, iar recenziile respective sunt marcate ca atare.{% endif %}

Sunt interzise oferirea sau primirea de avantaje în schimbul unor recenzii pozitive ori al retragerii unor recenzii negative, condiționarea unei recenzii de obținerea unui avantaj, publicarea de recenzii în numele altei persoane{% if business.marketplace %}, precum și publicarea de recenzii de către Partenerul evaluat, de către angajații ori rudele acestuia sau de către concurenții săi{% endif %}.{% if reviews.owner_reply %} Partenerul evaluat poate publica un răspuns la fiecare Recenzie, cu respectarea acelorași reguli.{% endif %}
{% endif %}{% if signals.ugc or signals.reviews or business.marketplace %}
## Moderarea conținutului, sesizările și contestațiile

Societatea găzduiește Conținutul Utilizatorilor{% if business.marketplace %} și Conținutul Partenerilor{% endif %} și nu are o obligație generală de a-l monitoriza (art. 8 din Regulamentul (UE) 2022/2065 privind serviciile digitale – „DSA”). Verificăm conținutul {{ moderation.timing }}, {% if service.automated_moderation %}folosind atât instrumente automate (de exemplu, filtre care semnalează conținutul duplicat, publicat în serie sau din conturi cu caracteristici suspecte), cât și verificarea de către persoane din echipa noastră{% else %}prin verificarea de către persoane din echipa noastră, fără a folosi decizii exclusiv automate{% endif %} (art. 14 alin. (1) DSA). Moderarea privește numai respectarea legii și a Termenilor și se face cu diligență, în mod obiectiv și proporțional, ținând seama de drepturile și interesele legitime ale tuturor părților implicate.

**Semnalarea conținutului ilegal.** Orice persoană ne poate semnala conținut pe care îl consideră ilegal sau contrar Termenilor, prin e-mail la {{ contact.abuse_email | default(contact.email) }}{% if service.report_url %}, prin formularul disponibil la {{ service.report_url }}{% endif %}{% if signals.reviews %} sau prin butonul de raportare afișat lângă fiecare recenzie{% endif %}. Notificarea trebuie să cuprindă (art. 16 alin. (2) DSA): explicarea suficient de justificată a motivelor pentru care conținutul este considerat ilegal; localizarea exactă a conținutului (adresa URL); numele și adresa de e-mail ale persoanei care face notificarea, cu excepția notificărilor privind infracțiunile prevăzute la art. 3-7 din Directiva 2011/93/UE, care pot fi transmise și anonim; declarația de bună-credință privind exactitatea și caracterul complet al informațiilor. Confirmăm primirea notificării și comunicăm persoanei care a făcut-o, fără întârzieri nejustificate, decizia luată și căile de atac disponibile.

**Măsurile pe care le putem lua.** În funcție de gravitatea încălcării, putem: ascunde temporar conținutul pe durata verificării; elimina conținutul sau restricționa vizibilitatea acestuia; restricționa anumite funcționalități; suspenda sau închide contul autorului; sesiza autoritățile competente. Dacă aflăm de informații care dau naștere unei suspiciuni privind săvârșirea unei infracțiuni care implică o amenințare la adresa vieții sau a siguranței persoanelor, informăm de îndată autoritățile competente (art. 18 DSA).

**Expunerea de motive.** Comunicăm autorului conținutului afectat, pe un suport durabil, cel târziu la momentul aplicării măsurii, o expunere de motive clară și specifică, care cuprinde: măsura luată, întinderea și durata acesteia; faptele și împrejurările avute în vedere, inclusiv dacă decizia a fost luată în urma unei notificări sau din proprie inițiativă; dacă au fost folosite mijloace automate; temeiul legal sau prevederea din Termeni încălcată; căile de atac disponibile (art. 17 DSA). Nu comunicăm expunerea de motive atunci când legea sau o autoritate ne interzice acest lucru.

**Contestații.** Autorul conținutului afectat de o decizie de moderare și persoana care a transmis notificarea pot contesta decizia, gratuit, în termen de 6 luni de la comunicarea acesteia, prin e-mail la {{ contact.abuse_email | default(contact.email) }}{% if service.report_url %} sau prin formularul de la {{ service.report_url }}{% endif %}, indicând motivele. Contestația este analizată sub supravegherea unei persoane calificate, pe cât posibil alta decât cea care a luat decizia inițială, nu exclusiv prin mijloace automate, iar rezultatul motivat vă este comunicat în cel mult {{ moderation.appeal_response_days | default(15) }} zile lucrătoare (art. 20 DSA). Dacă admitem contestația, repunem conținutul sau ridicăm restricția fără întârziere. Decizia luată în urma contestației nu vă împiedică să vă adresați unui organism de soluționare extrajudiciară a litigiilor certificat potrivit art. 21 DSA, Autorității Naționale pentru Administrare și Reglementare în Comunicații (ANCOM), în calitate de coordonator al serviciilor digitale pentru România, sau instanței competente.

**Utilizarea abuzivă.** După un avertisment prealabil, putem suspenda, pentru o perioadă rezonabilă, accesul Utilizatorilor care publică frecvent conținut vădit ilegal, precum și analizarea notificărilor transmise frecvent de persoane care trimit notificări vădit nefondate (art. 23 DSA).

**Punct unic de contact.** Punctul unic de contact pentru comunicarea cu autoritățile statelor membre, cu Comisia Europeană și cu Utilizatorii, în sensul art. 11 și 12 DSA, este adresa de e-mail {{ contact.abuse_email | default(contact.email) }}. Comunicarea se poate face în limba română sau în limba engleză.
{% endif %}
## Drepturi de proprietate intelectuală

© {{ company.legal_name }}. Toate drepturile rezervate.

Site-ul și întregul Conținut, inclusiv structura, designul, textele, imaginile, fotografiile, elementele grafice, logourile, mărcile, denumirile comerciale, codul sursă, software-ul și bazele de date, sunt protejate de Legea nr. 8/1996 privind dreptul de autor și drepturile conexe, de Legea nr. 84/1998 privind mărcile și indicațiile geografice și de celelalte dispoziții legale privind proprietatea intelectuală și aparțin Societății sau sunt utilizate de aceasta în baza unei licențe{% if business.marketplace %}, cu excepția Conținutului Partenerilor, care aparține Partenerilor respectivi și a cărui utilizare în alte scopuri decât consultarea pe Site necesită acordul Partenerului{% endif %}.

Puteți vizualiza Conținutul și îl puteți tipări sau salva exclusiv pentru uz personal, necomercial. Fără acordul nostru prealabil, scris, sunt interzise copierea, reproducerea, distribuirea, modificarea, publicarea, transmiterea, comunicarea publică sau orice altă utilizare a Conținutului, în tot sau în parte, precum și extragerea sau reutilizarea, integral ori într-o parte substanțială, a conținutului bazelor de date ale Site-ului, cu excepția situațiilor permise expres de lege (de exemplu, citarea, cu indicarea sursei). Preluarea de scurte extrase, însoțite de indicarea sursei și de un link activ către pagina de origine, este permisă în limitele dreptului de citare.

Nicio prevedere a Termenilor nu vă acordă vreo licență sau vreun drept asupra mărcilor ori a altor drepturi de proprietate intelectuală ale Societății sau ale terților, în afara dreptului personal, neexclusiv și netransmisibil de a utiliza Site-ul potrivit destinației sale și Termenilor.

## Informațiile de pe Site

Depunem toate eforturile rezonabile pentru ca informațiile publicate pe Site să fie corecte, complete și actualizate. Cu toate acestea, Conținutul cu caracter general (articole, ghiduri, recomandări) are scop exclusiv informativ și nu reprezintă consultanță de specialitate; deciziile luate pe baza acestuia vă aparțin.
{% if business.sells_goods or business.sells_digital %}
Informațiile privind produsele, prețurile, disponibilitatea și condițiile de vânzare sunt guvernate de Termenii și condițiile de vânzare. Erorile vădite de preț sunt tratate conform acestora.
{% endif %}
## Link-uri către alte site-uri

Site-ul poate conține link-uri către site-uri administrate de terți{% if business.marketplace %}, inclusiv către site-urile Partenerilor{% endif %}. Aceste link-uri sunt furnizate pentru comoditatea Utilizatorilor. Nu controlăm și nu răspundem pentru conținutul, prețurile, condițiile de vânzare, politicile de confidențialitate sau practicile acestor site-uri; utilizarea lor este guvernată de termenii stabiliți de operatorii respectivi. Includerea unui link nu înseamnă că aprobăm conținutul site-ului respectiv.

## Disponibilitatea și securitatea Site-ului

Ne străduim ca Site-ul să fie disponibil în permanență, însă accesul poate fi restricționat temporar pentru mentenanță, actualizări, motive de securitate, limitări de capacitate sau din motive tehnice ori independente de voința noastră; anunțăm în prealabil intervențiile programate, atunci când este posibil. Luăm măsuri tehnice și organizatorice rezonabile pentru protejarea Site-ului; vă rugăm să ne semnalați orice vulnerabilitate de securitate la {{ contact.email }}.
{% if signals.accounts and business.b2c %}
Față de Consumatori, răspundem pentru conformitatea funcționalităților furnizate prin cont cu Termenii și cu cerințele legale aplicabile serviciilor digitale, inclusiv pentru furnizarea actualizărilor necesare menținerii conformității, în condițiile Ordonanței de urgență a Guvernului nr. 141/2021.
{% endif %}
Putem modifica, suspenda sau înceta, în tot sau în parte, funcționarea Site-ului{% if signals.accounts %}. Încetarea definitivă a funcționării se anunță titularilor de cont cu cel puțin 30 de zile înainte, cu excepția cazurilor în care este impusă de lege sau de o autoritate, și are ca efect încetarea contractului privind contul{% endif %}.

## Răspundere

Societatea răspunde, în condițiile legii, pentru prejudiciile cauzate cu intenție sau din culpă gravă, pentru vătămarea sănătății ori a integrității fizice, precum și în toate cazurile în care legea nu permite limitarea răspunderii (art. 1355 din Codul civil).

În limitele permise de lege, Societatea nu răspunde pentru:

- întreruperile temporare ale Site-ului sau erorile tehnice care nu îi sunt imputabile;
- prejudiciile cauzate de utilizarea Site-ului cu încălcarea prezenților Termeni ori de dispozitivele, rețelele sau serviciile terților folosite pentru accesarea Site-ului;
- conținutul site-urilor terților accesate prin link-uri de pe Site{% if signals.ugc or signals.reviews or business.marketplace %} și conținutul publicat de Utilizatori{% if business.marketplace %} sau de Parteneri{% endif %}, în condițiile art. 6 din Regulamentul (UE) 2022/2065, cu excepția cazului în care, după ce a luat cunoștință de caracterul ilegal al acestuia, nu a acționat prompt pentru eliminarea lui{% endif %};
{% if business.marketplace %}- produsele și serviciile Partenerilor, {% if marketplace.lead_requests %}răspunsul sau lipsa răspunsului Partenerilor la Cererile de ofertă, {% endif %}încheierea sau executarea contractelor dintre Utilizatori și Parteneri, orice pretenție legată de acestea urmând a fi adresată Partenerului{% if marketplace.transactions %}, în limitele repartizării obligațiilor arătate în secțiunea „Ce este Site-ul și care este rolul Societății”{% endif %};
{% endif %}- prejudiciile cauzate de viruși sau programe malițioase care nu au putut fi prevenite prin măsurile de securitate uzuale.

Nicio prevedere a Termenilor nu limitează sau exclude drepturile pe care Consumatorii le au potrivit legislației privind protecția consumatorilor și nici răspunderea care nu poate fi limitată potrivit legii. Clauzele care ar avea un astfel de efect nu sunt opozabile Consumatorilor (Legea nr. 193/2000 privind clauzele abuzive din contractele încheiate între profesioniști și consumatori).

În condițiile legii, răspundeți față de Societate pentru prejudiciile cauzate acesteia prin încălcarea din culpa dumneavoastră a Termenilor sau a legii.

## Comunicări

{% if signals.accounts %}Vă putem transmite, prin e-mail sau prin notificări în cont, comunicările necesare funcționării Site-ului, cum ar fi confirmările{% if signals.ugc or signals.reviews %}, notificările privind conținutul publicat și deciziile de moderare{% endif %} și modificările Termenilor. Aceste comunicări decurg din raportul contractual și nu reprezintă comunicări comerciale. Comunicările către dumneavoastră se transmit la adresa de e-mail asociată contului; sunteți responsabil pentru actualizarea acesteia.

{% endif %}Vă transmitem comunicări comerciale prin e-mail sau prin alte mijloace electronice doar dacă v-ați exprimat în prealabil consimțământul expres, printr-o căsuță separată, nebifată în prealabil (art. 6 alin. (1) din Legea nr. 365/2002 și art. 12 din Legea nr. 506/2004). Vă puteți retrage oricând consimțământul, gratuit, prin linkul de dezabonare inclus în fiecare mesaj{% if signals.accounts %}, din setările contului{% endif %} sau printr-o solicitare la {{ contact.privacy_email | default(contact.email) }}. Fiecare comunicare comercială este clar identificabilă ca atare și indică expeditorul.

## Modificarea Termenilor

Putem modifica prezenții Termeni pentru a reflecta modificări legislative, ale funcționalităților Site-ului sau ale activității noastre. Versiunea în vigoare este publicată permanent pe Site, cu indicarea datei de la care se aplică. Modificările nu afectează comenzile deja plasate{% if marketplace.lead_requests %}, Cererile de ofertă transmise anterior{% endif %} sau drepturile dobândite anterior.{% if signals.accounts %} Titularii de cont vor fi informați prin e-mail sau prin notificare în cont cu cel puțin 15 zile înainte de intrarea în vigoare a modificărilor, cu excepția modificărilor impuse de lege sau necesare din motive de securitate, care se pot aplica imediat. Dacă nu sunteți de acord cu modificările, puteți închide contul înainte de intrarea lor în vigoare; continuarea utilizării contului după această dată are semnificația acceptării Termenilor modificați.{% if business.b2c %} Dacă o modificare a funcționalităților furnizate prin cont vă afectează negativ într-o măsură care nu este minoră, aveți dreptul, în calitate de Consumator, să încetați contractul fără costuri, în termen de 30 de zile de la informare sau de la modificare, oricare dintre acestea intervine mai târziu (art. 18 din Ordonanța de urgență a Guvernului nr. 141/2021).{% endif %}{% else %} Modificările se aplică de la data publicării.{% endif %}

## Forța majoră și dispoziții finale

Niciuna dintre părți nu răspunde pentru neexecutarea obligațiilor cauzată de un eveniment de forță majoră, astfel cum este definit de art. 1351 din Codul civil, inclusiv de întreruperi majore ale rețelelor de comunicații, atacuri informatice de amploare sau măsuri ale autorităților, pe durata și în limita efectelor acestuia.

Dacă o prevedere a Termenilor este declarată nulă sau inaplicabilă, celelalte prevederi rămân în vigoare, iar prevederea afectată se înlocuiește cu una valabilă, cât mai apropiată de scopul urmărit. Societatea poate cesiona drepturile și obligațiile care decurg din Termeni unei alte societăți, în special în cazul reorganizării sau al transferului Site-ului, fără diminuarea drepturilor și a garanțiilor Utilizatorilor și cu informarea acestora{% if signals.accounts %}; Utilizatorii nu pot cesiona contul sau drepturile care decurg din Termeni{% endif %}. Condițiile specifice publicate pentru anumite campanii sau funcționalități prevalează asupra Termenilor pentru aspectele pe care le reglementează. Termenii nu creează între Societate și Utilizator un raport de mandat, de parteneriat sau de muncă.

## Legea aplicabilă, limba și soluționarea litigiilor

Prezenții Termeni sunt guvernați de legea română. Dacă sunteți Consumator cu reședința obișnuită în alt stat membru al Uniunii Europene, această alegere nu vă privează de protecția oferită de dispozițiile imperative ale legii statului dumneavoastră de reședință.

Termenii sunt redactați în limba română. Eventualele versiuni în alte limbi au caracter informativ; în caz de neconcordanță, prevalează versiunea în limba română.

Orice reclamație privind Site-ul ne poate fi transmisă la {{ contact.complaints_email | default(contact.email) }}. Analizăm reclamațiile și vă răspundem motivat în cel mult {{ complaints.response_days | default(30) }} de zile de la primire. Vom încerca să soluționăm pe cale amiabilă orice neînțelegere.
{% if business.b2c %}
Dacă reclamația unui Consumator nu poate fi soluționată direct, îl informăm, pe un suport durabil, despre posibilitatea de a se adresa entității de soluționare alternativă a litigiilor competente. Consumatorii se pot adresa, de asemenea, Autorității Naționale pentru Protecția Consumatorilor (https://anpc.ro) și, pentru soluționarea alternativă a litigiilor, Direcției de soluționare alternativă a litigiilor din cadrul ANPC, prin platforma https://reclamatiisal.anpc.ro, fără ca aceasta să le afecteze dreptul de a sesiza instanța. Litigiile cu Consumatorii sunt de competența instanței de la domiciliul Consumatorului (art. 113 alin. (1) pct. 8 din Codul de procedură civilă).
{% endif %}{% if business.b2b %}
În raporturile cu Utilizatorii profesioniști, litigiile se soluționează de instanțele competente de la sediul Societății, dacă Utilizatorul profesionist a acceptat în mod expres această clauză, în condițiile art. 1203 din Codul civil.
{% endif %}
## Contact

{{ company.legal_name }}
{{ contact.address | default(company.address) }}
E-mail: {{ contact.email }} · Telefon: {{ contact.phone }}
{% if signals.accounts and business.b2c and accounts.consumer_withdrawal %}
## Model de formular de retragere din contractul privind contul

Completați și trimiteți acest formular numai dacă doriți să vă retrageți din contractul privind contul. În locul formularului puteți folosi funcția „Retrageți-vă din contract aici”{% if accounts.withdrawal_path %} din {{ accounts.withdrawal_path }}{% endif %} sau orice altă declarație neechivocă.

– Către {{ company.legal_name }}, {{ company.address }}, {{ contact.complaints_email | default(contact.email) }}:

– Vă informez prin prezenta cu privire la retragerea mea din contractul referitor la prestarea următorului serviciu: contul de utilizator pe Site-ul {{ site.url }}

– Contul a fost creat la data de ……………………

– Numele consumatorului ……………………

– Adresa de e-mail asociată contului ……………………

– Semnătura consumatorului (doar în cazul în care acest formular este notificat pe hârtie) ……………………

– Data ……………………
{% endif %}
