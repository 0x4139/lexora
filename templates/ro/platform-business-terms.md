---
slug: platform-business-terms
title: Termeni și condiții pentru Parteneri
inventory_ids: ["099", "100", "126", "127", "128", "129", "130", "144", "145"]
document_type: public
legal_basis:
  - "Regulamentul (UE) 2019/1150 (P2B) art. 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12"
  - "Regulamentul (UE) 2022/2065 (DSA) art. 14, 16, 17, 20, 23 și, pentru piețele online, art. 30, 31, 32"
  - "Regulamentul (UE) 2023/988 (GPSR) art. 19 și 22 — doar dacă marketplace.transactions și se vând produse"
  - "OUG nr. 34/2014 art. 6^1 — informații suplimentare pe piețele online"
  - "Legea nr. 363/2007 art. 7 alin. (4^1) și Anexa nr. 1 pct. 24 și 27"
  - "Legea nr. 365/2002 art. 8"
  - "Regulamentul (UE) 2016/679 (GDPR) art. 4 pct. 7, art. 24, art. 26, art. 28"
  - "Codul civil art. 1203, art. 1351, art. 1355"
sources:
  - url: https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32019R1150
    retrieved: 2026-12-21
    used_for: textul oficial în limba română al Regulamentului (UE) 2019/1150 - termeni și condiții (art. 3), restricționare, suspendare și încetare (art. 4), clasament (art. 5), bunuri și servicii auxiliare (art. 6), tratament diferențiat (art. 7), clauze contractuale specifice (art. 8), accesul la date (art. 9), restricții privind oferirea de condiții diferite (art. 10), sistemul intern de soluționare a reclamațiilor (art. 11), mediere (art. 12)
  - url: https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:52020XC1208(01)
    retrieved: 2026-12-21
    used_for: Orientările Comisiei privind transparența clasamentului în temeiul Regulamentului (UE) 2019/1150 (2020/C 424/01) - nivelul de detaliu al descrierii parametrilor principali și a influenței remunerației
  - url: http://publications.europa.eu/resource/celex/32022R2065
    retrieved: 2026-12-21
    used_for: DSA art. 17 (expunerea de motive), art. 20 (reclamații), art. 30 (trasabilitatea comercianților), art. 31 (conformitatea din faza de proiectare), art. 32 (dreptul la informare), art. 29 (excepția pentru microîntreprinderi și întreprinderi mici)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: OUG 34/2014 art. 2 pct. 17-18 (piața online) și art. 6^1 (informațiile pe care furnizorul pieței online le afișează consumatorilor)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/88290
    retrieved: 2026-12-21
    used_for: Legea 363/2007 art. 7 alin. (4^1) și Anexa nr. 1 pct. 24 (marcarea plasării plătite), pct. 27 (recenzii false)
  - url: https://webgate.ec.europa.eu/safety/consumers/consumers_safety_gate/obligationsForBusinesses/documents/Q&A.pdf
    retrieved: 2026-12-21
    used_for: "Regulamentul (UE) 2023/988 (GPSR) art. 19 și 22 - informațiile privind siguranța produselor în vânzarea la distanță și obligațiile piețelor online (rezumat oficial al Comisiei)"
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "structura și formulările termenilor pentru Parteneri ai unei platforme de listare (obiect, cont și împuternicire, profiluri create din surse publice, conținut, cereri de ofertă, recenzii, clasare, promovare, plată, măsuri gradate și motivate, reclamații și mediere, modificare cu preaviz, încetare, răspundere, despăgubire, confidențialitate, acces la date, rolurile în protecția datelor)"
last_legal_check: 2026-12-21
---

# Termeni și condiții pentru Parteneri

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

## Părțile și acceptarea Termenilor

Prezentul document („Termenii pentru Parteneri” sau „Termenii”) reprezintă contractul încheiat între **{{ company.legal_name }}**, cu sediul social în {{ company.address }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }}, cod unic de înregistrare {% if company.vat_payer %}RO{% endif %}{{ company.cui }} („Societatea”, „noi”), și fiecare profesionist („Partenerul”) care își creează un cont de Partener pe site-ul {{ site.url }} („Site-ul” sau „Platforma”), cu privire la prezentarea și promovarea activității Partenerului pe Platformă. Termenii constituie termenii și condițiile generale ale serviciilor de intermediere online prestate de Societate, în sensul art. 2 pct. 10 și al art. 3 din Regulamentul (UE) 2019/1150 privind promovarea echității și a transparenței pentru utilizatorii comerciali ai serviciilor de intermediere online („Regulamentul P2B”).

Termenii se acceptă în mod expres, prin bifarea căsuței dedicate la crearea contului de Partener{% if marketplace.unclaimed_profiles %} sau la revendicarea unui Profil{% endif %}, de către persoana fizică care acționează în numele Partenerului („Utilizatorul business”). Termenii sunt redactați într-un limbaj simplu și inteligibil și sunt disponibili oricând, inclusiv înainte de încheierea contractului, pe Site{% if links.business_terms %}, la adresa {{ links.business_terms }}{% endif %}, și în contul de Partener, de unde pot fi descărcați sau tipăriți (art. 3 alin. (1) lit. a) și b) din Regulamentul P2B).

Partenerul contractează în calitate de profesionist, în scopul desfășurării activității sale comerciale sau profesionale. Prevederile legale privind protecția consumatorilor nu se aplică raportului dintre Societate și Partener.

Termenii se completează cu planurile și prețurile afișate în contul de Partener{% if subscription.pricing_url %} și în pagina [{{ subscription.pricing_url }}]({{ subscription.pricing_url }}){% endif %}, cu [Politica de confidențialitate]({{ links.privacy_policy }}){% if signals.reviews %}, cu Politica de recenzii și moderare{% if links.review_policy %} ({{ links.review_policy }}){% endif %}{% endif %} și cu condițiile specifice publicate pentru anumite campanii sau funcționalități, care prevalează pentru aspectele pe care le reglementează. Raporturile dintre Societate și vizitatorii sau utilizatorii Platformei sunt reglementate de Termenii și condițiile de utilizare a Site-ului{% if links.terms %} ({{ links.terms }}){% endif %}, pe care Partenerul le respectă în măsura în care îi sunt aplicabile.

