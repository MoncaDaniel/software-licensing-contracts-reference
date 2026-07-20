"""Part B: your organization as SELLER, drafting a contract to license
software to its own customers (contract_type == "Customer" -- see
models.py docstring).
"""

from typing import List

from .contract_clauses_db import get_sample_language
from .models import ContractContext, ContractRequirement


def _requirement(
    category: str,
    clause_name: str,
    description: str,
    why_required: str,
    negotiation_difficulty: str,
    typical_push_back: str,
    when_critical: str,
    sample_language: str = None,
) -> ContractRequirement:
    if sample_language is None:
        samples = get_sample_language(clause_name)
        sample_language = samples[0] if samples else "N/A"
    return ContractRequirement(
        category=category,
        clause_name=clause_name,
        description=description,
        sample_language=sample_language,
        why_required=why_required,
        negotiation_difficulty=negotiation_difficulty,
        typical_push_back=typical_push_back,
        when_critical=when_critical,
    )


class CustomerContractBuilder:
    """Identifies contract requirements and strategic flags for a selling
    organization structuring how it licenses software to its customers."""

    def build_customer_contract(self, context: ContractContext) -> List[ContractRequirement]:
        requirements: List[ContractRequirement] = []

        if context.licensing_model == "Perpetual":
            requirements.append(
                _requirement(
                    category="Standard",
                    clause_name="Support Duration",
                    description="How long your organization will provide support after purchase.",
                    why_required="Defines post-sale obligations; critical-infrastructure customers typically expect longer support windows than standard enterprise buyers.",
                    negotiation_difficulty="Medium",
                    typical_push_back="Customer wants a longer support period, especially for critical software.",
                    when_critical="Always",
                )
            )
            requirements.append(
                _requirement(
                    category="Strategic",
                    clause_name="Model Suitability: Perpetual",
                    description="🟢 Perpetual, on-premises delivery is generally viable for critical-infrastructure customers.",
                    why_required="On-premises delivery gives the customer direct control over the deployment environment, which is what most critical-infrastructure regulators and buyers expect.",
                    negotiation_difficulty="N/A",
                    typical_push_back="N/A",
                    when_critical="Strategic decision point",
                    sample_language="N/A",
                )
            )

        elif context.licensing_model == "SaaS":
            if context.customer_type == "Critical Infrastructure":
                requirements.append(
                    _requirement(
                        category="Strategic",
                        clause_name="Model Suitability: SaaS for Critical Infrastructure",
                        description=(
                            "🔴 SaaS is frequently rejected outright by critical-infrastructure "
                            "customers and their regulators, and should be treated as a major "
                            "strategic red flag for this segment -- not a settled option."
                        ),
                        why_required=(
                            "Critical-infrastructure buyers and their regulators commonly require "
                            "on-premises or tightly constrained hosting for control and resilience "
                            "reasons. SaaS is not universally prohibited, but proceeding with it "
                            "requires a specific justification (e.g. sovereign/dedicated hosting, "
                            "relevant certifications, contractual data-residency guarantees) agreed "
                            "with the customer before commercial commitments are made."
                        ),
                        negotiation_difficulty="N/A",
                        typical_push_back="This is frequently a customer/regulator constraint, not a point your organization controls unilaterally.",
                        when_critical="Critical -- validate this strategic choice before proceeding",
                        sample_language="N/A",
                    )
                )

            if context.handles_industrial_data:
                requirements.append(
                    _requirement(
                        category="Data Act",
                        clause_name="Data Access Rights",
                        description="Customer can request and export the industrial data your platform generates on their behalf.",
                        why_required=(
                            "EU Data Act general applicability began 12 Sept 2025 -- if this "
                            "clause isn't already in your SaaS contracts, that's already overdue, "
                            "and the narrower connected-product design obligation follows on "
                            "12 Sept 2026."
                        ),
                        negotiation_difficulty="Hard",
                        typical_push_back="You may want to negotiate reasonable limits (rate limits, format, frequency) rather than unlimited access.",
                        when_critical="Critical -- add or confirm this clause now",
                    )
                )
                requirements.append(
                    _requirement(
                        category="Data Act",
                        clause_name="Data Residency",
                        description="Industrial data resides within an agreed jurisdiction (commonly the EU for OES customers).",
                        why_required="NIS2-regulated (OES/IE) customers frequently require EU data residency as part of their own supply-chain risk management.",
                        negotiation_difficulty="Hard",
                        typical_push_back="Global infrastructure may make strict single-region residency costly.",
                        when_critical="For critical-infrastructure customers",
                    )
                )

        elif context.licensing_model == "Subscription":
            requirements.append(
                _requirement(
                    category="Standard",
                    clause_name="Update Cadence",
                    description="How frequently your organization releases feature and security updates.",
                    why_required="Customers need a predictable update schedule to plan their own change management.",
                    negotiation_difficulty="Medium",
                    typical_push_back="Customer wants more frequent security patches than your standard cadence.",
                    when_critical="Always",
                )
            )
            requirements.append(
                _requirement(
                    category="Strategic",
                    clause_name="Model Suitability: Subscription",
                    description="🟢 Subscription (on-premises with regular updates) is generally viable for critical-infrastructure customers.",
                    why_required="Balances customer control over the deployment environment with a maintained update relationship.",
                    negotiation_difficulty="N/A",
                    typical_push_back="N/A",
                    when_critical="Strategic decision point",
                    sample_language="N/A",
                )
            )

        if context.customer_type == "Critical Infrastructure":
            requirements.append(
                _requirement(
                    category="NIS2",
                    clause_name="Audit Rights (OES Requirement)",
                    description="Customer (or their regulator) can audit your organization's relevant security controls.",
                    why_required="NIS2-regulated customers must be able to assess supply-chain risk from their suppliers -- expect this to be requested, not a concession.",
                    negotiation_difficulty="Easy",
                    typical_push_back="Typically none -- critical-infrastructure customers expect this by default.",
                    when_critical="Always (for critical-infrastructure customers)",
                )
            )
            requirements.append(
                _requirement(
                    category="NIS2",
                    clause_name="Third-Party Beneficiary (Sub-operator)",
                    description="Your customer's own downstream operators may need audit rights too.",
                    why_required="Where your customer is itself a supplier into a regulated operator's supply chain, that operator may need visibility further down the chain.",
                    negotiation_difficulty="Medium",
                    typical_push_back="Your organization may want to limit this to the direct customer relationship only.",
                    when_critical="For critical-infrastructure supply chains",
                )
            )
            requirements.append(
                _requirement(
                    category="Standard",
                    clause_name="Source Code Escrow",
                    description="Critical-infrastructure customers commonly expect escrow as a standard term, not a negotiated extra.",
                    why_required="Business continuity assurance for the customer if your organization becomes unable to support the software.",
                    negotiation_difficulty="Hard",
                    typical_push_back="This is typically a customer requirement your organization needs to plan for, not a point of leverage.",
                    when_critical="Commonly expected for critical-infrastructure customers -- budget for escrow costs accordingly",
                )
            )

        return requirements
