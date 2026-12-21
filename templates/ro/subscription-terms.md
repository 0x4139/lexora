---
slug: subscription-terms
title: Termenii abonamentului
inventory_ids: ["075", "101", "102"]
document_type: public
legal_basis: ["OUG 34/2014 art. 6 alin. (1) lit. e), h), o), p), art. 8 alin. (2), (7), (8)", "OUG 34/2014 art. 9-11, art. 11^1 (introdus prin OUG 18/2026, aplicabil de la 19.06.2026), art. 13, 14 alin. (2^1) și (5), art. 16 lit. a) și m)", "Directiva 2011/83/UE art. 11a (introdus prin Directiva (UE) 2023/2673)", "OUG 141/2021 art. 13-18", "Legea 193/2000 Anexa lit. a), d), j), p), s)", "Codul civil art. 1203, art. 1277", "Legea 363/2007 privind practicile comerciale incorecte", "OG 38/2015"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocumentAfis/307805
    retrieved: 2026-12-21
    used_for: "textul consolidat al OUG 34/2014 (inclusiv OUG 18/2026) — art. 6 alin. (1) lit. o) (durata, prelungirea automată și condițiile de încetare), art. 8 alin. (2) (butonul „comandă ce implică o obligație de plată”), art. 8 alin. (8), art. 14 alin. (5), art. 16 lit. a) și m), Anexa partea A pct. 3 și 6 și partea B"
  - url: https://legislatie.just.ro/Public/DetaliiDocumentAfis/308474
    retrieved: 2026-12-21
    used_for: "textul art. 11^1 introdus prin OUG 18/2026 — eticheta „retrageți-vă din contract aici”, conținutul declarației online, butonul „confirmați retragerea”, confirmarea pe suport durabil cu data și ora; sancțiunea de la art. 28 alin. (5) lit. z)"
  - url: https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf
    retrieved: 2026-12-21
    used_for: "recomandările ANPC (ediția 2026) privind „capcana abonamentului”, secțiunea distinctă dedicată abonării și anulării pe site și interdicția obstacolelor artificiale la anulare"
  - url: https://infocons.ro/legea-nr-1932000-privind-clauzele-abuzive-din-contractele-incheiate-intre-profesionisti-si-consumatori/
    retrieved: 2026-12-21
    used_for: "Anexa la Legea 193/2000 — lit. a) (modificarea unilaterală a contractelor pe durată nedeterminată cu preaviz și drept de reziliere), lit. d) (prelungirea tacită), lit. p) (creșterea prețului fără dreptul de a anula)"
  - url: https://commission.europa.eu/law/law-topic/consumer-protection-law/review-eu-consumer-law_en
    retrieved: 2026-12-21
    used_for: "stadiul propunerii de Digital Fairness Act (adoptată de Comisie la 11.11.2026; nu este în vigoare) — preluate ca bune practici voluntare: memento înainte de reînnoire, conversia perioadei de probă doar cu acord activ, anulare la fel de simplă ca abonarea"
  - url: https://www.smartbill.ro/termeni-si-conditii
    retrieved: 2026-12-21
    used_for: "exemplu de clauză de prelungire automată lunară și de comunicare a modificării tarifelor într-un SaaS românesc (preavizul „de maximum 15 zile” nu a fost preluat; s-a optat pentru un preaviz minim)"
last_legal_check: 2026-12-21
---

# Termenii abonamentului {{ service.name | default(site.name) }}

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

Acești termeni reglementează planurile plătite pe bază de abonament ale serviciului {{ service.name | default(site.name) }} („Serviciul”), furnizat de {{ company.legal_name }}, CUI {{ company.cui }}, cu sediul în {{ company.address }} („noi”). Ei completează Termenii de utilizare a serviciului{% if links.terms %} ({{ links.terms }}){% endif %}; în caz de neconcordanță privind abonamentele, plata, reînnoirea, anularea și rambursările, prevalează prezentul document. Termenii scriși cu inițială majusculă au înțelesul definit în Termenii de utilizare.

## 1. Planuri și prețuri

1.1. Planurile disponibile, funcționalitățile incluse și prețurile sunt afișate la {{ subscription.pricing_url | default(site.url) }} și în pagina de comandă. La data versiunii de față, oferim următoarele planuri:

| Plan | Preț | Perioada de facturare | Ce include |
|---|---|---|---|
{% for p in subscription.plans %}| {{ p.name }} | {{ p.price }} | {{ p.billing_period }} | {{ p.description }} |
{% endfor %}

1.2. {% if business.b2c %}Prețurile afișate Consumatorilor sunt prețuri finale, care includ {% if company.vat_payer %}TVA și {% endif %}toate taxele aplicabile.{% endif %}{% if business.b2b %}{% if business.b2c %} {% endif %}Pentru Clienții profesioniști, prețurile pot fi afișate fără TVA, cu mențiunea expresă a acestui fapt; TVA se adaugă conform legii.{% endif %} Prețul care vi se aplică este cel afișat la momentul plasării comenzii, sub rezerva modificărilor făcute conform secțiunii 6.

## 2. Comanda

2.1. Înainte de plasarea comenzii, pagina de comandă vă prezintă, într-un mod clar și foarte vizibil: principalele caracteristici ale planului ales, prețul total și perioada de facturare, faptul că abonamentul se reînnoiește automat, modul și condițiile de anulare, precum și, după caz, durata perioadei de probă gratuite și data primei plăți.

2.2. Comanda se plasează prin apăsarea butonului etichetat „Comandă ce implică o obligație de plată” (sau o formulare echivalentă, lipsită de ambiguitate), prin care confirmați că plasarea comenzii implică obligația de a plăti.

2.3. După plasarea comenzii, vă transmitem prin e-mail confirmarea încheierii contractului, pe un suport durabil, cuprinzând planul ales, prețul, perioada de facturare, data reînnoirii, informațiile privind anularea{% if business.b2c %}, informațiile privind dreptul de retragere și locul în care se află funcția de retragere online, precum și, dacă este cazul, confirmarea solicitării și a luării la cunoștință prevăzute la secțiunea 8{% endif %}.

{% if subscription.trial_days %}## 3. Perioada de probă gratuită

3.1. Anumite planuri pot fi testate gratuit timp de {{ subscription.trial_days }} zile. În această perioadă puteți anula oricând, din Cont, fără niciun cost.

3.2. Abonamentul plătit începe la sfârșitul perioadei de probă numai dacă, la înscriere, ați fost informat în mod clar că perioada de probă se transformă în abonament plătit și ați ales în mod expres un plan plătit și o metodă de plată. Cu cel puțin {{ subscription.trial_reminder_days | default(3) }} zile înainte de încheierea perioadei de probă vă trimitem un e-mail de reamintire cu data primei plăți, suma și linkul de anulare.

3.3. Dacă nu ați ales un plan plătit până la sfârșitul perioadei de probă, accesul la funcționalitățile plătite se încheie automat, fără nicio plată.
{% else %}## 3. Perioada de probă

Serviciul nu include în prezent o perioadă de probă gratuită pentru planurile plătite. Dacă vom oferi o astfel de perioadă, condițiile ei vor fi afișate în pagina de comandă și vor respecta regulile de informare și de reamintire prevăzute în prezentul document.
{% endif %}

## 4. Plata și facturarea

4.1. Abonamentul se plătește în avans, la începutul fiecărei perioade de facturare, prin {% for m in payments.methods %}{{ m }}{% if not loop.last %}, {% endif %}{% endfor %}. Dacă plătiți cu cardul sau printr-o altă metodă de plată recurentă, prin plasarea comenzii ne autorizați, pe noi și procesatorul de plăți, să debităm automat metoda de plată salvată cu prețul abonamentului la fiecare reînnoire, până la anulare. Puteți actualiza sau elimina metoda de plată din Cont oricând.

4.2. Datele complete ale cardului sunt prelucrate exclusiv de procesatorul de plăți autorizat; noi nu stocăm aceste date. Nu percepem comisioane suplimentare pentru utilizarea cardului ca mijloc de plată.

4.3. Factura se emite electronic, se pune la dispoziție în Cont și se transmite prin e-mail și, după caz, prin sistemul național RO e-Factura.

4.4. **Plăți eșuate.** Dacă plata nu poate fi efectuată la scadență, vă anunțăm prin e-mail și reîncercăm debitarea în următoarele {{ subscription.payment_grace_days | default(7) }} zile („perioada de grație”), timp în care accesul la Serviciu se menține. Dacă plata nu se realizează nici până la sfârșitul perioadei de grație, accesul la funcționalitățile plătite poate fi suspendat conform Termenilor de utilizare, fără ștergerea Datelor Clientului; accesul se restabilește imediat după plată.{% if business.b2b %} Pentru Clienții profesioniști, sumele neachitate la scadență pot purta penalități de întârziere la nivelul dobânzii legale penalizatoare, conform Ordonanței Guvernului nr. 13/2011.{% endif %}

## 5. Reînnoirea automată

5.1. Abonamentul se reînnoiește automat, la sfârșitul fiecărei perioade de facturare, pentru o perioadă de aceeași durată și la prețul în vigoare, până când îl anulați conform secțiunii 7. Prin reînnoire nu vă asumați o durată minimă mai lungă decât perioada de facturare în curs.

{% if subscription.annual_plans %}5.2. Pentru planurile cu facturare anuală, vă trimitem un e-mail de reamintire cu cel puțin {{ subscription.renewal_reminder_days | default(30) }} de zile înainte de reînnoire, cuprinzând data reînnoirii, suma care va fi debitată și linkul direct de anulare. Dacă nu primiți reamintirea din motive care ne sunt imputabile, puteți solicita anularea reînnoirii și rambursarea integrală a sumei debitate în cel mult 30 de zile de la reînnoire, cu condiția să nu fi folosit Serviciul după reînnoire.
{% else %}5.2. Înainte de fiecare reînnoire, data următoarei plăți și suma sunt afișate permanent în secțiunea de facturare a Contului.
{% endif %}

## 6. Modificarea prețului

6.1. Putem modifica prețul abonamentului pentru un motiv întemeiat, precum creșterea costurilor de furnizare a Serviciului (infrastructură, licențe, personal), inflația, modificări fiscale sau adăugarea de funcționalități semnificative în planul dumneavoastră.

6.2. Vă notificăm noul preț prin e-mail și în Cont cu cel puțin {{ subscription.price_change_notice_days | default(30) }} de zile înainte de intrarea lui în vigoare. Noul preț se aplică numai de la următoarea perioadă de facturare care începe după expirarea preavizului; perioada deja plătită nu se modifică.

6.3. Dacă nu sunteți de acord cu noul preț, puteți anula abonamentul oricând înainte de intrarea lui în vigoare, fără niciun cost, iar abonamentul nu se va reînnoi la noul preț.

6.4. Modificările de TVA sau ale altor taxe impuse prin lege se aplică de la data prevăzută de lege; în cazul Consumatorilor, vă informăm despre acestea și puteți anula abonamentul fără cost dacă nu sunteți de acord cu prețul rezultat.

## 7. Schimbarea planului și anularea abonamentului

7.1. **Trecerea la un plan superior** produce efecte imediat; diferența de preț pentru perioada rămasă din perioada de facturare curentă se calculează proporțional și se facturează la momentul schimbării. **Trecerea la un plan inferior** produce efecte de la următoarea perioadă de facturare.

7.2. **Anularea oricând, la fel de simplu ca abonarea.** Puteți anula abonamentul oricând, direct din Cont, din {{ subscription.cancellation_path }}, în cel mult câțiva pași, fără a fi nevoie să contactați echipa noastră și fără a vi se cere un motiv. Puteți anula și printr-un e-mail transmis la {{ contact.email }} de la adresa asociată Contului.

7.3. Anularea produce efecte la sfârșitul perioadei de facturare în curs, până la care păstrați accesul la funcționalitățile plătite; nu se percep penalități de anulare. Vă confirmăm anularea imediat, prin e-mail.

7.4. După sfârșitul perioadei plătite, Contul trece{% if service.free_plan %} automat pe planul gratuit{% else %} în regim de acces limitat{% endif %}, iar Datele Clientului rămân disponibile pentru export conform Termenilor de utilizare.

{% if business.b2c %}7.5. Anularea abonamentului nu se confundă cu exercitarea dreptului de retragere: în primele 14 zile de la încheierea contractului, Consumatorii se pot retrage din contract conform secțiunii 8, cu efect imediat și cu rambursarea sumelor prevăzute acolo.
{% endif %}

{% if business.b2c %}## 8. Dreptul de retragere al Consumatorilor

8.1. **Termenul.** Dacă sunteți Consumator, aveți dreptul de a vă retrage din contractul de abonament, fără a preciza motivele, în termen de 14 zile. Perioada de retragere expiră după 14 zile de la ziua încheierii contractului.{% if subscription.trial_days %} Dacă abonamentul începe cu o perioadă de probă gratuită, contractul se încheie la data înscrierii pentru perioada de probă, iar trecerea automată la planul plătit, despre care ați fost informat clar la înscriere, nu face să curgă o nouă perioadă de retragere; puteți însă anula gratuit oricând în perioada de probă.{% endif %}

8.2. **Începerea Serviciului în perioada de retragere.** Dacă doriți să folosiți planul plătit imediat, în pagina de comandă vă solicităm să bifați următoarea mențiune, nepreselectată: „Solicit în mod expres începerea furnizării serviciului înainte de expirarea perioadei de retragere de 14 zile și iau la cunoștință că, dacă mă retrag, voi plăti o sumă proporțională cu serviciul furnizat până la data comunicării retragerii, iar după furnizarea integrală a serviciului îmi voi pierde dreptul de retragere.” Bifarea acestei mențiuni nu vă face să pierdeți dreptul de retragere în timpul furnizării continue a Serviciului.

8.3. **Cum vă retrageți.** Pentru a vă exercita dreptul de retragere, trebuie să ne informați cu privire la decizia dumneavoastră printr-o declarație neechivocă. Puteți folosi oricare dintre următoarele căi:

- (a) **funcția de retragere online**, disponibilă pe toată durata perioadei de retragere la {{ returns.withdrawal_url }}{% if signals.accounts %} și în secțiunea de facturare a Contului{% endif %}, prin butonul etichetat **„retrageți-vă din contract aici”**. Declarația online de retragere vă permite să furnizați sau să confirmați cu ușurință numele dumneavoastră, datele de identificare ale contractului (de exemplu, numărul comenzii sau adresa de e-mail a Contului) și adresa de e-mail la care doriți să primiți confirmarea. Declarația se transmite prin butonul **„confirmați retragerea”**. Imediat după transmitere, vă trimitem pe e-mail o confirmare de primire, care cuprinde conținutul declarației, precum și data și ora transmiterii acesteia;
- (b) **modelul de formular de retragere** de mai jos sau orice altă declarație neechivocă, transmise prin e-mail la {{ contact.email }} sau prin poștă la {{ contact.address | default(company.address) }}; folosirea modelului nu este obligatorie.

Pentru respectarea termenului este suficient să transmiteți declarația de retragere înainte de expirarea perioadei de retragere.

8.4. **Consecințele retragerii.** Vă rambursăm toate sumele primite de la dumneavoastră în baza contractului, fără întârzieri nejustificate și în cel mult 14 zile de la data la care am fost informați despre decizia de retragere, prin aceeași modalitate de plată folosită la tranzacția inițială, cu excepția cazului în care ați convenit expres altă modalitate; nu vi se percep comisioane ca urmare a rambursării. Dacă ați solicitat începerea furnizării Serviciului în perioada de retragere, conform pct. 8.2, ne datorați o sumă proporțională cu serviciile furnizate până în momentul în care ne-ați comunicat retragerea, în raport cu acoperirea totală a contractului, calculată pe baza prețului convenit; această sumă se reține din rambursare. Dacă nu ați formulat solicitarea de la pct. 8.2, nu datorați nicio sumă pentru perioada de dinainte de retragere. După retragere, accesul la funcționalitățile plătite încetează.

{% if business.sells_digital %}8.5. **Conținut digital furnizat separat.** Pentru conținutul digital care nu este livrat pe un suport material și care se cumpără separat de abonament (de exemplu, {{ service.digital_content_examples | default("pachete de credite, șabloane sau rapoarte descărcabile") }}), vă pierdeți dreptul de retragere odată ce furnizarea a început, numai dacă: (i) v-ați dat acordul prealabil expres pentru începerea furnizării în perioada de retragere; (ii) ați confirmat că ați luat cunoștință că vă pierdeți astfel dreptul de retragere; și (iii) v-am transmis confirmarea contractului pe un suport durabil, conform art. 16 lit. m) din Ordonanța de urgență a Guvernului nr. 34/2014. În pagina de comandă, mențiunea nepreselectată este: „Sunt de acord cu furnizarea imediată a conținutului digital și iau la cunoștință că, odată cu începerea furnizării, îmi pierd dreptul de retragere.” Fără acest acord și această confirmare, dreptul de retragere se menține, iar conținutul furnizat în perioada de retragere nu vi se facturează.
{% endif %}

