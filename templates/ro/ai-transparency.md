---
slug: ai-transparency
title: Notă de transparență privind utilizarea inteligenței artificiale
inventory_ids: ["153", "155", "156", "157", "158", "160"]
document_type: public
legal_basis: ["Regulamentul (UE) 2024/1689 (AI Act) art. 3 pct. 3-4, art. 4, art. 5, art. 50, art. 85, art. 99 alin. (4), art. 113", "Regulamentul (UE) 2026/1744 (Regulamentul omnibus în domeniul digital privind IA) art. 1 pct. 5, 7, 20, 39, 40 și art. 4", "Regulamentul (UE) 2016/679 (GDPR) art. 5, 6, 13, 14, 21, 22, 28, 44-49", "Legea 190/2018", "Legea 8/1996 privind dreptul de autor și drepturile conexe", "OUG 34/2014 art. 6 alin. (1) lit. e^1) (prețuri personalizate prin decizie automatizată)"]
sources:
  - url: http://publications.europa.eu/resource/celex/32024R1689
    retrieved: 2026-12-21
    used_for: "textul oficial în limba română al art. 50 alin. (1)-(6) din AI Act, preluat ca formulare pentru informarea privind interacțiunea cu IA, marcarea conținutului sintetic, deepfake-uri și textele de interes public"
  - url: http://publications.europa.eu/resource/celex/32026R1744
    retrieved: 2026-12-21
    used_for: "verificarea modificărilor aduse prin Regulamentul (UE) 2026/1744 (JO L 24.7.2026, în vigoare din 27.7.2026) — art. 50 nu a fost amânat; perioada de tranziție pentru art. 50 alin. (2) până la 2.12.2026 doar pentru sistemele introduse pe piață înainte de 2.8.2026; noile interdicții de la art. 5 alin. (1) lit. (ba)-(bb) aplicabile de la 2.12.2026; noul art. 4 privind alfabetizarea în domeniul IA"
  - url: https://commission.europa.eu/news-and-media/news/safer-and-more-transparent-ai-2026-08-02_ro
    retrieved: 2026-12-21
    used_for: "formularea Comisiei în limba română privind informarea utilizatorilor (chatbot, agent de IA, avatar), etichetarea vizibilă și setul de pictograme UE pentru conținutul generat de IA"
  - url: https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content
    retrieved: 2026-12-21
    used_for: "Codul de bune practici privind marcarea și etichetarea conținutului generat de IA (final, 10.6.2026; voluntar)"
  - url: https://www.zarinacrm.ro/model-informare-chatbot-ai/
    retrieved: 2026-12-21
    used_for: "exemple românești de mesaje de întâmpinare pentru chatbot, etichetă permanentă, preluare de către un operator uman și secțiune pentru politica de confidențialitate (actualizat noiembrie 2026)"
  - url: https://proton.me/ro/lumo/ai/transparency
    retrieved: 2026-12-21
    used_for: "terminologie românească pentru transparența IA (date de antrenare, limitări, responsabilitate în lanțul de furnizare)"
last_legal_check: 2026-12-21
---

# Notă de transparență privind utilizarea inteligenței artificiale

Versiunea {{ doc.version }}, în vigoare de la {{ doc.effective_date }}.

{{ company.legal_name }} („noi”) folosește sisteme de inteligență artificială („IA”) în anumite funcționalități ale serviciului {{ service.name | default(site.name) }} și ale site-ului {{ site.url }} („Serviciul”). Această notă vă explică, într-un limbaj simplu, unde și cum folosim IA, cum recunoașteți conținutul generat de IA, care sunt limitele acestor sisteme și cum sunt folosite datele dumneavoastră. Ea completează Termenii de utilizare{% if links.terms %} ({{ links.terms }}){% endif %} și Politica de confidențialitate{% if links.privacy_policy %} ({{ links.privacy_policy }}){% endif %}.

Obligațiile de transparență prevăzute la art. 50 din Regulamentul (UE) 2024/1689 privind inteligența artificială („Regulamentul privind IA”) se aplică de la 2 august 2026; Regulamentul (UE) 2026/1744 nu a amânat aceste obligații.

## Unde folosim inteligența artificială

| Funcționalitate | La ce folosește | Model sau furnizor de tehnologie | Rolul nostru |
|---|---|---|---|
{% for s in ai_systems %}| {{ s.name }} | {{ s.purpose }} | {{ s.model_provider }} | {{ s.role }} |
{% else %}| [DE COMPLETAT: ai_systems] | | | |
{% endfor %}

„Furnizor” înseamnă că dezvoltăm sistemul de IA sau îl introducem pe piață sub numele nostru; „implementator” înseamnă că folosim, sub autoritatea noastră, un sistem de IA dezvoltat de altcineva (art. 3 pct. 3 și 4 din Regulamentul privind IA). Nu folosim sisteme de IA pentru practicile interzise de art. 5 din Regulamentul privind IA.

{% if ai.chatbot %}## Când discutați cu un sistem de IA

