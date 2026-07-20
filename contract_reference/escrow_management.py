"""Part C: escrow guidance -- whether it's needed, how to structure it, and
what it costs.

MARKET-HEURISTIC DISCLAIMER: the cost estimates and adoption-rate figures in
this module (e.g. "$5K-20K/year", "critical-infrastructure buyers commonly
expect escrow") are commonly cited industry rules of thumb, not verified
statistics from a cited source. Unlike the regulatory citations in
regulatory_reference.py, these numbers have not been checked against a
primary source and will vary by vendor size, escrow agent, and product
complexity -- treat them as a starting planning assumption, not a fact to
cite externally.
"""

from .models import ContractContext, EscrowAssessment

MARKET_HEURISTIC_NOTE = (
    "Cost and adoption figures below are commonly cited industry rules of thumb, "
    "not verified statistics -- confirm current pricing with an escrow agent and "
    "current customer expectations directly."
)

_ESCROW_OPTIONS_TEXT = """
ESCROW AGENT OPTIONS

1. Dedicated escrow service (e.g. Escrow.com or a similar established provider)
   Typical cost: roughly $5K-15K per software product per year (market heuristic, unverified)
   Pros: Established, customer-recognized, standardized process
   Cons: Release process typically takes 1-3+ weeks, not immediate

2. Law firm with an escrow practice
   Typical cost: roughly $8K-20K per product per year, plus hourly fees for disputes (market heuristic, unverified)
   Pros: Legal expertise built into the release-dispute process
   Cons: More expensive; some customers prefer a dedicated escrow service instead

3. In-house / vendor-held escrow (NOT RECOMMENDED)
   Typical cost: minimal upfront
   Pros: Full control, no third-party fees
   Cons: Customers generally don't trust vendor-held escrow -- it defeats the purpose
   of having an independent trigger for release

WHAT TYPICALLY GOES INTO ESCROW
  - Source code (latest released version)
  - Build scripts and build environment configuration
  - Technical/maintenance documentation
  - Database schemas, where applicable
  NOT typically included: credentials, API keys, or genuine trade secrets
  unrelated to compiling/maintaining the deposited version

COMMON RELEASE TRIGGERS
  - Vendor bankruptcy or insolvency filing
  - Material breach (e.g. sustained failure to provide contracted support)
  - Abandonment (commonly defined as 6-12+ months without updates or support,
    exact threshold should be negotiated and defined in the agreement)
  NOT typically valid triggers on their own:
  - A single missed support ticket (absent a documented pattern)
  - A vendor price increase (a commercial dispute, not an escrow trigger)

TYPICAL TIMELINE
  - Verification: recipient confirms the deposited materials actually build/run
  - Release: commonly 7-30 days after a trigger is confirmed, depending on
    the escrow agreement's dispute-resolution terms
  - Ongoing responsibility: deposits must be kept current with each material
    release, or the escrow becomes stale and less useful
""".strip()


class EscrowManagement:
    """Escrow-need assessment and educational reference on options."""

    def assess_escrow_need(self, context: ContractContext) -> EscrowAssessment:
        if context.contract_type == "Vendor":
            # Buying: does your organization need escrow FROM the vendor?
            if context.software_type == "Critical Infrastructure":
                return EscrowAssessment(
                    needed=True,
                    reason=(
                        "Critical-infrastructure software: vendor failure could disrupt "
                        "safety-relevant operations, so business continuity assurance is "
                        "warranted."
                    ),
                    escrow_type="Source Code + Build Scripts + Documentation",
                    estimated_annual_cost=15000,
                    release_conditions=[
                        "Vendor bankruptcy or insolvency",
                        "Vendor breach (sustained failure to provide contracted support)",
                        "Vendor abandonment (commonly 6-12+ months without updates, as defined in the agreement)",
                        "Force majeure preventing vendor from continuing operations",
                    ],
                    agent_recommendation="Independent escrow service (e.g. Escrow.com) or a law firm with an escrow practice",
                    third_party_beneficiary=True,
                )
            return EscrowAssessment(
                needed=False,
                reason="Escrow is a business-continuity tool primarily warranted for critical/hard-to-replace software; for standard enterprise software the cost/benefit is usually unfavorable.",
            )

        if context.contract_type == "Customer":
            # Selling: will your customers expect escrow FROM your organization?
            if context.customer_type == "Critical Infrastructure":
                return EscrowAssessment(
                    needed=True,
                    reason=(
                        "Critical-infrastructure customers commonly expect escrow as a "
                        "standard term for safety-relevant software -- budget for it rather "
                        "than treat it as a rare ask."
                    ),
                    escrow_type="Source Code + Build Scripts + Documentation + Build Environment",
                    estimated_annual_cost=12000,
                    release_conditions=[
                        "Your organization's bankruptcy or insolvency",
                        "Material breach (sustained failure to provide contracted support)",
                        "Abandonment (commonly 6-12+ months without updates/support, as defined in the agreement)",
                    ],
                    agent_recommendation="Independent escrow service most customers will readily accept (e.g. Escrow.com)",
                    third_party_beneficiary=True,
                )
            return EscrowAssessment(
                needed=False,
                reason="Standard/SMB customers rarely require escrow by default; offer it selectively if a specific deal calls for it.",
            )

        return EscrowAssessment(needed=False, reason="Escrow need not applicable to this contract context.")

    def explain_escrow_options(self) -> str:
        """Educational reference text on escrow agents, deposits, and triggers."""
        return f"{MARKET_HEURISTIC_NOTE}\n\n{_ESCROW_OPTIONS_TEXT}"
