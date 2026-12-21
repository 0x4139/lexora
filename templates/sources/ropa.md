# Surse — Evidența activităților de prelucrare (ROPA)

Template: `templates/ro/ropa.md` · Inventar: 033 (Record of Processing Activities), 203 (Processing Activities Register) · Verificat la: 2026-12-21

## Surse consultate

| # | Sursă | URL | Ce s-a preluat |
|---|---|---|---|
| 1 | RGPD, text consolidat în limba română (include Rectificarea JO L 127, 23.5.2018) | https://publications.europa.eu/resource/celex/02016R0679-20160504.RON.xhtml (echivalent: https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:02016R0679-20160504) | Textul art. 30 alin. (1)-(5); denumirile rubricilor (lit. (a)-(g) și alin. (2) lit. (a)-(d)) sunt reluate cuvânt cu cuvânt în tabele. |
| 2 | ANSPDCP — Întrebări frecvente | https://www.dataprotection.ro/?page=IntrebariFrecvente1 | ANSPDCP **nu a publicat un model oficial** de registru; evidența se ține „atât în scris cât și în format electronic”, iar operatorul alege modalitatea. Lista conținutului minim corespunde art. 30. |
| 3 | ANSPDCP — Ghid orientativ de aplicare a RGPD destinat operatorilor | https://www.dataprotection.ro/servlet/ViewDocument?id=1425 | Confirmă că „cartografierea prelucrărilor” (art. 30) este una dintre obligațiile principale; nu conține model de registru. |
| 4 | CEPD — Orientările 07/2020 privind conceptele de operator și persoană împuternicită (v2.0, RO) | https://www.edpb.europa.eu/system/files/2023-10/edpb_guidelines_202007_controllerprocessor_final_ro.pdf | Delimitarea rolurilor, folosită pentru secțiunea condiționată art. 30 alin. (2) (`business.processor`). |
| 5 | Legiscope — „Model registru evidență prelucrări RGPD” (consultanță RO) | https://www.legiscope.com/blog/model-registru-evidenta-prelucrarilor-rgpd.html | Structura practică a fișei (identificator, versiune, legături interne), recomandarea de a nu copia mecanic modelul operatorului pentru persoana împuternicită, control al modificărilor, revizuire la fiecare furnizor/formular nou. |
| 6 | CEPD — Orientările 01/2022 privind dreptul de acces (v2.1, RO) | https://www.edpb.europa.eu/system/files/documents/2024-04/edpb_guidelines_202201_data_subject_rights_access_v2_ro.pdf | Evidența art. 30 ca sursă pentru informațiile din răspunsul la cererea de acces (pct. 2.5 din template). |
| 7 | ppc.land — „EU ministers clear GDPR records exemption for firms under 1,000 staff” (presă de specialitate) | https://ppc.land/eu-ministers-clear-gdpr-records-exemption-for-firms-under-1-000-staff/ | Stadiul modificării art. 30 alin. (5) prin pachetul Omnibus IV (vezi „Modificări recente”). Sursă secundară. |

## Lista de verificare a elementelor obligatorii

