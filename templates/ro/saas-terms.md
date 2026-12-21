---
slug: saas-terms
title: Termeni de utilizare a serviciului
inventory_ids: ["091", "093", "099", "100", "104", "105", "106", "107", "108"]
document_type: public
legal_basis: ["Codul civil art. 1166-1323 (contractul), art. 1202-1203 (clauze standard și clauze neuzuale), art. 1270, art. 1277, art. 1351, art. 1355, art. 1533", "Legea 365/2002 privind comerțul electronic art. 5-9", "OUG 34/2014 art. 6, 8, 9, 11^1, 14 alin. (5), 16 lit. a) și m)", "OUG 141/2021 art. 3, 5-18, 24", "Legea 193/2000 privind clauzele abuzive, art. 4 și Anexa", "Regulamentul (UE) 2023/2854 (Data Act) art. 23-26, 29, 31", "Regulamentul (UE) 2016/679 (GDPR) art. 13, 20, 28", "Regulamentul (UE) 2022/2065 (DSA) art. 14, 16, 17", "Regulamentul (CE) 593/2008 (Roma I) art. 6", "Regulamentul (UE) 1215/2012 art. 17-19", "Codul de procedură civilă art. 113 alin. (1) pct. 8, art. 121", "OG 38/2015 privind soluționarea alternativă a litigiilor"]
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/250054
    retrieved: 2026-12-21
    used_for: "textul OUG 141/2021 — conformitatea serviciului digital (art. 5-8), răspunderea pe durata furnizării continue (art. 10 alin. (3)), sarcina probei (art. 11), măsuri corective și termenul de 15 zile (art. 13), încetarea și recuperarea conținutului în 15 zile (art. 14-17), modificarea serviciului digital (art. 18), caracterul imperativ (art. 24)"
  - url: https://legislatie.just.ro/Public/DetaliiDocument/175630
    retrieved: 2026-12-21
    used_for: "textul art. 1202-1203 (clauze neuzuale ce necesită acceptare expresă în scris), art. 1277 (denunțarea contractului pe durată nedeterminată), art. 1351 (forța majoră), art. 1355 (limitele clauzelor de nerăspundere) din Codul civil"
  - url: https://infocons.ro/legea-nr-1932000-privind-clauzele-abuzive-din-contractele-incheiate-intre-profesionisti-si-consumatori/
    retrieved: 2026-12-21
    used_for: "lista clauzelor abuzive din Anexa la Legea 193/2000 (lit. a, d, e, h, j, n, p, s, t) folosită pentru calibrarea clauzelor B2C de modificare, suspendare, încetare și răspundere"
  - url: http://publications.europa.eu/resource/celex/32023R2854
    retrieved: 2026-12-21
    used_for: "textul oficial în limba română al art. 25 (clauze contractuale obligatorii privind trecerea la alt furnizor), art. 29 (eliminarea taxelor de trecere de la 12.01.2027) și art. 31 (excepții) din Regulamentul (UE) 2023/2854"
  - url: https://legislatie.just.ro/Public/DetaliiDocumentAfis/307805
    retrieved: 2026-12-21
    used_for: "forma consolidată a OUG 34/2014 (inclusiv modificările prin OUG 18/2026) — art. 8 alin. (8), art. 14 alin. (5), art. 16 lit. a) și m), art. 11^1"
  - url: http://publications.europa.eu/resource/celex/32022R2065
    retrieved: 2026-12-21
    used_for: "art. 14 și 17 DSA — informații obligatorii în condițiile generale privind restricțiile de utilizare și expunerea de motive la suspendare"
  - url: https://www.smartbill.ro/termeni-si-conditii
    retrieved: 2026-12-21
    used_for: "structura unui contract SaaS românesc (B2B) — disponibilitate exprimată procentual, export în format tabelar, prelungire automată, legea aplicabilă; preluate ca model de structură, nu ca formulare (clauza de exonerare totală de răspundere nu a fost preluată, fiind contrară art. 1355 Cod civil)"
  - url: https://www.siemens.com/ro-ro/products/building-x/terms/
    retrieved: 2026-12-21
    used_for: "exemplu de implementare în limba română a dreptului de a schimba furnizorul conform Data Act"
last_legal_check: 2026-12-21
---

# Termeni de utilizare a serviciului {{ service.name | default(site.name) }}

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

Vă rugăm să citiți cu atenție acești termeni înainte de a crea un cont sau de a utiliza serviciul. Prin crearea contului{% if business.subscriptions %} sau prin plasarea unei comenzi de abonament{% endif %} încheiați cu noi un contract la distanță, prin mijloace electronice, în condițiile descrise mai jos.

## 1. Cine suntem

Serviciul {{ service.name | default(site.name) }} este furnizat de **{{ company.legal_name }}**, persoană juridică română cu sediul social în {{ company.address }}, înregistrată la Oficiul Registrului Comerțului sub nr. {{ company.reg_com }}{% if company.euid %}, EUID {{ company.euid }}{% endif %}, cod unic de înregistrare {{ company.cui }}{% if company.vat_payer %} (plătitoare de TVA){% endif %}{% if company.share_capital %}, capital social {{ company.share_capital }}{% endif %} (denumită în continuare „Prestatorul” sau „noi”).

