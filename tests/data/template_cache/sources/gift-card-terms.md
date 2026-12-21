# Sources: gift-card-terms (Termeni și condiții privind cardurile cadou)

Test fixture for tests/test_template_cache.py: a shortened example of what the agent writes next to a
run-time template. It is not a researched template and is not bundled.

Inventory: 086 Gift Card Terms. Last legal check: 2026-12-21.

## Sources

| URL | Retrieved | What was taken |
|---|---|---|
| https://legislatie.just.ro/Public/DetaliiDocument/175630 | 2026-12-21 | Codul civil art. 1203: unusual standard clauses need express acceptance. |
| https://legislatie.just.ro/Public/DetaliiDocument/88290 | 2026-12-21 | Legea 363/2007 art. 6-7: value, validity and restrictions must be stated clearly. |
| https://legislatie.just.ro/Public/DetaliiDocument/158913 | 2026-12-21 | OUG 34/2014: withdrawal from gift cards bought online. |

## Mandatory-element checklist

| Element | Legal basis | In template |
|---|---|---|
| Issuer identity | Legea 365/2002 art. 5 | Section 1 |
| Value, validity, partial use | Legea 363/2007 art. 6-7 | Section 2 |
| Withdrawal (online purchase) | OUG 34/2014 | Section 4 |

## Open points for legal review

- Whether a validity period shorter than the general limitation period is enforceable for consumers.
- Withdrawal once the card has been partly used.

## New fields

`gift_cards.values`, `gift_cards.validity_months`, `gift_cards.partial_use`, registered in `fields.yaml`.
