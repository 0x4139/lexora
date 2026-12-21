---
slug: terms-of-sale
title: Termeni și condiții de vânzare
inventory_ids: ["061", "062", "063", "064", "070", "079", "080"]
document_type: public
legal_basis: ["OUG 34/2014 art. 6, 8, 9-16, 18, 19^1, 20, 22, 22^1, 25", "Legea 365/2002 art. 5, 8, 9", "HG 947/2000 art. 3, 4^1, 7", "Legea 363/2007 art. 7 alin. (6)", "OUG 140/2021", "OUG 141/2021", "OG 38/2015 art. 19", "Ordinul ANPC nr. 449/2022 (modificat prin Ordinul ANPC nr. 270/2026)", "Codul civil art. 1203", "Codul de procedură civilă art. 113 alin. (1) pct. 8 și art. 126 alin. (2)", "Regulamentul (CE) nr. 593/2008 (Roma I) art. 6", "Legea 31/1990 art. 74"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: OUG 34/2014 consolidată la 27.03.2026 - lista informațiilor precontractuale (art. 6), butonul de comandă (art. 8 alin. (2)), momentul încheierii contractului (art. 8 alin. (9)), livrare (art. 18), comisioane pentru mijloace de plată (art. 19^1), transferul riscului (art. 20), plăți suplimentare (art. 22)
  - url: https://legislatie.just.ro/Public/DetaliiDocumentAfis/308474
    retrieved: 2026-12-21
    used_for: OUG 18/2026 - noile informații precontractuale aplicabile de la 27.09.2026 (livrare ecologică, notificarea armonizată privind garanția legală, actualizări software, reparabilitate) și art. 19^1 aplicabil de la 19.06.2026
  - url: https://legislatie.just.ro/Public/DetaliiDocument/37075
    retrieved: 2026-12-21
    used_for: "Legea 365/2002 - informații generale (art. 5), informații înainte de comandă (art. 8: etape tehnice, stocarea contractului, corectarea erorilor, limba, coduri de conduită), confirmarea primirii comenzii (art. 9)"
  - url: https://legislatie.just.ro/Public/DetaliiDocument/255257
    retrieved: 2026-12-21
    used_for: HG 947/2000 - prețuri exprimate în lei cu TVA inclus (art. 2-3), regula prețului anterior la reduceri - cel mai scăzut preț din ultimele 30 de zile / 10 zile / perioada mai scurtă de comercializare / reduceri progresive (art. 4^1)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/88290
    retrieved: 2026-12-21
    used_for: Legea 363/2007 art. 7 alin. (6) - informarea privind verificarea recenziilor
  - url: https://legislatie.just.ro/Public/DetaliiDocument/257649
    retrieved: 2026-12-21
    used_for: Ordinul ANPC nr. 449/2022 consolidat - pictograma SAL cu link către https://reclamatiisal.anpc.ro (modificat prin Ordinul nr. 270/2026, fără referiri la SOL)
  - url: https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf
    retrieved: 2026-12-21
    used_for: Ghidul ANPC de bune practici pentru comerțul online (ediția 2026) - prezentarea informațiilor „imediat înainte” de comandă, revizuirea comenzii, SAL, ECC România
  - url: https://www.emag.ro/help/termeni-si-conditii/
    retrieved: 2026-12-21
    used_for: structura unui T&C de magazin online românesc (documente contractuale, comandă, facturare, livrare, garanții, SAL) și definiția „prețului tăiat” (cel mai scăzut preț din ultimele 30 de zile)
  - url: https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf
    retrieved: 2026-12-21
    used_for: formularea clauzelor privind încheierea contractului, limba contractului și stocarea textului comenzii (versiunea iunie 2026)
  - url: https://intercom.help/SellaviRO/ro/articles/12276458-pagina-termeni-și-condiții-șablon
    retrieved: 2026-12-21
    used_for: structura unui șablon românesc de T&C pentru magazine online (pașii tehnici de încheiere a contractului, clauze speciale pentru consumatori, plăți cu cardul)
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "formularea informării privind verificarea recenziilor și a interdicției recenziilor false"
last_legal_check: 2026-12-21
---

# Termeni și condiții de vânzare

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

Prezentul document stabilește condițiile în care {{ company.legal_name }} vinde{% if business.sells_goods %} bunuri{% endif %}{% if business.sells_goods and business.sells_digital %} și{% endif %}{% if business.sells_digital %} conținut digital{% endif %} prin intermediul site-ului {{ site.url }}. Vă rugăm să îl citiți cu atenție înainte de a plasa o comandă. Puteți salva și tipări oricând acest document; versiunea aplicabilă comenzii dumneavoastră vă este transmisă și pe e-mail, odată cu confirmarea comenzii.

## Definiții

În prezentul document, următorii termeni au înțelesul de mai jos:

- **Vânzătorul** – {{ company.legal_name }}, identificată în secțiunea „Informații despre Vânzător”;
- **Site-ul** – site-ul {{ site.url }}, inclusiv subdomeniile și interfețele sale mobile;
- **Cumpărătorul** – persoana fizică sau juridică care plasează o Comandă pe Site;
- **Consumatorul** – Cumpărătorul persoană fizică ce acționează în scopuri din afara activității sale comerciale, industriale, de producție, artizanale sau liberale;
- **Produsele** – {% if business.sells_goods %}bunurile{% endif %}{% if business.sells_goods and business.sells_digital %} și {% endif %}{% if business.sells_digital %}conținutul digital{% endif %} oferite spre vânzare pe Site;
- **Comanda** – solicitarea fermă de cumpărare a unuia sau mai multor Produse, transmisă de Cumpărător prin Site;
- **Contractul** – contractul la distanță încheiat între Vânzător și Cumpărător în condițiile secțiunii „Comanda și încheierea Contractului”;
- **Suport durabil** – orice instrument care permite stocarea informațiilor într-un mod accesibil pentru consultare ulterioară și reproducerea lor neschimbată (de exemplu, e-mailul sau un fișier PDF).

Prevederile prezentului document care se referă la Consumatori nu se aplică Cumpărătorilor care acționează în scopuri profesionale{% if business.b2b %}; acestora li se aplică, în plus, secțiunea „Prevederi aplicabile Cumpărătorilor persoane juridice și profesioniști”{% endif %}.

## Informații despre Vânzător

- Denumire: **{{ company.legal_name }}**
- Sediul social: {{ company.address }}
- Nr. de ordine în Registrul Comerțului: {{ company.reg_com }}{% if company.euid %}, EUID {{ company.euid }}{% endif %}
- Cod unic de înregistrare: {% if company.vat_payer %}RO{% endif %}{{ company.cui }}
- Capital social: {{ company.share_capital }}
- Adresa pentru corespondență și reclamații: {{ contact.address | default(company.address) }}
- Telefon: {{ contact.phone }} (tarif normal, fără costuri suplimentare față de tariful de bază)
- E-mail: {{ contact.email }}{% if contact.complaints_email %}; reclamații și retururi: {{ contact.complaints_email }}{% endif %}

Toate comunicările scrise transmise prin e-mail sunt păstrate pe un suport durabil, cu data și ora transmiterii.

## Informații precontractuale esențiale

Înainte de plasarea Comenzii, vă punem la dispoziție, în mod clar și inteligibil, informațiile prevăzute la art. 6 alin. (1) din Ordonanța de urgență a Guvernului nr. 34/2014 („OUG nr. 34/2014”). Pe scurt:

| Informație | Unde o găsiți |
|---|---|
| Principalele caracteristici ale Produselor | Pagina fiecărui Produs și secțiunea „Produsele” |
| Identitatea și datele de contact ale Vânzătorului | Secțiunea „Informații despre Vânzător” și pagina „Informații despre companie” |
| Prețul total, cu toate taxele incluse, și costurile de livrare | Pagina Produsului, coșul de cumpărături și pagina de finalizare a comenzii; secțiunile „Prețuri și taxe” și „Reduceri de preț” |
| Modalitățile de plată și de livrare, termenul de livrare, restricțiile de livrare | Secțiunile „Plata” și „Livrarea”; restricțiile și mijloacele de plată sunt afișate cel târziu la începutul procesului de comandă |
{% if business.b2c %}| Dreptul de retragere, condițiile, termenul, procedura, funcția de retragere online și formularul de retragere | Secțiunea „Dreptul de retragere” și documentele „Informații privind dreptul de retragere” și „Formular standard de retragere” |
| Excepțiile de la dreptul de retragere | Documentul „Informații privind dreptul de retragere” și pagina Produsului vizat |
{% endif %}| Garanția legală de conformitate și, după caz, garanțiile comerciale și serviciile post-vânzare | Secțiunea „Garanții” |
| Politica de soluționare a reclamațiilor și mecanismele extrajudiciare | Secțiunea „Reclamații și soluționarea litigiilor” |

Aceste informații fac parte integrantă din Contract și nu pot fi modificate decât prin acordul expres al părților (art. 6 alin. (5) din OUG nr. 34/2014). Toate informațiile contractuale sunt prezentate în limba română.

## Produsele

Principalele caracteristici ale fiecărui Produs sunt descrise pe pagina acestuia. Imaginile au caracter de prezentare; culorile și proporțiile pot varia în funcție de setările dispozitivului dumneavoastră, fără a modifica caracteristicile descrise.

Disponibilitatea Produselor este afișată pe pagina fiecărui Produs. Plasarea unei Comenzi nu garantează disponibilitatea Produsului până la acceptarea Comenzii.
{% if business.sells_digital %}
Pentru conținutul digital, pagina Produsului indică, după caz, funcționalitatea acestuia, inclusiv măsurile tehnice de protecție aplicabile, precum și orice compatibilitate și interoperabilitate relevante cu echipamente hardware și software de care avem cunoștință (art. 6 alin. (1) lit. r) și s) din OUG nr. 34/2014).
{% endif %}
Acolo unde producătorul ne pune la dispoziție astfel de informații, pagina Produsului indică, de asemenea: punctajul posibilității de reparare; disponibilitatea, costul estimat și procedura de comandare a pieselor de schimb; disponibilitatea instrucțiunilor de reparare și întreținere și eventualele restricții de reparare; pentru bunurile cu elemente digitale și pentru conținutul digital, perioada minimă în care sunt furnizate actualizări de software.
{% if signals.reviews %}
**Recenzii.** Pe Site sunt publicate recenzii ale clienților și oferim acces la toate recenziile privind Produsele, atât pozitive, cât și negative. {% if reviews.verified %}Publicăm numai recenzii provenite de la consumatori care au utilizat sau au achiziționat efectiv Produsul, pe care le verificăm astfel: {% elif reviews.verified is defined %}Nu verificăm individual dacă fiecare autor a utilizat sau a achiziționat efectiv Produsul, însă luăm următoarele măsuri pentru a limita recenziile neautentice: {% else %}[DE COMPLETAT: reviews.verified — dacă Vânzătorul verifică faptul că recenziile provin de la consumatori care au utilizat sau au achiziționat efectiv Produsul] Măsurile luate sunt: {% endif %}{% if reviews.verification_measures %}{% for m in reviews.verification_measures %}{{ m }}{% if not loop.last %}; {% endif %}{% endfor %}.{% else %}[DE COMPLETAT: reviews.verification_measures — de exemplu, „publicăm doar recenzii transmise de clienți care au cumpărat Produsul de pe Site, pe baza unei invitații trimise după livrare”].{% endif %} Informarea privind modul de verificare a recenziilor este obligatorie potrivit art. 7 alin. (6) din Legea nr. 363/2007. Nu publicăm și nu comandăm recenzii false și nu eliminăm recenziile pentru simplul motiv că sunt negative (Anexa nr. 1 pct. 26 și 27 din Legea nr. 363/2007).{% if reviews.incentives %} Unele recenzii sunt transmise în urma unei invitații însoțite de un avantaj ({{ reviews.incentives }}), acordat indiferent de caracterul pozitiv sau negativ al recenziei; aceste recenzii sunt marcate ca atare.{% endif %}{% if links.review_policy %} Regulile complete sunt descrise în [Politica de recenzii și moderare]({{ links.review_policy }}).{% endif %}
{% endif %}
## Prețuri și taxe