## Definiții

Termenii scriși cu majusculă au, în cuprinsul prezentului document, înțelesul de mai jos, atât la singular, cât și la plural.

- **Partenerul** – persoana juridică, persoana fizică autorizată, întreprinderea individuală sau orice altă entitate legal constituită care acționează în cadrul activității sale comerciale sau profesionale și a acceptat Termenii;
- **Utilizatorul business** – persoana fizică împuternicită de Partener să creeze și să administreze Contul, inclusiv membrii echipei cărora Partenerul le acordă acces;
- **Contul** – contul Partenerului pe Platformă, accesibil prin interfața de administrare;
- **Profilul** – pagina publică a Partenerului sau a uneia dintre locațiile ori mărcile acestuia;
- **Conținutul** – orice informație sau material publicat de Partener pe Platformă, inclusiv descrieri, fotografii, program, prețuri, oferte, produse, servicii, echipă și anunțuri;
- **Utilizatorii** – vizitatorii și utilizatorii Platformei, care pot fi consumatori sau profesioniști;
{% if marketplace.lead_requests %}- **Cererea de ofertă** – solicitarea transmisă de un Utilizator unui Partener prin formularul Platformei; datele de contact și conținutul acesteia, astfel cum sunt transmise Partenerului, formează un **Lead**;
{% endif %}{% if ranking.paid %}- **Listarea promovată** – afișarea unui Profil sau a unui element de Conținut într-o poziție ori într-o secțiune evidențiată, în schimbul unei sume plătite de Partener, marcată ca atare;
{% endif %}- **Serviciile** – serviciile prestate de Societate Partenerului potrivit Termenilor.

## Obiectul contractului și rolul Societății

Societatea prestează Partenerului servicii de intermediere online, constând în publicarea Profilurilor și a Conținutului pe Platformă{% if marketplace.lead_requests %}, în transmiterea Cererilor de ofertă{% endif %}{% if ranking.paid %}, în promovarea Conținutului prin Listări promovate{% endif %}{% if marketplace.transactions %}, în punerea la dispoziție a mijloacelor tehnice prin care Utilizatorii încheie contracte la distanță cu Partenerul{% endif %} și în punerea la dispoziție a interfeței de administrare și a statisticilor.

{% if marketplace.transactions %}Contractele cu Utilizatorii se încheie între Partener și Utilizator, prin intermediul Platformei, care este o piață online în sensul art. 2 pct. 17 din Ordonanța de urgență a Guvernului nr. 34/2014. Partenerul este vânzătorul sau prestatorul și răspunde față de Utilizatori pentru produsele, serviciile, prețurile și informațiile sale, precum și pentru respectarea drepturilor consumatorilor, inclusiv a dreptului de retragere și a garanției de conformitate. Obligațiile legate de contract sunt împărțite între Partener și Societate astfel: {{ marketplace.obligations_split }}.{% else %}Societatea nu vinde produsele sau serviciile Partenerului, nu încasează sume de la Utilizatori în numele Partenerului, nu intermediază încheierea contractelor și nu este parte la acestea. Contractele cu Utilizatorii se încheie și se execută exclusiv de Partener, care răspunde față de aceștia pentru produsele, serviciile, prețurile și informațiile sale.{% endif %}

Identitatea Partenerului este afișată în mod clar în Profil și în dreptul Conținutului său (art. 3 alin. (5) din Regulamentul P2B). Partenerul rămâne liber să își promoveze activitatea prin orice alte canale. Societatea nu garantează Partenerului un anumit număr de afișări, de vizite{% if marketplace.lead_requests %}, de Cereri de ofertă{% endif %}, de clienți sau de vânzări.

**Alte canale de distribuție și programe de afiliere** (art. 3 alin. (1) lit. d) din Regulamentul P2B). {% if p2b.other_channels %}Societatea poate comercializa ofertele Partenerului și prin următoarele canale de distribuție sau programe de afiliere: {{ p2b.other_channels }}.{% elif p2b.other_channels is defined %}Societatea poate promova Platforma și, odată cu aceasta, Profilurile și Conținutul Partenerilor, prin motoare de căutare, rețele sociale și alte canale proprii, fără obligație de rezultat, dar nu comercializează ofertele Partenerilor prin canale de distribuție suplimentare și nu derulează programe de afiliere în acest scop.{% else %}[DE COMPLETAT: p2b.other_channels — canalele de distribuție suplimentare și programele de afiliere prin care pot fi comercializate ofertele Partenerilor, sau mențiunea că nu există]{% endif %}

## Înregistrarea, Contul și Utilizatorul business

Contul de Partener poate fi creat numai de o entitate legal constituită, care deține autorizațiile necesare activității sale și căreia nu i-a fost restricționat sau interzis dreptul de a o desfășura. Utilizatorul business declară că este împuternicit de Partener să creeze Contul, să accepte Termenii și să administreze Contul în numele acestuia și răspunde personal pentru declarațiile făcute și pentru acțiunile întreprinse cu depășirea împuternicirii. Societatea poate solicita oricând dovada împuternicirii.

