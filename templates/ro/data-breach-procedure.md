---
slug: data-breach-procedure
title: Procedura de gestionare a incidentelor de securitate a datelor cu caracter personal
inventory_ids: ["038", "039", "202"]
document_type: internal
legal_basis: ["GDPR art. 4 pct. 12", "GDPR art. 5 alin. (1) lit. (f)", "GDPR art. 5 alin. (2)", "GDPR art. 24", "GDPR art. 28 alin. (3) lit. (f)", "GDPR art. 32", "GDPR art. 33", "GDPR art. 34", "Legea 190/2018", "Decizia ANSPDCP nr. 128/2018"]
sources:
  - url: https://publications.europa.eu/resource/celex/02016R0679-20160504.RON.xhtml
    retrieved: 2026-12-21
    used_for: textul oficial în limba română (consolidat, cu rectificarea din JO L 127/2018) al art. 4 pct. 12, art. 33 și art. 34 RGPD
  - url: https://www.dataprotection.ro/servlet/ViewDocument?id=1516
    retrieved: 2026-12-21
    used_for: Decizia ANSPDCP nr. 128/2018 — câmpurile formularului tipizat de notificare (secțiunile 1 și 2, pct. 1-17), reluate în anexa 2
  - url: https://www.dataprotection.ro/?page=pagina_formular_679
    retrieved: 2026-12-21
    used_for: modalitatea actuală de depunere — formular online „Depunere notificare online” pe site-ul ANSPDCP
  - url: https://www.edpb.europa.eu/system/files/2024-11/edpb_guidelines_202209_personal_data_breach_notification_v2.0_ro.pdf
    retrieved: 2026-12-21
    used_for: Orientările CEPD 9/2022 (v2.0) — tipurile de încălcări, momentul „luării la cunoștință”, notificarea în etape, factorii de evaluare a riscului, documentarea încălcărilor și registrul intern
  - url: https://www.legiscope.com/blog/model-registru-incalcari-securitate-date.html
    retrieved: 2026-12-21
    used_for: structura practică a registrului intern al încălcărilor (rubrici de cronologie, decizie motivată, închidere)
last_legal_check: 2026-12-21
---

# Procedura de gestionare a incidentelor de securitate a datelor cu caracter personal

**Operator:** {{ company.legal_name }}, CUI {{ company.cui }}, cu sediul în {{ company.address }}
**Versiunea:** {{ doc.version }}
**Data intrării în vigoare:** {{ doc.effective_date }}
**Clasificare:** document intern

---

## 1. Scop și domeniu de aplicare

1.1. Prezenta procedură stabilește modul în care {{ company.legal_name }} (denumită în continuare „Societatea”) detectează, raportează intern, evaluează, limitează, notifică, comunică și documentează încălcările securității datelor cu caracter personal, pentru respectarea art. 33 și art. 34 din Regulamentul (UE) 2016/679 (Regulamentul general privind protecția datelor, denumit în continuare „RGPD”).

1.2. Procedura se aplică tuturor angajaților, colaboratorilor și conducerii Societății, tuturor sistemelor informatice și evidențelor pe suport de hârtie în care sunt prelucrate date cu caracter personal, inclusiv celor administrate de persoane împuternicite de operator în numele Societății.

1.3. Procedura se aplică oricărui incident, indiferent dacă afectează date stocate de Societate, date aflate în tranzit sau date prelucrate de o persoană împuternicită, și indiferent dacă, în final, incidentul trebuie sau nu notificat autorității de supraveghere.

## 2. Cadrul legal

- Regulamentul (UE) 2016/679 (RGPD), în special art. 4 pct. 12, art. 5 alin. (1) lit. (f) și alin. (2), art. 24, art. 28 alin. (3) lit. (f), art. 32, art. 33 și art. 34;
- Legea nr. 190/2018 privind măsuri de punere în aplicare a Regulamentului (UE) 2016/679;
- Decizia președintelui Autorității Naționale de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP) nr. 128/2018 privind aprobarea formularului tipizat al notificării de încălcare a securității datelor cu caracter personal în conformitate cu Regulamentul (UE) 2016/679;
- Orientările 9/2022 ale Comitetului European pentru Protecția Datelor (CEPD) privind notificarea încălcării securității datelor cu caracter personal în temeiul RGPD, versiunea 2.0.

## 3. Definiții

