---
slug: review-moderation-policy
title: Politica de recenzii și moderare
inventory_ids: ["131", "132", "133", "134", "135", "139", "143"]
document_type: public
legal_basis:
  - "Legea nr. 363/2007 art. 7 alin. (6) și Anexa nr. 1 pct. 26 și 27 (forma consolidată la 27.03.2026)"
  - "Directiva 2005/29/CE art. 7 alin. (6) și Anexa I pct. 23b-23c, introduse prin Directiva (UE) 2019/2161"
  - "Regulamentul (UE) 2022/2065 (DSA) art. 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 53"
  - "Legea nr. 50/2024 privind unele măsuri pentru aplicarea Regulamentului (UE) 2022/2065"
  - "Regulamentul (UE) 2016/679 (GDPR) art. 6 alin. (1) lit. b), c), f)"
  - "Codul civil art. 72-74 (dreptul la demnitate, la propria imagine și la viață privată)"
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/88290
    retrieved: 2026-12-21
    used_for: Legea 363/2007 consolidată la 27.03.2026 - art. 7 alin. (6) (acces la toate recenziile și informarea privind verificarea lor), Anexa 1 pct. 26 (afirmarea neverificată că recenziile provin de la consumatori) și pct. 27 (recenzii false, prezentarea înșelătoare a recenziilor)
  - url: http://publications.europa.eu/resource/celex/32022R2065
    retrieved: 2026-12-21
    used_for: textul oficial în limba română al DSA - art. 14 (informațiile din condițiile generale), 16 (notificare și acțiune), 17 (expunerea de motive), 18 (infracțiuni), 20 (sistemul intern de gestionare a reclamațiilor), 21 (soluționarea extrajudiciară), 22 (semnalizatori de încredere), 23 (utilizarea abuzivă), 15 și 24 (rapoarte de transparență), 19 (excepția pentru microîntreprinderi și întreprinderi mici)
  - url: https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:52021XC1229(05)
    retrieved: 2026-12-21
    used_for: Orientările Comisiei privind Directiva 2005/29/CE (2021/C 526/01), secțiunea privind recenziile consumatorilor - măsuri rezonabile și proporționale de verificare, recenziile stimulate, informarea clară despre verificare
  - url: https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf
    retrieved: 2026-12-21
    used_for: rolul ANCOM ca coordonator al serviciilor digitale (Legea 50/2024) și obligațiile privind recenziile în comerțul online
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "structura politicii (cine poate publica, verificarea provenienței, conținut, interdicții, răspunsul celui evaluat, nota medie, semnalare, moderare gradată, motivare, contestare, răspundere) și formulările de bază"
last_legal_check: 2026-12-21
---

# Politica de recenzii și moderare

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

Prezenta politică stabilește regulile pentru publicarea, afișarea și moderarea recenziilor{% if signals.ugc %} și a celorlalte conținuturi publicate de utilizatori{% endif %} pe site-ul {{ site.url }} („Site-ul”), administrat de **{{ company.legal_name }}**, CUI {{ company.cui }} („Societatea”, „noi”). Ea face parte integrantă din Termenii și condițiile de utilizare a Site-ului{% if links.terms %} ({{ links.terms }}){% endif %}{% if business.marketplace %} și din Termenii și condițiile pentru Parteneri{% if links.business_terms %} ({{ links.business_terms }}){% endif %}{% endif %}, se aplică tuturor Utilizatorilor{% if business.marketplace %} și Partenerilor{% endif %}, iar termenii scriși cu majusculă au înțelesul din aceste documente.

Politica cuprinde informațiile privind recenziile cerute de art. 7 alin. (6) din Legea nr. 363/2007 privind combaterea practicilor incorecte ale comercianților în relația cu consumatorii și informațiile privind moderarea conținutului cerute de art. 14 din Regulamentul (UE) 2022/2065 privind serviciile digitale („DSA”). Modul în care prelucrăm datele cu caracter personal în legătură cu recenziile, sesizările și contestațiile este descris în [Politica de confidențialitate]({{ links.privacy_policy }}).

## 1. Cine poate publica o recenzie