Prețurile Produselor sunt exprimate în lei (RON).{% if company.vat_payer %} Prețurile afișate sunt prețuri finale și includ taxa pe valoarea adăugată (TVA) în cota legală, precum și toate celelalte taxe aplicabile.{% else %} Vânzătorul nu este înregistrat în scopuri de TVA; prețurile afișate sunt prețuri finale și nu conțin TVA, iar facturile se emit fără TVA.{% endif %}

{% if business.sells_goods %}
Costurile de livrare nu sunt incluse în prețul Produsului, cu excepția cazului în care se indică altfel, și sunt afișate separat, în mod clar, în coșul de cumpărături și pe pagina de finalizare a comenzii, înainte de plasarea Comenzii. Costuri de livrare aplicabile: {{ delivery.costs }}.
{% endif %}
Prețul total de plată, cu toate taxele și costurile incluse, vă este afișat în mod clar și foarte vizibil imediat înainte de plasarea Comenzii. Nu veți suporta costuri suplimentare despre care nu ați fost informat înainte de plasarea Comenzii (art. 6 alin. (6) din OUG nr. 34/2014).

Nu vă solicităm nicio plată suplimentară față de prețul Produselor fără consimțământul dumneavoastră expres. Opțiunile cu plată suplimentară (de exemplu, livrarea expresă, ambalarea cadou sau serviciile auxiliare) nu sunt niciodată preselectate (art. 22 din OUG nr. 34/2014).

