"""Negotiation framework: separates "what a regulation/risk makes necessary"
from "what's actually worth spending negotiating capital on."
"""

from typing import List

from .models import ContractRequirement

TACTICS_TEXT = """
TACTICS WHEN A COUNTERPARTY RESISTS A "REQUIRE" ITEM

1. Point to the underlying regulation or risk driver, not just "our policy."
2. Note what comparable counterparties in the same industry typically accept.
3. Offer to split a cost-bearing item (e.g. escrow fees) rather than dropping it.
4. Propose a compromise on scope or timeline before dropping the clause entirely.
5. For truly critical items, be willing to walk away -- know your alternatives
   before you're in the room.
""".strip()

COST_IMPACT_TEXT = """
COST IMPACT (commonly cited market heuristics, not verified figures --
confirm with current market data before using in a budget)

  - Escrow: roughly +$5K-20K/year per software product
  - Longer support duration: roughly +10-20% on license/subscription cost
  - Audit rights: typically absorbed by the counterparty granting them (no direct fee)
  - Data Act / CRA / NIS2 baseline compliance: generally not a negotiable
    line item -- it's a legal floor, not a premium feature
""".strip()


class NegotiationFramework:
    """Classifies requirements into Require / Negotiate / Defer and provides
    supporting tactics and cost-impact reference text."""

    def classify_requirement(self, requirement: ContractRequirement) -> str:
        if requirement.category == "Strategic":
            return "Strategic Flag"

        when = requirement.when_critical.lower()
        if "always" in when or "critical" in when:
            return "Require"
        if requirement.negotiation_difficulty in ("Medium", "Hard"):
            return "Negotiate"
        return "Defer"

    def get_negotiation_strategy(self, requirements: List[ContractRequirement]) -> str:
        buckets = {"Require": [], "Negotiate": [], "Defer": [], "Strategic Flag": []}
        for req in requirements:
            buckets[self.classify_requirement(req)].append(req.clause_name)

        lines = ["NEGOTIATION STRATEGY", ""]

        lines.append("REQUIRE (non-negotiable -- treat vendor/customer refusal as a deal-level issue):")
        self._append_bucket(lines, buckets["Require"])

        lines.append("")
        lines.append("NEGOTIATE (worth pushing for, but a reasonable compromise may be acceptable):")
        self._append_bucket(lines, buckets["Negotiate"])

        lines.append("")
        lines.append("DEFER (lower priority -- accepting the counterparty's default is usually fine):")
        self._append_bucket(lines, buckets["Defer"])

        if buckets["Strategic Flag"]:
            lines.append("")
            lines.append("STRATEGIC FLAGS (not a clause to negotiate -- a business decision to validate first):")
            lines.extend(f"  - {name}" for name in buckets["Strategic Flag"])

        lines.append("")
        lines.append(TACTICS_TEXT)
        lines.append("")
        lines.append(COST_IMPACT_TEXT)

        return "\n".join(lines)

    @staticmethod
    def _append_bucket(lines: List[str], names: List[str]) -> None:
        if names:
            lines.extend(f"  - {name}" for name in names)
        else:
            lines.append("  (none identified)")
