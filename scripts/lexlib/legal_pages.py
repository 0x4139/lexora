"""Existing legal pages detected on a website: the ``legal_page.<type>`` web signals.

The crawler emits one signal per type found, key ``legal_page.<type>``, category
``legal_page``, source ``web``, with one ``url`` evidence per page:

    {"type": "url", "location": "<page url>",
     "detail": {"how": "visited" | "linked", "text": "<link text or page heading>",
                "found_on": "<url of the page holding the link>",   # linked only
                "in_footer": true | false,                          # linked only
                "status": 200,                                      # visited only
                "template": "<bundled template slug>"}}

Only same-site pages count (a link to anpc.ro is not the site's own ANPC page).
Detection is heuristic (link text, URL path, page heading; Romanian and English).

The type names below are a contract: the assessment (issue #3) maps them to
ALREADY_EXISTS through ``template`` / ``inventory_ids``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from lexlib.web_rules import norm


@dataclass(frozen=True)
class LegalPageType:
    template: str  # bundled template slug in templates/ro/
    inventory_ids: tuple[str, ...]
    pattern: re.Pattern[str]  # matched against norm()-ed link text / URL path / page heading
    label: str


LEGAL_PAGE_TYPES: dict[str, LegalPageType] = {
    "privacy_policy": LegalPageType(
        "privacy-policy", ("014",),
        re.compile(r"confidentialitat|privacy|protectia datelor|date (cu caracter )?personale|prelucrarea datelor|"
                   r"\bgdpr\b|data protection"),
        "Politica de confidențialitate / Privacy policy"),
    "cookie_policy": LegalPageType(
        "cookie-policy", ("051",), re.compile(r"\bcookie"), "Politica de cookie-uri / Cookie policy"),
    "terms_of_sale": LegalPageType(
        "terms-of-sale", ("061",),
        re.compile(r"(termeni|conditii)( si conditii)?( generale)? (de|ale|privind) (vanzare|vanzarii|comercializare)|"
                   r"conditii comerciale|terms of sale|sales terms|conditions of sale"),
        "Termeni și condiții de vânzare / Terms of sale"),
    "terms": LegalPageType(
        "terms-and-conditions", ("001", "002"),
        re.compile(r"termeni|\bterms\b|conditii generale|conditii de utilizare|\btos\b|\bt ?c\b"),
        "Termeni și condiții / Terms and conditions"),
    "returns": LegalPageType(
        "returns-refunds", ("066",),
        re.compile(r"\bretur|returnar|\breturns?\b|refund|rambursar"), "Politica de retur / Returns and refunds"),
    "withdrawal": LegalPageType(
        "withdrawal-information", ("067",),  # form (068) and online button (069 / CK-12) are not implied
        re.compile(r"retragere|retrageti va|withdraw|renuntare la (contract|comanda)"),
        "Dreptul de retragere / Right of withdrawal"),
    "shipping": LegalPageType(
        "shipping-delivery", ("065",),
        re.compile(r"\blivrare|livrarii|shipping|\bdelivery\b|transport si livrare"), "Livrare / Shipping and delivery"),
    "warranty": LegalPageType(
        "legal-guarantee", ("071",),  # a commercial warranty (072) is only offered by some sellers
        re.compile(r"garanti|warranty|guarantee"), "Garanție / Warranty"),
    "legal_notice": LegalPageType(
        "legal-notice", ("003", "004"),
        re.compile(r"informatii (legale|despre (companie|firma|societate|comerciant))|date (de identificare|firma|"
                   r"companie|comerciale|societate)|mentiuni legale|legal notice|legal information|impressum|"
                   r"\bimprint\b|company information|despre comerciant"),
        "Informații despre companie / Legal notice"),
    "anpc": LegalPageType(
        "consumer-disputes", ("084", "085"),
        re.compile(r"\banpc\b|protectia consumatorului|solutionarea (alternativa )?a litigiilor|\bsal\b|"
                   r"consumer protection|dispute resolution"),
        "Informații ANPC / SAL"),
    "complaints": LegalPageType(
        "consumer-disputes", ("012", "083"),
        re.compile(r"reclamatii|complaints?\b|sesizari"), "Reclamații / Complaints"),
    "accessibility": LegalPageType(
        "accessibility-statement", ("010", "146"),
        re.compile(r"accesibilitat|accessibility"), "Declarație de accesibilitate / Accessibility statement"),
    "vulnerability_disclosure": LegalPageType(
        "vulnerability-disclosure", ("215",),
        re.compile(r"vulnerability disclosure|responsible disclosure|divulgare responsabila|bug bounty|"
                   r"security policy|politica de securitate"),
        "Divulgarea vulnerabilităților / Vulnerability disclosure"),
}

# A more specific type suppresses the generic one when both match the same text.
_SUPPRESSES = {"terms_of_sale": "terms"}


def classify(*texts: str) -> list[str]:
    """Legal page types matched by any of the texts (link text, URL path, heading)."""
    blob = " | ".join(norm(t) for t in texts if t)
    found = [t for t, spec in LEGAL_PAGE_TYPES.items() if spec.pattern.search(blob)]
    for specific, generic in _SUPPRESSES.items():
        if specific in found and generic in found:
            found.remove(generic)
    return found