Dacă prețul unui Produs a fost personalizat pe baza unui proces decizional automatizat, acest lucru vă este indicat în mod expres, lângă prețul respectiv (art. 6 alin. (1) lit. e^1) din OUG nr. 34/2014).

Prețurile sunt valabile pe durata afișării lor pe Site. Prețul aplicabil Comenzii este cel afișat în momentul plasării acesteia; modificările ulterioare de preț nu afectează Comenzile deja plasate.

**Erori de preț.** Dacă, înainte de acceptarea Comenzii, constatăm că prețul afișat pentru un Produs este vădit eronat (de exemplu, ca urmare a unei erori tehnice sau materiale evidente), vă vom informa de îndată și vă vom oferi posibilitatea de a confirma Comanda la prețul corect sau de a renunța la aceasta, caz în care vă rambursăm integral, fără întârziere, orice sumă achitată.

## Reduceri de preț

Orice anunț de reducere de preț indică, alături de prețul redus, prețul anterior, care reprezintă cel mai scăzut preț practicat de Vânzător pe Site în ultimele 30 de zile înainte de data aplicării reducerii de preț (art. 4^1 din Hotărârea Guvernului nr. 947/2000, republicată).

Pentru produsele susceptibile de a se deteriora sau a se perima rapid, prețul anterior este cel mai scăzut preț practicat în ultimele 10 zile înainte de aplicarea reducerii.

