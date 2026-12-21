---
slug: newsletter-notice
title: Notă de informare privind abonarea la newsletter și comunicările comerciale
inventory_ids: ["017", "111", "112", "113", "114", "115"]
document_type: public
legal_basis:
  - "Regulamentul (UE) 2016/679 (GDPR) art. 4 pct. 11, art. 6 alin. (1) lit. a), art. 7, art. 8, art. 13, art. 21 alin. (2)-(4)"
  - "Legea nr. 506/2004 art. 12 (comunicări nesolicitate, inclusiv excepția pentru clienții existenți — alin. (2)) și art. 4 alin. (5) (pixeli de urmărire în e-mailuri)"
  - "Legea nr. 365/2002 privind comerțul electronic, republicată, art. 6 (comunicări comerciale)"
  - "Hotărârea CJUE din 13 noiembrie 2025, Inteligo Media, C-654/23"
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/56973
    retrieved: 2026-12-21
    used_for: textul consolidat al art. 12 și art. 13 din Legea nr. 506/2004 (consimțământ expres, excepția pentru clienți, identitatea expeditorului și adresa de dezabonare)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/77218
    retrieved: 2026-12-21
    used_for: art. 6 din Legea nr. 365/2002 — consimțământul expres prealabil și condițiile comunicărilor comerciale (identificabile, expeditor identificat, oferte promoționale clare)
  - url: https://www.matheson.com/insights/cjeu-clarifies-direct-marketing-rules-under-eprivacy-directive/
    retrieved: 2026-12-21
    used_for: rezumatul hotărârii C-654/23 Inteligo Media (newsletterul ca marketing direct; noțiunea de „vânzare”; raportul cu art. 6 GDPR)
  - url: https://www.edpb.europa.eu/system/files/2025-02/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_ro.pdf
    retrieved: 2026-12-21
    used_for: pct. 47-51 — pixelii de urmărire din e-mailuri intră sub incidența art. 5 alin. (3) din Directiva 2002/58/CE
  - url: https://www.avocatnet.ro/articol_53860/Comunic%C4%83rile-comerciale-prin-po%C8%99t%C4%83-electronic%C4%83-Probleme-juridice-asociate.html
    retrieved: 2026-12-21
    used_for: interpretarea în practica românească a condițiilor cumulative pentru comunicările comerciale prin e-mail
  - url: https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/legal-grounds-processing-data/can-data-received-third-party-be-used-marketing_ro
    retrieved: 2026-12-21
    used_for: regulile privind listele de contacte obținute de la terți și respectarea opoziției la marketing direct
  - url: https://www.sumup.com/ro-ro/confidentialitate/
    retrieved: 2026-12-21
    used_for: formularea distincției dintre comunicările de marketing și comunicările necesare furnizării serviciului
last_legal_check: 2026-12-21
---

# Notă de informare privind abonarea la newsletter și comunicările comerciale

**Versiunea:** {{ doc.version }}
**Data intrării în vigoare:** {{ doc.effective_date }}

Prezenta notă de informare („Nota”) vă explică modul în care **{{ company.legal_name }}** („noi”) prelucrează datele dumneavoastră cu caracter personal atunci când vă abonați la newsletterul și la comunicările comerciale transmise prin intermediul site-ului **{{ site.url }}** („Site-ul”), precum și regulile pe care le respectăm în comunicările de marketing direct. Nota se completează cu [Politica de confidențialitate]({{ links.privacy_policy }}), în care găsiți informații generale despre toate prelucrările efectuate de noi.

## 1. Cine prelucrează datele

Operatorul datelor este **{{ company.legal_name }}**, cu sediul social în {{ company.address }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }}, CUI {{ company.cui }}, e-mail: **{{ contact.privacy_email | default(contact.email) }}**, telefon: {{ contact.phone }}.
{% if dpo.appointed %}
Responsabilul nostru cu protecția datelor poate fi contactat la **{{ dpo.email }}**.
{% endif %}