3.1. **Încălcarea securității datelor cu caracter personal** (art. 4 pct. 12 RGPD) înseamnă „o încălcare a securității care duce, în mod accidental sau ilegal, la distrugerea, pierderea, modificarea, sau divulgarea neautorizată a datelor cu caracter personal transmise, stocate sau prelucrate într-un alt mod, sau la accesul neautorizat la acestea”.

3.2. **Incident de securitate** înseamnă orice eveniment care afectează sau poate afecta confidențialitatea, integritatea ori disponibilitatea informațiilor sau a sistemelor Societății. Orice încălcare a securității datelor cu caracter personal este un incident de securitate, dar nu orice incident de securitate implică date cu caracter personal.

3.3. Potrivit Orientărilor CEPD 9/2022, încălcările se clasifică astfel (o încălcare poate avea simultan mai multe caracteristici):

- **încălcarea confidențialității** — divulgarea neautorizată sau accidentală ori accesul neautorizat sau accidental la datele cu caracter personal (de exemplu: e-mail trimis destinatarului greșit, bază de date expusă public, cont compromis);
- **încălcarea integrității** — modificarea neautorizată sau accidentală a datelor cu caracter personal;
- **încălcarea disponibilității** — pierderea accidentală sau neautorizată a accesului la datele cu caracter personal ori distrugerea acestora (de exemplu: atac de tip ransomware, pierderea unui dispozitiv fără copie de rezervă, ștergere accidentală).

3.4. **Luarea la cunoștință** — Societatea „a luat cunoștință” de o încălcare atunci când are un grad rezonabil de certitudine că s-a produs un incident de securitate care a condus la compromiterea datelor cu caracter personal. Din acest moment curge termenul de 72 de ore prevăzut la art. 33 alin. (1) RGPD. O scurtă investigație inițială, începută imediat, poate preceda acest moment; investigația nu poate fi folosită pentru a amâna luarea la cunoștință. Atunci când o persoană împuternicită de operator informează Societatea despre o încălcare, se consideră, în principiu, că Societatea a luat cunoștință de încălcare în momentul acestei informări.

3.5. **Echipa de răspuns la incidente** înseamnă persoanele desemnate la pct. 4.2.

## 4. Roluri și responsabilități

4.1. **Conducerea Societății** aprobă prezenta procedură, asigură resursele necesare, decide asupra comunicărilor externe și semnează notificările către ANSPDCP.

4.2. **Coordonatorul incidentelor de securitate** — {{ security.incident_contact }} — conduce echipa de răspuns la incidente, ține evidența cronologică a acțiunilor și asigură respectarea termenelor din prezenta procedură. Echipa de răspuns la incidente include, după caz, responsabilul IT, responsabilul procesului afectat, consilierul juridic și persoana responsabilă cu protecția datelor.

{% if dpo.appointed %}4.3. **Responsabilul cu protecția datelor (RPD)** — {{ dpo.name }} ({{ dpo.email }}) — este informat imediat despre orice incident, consiliază echipa cu privire la evaluarea riscului și la obligațiile de notificare, este punctul de contact al ANSPDCP potrivit art. 33 alin. (3) lit. (b) RGPD și monitorizează registrul încălcărilor.
{% else %}4.3. **Punctul de contact pentru protecția datelor** ({{ contact.privacy_email }}) este informat imediat despre orice incident, coordonează evaluarea riscului și redactarea notificărilor și este indicat ca punct de contact în notificarea către ANSPDCP potrivit art. 33 alin. (3) lit. (b) RGPD.
{% endif %}

4.4. **Fiecare angajat și colaborator** are obligația să raporteze imediat orice incident constatat sau suspectat, potrivit secțiunii 5.1, și să nu încerce să investigheze pe cont propriu, să șteargă urme ori să comunice incidentul în afara Societății.

4.5. **Persoanele împuternicite de operator** au obligația, potrivit art. 33 alin. (2) RGPD și contractelor încheiate în temeiul art. 28 RGPD, să înștiințeze Societatea fără întârzieri nejustificate după ce iau cunoștință de o încălcare a securității datelor prelucrate în numele Societății. Persoanele împuternicite ale căror servicii sunt utilizate în prezent sunt:

| Persoana împuternicită | Serviciul prestat | Țara |
|---|---|---|
{% for p in processors %}| {{ p.name }} | {{ p.purpose }} | {{ p.country }} |
{% endfor %}

## 5. Etapele gestionării unei încălcări