Ne puteți contacta:

- prin e-mail: {{ contact.email }};
{% if contact.phone %}- telefonic: {{ contact.phone }};
{% endif %}- prin poștă: {{ contact.address | default(company.address) }}.

## 2. Definiții

În acești termeni, expresiile de mai jos au următoarele înțelesuri:

- **„Termenii”** — prezentul document, împreună cu documentele la care acesta face trimitere în mod expres: {% if business.subscriptions %}Termenii abonamentului, {% endif %}Politica de utilizare acceptabilă și Politica de confidențialitate;
- **„Serviciul”** — aplicația software furnizată de noi la distanță, ca serviciu („software as a service”), accesibilă la {{ site.url }}{% if service.description %}, care permite {{ service.description }}{% endif %}, inclusiv actualizările, documentația și asistența aferente;
- **„Clientul”** sau **„dumneavoastră”** — persoana fizică sau juridică ce creează un Cont și acceptă Termenii;
{% if business.b2c %}- **„Consumator”** — Clientul persoană fizică ce acționează în scopuri din afara activității sale comerciale, industriale, de producție, artizanale sau liberale;

{% endif %}{% if business.b2b %}- **„Client profesionist”** — Clientul care acționează în scopuri legate de activitatea sa comercială, industrială, de producție, artizanală sau liberală, inclusiv orice persoană juridică;
- **„Utilizator autorizat”** — persoana fizică (de exemplu, un angajat sau un colaborator al Clientului profesionist) căreia Clientul îi permite accesul la Serviciu prin Contul său;
{% endif %}- **„Contul”** — spațiul personalizat din Serviciu, protejat prin date de autentificare, prin care Clientul accesează Serviciul;
- **„Datele Clientului”** — orice date, conținut, fișiere sau informații încărcate, introduse, create sau generate de Client{% if business.b2b %} ori de Utilizatorii autorizați{% endif %} prin utilizarea Serviciului, inclusiv datele exportabile în sensul Regulamentului (UE) 2023/2854;
- **„Zi lucrătoare”** — orice zi, cu excepția sâmbetei, a duminicii și a sărbătorilor legale din România.

## 3. Încheierea contractului

3.1. Contractul dintre dumneavoastră și noi se încheie în momentul în care, după parcurgerea pașilor de înregistrare, bifați căsuța prin care confirmați că ați citit și acceptați Termenii și apăsați butonul de creare a Contului{% if business.subscriptions %} sau, pentru planurile plătite, butonul de plasare a comenzii{% endif %}. Vă transmitem confirmarea încheierii contractului pe un suport durabil (e-mail), împreună cu Termenii, pe care îi puteți stoca și reproduce.

3.2. Contractul se încheie în limba română. Înainte de confirmare, puteți identifica și corecta erorile de introducere a datelor folosind funcțiile de editare din formularul de înregistrare. Păstrăm versiunea Termenilor pe care ați acceptat-o și data acceptării și vi le punem la dispoziție la cerere.

{% if business.b2b %}**Clienți profesioniști.** Dacă acceptați Termenii în numele unei persoane juridice sau al unei alte entități, declarați că aveți împuternicirea de a o angaja contractual; în acest caz, „dumneavoastră” desemnează entitatea respectivă. Clauzele enumerate în Anexa „Clauze acceptate în mod expres” produc efecte față de Clienții profesioniști numai dacă sunt acceptate expres, în scris, conform art. 1203 din Codul civil, printr-o bifă distinctă, nepreselectată, aflată în dreptul listei acestor clauze, ori prin semnarea Termenilor sau a unui contract-cadru.
{% endif %}

## 4. Contul

4.1. Pentru a utiliza Serviciul trebuie să creați un Cont, furnizând informații reale, complete și actualizate.{% if business.b2c %} Dacă sunteți persoană fizică, trebuie să aveți cel puțin {{ service.min_age | default(18) }} ani.{% endif %}

4.2. Sunteți responsabil pentru păstrarea confidențialității datelor de autentificare și pentru activitatea desfășurată prin Contul dumneavoastră. Vă recomandăm să activați autentificarea în doi factori, dacă Serviciul o oferă. Vă rugăm să ne anunțați fără întârziere la {{ contact.email }} dacă observați o utilizare neautorizată a Contului sau o breșă de securitate.

{% if business.b2b %}**Clienți profesioniști.** Clientul profesionist răspunde pentru respectarea Termenilor de către Utilizatorii autorizați și pentru administrarea drepturilor de acces ale acestora.
{% endif %}

## 5. Dreptul de utilizare a Serviciului