## 2. Ce date prelucrăm

- **datele de abonare:** adresa de e-mail{% if newsletter.sms %}, numărul de telefon mobil (dacă optați pentru comunicări prin SMS){% endif %} și, dacă alegeți să le furnizați, numele și prenumele și preferințele privind tipul de conținut;
- **dovada consimțământului:** data și ora abonării{% if newsletter.double_opt_in %} și a confirmării abonării{% endif %}, adresa IP, pagina sau formularul prin care v-ați abonat și textul acordului exprimat;
{% if newsletter.tracking -%}
- **date privind interacțiunea cu mesajele**, numai dacă v-ați exprimat acordul separat pentru aceasta (secțiunea 5): dacă și când ați deschis un mesaj, linkurile accesate, tipul dispozitivului și al aplicației de e-mail;
{% endif -%}
- **istoricul abonării:** mesajele transmise, data dezabonării și opțiunile exprimate.

Furnizarea datelor este voluntară. Adresa de e-mail{% if newsletter.sms %} sau, după caz, numărul de telefon{% endif %} este necesar(ă) pentru a vă putea transmite comunicările; celelalte date sunt opționale.

## 3. În ce scopuri și pe ce temei juridic

| Scopul | Temeiul juridic |
|---|---|
| Transmiterea newsletterului și a comunicărilor comerciale ({{ newsletter.content }}) | Consimțământul dumneavoastră expres și prealabil — art. 6 alin. (1) lit. a) din GDPR, art. 12 alin. (1) din Legea nr. 506/2004 și art. 6 alin. (1) din Legea nr. 365/2002 |
{% if newsletter.soft_opt_in -%}
| Transmiterea, către clienții noștri, de oferte privind produse sau servicii similare celor achiziționate | Art. 12 alin. (2) din Legea nr. 506/2004 (excepția pentru clienții existenți), cu posibilitatea de opoziție la colectare și la fiecare mesaj |
{% endif -%}
{% if newsletter.tracking -%}
| Măsurarea deschiderii mesajelor și a accesării linkurilor, pentru îmbunătățirea comunicărilor | Consimțământul dumneavoastră separat — art. 4 alin. (5) din Legea nr. 506/2004 și art. 6 alin. (1) lit. a) din GDPR |
{% endif -%}
| Păstrarea dovezii consimțământului | Obligația legală de a putea demonstra consimțământul — art. 7 alin. (1) coroborat cu art. 6 alin. (1) lit. c) din GDPR |
| Respectarea opțiunii de dezabonare sau de opoziție (lista de excludere) | Obligația legală de a nu mai prelucra datele în scop de marketing direct după opoziție — art. 21 alin. (3) coroborat cu art. 6 alin. (1) lit. c) din GDPR |

**Consimțământul** se exprimă prin bifarea, de către dumneavoastră, a căsuței dedicate din formularul de abonare, care **nu este niciodată prebifată** și care este separată de acceptarea altor documente (de exemplu, termenii și condițiile). Abonarea la newsletter nu este o condiție pentru plasarea unei comenzi, crearea unui cont sau utilizarea Site-ului. Vă puteți retrage consimțământul oricând, la fel de simplu cum l-ați acordat (secțiunea 7), fără a afecta legalitatea prelucrării efectuate până la retragere.

{% if newsletter.soft_opt_in %}
**Clienții existenți.** Dacă ne-ați furnizat adresa de e-mail cu ocazia achiziționării unui produs sau serviciu de la noi, vă putem transmite prin e-mail comunicări comerciale **numai despre produse sau servicii similare** pe care le comercializăm, fără a vă solicita consimțământul prealabil, cu condiția să nu vă fi opus. Vă oferim în mod clar și expres posibilitatea de a vă opune, gratuit și printr-un mijloc simplu, atât la momentul colectării adresei (prin căsuța dedicată din formularul de comandă), cât și în fiecare mesaj pe care vi-l transmitem (art. 12 alin. (2) din Legea nr. 506/2004).
{% endif %}