Recenziile privesc {{ reviews.subject | default("produsele sau serviciile prezentate pe Site") }}. Pot publica recenzii numai {% if signals.accounts %}Utilizatorii cu cont{% else %}persoanele{% endif %}{% if service.min_age %} care au împlinit vârsta de {{ service.min_age }} ani și{% endif %} care confirmă, la publicare, că au avut o experiență personală și directă cu ceea ce evaluează.

Fiecare persoană poate publica o singură recenzie pentru aceeași experiență, pe care o poate actualiza ulterior, de exemplu după o nouă experiență. Recenziile multiple privind aceeași experiență, publicate de aceeași persoană din conturi diferite sau sub identități diferite, sunt interzise.
{% if business.marketplace %}
Nu pot publica recenzii despre un Partener persoanele care acționează în numele acestuia, angajații, colaboratorii și rudele lor, precum și concurenții Partenerului ori persoanele care acționează în numele acestora.
{% endif %}
## 2. Cum ne asigurăm de proveniența recenziilor

{% if reviews.verified %}Publicăm numai recenzii provenite de la consumatori care au utilizat sau au achiziționat efectiv {{ reviews.subject | default("produsele sau serviciile evaluate") }}. Pentru aceasta luăm următoarele măsuri:{% elif reviews.verified is defined %}Nu verificăm individual dacă fiecare autor a utilizat sau a achiziționat efectiv {{ reviews.subject | default("produsele sau serviciile evaluate") }}, astfel încât nu prezentăm recenziile ca fiind verificate. Luăm însă următoarele măsuri rezonabile și proporționale pentru a limita recenziile neautentice:{% else %}[DE COMPLETAT: reviews.verified — dacă se verifică faptul că recenziile provin de la consumatori care au utilizat sau au achiziționat efectiv produsul ori serviciul] Măsurile pe care le luăm sunt:{% endif %}

{% if reviews.verification_measures %}{% for m in reviews.verification_measures %}- {{ m }};
{% endfor %}{% else %}- [DE COMPLETAT: reviews.verification_measures — măsurile concrete de verificare (de exemplu, invitații trimise numai după livrare, legarea recenziei de o comandă, confirmarea experienței la publicare, o singură recenzie pe cont, filtre automate urmate de verificare umană)]
{% endif %}- verificăm recenziile semnalate de Utilizatori{% if business.marketplace %} sau de Parteneri{% endif %} și eliminăm recenziile care se dovedesc neautentice;
- sancționăm conturile implicate în manipularea recenziilor, potrivit secțiunii 7.

Un rezumat al acestor măsuri este afișat pe pagina recenziilor, cu legătură către prezenta politică. Afirmația că o recenzie provine de la un consumator care a utilizat sau a achiziționat efectiv produsul ori serviciul este făcută numai atunci când am luat măsuri rezonabile și proporționale pentru a verifica acest lucru (Legea nr. 363/2007, Anexa nr. 1 pct. 26).
{% if reviews.incentives %}
**Recenzii stimulate.** Unele recenzii sunt transmise în urma unei invitații însoțite de un avantaj ({{ reviews.incentives }}). Avantajul se acordă indiferent dacă recenzia este pozitivă sau negativă, iar recenziile respective sunt marcate în mod vizibil ca atare.
{% endif %}
## 3. Ce trebuie să cuprindă o recenzie

O recenzie cuprinde o notă {{ reviews.rating_scale | default("de la 1 la 5") }} și, opțional, un text în care autorul își descrie experiența. Recenzia trebuie să reflecte experiența reală și personală a autorului, să privească ceea ce este evaluat și să fie redactată într-un limbaj civilizat, chiar și atunci când experiența a fost negativă. Criticile oneste și argumentate sunt binevenite.

Recenziile sunt afișate împreună cu {{ reviews.display_name | default("prenumele și inițiala numelui de familie ale autorului") }} și cu data publicării.

## 4. Ce este interzis

Sunt interzise recenziile{% if signals.ugc %}, comentariile și orice alt conținut{% endif %} și comportamentele de mai jos:

- (a) informațiile false sau înșelătoare, experiențele inventate ori exagerate intenționat și recenziile scrise în numele altei persoane;
- (b) insultele, amenințările, hărțuirea, limbajul obscen ori discriminatoriu și incitarea la ură sau la violență;
- (c) datele cu caracter personal ale altor persoane, cum ar fi numele complet al unui angajat, numere de telefon, adrese sau informații despre sănătate, precum și informațiile confidențiale;
- (d) acuzațiile privind săvârșirea unor infracțiuni sau alte afirmații grave care nu pot fi dovedite, pentru care persoana în cauză se poate adresa autorităților competente;
- (e) publicitatea, legăturile către alte site-uri, codurile promoționale și datele de contact;
- (f) condiționarea unei recenzii de obținerea unui avantaj, inclusiv amenințarea cu o recenzie negativă;
- (g) oferirea sau primirea de avantaje în schimbul unor recenzii pozitive ori al retragerii unor recenzii negative, cu excepția invitațiilor descrise transparent în secțiunea 2;
- (h) {% if business.marketplace %}recenziile publicate de Parteneri despre ei înșiși sau despre concurenți, inclusiv prin conturi create în acest scop, precum și {% endif %}campaniile coordonate de recenzii și comandarea de recenzii false (Legea nr. 363/2007, Anexa nr. 1 pct. 27);
- (i) conținutul care încalcă drepturile de proprietate intelectuală, dreptul la imagine sau orice altă prevedere legală.

## 5. Afișarea recenziilor, răspunsurile și nota medie

Oferim acces la toate recenziile publicate și nemoderate, pozitive și negative (art. 7 alin. (6) din Legea nr. 363/2007). Recenziile sunt afișate implicit {{ reviews.sort_order | default("de la cea mai recentă la cea mai veche") }}{% if reviews.sort_options %}, iar Utilizatorii le pot ordona și {{ reviews.sort_options }}{% endif %}.

Nota medie este media aritmetică a notelor din recenziile publicate. Recenziile ascunse temporar pe durata verificării nu sunt luate în calcul, iar cele eliminate definitiv nu mai sunt luate în calcul deloc. Nu eliminăm, nu ascundem și nu ordonăm recenziile pentru a favoriza recenziile pozitive.{% if business.marketplace %} Abonamentul ales de Partener{% if ranking.paid %} și promovarea plătită{% endif %} nu influențează recenziile, nota medie sau ordinea recenziilor.{% endif %}
{% if reviews.owner_reply %}
**Răspunsul la recenzii.** {% if business.marketplace %}Partenerul evaluat{% else %}Societatea{% endif %} poate publica un singur răspuns public la fiecare recenzie, afișat sub aceasta și marcat ca atare. Răspunsul trebuie să fie politicos și obiectiv și poate explica situația, cere scuze sau descrie măsurile luate. Răspunsul nu poate cuprinde date cu caracter personal sau informații confidențiale despre autorul recenziei, acuzații ori jigniri la adresa acestuia sau oferte comerciale și este supus acelorași reguli de moderare ca recenziile.
{% if business.marketplace %}
Partenerul nu poate cere retragerea unei recenzii oneste pentru simplul motiv că este negativă și nu poate condiționa serviciile sale de lipsa unei recenzii negative. Partenerul care consideră că o recenzie încalcă prezenta politică o poate semnala, potrivit secțiunii 6.
{% endif %}{% endif %}

## 6. Semnalarea unei recenzii sau a unui conținut ilegal

Orice persoană poate semnala o recenzie, un răspuns{% if signals.ugc %} sau orice alt conținut{% endif %} pe care îl consideră ilegal sau contrar prezentei politici{% if signals.reviews %}, prin butonul de raportare afișat lângă fiecare recenzie{% endif %}{% if service.report_url %}, prin formularul disponibil la {{ service.report_url }}{% endif %} sau prin e-mail la **{{ contact.abuse_email | default(contact.email) }}**. Pentru a putea analiza semnalarea cu celeritate, vă rugăm să includeți (art. 16 alin. (2) DSA):

- (a) o explicație suficient de justificată a motivelor pentru care considerați că acel conținut este ilegal sau contrar politicii;
- (b) localizarea exactă a conținutului (adresa paginii și, dacă este posibil, recenzia vizată);
- (c) numele și adresa dumneavoastră de e-mail; semnalările privind infracțiunile prevăzute la art. 3-7 din Directiva 2011/93/UE (abuzul sexual asupra copiilor și exploatarea sexuală a copiilor) pot fi transmise și anonim;
- (d) o declarație prin care confirmați că sunteți convins, cu bună-credință, că informațiile și afirmațiile din semnalare sunt exacte și complete.

