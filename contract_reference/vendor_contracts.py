"""Part A: your organization as BUYER, evaluating a vendor's contract before
acquiring software (contract_type == "Vendor" -- see models.py docstring).

Note on a source inconsistency this module resolves: an early draft of this
tool's spec checked `context.licensing_model` for the Data Act trigger in
this module, but the buying-path questionnaire only ever sets
`software_type` (Enterprise / Critical Infrastructure / AI-enabled / SaaS),
never `licensing_model` (that field belongs to the selling path in
customer_contracts.py). This module checks `software_type == "SaaS"`
instead, which is what the buying-path questionnaire actually populates.
"""

from typing import List

from .contract_clauses_db import get_sample_language
from .models import ContractContext, ContractRequirement
from .regulatory_reference import RegulatoryReference


def _requirement(
    category: str,
    clause_name: str,
    description: str,
    why_required: str,
    negotiation_difficulty: str,
    typical_push_back: str,
    when_critical: str,
) -> ContractRequirement:
    samples = get_sample_language(clause_name)
    return ContractRequirement(
        category=category,
        clause_name=clause_name,
        description=description,
        sample_language=samples[0] if samples else "No sample language on file for this clause.",
        why_required=why_required,
        negotiation_difficulty=negotiation_difficulty,
        typical_push_back=typical_push_back,
        when_critical=when_critical,
    )


class VendorContractEvaluator:
    """Identifies contract clauses a buying organization should require,
    negotiate, or flag when evaluating a vendor's software contract."""

    def __init__(self):
        self._reg = RegulatoryReference()

    def evaluate_vendor_contract(self, context: ContractContext) -> List[ContractRequirement]:
        requirements: List[ContractRequirement] = []

        requirements.append(
            _requirement(
                category="Standard",
                clause_name="License Grant",
                description="Defines what your organization can and cannot do with the software.",
                why_required="Baseline of every software license agreement.",
                negotiation_difficulty="Medium",
                typical_push_back="Vendor wants to limit modification, reverse engineering, or reuse.",
                when_critical="Always",
            )
        )

        requirements.append(
            _requirement(
                category="CRA",
                clause_name="Security-by-Design Warranty",
                description="Vendor warrants the product was designed with security-by-design.",
                why_required=(
                    "Regulation (EU) 2024/2847 (CRA) requires security-by-design for products "
                    "with digital elements, on a staggered timeline (see regulatory_reference.py)."
                ),
                negotiation_difficulty="Hard",
                typical_push_back="Vendor resists broad security warranties over liability exposure.",
                when_critical="Always (CRA obligations are staggered but the risk exists today)",
            )
        )

        requirements.append(
            _requirement(
                category="CRA",
                clause_name="Vulnerability Disclosure Timeline",
                description="Vendor commits to a defined vulnerability disclosure/remediation timeline.",
                why_required="CRA requires timely vulnerability handling and reporting once its reporting duties apply (11 Sept 2026).",
                negotiation_difficulty="Medium",
                typical_push_back="Vendor wants longer disclosure timelines.",
                when_critical="Always (security-critical, independent of exact CRA phase-in date)",
            )
        )

        is_critical = context.software_type == "Critical Infrastructure"

        if is_critical:
            requirements.append(
                _requirement(
                    category="NIS2",
                    clause_name="Audit Rights",
                    description="Your organization (or your own OES/IE customers) can audit the vendor's security controls.",
                    why_required="Directive (EU) 2022/2555 (NIS2) requires Essential/Important Entities to manage supply-chain risk, which in practice means auditing key suppliers.",
                    negotiation_difficulty="Hard",
                    typical_push_back="Vendor resists granting audit access over confidentiality concerns.",
                    when_critical="Always (for critical infrastructure software)",
                )
            )
            requirements.append(
                _requirement(
                    category="NIS2",
                    clause_name="Incident Reporting (72-hour)",
                    description="Vendor commits to prompt incident notification aligned with your own NIS2 reporting duties.",
                    why_required="NIS2 imposes staged incident-reporting duties (24h early warning / 72h notification / 1 month final report) on Essential/Important Entities, who need their suppliers to report fast enough to comply.",
                    negotiation_difficulty="Medium",
                    typical_push_back="Vendor wants to limit liability or negotiate a longer timeline.",
                    when_critical="For critical infrastructure software",
                )
            )

        if context.handles_industrial_data and context.software_type == "SaaS":
            requirements.append(
                _requirement(
                    category="Data Act",
                    clause_name="Data Access Rights",
                    description="Your organization can request and access all of its industrial data held by the vendor.",
                    why_required="EU Data Act (Regulation (EU) 2023/2854) general applicability began 12 Sept 2025 -- this should already be in the contract, not pending.",
                    negotiation_difficulty="Hard",
                    typical_push_back="Vendor wants to limit data access over security/performance concerns.",
                    when_critical="Critical -- Data Act general applicability already in force since Sept 2025",
                )
            )
            requirements.append(
                _requirement(
                    category="Data Act",
                    clause_name="Data Portability (Standard Format)",
                    description="Your organization can export its data in a standard, non-proprietary format.",
                    why_required="Data Act requires portable, machine-readable format for data access; the connected-product 'access by design' obligation adds further weight from 12 Sept 2026.",
                    negotiation_difficulty="Medium",
                    typical_push_back="Vendor may propose a proprietary export format.",
                    when_critical="Critical -- confirm before 12 Sept 2026 design-obligation deadline",
                )
            )

        if context.has_ai and context.software_type in ("Critical Infrastructure", "AI-enabled"):
            requirements.append(
                _requirement(
                    category="AI Act",
                    clause_name="High-Risk AI Disclosure",
                    description="Vendor discloses whether the software uses AI, and its risk-tier classification.",
                    why_required="AI Act (Regulation (EU) 2024/1689) requires risk-tier awareness; high-risk timelines are currently in flux (see regulatory_reference.AI_ACT_NOTE).",
                    negotiation_difficulty="Easy",
                    typical_push_back="Vendor may not have classified risk accurately yet.",
                    when_critical="For AI-enabled or critical-infrastructure software",
                )
            )
            requirements.append(
                _requirement(
                    category="AI Act",
                    clause_name="AI Documentation (Training Data, Testing)",
                    description="Vendor provides training-data summary, testing methodology, and validation results.",
                    why_required="AI Act documentation obligations apply to high-risk systems once the applicable transition date is reached.",
                    negotiation_difficulty="Hard",
                    typical_push_back="Vendor claims trade-secret protection over training data details.",
                    when_critical="For high-risk AI systems",
                )
            )

        if is_critical:
            requirements.append(
                _requirement(
                    category="Standard",
                    clause_name="Source Code Escrow",
                    description="Vendor deposits source code in independent escrow, released on defined trigger events.",
                    why_required="Business continuity if the vendor becomes unable to support critical software.",
                    negotiation_difficulty="Hard",
                    typical_push_back="Vendor resists over IP protection concerns and escrow cost.",
                    when_critical="Always (for critical infrastructure software)",
                )
            )

        return requirements