{% if business.b2b %}
**Persoanele juridice.** Cerința consimțământului expres prealabil și regulile privind identificarea expeditorului și adresa de dezabonare se aplică în mod corespunzător și comunicărilor transmise abonaților persoane juridice (art. 12 alin. (4) din Legea nr. 506/2004). Datele reprezentanților și ale persoanelor de contact ale acestora sunt protejate potrivit GDPR.
{% endif %}

## 4. Cum se realizează abonarea

{% if newsletter.double_opt_in %}
Abonarea se face în doi pași („dublă confirmare”): după completarea formularului și bifarea căsuței de acord, vă trimitem un e-mail cu un link de confirmare. Abonarea devine activă numai după ce accesați acest link. Astfel ne asigurăm că adresa vă aparține și că acordul a fost exprimat chiar de dumneavoastră. Dacă nu confirmați abonarea, nu vă vom transmite comunicări comerciale, iar datele introduse în formular vor fi șterse.
{% else %}
Abonarea devine activă după completarea formularului și bifarea căsuței de acord. Dacă primiți comunicări fără să vă fi abonat (de exemplu, pentru că altcineva a introdus adresa dumneavoastră), vă rugăm să folosiți linkul de dezabonare sau să ne scrieți la {{ contact.privacy_email | default(contact.email) }}, iar adresa va fi eliminată imediat.
{% endif %}

Abonarea la newsletter este destinată persoanelor cu vârsta de cel puțin 16 ani (art. 8 din GDPR).

## 5. Măsurarea deschiderii mesajelor și a accesării linkurilor

{% if newsletter.tracking %}
Mesajele noastre pot conține un pixel de urmărire (o imagine invizibilă) și linkuri cu identificatori, care ne permit să aflăm dacă și când ați deschis mesajul și ce linkuri ați accesat. Întrucât aceste tehnologii presupun accesarea de informații din echipamentul dumneavoastră terminal, le folosim **numai dacă v-ați exprimat acordul separat** pentru această măsurare, prin căsuța dedicată din formularul de abonare sau din setările abonării. Dacă nu v-ați exprimat acest acord, vă trimitem mesaje fără elemente de urmărire individuală. Vă puteți retrage oricând acest acord, fără a vă dezabona de la newsletter, scriindu-ne la {{ contact.privacy_email | default(contact.email) }}{% if signals.accounts %} sau din setările contului{% endif %}. Puteți împiedica, de asemenea, încărcarea automată a imaginilor din setările aplicației de e-mail.

Folosim aceste informații pentru a evalua interesul pentru conținutul transmis și pentru a îmbunătăți comunicările. Nu le folosim pentru a lua decizii care să producă efecte juridice asupra dumneavoastră sau să vă afecteze în mod similar într-o măsură semnificativă.
{% else %}
Nu folosim pixeli de urmărire sau linkuri cu identificatori individuali pentru a măsura dacă ați deschis mesajele noastre sau ce linkuri ați accesat. Putem utiliza statistici agregate furnizate de platforma de transmitere (de exemplu, numărul total de mesaje livrate sau respinse), care nu vă identifică.
{% endif %}

## 6. Ce comunicări veți primi

Vă vom transmite {{ newsletter.content }}, cu o frecvență estimată de **{{ newsletter.frequency }}**{% if newsletter.sms %}, prin e-mail și, dacă ați optat pentru aceasta, prin SMS{% else %}, prin e-mail{% endif %}.

În toate comunicările comerciale pe care vi le transmitem:

- mesajul este clar identificabil ca o comunicare comercială, iar expeditorul — **{{ company.legal_name }}** — este clar identificat (art. 6 alin. (2) din Legea nr. 365/2002 și art. 12 alin. (3) din Legea nr. 506/2004);
- ofertele promoționale (reduceri, premii, cadouri), concursurile și jocurile promoționale sunt clar identificabile, iar condițiile de obținere sau de participare sunt ușor accesibile și prezentate clar;
- este inclus un **link de dezabonare** funcțional și o adresă validă la care puteți solicita încetarea comunicărilor.

**Comunicările necesare furnizării serviciilor** (de exemplu, confirmarea comenzii, facturi, notificări privind livrarea, securitatea contului sau modificarea termenilor contractuali) nu sunt comunicări comerciale. Le transmitem în baza contractului sau a unei obligații legale și le veți primi și dacă nu sunteți abonat la newsletter. Nu includem în aceste mesaje conținut promoțional fără a respecta regulile aplicabile comunicărilor comerciale.

## 7. Dezabonarea și retragerea consimțământului

Vă puteți dezabona sau vă puteți retrage consimțământul **în orice moment, gratuit și fără a fi nevoie să vă justificați decizia**, prin oricare dintre următoarele modalități:

- accesând linkul **„Dezabonare”** din subsolul oricărui mesaj primit de la noi — dezabonarea se face printr-o singură acțiune, fără a fi necesară autentificarea sau completarea altor date;
{% if newsletter.sms -%}
- pentru SMS, urmând instrucțiunile de dezabonare din mesaj;
{% endif -%}
{% if signals.accounts -%}
- din setările contului dumneavoastră pe Site;
{% endif -%}
- printr-un e-mail la **{{ contact.privacy_email | default(contact.email) }}** sau printr-o cerere transmisă prin poștă la adresa {{ contact.address | default(company.address) }}.

Solicitarea dumneavoastră este înregistrată fără întârziere, iar după dezabonare nu vă vom mai transmite comunicări comerciale pe canalul respectiv. Dezabonarea nu afectează comunicările necesare furnizării serviciilor (secțiunea 6) și nici legalitatea prelucrării efectuate până la acel moment. Dacă vă dezabonați de la un singur tip de comunicare, puteți continua să primiți celelalte tipuri pentru care v-ați exprimat acordul.

După dezabonare, păstrăm adresa de e-mail{% if newsletter.sms %} sau numărul de telefon{% endif %} într-o **listă de excludere**, exclusiv pentru a ne asigura că nu vă vom mai contacta în scop de marketing, inclusiv în cazul în care adresa ar fi reintrodusă din greșeală în baza noastră de date.

## 8. Regulile pe care le respectăm în marketingul direct

- Transmitem comunicări comerciale prin e-mail{% if newsletter.sms %}, SMS{% endif %} sau alte mijloace electronice numai persoanelor care și-au exprimat în prealabil consimțământul expres{% if newsletter.soft_opt_in %} sau, în condițiile art. 12 alin. (2) din Legea nr. 506/2004, clienților noștri care nu s-au opus{% endif %}.
- Nu cumpărăm și nu închiriem liste de adrese de e-mail și nu transmitem comunicări comerciale către adrese obținute din surse publice sau de la terți fără un temei legal valabil.
- Nu vindem, nu închiriem și nu transmitem datele abonaților către terți pentru ca aceștia să le folosească în scopuri proprii de marketing.
- Respectăm imediat orice opoziție la marketingul direct, în orice formă ar fi exprimată (art. 21 alin. (2) și (3) din GDPR).
- Nu ascundem identitatea expeditorului și nu folosim subiecte înșelătoare.
- Verificăm periodic baza de date a abonaților și eliminăm adresele invalide sau dezactivate.

## 9. Cui transmitem datele

Pentru transmiterea comunicărilor folosim {% if newsletter.provider %}platforma **{{ newsletter.provider }}**{% else %}[DE COMPLETAT: furnizorul platformei de e-mail marketing]{% endif %}, care acționează în calitate de persoană împuternicită, pe baza unui contract încheiat potrivit art. 28 din GDPR, și care prelucrează datele numai conform instrucțiunilor noastre. Datele pot fi accesate, de asemenea, de furnizorii noștri de găzduire și servicii IT, în aceleași condiții. Lista completă a persoanelor împuternicite se găsește în [Politica de confidențialitate]({{ links.privacy_policy }}).

