---
slug: terms-and-conditions
title: Termeni și condiții generali de utilizare a site-ului
inventory_ids: ["001", "002", "006", "007", "013"]
document_type: public
legal_basis: ["Legea 365/2002 art. 5, 6, 11-15", "Legea 8/1996 privind dreptul de autor și drepturile conexe", "Legea 84/1998 privind mărcile și indicațiile geografice", "Legea 193/2000 privind clauzele abuzive", "Legea 363/2007 art. 7 alin. (6)", "Regulamentul (UE) 2022/2065 (DSA) art. 11, 12, 14, 16, 17", "Legea 50/2024", "Legea 506/2004 art. 12", "Codul civil art. 1203", "Codul de procedură civilă art. 113 alin. (1) pct. 8 și art. 126 alin. (2)", "OUG 34/2014 art. 6 alin. (7)"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/37075
    retrieved: 2026-12-21
    used_for: Legea 365/2002 consolidată (ultima modificare 08.10.2024) - informații generale (art. 5, inclusiv alin. (3) introdus prin Legea 50/2024), comunicări comerciale (art. 6), contractare electronică (art. 7-9)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/88290
    retrieved: 2026-12-21
    used_for: Legea 363/2007 art. 7 alin. (6) și Anexa 1 pct. 26-27 - recenziile consumatorilor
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
last_legal_check: 2026-12-21
---

# Termeni și condiții generali de utilizare a site-ului

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

## Despre noi

Site-ul {{ site.url }}{% if site.name %} („{{ site.name }}”){% endif %} (denumit în continuare „Site-ul”) este administrat de **{{ company.legal_name }}**, cu sediul social în {{ company.address }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }}, cod unic de înregistrare {% if company.vat_payer %}RO{% endif %}{{ company.cui }} (denumită în continuare „Societatea”, „noi”). Datele complete de identificare și de contact ale Societății sunt disponibile în pagina „Informații despre companie”.

Ne puteți contacta la adresa de e-mail {{ contact.email }} sau la telefon {{ contact.phone }}.

## Definiții

- **Utilizatorul** – orice persoană care accesează sau utilizează Site-ul, indiferent dacă are sau nu un cont;
- **Consumatorul** – Utilizatorul persoană fizică ce acționează în scopuri din afara activității sale comerciale, industriale, de producție, artizanale sau liberale;
- **Conținutul** – orice text, imagine, grafică, logo, fotografie, material audio sau video, software, bază de date, element de design sau alt material publicat pe Site;
{% if signals.ugc %}- **Conținutul Utilizatorului** – orice conținut publicat, transmis sau încărcat pe Site de un Utilizator (de exemplu, comentarii, recenzii, întrebări, imagini);
{% endif %}- **Termenii** – prezentul document.

## Acceptarea Termenilor

Prezenții Termeni reglementează accesul la Site și utilizarea acestuia. Prin accesarea și utilizarea Site-ului confirmați că ați citit și ați înțeles Termenii. Dacă nu sunteți de acord cu aceștia, vă rugăm să nu utilizați Site-ul.
{% if business.sells_goods or business.sells_digital %}
Cumpărarea produselor prin intermediul Site-ului este guvernată, în plus, de **Termenii și condițiile de vânzare**, care se acceptă în mod expres la plasarea fiecărei comenzi. În caz de neconcordanță, pentru comenzi au prioritate Termenii și condițiile de vânzare.
{% endif %}
Prelucrarea datelor cu caracter personal și utilizarea modulelor cookie sunt descrise în **Politica de confidențialitate** și în **Politica de cookie-uri**, disponibile pe Site.

## Accesul la Site și utilizarea permisă

Accesul la Site este gratuit. Costurile de conectare la internet sunt suportate de Utilizator, potrivit tarifelor furnizorului său de servicii.

Puteți utiliza Site-ul exclusiv în scopuri legale și în conformitate cu prezenții Termeni. Este interzis, în special:

- să utilizați Site-ul într-un mod care încalcă legislația în vigoare sau drepturile terților;
- să încercați să obțineți acces neautorizat la Site, la conturile altor Utilizatori, la servere sau la rețelele conectate la Site;
- să introduceți viruși, programe malițioase sau orice alt cod dăunător ori să perturbați funcționarea Site-ului (inclusiv prin atacuri de tip „denial of service”);
- să extrageți în mod sistematic Conținutul sau date de pe Site prin mijloace automate (roboți, „scraping”, „crawling”), cu excepția motoarelor de căutare care respectă fișierul robots.txt și a cazurilor permise de lege;
- să utilizați Site-ul pentru transmiterea de comunicări comerciale nesolicitate;
- să vă dați drept o altă persoană sau să furnizați date false.

Ne rezervăm dreptul de a restricționa sau suspenda accesul Utilizatorilor care încalcă prezenții Termeni, proporțional cu gravitatea încălcării și cu informarea acestora, în măsura în care legea permite.
{% if signals.accounts %}
## Contul de utilizator

Anumite funcționalități ale Site-ului necesită crearea unui cont. Vă obligați să furnizați date reale, complete și actualizate și să păstrați confidențialitatea datelor de autentificare. Sunteți responsabil pentru activitatea desfășurată prin contul dumneavoastră și ne veți anunța de îndată dacă suspectați o utilizare neautorizată a acestuia.

Puteți închide oricând contul, din setările contului sau printr-o solicitare transmisă la {{ contact.email }}. Închiderea contului nu afectează comenzile în curs și nici obligațiile legale de păstrare a anumitor documente.

Putem suspenda sau închide un cont în cazul unei încălcări grave sau repetate a prezenților Termeni, cu informarea prealabilă a titularului și cu indicarea motivelor, cu excepția cazurilor în care legea ne obligă să acționăm imediat.
{% endif %}{% if signals.ugc %}
## Conținutul publicat de Utilizatori

Prin publicarea Conținutului Utilizatorului pe Site, declarați că sunteți titularul drepturilor asupra acestuia sau că aveți dreptul de a-l publica și acordați Societății o licență neexclusivă, gratuită, valabilă pe întreaga durată de protecție a drepturilor și pentru teritoriul întregii lumi, de a-l reproduce, afișa și comunica public pe Site și în canalele de prezentare ale Site-ului, în legătură cu activitatea Societății. Vă păstrați toate drepturile asupra Conținutului Utilizatorului.

Nu este permisă publicarea de conținut ilegal, inclusiv conținut care: încalcă drepturi de proprietate intelectuală; este defăimător, discriminatoriu, obscen sau care incită la ură ori violență; conține date cu caracter personal ale altor persoane fără temei legal; reprezintă publicitate nesolicitată; este fals ori înșelător.

**Moderarea conținutului.** [DE COMPLETAT: momentul moderării (înainte și/sau după publicare) și mijloacele utilizate (verificare umană și/sau instrumente automate, inclusiv decizii algoritmice) - informație obligatorie potrivit art. 14 alin. (1) din Regulamentul (UE) 2022/2065.] Putem elimina conținutul sau putem restricționa vizibilitatea acestuia dacă este ilegal ori contravine prezenților Termeni. Vă vom informa cu privire la orice restricție aplicată conținutului dumneavoastră și la motivele acesteia, precum și cu privire la posibilitatea de a o contesta (art. 14 și 17 din Regulamentul (UE) 2022/2065 privind serviciile digitale).

**Semnalarea conținutului ilegal.** Orice persoană ne poate semnala conținut pe care îl consideră ilegal, prin e-mail la {{ contact.email }}{% if signals.reviews %} sau prin butonul de raportare afișat lângă fiecare recenzie{% endif %}. Notificarea trebuie să cuprindă: explicarea motivelor pentru care conținutul este considerat ilegal; localizarea exactă a conținutului (adresa URL); numele și adresa de e-mail ale persoanei care face notificarea (cu excepția anumitor infracțiuni prevăzute de lege); declarația de bună-credință privind exactitatea informațiilor (art. 16 din Regulamentul (UE) 2022/2065). Vă confirmăm primirea notificării și vă comunicăm decizia luată.

