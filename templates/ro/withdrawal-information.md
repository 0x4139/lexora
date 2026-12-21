---
slug: withdrawal-information
title: Informații privind dreptul de retragere
inventory_ids: ["067", "069"]
document_type: public
legal_basis: ["OUG 34/2014 art. 6 alin. (1) lit. h)-k) și alin. (4)", "OUG 34/2014 art. 9-11", "OUG 34/2014 art. 11^1 (introdus prin OUG 18/2026, aplicabil de la 19.06.2026)", "OUG 34/2014 art. 12-16", "OUG 34/2014 art. 24", "OUG 34/2014 Anexa, partea A (pct. 3 modificat prin OUG 18/2026)", "Directiva 2011/83/UE art. 11a (introdus prin Directiva (UE) 2023/2673)"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: textul oficial al modelului de instrucțiuni privind retragerea (Anexa, partea A, inclusiv pct. 3 în forma modificată prin OUG 18/2026), art. 9-16 și art. 11^1 (funcția de retragere), în forma consolidată la 27.03.2026
  - url: https://legislatie.just.ro/Public/DetaliiDocumentAfis/308474
    retrieved: 2026-12-21
    used_for: textul OUG 18/2026 și datele de aplicare (art. III-IV - art. II pct. 13 se aplică de la 19.06.2026)
  - url: https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf
    retrieved: 2026-12-21
    used_for: interpretarea ANPC privind exercitarea retragerii, returnarea în 14 zile de la comunicarea deciziei, deschiderea ambalajului, retragerea parțială (pct. 5.2.4-5.2.7)
  - url: https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf
    retrieved: 2026-12-21
    used_for: exemplu de implementare comercială (iunie 2026) a mențiunii privind funcția de retragere online în instrucțiunile de retragere
  - url: https://www.apple.com/legal/internet-services/itunes/ro/rightofwithdrawal-ro.pdf
    retrieved: 2026-12-21
    used_for: exemplu de descriere a fluxului online de retragere și a confirmării de primire
  - url: https://trusted.ro/2026/08/04/cum-pot-implementa-magazinele-online-functia-de-retragere-din-contract-modificare-prin-oug-18-2026/
    retrieved: 2026-12-21
    used_for: bune practici de amplasare a funcției de retragere (subsol, pagina de retur, contul de client, comenzi fără cont)
last_legal_check: 2026-12-21
---
{% set withdrawal_days = returns.period_days | default(14) %}

# Informații privind dreptul de retragere

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

Prezentele informații sunt furnizate de {{ company.legal_name }}, cu sediul în {{ company.address }}, CUI {{ company.cui }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }} (denumită în continuare „Vânzătorul”, „noi”), în conformitate cu Ordonanța de urgență a Guvernului nr. 34/2014 privind drepturile consumatorilor în cadrul contractelor încheiate cu profesioniștii („OUG nr. 34/2014”), pentru contractele încheiate la distanță prin intermediul site-ului {{ site.url }} („Site-ul”).

Dreptul de retragere descris mai jos aparține **consumatorilor**, adică persoanelor fizice care acționează în scopuri din afara activității lor comerciale, industriale, de producție, artizanale sau liberale.{% if business.b2b %} Persoanele juridice și persoanele fizice care cumpără în scopuri profesionale nu beneficiază de dreptul legal de retragere; pentru acestea se aplică prevederile din Termenii și condițiile de vânzare.{% endif %}

## 1. Dreptul de retragere

Aveți dreptul de a vă retrage din prezentul contract, fără a preciza motivele, în termen de {{ withdrawal_days }}{% if withdrawal_days >= 20 %} de{% endif %} zile.

Perioada de retragere expiră după {{ withdrawal_days }}{% if withdrawal_days >= 20 %} de{% endif %} zile începând:
{% if business.sells_goods %}
- în cazul unui contract de vânzare de bunuri: de la ziua la care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a bunurilor.
- în cazul în care ați comandat, printr-o singură comandă, mai multe bunuri care sunt livrate separat: de la ziua la care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a ultimului bun.
- în cazul livrării unui bun constând din mai multe loturi sau piese: de la ziua la care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a ultimului lot sau a ultimei piese.
{% if business.subscriptions %}- în cazul unui contract pentru livrarea periodică de bunuri pe o perioadă de timp determinată: de la ziua la care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a primului bun.
{% endif %}{% endif %}{% if business.sells_digital %}- în cazul unui contract de furnizare de conținut digital care nu este livrat pe un suport material{% if business.saas %} sau al unui contract de prestare de servicii digitale{% endif %}: de la ziua încheierii contractului.
{% endif %}
{% if withdrawal_days > 14 %}
Perioada de {{ withdrawal_days }}{% if withdrawal_days >= 20 %} de{% endif %} zile include perioada legală de 14 zile prevăzută la art. 9 din OUG nr. 34/2014; extinderea acesteia este acordată voluntar de Vânzător și se supune acelorași reguli ca dreptul legal de retragere.
{% endif %}
Termenele se calculează pe zile calendaristice; ziua în care are loc evenimentul de la care începe să curgă termenul nu se ia în calcul, iar dacă ultima zi a termenului este o zi nelucrătoare, termenul se prelungește până la sfârșitul primei zile lucrătoare care urmează (art. 24 din OUG nr. 34/2014).

