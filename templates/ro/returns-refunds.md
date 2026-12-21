---
slug: returns-refunds
title: Politica de retur și rambursare
inventory_ids: ["066", "102"]
document_type: public
legal_basis:
  - "OUG 34/2014 art. 6 alin. (1) lit. h)-k)"
  - "OUG 34/2014 art. 9-16"
  - "OUG 34/2014 art. 11^1 (funcția de retragere, aplicabil de la 19.06.2026, introdus prin OUG 18/2026)"
  - "OUG 34/2014 anexa, părțile A și B"
  - "OUG 34/2014 art. 18 alin. (4)"
  - "OUG 140/2021 art. 11-14"
  - "OUG 141/2021 art. 13-17"
  - "Directiva 2011/83/UE art. 9-16"
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/158913
    retrieved: 2026-12-21
    used_for: textul consolidat al OUG 34/2014 (art. 6, 9-16, 11^1, 18), inclusiv modificările aduse de OUG 18/2026
  - url: https://legislatie.just.ro/Public/DetaliiDocument/308474
    retrieved: 2026-12-21
    used_for: OUG 18/2026 — funcția de retragere online, noul pct. 3 din anexa A, datele de aplicare, sancțiunile
  - url: https://legeaz.net/monitorul-oficial-427-2014/oug-34-2014-drepturile/anexa
    retrieved: 2026-12-21
    used_for: formularea oficială a modelului de instrucțiuni privind retragerea (partea A) și a formularului de retragere (partea B)
  - url: https://www.anpc.ro/uploads/article-attachments/GHID-comert-online-final-06.07.2026[1].pdf
    retrieved: 2026-12-21
    used_for: interpretarea ANPC (ediția 2026) privind rambursarea, costul direct al returului, deschiderea ambalajului, diminuarea valorii
  - url: https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf
    retrieved: 2026-12-21
    used_for: exemplu de magazin activ în România cu instrucțiuni de retragere actualizate pentru funcția online (iunie 2026)
  - url: https://www.emag.ro/help/termeni-si-conditii/
    retrieved: 2026-12-21
    used_for: practica de piață privind modalitățile de rambursare pe tipuri de plată și retururile parțiale
last_legal_check: 2026-12-21
---

# Politica de retur și rambursare

**Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}**

## Cine suntem și la ce se aplică această politică

Site-ul {{ site.name }} ({{ site.url }}), denumit în continuare „Site-ul”, este operat de **{{ company.legal_name }}**, cu sediul social în {{ company.address }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }}, cod unic de înregistrare {{ company.cui }}, denumită în continuare „Vânzătorul” sau „noi”.

Prezenta politică explică în ce condiții puteți renunța la o comandă plasată pe Site, cum returnați produsele și cum vă rambursăm sumele plătite.

În această politică:

- **„Consumatorul”** înseamnă orice persoană fizică ce acționează în scopuri din afara activității sale comerciale, industriale sau de producție, artizanale ori liberale, în sensul art. 2 pct. 1 din Ordonanța de urgență a Guvernului nr. 34/2014 privind drepturile consumatorilor în cadrul contractelor încheiate cu profesioniștii (denumită în continuare „OUG nr. 34/2014”);
- **„Clientul”** înseamnă orice persoană care plasează o comandă pe Site, consumator sau profesionist;
- **„Produsele”** înseamnă bunurile{% if business.sells_digital or business.saas or business.subscriptions %}, conținutul digital și serviciile{% endif %} oferite spre vânzare pe Site.

{% if business.b2c %}Informațiile privind dreptul de retragere și formularul standard de retragere sunt disponibile și în documentele „Informații privind dreptul de retragere” și „Formular standard de retragere”, publicate pe Site.

{% endif %}Returul pentru renunțare (dreptul de retragere) este diferit de garanția legală de conformitate. Dacă un produs este defect, nu corespunde descrierii sau a fost livrat greșit, aveți drepturile descrise în secțiunea „Produse neconforme, deteriorate sau livrate greșit” și în documentul „Garanția legală de conformitate și garanția comercială”, indiferent de expirarea termenului de retragere.

{% if business.b2c %}
## Dreptul de retragere pentru consumatori

### Termenul de retragere

În calitate de Consumator, aveți dreptul de a vă retrage din contractul încheiat la distanță, **fără a preciza motivele, în termen de 14 zile**, potrivit art. 9 din OUG nr. 34/2014.

