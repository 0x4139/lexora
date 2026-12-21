---
slug: acceptable-use
title: Politica de utilizare acceptabilă
inventory_ids: ["009", "095", "096"]
document_type: public
legal_basis: ["Regulamentul (UE) 2022/2065 (DSA) art. 6, 8, 14, 16, 17, 18, 20, 21, 23", "Legea 50/2024 privind unele măsuri pentru aplicarea Regulamentului (UE) 2022/2065", "Codul penal art. 360-365 (infracțiuni contra siguranței și integrității sistemelor și datelor informatice), art. 374", "Legea 506/2004 art. 12 (comunicări comerciale nesolicitate)", "Legea 8/1996 privind dreptul de autor și drepturile conexe", "Regulamentul (UE) 2021/784 privind conținutul terorist online", "Regulamentul (UE) 2024/1689 (AI Act) art. 5 și art. 50, astfel cum a fost modificat prin Regulamentul (UE) 2026/1744", "Codul civil art. 1270, art. 1516-1517"]
sources:
  - url: http://publications.europa.eu/resource/celex/32022R2065
    retrieved: 2026-12-21
    used_for: "textul oficial în limba română al art. 14 (informațiile obligatorii din condițiile generale: restricții, moderare, decizii algoritmice, plângeri), art. 16 (elementele notificării), art. 17 (expunerea de motive), art. 23 (suspendarea pentru abuz)"
  - url: http://publications.europa.eu/resource/celex/32026R1744
    retrieved: 2026-12-21
    used_for: "noile practici interzise de la art. 5 alin. (1) lit. (ba)-(bb) din AI Act (imagini intime fără consimțământ, materiale de abuz sexual asupra copiilor), aplicabile de la 2 decembrie 2026"
  - url: https://www.neolo.com/romania/tos/
    retrieved: 2026-12-21
    used_for: "structura secțiunii de utilizare acceptabilă a unui furnizor de găzduire activ în România (malware, spam, DDoS, acces neautorizat)"
  - url: https://lumadock.com/legal/acceptable-use-policy?language=romanian
    retrieved: 2026-12-21
    used_for: "formulări românești pentru activitățile interzise de tip abuz de resurse, scanare și trimitere în masă"
  - url: https://www.spaceship.com/ro/legal/hosting-aup/
    retrieved: 2026-12-21
    used_for: "model de politică de utilizare acceptabilă tradusă în română, cu procedura de raportare a abuzurilor"
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "interdicția recenziilor false sau plătite, a colectării de date sensibile, de date de card și de parole prin formulare și regulile pentru trimiterea comunicărilor comerciale prin e-mail"
last_legal_check: 2026-12-21
---

# Politica de utilizare acceptabilă

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

Prezenta politică stabilește regulile de utilizare a serviciului {{ service.name | default(site.name) }} și a site-ului {{ site.url }} (împreună, „Serviciul”), furnizate de {{ company.legal_name }}, CUI {{ company.cui }} („noi”). Ea face parte integrantă din Termenii de utilizare a serviciului{% if links.terms %} ({{ links.terms }}){% endif %} și se aplică tuturor clienților și utilizatorilor Serviciului, inclusiv persoanelor cărora le permiteți accesul prin contul dumneavoastră. Scopul ei este să protejeze utilizatorii, datele acestora și infrastructura Serviciului și să descrie, conform art. 14 din Regulamentul (UE) 2022/2065 privind serviciile digitale („DSA”), restricțiile pe care le aplicăm și modul în care le aplicăm.

## 1. Conținut și activități ilegale

Nu folosiți Serviciul pentru a stoca, transmite, publica sau facilita:

- (a) materiale care reprezintă abuz sexual asupra copiilor sau care exploatează minori;
- (b) conținut terorist în sensul Regulamentului (UE) 2021/784, instigarea publică la violență, la ură sau la discriminare;
- (c) conținut care încalcă drepturile de autor, mărcile, secretele comerciale sau alte drepturi de proprietate intelectuală ale altor persoane;
- (d) date cu caracter personal ale altor persoane prelucrate fără temei legal, inclusiv publicarea datelor de identificare ale unor persoane fără acordul lor („doxing”);
- (e) fraude, înșelăciuni, phishing, schimburi de identitate sau oferte de bunuri și servicii interzise de lege;
- (f) jocuri de noroc fără licență, scheme piramidale sau alte activități care necesită o autorizare pe care nu o dețineți;
- (g) hărțuirea, amenințarea sau intimidarea altor persoane;
- (h) recenzii false sau plătite, prezentarea ca autentice a unor recenzii care nu sunt autentice ori manipularea în alt mod a evaluărilor (practici interzise de Anexa nr. 1 pct. 26 și 27 din Legea nr. 363/2007);
- (i) orice alt conținut sau activitate care încalcă legea română sau legislația Uniunii Europene.

## 2. Securitatea Serviciului și a altor sisteme

Este interzis:

- (a) accesul sau încercarea de acces neautorizat la Serviciu, la conturile altor utilizatori sau la sisteme informatice ale terților (faptele de acest tip pot constitui infracțiuni prevăzute la art. 360-365 din Codul penal);
- (b) încărcarea sau distribuirea de programe informatice malițioase (viruși, viermi, troieni, ransomware, spyware);
- (c) atacurile de tip refuz al serviciului (DoS/DDoS), supraîncărcarea intenționată a infrastructurii ori interferarea cu funcționarea normală a Serviciului;
- (d) scanarea, testarea sau sondarea vulnerabilităților Serviciului, cu excepția cercetării de securitate efectuate cu respectarea Politicii de divulgare responsabilă a vulnerabilităților{% if links.vulnerability_disclosure %} ({{ links.vulnerability_disclosure }}){% endif %};
- (e) ocolirea autentificării, a limitelor de utilizare sau a altor măsuri tehnice de protecție;
- (f) folosirea Serviciului pentru a lansa atacuri asupra altor sisteme, pentru a găzdui infrastructură de comandă și control sau pentru minarea de criptomonede.

## 3. Comunicări nesolicitate

Nu folosiți Serviciul pentru a trimite comunicări comerciale nesolicitate („spam”). Comunicările comerciale prin e-mail, SMS sau alte mijloace electronice se pot trimite doar persoanelor care și-au dat în prealabil acordul expres, conform art. 6 alin. (1) din Legea nr. 365/2002, art. 12 din Legea nr. 506/2004 și Regulamentului (UE) 2016/679. Fiecare mesaj comercial identifică clar expeditorul, conține o adresă validă de răspuns și o modalitate simplă, gratuită și funcțională de dezabonare, iar cererile de dezabonare se respectă fără întârziere. Este interzisă folosirea listelor de adrese cumpărate, colectate automat sau obținute fără acordul persoanelor vizate.

## 4. Utilizarea corectă a Serviciului

Este interzis:

- (a) să revindeți, să sublicențiați sau să puneți Serviciul la dispoziția terților fără acordul nostru scris;
- (b) să creați conturi multiple sau automate pentru a ocoli limitele planului ori o suspendare;
- (c) să extrageți automat date din Serviciu („scraping”) sau să îl accesați prin roboți, cu excepția interfețelor de programare (API) pe care le punem la dispoziție, în limitele documentate;
- (d) să vă dați drept o altă persoană sau organizație ori să creați impresia falsă că sunteți afiliat nouă;
- (e) să folosiți Serviciul pentru a dezvolta un produs concurent prin copierea funcționalităților sau a interfeței sale;
- (f) să colectați prin formularele sau prin alte funcții ale Serviciului categorii speciale de date cu caracter personal (de exemplu, date privind sănătatea, convingerile religioase sau originea etnică), date complete ale cardurilor de plată ori parole ale altor persoane, în afara cazului în care am convenit în scris condițiile unei asemenea prelucrări;
- (g) să consumați resursele Serviciului într-o măsură disproporționată, care afectează securitatea, stabilitatea sau utilizarea acestuia de către ceilalți clienți.

{% if business.ai_features %}## 5. Funcționalitățile bazate pe inteligență artificială

Când folosiți funcționalitățile bazate pe inteligență artificială ale Serviciului, nu aveți voie:

- (a) să generați sau să manipulați imagini, materiale video sau audio realiste cu părțile intime ale unei persoane identificabile ori cu o persoană identificabilă implicată în activități sexuale explicite, fără consimțământul liber, specific, informat, neechivoc și explicit al acesteia, și nici materiale de abuz sexual asupra copiilor (practici interzise de art. 5 alin. (1) lit. (ba) și (bb) din Regulamentul (UE) 2024/1689, aplicabile de la 2 decembrie 2026);
- (b) să folosiți rezultatele pentru alte practici interzise de art. 5 din Regulamentul (UE) 2024/1689, de exemplu tehnici subliminale sau manipulative care pot cauza prejudicii semnificative, exploatarea vulnerabilităților unor persoane ori evaluarea sau clasificarea persoanelor pe baza comportamentului social;
- (c) să publicați imagini, materiale audio sau video care constituie deepfake-uri fără a dezvălui că acestea au fost generate sau manipulate artificial, conform art. 50 alin. (4) din Regulamentul (UE) 2024/1689;
- (d) să ocoliți sau să încercați să dezactivați filtrele de siguranță ori marcajele care indică faptul că un conținut a fost generat artificial;
- (e) să prezentați rezultatele generate automat drept consultanță profesională (juridică, medicală, financiară) sau drept lucrare exclusiv umană, atunci când legea ori contextul impun transparență.
{% endif %}

## {% if business.ai_features %}6{% else %}5{% endif %}. Utilizare echitabilă și limite de utilizare

{% if service.usage_limits %}Planurile Serviciului includ limitele de utilizare de mai jos, stabilite pentru a asigura o experiență bună tuturor utilizatorilor:

| Resursă | Limită |
|---|---|
{% for l in service.usage_limits %}| {{ l.resource }} | {{ l.limit }} |
{% endfor %}
{% endif %}
Dacă utilizarea dumneavoastră depășește în mod repetat limitele planului sau afectează în mod semnificativ performanța Serviciului pentru ceilalți utilizatori, vă contactăm mai întâi pentru a găsi o soluție, de exemplu trecerea la un plan potrivit. Putem limita temporar viteza sau volumul operațiunilor în exces numai în măsura necesară protejării Serviciului și vă informăm despre aceasta. Limitele nu se reduc pe durata perioadei de facturare plătite.