5.1. Pe durata contractului și cu condiția respectării Termenilor, vă acordăm un drept neexclusiv, netransmisibil, fără drept de sublicențiere și limitat la durata contractului, de a accesa și utiliza Serviciul{% if business.b2b and business.b2c %} în scopuri personale sau, pentru Clienții profesioniști, pentru nevoile interne ale activității lor, prin numărul de Utilizatori autorizați corespunzător planului ales{% elif business.b2b %} pentru nevoile interne ale activității dumneavoastră, prin numărul de Utilizatori autorizați corespunzător planului ales{% else %} în scopuri personale{% endif %}.

5.2. Nu aveți dreptul: (a) să copiați, să modificați, să decompilați sau să încercați să extrageți codul sursă al Serviciului, cu excepția cazurilor în care legea permite expres aceste acțiuni, inclusiv în condițiile Legii nr. 8/1996 privind dreptul de autor și drepturile conexe; (b) să revindeți, să închiriați sau să puneți Serviciul la dispoziția terților în afara celor permise de Termeni; (c) să utilizați Serviciul pentru a dezvolta un produs concurent; (d) să ocoliți măsurile tehnice de protecție sau limitele de utilizare; (e) să utilizați Serviciul cu încălcarea Politicii de utilizare acceptabilă{% if links.acceptable_use %} ({{ links.acceptable_use }}){% endif %}.

5.3. Serviciul, inclusiv software-ul, interfața, mărcile, documentația și îmbunătățirile acestora, rămân proprietatea noastră sau a licențiatorilor noștri. Termenii nu vă transferă niciun drept de proprietate intelectuală, cu excepția dreptului de utilizare prevăzut la pct. 5.1. Dacă ne transmiteți sugestii sau feedback privind Serviciul, le putem folosi liber, fără obligații față de dumneavoastră, fără a vă menționa și fără a folosi în acest scop Datele Clientului.

## 6. Datele Clientului

6.1. **Datele Clientului vă aparțin.** Păstrați toate drepturile asupra Datelor Clientului. Ne acordați doar dreptul neexclusiv, gratuit și limitat la durata contractului și a perioadei de extragere prevăzute la pct. 7.4 de a găzdui, stoca, copia, prelucra și afișa Datele Clientului în măsura strict necesară pentru furnizarea, securizarea și menținerea tehnică a Serviciului, pentru asistență și pentru respectarea obligațiilor legale.

6.2. Nu vindem Datele Clientului și nu le folosim în scopuri de marketing proprii. Putem folosi date statistice agregate și anonimizate privind utilizarea Serviciului, care nu vă identifică și nu identifică nicio persoană fizică.{% if business.ai_features %} Modul în care funcționalitățile bazate pe inteligență artificială folosesc Datele Clientului este descris în Nota de transparență privind utilizarea inteligenței artificiale{% if links.ai_transparency %} ({{ links.ai_transparency }}){% endif %}.{% endif %}

6.3. Sunteți responsabil pentru legalitatea Datelor Clientului și pentru existența drepturilor și a temeiurilor necesare încărcării lor în Serviciu.

6.4. Prelucrarea datelor dumneavoastră cu caracter personal în calitate de utilizator al Serviciului este descrisă în Politica de confidențialitate{% if links.privacy_policy %} ({{ links.privacy_policy }}){% endif %}, unde găsiți și lista persoanelor împuternicite care ne sprijină în furnizarea Serviciului. Serviciul este găzduit în {{ service.hosting_location | default("Spațiul Economic European") }}.

6.5. Aplicăm măsuri tehnice și organizatorice adecvate pentru protejarea Datelor Clientului, inclusiv criptarea datelor în tranzit, controlul accesului și copii de siguranță periodice. Copiile de siguranță asigură continuitatea Serviciului și nu înlocuiesc exporturile pe care vă recomandăm să le efectuați periodic.

{% if business.b2b %}**Clienți profesioniști — date cu caracter personal.** În măsura în care Datele Clientului profesionist conțin date cu caracter personal pe care le prelucrăm în numele său, acționăm în calitate de persoană împuternicită, iar prelucrarea este guvernată de Acordul de prelucrare a datelor încheiat conform art. 28 din Regulamentul (UE) 2016/679 (GDPR){% if links.dpa %}, disponibil la {{ links.dpa }}{% endif %}, care face parte integrantă din Termeni.
{% endif %}

## 7. Exportul datelor și trecerea la alt furnizor

7.1. **Export oricând.** Pe toată durata contractului puteți exporta gratuit Datele Clientului din Cont, în formatele {{ service.export_formats | default("CSV și JSON") }}, care sunt structurate, utilizate în mod curent și pot fi citite automat.

7.2. **Categoriile de date exportabile.** Pot fi exportate: {{ service.exportable_data }}.{% if service.export_exclusions %} Nu sunt incluse în export, deoarece sunt specifice funcționării interne a Serviciului și exportul lor ar expune secrete comerciale ale Prestatorului, următoarele categorii de date: {{ service.export_exclusions }}.{% endif %}