### 5.1. Detectarea și raportarea internă (imediat)

5.1.1. Orice persoană care constată sau suspectează un incident care poate afecta date cu caracter personal îl raportează **imediat**, fără a aștepta confirmarea, coordonatorului incidentelor de securitate ({{ security.incident_contact }}) și la adresa {{ contact.privacy_email }}, folosind formularul din anexa 1 sau, dacă nu este posibil, telefonic, urmând ca formularul să fie completat ulterior.

5.1.2. Sursele de detectare includ, fără a se limita la acestea: alertele sistemelor de monitorizare și jurnalele de evenimente, sesizările angajaților, ale clienților sau ale altor persoane, notificările persoanelor împuternicite de operator, mesajele unor terți (inclusiv cereri de răscumpărare), informațiile apărute în presă.

5.1.3. Coordonatorul înregistrează incidentul în registrul încălcărilor (anexa 4) cu un număr de identificare și cu data și ora primei semnalări.

### 5.2. Evaluarea preliminară și confirmarea (în cel mult 24 de ore de la semnalare)

5.2.1. Echipa de răspuns la incidente stabilește, cât mai repede posibil:

- dacă incidentul s-a produs efectiv;
- dacă sunt afectate date cu caracter personal pentru care Societatea este operator sau persoană împuternicită;
- tipul încălcării (confidențialitate, integritate, disponibilitate);
- categoriile de date și de persoane vizate afectate și volumul aproximativ.

5.2.2. Coordonatorul consemnează în registru data și ora la care Societatea a luat cunoștință de încălcare, potrivit pct. 3.4. Acest moment se notează „T0” și reprezintă începutul termenului de 72 de ore.

5.2.3. Dacă se constată că incidentul nu a afectat date cu caracter personal, acesta se înregistrează ca atare și se gestionează potrivit procedurilor interne de securitate a informațiilor.

### 5.3. Limitarea efectelor și recuperarea (imediat după confirmare)

5.3.1. Echipa ia, fără întârziere, măsurile necesare pentru a opri încălcarea și a limita efectele acesteia, de exemplu: izolarea sistemelor afectate, revocarea accesului și schimbarea credențialelor compromise, solicitarea către destinatarul greșit de a șterge datele primite eronat și de a confirma ștergerea, blocarea de la distanță a dispozitivelor pierdute, restaurarea datelor din copiile de rezervă.

5.3.2. Se păstrează dovezile (jurnale, capturi, copii ale mesajelor) necesare investigației, eventualelor plângeri penale și dovedirii conformității.

### 5.4. Evaluarea riscului pentru drepturile și libertățile persoanelor fizice (înainte de T0 + 72 de ore)

5.4.1. Echipa evaluează probabilitatea și gravitatea riscului pentru persoanele vizate, având în vedere factorii prevăzuți de Orientările CEPD 9/2022:

- tipul încălcării;
- natura, sensibilitatea și volumul datelor cu caracter personal (de exemplu, categorii speciale de date potrivit art. 9 RGPD, date privind condamnări penale, date financiare, documente de identitate, credențiale de acces);
- ușurința identificării persoanelor;
- gravitatea consecințelor pentru persoanele vizate (de exemplu: discriminare, furt sau fraudă de identitate, pierderi financiare, prejudicii aduse reputației, pierderea confidențialității datelor protejate prin secret profesional), inclusiv caracterul permanent al acestora;
- caracteristicile speciale ale persoanelor vizate (de exemplu, copii sau alte persoane vulnerabile);
- caracteristicile speciale ale operatorului;
- numărul persoanelor afectate.

5.4.2. Pe baza evaluării, încălcarea se încadrează într-unul dintre următoarele niveluri:

| Nivel de risc | Consecință |
|---|---|
| Este puțin probabil să genereze un risc | Nu se notifică ANSPDCP. Încălcarea se documentează în registru, împreună cu motivele pentru care Societatea consideră că riscul este puțin probabil (art. 33 alin. (5) RGPD). |
| Risc pentru drepturile și libertățile persoanelor | Se notifică ANSPDCP fără întârzieri nejustificate și, dacă este posibil, în cel mult 72 de ore de la T0 (art. 33 alin. (1) RGPD). Se documentează în registru. |
| Risc ridicat pentru drepturile și libertățile persoanelor | Se notifică ANSPDCP și se informează persoanele vizate fără întârzieri nejustificate (art. 33 și art. 34 RGPD), cu excepția cazurilor prevăzute la art. 34 alin. (3) RGPD. Se documentează în registru. |