{% if transfers.outside_eea %}
Dacă furnizorul platformei prelucrează date în afara Spațiului Economic European, transferul se realizează numai pe baza unei decizii a Comisiei Europene privind caracterul adecvat (inclusiv Cadrul UE-SUA privind confidențialitatea datelor, pentru destinatarii certificați) sau a clauzelor contractuale standard adoptate de Comisia Europeană, conform capitolului V din GDPR. Detalii și posibilitatea de a obține o copie a garanțiilor găsiți în Politica de confidențialitate.
{% else %}
Datele abonaților sunt prelucrate în Spațiul Economic European.
{% endif %}

## 10. Cât timp păstrăm datele

- **datele de abonare** — până la dezabonare sau la retragerea consimțământului{% if newsletter.double_opt_in %}; dacă abonarea nu este confirmată prin linkul transmis, datele sunt șterse în scurt timp, fără a fi folosite în alt scop{% endif %};
{% if newsletter.tracking -%}
- **datele privind interacțiunea cu mesajele** — până la retragerea acordului pentru măsurare sau până la dezabonare, oricare intervine mai întâi;
{% endif -%}
- **dovada consimțământului** — {{ newsletter.proof_retention }} de la dezabonare, pentru a putea demonstra, la nevoie, că mesajele au fost transmise legal;
- **adresa din lista de excludere** — atât timp cât este necesar pentru a respecta opțiunea dumneavoastră de a nu mai fi contactat; puteți solicita oricând ștergerea ei, cu mențiunea că, în acest caz, nu vom mai putea garanta că adresa nu va fi reintrodusă ulterior.

## 11. Drepturile dumneavoastră

Beneficiați de dreptul de acces, dreptul la rectificare, dreptul la ștergerea datelor, dreptul la restricționarea prelucrării, dreptul la portabilitatea datelor și dreptul de a vă retrage oricând consimțământul (art. 7 alin. (3) și art. 15–20 din GDPR).

> **Vă puteți opune în orice moment, gratuit și fără nicio justificare, prelucrării datelor dumneavoastră în scop de marketing direct**, inclusiv creării de profiluri legate de acesta. După opoziție, datele nu vor mai fi prelucrate în acest scop (art. 21 alin. (2) și (3) din GDPR).

Vă puteți exercita drepturile scriindu-ne la **{{ contact.privacy_email | default(contact.email) }}**{% if dpo.appointed %} sau responsabilului cu protecția datelor, la **{{ dpo.email }}**{% endif %}. Vă răspundem fără întârzieri nejustificate și în cel mult o lună de la primirea cererii, termen care poate fi prelungit cu încă două luni în cazurile prevăzute la art. 12 alin. (3) din GDPR.

