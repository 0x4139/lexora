---
slug: cookie-policy
title: Politica de cookie-uri
inventory_ids: ["051", "054", "055", "057", "059", "060", "121"]
document_type: public
legal_basis:
  - "Legea nr. 506/2004 art. 4 alin. (5), (5^1)-(5^6), (6) — forma consolidată în vigoare de la 22.11.2026 (modificată prin Legea nr. 219/2026)"
  - "Legea nr. 506/2004 art. 13 alin. (1) lit. i) și alin. (2) — sancțiuni"
  - "Directiva 2002/58/CE art. 5 alin. (3)"
  - "Regulamentul (UE) 2016/679 (GDPR) art. 4 pct. 11, art. 6 alin. (1) lit. a), art. 7, art. 13, art. 26"
  - "Orientările CEPD 2/2023 privind domeniul de aplicare tehnic al art. 5 alin. (3) din Directiva 2002/58/CE (v2.0, 7.10.2024)"
  - "Orientările CEPD 05/2020 privind consimțământul"
sources:
  - url: https://legislatie.just.ro/Public/DetaliiDocument/56973
    retrieved: 2026-12-21
    used_for: textul consolidat al art. 4 alin. (5)-(6) și art. 13 din Legea nr. 506/2004 (consolidare 22.11.2026)
  - url: https://legislatie.just.ro/Public/DetaliiDocument/316363
    retrieved: 2026-12-21
    used_for: Legea nr. 219/2026 — cerințele privind bannerul (refuz la primul nivel, interdicția căsuțelor prebifate, retragere la fel de simplă, dovada consimțământului) și termenul de conformare de 120 de zile
  - url: https://www.edpb.europa.eu/system/files/2025-02/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_ro.pdf
    retrieved: 2026-12-21
    used_for: definiția tehnologiilor similare (pixeli, linkuri de urmărire, stocare locală, identificatori unici, urmărire bazată pe IP)
  - url: https://www.edpb.europa.eu/system/files/documents/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf
    retrieved: 2026-12-21
    used_for: practicile interzise ale bannerelor (fără buton de refuz, căsuțe prebifate, culori/contrast înșelătoare, interes legitim invocat, cookie-uri clasificate greșit ca esențiale) și mecanismul de retragere
  - url: https://europa.eu/youreurope/business/dealing-with-customers/data-protection/online-privacy/index_ro.htm
    retrieved: 2026-12-21
    used_for: formularea în limba română a categoriilor de cookie-uri exceptate și a celor care necesită consimțământ
  - url: https://commission.europa.eu/cookies-policy_ro
    retrieved: 2026-12-21
    used_for: definițiile cookie-urilor (de sesiune/persistente, originale/terți) și structura tabelelor
  - url: https://www.pluxee.ro/sites/g/files/jclxxe416/files/2026-02/Politica%20de%20cookies%20publicata%20pe%2005.07.2024.pdf
    retrieved: 2026-12-21
    used_for: model românesc de structură pe categorii și descrierea pixelilor și SDK-urilor
  - reference: "Private lawyer-drafted reference documents supplied by the project owner (October–November 2026)"
    used_for: "instrumentele care nu folosesc cookie-uri, închiderea bannerului echivalentă cu refuzul, durata păstrării dovezii consimțământului, alegerea separată pe fiecare browser și dispozitiv, stocarea locală, cookie-urile pe site-urile clienților (servicii de tip platformă) și legăturile către site-urile Partenerilor"
last_legal_check: 2026-12-21
---

# Politica de cookie-uri

**Versiunea:** {{ doc.version }}
**Data intrării în vigoare:** {{ doc.effective_date }}

Prezenta Politică de cookie-uri („Politica”) explică modul în care **{{ company.legal_name }}** („noi”) utilizează module cookie și tehnologii similare pe site-ul **{{ site.url }}** („Site-ul”), în ce scopuri, cine are acces la informațiile colectate și cum vă puteți exprima, modifica sau retrage oricând opțiunile. Politica reprezintă informarea prevăzută la art. 4 alin. (5) lit. b) din Legea nr. 506/2004 privind prelucrarea datelor cu caracter personal și protecția vieții private în sectorul comunicațiilor electronice, cu modificările și completările ulterioare, și se completează cu [Politica de confidențialitate]({{ links.privacy_policy }}), în care găsiți informațiile generale despre prelucrarea datelor cu caracter personal.
{% if business.processor %}