7.3. **Trecerea la alt furnizor.** Conform art. 23-26 din Regulamentul (UE) 2023/2854 privind datele („Data Act”), aveți dreptul să treceți la un serviciu oferit de un alt furnizor sau la o infrastructură proprie ori să solicitați ștergerea datelor, în următoarele condiții:

- (a) **preavizul**: inițiați procesul printr-o cerere transmisă la {{ contact.email }} sau din setările Contului; perioada de preaviz este de cel mult două luni de la cerere;
- (b) **perioada de tranziție**: după expirarea preavizului, finalizăm transferul fără întârzieri nejustificate și, în orice caz, în cel mult 30 de zile calendaristice; în această perioadă contractul rămâne în vigoare, continuăm să furnizăm Serviciul, vă oferim asistență adecvată dumneavoastră și terților autorizați de dumneavoastră, vă informăm despre riscurile cunoscute privind continuitatea și menținem un nivel ridicat de securitate a datelor pe durata transferului. Dacă, din motive tehnice, termenul de 30 de zile nu poate fi respectat, vă informăm în cel mult 14 zile lucrătoare de la cerere, cu justificarea corespunzătoare, și indicăm o perioadă alternativă de cel mult șapte luni, în care continuitatea Serviciului este asigurată; aveți dreptul să prelungiți o singură dată perioada de tranziție;
- (c) **strategia de ieșire**: vă punem la dispoziție informațiile relevante pentru strategia de ieșire, inclusiv metodele și formatele de export disponibile și restricțiile tehnice cunoscute;
- (d) **încetarea**: contractul se consideră încetat la finalizarea cu succes a trecerii la alt furnizor sau, dacă ați optat pentru ștergerea datelor, la sfârșitul perioadei de preaviz, iar noi vă confirmăm încetarea;
- (e) **taxele**: nu percepem taxe pentru trecerea la alt furnizor sau pentru exportul datelor.

7.4. **Perioada de extragere după încetare.** După încetarea contractului, din orice motiv, Datele Clientului rămân disponibile pentru export cel puțin {{ service.data_extraction_days | default(30) }} de zile calendaristice. La expirarea acestei perioade ștergem definitiv Datele Clientului, inclusiv din copiile de siguranță, în cel mult {{ service.data_deletion_days | default(30) }} de zile, cu excepția datelor pe care legea ne obligă să le păstrăm (de exemplu, documentele financiar-contabile), și vă confirmăm ștergerea la cerere.

{% if business.b2c %}**Consumatori.** La încetarea contractului vă punem la dispoziție, la cerere, gratuit și fără impedimente, conținutul care nu reprezintă date cu caracter personal furnizat sau creat de dumneavoastră în Serviciu, într-un termen de cel mult 15 zile calendaristice de la cerere, într-un format utilizat în mod curent și care poate fi citit automat (art. 15 alin. (5)-(6) din Ordonanța de urgență a Guvernului nr. 141/2021). Datele cu caracter personal le puteți obține exercitând dreptul la portabilitate prevăzut la art. 20 GDPR.
{% endif %}

## 8. Disponibilitatea Serviciului și asistența

8.1. Depunem eforturi rezonabile pentru ca Serviciul să fie disponibil permanent, cu o țintă de disponibilitate lunară de {{ service.availability_target | default("99,5%") }}, calculată fără perioadele de mentenanță planificată și fără întreruperile cauzate de evenimentele prevăzute la pct. 8.3.{% if service.status_page_url %} Starea curentă a Serviciului și incidentele sunt publicate la {{ service.status_page_url }}.{% endif %}

8.2. Mentenanța planificată se efectuează, de regulă, {{ service.maintenance_window | default("în intervale cu trafic redus") }}, iar lucrările care pot afecta disponibilitatea mai mult de o oră vă sunt anunțate cu cel puțin 48 de ore înainte. Mentenanța urgentă, necesară pentru remedierea unor vulnerabilități sau incidente de securitate, poate fi efectuată fără preaviz.

8.3. Indisponibilitatea Serviciului nu ne este imputabilă atunci când este cauzată de: (a) forța majoră sau cazul fortuit; (b) defecțiuni ale rețelelor publice de comunicații sau ale echipamentelor aflate sub controlul dumneavoastră; (c) utilizarea Serviciului cu încălcarea Termenilor; (d) o suspendare realizată conform secțiunii 10.

8.4. Asistența este oferită prin {{ service.support_channels | default("e-mail") }}{% if service.support_hours %}, în intervalul {{ service.support_hours }}{% endif %}.

{% if business.b2b %}**Clienți profesioniști — credit de disponibilitate.** Dacă disponibilitatea lunară scade sub ținta de la pct. 8.1 din motive imputabile nouă, Clientul profesionist cu plan plătit are dreptul, la cererea formulată în 30 de zile de la sfârșitul lunii respective, la un credit proporțional cu durata indisponibilității, aplicat la următoarea factură. Creditul nu limitează drepturile Clientului în caz de intenție sau culpă gravă.
{% endif %}