{% if returns.period_days | default(14) > 14 %}
În plus față de termenul legal, vă acordăm voluntar un termen extins de retur de **{{ returns.period_days }} de zile**, calculat în același mod ca termenul legal. Pe durata termenului extins se aplică aceleași reguli ca pentru retragerea legală (modalitatea de exercitare, returnarea produselor, rambursarea). Termenul extins nu restrânge în niciun fel drepturile dumneavoastră legale.
{% endif %}

Perioada de retragere expiră după 14 zile{% if returns.period_days | default(14) > 14 %} (respectiv după {{ returns.period_days }} de zile, pentru termenul extins){% endif %} începând de la ziua:

{% if business.sells_digital or business.saas or business.subscriptions %}- **încheierii contractului** — în cazul contractelor de prestări de servicii și al contractelor de furnizare de conținut digital care nu este livrat pe un suport material;
{% endif %}- în care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a produselor — în cazul unui contract de vânzare;
- în care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a **ultimului produs** — dacă ați comandat, printr-o singură comandă, mai multe produse livrate separat;
- în care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a **ultimului lot sau a ultimei piese** — dacă produsul este livrat în mai multe loturi sau piese;
- în care intrați dumneavoastră sau o parte terță, alta decât transportatorul, indicată de dumneavoastră, în posesia fizică a **primului produs** — în cazul livrării periodice de produse pe o perioadă determinată.

Termenele se calculează pe zile calendaristice; ziua în care are loc evenimentul de la care începe să curgă termenul nu se ia în calcul. Dacă ultima zi a termenului este o zi nelucrătoare, termenul se prelungește până la sfârșitul următoarei zile lucrătoare (art. 24 din OUG nr. 34/2014).

### Cum vă exercitați dreptul de retragere

Pentru a vă exercita dreptul de retragere trebuie să ne informați, înainte de expirarea termenului, cu privire la decizia dumneavoastră de a vă retrage din contract. Puteți alege oricare dintre următoarele modalități:

1. **Online, prin funcția de retragere** disponibilă la adresa **{{ returns.withdrawal_url }}**, marcată cu mențiunea „retrageți-vă din contract aici”. Funcția este disponibilă permanent pe toată durata perioadei de retragere. Vi se va cere să indicați sau să confirmați numele dumneavoastră, datele de identificare ale comenzii și adresa de e-mail la care doriți să primiți confirmarea, apoi să apăsați butonul „confirmați retragerea”. Dacă utilizați această funcție, vă vom transmite, fără întârzieri nejustificate, o confirmare de primire a retragerii pe un suport durabil (prin e-mail), incluzând conținutul declarației, precum și data și ora transmiterii acesteia.
2. **Prin e-mail**, la adresa {{ contact.complaints_email }}, sau **prin poștă**, la adresa {{ contact.address }}, folosind modelul de formular de retragere din Anexa la prezenta politică. Folosirea modelului nu este obligatorie.
3. **Prin orice altă declarație neechivocă** în care vă exprimați decizia de retragere din contract, transmisă pe oricare dintre canalele de mai sus.

Pentru a respecta termenul-limită de retragere este suficient să trimiteți comunicarea privind exercitarea dreptului de retragere înainte de expirarea perioadei de retragere. Vă recomandăm să păstrați dovada transmiterii (confirmarea de primire, e-mailul trimis sau recipisa poștală), deoarece sarcina probei privind exercitarea dreptului de retragere vă revine (art. 11 alin. (4) din OUG nr. 34/2014).

Simpla returnare a produsului, fără o declarație de retragere, poate întârzia procesarea cererii; vă rugăm să ne transmiteți întotdeauna și declarația de retragere.

Vă puteți retrage și doar pentru o parte dintre produsele dintr-o comandă.

### Returnarea produselor

{% if returns.seller_collects %}
**Vom recupera produsele.** După primirea declarației de retragere, vă contactăm pentru a stabili data și locul ridicării produselor de către noi sau de către curierul desemnat de noi. Vă rugăm să aveți produsele pregătite pentru predare în cel mult 14 zile de la data la care ne-ați comunicat decizia de retragere.
{% else %}
Vă rugăm să ne trimiteți înapoi produsele sau să le predați la adresa **{{ returns.address }}** fără întârzieri nejustificate și, în orice caz, în cel mult **14 zile** de la data la care ne-ați comunicat decizia de retragere. Termenul este respectat dacă trimiteți produsele înapoi înainte de expirarea perioadei de 14 zile.
{% endif %}