Politica se aplică Site-ului și conturilor de utilizator ale serviciilor noastre. Ea **nu se aplică site-urilor sau serviciilor pe care clienții noștri le construiesc ori le operează prin intermediul serviciilor noastre**: pentru acestea, fiecare client răspunde de cookie-urile și tehnologiile similare folosite, de informarea vizitatorilor săi și de obținerea consimțământului acestora atunci când legea îl cere, iar noi acționăm, după caz, ca persoană împuternicită a clientului.
{% endif %}

## 1. Cine suntem

Site-ul este administrat de **{{ company.legal_name }}**, cu sediul social în {{ company.address }}, înregistrată la Registrul Comerțului sub nr. {{ company.reg_com }}, CUI {{ company.cui }}. Pentru orice întrebare privind această Politică ne puteți scrie la **{{ contact.privacy_email | default(contact.email) }}**{% if dpo.appointed %} sau responsabilului cu protecția datelor, la **{{ dpo.email }}**{% endif %}.

## 2. Ce sunt modulele cookie și tehnologiile similare

Un **modul cookie** („cookie”) este un fișier text de mici dimensiuni pe care un site îl stochează în browserul sau pe dispozitivul dumneavoastră (calculator, telefon, tabletă) atunci când îl vizitați și pe care îl poate citi la vizitele ulterioare. Modulele cookie permit, de exemplu, păstrarea produselor în coșul de cumpărături, menținerea sesiunii după autentificare, reținerea preferințelor sau realizarea de statistici.

În funcție de durata de viață, modulele cookie pot fi:

- **de sesiune** — se șterg automat la închiderea browserului;
- **persistente** — rămân pe dispozitiv până la data de expirare stabilită sau până când le ștergeți.

În funcție de cine le plasează, modulele cookie pot fi:

- **proprii (primare)** — plasate de Site și care pot fi citite numai de acesta;
- **ale terților** — plasate de alte entități ale căror servicii sunt integrate în Site (de exemplu, furnizori de statistici, rețele de publicitate sau rețele sociale).

Pe lângă modulele cookie, pot fi utilizate și **tehnologii similare**, cărora li se aplică aceleași reguli, întrucât presupun stocarea de informații sau obținerea accesului la informații stocate în echipamentul dumneavoastră terminal: stocarea locală a browserului (local storage, session storage, IndexedDB), pixeli de urmărire (imagini invizibile încorporate în pagini sau în e-mailuri), linkuri care conțin identificatori de urmărire, kituri de dezvoltare software (SDK) în aplicațiile mobile, scripturi care citesc caracteristicile dispozitivului (amprentare digitală — „fingerprinting”) sau identificatori unici. În această Politică, termenul „cookie-uri” desemnează atât modulele cookie, cât și aceste tehnologii similare.

## 3. Când avem nevoie de consimțământul dumneavoastră

Potrivit art. 4 alin. (5) din Legea nr. 506/2004, stocarea de informații sau obținerea accesului la informațiile stocate în echipamentul dumneavoastră terminal este permisă numai dacă v-ați exprimat acordul, după ce ați primit informații clare și complete, expuse într-un limbaj ușor de înțeles, despre scopul acestor operațiuni și despre modalitatea de retragere a acordului.

**Nu este necesar consimțământul** pentru cookie-urile utilizate (art. 4 alin. (6) din Legea nr. 506/2004):

- exclusiv în scopul transmiterii unei comunicări printr-o rețea de comunicații electronice; sau
- care sunt strict necesare pentru furnizarea unui serviciu solicitat în mod expres de dumneavoastră (de exemplu, coșul de cumpărături, autentificarea în cont, securitatea, reținerea opțiunilor exprimate în bannerul de cookie-uri).

**Toate celelalte cookie-uri** — de preferințe, de statistică și de marketing — sunt activate **numai după ce v-ați exprimat consimțământul** și numai pentru categoriile pe care le-ați acceptat. Până la exprimarea unei opțiuni, Site-ul folosește exclusiv cookie-uri strict necesare. Nu invocăm interesul legitim ca temei pentru plasarea sau citirea cookie-urilor care necesită consimțământ.

Atunci când prin cookie-uri sunt colectate date cu caracter personal, prelucrarea ulterioară a acestora se face potrivit Regulamentului (UE) 2016/679 (GDPR), pe baza consimțământului dumneavoastră (art. 6 alin. (1) lit. a) din GDPR), cu excepția cookie-urilor strict necesare, pentru care temeiul este executarea serviciului solicitat sau interesul nostru legitim de a asigura funcționarea și securitatea Site-ului (art. 6 alin. (1) lit. b) și f) din GDPR).

## 4. Cum vă exprimați și cum vă gestionați consimțământul