## 2. Cum vă exercitați dreptul de retragere

Pentru a vă exercita dreptul de retragere trebuie să ne informați cu privire la decizia dumneavoastră de a vă retrage din prezentul contract, utilizând o declarație neechivocă, de exemplu, o scrisoare trimisă prin poștă sau un e-mail, la următoarele date de contact:

- **{{ company.legal_name }}**
- Adresă: {{ contact.address | default(company.address) }}
- Telefon: {{ contact.phone }}
- E-mail: {{ contact.complaints_email | default(contact.email) }}

În acest scop, puteți folosi modelul de formular de retragere disponibil pe Site (documentul „Formular standard de retragere”), care vă este transmis și împreună cu confirmarea comenzii; folosirea lui nu este însă obligatorie.

### 2.1. Funcția de retragere online („Retrageți-vă din contract aici”)

Vă puteți exercita dreptul de retragere și online la {{ returns.withdrawal_url }}. Dacă utilizați această funcție online, vă vom transmite, fără întârzieri nejustificate, o confirmare de primire a retragerii pe un suport durabil (de exemplu, prin e-mail), incluzând conținutul acesteia, precum și data și ora transmiterii acesteia.

Funcția de retragere este etichetată cu mențiunea „Retrageți-vă din contract aici”, este afișată în mod vizibil pe Site și este disponibilă în permanență pe toată durata perioadei de retragere, inclusiv pentru comenzile plasate fără cont de client. Pentru a o utiliza:

1. accesați funcția de retragere la adresa de mai sus{% if signals.accounts %} sau din secțiunea „Comenzile mele” a contului dumneavoastră, unde datele de identificare sunt precompletate{% endif %};
2. furnizați sau confirmați: (a) numele dumneavoastră; (b) datele de identificare a contractului din care doriți să vă retrageți (de exemplu, numărul și data comenzii și, dacă vă retrageți doar parțial, produsele vizate); (c) adresa de e-mail sau alt mijloc electronic la care doriți să primiți confirmarea retragerii;
3. apăsați butonul „Confirmați retragerea”.

Nu vă vom solicita să indicați motivul retragerii; orice câmp privind motivul este opțional și nu condiționează retragerea. Se consideră că v-ați exercitat dreptul de retragere în termen dacă ați trimis declarația de retragere online înainte de expirarea perioadei de retragere (art. 11^1 alin. (8) din OUG nr. 34/2014).

Funcția de retragere online este un mijloc suplimentar: puteți folosi în continuare, la alegere, formularul de retragere sau orice altă declarație neechivocă transmisă prin poștă ori e-mail.

### 2.2. Respectarea termenului

Pentru a respecta termenul-limită de retragere este suficient să trimiteți comunicarea privind exercitarea dreptului de retragere înainte de expirarea perioadei de retragere. Sarcina probei privind exercitarea dreptului de retragere vă revine (art. 11 alin. (4) din OUG nr. 34/2014); de aceea, vă recomandăm să păstrați confirmarea de primire transmisă de noi sau dovada trimiterii comunicării.

## 3. Consecințele retragerii

Dacă vă retrageți, vom rambursa orice sumă pe care am primit-o de la dumneavoastră, inclusiv costurile livrării, cu excepția costurilor suplimentare determinate de faptul că ați ales altă modalitate de livrare decât cel mai ieftin tip de livrare standard oferit de noi, fără întârzieri nejustificate și, în orice caz, nu mai târziu de 14 zile de la data la care suntem informați cu privire la decizia dumneavoastră de a vă retrage din prezentul contract. Vom efectua această rambursare folosind aceeași modalitate de plată ca și cea folosită pentru tranzacția inițială, cu excepția cazului în care v-ați exprimat acordul expres pentru o altă modalitate de rambursare; în orice caz, nu vi se vor percepe comisioane ca urmare a unei astfel de rambursări.
{% if returns.refund_method %}
Precizări privind modalitatea de rambursare: {{ returns.refund_method }}.
{% endif %}
{% if business.sells_goods %}{% if not returns.seller_collects %}
Putem amâna rambursarea până la data la care primim înapoi bunurile sau până la momentul la care ne-ați furnizat dovada că ați trimis înapoi bunurile, fiind valabilă data cea mai apropiată.
{% endif %}
### Returnarea bunurilor
{% if returns.seller_collects %}
Vom recupera bunurile.
{% else %}
Expediați bunurile sau înmânați-le direct nouă, la adresa {{ returns.address }}, fără întârzieri nejustificate și, în orice caz, în decurs de maximum 14 zile de la data la care ne-ați comunicat retragerea. Termenul este respectat dacă bunurile sunt trimise înapoi înainte de expirarea perioadei de 14 zile.
{% endif %}
{% if returns.cost_borne_by == "seller" %}
Vom suporta costul returnării bunurilor.
{% else %}
Va trebui să suportați costul direct al returnării bunurilor.{% if returns.bulky_cost_estimate %} În cazul bunurilor care, prin natura lor, în mod normal nu pot fi returnate prin poștă, costul aproximativ este estimat la maximum {{ returns.bulky_cost_estimate }} lei.{% endif %}
{% endif %}
Sunteți responsabil doar pentru diminuarea valorii bunurilor care rezultă din manipulări, altele decât cele necesare pentru determinarea naturii, calităților și funcționării bunurilor.