**Model de formular de retragere** (se completează și se trimite doar dacă doriți să vă retrageți din contract)

> Către {{ company.legal_name }}, {{ contact.address | default(company.address) }}, {{ contact.email }}:
>
> Vă informez/Vă informăm (*) prin prezenta cu privire la retragerea mea/noastră (*) din contractul referitor la prestarea următoarelor servicii (*): abonamentul la {{ service.name | default(site.name) }}, planul …
>
> Comandat la data (*): …
>
> Numele consumatorului (consumatorilor): …
>
> Adresa consumatorului (consumatorilor): …
>
> Semnătura consumatorului (consumatorilor) (doar în cazul în care acest formular este notificat pe hârtie): …
>
> Data: …
>
> (*) Se elimină mențiunea inutilă.
{% endif %}

## {% if business.b2c %}9{% else %}8{% endif %}. Rambursări

Rambursăm sumele plătite în următoarele situații:

{% if business.b2c %}- la exercitarea dreptului de retragere de către Consumatori, conform secțiunii 8;
- în caz de neconformitate a Serviciului, prin reducerea proporțională a prețului sau la încetarea contractului, conform Ordonanței de urgență a Guvernului nr. 141/2021 și Termenilor de utilizare;
- la încetarea contractului de către Consumator ca urmare a unei modificări a Serviciului cu impact negativ, conform art. 18 din aceeași ordonanță;
{% endif %}- la denunțarea contractului de către noi sau la încetarea Serviciului, pentru partea plătită în avans și neconsumată;
- la încetarea contractului de către dumneavoastră ca urmare a unei modificări a Termenilor sau a prețului cu care nu sunteți de acord, pentru partea plătită în avans și neconsumată;
- în cazul unei debitări efectuate din eroarea noastră sau după anularea abonamentului.

{% if subscription.prorated_refunds %}În plus, la anularea unui plan cu facturare anuală, vă rambursăm, la cerere, partea proporțională corespunzătoare lunilor întregi neîncepute rămase din perioada plătită.{% else %}În afara situațiilor de mai sus, anularea produce efecte la sfârșitul perioadei de facturare în curs, iar perioada deja plătită nu se rambursează proporțional, deoarece păstrați accesul până la sfârșitul acesteia.{% endif %} Rambursările se efectuează în cel mult 14 zile de la data la care devin datorate, prin aceeași modalitate de plată folosită inițial, fără comisioane pentru dumneavoastră.

## {% if business.b2c %}10{% else %}9{% endif %}. Reclamații

Întrebările și reclamațiile privind abonamentul, facturarea sau rambursările se transmit la {{ contact.complaints_email | default(contact.email) }}. Vă răspundem în cel mult 30 de zile. Căile de soluționare a litigiilor, inclusiv sesizarea ANPC și soluționarea alternativă a litigiilor, sunt descrise în Termenii de utilizare.