La prima vizită pe Site vi se afișează un banner de cookie-uri{% if consent.manager %}, administrat prin platforma de gestionare a consimțământului {{ consent.manager }}{% endif %}. Bannerul funcționează astfel:

- **la primul nivel** al bannerului aveți la dispoziție, una lângă alta și prezentate la fel de vizibil, opțiunile **„Accept toate”** și **„Refuz toate”**, precum și opțiunea **„Setări”** (configurarea detaliată a preferințelor);
- în **„Setări”** puteți accepta sau refuza separat fiecare categorie de cookie-uri care necesită consimțământ; **nicio categorie nu este bifată sau activată implicit**, cu excepția cookie-urilor strict necesare, care nu pot fi dezactivate;
- refuzul este la fel de simplu ca acceptarea; dacă refuzați cookie-urile, puteți utiliza în continuare Site-ul, cu excepția funcționalităților care depind în mod obiectiv de categoria refuzată (de exemplu, un videoclip integrat de pe o platformă terță);
- închiderea bannerului fără a face o alegere nu este considerată consimțământ și echivalează cu refuzul: în acest caz plasăm numai cookie-urile strict necesare.

**Durata opțiunii.** Vă reținem opțiunea (acceptare sau refuz) timp de **{{ consent.validity }}**, după care vă vom solicita din nou să vă exprimați opțiunea. Vă vom solicita din nou consimțământul și mai devreme, dacă adăugăm noi scopuri sau noi parteneri pentru care este necesar acordul dumneavoastră.

**Retragerea sau modificarea consimțământului.** Vă puteți retrage consimțământul sau vă puteți modifica opțiunile **în orice moment**, la fel de simplu cum le-ați exprimat, prin {{ consent.withdraw_method }}. Retragerea consimțământului nu afectează legalitatea prelucrării efectuate înainte de retragere. După retragere, nu vom mai plasa și nu vom mai citi cookie-urile din categoriile respective și vom șterge, în măsura în care este posibil din punct de vedere tehnic, cookie-urile proprii deja plasate; pentru ștergerea cookie-urilor terților deja stocate puteți folosi și setările browserului (secțiunea 7).

**Dovada consimțământului.** Potrivit art. 4 alin. (5^6) din Legea nr. 506/2004 și art. 7 alin. (1) din GDPR, păstrăm o evidență a opțiunilor exprimate: un identificator aleatoriu al consimțământului, care nu vă identifică direct, data și ora, categoriile acceptate sau refuzate, versiunea bannerului afișat și pagina pe care a fost exprimată opțiunea. Păstrăm această evidență {{ consent.proof_retention | default("pe durata termenului general de prescripție de 3 ani") }} de la exprimarea opțiunii, în temeiul interesului nostru legitim de a putea dovedi consimțământul sau refuzul, și nu o folosim în alt scop.

Opțiunea se exprimă separat pentru fiecare browser și pentru fiecare dispozitiv pe care îl folosiți pentru a accesa Site-ul.

## 5. Cookie-urile pe care le folosim

Mai jos sunt prezentate, pe categorii, cookie-urile și tehnologiile similare utilizate pe Site, cu indicarea furnizorului, a scopului și a duratei de stocare. Lista este actualizată periodic; versiunea cea mai recentă este disponibilă oricând și în setările bannerului de cookie-uri.

{% if not cookies %}
[DE COMPLETAT: inventarul cookie-urilor (denumire, furnizor, scop, categorie, durată)]
{% endif %}

### Cookie-uri strict necesare

Aceste cookie-uri sunt indispensabile pentru funcționarea Site-ului și pentru furnizarea serviciilor pe care le solicitați în mod expres (de exemplu, navigarea între pagini, securitatea, autentificarea, coșul de cumpărături, reținerea opțiunilor privind cookie-urile). Sunt exceptate de la obligația de a obține consimțământul (art. 4 alin. (6) lit. b) din Legea nr. 506/2004) și nu pot fi dezactivate din banner. Le puteți bloca din setările browserului, dar unele părți ale Site-ului nu vor mai funcționa corect.

| Denumire | Furnizor | Scop | Durată |
|---|---|---|---|
{% for c in cookies -%}
{% if c.category == "necesare" -%}
| {{ c.name }} | {{ c.provider }} | {{ c.purpose }} | {{ c.duration }} |
{% endif -%}
{% endfor %}

{% if consent.has_preferences %}
### Cookie-uri de preferințe

Aceste cookie-uri permit Site-ului să rețină alegerile dumneavoastră (de exemplu, limba, regiunea, moneda sau alte setări de afișare) și să ofere funcționalități îmbunătățite. Sunt utilizate **numai cu consimțământul dumneavoastră**. Dacă le refuzați, va trebui să vă exprimați din nou preferințele la fiecare vizită.