Aveți dreptul de a depune o plângere la **Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP)**, B-dul G-ral. Gheorghe Magheru nr. 28-30, sector 1, cod poștal 010336, București, telefon +40.318.059.211, e-mail anspdcp@dataprotection.ro, [www.dataprotection.ro](https://www.dataprotection.ro), precum și de a vă adresa instanței judecătorești competente.

## 12. Modificarea Notei

Putem actualiza această Notă, de exemplu dacă schimbăm platforma de transmitere sau tipul comunicărilor. Versiunea în vigoare este disponibilă permanent pe Site. Dacă dorim să folosim datele abonaților într-un scop nou, vă vom informa în prealabil și, atunci când legea o cere, vă vom solicita un nou consimțământ.

*Ultima actualizare: {{ doc.effective_date }} · Versiunea {{ doc.version }}*

---

## Anexă — Formulări pentru formularele de abonare și pentru mesaje

Textele de mai jos se folosesc în formularele Site-ului și în mesajele transmise, pentru ca informarea și consimțământul să fie obținute în mod valabil. Căsuțele de bifat **nu se prebifează** și se afișează separat de acceptarea termenilor și condițiilor.

**A. Formularul de abonare la newsletter — căsuța de consimțământ (obligatorie pentru abonare)**

> ☐ Sunt de acord ca {{ company.legal_name }} să îmi transmită prin e-mail newsletterul și comunicări comerciale ({{ newsletter.content }}). Îmi pot retrage oricând acordul, gratuit, prin linkul „Dezabonare” din fiecare mesaj. Detalii în [Nota de informare privind abonarea la newsletter]({{ links.newsletter_notice }}).

{% if newsletter.tracking %}
**B. Formularul de abonare — căsuța opțională pentru măsurarea interacțiunii**

> ☐ Sunt de acord ca {{ company.legal_name }} să măsoare, prin pixeli de urmărire și linkuri personalizate, dacă deschid mesajele și ce linkuri accesez, pentru a îmbunătăți conținutul transmis. Acest acord este opțional și îl pot retrage oricând, fără a mă dezabona.
{% endif %}

{% if newsletter.sms %}
**C. Formularul de abonare — căsuța opțională pentru SMS**

> ☐ Sunt de acord să primesc prin SMS, la numărul de telefon indicat, oferte și noutăți de la {{ company.legal_name }}. Mă pot dezabona oricând, gratuit, urmând instrucțiunile din mesaj.
{% endif %}

**D. Textul de informare afișat sub formular (primul nivel de informare)**

> {{ company.legal_name }} prelucrează adresa de e-mail și, opțional, numele dumneavoastră pentru a vă transmite newsletterul, pe baza consimțământului (art. 6 alin. (1) lit. a) din GDPR). Datele sunt păstrate până la dezabonare și sunt prelucrate de furnizorul nostru de e-mail marketing. Aveți dreptul de acces, rectificare, ștergere, restricționare, portabilitate, opoziție și de a depune plângere la ANSPDCP. Detalii în [Nota de informare]({{ links.newsletter_notice }}) și în [Politica de confidențialitate]({{ links.privacy_policy }}).

{% if newsletter.soft_opt_in %}
**E. Formularul de comandă — posibilitatea de opoziție pentru clienții existenți (art. 12 alin. (2) din Legea nr. 506/2004)**

> ☐ Nu doresc să primesc prin e-mail oferte de la {{ company.legal_name }} despre produse sau servicii similare celor cumpărate. Mă pot opune oricând și ulterior, gratuit, prin linkul din fiecare mesaj.
{% endif %}

{% if newsletter.double_opt_in %}
**F. E-mailul de confirmare a abonării**

> Subiect: Confirmați abonarea la newsletterul {{ site.name }}
>
> Bună ziua, am primit o solicitare de abonare a acestei adrese la newsletterul {{ site.name }}. Pentru a confirma abonarea, accesați linkul de mai jos: [Confirm abonarea]. Dacă nu ați solicitat abonarea, ignorați acest mesaj; adresa nu va fi adăugată în lista noastră de abonați.
{% endif %}

**G. Subsolul fiecărei comunicări comerciale**

> Primiți acest mesaj deoarece {% if newsletter.soft_opt_in %}v-ați abonat la newsletterul {{ site.name }} sau sunteți client {{ site.name }} și nu v-ați opus primirii de oferte{% else %}v-ați abonat la newsletterul {{ site.name }}{% endif %}. Expeditor: {{ company.legal_name }}, {{ company.address }}, CUI {{ company.cui }}. Pentru a nu mai primi aceste mesaje, accesați [Dezabonare] sau scrieți-ne la {{ contact.privacy_email | default(contact.email) }}. Informații despre prelucrarea datelor: [Politica de confidențialitate]({{ links.privacy_policy }}).