**Punct unic de contact.** Punctul unic de contact pentru comunicarea cu autoritățile statelor membre, cu Comisia Europeană și cu Utilizatorii, în sensul art. 11 și 12 din Regulamentul (UE) 2022/2065, este adresa de e-mail {{ contact.email }}. Comunicarea se poate face în limba română sau în limba engleză.
{% endif %}{% if signals.reviews %}
## Recenzii

Recenziile publicate pe Site reflectă opinia autorilor lor. [DE COMPLETAT: dacă și cum se verifică faptul că recenziile provin de la consumatori care au utilizat sau au achiziționat efectiv produsul - informație obligatorie potrivit art. 7 alin. (6) din Legea nr. 363/2007.] Nu publicăm și nu comandăm recenzii false și nu modificăm conținutul recenziilor pentru a le denatura sensul. Afișăm atât recenziile pozitive, cât și pe cele negative.
{% endif %}
## Drepturi de proprietate intelectuală

© {{ company.legal_name }}. Toate drepturile rezervate.

Site-ul și întregul Conținut, inclusiv textele, imaginile, fotografiile, elementele grafice, logourile, mărcile, denumirile comerciale, software-ul și bazele de date, sunt protejate de Legea nr. 8/1996 privind dreptul de autor și drepturile conexe, de Legea nr. 84/1998 privind mărcile și indicațiile geografice și de celelalte dispoziții legale privind proprietatea intelectuală și aparțin Societății sau sunt utilizate de aceasta în baza unei licențe.

Puteți vizualiza Conținutul și îl puteți tipări sau salva exclusiv pentru uz personal, necomercial. Fără acordul nostru prealabil, scris, sunt interzise copierea, reproducerea, distribuirea, modificarea, publicarea, transmiterea, comunicarea publică sau orice altă utilizare a Conținutului, în tot sau în parte, cu excepția situațiilor permise expres de lege (de exemplu, citarea, cu indicarea sursei). Preluarea de scurte extrase, însoțite de indicarea sursei și de un link activ către pagina de origine, este permisă în limitele dreptului de citare.

Nicio prevedere a Termenilor nu vă acordă vreo licență sau vreun drept asupra mărcilor ori a altor drepturi de proprietate intelectuală ale Societății sau ale terților.

## Informațiile de pe Site

Depunem toate eforturile rezonabile pentru ca informațiile publicate pe Site să fie corecte, complete și actualizate. Cu toate acestea, Conținutul cu caracter general (articole, ghiduri, recomandări) are scop exclusiv informativ și nu reprezintă consultanță de specialitate; deciziile luate pe baza acestuia vă aparțin.
{% if business.sells_goods or business.sells_digital %}
Informațiile privind produsele, prețurile, disponibilitatea și condițiile de vânzare sunt guvernate de Termenii și condițiile de vânzare. Erorile vădite de preț sunt tratate conform acestora.
{% endif %}
## Link-uri către alte site-uri

Site-ul poate conține link-uri către site-uri administrate de terți. Aceste link-uri sunt furnizate pentru comoditatea Utilizatorilor. Nu controlăm și nu răspundem pentru conținutul, politicile de confidențialitate sau practicile acestor site-uri; accesarea lor se face pe propriul risc, iar utilizarea lor este guvernată de termenii stabiliți de operatorii respectivi. Includerea unui link nu înseamnă că aprobăm conținutul site-ului respectiv.

## Disponibilitatea și securitatea Site-ului

Ne străduim ca Site-ul să fie disponibil în permanență, însă accesul poate fi întrerupt temporar pentru mentenanță, actualizări sau din motive tehnice ori independente de voința noastră. Luăm măsuri tehnice și organizatorice rezonabile pentru protejarea Site-ului; vă rugăm să ne semnalați orice vulnerabilitate de securitate la {{ contact.email }}.

## Răspundere

Societatea răspunde, în condițiile legii, pentru prejudiciile cauzate cu intenție sau din culpă gravă, precum și în toate cazurile în care legea nu permite limitarea răspunderii.