| Element | Temei | Unde în template |
|---|---|---|
| Numele și datele de contact ale operatorului | RGPD art. 30 alin. (1) lit. (a) | Secțiunea 1 |
| Operatorul asociat, după caz | art. 30 alin. (1) lit. (a), art. 26 | Secțiunea 1 (paragraful „Operatori asociați”) |
| Reprezentantul operatorului, după caz | art. 30 alin. (1) lit. (a), art. 27 | Secțiunea 1 („Nu este cazul — operator stabilit în România”) |
| Responsabilul cu protecția datelor, după caz | art. 30 alin. (1) lit. (a), art. 37 | Secțiunea 1 (condiționat `dpo.appointed`) |
| Scopurile prelucrării | art. 30 alin. (1) lit. (b) | 3.1, 3.2 (`purposes[].purpose`) |
| Categoriile de persoane vizate | art. 30 alin. (1) lit. (c) | 3.1, 3.2 (`purposes[].data_subjects` — câmp nou) |
| Categoriile de date cu caracter personal | art. 30 alin. (1) lit. (c) | 3.1, 3.2 (`purposes[].data_categories`) |
| Categoriile de destinatari, inclusiv din țări terțe | art. 30 alin. (1) lit. (d) | 3.3 (`processors[]` + autorități publice) |
| Transferuri către țări terțe, identificarea țării, documentația garanțiilor pentru art. 49 alin. (1) al doilea paragraf | art. 30 alin. (1) lit. (e) | 3.4 |
| Termenele-limită preconizate pentru ștergere | art. 30 alin. (1) lit. (f) | 3.5 (`retention[]`) |
| Descrierea generală a măsurilor de securitate | art. 30 alin. (1) lit. (g), art. 32 alin. (1) | 3.6 (`security.measures` — câmp nou) |
| Evidența persoanei împuternicite: identitatea, operatorii, categoriile de activități, transferuri, măsuri de securitate | art. 30 alin. (2) lit. (a)-(d) | Secțiunea 4 (condiționat `business.processor`, `controllers[]` — câmp nou) |
| Formă scrisă, inclusiv electronică | art. 30 alin. (3) | 2.1 |
| Punerea la dispoziția autorității de supraveghere la cerere | art. 30 alin. (4) | 2.1 și antet |
| (Recomandat) Temeiul juridic per activitate | art. 5 alin. (2), art. 6; nu este cerut expres de art. 30 | 3.1, 3.2 |
| (Recomandat) Istoric al versiunilor | art. 5 alin. (2), art. 24 | Secțiunea 6 |

## Modificări recente și aspecte incerte (necesită revizuire juridică)

1. **Omnibus IV — modificarea art. 30 alin. (5) RGPD (în curs de publicare).** Potrivit surselor secundare (ppc.land, Taylor Wessing — pagina nu a putut fi accesată), Parlamentul European a votat la 24.11.2026, iar Consiliul a adoptat la 11.12.2026 regulamentul „Omnibus IV” (text final PE-CONS 49/26), care ar extinde scutirea de la obligația de a ține evidența la întreprinderile și organizațiile cu **mai puțin de 1 000 de persoane**, cu excepția activităților susceptibile să genereze un **risc ridicat** (art. 35) și a activităților care constituie activitate principală ce impune desemnarea unui RPD; obligația s-ar aplica numai activității de prelucrare care îndeplinește aceste condiții. Intrarea în vigoare: la 20 de zile de la publicarea în JO — **publicarea în JO nu a fost confirmată la 2026-12-21**. Textul oficial și pragul (unele surse menționează 750, pragul din propunerea Comisiei din mai 2025) trebuie verificate pe EUR-Lex. Template-ul nu menționează niciun prag numeric și recomandă ținerea evidenței indiferent de excepție (accountability, art. 5 alin. (2) și art. 24); aceasta rămâne o recomandare de bună practică, nu o obligație, pentru operatorii care vor beneficia de scutire.
2. **Digital Omnibus (propunerea Comisiei din noiembrie 2025)** — modificări mai ample ale RGPD; Consiliul și-a adoptat mandatul la 21.10.2026, Parlamentul nu are încă poziție. **Nu este lege**; nu a fost reflectat în template.
3. **Lipsa unui model ANSPDCP.** Nu există model oficial românesc; structura este construită direct pe art. 30. Dacă ANSPDCP publică un model, template-ul trebuie aliniat.
4. **Legătura destinatari/termene ↔ activitate.** Vocabularul de placeholdere nu leagă `processors[]` și `retention[]` de fiecare `purposes[]`; fișele de activitate trimit la tabelele globale. Pentru un registru detaliat per activitate, ar fi necesare câmpuri suplimentare (ex. `purposes[].recipients`, `purposes[].retention`).
5. **Reprezentantul în UE** este marcat „Nu este cazul” pe premisa că operatorul este o societate stabilită în România (identificată prin CUI la ANAF). Pentru operatori nestabiliți în UE, rândul trebuie completat manual.