Pentru Produsele comercializate pe Site de mai puțin de 30 de zile, prețul anterior este cel mai scăzut preț practicat în această perioadă, iar perioada respectivă este indicată în mod clar lângă prețul anterior.

Dacă reducerea este majorată treptat pe durata aceleiași campanii, prețul anterior este prețul fără reducere practicat înainte de prima aplicare a reducerii.

Condițiile ofertelor promoționale (reduceri, cadouri, vouchere, campanii) sunt prezentate clar pe Site, împreună cu perioada de valabilitate și eventualele limitări de stoc, și sunt ușor accesibile (art. 6 alin. (2) lit. c) din Legea nr. 365/2002).

## Comanda și încheierea Contractului

Prezentarea Produselor pe Site constituie o invitație de a face o ofertă. Pentru a încheia Contractul, parcurgeți următoarele etape tehnice (art. 8 alin. (1) lit. a) din Legea nr. 365/2002):

1. adăugați Produsele dorite în coșul de cumpărături;
2. accesați coșul de cumpărături, unde puteți verifica și modifica Produsele și cantitățile;
3. {% if signals.accounts %}vă autentificați în contul de client, vă creați un cont sau continuați fără cont și {% endif %}completați datele de facturare și de livrare;
4. alegeți modalitatea de livrare și modalitatea de plată; eventualele restricții de livrare și mijloacele de plată acceptate sunt afișate cel târziu la începutul procesului de comandă (art. 8 alin. (3) din OUG nr. 34/2014);
5. verificați rezumatul Comenzii, care cuprinde principalele caracteristici ale Produselor, prețul total cu toate taxele și costurile de livrare incluse și, după caz, existența și durata garanției comerciale de durabilitate oferite de producător, durata Contractului și durata minimă a obligațiilor dumneavoastră; în această etapă puteți identifica și corecta orice eroare de introducere a datelor, revenind la pașii anteriori sau modificând conținutul coșului de cumpărături;
6. luați la cunoștință prezentul document, informațiile privind dreptul de retragere și Politica de confidențialitate, apoi plasați Comanda apăsând butonul „Comandă cu obligație de plată”. Prin apăsarea acestui buton recunoașteți în mod explicit că plasarea Comenzii implică obligația de a plăti prețul (art. 8 alin. (2) din OUG nr. 34/2014).

Imediat după plasarea Comenzii, vă transmitem pe e-mail o confirmare a primirii Comenzii (art. 9 alin. (3) din Legea nr. 365/2002). Această confirmare de primire nu reprezintă acceptarea Comenzii.