Vă confirmăm fără întârziere primirea semnalării, dacă ne-ați indicat datele de contact. Identitatea persoanei care face semnalarea nu este comunicată autorului conținutului, cu excepția cazurilor în care acest lucru este strict necesar pentru a stabili caracterul ilegal al conținutului sau este cerut de lege.{% if not company.small_enterprise %} Semnalările transmise de semnalizatorii de încredere desemnați potrivit art. 22 DSA sunt tratate cu prioritate.{% endif %}

## 7. Moderarea

Verificăm recenziile{% if signals.ugc %} și celelalte conținuturi{% endif %} {{ moderation.timing }}, atât din proprie inițiativă, cât și ca urmare a semnalărilor. {% if service.automated_moderation %}Folosim instrumente automate care semnalează conținutul potențial neconform (de exemplu, recenzii duplicate, publicate în serie, din conturi cu caracteristici suspecte sau care conțin expresii interzise); conținutul semnalat astfel este verificat de o persoană din echipa noastră înainte de luarea unei măsuri definitive, cu excepția situațiilor vădite.{% else %}Deciziile de moderare sunt luate de persoane din echipa noastră; nu folosim decizii exclusiv automate pentru restricționarea conținutului sau a conturilor.{% endif %} Moderarea privește numai respectarea prezentei politici și a legii și se desfășoară cu diligență, în mod obiectiv și proporțional, ținând seama de drepturile fundamentale ale tuturor părților, inclusiv de libertatea de exprimare. O recenzie nu este eliminată pentru simplul motiv că este negativă, iar o recenzie pozitivă care încalcă regulile este eliminată la fel ca oricare alta.

În funcție de gravitatea încălcării, putem lua următoarele măsuri:

- (a) ascunderea temporară a conținutului pe durata verificării, cu mențiunea „Recenzie în curs de verificare” sau o mențiune echivalentă;
- (b) eliminarea doar a părții de text care încalcă regulile, cu păstrarea notei, atunci când nota reflectă o experiență reală;
- (c) eliminarea definitivă a conținutului, în cazul încălcărilor grave sau al recenziilor neautentice;
- (d) suspendarea temporară a dreptului de a publica recenzii sau răspunsuri;
- (e) suspendarea sau închiderea contului, în cazul încălcărilor grave ori repetate, inclusiv al manipulării recenziilor.

Măsurile sunt proporționale cu încălcarea și se aplică în mod egal tuturor{% if business.marketplace %}; măsurile privind contul unui Partener se aplică potrivit Termenilor și condițiilor pentru Parteneri{% endif %}.

## 8. Motivarea deciziilor

Comunicăm autorului conținutului moderat, pe un suport durabil, cel târziu la momentul aplicării măsurii, o expunere de motive clară și specifică (art. 17 DSA), care cuprinde:

- (a) măsura luată și, după caz, întinderea și durata acesteia;
- (b) faptele și împrejurările avute în vedere, inclusiv dacă decizia a fost luată în urma unei semnalări sau din proprie inițiativă;
- (c) dacă au fost folosite mijloace automate pentru detectarea conținutului sau pentru luarea deciziei;
- (d) temeiul legal, atunci când conținutul este considerat ilegal, sau regula din prezenta politică ori din Termeni, atunci când conținutul este considerat contrar acestora;
- (e) căile de atac disponibile: contestația la noi, soluționarea extrajudiciară a litigiilor și acțiunea în instanță.

Persoana care a făcut semnalarea este informată, fără întârzieri nejustificate, despre decizia luată și despre căile de atac (art. 16 alin. (5) DSA). Nu comunicăm expunerea de motive atunci când legea sau o autoritate ne interzice acest lucru.

## 9. Contestarea deciziilor