## {% if business.ai_features %}7{% else %}6{% endif %}. Raportarea conținutului ilegal și a abuzurilor

Oricine poate raporta conținut pe care îl consideră ilegal sau incompatibil cu prezenta politică, precum și orice abuz al Serviciului, prin e-mail la {{ contact.abuse_email | default(contact.email) }}{% if service.report_url %} sau prin formularul disponibil la {{ service.report_url }}{% endif %}. Pentru a putea analiza notificarea cu celeritate, vă rugăm să includeți:

- (a) o explicație suficient de justificată a motivelor pentru care considerați că informațiile constituie conținut ilegal;
- (b) localizarea electronică exactă a conținutului (URL-ul sau alte date care permit identificarea lui);
- (c) numele și adresa dumneavoastră de e-mail; notificările privind abuzul sexual asupra copiilor, exploatarea sexuală a copiilor sau pornografia infantilă (infracțiunile prevăzute la art. 3-7 din Directiva 2011/93/UE) pot fi transmise și anonim;
- (d) o declarație prin care confirmați că sunteți convins, cu bună-credință, că informațiile și afirmațiile din notificare sunt exacte și complete.

Confirmăm primirea notificării, o analizăm în timp util, cu diligență și obiectivitate, și vă informăm despre decizia luată și despre căile de contestare (art. 16 DSA). Vulnerabilitățile de securitate se raportează conform Politicii de divulgare responsabilă a vulnerabilităților.

Dacă aflăm de informații care dau naștere unei suspiciuni privind săvârșirea unei infracțiuni care implică o amenințare la adresa vieții sau a siguranței persoanelor, informăm de îndată autoritățile de aplicare a legii competente (art. 18 DSA).

## {% if business.ai_features %}8{% else %}7{% endif %}. Cum aplicăm această politică

Analizăm conținutul și activitatea numai pe baza notificărilor primite, a ordinelor autorităților și a semnalelor tehnice de abuz (de exemplu, trafic anormal sau rapoarte de malware); nu monitorizăm în mod general conținutul stocat de utilizatori.{% if service.automated_moderation %} Folosim instrumente automate pentru detectarea spamului, a programelor malițioase și a traficului abuziv; deciziile care restricționează conținutul sau conturile pe baza acestor semnale sunt verificate de o persoană înainte de a fi aplicate, cu excepția situațiilor vădite care pun în pericol imediat securitatea Serviciului.{% else %} Deciziile de moderare sunt luate de persoane din echipa noastră; nu folosim procese decizionale exclusiv automate pentru restricționarea conținutului sau a conturilor.{% endif %}

În funcție de gravitatea și de caracterul repetat al încălcării, putem lua, în mod proporțional, una sau mai multe dintre următoarele măsuri: avertizarea, eliminarea conținutului sau blocarea accesului la acesta, limitarea temporară a unor funcționalități, suspendarea contului ori încetarea contractului, conform Termenilor de utilizare. Când restricționăm conținutul sau contul dumneavoastră, vă transmitem o expunere de motive clară și specifică, care cuprinde măsura luată, faptele avute în vedere, dacă decizia a fost luată pe baza unor mijloace automate, temeiul legal sau contractual și căile de atac disponibile (art. 17 DSA).

{% if signals.ugc %}Dacă publicați frecvent conținut vădit ilegal, după un avertisment prealabil vă putem suspenda accesul pentru o perioadă rezonabilă; de asemenea, putem suspenda temporar analizarea notificărilor transmise frecvent de persoane care trimit notificări vădit nefondate (art. 23 DSA).{% endif %}

## {% if business.ai_features %}9{% else %}8{% endif %}. Contestații

Puteți contesta orice decizie de moderare sau de restricționare în termen de cel puțin șase luni de la comunicarea ei, la {{ contact.complaints_email | default(contact.email) }}, explicând motivele. Contestațiile sunt analizate de o persoană care nu a luat decizia inițială; dacă constatăm că decizia nu a fost justificată, o revocăm fără întârziere și restabilim conținutul sau accesul. Vă comunicăm decizia motivată și, dacă este cazul, posibilitatea de a vă adresa unui organism de soluționare extrajudiciară a litigiilor certificat conform art. 21 DSA, Autorității Naționale pentru Administrare și Reglementare în Comunicații (ANCOM), în calitate de coordonator al serviciilor digitale pentru România, sau instanțelor judecătorești.

## {% if business.ai_features %}10{% else %}9{% endif %}. Modificarea politicii

Putem actualiza prezenta politică pentru a reflecta modificări legislative, noi forme de abuz sau modificări ale Serviciului. Vă notificăm modificările semnificative prin e-mail sau în Serviciu cu cel puțin 30 de zile înainte, cu excepția celor impuse de lege sau necesare pentru combaterea imediată a unui abuz.