Contractul se consideră încheiat în momentul în care vă transmitem, pe un suport durabil (e-mail), confirmarea acceptării Comenzii (art. 8 alin. (9) din OUG nr. 34/2014). Confirmarea acceptării Comenzii cuprinde toate informațiile prevăzute la art. 6 alin. (1) din OUG nr. 34/2014, prezentul document în versiunea aplicabilă, informațiile privind dreptul de retragere și formularul de retragere, cu excepția cazului în care vi le-am transmis deja pe un suport durabil înainte de încheierea Contractului. Confirmarea vă este transmisă într-un termen rezonabil și cel târziu la momentul livrării{% if business.sells_digital %} sau înainte de începerea furnizării conținutului digital{% endif %} (art. 8 alin. (7) din OUG nr. 34/2014).

**Stocarea Contractului.** {% if signals.accounts %}Textul Comenzii și documentele contractuale sunt stocate de Vânzător și sunt accesibile în secțiunea „Comenzile mele” a contului dumneavoastră; în toate cazurile, vă sunt transmise pe e-mail și le puteți salva sau tipări.{% else %}Textul Comenzii și documentele contractuale vă sunt transmise pe e-mail, odată cu confirmarea Comenzii, și le puteți salva sau tipări. Vânzătorul stochează Comanda în sistemele sale în scopul executării Contractului și al îndeplinirii obligațiilor legale, însă aceasta nu este accesibilă online după finalizare.{% endif %}

**Limba Contractului.** Contractul se încheie în limba română.

**Coduri de conduită.** {% if business.codes_of_conduct %}Vânzătorul a aderat la următoarele coduri de conduită, care pot fi consultate prin mijloace electronice: {% for c in business.codes_of_conduct %}{{ c }}{% if not loop.last %}; {% endif %}{% endfor %}.{% else %}La data prezentei versiuni, Vânzătorul nu a declarat aderarea la vreun cod de conduită relevant în sensul art. 8 alin. (1) lit. e) din Legea nr. 365/2002.{% endif %}

**Refuzul Comenzii.** Înainte de acceptare, putem refuza o Comandă, cu informarea dumneavoastră, în special dacă Produsul nu mai este disponibil, dacă plata nu a fost autorizată, dacă datele furnizate sunt incomplete ori vădit eronate sau dacă există indicii rezonabile de fraudă. Orice sumă eventual încasată pentru o Comandă refuzată vă este rambursată integral, fără întârzieri nejustificate.

## Anularea Comenzii

**Anularea de către Cumpărător.** Puteți anula Comanda, fără costuri, până la predarea coletului către transportator, contactându-ne la {{ contact.email }} sau la {{ contact.phone }}{% if signals.accounts %} ori din secțiunea „Comenzile mele” a contului dumneavoastră{% endif %}.{% if business.b2c %} După predarea către transportator, Consumatorii se pot retrage din Contract potrivit secțiunii „Dreptul de retragere”.{% endif %}

**Indisponibilitatea Produsului după acceptarea Comenzii.** Dacă, după încheierea Contractului, un Produs nu mai poate fi livrat, vă informăm de îndată și vă propunem, după caz, un termen suplimentar de livrare sau un Produs echivalent, pe care îl puteți accepta ori refuza. Dacă refuzați sau dacă nu este posibilă nicio alternativă, Contractul încetează pentru Produsul respectiv și vă rambursăm sumele plătite pentru acesta fără întârzieri nejustificate și în cel mult 7 zile.

**Nelivrarea în termen.** Dacă nu livrăm Produsele în termenul convenit sau, în lipsa unui termen convenit, în cel mult 30 de zile de la încheierea Contractului, ne puteți solicita livrarea într-un termen suplimentar corespunzător. Dacă nici în acest termen nu livrăm Produsele, aveți dreptul la rezoluțiunea Contractului, caz în care vă rambursăm toate sumele plătite fără întârzieri nejustificate și în cel mult 7 zile de la data la care ne-ați comunicat decizia dumneavoastră (art. 18 din OUG nr. 34/2014). Puteți declara rezoluțiunea imediat, fără a acorda un termen suplimentar, dacă am refuzat livrarea sau dacă termenul de livrare era esențial și ne-ați informat despre aceasta înainte de încheierea Contractului.

## Plata