## 9. Actualizări și modificări ale Serviciului

9.1. Actualizăm periodic Serviciul pentru a-l menține în conformitate, pentru a remedia erori și vulnerabilități de securitate și pentru a adăuga sau îmbunătăți funcționalități. Actualizările de securitate și cele necesare menținerii conformității se aplică automat și gratuit.

9.2. Putem modifica Serviciul dincolo de ceea ce este necesar pentru menținerea conformității numai pentru un motiv întemeiat, precum: adaptarea la modificări legislative sau la cerințe ale autorităților, adaptarea la evoluția tehnologică ori la schimbări ale furnizorilor noștri de infrastructură, îmbunătățirea securității sau înlocuirea unei funcționalități cu una echivalentă ori superioară.

{% if business.b2c %}**Consumatori.** O astfel de modificare se realizează fără costuri suplimentare și vă este comunicată în mod clar și ușor de înțeles. Dacă modificarea are un impact negativ, care nu este minor, asupra accesului la Serviciu sau asupra utilizării acestuia, vă informăm cu cel puțin 30 de zile înainte, pe un suport durabil, despre caracteristicile și data modificării și despre dreptul de a înceta contractul gratuit, în termen de 30 de zile de la primirea informării sau de la data modificării, oricare dintre acestea intervine mai târziu. Acest drept nu există dacă vă permitem să păstrați, fără costuri suplimentare, Serviciul fără modificarea respectivă, iar Serviciul rămâne conform (art. 18 din Ordonanța de urgență a Guvernului nr. 141/2021).

{% endif %}{% if business.b2b %}**Clienți profesioniști.** Eliminarea sau reducerea semnificativă a unei funcționalități esențiale a planului contractat vă este notificată cu cel puțin 30 de zile înainte; până la data intrării în vigoare a modificării puteți înceta contractul fără penalități, cu rambursarea sumelor plătite în avans pentru perioada neconsumată.

{% endif %}{% if service.beta_features %}**Funcționalități beta.** Putem pune la dispoziție, opțional, funcționalități marcate „beta”, „previzualizare” sau „experimental”, în scop de testare și evaluare. Acestea pot fi incomplete, pot conține erori, pot fi modificate sau retrase oricând și nu sunt incluse în ținta de disponibilitate de la pct. 8.1. Utilizarea lor este voluntară și vă recomandăm să nu le folosiți pentru date critice. Obligațiile privind trecerea la alt furnizor nu se aplică versiunilor care nu sunt destinate producției, puse la dispoziție pentru testare și evaluare pe o perioadă limitată (art. 31 alin. (2) din Regulamentul (UE) 2023/2854); exportul Datelor Clientului rămâne disponibil în măsura în care funcționalitatea o permite.{% if business.b2c %} Această mențiune nu limitează drepturile Consumatorilor privind conformitatea Serviciului plătit, prevăzute la secțiunea 12.{% endif %}
{% endif %}

## 10. Suspendarea accesului

10.1. Putem suspenda, total sau parțial, accesul la Serviciu sau la Cont numai în următoarele situații și în mod proporțional cu gravitatea acestora: (a) utilizarea Serviciului cu încălcarea Politicii de utilizare acceptabilă sau a legii, inclusiv pentru stocarea ori difuzarea de conținut ilegal; (b) existența unui risc iminent pentru securitatea, integritatea sau disponibilitatea Serviciului ori a datelor altor clienți, de exemplu un cont compromis sau un atac care pornește din Cont; (c) o solicitare sau o decizie a unei autorități ori a unei instanțe competente{% if business.subscriptions %}; (d) neplata sumelor scadente, după expirarea perioadei de grație prevăzute în Termenii abonamentului{% endif %}.

10.2. Cu excepția cazurilor în care urgența sau legea nu permit acest lucru, vă notificăm prin e-mail înainte de suspendare, indicând motivul și, dacă este posibil, un termen rezonabil de remediere. Atunci când suspendarea este motivată de conținutul furnizat de dumneavoastră, vă transmitem o expunere de motive clară și specifică, ce cuprinde faptele avute în vedere, temeiul legal sau contractual și căile de contestare disponibile (art. 17 din Regulamentul (UE) 2022/2065 privind serviciile digitale).

10.3. Suspendarea durează cât timp persistă motivul care a determinat-o, iar accesul se restabilește fără întârziere după remedierea situației. Pe durata suspendării, Datele Clientului nu sunt șterse{% if business.subscriptions %}, iar perioada de suspendare cauzată de motive care nu vă sunt imputabile nu se facturează{% endif %}.

10.4. Puteți contesta decizia de suspendare la {{ contact.complaints_email | default(contact.email) }}. Analizăm contestația cu diligență și obiectivitate și vă comunicăm răspunsul motivat în cel mult 30 de zile.

## 11. Durata și încetarea contractului

11.1. Contractul se încheie pe durată nedeterminată{% if business.subscriptions %}; planurile plătite se facturează pe perioadele descrise în Termenii abonamentului{% endif %}.