{% if returns.cost_borne_by == "seller" %}
**Vom suporta costul returnării produselor.**{% if not returns.seller_collects %} După primirea declarației de retragere, vă comunicăm modalitatea de expediere a coletului fără costuri pentru dumneavoastră (de exemplu, un document de transport preplătit sau predarea într-un punct indicat).{% endif %}
{% else %}
**Va trebui să suportați costul direct al returnării produselor.** {% if returns.seller_collects %}Costul direct reprezintă exclusiv tariful de transport pentru ridicarea produselor și vă este comunicat înainte de ridicare{% else %}Costul direct include exclusiv tariful de transport perceput de curierul sau operatorul poștal ales de dumneavoastră{% endif %}; nu vă vom percepe costuri administrative, de manipulare sau de reaprovizionare.
{% if returns.bulky_cost_estimate %}
Pentru produsele care, prin natura lor, nu pot fi returnate în mod normal prin poștă (de exemplu, produse voluminoase sau grele), costul direct al returnării este estimat la maximum **{{ returns.bulky_cost_estimate }}**.
{% endif %}
{% endif %}

Vă rugăm să ambalați produsele astfel încât acestea să nu se deterioreze pe durata transportului și să includeți, dacă este posibil, accesoriile, manualele și documentele primite. Returnarea în ambalajul original nu este o condiție pentru exercitarea dreptului de retragere.

**Diminuarea valorii produselor.** Sunteți responsabil doar pentru diminuarea valorii produselor care rezultă din manipulări, altele decât cele necesare pentru determinarea naturii, calităților și funcționării produselor (art. 14 alin. (3) din OUG nr. 34/2014). Puteți manipula și inspecta produsul în același mod în care ați face-o într-un magazin fizic: deschiderea ambalajului, în sine, nu reprezintă un motiv de despăgubire. Folia de protecție aplicată pe produs ar trebui îndepărtată numai dacă este strict necesar pentru testare. Dacă produsul returnat prezintă urme de utilizare care depășesc această limită, putem reține din suma de rambursat o sumă proporțională cu diminuarea valorii, pe care o vom justifica în scris; sarcina de a dovedi diminuarea valorii ne revine nouă (art. 14 alin. (4) din OUG nr. 34/2014).

### Rambursarea

Dacă vă retrageți din contract, vă vom rambursa **toate sumele pe care le-am primit de la dumneavoastră**, inclusiv costurile livrării, cu excepția costurilor suplimentare determinate de faptul că ați ales altă modalitate de livrare decât cel mai ieftin tip de livrare standard oferit de noi, **fără întârzieri nejustificate și, în orice caz, nu mai târziu de 14 zile** de la data la care suntem informați cu privire la decizia dumneavoastră de retragere (art. 13 alin. (1) și (3) din OUG nr. 34/2014).

{% if not returns.seller_collects %}
Putem amâna rambursarea până la data la care primim înapoi produsele sau până la momentul la care ne furnizați dovada că ați trimis înapoi produsele, fiind valabilă data cea mai apropiată (art. 13 alin. (4) din OUG nr. 34/2014). Dacă produsele sau dovada ne parvin după expirarea celor 14 zile, efectuăm rambursarea fără întârziere după primirea lor.
{% endif %}

Dacă vă retrageți numai pentru o parte dintre produsele dintr-o comandă, rambursăm prețul produselor returnate și costul livrării standard în măsura în care acesta a fost plătit pentru produsele respective.

Vom efectua rambursarea folosind **aceeași modalitate de plată ca și cea folosită pentru tranzacția inițială**, cu excepția cazului în care v-ați exprimat acordul expres pentru o altă modalitate de rambursare; în orice caz, nu vi se vor percepe comisioane ca urmare a rambursării (art. 13 alin. (2) din OUG nr. 34/2014). În cazul plăților efectuate în numerar la livrare (ramburs), rambursarea se face prin transfer bancar în contul IBAN pe care ni-l comunicați în acest scop. Rambursarea sub formă de voucher sau de credit în cont se face numai dacă o solicitați sau o acceptați în mod expres.

{% if returns.refund_method %}
Informații suplimentare privind rambursarea: {{ returns.refund_method }}.
{% endif %}

{% if business.sells_digital or business.saas or business.subscriptions %}
### Servicii și conținut digital