Puteți plăti Produsele prin următoarele modalități:
{% for m in payments.methods %}
- {{ m }}
{% endfor %}
Plățile se efectuează în lei (RON). Dacă plătiți cu un card emis în altă monedă, conversia este efectuată de banca emitentă, la cursul și cu comisioanele stabilite de aceasta, fără vreo implicare a Vânzătorului.

Plățile cu cardul, acolo unde această modalitate este disponibilă, sunt procesate de furnizori de servicii de plată autorizați, prin conexiune securizată. Vânzătorul nu are acces la datele complete ale cardului dumneavoastră și nu le stochează.

Nu vă percepem, pentru utilizarea unui anumit mijloc de plată, comisioane care depășesc costul suportat de Vânzător pentru utilizarea acelui mijloc de plată (art. 19^1 din OUG nr. 34/2014). Orice cost aferent unui mijloc de plată vă este afișat înainte de plasarea Comenzii.

Factura fiscală se emite pe baza datelor de facturare furnizate de dumneavoastră și vă este pusă la dispoziție în format electronic{% if signals.accounts %} în contul de client și{% endif %} pe e-mail. Vă rugăm să verificați corectitudinea acestor date înainte de plasarea Comenzii.
{% if business.sells_goods %}
Dreptul de proprietate asupra bunurilor se transferă Cumpărătorului la momentul plății integrale a prețului și al livrării, oricare dintre acestea intervine ultimul.
{% endif %}{% if business.sells_goods %}
## Livrarea

Livrăm în următoarele zone: {{ delivery.zones }}. Eventualele restricții de livrare sunt afișate cel târziu la începutul procesului de comandă.

Livrarea se efectuează prin: {{ delivery.carriers }}. Termenul estimat de livrare: {{ delivery.times }}. Cu excepția cazului în care am convenit altfel, livrăm Produsele fără întârzieri nejustificate și, în orice caz, în cel mult 30 de zile de la încheierea Contractului (art. 18 alin. (1) din OUG nr. 34/2014).

{% if delivery.eco_options %}Modalități de livrare ecologice disponibile: {{ delivery.eco_options }}. {% endif %}Acolo unde sunt disponibile, modalitățile de livrare ecologice sunt indicate distinct în pagina de alegere a modalității de livrare (art. 6 alin. (1) lit. g) din OUG nr. 34/2014).

Riscul de pierdere sau de deteriorare a bunurilor se transferă Consumatorului în momentul în care acesta sau o terță persoană desemnată de acesta, alta decât transportatorul, intră în posesia fizică a bunurilor (art. 20 din OUG nr. 34/2014).

Vă recomandăm să verificați starea coletului la primire, în prezența curierului, și să ne semnalați neîntârziat orice deteriorare vizibilă; omisiunea de a face acest lucru nu vă afectează drepturile legale.

Detalii suplimentare se regăsesc în Politica de livrare publicată pe Site.
{% endif %}{% if business.b2c %}
## Dreptul de retragere

În calitate de Consumator, aveți dreptul de a vă retrage din Contract, fără a preciza motivele, în termen de {{ returns.period_days }}{% if returns.period_days | default(14) >= 20 %} de{% endif %} zile{% if business.sells_goods %} de la ziua în care dumneavoastră sau o terță persoană indicată de dumneavoastră, alta decât transportatorul, intrați în posesia fizică a bunurilor{% endif %}{% if business.sells_digital %}{% if business.sells_goods %} sau, pentru conținutul digital care nu este livrat pe un suport material,{% endif %} de la data încheierii Contractului{% endif %}.

Vă puteți exercita dreptul de retragere: (a) online, prin funcția „Retrageți-vă din contract aici”, disponibilă la {{ returns.withdrawal_url }}, urmată de apăsarea butonului „Confirmați retragerea”, caz în care vă transmitem, fără întârzieri nejustificate, o confirmare de primire pe e-mail, cu conținutul retragerii și data și ora transmiterii acesteia; (b) prin formularul standard de retragere; sau (c) prin orice altă declarație neechivocă transmisă prin poștă la {{ contact.address | default(company.address) }} ori prin e-mail la {{ contact.complaints_email | default(contact.email) }}.

Vă rambursăm toate sumele primite, inclusiv costurile livrării standard, fără întârzieri nejustificate și în cel mult 14 zile de la data la care am fost informați despre retragere, folosind aceeași modalitate de plată, cu excepția cazului în care v-ați exprimat acordul expres pentru o altă modalitate și fără comisioane pentru dumneavoastră.{% if business.sells_goods %} {% if returns.cost_borne_by == "seller" %}Costul returnării bunurilor este suportat de Vânzător.{% else %}Costul direct al returnării bunurilor este suportat de dumneavoastră.{% endif %}{% endif %}