11.2. **Încetarea de către dumneavoastră.** Puteți înceta contractul oricând, prin închiderea Contului din setări sau printr-o cerere transmisă la {{ contact.email }}.{% if business.subscriptions %} Anularea abonamentului și efectele financiare ale încetării sunt reglementate în Termenii abonamentului{% if links.subscription_terms %} ({{ links.subscription_terms }}){% endif %}.{% endif %}

11.3. **Denunțarea de către noi.** Putem denunța contractul cu un preaviz de cel puțin {% if business.b2b %}30 de zile (60 de zile pentru Clienții profesioniști cu plan plătit){% else %}30 de zile{% endif %}, comunicat prin e-mail, de exemplu în cazul încetării furnizării Serviciului. În acest caz vă rambursăm sumele plătite în avans pentru perioada neconsumată.

11.4. **Rezilierea pentru neexecutare.** Putem rezilia contractul prin notificare scrisă dacă încălcați în mod grav sau repetat Termenii și nu remediați încălcarea în termenul indicat în notificare, care nu poate fi mai scurt de 10 zile, ori imediat, dacă încălcarea nu poate fi remediată (de exemplu, folosirea Serviciului pentru activități infracționale). Aveți același drept dacă noi încălcăm în mod grav obligațiile asumate.

11.5. **Efectele încetării.** La încetare, dreptul de utilizare prevăzut la secțiunea 5 încetează, iar Datele Clientului pot fi exportate în perioada de extragere prevăzută la pct. 7.4. Clauzele care, prin natura lor, produc efecte după încetare (exportul și ștergerea datelor, răspunderea, confidențialitatea, legea aplicabilă) rămân în vigoare.

## 12. Conformitatea Serviciului și dreptul de retragere

{% if business.b2c %}12.1. **Garanția legală de conformitate.** În calitate de Consumator beneficiați de garanția legală de conformitate pentru conținutul digital și serviciile digitale, prevăzută de Ordonanța de urgență a Guvernului nr. 141/2021. Serviciul trebuie să corespundă descrierii, funcționalității, compatibilității și calității convenite, să fie apt pentru scopurile pentru care se utilizează în mod normal un serviciu de același tip și să fie furnizat cu actualizările, inclusiv de securitate, necesare menținerii conformității. Deoarece Serviciul este furnizat în mod continuu, răspundem pentru orice neconformitate care apare sau se constată pe durata furnizării, iar sarcina de a dovedi conformitatea pe această durată ne revine nouă.

12.2. **Măsuri corective.** În caz de neconformitate, aveți dreptul la aducerea Serviciului în conformitate, gratuit, într-un termen rezonabil care nu poate depăși 15 zile calendaristice de la data la care ne-ați informat. Dacă aducerea în conformitate este imposibilă sau disproporționată, dacă nu o realizăm în acest termen, dacă neconformitatea persistă ori este atât de gravă încât justifică acest lucru, aveți dreptul la o reducere proporțională a prețului sau la încetarea contractului, printr-o simplă declarație transmisă nouă. În caz de încetare, vă rambursăm, în cel mult 14 zile, partea din preț corespunzătoare perioadei în care Serviciul nu a fost conform și partea plătită în avans pentru perioada rămasă, prin aceeași modalitate de plată, fără comisioane pentru dumneavoastră. Neconformitățile se semnalează la {{ contact.complaints_email | default(contact.email) }}.

{% if business.subscriptions %}12.3. **Dreptul de retragere.** Pentru planurile plătite, aveți dreptul de a vă retrage din contract, fără a preciza motivele, în termen de 14 zile de la încheierea contractului. Condițiile, inclusiv suma proporțională datorată dacă ați solicitat începerea Serviciului în perioada de retragere și funcția online „retrageți-vă din contract aici”, sunt descrise în Termenii abonamentului{% if links.subscription_terms %} ({{ links.subscription_terms }}){% endif %}.
{% else %}12.3. **Dreptul de retragere.** Dacă plătiți un preț pentru Serviciu, aveți dreptul de a vă retrage din contract, fără a preciza motivele, în termen de 14 zile de la încheierea contractului (art. 9 din Ordonanța de urgență a Guvernului nr. 34/2014). Vă puteți retrage folosind funcția de retragere online disponibilă la {{ returns.withdrawal_url }}, etichetată „retrageți-vă din contract aici”, formularul de retragere sau orice altă declarație neechivocă transmisă la {{ contact.email }}. După ce confirmați retragerea prin butonul „confirmați retragerea”, vă transmitem fără întârziere, prin e-mail, confirmarea de primire, cu conținutul declarației, data și ora transmiterii. Dacă ați solicitat expres ca Serviciul să înceapă în perioada de retragere, ne datorați o sumă proporțională cu serviciile furnizate până la data la care ne-ați comunicat retragerea, în raport cu acoperirea totală a contractului (art. 14 alin. (5) din aceeași ordonanță). Rambursăm restul sumelor primite în cel mult 14 zile de la data la care am fost informați despre retragere, prin aceeași modalitate de plată.