**Servicii.** Dacă ați solicitat în mod expres ca prestarea serviciilor să înceapă în perioada de retragere, iar apoi vă retrageți, ne datorați o sumă proporțională cu serviciile furnizate până în momentul în care ne-ați comunicat exercitarea dreptului de retragere, în raport cu acoperirea totală a contractului (art. 14 alin. (5) din OUG nr. 34/2014). După prestarea integrală a serviciului nu mai beneficiați de dreptul de retragere dacă executarea a început cu acordul dumneavoastră prealabil expres și după ce ați confirmat că ați luat cunoștință de faptul că vă veți pierde dreptul de retragere după executarea integrală a contractului (art. 16 alin. (1) lit. a) din OUG nr. 34/2014).

**Conținut digital care nu este livrat pe un suport material.** Pierdeți dreptul de retragere din momentul în care începe furnizarea conținutului digital, dacă (i) v-ați dat acordul prealabil expres pentru începerea executării în cursul perioadei de retragere, (ii) ați confirmat că ați luat cunoștință de faptul că vă pierdeți astfel dreptul de retragere și (iii) v-am transmis confirmarea încheierii contractului pe un suport durabil (art. 16 alin. (1) lit. m) din OUG nr. 34/2014). Dacă oricare dintre aceste condiții lipsește, nu datorați nicio sumă pentru conținutul digital furnizat în perioada de retragere (art. 14 alin. (6) lit. b) din OUG nr. 34/2014).

**După retragere.** Vă veți abține de la utilizarea conținutului digital sau a serviciului digital și de la punerea acestuia la dispoziția terților. Putem împiedica orice utilizare ulterioară, inclusiv prin dezactivarea contului de utilizator. La cererea dumneavoastră, vă punem la dispoziție, gratuit, într-un termen rezonabil și într-un format utilizat în mod curent și care poate fi citit automat, conținutul pe care l-ați furnizat sau creat (altul decât datele cu caracter personal), cu excepțiile prevăzute la art. 13 alin. (6) din OUG nr. 34/2014. Datele cu caracter personal sunt tratate conform Politicii de confidențialitate.

{% if business.subscriptions %}
**Abonamente.** Dreptul de retragere se aplică abonamentului inițial, în termen de 14 zile de la încheierea contractului. Încetarea abonamentului după această perioadă se face potrivit termenilor abonamentului.
{% endif %}
{% endif %}

### Excepții de la dreptul de retragere

Potrivit art. 16 din OUG nr. 34/2014, dreptul de retragere nu se aplică, printre altele, în cazul:

- produselor confecționate după specificațiile prezentate de dumneavoastră sau personalizate în mod clar;
- produselor care sunt susceptibile a se deteriora sau a expira rapid;
- produselor sigilate care nu pot fi returnate din motive de protecție a sănătății sau din motive de igienă și care au fost desigilate după livrare;
- produselor care sunt, după livrare, potrivit naturii acestora, inseparabil amestecate cu alte elemente;
- înregistrărilor audio sau video sigilate ori programelor informatice sigilate care au fost desigilate după livrare;
- ziarelor, periodicelor și revistelor, cu excepția contractelor de abonament pentru furnizarea acestora;
- produselor sau serviciilor al căror preț depinde de fluctuațiile de pe piața financiară, pe care nu le putem controla{% if business.sells_digital or business.saas or business.subscriptions %};
- serviciilor prestate integral și conținutului digital furnizat în condițiile descrise în secțiunea „Servicii și conținut digital”{% endif %}.


Dacă un produs face obiectul unei astfel de excepții, acest lucru este menționat pe pagina produsului, înainte de plasarea comenzii.
{% endif %}

## Anularea comenzii înainte de livrare

Puteți solicita anularea unei comenzi care nu a fost încă expediată, la {{ contact.complaints_email }}{% if contact.phone %} sau la {{ contact.phone }}{% endif %}. Dacă anularea este confirmată, rambursăm integral sumele plătite, în aceeași modalitate de plată, în cel mult 14 zile de la confirmare.{% if business.b2c %} Dacă produsul a fost deja expediat, solicitarea de anulare transmisă de un Consumator este tratată ca exercitare a dreptului de retragere, potrivit secțiunii „Dreptul de retragere pentru consumatori”.{% endif %}

Dacă nu putem livra un produs (de exemplu, din cauza indisponibilității în stoc), vă informăm de îndată și vă rambursăm sumele plătite pentru produsul respectiv fără întârzieri nejustificate și în cel mult 7 zile, termen aplicabil potrivit art. 18 alin. (4) din OUG nr. 34/2014 în cazul rezoluțiunii contractului pentru nelivrare.