| Denumire | Furnizor | Scop | Durată |
|---|---|---|---|
{% for c in cookies -%}
{% if c.category == "preferințe" -%}
| {{ c.name }} | {{ c.provider }} | {{ c.purpose }} | {{ c.duration }} |
{% endif -%}
{% endfor %}
{% endif %}

{% if consent.has_statistics %}
### Cookie-uri de statistică (analiză)

Aceste cookie-uri ne ajută să înțelegem modul în care vizitatorii utilizează Site-ul — de exemplu, numărul de vizitatori, paginile cele mai accesate, sursa traficului, durata vizitei sau eventualele erori — pentru a îmbunătăți conținutul și funcționarea Site-ului. Sunt utilizate **numai cu consimțământul dumneavoastră**. Dacă le refuzați, vizita dumneavoastră nu va fi inclusă în statisticile noastre.

| Denumire | Furnizor | Scop | Durată |
|---|---|---|---|
{% for c in cookies -%}
{% if c.category == "statistici" -%}
| {{ c.name }} | {{ c.provider }} | {{ c.purpose }} | {{ c.duration }} |
{% endif -%}
{% endfor %}
{% endif %}

{% if consent.has_marketing %}
### Cookie-uri de marketing (publicitate)

Aceste cookie-uri și tehnologii similare (inclusiv pixeli de urmărire ai rețelelor sociale și ai platformelor de publicitate) sunt plasate de noi sau de partenerii noștri de publicitate pentru a vă afișa, pe Site și pe alte site-uri sau rețele sociale, reclame relevante pentru interesele dumneavoastră, pentru a limita numărul de afișări ale aceleiași reclame, pentru a crea audiențe publicitare și pentru a măsura eficiența campaniilor. Ele pot identifica în mod unic browserul sau dispozitivul dumneavoastră și pot fi folosite pentru crearea unui profil al intereselor dumneavoastră. Sunt utilizate **numai cu consimțământul dumneavoastră**. Dacă le refuzați, veți vedea în continuare reclame, dar acestea nu vor fi personalizate pe baza activității dumneavoastră pe Site.

| Denumire | Furnizor | Scop | Durată |
|---|---|---|---|
{% for c in cookies -%}
{% if c.category == "marketing" -%}
| {{ c.name }} | {{ c.provider }} | {{ c.purpose }} | {{ c.duration }} |
{% endif -%}
{% endfor %}
{% endif %}

{% if cookieless_tools %}
### Instrumente care nu folosesc cookie-uri

Următoarele instrumente funcționează, potrivit configurării noastre, fără a plasa cookie-uri și fără a stoca informații în browserul dumneavoastră. Datele cu caracter personal pe care le prelucrează sunt descrise în [Politica de confidențialitate]({{ links.privacy_policy }}).

| Instrument | Furnizor | Scop | Date prelucrate |
|---|---|---|---|
{% for t in cookieless_tools -%}
| {{ t.name }} | {{ t.provider | default(company.legal_name) }} | {{ t.purpose }} | {{ t.data }} |
{% endfor %}

Dacă un astfel de instrument ar ajunge să stocheze informații în dispozitivul dumneavoastră sau să acceseze informații stocate în acesta, altele decât cele strict necesare, îl vom folosi numai cu consimțământul dumneavoastră și vom actualiza prezenta Politică.
{% endif %}

## 6. Cookie-urile terților

Unele dintre cookie-urile de mai sus pot fi plasate și citite de terți ale căror servicii sunt integrate în Site (furnizorii indicați în coloana „Furnizor” care nu sunt {{ company.legal_name }}). Acești terți pot utiliza informațiile colectate, în general, pentru furnizarea serviciului către noi și, în anumite cazuri, în scopuri proprii, precum îmbunătățirea serviciilor lor sau personalizarea publicității pe care o afișează pe alte site-uri. Pentru prelucrările efectuate în scopuri proprii, terții acționează ca operatori independenți, iar pentru colectarea și transmiterea datelor prin instrumentele lor integrate în Site putem avea calitatea de operatori asociați (art. 26 din GDPR). Vă recomandăm să consultați politicile de confidențialitate ale acestor terți.

{% if transfers.outside_eea %}
Unii dintre acești terți pot transfera datele în afara Spațiului Economic European. Informații despre aceste transferuri și despre garanțiile aplicabile găsiți în secțiunea privind transferurile din [Politica de confidențialitate]({{ links.privacy_policy }}).
{% endif %}

