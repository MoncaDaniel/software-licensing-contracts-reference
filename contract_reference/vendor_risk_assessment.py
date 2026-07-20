"""Vendor viability triage -- feeds the escrow decision, doesn't replace
real financial/legal due diligence.

The scoring here is a deliberately simple, transparent heuristic (every
factor and its weight is visible in `_score_risk`), not a validated
predictive model. Treat the output as a prioritization aid: which vendors
warrant a closer look, not a verdict on any vendor's actual solvency.
"""

from .models import VendorRiskAssessment

_FINANCIAL_HEALTH_OPTIONS = ["Strong", "Stable", "At Risk", "Unknown"]


def _score_risk(financial_health: str, company_age: int, customer_references: int) -> int:
    risk_score = 5  # baseline

    if financial_health == "At Risk":
        risk_score += 3
    elif financial_health == "Unknown":
        risk_score += 2

    if company_age < 3:
        risk_score += 2

    if customer_references < 5:
        risk_score += 1

    return min(risk_score, 10)


def _escrow_likelihood(risk_score: int):
    if risk_score >= 8:
        return "Essential", "Strongly recommend escrow"
    if risk_score >= 6:
        return "High", "Recommend escrow for critical software"
    if risk_score >= 4:
        return "Medium", "Consider escrow for business-critical software"
    return "Low", "Escrow optional"


class VendorRiskEvaluator:
    """Interactive and programmatic vendor risk scoring."""

    def __init__(self, input_fn=input, print_fn=print):
        self._input = input_fn
        self._print = print_fn

    def assess_vendor(self, vendor_name: str) -> VendorRiskAssessment:
        """Interactive Q&A version -- injectable input/print for testing."""
        self._print(f"\nVENDOR RISK ASSESSMENT: {vendor_name}\n")

        self._print("Financial health:")
        for i, option in enumerate(_FINANCIAL_HEALTH_OPTIONS, start=1):
            self._print(f"{i}. {option}")
        choice = self._input(f"Select (1-{len(_FINANCIAL_HEALTH_OPTIONS)}): ").strip()
        financial_health = self._select(choice, _FINANCIAL_HEALTH_OPTIONS, default="Unknown")

        company_age = self._safe_int(self._input("\nHow long has the vendor existed? (years): "))
        customer_references = self._safe_int(
            self._input("\nHow many reference customers can they provide?: ")
        )
        support_track_record = self._input(
            "\nHow long have they historically supported products? (free text): "
        ).strip()

        return self.assess_vendor_from_data(
            vendor_name=vendor_name,
            financial_health=financial_health,
            company_age=company_age,
            customer_references=customer_references,
            support_track_record=support_track_record,
        )

    def assess_vendor_from_data(
        self,
        vendor_name: str,
        financial_health: str,
        company_age: int,
        customer_references: int,
        support_track_record: str = "",
    ) -> VendorRiskAssessment:
        """Programmatic version -- no interactive input required."""
        risk_score = _score_risk(financial_health, company_age, customer_references)
        escrow_likelihood, escrow_recommendation = _escrow_likelihood(risk_score)

        return VendorRiskAssessment(
            vendor_name=vendor_name,
            company_age=company_age,
            financial_health=financial_health,
            customer_references=customer_references,
            support_track_record=support_track_record,
            escrow_likelihood=escrow_likelihood,
            risk_score=risk_score,
            escrow_recommendation=escrow_recommendation,
        )

    @staticmethod
    def _select(choice: str, options, default: str) -> str:
        try:
            index = int(choice) - 1
            if 0 <= index < len(options):
                return options[index]
        except (ValueError, TypeError):
            pass
        return default

    @staticmethod
    def _safe_int(value: str) -> int:
        try:
            return int(value)
        except (ValueError, TypeError):
            return 0