## Produse neconforme, deteriorate sau livrate greșit

Dacă ați primit un produs defect, deteriorat la transport, diferit de cel comandat sau incomplet, vă rugăm să ne contactați la {{ contact.complaints_email }}, cu numărul comenzii și, dacă este posibil, fotografii ale produsului și ale coletului. Aceste situații nu reprezintă exercitarea dreptului de retragere: ele sunt tratate potrivit garanției legale de conformitate (Ordonanța de urgență a Guvernului nr. 140/2021{% if business.sells_digital or business.saas or business.subscriptions %} și, pentru conținutul și serviciile digitale, Ordonanța de urgență a Guvernului nr. 141/2021{% endif %}), iar costurile de transport pentru aducerea produsului în conformitate sunt suportate de noi.

Pe scurt, în caz de neconformitate puteți solicita repararea sau înlocuirea produsului, fără costuri, în cel mult 15 zile calendaristice de la data la care ne-ați informat; dacă neconformitatea este constatată în cel mult 30 de zile calendaristice de la livrare, beneficiați de înlocuirea produsului (art. 11 alin. (7) din OUG nr. 140/2021). Dacă aducerea în conformitate nu este posibilă sau nu este realizată în termen, puteți obține reducerea proporțională a prețului sau încetarea contractului, cu rambursarea prețului în aceeași modalitate de plată. Detaliile se găsesc în documentul „Garanția legală de conformitate și garanția comercială”.

{% if business.b2b %}
## Clienți persoane juridice și alți profesioniști

Dreptul de retragere prevăzut de OUG nr. 34/2014 și garanția legală de conformitate prevăzută de OUG nr. 140/2021 se aplică exclusiv Consumatorilor. Clienții care cumpără în scopuri legate de activitatea lor comercială, industrială, artizanală sau profesională nu beneficiază de dreptul legal de retragere. Pentru aceștia, returul produselor conforme este posibil numai cu acordul nostru prealabil scris, în condițiile convenite de la caz la caz. Răspunderea pentru vicii și neconformități este reglementată de contractul încheiat cu Clientul și de dispozițiile art. 1707-1718 din Codul civil.
{% endif %}

{% if business.marketplace %}
## Produse vândute de alți vânzători prin Site

Pentru produsele vândute pe Site de alți vânzători (parteneri), contractul se încheie cu vânzătorul respectiv, a cărui identitate este afișată pe pagina produsului. Dreptul de retragere se exercită față de acel vânzător, iar condițiile sale de retur (inclusiv costul returului și adresa de returnare) sunt afișate pe pagina dedicată vânzătorului. Funcția de retragere online de pe Site poate fi utilizată și pentru aceste comenzi.
{% endif %}

## Contact

Pentru orice întrebare legată de retururi și rambursări ne puteți contacta la:

- e-mail: {{ contact.complaints_email }}{% if contact.phone %}
- telefon: {{ contact.phone }}{% endif %}
- adresă de corespondență: {{ contact.address }}

Informații despre modul în care tratăm reclamațiile și despre soluționarea alternativă a litigiilor găsiți în documentul „Informații privind soluționarea reclamațiilor și a litigiilor”.

Prezenta politică nu limitează și nu exclude niciunul dintre drepturile pe care le aveți în calitate de Consumator potrivit legislației aplicabile (art. 25 din OUG nr. 34/2014).

{% if business.b2c %}
---

## Anexă — Model de formular de retragere

*(se completează și se returnează doar dacă doriți să vă retrageți din contract; în locul acestui formular puteți folosi funcția de retragere online de la {{ returns.withdrawal_url }})*

Către **{{ company.legal_name }}**, {{ contact.address }}, e-mail: {{ contact.complaints_email }}{% if contact.phone %}, telefon: {{ contact.phone }}{% endif %}:

- Vă informez/Vă informăm (\*) prin prezenta cu privire la retragerea mea/noastră (\*) din contractul referitor la vânzarea următoarelor produse (\*)/prestarea următoarelor servicii (\*): ……………………………
- Comandate la data (\*)/primite la data (\*): ……………………………
- Numărul comenzii (opțional): ……………………………
- Numele consumatorului (consumatorilor): ……………………………
- Adresa consumatorului (consumatorilor): ……………………………
- Semnătura consumatorului (consumatorilor) (doar în cazul în care acest formular este notificat pe hârtie): ……………………………
- Data: ……………………………

(\*) Se elimină mențiunea inutilă.
{% endif %}