{% endif %}{% endif %}{% if business.b2b %}{% if business.b2c %}**Clienți profesioniști.** {% endif %}Garanția legală de conformitate prevăzută de Ordonanța de urgență a Guvernului nr. 141/2021 și dreptul de retragere prevăzut de Ordonanța de urgență a Guvernului nr. 34/2014 se aplică numai Consumatorilor. Față de Clienții profesioniști, Serviciul se furnizează conform descrierii din documentația și planul contractat, iar remediile pentru neexecutare sunt cele prevăzute în secțiunea 8 (creditul de disponibilitate), în secțiunea 11 și în secțiunea 13.
{% endif %}

## 13. Răspunderea și forța majoră

{% if business.b2c %}13.1. **Față de Consumatori** răspundem conform legii pentru neexecutarea sau executarea necorespunzătoare a obligațiilor noastre. Nicio prevedere a Termenilor nu limitează și nu exclude: (a) drepturile pe care vi le conferă Ordonanța de urgență a Guvernului nr. 34/2014, Ordonanța de urgență a Guvernului nr. 141/2021 sau alte norme imperative de protecție a consumatorilor; (b) răspunderea noastră pentru prejudiciile cauzate cu intenție sau din culpă gravă; (c) răspunderea pentru prejudiciile aduse vieții, integrității fizice sau psihice ori sănătății. În afara cazurilor de intenție sau culpă gravă, răspundem pentru prejudiciile pe care le-am prevăzut sau pe care puteam să le prevedem ca urmare a neexecutării la data încheierii contractului (art. 1533 din Codul civil).
{% else %}13.1. Răspunderea noastră se stabilește conform legii și prezentei secțiuni.
{% endif %}
13.2. Serviciul este un instrument de lucru. Rezultatele obținute prin utilizarea lui depind de datele și deciziile dumneavoastră, iar Serviciul nu înlocuiește consultanța de specialitate (juridică, fiscală, contabilă, medicală sau de altă natură){% if business.b2c %}; această mențiune nu limitează drepturile prevăzute la secțiunea 12{% endif %}.

13.3. **Forța majoră.** Niciuna dintre părți nu răspunde pentru neexecutarea obligațiilor cauzată de forța majoră, adică de un eveniment extern, imprevizibil, absolut invincibil și inevitabil (art. 1351 din Codul civil). Partea afectată o notifică pe cealaltă în cel mult 5 zile de la producerea evenimentului și ia măsurile rezonabile pentru limitarea consecințelor. Dacă forța majoră durează mai mult de 30 de zile, oricare parte poate înceta contractul prin notificare, fără daune-interese.

{% if business.b2b %}**Clienți profesioniști — limitarea răspunderii.** În măsura permisă de lege: (a) răspunderea noastră totală pentru toate pretențiile decurgând din contract sau în legătură cu acesta este limitată la valoarea sumelor plătite de Client pentru Serviciu în cele {{ service.liability_cap_months | default(12) }} luni anterioare evenimentului care a generat răspunderea; (b) nu răspundem pentru beneficiul nerealizat, pierderea de clientelă, de reputație sau de oportunități de afaceri, ori pentru alte prejudicii indirecte; (c) nu răspundem pentru pierderea Datelor Clientului cauzată de acțiunile Clientului sau ale Utilizatorilor autorizați ori de neefectuarea exporturilor periodice, cu excepția obligației noastre de a restaura ultima copie de siguranță disponibilă. Aceste limitări nu se aplică în caz de intenție sau culpă gravă, prejudiciilor aduse vieții, integrității fizice sau psihice ori sănătății (art. 1355 din Codul civil) și nici obligațiilor de plată ale Clientului.
{% endif %}

## 14. Comunicări și confidențialitate

14.1. Vă transmitem comunicările privind contractul la adresa de e-mail asociată Contului și, după caz, prin notificări în Serviciu. Ne puteți transmite comunicările la {{ contact.email }}. Comunicarea transmisă prin e-mail se consideră primită în ziua lucrătoare următoare trimiterii, cu excepția cazului în care expeditorul primește o notificare de eroare la livrare.

14.2. Tratăm ca fiind confidențiale Datele Clientului și informațiile nepublice primite de la dumneavoastră în legătură cu contractul și le folosim numai pentru executarea acestuia, cu excepția cazurilor în care legea sau o autoritate competentă ne obligă să le divulgăm; în aceste cazuri vă informăm, dacă legea permite.

{% if business.b2b %}**Clienți profesioniști.** Clientul profesionist păstrează confidențialitatea informațiilor nepublice primite de la noi (de exemplu, prețuri negociate, documentație tehnică nepublică) pe durata contractului și timp de trei ani după încetare. Obligația nu se aplică informațiilor devenite publice fără culpa părții care le-a primit, celor deținute legal anterior ori celor a căror divulgare este impusă de lege sau de o autoritate competentă.
{% endif %}