Puteți împiedica accesul terților la informațiile stocate în dispozitivul dumneavoastră prin refuzul categoriilor respective în bannerul de cookie-uri și, suplimentar, prin setările browserului, conform secțiunii 7.
{% if business.marketplace %}

Partenerii prezentați pe Site nu pot plasa cookie-uri prin intermediul Site-ului. Atunci când accesați o legătură către site-ul unui Partener, se aplică politica de cookie-uri a site-ului respectiv.
{% endif %}

## 7. Cum puteți șterge sau bloca cookie-urile din browser

Pe lângă opțiunile din bannerul nostru, puteți folosi setările browserului pentru a vedea, a șterge sau a bloca cookie-urile, inclusiv pe cele ale terților. Instrucțiunile pentru cele mai utilizate browsere sunt disponibile la:

- Google Chrome: [support.google.com/chrome/answer/95647](https://support.google.com/chrome/answer/95647?hl=ro)
- Mozilla Firefox: [support.mozilla.org/kb/clear-cookies-and-site-data-firefox](https://support.mozilla.org/kb/clear-cookies-and-site-data-firefox)
- Apple Safari: [support.apple.com/ro-ro/guide/safari/sfri11471/mac](https://support.apple.com/ro-ro/guide/safari/sfri11471/mac)
- Microsoft Edge: [support.microsoft.com/ro-ro/edge/manage-cookies-in-microsoft-edge-view-allow-block-delete-and-use](https://support.microsoft.com/ro-ro/edge/manage-cookies-in-microsoft-edge-view-allow-block-delete-and-use)

Pe dispozitivele mobile, opțiunile se găsesc de regulă în meniul de setări al browserului sau al sistemului de operare (de exemplu, setările de confidențialitate și de publicitate). Informațiile păstrate în stocarea locală a browserului rămân în dispozitiv până când le ștergeți din setările acestuia. Vă rugăm să rețineți că ștergerea cookie-urilor șterge și opțiunea exprimată în bannerul nostru, astfel că acesta vă va fi afișat din nou, iar blocarea tuturor cookie-urilor poate face ca unele funcționalități ale Site-ului să nu mai fie disponibile.

{% if consent.has_statistics or consent.has_marketing %}
Unii furnizori de servicii de statistică și de publicitate pun la dispoziție și mecanisme proprii de dezactivare, descrise în politicile lor de confidențialitate (de exemplu, extensia de browser pentru dezactivarea Google Analytics: [tools.google.com/dlpage/gaoptout](https://tools.google.com/dlpage/gaoptout?hl=ro)).
{% endif %}
{% if consent.has_marketing %}
Informații suplimentare despre publicitatea comportamentală și instrumente de gestionare a preferințelor publicitare pentru numeroase rețele de publicitate găsiți la [www.youronlinechoices.com/ro](https://www.youronlinechoices.com/ro/).
{% endif %}

## 8. Datele dumneavoastră cu caracter personal și drepturile pe care le aveți

În măsura în care informațiile colectate prin cookie-uri constituie date cu caracter personal (de exemplu, identificatori online sau adresa IP), beneficiați de toate drepturile prevăzute de GDPR: dreptul de acces, la rectificare, la ștergere, la restricționarea prelucrării, la portabilitatea datelor, dreptul de opoziție, dreptul de a vă retrage consimțământul în orice moment și dreptul de a nu face obiectul unei decizii bazate exclusiv pe prelucrarea automată. Detalii despre aceste drepturi, despre destinatarii datelor și despre perioadele de păstrare găsiți în [Politica de confidențialitate]({{ links.privacy_policy }}). Ne puteți contacta în acest scop la **{{ contact.privacy_email | default(contact.email) }}**.

Dacă considerați că drepturile dumneavoastră au fost încălcate, aveți dreptul de a depune o plângere la **Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP)**, B-dul G-ral. Gheorghe Magheru nr. 28-30, sector 1, cod poștal 010336, București, e-mail: anspdcp@dataprotection.ro, telefon: +40.318.059.211, site: [www.dataprotection.ro](https://www.dataprotection.ro).

## 9. Modificarea Politicii

Actualizăm această Politică ori de câte ori modificăm cookie-urile utilizate sau scopurile acestora ori atunci când se modifică legislația aplicabilă. Versiunea în vigoare este publicată permanent pe Site, cu indicarea datei intrării în vigoare. Dacă modificările presupun noi scopuri sau noi terți pentru care este necesar consimțământul, vă vom solicita din nou acordul prin bannerul de cookie-uri.

*Ultima actualizare: {{ doc.effective_date }} · Versiunea {{ doc.version }}*