5.4.3. În caz de îndoială cu privire la nivelul riscului, încălcarea se notifică ANSPDCP.

5.4.4. Decizia privind notificarea, împreună cu motivarea acesteia, se aprobă de conducerea Societății și se consemnează în registru.

### 5.5. Notificarea către ANSPDCP (în cel mult 72 de ore de la T0)

5.5.1. Notificarea se transmite Autorității Naționale de Supraveghere a Prelucrării Datelor cu Caracter Personal (B-dul G-ral. Gheorghe Magheru 28-30, Sector 1, cod poștal 010336, București; www.dataprotection.ro) folosind formularul tipizat aprobat prin Decizia ANSPDCP nr. 128/2018, depus prin funcția „Depunere notificare online” din secțiunea „Notificare Breșă RGPD” a site-ului ANSPDCP. Înainte de transmitere, coordonatorul verifică pe site-ul ANSPDCP modalitatea de depunere în vigoare la acea dată.

5.5.2. Potrivit art. 33 alin. (3) RGPD, notificarea cel puțin:

a) descrie caracterul încălcării securității datelor cu caracter personal, inclusiv, acolo unde este posibil, categoriile și numărul aproximativ al persoanelor vizate în cauză, precum și categoriile și numărul aproximativ al înregistrărilor de date cu caracter personal în cauză;

b) comunică numele și datele de contact ale responsabilului cu protecția datelor sau un alt punct de contact de unde se pot obține mai multe informații;

c) descrie consecințele probabile ale încălcării securității datelor cu caracter personal;

d) descrie măsurile luate sau propuse spre a fi luate de operator pentru a remedia problema încălcării securității datelor cu caracter personal, inclusiv, după caz, măsurile pentru atenuarea eventualelor sale efecte negative.

5.5.3. Câmpurile formularului tipizat sunt reluate, pentru pregătire, în anexa 2.

5.5.4. **Notificarea în etape.** Atunci când și în măsura în care nu este posibil să se furnizeze toate informațiile în același timp, acestea se furnizează în mai multe etape, fără întârzieri nejustificate (art. 33 alin. (4) RGPD). Notificarea inițială se transmite în termenul de 72 de ore cu informațiile disponibile, iar completările se transmit ulterior, cu indicarea numărului de înregistrare atribuit de ANSPDCP notificării inițiale.

5.5.5. **Notificarea întârziată.** Dacă notificarea nu este transmisă în termen de 72 de ore, aceasta este însoțită de o explicație motivată pentru întârziere (art. 33 alin. (1) RGPD). Motivele se consemnează și în registru.

5.5.6. Dacă încălcarea afectează persoane vizate din alte state membre, acest lucru se indică în formular (pct. 16), iar echipa analizează, împreună cu consilierul juridic, autoritatea de supraveghere competentă potrivit art. 55 și art. 56 RGPD.

5.5.7. Dovada transmiterii, conținutul notificării și numărul de înregistrare primit se păstrează în dosarul incidentului.

### 5.6. Informarea persoanelor vizate (fără întârzieri nejustificate, în caz de risc ridicat)

5.6.1. Atunci când încălcarea este susceptibilă să genereze un risc ridicat pentru drepturile și libertățile persoanelor fizice, Societatea informează persoanele vizate fără întârzieri nejustificate (art. 34 alin. (1) RGPD), de regulă direct (e-mail, SMS, scrisoare, notificare în contul de utilizator), folosind modelul din anexa 3.

5.6.2. Informarea descrie, într-un limbaj clar și simplu, caracterul încălcării și cuprinde cel puțin informațiile prevăzute la art. 33 alin. (3) lit. (b), (c) și (d) RGPD, precum și recomandări concrete pentru ca persoanele să se poată proteja (de exemplu, schimbarea parolei, vigilență la mesaje de tip phishing, blocarea cardului).

5.6.3. Informarea nu este necesară dacă este îndeplinită oricare dintre condițiile prevăzute la art. 34 alin. (3) RGPD:

a) Societatea a implementat măsuri de protecție tehnice și organizatorice adecvate, aplicate datelor afectate, în special măsuri prin care datele devin neinteligibile oricărei persoane neautorizate să le acceseze, cum ar fi criptarea;