Autorul conținutului moderat și persoana care a făcut semnalarea pot contesta decizia, gratuit, în termen de **6 luni** de la comunicarea acesteia, prin e-mail la {{ contact.abuse_email | default(contact.email) }}{% if service.report_url %} sau prin formularul de la {{ service.report_url }}{% endif %}, indicând motivele (art. 20 DSA). Contestațiile sunt analizate în timp util, în mod nediscriminatoriu, diligent și obiectiv, sub supravegherea unei persoane calificate, pe cât posibil alta decât cea care a luat decizia inițială, și nu exclusiv prin mijloace automate. Rezultatul motivat se comunică în cel mult {{ moderation.appeal_response_days | default(15) }} zile lucrătoare. Dacă contestația este admisă, conținutul se repune, iar restricțiile aplicate contului se ridică fără întârziere.

Decizia luată în urma contestației nu vă împiedică să vă adresați unui organism de soluționare extrajudiciară a litigiilor certificat potrivit art. 21 DSA (lista organismelor certificate este publicată de Comisia Europeană), cu care ne angajăm să colaborăm cu bună-credință, și nici instanței competente. Puteți depune, de asemenea, o plângere la Autoritatea Națională pentru Administrare și Reglementare în Comunicații (ANCOM), în calitate de coordonator al serviciilor digitale pentru România (art. 53 DSA și Legea nr. 50/2024).

## 10. Utilizarea abuzivă

După un avertisment prealabil, putem suspenda, pentru o perioadă rezonabilă, accesul persoanelor care publică frecvent conținut vădit ilegal sau recenzii neautentice, precum și analizarea semnalărilor și a contestațiilor transmise frecvent de persoane care trimit semnalări ori contestații vădit nefondate (art. 23 DSA). La stabilirea măsurii avem în vedere numărul încălcărilor într-un interval de timp, gravitatea și consecințele acestora și intenția persoanei, atunci când aceasta poate fi identificată.

## 11. Cooperarea cu autoritățile

Dăm curs ordinelor autorităților judiciare sau administrative competente de a acționa împotriva conținutului ilegal și de a furniza informații (art. 9 și 10 DSA) și informăm persoanele vizate în condițiile legii. Dacă aflăm de informații care dau naștere unei suspiciuni privind săvârșirea unei infracțiuni care implică o amenințare la adresa vieții sau a siguranței persoanelor, informăm de îndată autoritățile competente (art. 18 DSA). Punctul unic de contact pentru autorități și pentru utilizatori, în sensul art. 11 și 12 DSA, este adresa **{{ contact.abuse_email | default(contact.email) }}**; comunicarea se poate face în limba română sau în limba engleză.

## 12. Răspunderea

Fiecare autor răspunde pentru recenziile, răspunsurile{% if signals.ugc %} și celelalte conținuturi{% endif %} pe care le publică. Societatea găzduiește acest conținut fără a garanta exactitatea lui și, după ce ia cunoștință de caracterul ilegal al unui conținut, acționează prompt pentru eliminarea sau blocarea accesului la acesta (art. 6 DSA). Societatea nu are o obligație generală de monitorizare a conținutului (art. 8 DSA).
{% if not company.small_enterprise %}
## 13. Transparență

Publicăm cel puțin o dată pe an, într-un format care poate fi citit automat, un raport privind activitățile de moderare a conținutului desfășurate în perioada respectivă, inclusiv numărul semnalărilor primite, măsurile luate, utilizarea mijloacelor automate, numărul contestațiilor și rezultatul acestora (art. 15 și 24 DSA), precum și informațiile privind numărul mediu lunar de destinatari activi ai serviciului, atunci când legea ne obligă.
{% endif %}
## {% if not company.small_enterprise %}14{% else %}13{% endif %}. Modificări și contact

Putem actualiza prezenta politică pentru a reflecta schimbări ale Site-ului sau ale legislației. Vă informăm despre modificările semnificative{% if signals.accounts %} prin e-mail sau prin notificare în cont{% else %} printr-un anunț vizibil pe Site{% endif %}, înainte ca acestea să producă efecte (art. 14 alin. (2) DSA){% if business.marketplace %}, iar Partenerii sunt informați potrivit Termenilor și condițiilor pentru Parteneri{% endif %}.

Pentru orice întrebare privind recenziile sau moderarea ne puteți scrie la **{{ contact.abuse_email | default(contact.email) }}**.

*Ultima actualizare: {{ doc.effective_date }} · Versiunea {{ doc.version }}*
