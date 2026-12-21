# Sources: withdrawal-form (Formular standard de retragere)

Inventory: 068 (Standard Withdrawal Form). Last legal check: 2026-12-21.

## Sources

| URL | Retrieved | What was taken |
|---|---|---|
| https://legislatie.just.ro/Public/DetaliiDocument/158913 | 2026-12-21 | Official text of OUG 34/2014, consolidated version of 27.03.2026. Annex, part B ("Model de formular de retragere") copied verbatim from the HTML source: line-by-line structure, dashes, asterisks and the footnote "(*) A se elimina mențiunea inutilă, după caz." Part B was last amended by OUG 58/2022 (pct. 32), applicable from 28.05.2022. |
| https://legislatie.just.ro/Public/DetaliiDocumentAfis/308474 | 2026-12-21 | OUG 18/2026 (M. Of. nr. 236 din 26.03.2026). Checked that it changes only Annex **part A, pct. 3** (art. II pct. 21). Part B (the form) is unchanged. |
| https://anpc.ro/wp-content/uploads/2026/07/GHID-comert-online-final-06.07.2026.pdf | 2026-12-21 | ANPC "Ghid de bune practici privind piața produselor și serviciilor comercializate online", 2026 edition, pct. 5.2.1. Traders must follow the part B form and must provide it even when they also offer online withdrawal (art. 11 alin. (3)). |
| https://a.storyblok.com/f/153958/x/924cb6fe43/ay_outlet_agb_ro_160626.pdf | 2026-12-21 | Comparison only: a June 2026 commercial version (ABOUT YOU) paraphrases the form ("Ștergeți după caz", "Model de formular de revocare"). We deliberately kept the official wording. |
| https://www.apple.com/legal/internet-services/itunes/ro/rightofwithdrawal-ro.pdf | 2026-12-21 | Comparison only: Apple adds an e-mail field and an order ID field. These are not in the official model, so they are not used here. |

## Official text (OUG 34/2014, Anexa, partea B), for diffing

```
B. Model de formular de retragere
Prezentul formular se trimite înapoi completat doar dacă doriți să vă retrageți din contract.
– Către [aici se introduc numele, adresa fizică și adresa de e-mail ale profesionistului]:
– Vă informez/Vă informăm (*) prin prezenta cu privire la retragerea mea/noastră (*) din contractul referitor la vânzarea următoarelor bunuri (*)/prestarea următoarelor servicii (*)
– Comandate la data (*)/Primite la data (*)
– Numele consumatorului (consumatorilor)
– Adresa consumatorului (consumatorilor)
– Semnătura consumatorului (consumatorilor) (doar în cazul în care acest formular este notificat pe hârtie)
– Data
(*) A se elimina mențiunea inutilă, după caz.
```

Template changes compared with the official text:
1. The bracketed instruction "[aici se introduc numele, adresa fizică și adresa de e-mail ale profesionistului]" is replaced with `{{ company.legal_name }}, {{ company.address }}, {{ contact.complaints_email | default(contact.email) }}`.
2. Dotted fill-in lines were added between items as layout only. No words were added.
3. The heading "B." prefix was removed, and the document title "Formular standard de retragere" was added.

## Mandatory elements checklist

| Element | Legal basis | In template |
|---|---|---|
| The model form is provided to the consumer before the contract | OUG 34/2014 art. 6 alin. (1) lit. h) | Yes. Linked from terms-of-sale and withdrawal-information |
| The form is part of the confirmation on a durable medium (or was sent earlier) | OUG 34/2014 art. 8 alin. (7) lit. a) | Generator/shop responsibility. terms-of-sale says the confirmation e-mail includes the form |
| Form content matches Annex part B | OUG 34/2014 art. 11 alin. (1) lit. a), Anexa partea B | Yes (verbatim) |
| Trader name, geographical address and e-mail are filled in | Anexa partea B, first line | Yes (placeholders) |
| On limited-space media, the form may be supplied after the other information | OUG 34/2014 art. 8 alin. (4) | Not applicable to the template |
| Optional: the form can be completed electronically on the site, with an acknowledgment of receipt on a durable medium | OUG 34/2014 art. 11 alin. (3) | Covered in withdrawal-information |

## Recent legal changes

- **OUG 18/2026** (in force 26.03.2026; art. II pct. 13 applies from 19.06.2026) added art. 11^1, the online withdrawal function ("retrageți-vă din contract aici" / "confirmați retragerea"). It amended Annex part A pct. 3. **It did not amend part B**, so the paper/e-mail form stays mandatory alongside the online function.
- Directive (EU) 2023/2673 inserted art. 11a into Directive 2011/83/EU. Romania transposed it through OUG 18/2026 as art. 11^1 of OUG 34/2014. Transposition is verified against the consolidated text.

## Open points for legal review

- Which address to put in "Către…": the registered office (`company.address`) or a separate returns or correspondence address. The model asks for the trader's "adresa fizică". We used the registered office for certainty. If the shop wants forms posted to a warehouse, consider `contact.address` or `returns.address`.
- Whether shops may add optional fields (order number, e-mail, IBAN for cash-on-delivery refunds). Practice varies (see the Apple example). Adding fields does not seem prohibited, provided they are optional, but this has not been confirmed with ANPC.