b) Societatea a luat măsuri ulterioare prin care se asigură că riscul ridicat nu mai este susceptibil să se materializeze;

c) informarea ar necesita un efort disproporționat; în această situație, se efectuează în loc o informare publică sau se ia o măsură similară prin care persoanele vizate sunt informate într-un mod la fel de eficace.

5.6.4. Aplicarea oricăreia dintre excepțiile de mai sus se motivează și se documentează în registru. ANSPDCP poate solicita Societății să informeze persoanele vizate (art. 34 alin. (4) RGPD).

### 5.7. Documentarea — registrul încălcărilor (art. 33 alin. (5) RGPD)

5.7.1. Societatea păstrează documente referitoare la **toate** cazurile de încălcare a securității datelor cu caracter personal, inclusiv cele care nu au fost notificate, care cuprind o descriere a situației de fapt, a efectelor acesteia și a măsurilor de remediere întreprinse. Documentarea se face în registrul încălcărilor din anexa 4, completat cu dosarul fiecărui incident.

5.7.2. Pentru fiecare încălcare se consemnează și raționamentul deciziilor luate: motivele nenotificării, motivele unei eventuale întârzieri a notificării, motivele pentru care nu s-au informat persoanele vizate, precum și dovezile informării acestora.

5.7.3. Registrul se pune la dispoziția ANSPDCP la cerere. Termenul de păstrare a registrului și a dosarelor incidentelor este stabilit în Politica și calendarul de retenție a datelor.

### 5.8. Analiza post-incident (în cel mult 30 de zile de la închiderea incidentului)

5.8.1. După închiderea incidentului, echipa de răspuns analizează cauzele, eficiența reacției și măsurile necesare pentru prevenirea repetării, actualizează evaluările de risc și, dacă este cazul, evaluarea impactului asupra protecției datelor, Evidența activităților de prelucrare și măsurile prevăzute la art. 32 RGPD.

5.8.2. Concluziile și măsurile stabilite, cu termene și responsabili, se consemnează în registru.

## 6. Calendarul de acțiune

| Moment | Acțiune | Responsabil |
|---|---|---|
| Imediat după constatare | Raportarea internă a incidentului (anexa 1) | Orice angajat / colaborator |
| În cel mult 24 de ore de la semnalare | Evaluarea preliminară, stabilirea T0, înregistrarea în registru, primele măsuri de limitare | Coordonatorul incidentelor de securitate |
| T0 + cel mult 48 de ore | Finalizarea evaluării riscului și decizia privind notificarea | Echipa de răspuns, conducerea |
| T0 + cel mult 72 de ore | Notificarea către ANSPDCP (dacă este cazul) | Conducerea, coordonatorul |
| Fără întârzieri nejustificate | Informarea persoanelor vizate (în caz de risc ridicat) | Coordonatorul, conducerea |
| Pe măsura obținerii informațiilor | Completarea notificării către ANSPDCP | Coordonatorul |
| În cel mult 30 de zile de la închidere | Analiza post-incident și măsuri corective | Echipa de răspuns |

Termenele interne de 24 și 48 de ore sunt mai stricte decât cele legale și au rolul de a asigura respectarea termenului de 72 de ore prevăzut de art. 33 alin. (1) RGPD.

{% if business.processor %}
## 7. Încălcări privind datele prelucrate de Societate în calitate de persoană împuternicită de operator

7.1. Atunci când Societatea prelucrează date cu caracter personal în numele clienților săi, în calitate de persoană împuternicită de operator, Societatea nu notifică ANSPDCP în locul operatorului, ci înștiințează fiecare operator afectat fără întârzieri nejustificate după ce ia cunoștință de încălcare (art. 33 alin. (2) RGPD), în termenul stabilit în acordul de prelucrare a datelor încheiat cu acesta, și îi acordă asistență potrivit art. 28 alin. (3) lit. (f) RGPD.

7.2. Societatea nu amână înștiințarea operatorului pentru a evalua riscul; evaluarea riscului este responsabilitatea operatorului. Informațiile se transmit în etape, pe măsură ce devin disponibile.

7.3. Înștiințarea cuprinde cel puțin: o descriere a caracterului încălcării (inclusiv, acolo unde este posibil, categoriile de persoane vizate, numărul aproximativ de persoane vizate și de înregistrări de date în cauză), coordonatele unui punct de contact de unde se pot obține mai multe informații, consecințele probabile ale încălcării și măsurile luate sau propuse pentru remedierea încălcării și atenuarea efectelor negative.
{% endif %}