Condițiile complete, efectele retragerii și excepțiile de la dreptul de retragere prevăzute la art. 16 din OUG nr. 34/2014 sunt descrise în documentul „Informații privind dreptul de retragere”, care face parte integrantă din prezentul document. Modelul de formular de retragere este disponibil în documentul „Formular standard de retragere”. Pentru Produsele exceptate de la dreptul de retragere, această împrejurare este indicată pe pagina Produsului înainte de plasarea Comenzii.
{% if business.sells_digital %}
**Conținut digital.** Dacă solicitați ca furnizarea conținutului digital care nu este livrat pe un suport material să înceapă înainte de expirarea perioadei de retragere, vă vom cere, înainte de plasarea Comenzii, să vă exprimați în mod expres acordul în acest sens și să confirmați că ați luat cunoștință de faptul că vă pierdeți dreptul de retragere odată cu începerea executării. Câmpurile aferente nu sunt preselectate. Confirmarea acestui acord vă este transmisă pe un suport durabil, odată cu confirmarea Contractului (art. 8 alin. (7) lit. b) și art. 16 lit. m) din OUG nr. 34/2014).
{% endif %}{% endif %}
## Garanții
{% if business.sells_goods %}
**Garanția legală de conformitate.** Bunurile vândute Consumatorilor beneficiază de garanția legală de conformitate prevăzută de Ordonanța de urgență a Guvernului nr. 140/2021 privind anumite aspecte referitoare la contractele de vânzare de bunuri, pentru o durată minimă de doi ani de la livrare. În cazul unei neconformități, aveți dreptul, fără costuri, la aducerea bunului în conformitate prin reparare sau înlocuire, la reducerea proporțională a prețului sau la încetarea Contractului, în condițiile legii. Informațiile privind garanția legală vă sunt prezentate și prin notificarea armonizată prevăzută la art. 22^1 din OUG nr. 34/2014. Detalii se regăsesc în documentul „Garanția legală de conformitate și garanția comercială” publicat pe Site.
{% endif %}{% if business.sells_digital %}
**Conținut digital.** Conținutul digital{% if business.saas %} și serviciile digitale{% endif %} beneficiază de garanția legală de conformitate prevăzută de Ordonanța de urgență a Guvernului nr. 141/2021 privind anumite aspecte referitoare la contractele de furnizare de conținut digital și de servicii digitale, inclusiv în ceea ce privește actualizările necesare menținerii conformității.
{% endif %}
**Garanții comerciale și servicii post-vânzare.** Dacă pentru un Produs se acordă o garanție comercială (inclusiv o garanție comercială de durabilitate oferită de producător) sau servicii post-vânzare, existența, durata și condițiile acestora sunt indicate pe pagina Produsului și în certificatul de garanție. Garanțiile comerciale se acordă în plus față de garanția legală de conformitate și nu afectează drepturile dumneavoastră legale.

## Răspundere

Vânzătorul răspunde pentru executarea Contractului în condițiile legii. Nicio prevedere a prezentului document nu limitează sau exclude drepturile pe care Consumatorii le au potrivit legislației privind protecția consumatorilor; orice clauză care ar avea un asemenea efect nu este obligatorie pentru Consumator (art. 25 din OUG nr. 34/2014).

Vânzătorul nu răspunde pentru neexecutarea obligațiilor sale în caz de forță majoră, în condițiile art. 1351 din Codul civil, cu informarea dumneavoastră fără întârziere. Dacă forța majoră durează mai mult de 30 de zile, oricare dintre părți poate declara încetarea Contractului, iar sumele achitate pentru Produsele nelivrate se rambursează integral.

## Reclamații și soluționarea litigiilor

**Reclamații.** Ne puteți transmite orice reclamație la {{ contact.complaints_email | default(contact.email) }}, la telefon {{ contact.phone }} sau prin poștă la {{ contact.address | default(company.address) }}, indicând numărul Comenzii și descrierea problemei. Vă confirmăm primirea reclamației și vă transmitem un răspuns în cel mai scurt timp posibil și în cel mult 30 de zile.
{% if business.b2c %}
**Soluționarea alternativă a litigiilor (SAL).** Dacă nu am reușit să soluționăm împreună reclamația dumneavoastră, vă puteți adresa Direcției de soluționare alternativă a litigiilor din cadrul Autorității Naționale pentru Protecția Consumatorilor (ANPC), entitatea SAL competentă, prin platforma https://reclamatiisal.anpc.ro. Informații suplimentare sunt disponibile la https://anpc.ro. Procedura SAL este gratuită pentru consumatori, iar soluția propusă nu este obligatorie decât dacă ambele părți o acceptă.

