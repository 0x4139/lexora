# Surse — Procedura de gestionare a incidentelor de securitate a datelor

Template: `templates/ro/data-breach-procedure.md` · Inventar: 038 (Data Breach Response Policy), 039 și 202 (Data Breach Register — inclus ca anexa 4) · Verificat la: 2026-12-21

## Surse consultate

| # | Sursă | URL | Ce s-a preluat |
|---|---|---|---|
| 1 | RGPD, text consolidat în limba română (cu Rectificarea JO L 127, 23.5.2018) | https://publications.europa.eu/resource/celex/02016R0679-20160504.RON.xhtml | Definiția art. 4 pct. 12 (citată), art. 33 alin. (1)-(5) și art. 34 alin. (1)-(4), preluate cuvânt cu cuvânt în 5.5.2, 5.6.3. **Atenție:** versiunea originală din JO L 119/2016 în limba română are o eroare la art. 33 alin. (1) („cu excepția cazului în care este susceptibilă să genereze un risc”); textul corect, rectificat, este „este puțin probabil să genereze un risc”. Template-ul folosește textul rectificat. |
| 2 | Decizia ANSPDCP nr. 128 din 22 iunie 2018 (MO nr. 557 din 3 iulie 2018) | https://www.dataprotection.ro/servlet/ViewDocument?id=1516 | Câmpurile formularului tipizat (secțiunea 1: pct. 1-8; secțiunea 2: pct. 9-17), reluate integral în anexa 2. Textul deciziei prevedea transmiterea formularului semnat electronic la brese@dataprotection.ro. |
| 3 | ANSPDCP — pagina „Notificare Breșă RGPD” | https://www.dataprotection.ro/?page=pagina_formular_679 | Modalitatea actuală: buton „Depunere notificare online” (formulare/formularBresaGdpr.do). Pagina nu mai menționează e-mailul și nici semnătura electronică. |
| 4 | ANSPDCP — Contact | https://www.dataprotection.ro/?page=contact&lang=ro | Adresa autorității (B-dul G-ral. Gheorghe Magheru 28-30, Sector 1, cod poștal 010336, București). |
| 5 | CEPD — Orientările 9/2022 privind notificarea încălcării securității datelor, v2.0 (adoptate la 28.3.2023), RO | https://www.edpb.europa.eu/system/files/2024-11/edpb_guidelines_202209_personal_data_breach_notification_v2.0_ro.pdf | Tipurile de încălcări (pct. 17), „luarea la cunoștință” (pct. 31-37), obligațiile persoanei împuternicite (pct. 44-46), notificarea în etape, factorii de evaluare a riscului (secțiunea IV.B), documentarea și registrul intern (pct. 121-128 și nota 47 — registrul poate fi integrat în evidența art. 30). |
| 6 | Legiscope — „Model registru încălcări securitate date” (consultanță RO) | https://www.legiscope.com/blog/model-registru-incalcari-securitate-date.html | Rubricile registrului (identificator, semnalare, luare la cunoștință, cronologie, evaluare motivată, autoritate, persoane vizate, remediere, închidere); recomandarea de a păstra referința depunerii la ANSPDCP; distincția față de formularul pentru Legea 506/2004. |
| 7 | Decizia ANSPDCP nr. 184/2014 | https://www.dataprotection.ro/servlet/ViewDocument?id=1099 | Doar pentru delimitare: formularul separat pentru furnizorii de comunicații electronice (Legea 506/2004, Regulamentul (UE) nr. 611/2013) — menționat în secțiunea 8. |
| 8 | Surse privind NIS2 în România (CMS, Clifford Chance Badea, Legea 124/2025) | https://cms.law/en/rou/legal-updates/romania-expands-scope-of-nis2-implementation · https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2025/12/cc-badea-client-briefing-navigating-nis2.pdf | OUG nr. 155/2024 (MO nr. 1332/31.12.2024), aprobată cu modificări prin Legea nr. 124/2025; notificarea incidentelor semnificative la DNSC: avertizare timpurie 24 h, notificare 72 h, raport final 1 lună. Menționat generic în 8.1 (fără termene), pentru că se aplică doar entităților esențiale/importante. |