La înregistrare, Partenerul furnizează denumirea, forma juridică, codul de identificare fiscală, sediul, datele de contact și de facturare, precum și, pentru fiecare Profil, denumirea, adresa și categoria de activitate. Societatea poate verifica aceste date în registrele publice și poate solicita documente justificative, atât înainte de publicarea Profilului, cât și pe parcursul relației contractuale.
{% if marketplace.transactions %}
**Trasabilitatea Partenerilor** (art. 30 din Regulamentul (UE) 2022/2065). Înainte de a putea oferi produse sau servicii consumatorilor prin Platformă, Partenerul ne transmite: numele, adresa, numărul de telefon și adresa de e-mail; o copie a documentului de identificare al reprezentantului sau orice altă identificare electronică; datele contului de plăți; registrul comerțului în care este înregistrat și numărul de înregistrare; o autocertificare prin care se angajează să ofere numai produse sau servicii care respectă normele aplicabile ale Uniunii Europene. Depunem eforturi rezonabile pentru a evalua dacă informațiile sunt fiabile și complete, folosind baze de date și interfețe online oficiale disponibile gratuit sau solicitând documente justificative. Dacă informațiile sunt inexacte, incomplete sau neactualizate, solicităm Partenerului să le corecteze fără întârziere și, în lipsa corectării, suspendăm furnizarea Serviciilor până la remediere, cu indicarea motivelor și posibilitatea de a formula o reclamație. Păstrăm aceste informații pe durata relației contractuale și 6 luni după încetarea acesteia, după care le ștergem. Numele, adresa, numărul de telefon, adresa de e-mail, numărul de înregistrare și autocertificarea Partenerului sunt puse la dispoziția Utilizatorilor pe Platformă, în mod clar și ușor accesibil.
{% endif %}
Partenerul poate acorda acces la Cont unor membri ai echipei sale și răspunde pentru toate acțiunile efectuate din Cont; retrage de îndată accesul persoanelor care nu mai sunt îndreptățite să îl aibă, păstrează confidențialitatea datelor de autentificare, notifică fără întârziere Societatea cu privire la orice utilizare neautorizată și actualizează datele din Cont ori de câte ori acestea se modifică.

**Încheierea contractului** (art. 8 din Legea nr. 365/2002). Contractul se încheie în limba română, prin completarea formularului de înregistrare, verificarea și corectarea datelor introduse înainte de trimitere, bifarea căsuței de acceptare a Termenilor și confirmarea adresei de e-mail. Confirmăm crearea Contului prin e-mail. Termenii în forma acceptată sunt stocați de Societate și pot fi consultați, descărcați sau tipăriți oricând din Cont. {% if business.codes_of_conduct %}Societatea a aderat la următoarele coduri de conduită: {% for c in business.codes_of_conduct %}{{ c }}{% if not loop.last %}; {% endif %}{% endfor %}.{% else %}La data prezentei versiuni, Societatea nu a declarat aderarea la vreun cod de conduită relevant.{% endif %}
{% if marketplace.unclaimed_profiles %}
## Profilurile create de Societate și revendicarea acestora

Pentru constituirea directorului, Societatea poate crea Profiluri pentru firme care nu s-au înregistrat încă pe Platformă, pe baza informațiilor disponibile public (denumirea, adresa, numărul de telefon, adresa de e-mail de contact, site-ul, programul și categoria de activitate), marcate ca „profil nerevendicat”, și contactează firma pentru a-i propune revendicarea Profilului. Firma poate revendica Profilul prin crearea Contului și acceptarea Termenilor, poate solicita corectarea informațiilor sau poate solicita eliminarea Profilului, printr-o cerere transmisă la {{ contact.partners_email | default(contact.email) }}, căreia Societatea îi dă curs fără întârziere.

Până la revendicare, Profilul afișează numai informațiile de mai sus, iar firma nu datorează nicio sumă Societății. Revendicarea nu obligă Partenerul să achiziționeze un serviciu plătit. Prin revendicare, Partenerul verifică exactitatea informațiilor preluate de Societate și preia răspunderea pentru conținutul Profilului.
{% endif %}
## Planurile, prețurile și plata

Planurile disponibile, funcționalitățile incluse, limitele acestora și prețurile sunt afișate în Cont{% if subscription.pricing_url %} și în pagina [{{ subscription.pricing_url }}]({{ subscription.pricing_url }}){% endif %}. Prețurile sunt exprimate în lei, cu indicarea includerii sau neincluderii taxei pe valoarea adăugată.
{% if subscription.plans %}
| Plan | Preț | Perioada de facturare | Descriere |
|---|---|---|---|
{% for pl in subscription.plans -%}
| {{ pl.name }} | {{ pl.price }} | {{ pl.billing_period }} | {{ pl.description }} |
{% endfor %}
{% endif %}
Abonamentele se reînnoiesc automat pentru perioade succesive egale, la prețul în vigoare, cu excepția cazului în care Partenerul le dezactivează din Cont înainte de expirarea perioadei curente. Pentru abonamentele anuale, Societatea notifică Partenerul cu cel puțin {{ subscription.renewal_reminder_days | default(7) }} zile înainte de reînnoire. Trecerea la un plan superior produce efecte imediat, cu plata diferenței proporționale pentru perioada rămasă, iar trecerea la un plan inferior produce efecte de la următoarea perioadă de facturare.

Societatea emite factura în format electronic, la datele de facturare din Cont, pe care Partenerul le menține corecte și complete, și o transmite prin e-mail și, în condițiile legii, prin sistemul național RO e-Factura. Plata se face prin mijloacele afișate în Cont; datele cardului sunt prelucrate exclusiv de procesatorul de plăți, Societatea neavând acces la acestea. Partenerul suportă comisioanele bancare aferente plăților sale.

În cazul neplății la scadență, Societatea poate restricționa funcționalitățile plătite după {{ subscription.payment_grace_days | default(15) }} zile de la scadență, cu informarea prealabilă a Partenerului, până la achitarea sumelor restante, potrivit secțiunii „Restricționarea, suspendarea și încetarea”. Reluarea Serviciilor se face după încasare.
{% if ranking.paid %}
**Promovarea plătită.** Partenerul poate cumpăra Listări promovate, în condițiile afișate în Cont. Listările promovate sunt marcate în mod vizibil ca atare pentru Utilizatori, cu denumirea Partenerului care a plătit afișarea (Legea nr. 363/2007, Anexa nr. 1 pct. 24). Societatea pune la dispoziție statisticile promovării și depune eforturi rezonabile pentru a exclude traficul artificial, fără a garanta identificarea integrală a acestuia, un anumit număr de afișări, de accesări sau de clienți ori o anumită poziție. Societatea poate refuza sau opri o promovare al cărei conținut încalcă Termenii sau legea, potrivit secțiunii „Restricționarea, suspendarea și încetarea”, și restituie sumele neconsumate, cu excepția cazului în care oprirea este cauzată de culpa Partenerului.
{% endif %}
## Conținutul Partenerului