Asistentul virtual din Serviciul nostru este un program de inteligență artificială, nu o persoană. Vă informăm despre acest lucru clar, cel târziu la prima interacțiune: printr-un mesaj de întâmpinare și printr-o etichetă vizibilă permanent în fereastra de conversație (art. 50 alin. (1) și (5) din Regulamentul privind IA). Mesajul de întâmpinare este:

> „Bună ziua! Sunt asistentul virtual al {{ company.legal_name }}, un program de inteligență artificială, nu o persoană. Vă pot ajuta cu informații despre {{ ai.chatbot_topics | default("serviciile noastre") }}. Răspunsurile sunt generate automat și pot conține erori. Dacă doriți să vorbiți cu un coleg, scrieți «operator». Vă rugăm să nu introduceți în conversație date sensibile (CNP, date de card, date medicale).”

Puteți cere oricând să vorbiți cu o persoană din echipa noastră, scriind „operator” în conversație sau la {{ contact.email }}{% if ai.human_response_time %}; un coleg vă răspunde în {{ ai.human_response_time }}{% endif %}. Asistentul nu poate încheia contracte în numele nostru, nu poate acorda reduceri sau rambursări și nu poate modifica termenii contractuali; informațiile oficiale sunt cele din documentele contractuale și din comunicările echipei noastre.
{% endif %}

{% if ai.generative %}## Conținutul generat sau modificat de IA

Unele funcționalități ale Serviciului generează sau modifică {{ ai.content_types | default("text, imagini, conținut audio sau video") }} („conținut sintetic”). Pentru a vă ajuta să îl recunoașteți:

- conținutul sintetic este marcat într-un format prelucrabil automat, astfel încât să poată fi detectat ca fiind generat sau manipulat artificial, prin {{ ai.marking_method | default("metadate de proveniență (de exemplu, standardul C2PA) și, unde este posibil din punct de vedere tehnic, filigrane digitale invizibile") }} (art. 50 alin. (2) din Regulamentul privind IA);
- în interfața Serviciului, conținutul generat este însoțit de o etichetă vizibilă, de exemplu „Generat cu IA”, sau de pictograma UE pentru conținutul generat de IA;
- vă recomandăm să nu eliminați marcajele și etichetele atunci când publicați sau distribuiți conținutul.

Obligația de marcare nu se aplică funcțiilor care doar asistă la editarea standard (de exemplu, corectarea ortografiei sau reformularea minoră) ori care nu modifică substanțial datele introduse de dumneavoastră sau semantica acestora.

**Responsabilitatea dumneavoastră la publicare.** Dacă folosiți Serviciul pentru a genera sau manipula imagini, conținut audio sau video care seamănă în mod apreciabil cu persoane, obiecte, locuri, entități sau evenimente existente și care ar putea fi percepute în mod fals drept autentice („deepfake-uri”), ori texte publicate pentru a informa publicul cu privire la chestiuni de interes public, devine aplicabilă, în calitatea dumneavoastră de implementator, obligația de a dezvălui că acel conținut a fost generat sau manipulat artificial (art. 50 alin. (4) din Regulamentul privind IA), cu excepțiile prevăzute de lege (de exemplu, operele vădit artistice, satirice sau de ficțiune, pentru care dezvăluirea se face într-un mod care nu împiedică receptarea operei, ori textele supuse unui control editorial uman, pentru care o persoană își asumă responsabilitatea editorială).
{% endif %}

{% if ai.deepfakes or ai.public_interest_text %}## Conținutul publicat de noi

{% if ai.deepfakes %}Atunci când publicăm imagini, conținut audio sau video generate ori manipulate cu IA care constituie deepfake-uri, menționăm clar și vizibil acest lucru, cel târziu la prima expunere.{% endif %}{% if ai.deepfakes and ai.public_interest_text %} {% endif %}{% if ai.public_interest_text %}Atunci când publicăm texte generate sau manipulate cu IA cu scopul de a informa publicul cu privire la chestiuni de interes public, care nu au trecut printr-un proces de revizuire umană sau de control editorial, menționăm că textul a fost generat sau manipulat artificial.{% endif %}
{% endif %}

{% if ai.emotion_or_biometric %}## Recunoașterea emoțiilor și clasificarea biometrică

Serviciul folosește {{ ai.emotion_or_biometric_description }}. Înainte de a fi expus acestui sistem, sunteți informat cu privire la funcționarea lui, iar datele cu caracter personal sunt prelucrate conform GDPR (art. 50 alin. (3) din Regulamentul privind IA). Detaliile privind temeiul juridic al prelucrării, inclusiv în cazul datelor biometrice, se regăsesc în secțiunea privind datele cu caracter personal de mai jos.
{% endif %}

## Limitele sistemelor de IA

Sistemele de IA generează rezultate pe baza unor modele statistice. Chiar dacă le testăm și le monitorizăm, vă rugăm să rețineți că:

- rezultatele pot fi inexacte, incomplete, depășite sau pot conține informații inventate care par plauzibile;
- rezultatele pot reflecta prejudecăți existente în datele pe care au fost antrenate modelele;
- aceeași cerere poate produce rezultate diferite, iar rezultate similare pot fi generate și pentru alți utilizatori;
- rezultatele nu reprezintă consultanță juridică, fiscală, financiară, medicală sau de altă natură profesională și nu înlocuiesc judecata unui specialist.