**Litigii transfrontaliere.** Dacă aveți reședința într-un alt stat membru al Uniunii Europene, în Islanda sau în Norvegia, vă puteți adresa Centrului European al Consumatorilor din statul dumneavoastră de reședință, care va colabora cu Centrul European al Consumatorilor România.

**Instanțele judecătorești.** Recurgerea la SAL nu este obligatorie și nu vă îngrădește dreptul de a vă adresa instanțelor judecătorești. În calitate de Consumator, puteți introduce acțiunea la instanța de la domiciliul dumneavoastră (art. 113 alin. (1) pct. 8 din Codul de procedură civilă). Acțiunile Vânzătorului împotriva unui Consumator se introduc la instanța de la domiciliul Consumatorului.
{% endif %}
## Date cu caracter personal

Datele cu caracter personal necesare încheierii și executării Contractului sunt prelucrate în conformitate cu Regulamentul (UE) 2016/679 (GDPR), astfel cum este descris în Politica de confidențialitate publicată pe Site. Pentru întrebări privind protecția datelor ne puteți scrie la {{ contact.privacy_email | default(contact.email) }}.
{% if business.b2b %}
## Prevederi aplicabile Cumpărătorilor persoane juridice și profesioniști

(1) Cumpărătorii care acționează în scopuri profesionale nu beneficiază de dreptul legal de retragere și nici de celelalte drepturi conferite exclusiv Consumatorilor. Orice retur acceptat de Vânzător în afara garanției legale se face pe baza acordului părților.

(2) Prin derogare de la art. 8 alin. (1) și (2) din Legea nr. 365/2002, astfel cum permite alin. (3) al aceluiași articol, părțile pot conveni proceduri de comandă diferite, inclusiv prin comenzi transmise pe e-mail sau prin contracte-cadru.

(3) Riscul bunurilor se transferă Cumpărătorului profesionist în momentul predării bunurilor către transportator, dacă părțile nu au convenit altfel.

(4) Termenul de plată, dacă se acordă plata la termen, este cel indicat în factură. Neplata la termen atrage dobânda penalizatoare prevăzută de Legea nr. 72/2013 privind măsurile pentru combaterea întârzierii în executarea obligațiilor de plată a unor sume de bani rezultând din contracte încheiate între profesioniști și între aceștia și autorități contractante.

(5) În raporturile cu profesioniștii, răspunderea Vânzătorului pentru prejudiciile indirecte (inclusiv beneficiul nerealizat) este exclusă, iar răspunderea totală pentru o Comandă este limitată la valoarea acesteia, cu excepția prejudiciilor cauzate cu intenție sau din culpă gravă.

(6) Litigiile dintre Vânzător și Cumpărătorii profesioniști se soluționează de instanțele competente de la sediul Vânzătorului.

(7) Cumpărătorul profesionist declară că a citit și acceptă în mod expres clauzele de la alin. (3), (5) și (6) din prezenta secțiune, precum și clauza privind modificarea prezentului document, în sensul art. 1203 din Codul civil. Această acceptare se exprimă prin bifarea unei căsuțe distincte, nepreselectate, înainte de plasarea Comenzii.
{% endif %}
## Legea aplicabilă și modificarea termenilor

Contractul este guvernat de legea română. Dacă sunteți Consumator cu reședința obișnuită în alt stat, această alegere nu vă privează de protecția conferită de dispozițiile imperative ale legii statului dumneavoastră de reședință (art. 6 alin. (2) din Regulamentul (CE) nr. 593/2008 – Roma I).

Putem modifica prezentul document pentru viitor, de exemplu ca urmare a unor modificări legislative sau ale modului de funcționare a Site-ului. Fiecărei Comenzi i se aplică versiunea în vigoare la data plasării acesteia, care vă este transmisă pe e-mail odată cu confirmarea Comenzii. Versiunile anterioare pot fi solicitate la {{ contact.email }}.

Dacă o prevedere a prezentului document este declarată nulă sau inaplicabilă, celelalte prevederi rămân în vigoare.