Partenerul publică Conținutul prin interfața de administrare și răspunde exclusiv pentru legalitatea, exactitatea, caracterul complet și actualitatea acestuia. Societatea nu verifică în prealabil Conținutul și nu are o obligație generală de monitorizare, fără a aduce atingere dreptului de moderare prevăzut în prezenții Termeni. Conținutul respectă următoarele cerințe:

- informațiile despre Partener, locații, program, produse, servicii și prețuri sunt reale, complete și actualizate, iar prețurile sunt exprimate cu toate taxele incluse, în moneda indicată;
- ofertele indică condițiile, perioada de valabilitate și eventualele limitări, iar anunțurile de reducere de preț se raportează la prețul de referință, în condițiile legii;
- fotografiile aparțin Partenerului sau sunt folosite cu acordul titularului, reprezintă locațiile, produsele ori serviciile reale și nu poartă însemnele altor platforme;
- anunțurile de angajare respectă legislația muncii și principiul nediscriminării, descriu un post real și nu condiționează candidatura de plata vreunei sume;
- materialele publicitare sunt marcate ca publicitate, poartă denumirea Partenerului și respectă legislația privind publicitatea;
- Conținutul nu este discriminatoriu, defăimător, obscen, înșelător sau contrar legii ori bunelor moravuri și nu încalcă drepturile terților, inclusiv drepturile de proprietate intelectuală și dreptul la imagine;
- legăturile externe trimit numai către site-ul propriu al Partenerului, iar Profilurile duplicate pentru același Partener sau pentru aceeași locație nu sunt permise.
{% if marketplace.transactions %}
Pentru fiecare ofertă adresată consumatorilor, Partenerul furnizează, prin funcțiile puse la dispoziție de Platformă, informațiile precontractuale cerute de art. 6 din Ordonanța de urgență a Guvernului nr. 34/2014, declarația privind calitatea sa de profesionist (art. 6^1 lit. b) din aceeași ordonanță) și, pentru produse, informațiile de conformitate și de siguranță a produselor cerute de art. 31 din Regulamentul (UE) 2022/2065 și de art. 19 din Regulamentul (UE) 2023/988 privind siguranța generală a produselor (inclusiv datele de identificare ale producătorului și, după caz, ale persoanei responsabile din Uniunea Europeană, informațiile care permit identificarea produsului, precum și avertismentele sau informațiile privind siguranța). Partenerul răspunde pentru respectarea drepturilor consumatorilor față de cumpărătorii săi.
{% endif %}
Datele membrilor echipei sau ale specialiștilor publicate în Profil privesc persoane fizice. Partenerul garantează că a informat aceste persoane și că dispune de temeiul necesar pentru publicarea datelor și a fotografiilor lor și le elimină de îndată ce persoana părăsește echipa sau se opune publicării.

**Licența asupra Conținutului** (art. 3 alin. (1) lit. e) din Regulamentul P2B). Conținutul rămâne proprietatea Partenerului. Partenerul garantează că deține drepturile necesare asupra Conținutului și acordă Societății o licență neexclusivă, gratuită, valabilă pentru teritoriul întregii lumi, pe durata relației contractuale, de a găzdui, reproduce, afișa, adapta tehnic și comunica public Conținutul pe Platformă și în materialele de promovare a Platformei, inclusiv pe rețelele sociale. Materialele promoționale realizate în această perioadă pot fi folosite încă cel mult 12 luni după încetarea contractului. Partenerul este de acord ca denumirea și însemnele sale să fie menționate de Societate în prezentarea Platformei și în lista Partenerilor și se poate opune oricând printr-o notificare transmisă la {{ contact.partners_email | default(contact.email) }}.
{% if marketplace.lead_requests %}
## Cererile de ofertă și Lead-urile

Societatea transmite Partenerului, prin interfața de administrare și prin e-mail, Cererile de ofertă adresate acestuia, în limitele planului activ. Partenerul răspunde Cererilor cu diligență, direct, la datele de contact ale persoanei care a transmis Cererea{% if marketplace.lead_response_days %}, în cel mult {{ marketplace.lead_response_days }} zile lucrătoare{% endif %}. Lipsa repetată a răspunsului poate influența clasarea, potrivit secțiunii „Clasarea Partenerilor”, și poate conduce, cu aplicarea procedurii din secțiunea „Restricționarea, suspendarea și încetarea”, la suspendarea funcției de Cereri de ofertă.

Partenerul prelucrează datele din Lead-uri în calitate de operator independent și se obligă:

- să folosească datele exclusiv pentru a răspunde Cererii și pentru încheierea și executarea contractului solicitat;
- să nu transmită datele către terți și să nu le folosească în scop de marketing, inclusiv prin adăugarea persoanei în liste de distribuție, fără consimțământul prealabil și expres al acesteia;
- să asigure confidențialitatea și securitatea datelor, să limiteze accesul la persoanele autorizate și să șteargă datele după ce scopul a fost atins și termenele legale de păstrare au expirat;
- să notifice Societatea fără întârziere cu privire la orice incident de securitate privind datele primite prin Platformă și să coopereze la îndeplinirea obligațiilor legale de notificare;
- să răspundă direct față de persoanele vizate și față de autorități pentru prelucrările sale.

Societatea nu verifică identitatea persoanelor care transmit Cereri și nu garantează calitatea, seriozitatea sau transformarea Lead-urilor în contracte. Partenerul poate semnala Societății Cererile abuzive sau false.
{% endif %}{% if signals.reviews %}
## Recenziile și dreptul la replică