Vă rugăm să verificați rezultatele înainte de a vă baza pe ele, în special înainte de a lua decizii importante sau de a le publica. {{ ai.human_oversight | default("Echipa noastră monitorizează funcționarea sistemelor de IA, analizează erorile semnalate și poate dezactiva o funcționalitate dacă aceasta nu funcționează corespunzător.") }}{% if business.b2c %} Această secțiune nu limitează drepturile pe care le aveți în calitate de consumator privind conformitatea Serviciului.{% endif %}

## Drepturile asupra datelor introduse și a rezultatelor

Datele, textele și fișierele pe care le introduceți („datele de intrare”) vă aparțin în continuare. În relația dintre dumneavoastră și noi, vă transferăm orice drepturi pe care le-am putea avea asupra rezultatelor generate pe baza datelor dumneavoastră de intrare („rezultatele”), în măsura permisă de lege și cu respectarea Termenilor de utilizare. Vă atragem atenția că, potrivit Legii nr. 8/1996, protecția prin drept de autor presupune o creație intelectuală a unei persoane, astfel încât un rezultat generat exclusiv automat poate să nu fie protejat; de asemenea, sunteți responsabil să verificați că folosirea rezultatelor nu încalcă drepturile altor persoane.

## Datele cu caracter personal în funcționalitățile de IA

{% if ai.personal_data %}Când folosiți funcționalitățile de IA, prelucrăm datele de intrare și rezultatele, care pot conține date cu caracter personal, precum și datele tehnice privind utilizarea funcționalității. Le prelucrăm:

- pentru a vă furniza funcționalitatea solicitată, în temeiul executării contractului (art. 6 alin. (1) lit. b) GDPR);
- pentru securitatea Serviciului, prevenirea abuzurilor și îmbunătățirea calității răspunsurilor, în temeiul interesului nostru legitim (art. 6 alin. (1) lit. f) GDPR), cu dreptul dumneavoastră de a vă opune (art. 21 GDPR).

Furnizorii de tehnologie de IA enumerați în tabelul de mai sus acționează ca persoane împuternicite, pe baza unor contracte încheiate conform art. 28 GDPR, care le interzic să folosească datele dumneavoastră în scopuri proprii.{% if ai.transfers_outside_eea %} Atunci când datele sunt transferate în afara Spațiului Economic European, transferul se realizează pe baza garanțiilor prevăzute la art. 44-49 GDPR, descrise în Politica de confidențialitate.{% endif %} Păstrăm datele de intrare și rezultatele {{ ai.retention | default("pe durata necesară furnizării funcționalității și, ulterior, conform termenelor din Politica de confidențialitate") }}.

{% if ai.trains_on_user_data %}**Antrenarea modelelor.** Putem folosi datele de intrare și rezultatele pentru a îmbunătăți și a antrena modelele de IA ale Serviciului, după pseudonimizarea lor și numai {{ ai.training_basis | default("dacă v-ați exprimat acordul, pe care îl puteți retrage oricând din setările Contului, fără a afecta legalitatea prelucrării anterioare") }}.{% else %}**Antrenarea modelelor.** Nu folosim datele de intrare și rezultatele dumneavoastră pentru a antrena modele de IA și nu permitem furnizorilor noștri de tehnologie să le folosească în acest scop.{% endif %}

{% if automated_decisions.exists %}**Decizii automatizate.** {{ automated_decisions.description }} Aveți dreptul de a obține intervenție umană din partea noastră, de a vă exprima punctul de vedere și de a contesta decizia (art. 22 GDPR), scriind la {{ contact.privacy_email | default(contact.email) }}.{% else %}**Decizii automatizate.** Nu luăm, prin intermediul sistemelor de IA, decizii bazate exclusiv pe prelucrarea automată care să producă efecte juridice asupra dumneavoastră sau să vă afecteze în mod similar într-o măsură semnificativă (art. 22 GDPR).{% endif %}
{% else %}Funcționalitățile de IA ale Serviciului nu sunt concepute pentru a prelucra date cu caracter personal. Vă rugăm să nu introduceți astfel de date în datele de intrare; dacă o faceți, acestea sunt prelucrate conform Politicii de confidențialitate.
{% endif %}

Vă puteți exercita drepturile prevăzute de GDPR (acces, rectificare, ștergere, restricționare, portabilitate, opoziție) scriind la {{ contact.privacy_email | default(contact.email) }}{% if dpo.appointed %} sau responsabilului cu protecția datelor, la {{ dpo.email }}{% endif %}. Aveți dreptul de a depune o plângere la Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP, https://www.dataprotection.ro).

## Întrebări și sesizări

Pentru întrebări sau sesizări privind funcționalitățile de IA, inclusiv pentru a semnala un rezultat eronat, ofensator sau neetichetat, ne puteți scrie la {{ contact.email }}. Răspundem în cel mult 30 de zile. Dacă considerați că am încălcat Regulamentul privind IA, puteți depune o plângere la autoritatea de supraveghere a pieței competentă în România, conform art. 85 din Regulamentul privind IA.
