"""Sample contract language library.

Every string here is an ILLUSTRATIVE STARTING POINT, not vetted legal
language and not a template to paste into a live agreement. Each entry
should read as "here is roughly what this kind of clause says," so a legal
reviewer has a concrete draft to edit rather than a blank page -- not as
something to sign as-is. See DISCLAIMER.md.
"""

from typing import Dict, List

_CLAUSES: Dict[str, List[str]] = {
    "License Grant": [
        "Vendor grants Customer a non-exclusive, non-transferable license to use "
        "the Product solely for Customer's internal business operations, subject "
        "to the terms of this Agreement.",
        "Vendor grants Customer a non-exclusive, perpetual license to install, "
        "execute, and use the Product on Customer's designated systems, "
        "excluding any right to redistribute, sublicense, or create derivative "
        "works absent separate written consent.",
    ],
    "Security-by-Design Warranty": [
        "Vendor warrants that the Product has been designed and developed in "
        "accordance with the essential cybersecurity requirements applicable "
        "under Regulation (EU) 2024/2847 (Cyber Resilience Act), to the extent "
        "such requirements apply to the Product.",
    ],
    "Vulnerability Disclosure Timeline": [
        "Vendor shall notify Customer of any actively exploited vulnerability "
        "affecting the Product within twenty-four (24) hours of Vendor becoming "
        "aware of it, and shall provide a remediation plan within seventy-two "
        "(72) hours.",
    ],
    "Audit Rights": [
        "Vendor shall permit Customer, or an independent auditor designated by "
        "Customer, to audit Vendor's security controls relevant to the Product "
        "upon reasonable notice, no more than once per twelve (12) month "
        "period absent a security incident.",
        "Vendor shall permit Customer and, where Customer is subject to "
        "Directive (EU) 2022/2555 (NIS2) as an Essential or Important Entity, "
        "Customer's competent national authority, to audit Vendor's relevant "
        "security controls and supply-chain risk-management measures.",
    ],
    "Incident Reporting (72-hour)": [
        "Vendor shall notify Customer of any security incident materially "
        "affecting the Product within twenty-four (24) hours of discovery, "
        "with a follow-up report within seventy-two (72) hours, sufficient to "
        "allow Customer to meet its own incident-reporting obligations.",
    ],
    "Data Access Rights": [
        "Vendor shall, upon Customer's request, provide Customer with access "
        "to all data generated through Customer's use of the Product, in a "
        "structured, commonly used, and machine-readable format, without undue "
        "delay and free of charge.",
    ],
    "Data Portability (Standard Format)": [
        "Upon request, Vendor shall export all Customer Data in a "
        "non-proprietary format (e.g. CSV, JSON, or an industry-standard "
        "equivalent) sufficient to allow Customer to migrate to an alternative "
        "provider without undue delay.",
    ],
    "Data Residency": [
        "Vendor shall store and process Customer's industrial/operational data "
        "exclusively within the European Union, except as otherwise agreed in "
        "writing by Customer.",
    ],
    "High-Risk AI Disclosure": [
        "Vendor shall disclose, prior to execution of this Agreement, whether "
        "the Product incorporates any AI system, and if so, Vendor's "
        "good-faith risk-tier classification of that AI system under "
        "Regulation (EU) 2024/1689 (the AI Act).",
    ],
    "AI Documentation (Training Data, Testing)": [
        "For any AI system classified as high-risk, Vendor shall maintain and "
        "make available to Customer technical documentation describing the "
        "AI system's intended purpose, training data sources at a "
        "summary level, testing/validation methodology, and known "
        "limitations, consistent with Vendor's obligations under the AI Act.",
    ],
    "Source Code Escrow": [
        "Vendor shall deposit the Product's source code, build scripts, and "
        "technical documentation necessary to compile and maintain the "
        "Product with an independent escrow agent, and shall update such "
        "deposit within thirty (30) days of each major release.",
    ],
    "Third-Party Beneficiary (Sub-operator)": [
        "Where Customer provides the Product, in whole or part, to its own "
        "downstream operators in furtherance of Customer's regulated "
        "services, such downstream operators shall be entitled to exercise "
        "the audit rights set out in this Agreement as third-party "
        "beneficiaries, subject to reasonable confidentiality safeguards.",
    ],
    "Support Duration": [
        "Vendor shall provide maintenance and support services for the "
        "Product for a minimum of [N] years from the date of delivery, "
        "including security patches for any vulnerability rated High or "
        "Critical under CVSS.",
    ],
    "Update Cadence": [
        "Vendor shall release feature updates on a quarterly cadence and "
        "security patches on an as-needed basis, with Critical-severity "
        "patches released within thirty (30) days of a fix being available.",
    ],
}


def get_sample_language(clause_name: str) -> List[str]:
    """Return all sample language variants for a clause name. Empty list if
    not found -- callers should treat that as 'no example on file,' not as a
    sign the clause is unnecessary."""
    return list(_CLAUSES.get(clause_name, []))


def all_clause_names() -> List[str]:
    return list(_CLAUSES.keys())