Pentru claritate:

- puteți deschide ambalajul și puteți examina bunul în măsura în care ați face acest lucru într-un magazin fizic; simpla deschidere a ambalajului nu reprezintă, în sine, o diminuare a valorii bunului;
- exercitarea dreptului de retragere nu este condiționată de returnarea bunului în ambalajul original, de prezentarea facturii sau de starea „nouă, nefolosită” a acestuia; dacă bunul returnat prezintă o diminuare a valorii rezultată din manipulări excesive, vom putea reține o sumă proporțională cu această diminuare, pe care trebuie să o putem dovedi (art. 14 alin. (3) și (4) din OUG nr. 34/2014);
- vă puteți retrage și doar pentru o parte dintre bunurile cuprinse într-o comandă; în acest caz, rambursarea privește bunurile returnate și, după caz, costurile livrării aferente.
{% endif %}{% if business.sells_digital %}
### Conținut digital{% if business.saas %} și servicii digitale{% endif %}

În cazul retragerii, vă veți abține de la utilizarea conținutului digital{% if business.saas %} sau a serviciului digital{% endif %} și de la punerea acestuia la dispoziția terților (art. 14 alin. (2^1) din OUG nr. 34/2014). Vom putea împiedica orice utilizare ulterioară, în special prin blocarea accesului sau prin dezactivarea contului de utilizator. La cererea dumneavoastră, vă vom pune la dispoziție, fără costuri, într-un termen rezonabil și într-un format utilizat în mod curent și care poate fi citit automat, conținutul (altul decât datele cu caracter personal) pe care l-ați furnizat sau creat la utilizarea conținutului digital{% if business.saas %} ori a serviciului digital{% endif %}, cu excepțiile prevăzute la art. 13 alin. (6) din OUG nr. 34/2014.
{% endif %}
Exercitarea dreptului de retragere pune capăt obligațiilor părților de a executa contractul sau, după caz, de a încheia contractul, dacă ați efectuat o comandă, și atrage încetarea automată, fără costuri pentru dumneavoastră, a oricărui contract auxiliar (art. 12 și 15 din OUG nr. 34/2014).

## 4. Excepții de la dreptul de retragere

Potrivit art. 16 din OUG nr. 34/2014, dreptul de retragere nu se aplică, printre altele, în următoarele situații, în măsura în care acestea privesc produsele oferite pe Site:
{% if business.sells_goods %}
- furnizarea de bunuri confecționate după specificațiile prezentate de consumator sau personalizate în mod clar.
- furnizarea de bunuri care sunt susceptibile a se deteriora sau a expira rapid.
- furnizarea de bunuri sigilate care nu pot fi returnate din motive de protecție a sănătății sau din motive de igienă și care au fost desigilate de consumator.
- furnizarea de bunuri care sunt, după livrare, potrivit naturii acestora, inseparabil amestecate cu alte elemente.
- furnizarea de înregistrări audio sau video sigilate sau de programe informatice sigilate care au fost desigilate după livrare.
- furnizarea de ziare, periodice și reviste, cu excepția contractelor de abonament pentru furnizarea de astfel de publicații.
- furnizarea de bunuri al căror preț depinde de fluctuațiile de pe piața financiară pe care Vânzătorul nu le poate controla și care pot avea loc pe parcursul perioadei de retragere.
{% endif %}{% if business.sells_digital %}- furnizarea de conținut digital care nu este livrat pe un suport material, dacă executarea a început și, în cazul în care contractul dă naștere unei obligații de plată, dacă: (i) v-ați dat acordul prealabil expres pentru începerea executării în cursul perioadei de retragere; (ii) ați confirmat că ați luat cunoștință de faptul că vă veți pierde dreptul de retragere în consecință; și (iii) v-am furnizat confirmarea încheierii contractului pe un suport durabil.
{% endif %}{% if business.saas %}- contractele de servicii, după prestarea integrală a serviciilor, dacă executarea a început cu acordul prealabil expres al consumatorului și după ce acesta a confirmat că a luat cunoștință de faptul că își va pierde dreptul de retragere după executarea integrală a contractului.
{% endif %}
Pentru fiecare produs exceptat de la dreptul de retragere, această împrejurare este indicată pe pagina produsului și în procesul de comandă, înainte de plasarea comenzii.

Excepțiile de mai sus nu afectează drepturile dumneavoastră izvorâte din garanția legală de conformitate.

## 5. Contact

Pentru orice întrebare privind dreptul de retragere ne puteți contacta la {{ contact.complaints_email | default(contact.email) }} sau la telefon {{ contact.phone }}. Pentru reclamații și soluționarea alternativă a litigiilor, consultați secțiunea dedicată din Termenii și condițiile de vânzare.