Partenerul acceptă publicarea pe Profil a recenziilor Utilizatorilor, potrivit Termenilor și condițiilor de utilizare a Site-ului și Politicii de recenzii și moderare, precum și afișarea publică a notei medii{% if ranking.parameters %}, care poate influența clasarea{% endif %}. {% if reviews.owner_reply %}Partenerul poate publica un singur răspuns la fiecare recenzie, într-un limbaj politicos și obiectiv, fără a divulga date cu caracter personal sau informații confidențiale despre autorul recenziei și fără conținut publicitar. {% endif %}Partenerului îi este interzis să solicite ori să ofere avantaje în schimbul recenziilor, să publice sau să determine publicarea de recenzii false, inclusiv despre concurenți, să creeze conturi de Utilizator în acest scop și să exercite presiuni asupra Utilizatorilor pentru retragerea recenziilor (Legea nr. 363/2007, Anexa nr. 1 pct. 27). Partenerul poate semnala recenziile pe care le consideră contrare Termenilor sau legii. Societatea nu elimină recenziile pentru simplul motiv că sunt negative.
{% endif %}
## Clasarea Partenerilor

Ordinea de afișare a Profilurilor și a Conținutului în rezultatele căutării și în liste se stabilește pe baza următorilor parametri principali, enumerați în ordinea importanței lor relative, împreună cu motivul pentru care contează fiecare (art. 5 alin. (1) și (5) din Regulamentul P2B):

{% if ranking.parameters %}{% for r in ranking.parameters %}{{ loop.index }}. **{{ r.parameter }}**, întrucât {{ r.reason }};
{% endfor %}{% else %}[DE COMPLETAT: ranking.parameters — parametrii principali de clasare, în ordinea importanței relative, fiecare cu motivul pentru care contează]
{% endif %}
{% if ranking.paid %}**Influența plății asupra clasării** (art. 5 alin. (3) din Regulamentul P2B). Partenerul poate influența clasarea în schimbul unei remunerații directe sau indirecte, astfel: {{ ranking.paid_description | default("prin alegerea unui plan plătit și prin cumpărarea de Listări promovate, care sunt afișate în pozițiile și secțiunile evidențiate, marcate ca atare pentru Utilizatori") }}. Plata nu influențează recenziile și nota medie.{% else %}Partenerii nu pot influența clasarea în schimbul unei remunerații directe sau indirecte plătite Societății.{% endif %}

Societatea aplică aceiași parametri tuturor Partenerilor din aceeași categorie, fără a fi obligată să divulge algoritmii sau informații care ar permite manipularea rezultatelor ori care constituie secrete comerciale (art. 5 alin. (6) din Regulamentul P2B). Descrierea parametrilor este disponibilă și Utilizatorilor{% if ranking.page_url %}, în pagina [{{ ranking.page_url }}]({{ ranking.page_url }}){% endif %}. Modificările semnificative ale parametrilor de clasare sunt notificate Partenerilor potrivit secțiunii „Modificarea Termenilor și a Serviciilor”.

## Tratamentul diferențiat, serviciile auxiliare și condițiile oferite pe alte canale

**Tratamentul diferențiat** (art. 7 din Regulamentul P2B). {% if p2b.differentiated_treatment %}{{ p2b.differentiated_treatment }}{% elif p2b.differentiated_treatment is defined %}Societatea nu oferă pe Platformă, direct sau prin entități pe care le controlează, produse ori servicii proprii în concurență cu Partenerii și nu acordă un tratament diferențiat unor Parteneri anume, în ceea ce privește accesul la date, clasarea, remunerația sau accesul la servicii conexe, în afara diferențelor care decurg din planul ales de fiecare Partener.{% else %}[DE COMPLETAT: p2b.differentiated_treatment — descrierea oricărui tratament diferențiat între ofertele proprii ale Societății (sau ale entităților controlate) și cele ale Partenerilor, privind accesul la date, clasarea, remunerația și accesul la servicii conexe, ori mențiunea că nu există]{% endif %}

**Bunuri și servicii auxiliare** (art. 6 din Regulamentul P2B). {% if p2b.ancillary_services %}{{ p2b.ancillary_services }}{% elif p2b.ancillary_services is defined %}Societatea nu oferă Utilizatorilor, prin Platformă, bunuri sau servicii auxiliare celor oferite de Parteneri.{% else %}[DE COMPLETAT: p2b.ancillary_services — bunurile și serviciile auxiliare oferite consumatorilor (de exemplu, finanțare, asigurare, transport) de Societate sau de terți și condițiile în care Partenerii își pot oferi propriile servicii auxiliare, ori mențiunea că nu există]{% endif %}

**Condițiile oferite prin alte canale** (art. 10 din Regulamentul P2B). {% if p2b.parity_clauses %}{{ p2b.parity_clauses }}{% elif p2b.parity_clauses is defined %}Societatea nu restricționează posibilitatea Partenerului de a oferi Utilizatorilor aceleași produse sau servicii, în condiții diferite, prin alte mijloace decât Platforma.{% else %}[DE COMPLETAT: p2b.parity_clauses — eventualele restricții privind oferirea de condiții diferite prin alte canale și motivele economice, comerciale sau juridice ale acestora, ori mențiunea că nu există]{% endif %}

## Accesul la date

În legătură cu datele cu caracter personal și cu celelalte date furnizate de Partener ori de Utilizatori sau generate prin utilizarea Serviciilor (art. 9 din Regulamentul P2B):