## 15. Modificarea Termenilor

15.1. Putem modifica acești Termeni pentru un motiv întemeiat, precum modificări legislative sau ale practicii autorităților, modificări ale Serviciului ori ale modului de furnizare sau necesitatea clarificării unor prevederi.

15.2. Vă notificăm modificările prin e-mail și în Serviciu cu cel puțin 30 de zile înainte de intrarea lor în vigoare, indicând clar ce se modifică. Dacă nu sunteți de acord, puteți înceta contractul gratuit până la data intrării lor în vigoare, cu rambursarea sumelor plătite în avans pentru perioada neconsumată.{% if business.b2c %} Pentru modificările care vă impun obligații noi de plată, vă solicităm acordul expres; continuarea utilizării Serviciului nu ține loc de acord.{% endif %}

15.3. Modificările impuse de lege și cele care vă sunt exclusiv favorabile pot intra în vigoare la o dată mai apropiată, cu informarea dumneavoastră.

## 16. Reclamații, legea aplicabilă și soluționarea litigiilor

16.1. Reclamațiile privind Serviciul pot fi transmise la {{ contact.complaints_email | default(contact.email) }}. Confirmăm primirea și vă răspundem în cel mult 30 de zile.

16.2. Contractul este guvernat de legea română.{% if business.b2c %} Dacă sunteți Consumator cu reședința obișnuită în alt stat membru al Uniunii Europene, alegerea legii române nu vă privează de protecția oferită de dispozițiile imperative ale legii statului în care vă aveți reședința obișnuită (art. 6 din Regulamentul (CE) nr. 593/2008 — Roma I).{% endif %}

16.3. Părțile vor încerca să soluționeze pe cale amiabilă orice neînțelegere.{% if business.b2c %} Dacă sunteți Consumator, puteți: (a) adresa o reclamație Autorității Naționale pentru Protecția Consumatorilor (ANPC, https://anpc.ro); (b) apela la procedura de soluționare alternativă a litigiilor prin platforma ANPC https://reclamatiisal.anpc.ro, în condițiile Ordonanței Guvernului nr. 38/2015; (c) introduce o acțiune în justiție, inclusiv la instanța de la domiciliul dumneavoastră (art. 113 alin. (1) pct. 8 din Codul de procedură civilă). Acțiunile noastre împotriva unui Consumator se introduc la instanța de la domiciliul acestuia.{% endif %}{% if business.b2b %} Litigiile cu Clienții profesioniști care nu pot fi soluționate amiabil în 30 de zile se soluționează de instanțele judecătorești competente de la sediul Prestatorului.{% endif %}

## 17. Dispoziții finale

17.1. Dacă o prevedere a Termenilor este declarată nulă sau inaplicabilă, celelalte prevederi rămân în vigoare, iar prevederea în cauză se înlocuiește cu o prevedere valabilă, cât mai apropiată de intenția părților.

17.2. Putem cesiona contractul unei societăți care preia activitatea aferentă Serviciului, cu notificarea dumneavoastră prealabilă, numai dacă cesiunea nu reduce garanțiile și drepturile pe care le aveți conform Termenilor; dacă nu sunteți de acord, puteți înceta contractul gratuit. Nu puteți cesiona contractul fără acordul nostru scris.

17.3. Neexercitarea de către oricare parte a unui drept nu reprezintă o renunțare la acel drept.

17.4. Termenii, împreună cu documentele la care fac trimitere, reprezintă întregul acord dintre părți privind Serviciul.{% if business.b2b %} Clauzele negociate în scris cu un Client profesionist prevalează asupra Termenilor (art. 1202 alin. (3) din Codul civil).{% endif %}
{% if business.b2b %}
---

## Anexă — Clauze acceptate în mod expres (Clienți profesioniști)

Conform art. 1203 din Codul civil, Clientul profesionist declară că a citit, a înțeles și acceptă în mod expres următoarele clauze:

- pct. 8.3, secțiunea 13 și paragraful „Clienți profesioniști — limitarea răspunderii” — limitarea răspunderii Prestatorului;
- secțiunea 10 — dreptul Prestatorului de a suspenda executarea obligațiilor;
- pct. 11.3 și 11.4 — dreptul Prestatorului de a denunța sau de a rezilia unilateral contractul;
- pct. 9.2 și secțiunea 15 — modificarea Serviciului și a Termenilor;
{% if business.subscriptions %}- Termenii abonamentului, secțiunea privind reînnoirea automată — reînnoirea tacită a perioadei de facturare;
{% endif %}- pct. 16.2 — legea aplicabilă;
- pct. 16.3 — competența instanțelor de la sediul Prestatorului.

Acceptarea se exprimă printr-o bifă distinctă, nepreselectată, cu mențiunea „Accept în mod expres clauzele enumerate în Anexa «Clauze acceptate în mod expres», conform art. 1203 din Codul civil”, sau prin semnătură.
{% endif %}