## Lista de verificare a elementelor obligatorii

| Element | Temei | Unde în template |
|---|---|---|
| Definiția încălcării securității datelor | RGPD art. 4 pct. 12 | 3.1 |
| Notificarea autorității fără întârzieri nejustificate și, dacă este posibil, în 72 h de la luarea la cunoștință | art. 33 alin. (1) | 5.5, secțiunea 6 |
| Excepția „puțin probabil să genereze un risc” | art. 33 alin. (1) | 5.4.2 |
| Motivarea întârzierii peste 72 h | art. 33 alin. (1) teza a II-a | 5.5.5 |
| Înștiințarea operatorului de către persoana împuternicită fără întârzieri nejustificate | art. 33 alin. (2) | 4.5; secțiunea 7 (dacă `business.processor`) |
| Conținutul minim al notificării (lit. a-d) | art. 33 alin. (3) | 5.5.2; anexa 2 |
| Notificarea în etape | art. 33 alin. (4) | 5.5.4 |
| Documentarea tuturor încălcărilor (fapte, efecte, remediere) | art. 33 alin. (5) | 5.7; anexa 4 |
| Informarea persoanelor vizate în caz de risc ridicat | art. 34 alin. (1) | 5.6.1 |
| Conținutul informării (limbaj clar + art. 33 alin. (3) lit. b-d) | art. 34 alin. (2) | 5.6.2; anexa 3 |
| Excepțiile de la informare | art. 34 alin. (3) lit. a-c | 5.6.3 |
| Puterea ANSPDCP de a cere informarea | art. 34 alin. (4) | 5.6.4 |
| Formularul tipizat național | Decizia ANSPDCP nr. 128/2018 | 5.5.1; anexa 2 |
| Obligația contractuală a persoanei împuternicite de a asista | art. 28 alin. (3) lit. (f) | 4.5 |
| Măsuri de securitate și testare periodică | art. 32 alin. (1) lit. (d) | 5.8, 10.2 |

## Modificări recente și aspecte incerte (necesită revizuire juridică)

1. **Modalitatea de depunere la ANSPDCP.** Decizia 128/2018 prevede trimiterea formularului semnat electronic la brese@dataprotection.ro; pagina actuală a ANSPDCP trimite la un formular online. Template-ul indică formularul online și cere verificarea site-ului la momentul notificării. Dacă formularul online solicită semnătură electronică calificată sau cont, procedura internă trebuie completată (cine deține semnătura).
2. **Digital Omnibus — propunere de modificare a art. 33 RGPD.** Propunerea Comisiei din noiembrie 2025 (pachetul „Digital Omnibus”) prevede, potrivit comentariilor de specialitate, notificarea autorității doar pentru încălcările cu risc ridicat, un termen de 96 de ore și un punct unic de raportare. Consiliul și-a adoptat mandatul la 21.10.2026; Parlamentul nu are poziție. **Nu este în vigoare** — template-ul aplică textul actual (72 h, pragul „risc”). Detaliile propunerii nu au fost verificate pe textul oficial.
3. **Termenele interne** (24 h evaluare preliminară, 48 h decizie, 30 de zile analiză post-incident, 2 zile lucrătoare de transmitere a cererilor) sunt alegeri de bună practică, nu cerințe legale.
4. **Termenul de înștiințare de către persoana împuternicită** nu este fixat de RGPD („fără întârzieri nejustificate”); se stabilește în DPA (`dpa.breach_notice_period`).
5. **Notificarea transfrontalieră.** Template-ul nu detaliază mecanismul ghișeului unic (art. 56); pentru operatori cu sedii în mai multe state membre este necesară analiză separată.
6. **NIS2** — aplicabilitatea OUG 155/2024 și termenele DNSC nu au fost verificate pe textul consolidat; menționate doar generic.
7. Modelul de informare din anexa 3 conține câmpuri între paranteze drepte („[data]”, „[descriere]”) care se completează la momentul incidentului, nu la generare; ele nu sunt placeholdere de profil.