- **Partenerul** are acces, prin interfața de administrare, la datele privind propriile Profiluri{% if marketplace.lead_requests %}, Cererile de ofertă primite{% endif %}{% if signals.reviews %}, recenziile primite{% endif %}{% if ranking.paid %} și promovările cumpărate{% endif %}, precum și la statistici agregate privind afișările și accesările Conținutului său;
- **Societatea** are acces la toate datele generate prin utilizarea Platformei și le poate folosi, în formă agregată sau anonimizată ori de câte ori este posibil, pentru funcționarea, securitatea, dezvoltarea și promovarea Platformei; datele cu caracter personal sunt prelucrate potrivit Politicii de confidențialitate;
- Societatea **nu pune la dispoziția altor Parteneri** datele individuale ale unui Partener și transmite date terților numai în măsura necesară funcționării Serviciilor sau atunci când legea o impune, potrivit Politicii de confidențialitate;
- **după încetarea contractului**, Partenerul nu mai are acces la Cont și la datele de mai sus; înainte de încetare, Partenerul poate descărca datele puse la dispoziție în interfața de administrare (art. 8 lit. c) din Regulamentul P2B).
{% if p2b.data_access_details %}
{{ p2b.data_access_details }}
{% endif %}
## Restricționarea, suspendarea și încetarea

**Motive** (art. 3 alin. (1) lit. c) din Regulamentul P2B). Societatea poate restricționa, suspenda sau înceta furnizarea Serviciilor, în tot sau în parte, pentru un Profil ori pentru un element de Conținut, în următoarele situații:

- Conținutul este ilegal, înșelător sau contrar Termenilor, inclusiv prin prețuri sau informații care nu corespund realității;
- Partenerul încalcă obligațiile privind{% if marketplace.lead_requests %} Lead-urile,{% endif %}{% if signals.reviews %} recenziile,{% endif %} protecția datelor sau promovarea;
{% if marketplace.lead_requests %}- Partenerul nu răspunde în mod repetat la Cererile de ofertă;
{% endif %}- Partenerul nu plătește sumele datorate la scadență;
- Societatea primește sesizări repetate și întemeiate din partea Utilizatorilor sau a autorităților;
- există indicii de fraudă, de utilizare a unor documente false sau de risc pentru securitatea Platformei ori a Utilizatorilor;
{% if marketplace.transactions %}- informațiile de trasabilitate ale Partenerului sunt inexacte sau incomplete și nu au fost corectate;
{% endif %}- măsura este impusă de lege sau de o autoritate.

**Măsuri gradate.** Măsurile sunt proporționale cu gravitatea faptei și pot consta, de regulă în această ordine, în: avertisment cu termen de remediere; ascunderea elementului de Conținut în cauză; restricționarea unor funcționalități; suspendarea Profilului sau a Contului; încetarea contractului.

**Motivarea.** Înainte de aplicarea restricționării sau a suspendării ori cel târziu la momentul la care aceasta produce efecte, Societatea comunică Partenerului, pe un suport durabil, o expunere a motivelor, cu trimitere la faptele sau împrejurările specifice, inclusiv la conținutul eventualelor notificări ale terților, și la motivul aplicabil dintre cele de mai sus, precum și dacă decizia a fost luată prin mijloace automate și căile de contestare: reclamația internă, medierea și instanța competentă (art. 4 alin. (1) și (5) din Regulamentul P2B și art. 17 din Regulamentul (UE) 2022/2065).

**Încetarea pentru încălcări.** Decizia de a înceta furnizarea tuturor Serviciilor se comunică Partenerului, pe un suport durabil și cu indicarea motivelor, cu cel puțin {{ p2b.termination_notice_days | default(30) }} de zile înainte de a produce efecte (art. 4 alin. (2) din Regulamentul P2B). Preavizul nu se aplică atunci când Societatea este supusă unei obligații legale sau de reglementare care impune încetarea fără respectarea acestui termen, când își exercită un drept de reziliere pentru un motiv imperativ prevăzut de lege ori când Partenerul a încălcat în mod repetat Termenii (art. 4 alin. (4) din Regulamentul P2B); în aceste cazuri, motivele se comunică fără întârziere.

**Clarificare și repunere.** În cadrul procedurii de reclamații, Partenerul are posibilitatea de a clarifica faptele și împrejurările care au stat la baza măsurii. Dacă măsura este revocată, Societatea repune Partenerul în situația anterioară fără întârzieri nejustificate, inclusiv prin acordarea accesului la datele cu caracter personal sau la alte date care rezultau din utilizarea Serviciilor înainte de aplicarea măsurii (art. 4 alin. (3) din Regulamentul P2B).

Pe durata suspendării din culpa Partenerului, perioada abonamentului continuă să curgă, iar sumele plătite nu se rambursează. Dacă măsura se dovedește nejustificată, Societatea o ridică și restituie proporțional sumele aferente perioadei de suspendare.

## Reclamațiile și medierea

**Sistemul intern de soluționare a reclamațiilor** (art. 11 din Regulamentul P2B). Partenerii pot depune gratuit reclamații privind: pretinsa nerespectare de către Societate a obligațiilor legale; problemele tehnice legate direct de furnizarea Serviciilor, care afectează Partenerul într-o măsură care nu este neglijabilă; măsurile sau comportamentul Societății legate direct de furnizarea Serviciilor, inclusiv măsurile prevăzute în secțiunea „Restricționarea, suspendarea și încetarea”. Reclamațiile se transmit la {{ contact.partners_email | default(contact.email) }}, cu descrierea situației și cu dovezile disponibile. Societatea analizează în mod corespunzător reclamațiile, le soluționează rapid și eficace, ținând seama de importanța și complexitatea problemei, și comunică Partenerului rezultatul, în mod individualizat și într-un limbaj simplu și inteligibil, în cel mult {{ complaints.response_days | default(30) }} de zile de la primire. Reclamațiile privind deciziile de moderare a Conținutului pot fi depuse în termen de 6 luni de la comunicarea deciziei (art. 20 din Regulamentul (UE) 2022/2065).
{% if not company.small_enterprise %}
Societatea publică anual informații privind funcționarea și eficacitatea sistemului intern de soluționare a reclamațiilor: numărul total de reclamații, principalele tipuri de reclamații, durata medie de soluționare și informații agregate privind rezultatul acestora (art. 11 alin. (4) din Regulamentul P2B).
{% endif %}
**Medierea** (art. 12 din Regulamentul P2B). {% if p2b.mediators %}Societatea este dispusă să participe cu bună-credință la încercarea de soluționare a litigiilor cu Partenerii prin mediere, prin intermediul unuia dintre următorii mediatori:

{% for m in p2b.mediators -%}
- {{ m.name }}{% if m.contact %}, {{ m.contact }}{% endif %};
{% endfor %}
Societatea suportă o parte rezonabilă din costurile totale ale medierii, stabilită în funcție de toate elementele relevante ale cazului.{% elif company.small_enterprise %}Societatea este dispusă să participe cu bună-credință la medierea litigiilor cu Partenerii, prin intermediul unui mediator autorizat ales de comun acord; costurile medierii se suportă în mod egal, dacă părțile nu convin altfel.{% else %}[DE COMPLETAT: p2b.mediators — cel puțin doi mediatori, cu datele de contact, cu care Societatea este dispusă să colaboreze (art. 12 alin. (1) din Regulamentul P2B)]{% endif %} Încercarea de mediere nu afectează dreptul părților de a sesiza instanța în orice moment.

## Modificarea Termenilor și a Serviciilor

Societatea poate modifica Termenii, funcționalitățile, parametrii de clasare și prețurile, notificând Partenerul pe un suport durabil, prin e-mail și în Cont, cu cel puțin {{ p2b.change_notice_days | default(15) }} zile înainte de intrarea în vigoare a modificărilor; termenul este mai lung atunci când modificările impun Partenerului adaptări tehnice sau comerciale semnificative (art. 3 alin. (2) din Regulamentul P2B). Notificarea descrie modificările propuse.

Partenerul poate înceta contractul înainte de expirarea termenului de preaviz, printr-o notificare transmisă în această perioadă; încetarea produce efecte în cel mult 15 zile de la primirea notificării. Partenerul poate renunța la termenul de preaviz printr-o declarație scrisă sau printr-o acțiune afirmativă clară, cum ar fi publicarea de Conținut nou în perioada de preaviz. Preavizul nu se aplică modificărilor impuse de o obligație legală sau de reglementare și nici celor necesare, în mod excepțional, pentru a face față unui pericol neprevăzut și iminent privind protecția Serviciilor, a Utilizatorilor sau a Partenerilor împotriva fraudei, a programelor malițioase, a mesajelor nesolicitate, a încălcărilor securității datelor sau a altor riscuri de securitate cibernetică (art. 3 alin. (4) din Regulamentul P2B).

Modificările nu se aplică retroactiv, cu excepția celor impuse de lege sau a celor favorabile Partenerului (art. 8 lit. a) din Regulamentul P2B). Prețurile noi se aplică de la următoarea perioadă de facturare, fără a afecta perioadele deja plătite.

## Durata și încetarea contractului

Contractul se încheie pe durată nedeterminată, de la data acceptării Termenilor.

Partenerul poate înceta contractul în orice moment, prin închiderea Contului din interfața de administrare sau printr-o notificare transmisă la {{ contact.partners_email | default(contact.email) }} (art. 8 lit. b) din Regulamentul P2B). Încetarea produce efecte la data închiderii Contului; sumele plătite pentru serviciile neutilizate nu se rambursează, cu excepția cazului în care încetarea este consecința modificării Termenilor, caz în care Societatea rambursează proporțional sumele plătite în avans pentru perioada neutilizată.

Societatea poate înceta contractul fără a invoca o încălcare din partea Partenerului, cu un preaviz de cel puțin {{ p2b.termination_notice_days | default(30) }} de zile comunicat pe un suport durabil, cu indicarea motivelor, inclusiv în cazul încetării funcționării Platformei, rambursând proporțional sumele plătite în avans pentru perioada neutilizată. Încetarea pentru încălcări are loc potrivit secțiunii „Restricționarea, suspendarea și încetarea”.

La încetare, Profilurile și Conținutul Partenerului sunt retrase de pe Platformă, iar Partenerul își pierde accesul la Cont și la statistici. Societatea păstrează datele necesare îndeplinirii obligațiilor legale și apărării drepturilor sale, potrivit Politicii de confidențialitate. Clauzele care prin natura lor supraviețuiesc încetării, inclusiv cele privind confidențialitatea, răspunderea, despăgubirea, proprietatea intelectuală și legea aplicabilă, rămân în vigoare.

## Răspunderea

Platforma este furnizată „ca atare” și „în funcție de disponibilitate”. Societatea nu garantează funcționarea neîntreruptă sau lipsa erorilor și poate restricționa temporar Serviciile pentru întreținere, actualizări, motive de securitate sau limitări de capacitate, anunțând în prealabil intervențiile programate, atunci când este posibil.

Societatea nu răspunde pentru conduita Utilizatorilor{% if marketplace.lead_requests %}, pentru conținutul Cererilor de ofertă{% endif %}{% if signals.reviews %} și al recenziilor{% endif %}, pentru rezultatele comerciale ale Partenerului și nici pentru prejudiciile cauzate de serviciile terților pe care nu le controlează, cum ar fi comunicațiile sau procesarea plăților.

În măsura permisă de lege, răspunderea totală a Societății față de Partener pentru toate pretențiile decurgând din contract sau în legătură cu acesta este limitată la sumele plătite de Partener Societății în cele {{ service.liability_cap_months | default(12) }} luni anterioare evenimentului care a generat răspunderea, iar Societatea nu răspunde pentru beneficiul nerealizat, pierderea clientelei, pierderea unor oportunități sau alte prejudicii indirecte. Aceste limitări nu se aplică prejudiciilor cauzate cu intenție sau din culpă gravă, prejudiciilor aduse vieții, integrității fizice sau sănătății și nici în celelalte cazuri în care legea nu permite limitarea răspunderii (art. 1355 din Codul civil).