## 8. Alte notificări care pot fi necesare

8.1. Pe lângă obligațiile prevăzute de RGPD, echipa de răspuns analizează, împreună cu consilierul juridic, dacă incidentul impune și alte notificări, de exemplu:

- sesizarea organelor de urmărire penală, în cazul unor fapte de acces ilegal la sisteme informatice, fraudă sau șantaj;
- notificarea Directoratului Național de Securitate Cibernetică (DNSC), dacă Societatea este entitate esențială sau importantă în sensul cadrului legal național de transpunere a Directivei (UE) 2022/2555 (NIS2);
- notificarea prevăzută de Legea nr. 506/2004 și de Regulamentul (UE) nr. 611/2013, dacă Societatea este furnizor de servicii de comunicații electronice destinate publicului;
- informarea băncilor, a procesatorilor de plăți sau a asigurătorilor, potrivit contractelor încheiate.

8.2. Aceste notificări nu înlocuiesc notificarea către ANSPDCP prevăzută de art. 33 RGPD.

## 9. Confidențialitate și comunicare

9.1. Informațiile despre incident sunt confidențiale și se comunică numai persoanelor care au nevoie să le cunoască pentru gestionarea incidentului.

9.2. Orice comunicare publică sau către presă se face numai cu aprobarea conducerii Societății și se corelează cu notificarea către ANSPDCP și cu informarea persoanelor vizate.

## 10. Instruire, testare și revizuire

10.1. Angajații și colaboratorii sunt instruiți cu privire la prezenta procedură la angajare și periodic, cel puțin o dată pe an.

10.2. Procedura se testează periodic printr-un exercițiu de simulare, iar rezultatele se consemnează.

10.3. Procedura se revizuiește cel puțin o dată pe an, precum și după orice încălcare semnificativă sau modificare relevantă a legislației ori a orientărilor ANSPDCP sau CEPD.

---

## Anexa 1 — Formular intern de raportare a unui incident

| Rubrică | Se completează |
|---|---|
| Numele și funcția persoanei care raportează | |
| Data și ora raportării | |
| Data și ora (estimată) a producerii incidentului | |
| Data și ora constatării incidentului | |
| Cum a fost constatat incidentul | |
| Descrierea incidentului (ce s-a întâmplat, unde, sistemele sau documentele implicate) | |
| Tipul de date posibil afectate (de exemplu: date de contact, date de plată, parole, date privind sănătatea) | |
| Persoanele posibil afectate (clienți, angajați, alte categorii) și numărul estimat | |
| Este incidentul încă în desfășurare? | Da / Nu / Nu știu |
| Măsuri luate deja | |
| Alte persoane informate până în prezent | |

## Anexa 2 — Lista de verificare a informațiilor pentru notificarea către ANSPDCP

Rubricile de mai jos corespund formularului tipizat aprobat prin Decizia ANSPDCP nr. 128/2018.

**Secțiunea 1 — Identificarea operatorului și informații inițiale**

| Nr. | Rubrica din formular | Informația pregătită |
|---|---|---|
| 1 | Denumirea operatorului; sector privat / sector public; CIF/CUI | {{ company.legal_name }}; sector privat; {{ company.cui }} |
| 2 | Identitatea și datele de contact ale responsabilului cu protecția datelor sau ale unui alt punct de contact (nume și prenume, telefon, e-mail, adresă de corespondență) | {% if dpo.appointed %}{{ dpo.name }}, {{ dpo.email }}{% else %}{{ security.incident_contact }}, {{ contact.privacy_email }}{% endif %}, {{ contact.phone }}, {{ contact.address }} |
| 3 | Notificare nouă sau completare a notificării nr. … (numărul de înregistrare din registrul general al autorității) | |
| 4.1 | Data și ora incidentului (dacă se cunosc; se poate face o estimare) | |
| 4.2 | Data și ora depistării incidentului | |
| 5 | Caracterul încălcării (confidențialitate / integritate / disponibilitate) | |
| 6 | Natura și conținutul datelor cu caracter personal în cauză | |
| 7 | Măsurile tehnice și organizatorice aplicate (sau care urmează a fi aplicate) de către operator | |
| 8 | Utilizarea relevantă a altor operatori (dacă este cazul) | |

**Secțiunea 2 — Informații suplimentare**

