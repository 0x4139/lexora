# Surse — Acord de prelucrare a datelor (DPA)

Template: `templates/ro/dpa.md` · Inventar: 028 (Data Processing Agreement), 030 (International Data Transfer Agreement — doar ca trimitere), 031 (Standard Contractual Clauses — doar ca trimitere) · Verificat la: 2026-12-21

## Surse consultate

| # | Sursă | URL | Ce s-a preluat |
|---|---|---|---|
| 1 | Decizia de punere în aplicare (UE) 2021/915 a Comisiei din 4 iunie 2021 privind clauzele contractuale standard dintre operatori și persoanele împuternicite de operatori (JO L 199, 7.6.2021, p. 18), versiunea **oficială în limba română** | https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32021D0915 (descărcat prin https://publications.europa.eu/resource/celex/32021D0915.RON.xhtml) | Anexa — clauzele 1-10 și anexele I-IV, reproduse **verbatim**. Verificare automată: toate rândurile anexei de peste 50 de caractere se regăsesc identic în template, cu excepția celor 8 rânduri care conțin alegeri de opțiuni (vezi mai jos). |
| 2 | RGPD, text consolidat în limba română | https://publications.europa.eu/resource/celex/02016R0679-20160504.RON.xhtml | Art. 28 alin. (1)-(10), pentru lista de verificare. |
| 3 | CEPD — Orientările 07/2020 privind conceptele de operator și persoană împuternicită (v2.0, RO) | https://www.edpb.europa.eu/system/files/2023-10/edpb_guidelines_202007_controllerprocessor_final_ro.pdf (și https://www.dataprotection.ro/servlet/ViewDocument?id=2486) | Nivelul de detaliu cerut pentru descrierea prelucrării și a măsurilor de securitate; regimul autorizării subcontractanților. |
| 4 | CEPD — Avizul 22/2024 privind anumite obligații în cazul recurgerii la persoane împuternicite și subcontractanți (RO) | https://www.edpb.europa.eu/system/files/2025-05/edpb_opinion_202422_relianceonprocessors-sub-processors_ro.pdf | Operatorul trebuie să aibă la dispoziție informații despre identitatea tuturor subcontractanților din lanț — justifică detalierea anexei IV (nume, adresă, contact, transfer). |
| 5 | CEPD — Orientările 9/2022 (RO), pct. 45-46 | https://www.edpb.europa.eu/system/files/2024-11/edpb_guidelines_202209_personal_data_breach_notification_v2.0_ro.pdf | Recomandarea ca contractul să prevadă notificarea timpurie a operatorului → termen concret în anexa III pct. 2 (`dpa.breach_notice_period`). |
| 6 | Decizia de punere în aplicare (UE) 2021/914 (SCC pentru transferuri internaționale), RO | https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32021D0914 | Trimitere în clauza suplimentară 11.3 și în anexa IV. |
| 7 | Hotărârea Tribunalului UE din 3.9.2025, T-553/23 Latombe/Comisia; recurs C-703/25 P | https://eur-lex.europa.eu/eli/C/2025/6610/oj | Starea cadrului UE-SUA (Data Privacy Framework) — vezi „Aspecte incerte”. |

### Opțiuni alese din textul oficial

- Clauza 1 lit. (a), clauza 8 lit. (c) pct. 4, clauza 9.1 lit. (b) și (c), ultimul paragraf al clauzei 9.2: **OPȚIUNEA 1 — Regulamentul (UE) 2016/679** (operatori privați). Clauza 1 lit. (b) și clauzele 3 și 10 păstrează mențiunile la Regulamentul (UE) 2018/1725 deoarece apar astfel în textul oficial, fără opțiune.
- Clauza 7.7 lit. (a): **opțiunea 1 (autorizație specifică)** sau **opțiunea 2 (autorizație generală)**, după `dpa.subprocessor_authorisation`; perioada „[A SE SPECIFICA PERIOADA]” = `dpa.subprocessor_notice_period`.
- Clauza 9.1 lit. (a): textul oficial conține alternativa „dacă este cazul / (cu excepția cazului în care … nu este susceptibilă să genereze un risc …)”; s-a ales a doua variantă, mai precisă.
- Clauza 5 (opțională, aderarea unor părți noi): **inclusă**.
- Textul oficial conține la clauza 8 lit. (c) formularea „În plus față obligația” (lipsește „de”); a fost păstrată neschimbată, conform clauzei 2 (caracterul invariabil).
- Secțiunea IV (clauze suplimentare) este adăugată de noi în temeiul clauzei 2 lit. (b): durată, instrucțiuni, transferuri, costuri, răspundere, lege aplicabilă, comunicări. **Aceasta nu face parte din textul Comisiei** și trebuie revizuită juridic, în special clauza de răspundere 11.5 (nu poate limita răspunderea față de persoanele vizate).

### Rolul Societății (comutator `business.processor`)

- `business.processor = true` (ex. SaaS B2B): Societatea este **persoana împuternicită**, iar clientul (`counterparty.*`) este operatorul; anexa III se completează din `security.measures`, anexa IV din `processors[]` (subcontractanții Societății).
- `business.processor = false`: Societatea este **operatorul**, iar furnizorul (`counterparty.*`) este persoana împuternicită; anexele III și IV se completează din `counterparty.security_measures` și `counterparty.subprocessors`. În practică, furnizorii mari impun propriul DPA — template-ul servește atunci ca listă de verificare.

## Lista de verificare a elementelor obligatorii (art. 28 RGPD)

| Element | Temei | Unde în template |
|---|---|---|
| Obiectul și durata prelucrării | art. 28 alin. (3) | Anexa II („Durata prelucrării”), clauza 7.3, clauza 11.1 |
| Natura și scopul prelucrării | art. 28 alin. (3) | Anexa II, clauza 7.2 |
| Tipul de date și categoriile de persoane vizate | art. 28 alin. (3) | Anexa II |
| Obligațiile și drepturile operatorului | art. 28 alin. (3) | Clauzele 7.1, 7.6, 10 |
| Prelucrare numai pe bază de instrucțiuni documentate, inclusiv pentru transferuri | art. 28 alin. (3) lit. (a) | Clauzele 7.1, 7.8, 11.2 |
| Confidențialitatea personalului | art. 28 alin. (3) lit. (b) | Clauza 7.4 lit. (b) |
| Măsuri de securitate (art. 32) | art. 28 alin. (3) lit. (c) | Clauza 7.4 lit. (a), anexa III |
| Condiții pentru subcontractanți (autorizare, aceleași obligații, răspundere) | art. 28 alin. (2), (3) lit. (d), (4) | Clauza 7.7, anexa IV |
| Asistență pentru cererile persoanelor vizate | art. 28 alin. (3) lit. (e) | Clauza 8 lit. (a)-(b), anexa III pct. 2 |
| Asistență pentru art. 32-36 (securitate, încălcări, EIPD, consultare prealabilă) | art. 28 alin. (3) lit. (f) | Clauzele 8 lit. (c), 9, anexa III |
| Ștergerea sau returnarea datelor la final | art. 28 alin. (3) lit. (g) | Clauza 10 lit. (d) |
| Informații pentru demonstrarea conformității și audituri | art. 28 alin. (3) lit. (h) | Clauza 7.6 |
| Informarea operatorului despre instrucțiuni ilegale | art. 28 alin. (3) al doilea paragraf | Clauza 7.1 lit. (b) |
| Formă scrisă, inclusiv electronică | art. 28 alin. (9) | Forma documentului; semnături |
| Înștiințarea operatorului despre încălcări fără întârzieri nejustificate | art. 33 alin. (2) | Clauza 9.2, anexa III pct. 2 |

## Când sunt necesare și SCC pentru transferuri internaționale (Decizia (UE) 2021/914)

Clauza 1 lit. (f) din Decizia 2021/915 precizează că aceste clauze **nu asigură, prin ele însele**, respectarea capitolului V RGPD. Sunt necesare, în plus, clauzele contractuale standard aprobate prin **Decizia de punere în aplicare (UE) 2021/914** (sau alt mecanism din capitolul V) atunci când:

1. persoana împuternicită sau un subcontractant al acesteia este stabilit/prelucrează date într-o **țară terță fără decizie de adecvare** (art. 45) — se folosește modulul 2 (operator → persoană împuternicită) sau modulul 3 (persoană împuternicită → persoană împuternicită) din SCC 2021/914, însoțit de o evaluare a impactului transferului (inventar 032);
2. destinatarul din SUA **nu este certificat** în cadrul EU-U.S. Data Privacy Framework (Decizia de punere în aplicare (UE) 2023/1795); pentru destinatarii certificați, transferul se bazează pe decizia de adecvare;
3. **excepție:** potrivit Deciziei 2021/914 (considerentul 7) și documentului de întrebări și răspunsuri al Comisiei, SCC 2021/914 nu sunt concepute pentru importatorii care sunt ei înșiși supuși RGPD în temeiul art. 3 alin. (2). Comisia a anunțat un set separat de SCC pentru această situație; **la data verificării nu am găsit dovada adoptării lui** (ultima sursă secundară găsită: neadoptat la mai 2026).

În cazurile de mai sus, SCC 2021/914 se încheie ca document separat (sau ca anexă) — template-ul DPA nu le include. Pentru modulele 2 și 3, SCC 2021/914 sunt concepute să acopere și cerințele art. 28 alin. (3) și (4) RGPD, astfel încât, pentru un furnizor dintr-o țară terță, pot înlocui prezentul DPA (de verificat de jurist pe textul deciziei, inclusiv considerentul relevant).

## Modificări recente și aspecte incerte (necesită revizuire juridică)

1. **Data Privacy Framework.** Tribunalul UE a respins acțiunea în anulare (T-553/23 Latombe, 3.9.2025); recursul C-703/25 P este pendinte la CJUE la data verificării. Dacă CJUE anulează decizia de adecvare, toate rândurile `processors[]` cu `transfer_mechanism` „DPF” devin neconforme.
2. **Noile SCC pentru importatorii supuși art. 3 alin. (2)** — neadoptate la data ultimei surse găsite; de verificat pe pagina Comisiei.
3. **Omnibus IV / Digital Omnibus** — nu modifică art. 28 în variantele raportate; nu au fost verificate pe textul oficial.
4. **Câmpurile între paranteze drepte** din anexa I („[identitatea și datele de contact …]”) sunt titluri din textul oficial al Comisiei, nu placeholdere.
5. **Răspundere și lege aplicabilă** (secțiunea IV) — redactate de noi; trebuie corelate cu Contractul principal și revizuite.
6. **Termenul de notificare a încălcărilor** (`dpa.breach_notice_period`) — RGPD nu fixează o valoare; în practică se negociază 24-72 de ore.