**Despăgubirea Societății.** Partenerul despăgubește Societatea pentru orice prejudiciu, sancțiune, cost sau cheltuială, inclusiv onorariile de avocat, rezultate din pretenții ale Utilizatorilor, ale autorităților sau ale terților în legătură cu Conținutul Partenerului, cu produsele și serviciile sale{% if marketplace.lead_requests %}, cu prelucrarea Lead-urilor{% endif %} sau cu încălcarea Termenilor ori a legii de către Partener sau de către persoanele pentru care acesta răspunde. Societatea notifică Partenerul cu privire la orice astfel de pretenție și cooperează cu acesta în apărare.

## Confidențialitatea

Partenerul păstrează confidențialitatea informațiilor nepublice privind Platforma, condițiile comerciale negociate, statisticile și orice alte informații primite de la Societate, pe durata contractului și timp de 3 ani după încetarea acestuia, și le folosește numai în scopul executării contractului.

## Datele cu caracter personal

Societatea prelucrează datele Utilizatorilor business și ale membrilor echipei Partenerului în calitate de operator, potrivit Politicii de confidențialitate, pe care Partenerul o aduce la cunoștința acestora. Comunicările comerciale ale Societății către Utilizatorii business se transmit numai cu acordul exprimat printr-o căsuță separată, nebifată în prealabil, și pot fi refuzate oricând prin legătura de dezabonare din fiecare mesaj.

Pentru datele {% if marketplace.lead_requests %}din Lead-uri și pentru celelalte date ale Utilizatorilor {% endif %}pe care le primește prin Platformă, precum și pentru datele persoanelor din echipa sa pe care le publică, Partenerul este operator independent. Părțile nu acționează ca operatori asociați în sensul art. 26 din Regulamentul (UE) 2016/679 și nici în raport de operator și persoană împuternicită; fiecare parte respectă legislația privind protecția datelor pentru prelucrările proprii și cooperează cu cealaltă parte pentru exercitarea drepturilor persoanelor vizate.

## Proprietatea intelectuală

Platforma, denumirea și mărcile Societății, designul, codul sursă și bazele de date aparțin Societății. Partenerul primește un drept limitat, neexclusiv, netransmisibil și revocabil de a utiliza Platforma potrivit destinației sale și Termenilor. Partenerului îi este interzis să copieze, să modifice, să decompileze, să extragă bazele de date, să revândă sau să exploateze comercial Platforma ori să folosească denumirile și însemnele Societății în alt mod decât pentru a menționa, în mod corect, prezența sa pe Platformă. Sugestiile de îmbunătățire transmise Societății pot fi folosite liber de aceasta.

## Forța majoră

Niciuna dintre părți nu răspunde pentru neexecutarea obligațiilor cauzată de un eveniment de forță majoră, astfel cum este definit de art. 1351 din Codul civil, inclusiv de întreruperi majore ale rețelelor de comunicații, atacuri informatice de amploare sau măsuri ale autorităților. Partea care invocă forța majoră o notifică celeilalte în cel mult 15 zile de la producerea evenimentului și ia măsurile rezonabile pentru limitarea efectelor acestuia. Dacă evenimentul durează mai mult de 60 de zile, oricare dintre părți poate înceta contractul fără despăgubiri.

## Legea aplicabilă și soluționarea litigiilor

Contractul este guvernat de legea română. Litigiile se soluționează pe cale amiabilă, inclusiv prin sistemul de reclamații și prin medierea prevăzute mai sus, iar în lipsa unei înțelegeri, de instanțele judecătorești competente de la sediul Societății.

## Dispoziții finale

Partenerul nu poate cesiona contractul sau Contul fără acordul scris al Societății. Societatea poate cesiona contractul unei alte societăți, în special în cazul reorganizării sau al transferului Platformei, cu notificarea Partenerului și fără diminuarea drepturilor acestuia. Dacă o prevedere a Termenilor este declarată nulă sau inaplicabilă, celelalte prevederi rămân în vigoare, iar prevederea afectată se înlocuiește cu una valabilă, cât mai apropiată de scopul urmărit. Termenii, împreună cu documentele la care fac trimitere, reprezintă întregul acord dintre părți cu privire la Servicii. Termenii nu creează între părți un raport de parteneriat, de societate, de mandat, de franciză sau de muncă.

Comunicările Societății către Partener se transmit la adresa de e-mail din Cont sau prin interfața de administrare și se consideră primite în ziua lucrătoare următoare transmiterii. Comunicările Partenerului către Societate se transmit la {{ contact.partners_email | default(contact.email) }} sau la adresa {{ contact.address | default(company.address) }}.

## Contact

{{ company.legal_name }}
{{ contact.address | default(company.address) }}
E-mail pentru Parteneri: {{ contact.partners_email | default(contact.email) }} · Telefon: {{ contact.phone }}

---

## Anexă — Clauze acceptate în mod expres

Conform art. 1203 din Codul civil, Partenerul declară că a citit, a înțeles și acceptă în mod expres următoarele clauze:

- secțiunea „Răspunderea” — limitarea răspunderii Societății și despăgubirea Societății;
- secțiunea „Restricționarea, suspendarea și încetarea” și paragraful privind neplata din secțiunea „Planurile, prețurile și plata” — dreptul Societății de a suspenda executarea obligațiilor;
- secțiunile „Restricționarea, suspendarea și încetarea” și „Durata și încetarea contractului” — dreptul Societății de a înceta unilateral contractul;
- secțiunea „Modificarea Termenilor și a Serviciilor” — modificarea Termenilor, a Serviciilor și a prețurilor;
- secțiunea „Planurile, prețurile și plata” — reînnoirea automată a abonamentelor;
- secțiunea „Conținutul Partenerului” — licența acordată Societății asupra Conținutului;
- secțiunea „Legea aplicabilă și soluționarea litigiilor” — legea aplicabilă și competența instanțelor de la sediul Societății.

Acceptarea se exprimă printr-o bifă distinctă, nepreselectată, cu mențiunea „Accept în mod expres clauzele enumerate în Anexa «Clauze acceptate în mod expres», conform art. 1203 din Codul civil”, sau prin semnătură.

*Ultima actualizare: {{ doc.effective_date }} · Versiunea {{ doc.version }}*