| Nr. | Rubrica din formular | Informația pregătită |
|---|---|---|
| 9 | Rezumatul incidentului care a generat încălcarea (inclusiv localizarea fizică a încălcării și suporturile de stocare implicate) | |
| 10 | Numărul persoanelor fizice vizate (estimare, după caz) | |
| 11 | Eventualele consecințe și efecte adverse (riscuri) pentru persoanele fizice vizate | |
| 12 | Măsurile tehnice și organizatorice luate de operator în scopul atenuării eventualelor efecte negative | |
| 13 | Conținutul informării persoanelor vizate sau motivele pentru care nu s-a făcut informarea | |
| 14 | Mijloacele de comunicare utilizate pentru transmiterea informărilor | |
| 15 | Numărul persoanelor fizice vizate informate | |
| 16 | Încălcarea implică persoane vizate din alte state membre? | Da / Nu |
| 17 | Notificarea altor autorități naționale competente (dacă da, care) | Da / Nu |

## Anexa 3 — Model de informare a persoanelor vizate (art. 34 RGPD)

> **Subiect: Informare privind un incident de securitate care vă afectează datele cu caracter personal**
>
> Stimată doamnă / Stimate domn,
>
> Vă informăm că la data de [data] {{ company.legal_name }} a constatat un incident de securitate care a afectat datele dumneavoastră cu caracter personal.
>
> **Ce s-a întâmplat:** [descriere pe scurt, într-un limbaj clar și simplu, a incidentului și a momentului producerii lui].
>
> **Ce date sunt afectate:** [categoriile de date, de exemplu: nume, adresă de e-mail, număr de telefon, istoricul comenzilor].
>
> **Care sunt consecințele probabile:** [de exemplu: risc de primire a unor mesaje de tip phishing, risc de utilizare frauduloasă a contului].
>
> **Ce măsuri am luat:** [măsurile de limitare și remediere, de exemplu: blocarea accesului neautorizat, resetarea parolelor, notificarea Autorității Naționale de Supraveghere a Prelucrării Datelor cu Caracter Personal].
>
> **Ce vă recomandăm să faceți:** [recomandări concrete, de exemplu: schimbați parola contului și a oricărui alt cont în care ați folosit aceeași parolă, activați autentificarea în doi pași, nu accesați linkuri din mesaje nesolicitate care par să provină de la noi].
>
> Pentru informații suplimentare ne puteți contacta la {% if dpo.appointed %}{{ dpo.email }} (responsabilul cu protecția datelor, {{ dpo.name }}){% else %}{{ contact.privacy_email }}{% endif %} sau la telefon {{ contact.phone }}.
>
> Aveți dreptul de a depune o plângere la Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (www.dataprotection.ro).
>
> Cu stimă,
> {{ company.legal_name }}

## Anexa 4 — Registrul încălcărilor securității datelor cu caracter personal (art. 33 alin. (5) RGPD)

Registrul se ține în format electronic, cu un rând pentru fiecare incident și cu trimitere la dosarul complet al incidentului.

| Rubrică | Conținut |
|---|---|
| Nr. de identificare al incidentului | |
| Data și ora semnalării; sursa semnalării | |
| Data și ora producerii (estimate) | |
| Data și ora luării la cunoștință (T0) | |
| Descrierea situației de fapt și cauzele | |
| Tipul încălcării (confidențialitate / integritate / disponibilitate) | |
| Sistemele, suporturile și locațiile implicate | |
| Categoriile și numărul aproximativ de persoane vizate | |
| Categoriile și numărul aproximativ de înregistrări de date | |
| Persoana împuternicită implicată (dacă este cazul) | |
| Efectele și consecințele probabile | |
| Evaluarea riscului (puțin probabil / risc / risc ridicat) și motivarea | |
| Măsuri de limitare și de remediere luate | |
| Notificat ANSPDCP? Data și ora; nr. de înregistrare; completări | |
| Motivele nenotificării sau ale notificării întârziate (dacă este cazul) | |
| Persoanele vizate informate? Data, mijlocul, numărul de persoane | |
| Motivele neinformării persoanelor vizate (art. 34 alin. (3) RGPD), dacă este cazul | |
| Alte autorități notificate | |
| Măsuri de prevenire stabilite (responsabil, termen) | |
| Data închiderii incidentului; aprobat de | |

---

Aprobat pentru {{ company.legal_name }}

{{ company.representative }}

Data: {{ doc.effective_date }}