În limitele permise de lege, Societatea nu răspunde pentru:

- întreruperile temporare ale Site-ului sau erorile tehnice care nu îi sunt imputabile;
- prejudiciile cauzate de utilizarea Site-ului cu încălcarea prezenților Termeni;
- conținutul site-urilor terților accesate prin link-uri de pe Site{% if signals.ugc %} și Conținutul Utilizatorilor, în condițiile art. 6 din Regulamentul (UE) 2022/2065, cu excepția cazului în care, după ce a luat cunoștință de caracterul ilegal al acestuia, nu a acționat prompt pentru eliminarea lui{% endif %};
- prejudiciile cauzate de viruși sau programe malițioase care nu au putut fi prevenite prin măsurile de securitate uzuale.

Nicio prevedere a Termenilor nu limitează sau exclude drepturile pe care Consumatorii le au potrivit legislației privind protecția consumatorilor și nici răspunderea care nu poate fi limitată potrivit legii. Clauzele care ar avea un astfel de efect nu sunt opozabile Consumatorilor (Legea nr. 193/2000 privind clauzele abuzive din contractele încheiate între profesioniști și consumatori).
{% if signals.newsletter %}
## Comunicări comerciale

Vă transmitem comunicări comerciale prin e-mail (newsletter) doar dacă v-ați exprimat în prealabil consimțământul expres (art. 6 alin. (1) din Legea nr. 365/2002 și art. 12 din Legea nr. 506/2004). Vă puteți retrage oricând consimțământul, gratuit, prin linkul de dezabonare inclus în fiecare mesaj sau printr-o solicitare la {{ contact.privacy_email | default(contact.email) }}. Fiecare comunicare comercială este clar identificabilă ca atare și indică expeditorul.
{% endif %}
## Modificarea Termenilor

Putem modifica prezenții Termeni pentru a reflecta modificări legislative, ale funcționalităților Site-ului sau ale activității noastre. Versiunea în vigoare este publicată permanent pe Site, cu indicarea datei de la care se aplică. Modificările se aplică de la data publicării și nu afectează comenzile deja plasate sau drepturile dobândite anterior.{% if signals.accounts %} Titularii de cont vor fi informați prin e-mail despre modificările importante cu cel puțin 15 zile înainte de intrarea lor în vigoare.{% endif %}

## Legea aplicabilă, limba și soluționarea litigiilor

Prezenții Termeni sunt guvernați de legea română. Dacă sunteți Consumator cu reședința obișnuită în alt stat membru al Uniunii Europene, această alegere nu vă privează de protecția oferită de dispozițiile imperative ale legii statului dumneavoastră de reședință.

Termenii sunt redactați în limba română. Eventualele versiuni în alte limbi au caracter informativ; în caz de neconcordanță, prevalează versiunea în limba română.

Orice reclamație privind Site-ul ne poate fi transmisă la {{ contact.complaints_email | default(contact.email) }}. Vom încerca să soluționăm pe cale amiabilă orice neînțelegere.
{% if business.b2c %}
Consumatorii se pot adresa, de asemenea, Autorității Naționale pentru Protecția Consumatorilor (https://anpc.ro) și, pentru soluționarea alternativă a litigiilor, Direcției de soluționare alternativă a litigiilor din cadrul ANPC, prin platforma https://reclamatiisal.anpc.ro. Litigiile cu Consumatorii sunt de competența instanței de la domiciliul Consumatorului (art. 113 alin. (1) pct. 8 din Codul de procedură civilă).
{% endif %}{% if business.b2b %}
În raporturile cu Utilizatorii profesioniști, litigiile se soluționează de instanțele competente de la sediul Societății, dacă Utilizatorul profesionist a acceptat în mod expres această clauză, în condițiile art. 1203 din Codul civil.
{% endif %}
## Contact

{{ company.legal_name }}
{{ contact.address | default(company.address) }}
E-mail: {{ contact.email }} · Telefon: {{ contact.phone }}
