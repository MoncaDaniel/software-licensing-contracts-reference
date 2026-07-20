"""Regulatory reference data for contract drafting/negotiation. Reference
material only -- not legal interpretation.

Citations verified against EUR-Lex and legislative tracking sources as of
July 2026. Where a widely-circulated internal brief for this project cited
different regulation numbers, dates, or a fabricated deadline, the
discrepancy and the corrected figure are noted inline.
"""

from .models import ContractContext

# ---------------------------------------------------------------------------
# CORRECTED vs. common misstatements seen in internal drafts:
#   - CRA is Regulation (EU) 2024/2847 (NOT 2024/2599 -- not a real citation).
#     It is not simply "live since Sept 2024" -- obligations are staggered.
#   - EU Data Act is Regulation (EU) 2023/2854 (NOT 2024/2897). Its GENERAL
#     applicability began 12 Sept 2025 -- already in force for ~10-11 months
#     as of mid-2026, not "2 months away." The 12 Sept 2026 date is a
#     narrower, later obligation (connected-product design-for-access).
#   - There is no AI Act deadline on "Aug 13, 2026." The nearest real
#     milestone was the original 2 Aug 2026 date for standalone high-risk
#     (Annex III) systems -- which a May 2026 Digital Omnibus political
#     agreement defers to 2 Dec 2027 (formal adoption pending as of writing).
# ---------------------------------------------------------------------------

CRA_ID = "Regulation (EU) 2024/2847 -- Cyber Resilience Act"
CRA_NOTE = (
    "Vulnerability/incident reporting obligations apply from 11 Sept 2026; "
    "essential requirements and conformity assessment apply from 11 Dec 2027. "
    "Not a single 'live since 2024' obligation."
)

NIS2_ID = "Directive (EU) 2022/2555 -- NIS2"
NIS2_NOTE = (
    "A directive, not a regulation -- binding only via each Member State's "
    "national transposition law (transposition deadline was 17 Oct 2024). "
    "Verify transposition status per jurisdiction before citing it as directly "
    "enforceable in a contract recital."
)

DATA_ACT_ID = "Regulation (EU) 2023/2854 -- EU Data Act"
DATA_ACT_NOTE = (
    "General applicability (data access/portability rights) began 12 Sept "
    "2025 -- already in force, not an upcoming deadline. The narrower "
    "connected-product 'access by design' obligation applies from 12 Sept "
    "2026. These are two different deadlines; contracts silent on data "
    "access are already behind the first one, not early on the second."
)

AI_ACT_ID = "Regulation (EU) 2024/1689 -- EU AI Act"
AI_ACT_NOTE = (
    "Prohibited practices apply since 2 Feb 2025. High-risk obligations were "
    "originally due 2 Aug 2026 (standalone, Annex III) / 2 Aug 2027 (embedded "
    "safety components, Annex I), but a May 2026 Digital Omnibus political "
    "agreement defers these to 2 Dec 2027 / 2 Aug 2028 respectively -- "
    "reconfirm formal OJ adoption status before citing either date as final. "
    "There is no separate 'Aug 13, 2026' AI Act deadline."
)


class RegulatoryReference:
    """Reference lookups used by the contract-requirement generators."""

    def get_applicable_regulations(self, context: ContractContext) -> list:
        regs = []
        is_digital_product = context.software_type in ("Critical Infrastructure", "AI-enabled", "SaaS") or (
            context.licensing_model in ("SaaS", "Subscription")
        )

        if is_digital_product or context.contract_type in ("Vendor", "Customer"):
            regs.append(CRA_ID)
            regs.append(f"  -> {CRA_NOTE}")

        is_critical = context.software_type == "Critical Infrastructure" or context.customer_type == "Critical Infrastructure"
        if is_critical:
            regs.append(NIS2_ID)
            regs.append(f"  -> {NIS2_NOTE}")

        if context.handles_industrial_data:
            regs.append(DATA_ACT_ID)
            regs.append(f"  -> {DATA_ACT_NOTE}")

        if context.has_ai:
            regs.append(AI_ACT_ID)
            regs.append(f"  -> {AI_ACT_NOTE}")

        return regs

    def get_timeline_warnings(self, context: ContractContext) -> list:
        """Urgent, date-specific warnings worth surfacing prominently in a
        report. Distinct from get_applicable_regulations: this is about
        *when* to act, not *whether* a regulation applies."""
        warnings = []

        is_saas_context = context.licensing_model == "SaaS" or context.software_type == "SaaS"
        if context.handles_industrial_data and is_saas_context:
            warnings.append(
                "EU Data Act: general data-access/portability applicability began 12 Sept "
                "2025 -- if this contract doesn't already address it, treat that as overdue, "
                "not upcoming. The connected-product 'access by design' obligation applies "
                "from 12 Sept 2026; add or confirm data-access clauses now."
            )

        if context.has_ai:
            warnings.append(
                "EU AI Act: if this software includes a high-risk AI component, confirm "
                "current status of the 2026 Digital Omnibus before relying on any specific "
                "high-risk compliance date -- the deadline has moved once already (from "
                "2 Aug 2026 toward 2 Dec 2027 for standalone systems) and formal adoption "
                "should be reconfirmed."
            )

        return warnings
