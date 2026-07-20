"""Tests for vendor risk scoring."""

from contract_reference.vendor_risk_assessment import VendorRiskEvaluator


def test_risk_score_calculated_within_range():
    result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Acme", financial_health="Stable", company_age=10, customer_references=8
    )
    assert 1 <= result.risk_score <= 10


def test_risk_score_never_exceeds_ten():
    result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Risky Co", financial_health="At Risk", company_age=1, customer_references=0
    )
    assert result.risk_score == 10


def test_at_risk_financial_health_increases_score():
    stable = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="A", financial_health="Stable", company_age=10, customer_references=10
    )
    at_risk = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="B", financial_health="At Risk", company_age=10, customer_references=10
    )
    assert at_risk.risk_score > stable.risk_score


def test_unknown_financial_health_increases_score_less_than_at_risk():
    unknown = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="A", financial_health="Unknown", company_age=10, customer_references=10
    )
    at_risk = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="B", financial_health="At Risk", company_age=10, customer_references=10
    )
    assert unknown.risk_score < at_risk.risk_score


def test_young_company_age_increases_risk_score():
    old = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="A", financial_health="Stable", company_age=10, customer_references=10
    )
    young = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="B", financial_health="Stable", company_age=1, customer_references=10
    )
    assert young.risk_score > old.risk_score


def test_few_customer_references_increases_risk_score():
    many_refs = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="A", financial_health="Stable", company_age=10, customer_references=10
    )
    few_refs = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="B", financial_health="Stable", company_age=10, customer_references=1
    )
    assert few_refs.risk_score > many_refs.risk_score


def test_escrow_likelihood_essential_at_max_risk():
    result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Risky Co", financial_health="At Risk", company_age=1, customer_references=0
    )
    assert result.escrow_likelihood == "Essential"


def test_escrow_likelihood_low_at_min_risk():
    result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Safe Co", financial_health="Strong", company_age=20, customer_references=50
    )
    assert result.escrow_likelihood in ("Low", "Medium")


def test_escrow_recommendation_text_present():
    result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Acme", financial_health="Stable", company_age=10, customer_references=8
    )
    assert result.escrow_recommendation


def test_vendor_name_preserved():
    result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Acme Corp", financial_health="Stable", company_age=10, customer_references=8
    )
    assert result.vendor_name == "Acme Corp"


def test_interactive_assess_vendor_matches_programmatic_result():
    answers = iter(["2", "10", "8", "5 years"])
    evaluator = VendorRiskEvaluator(
        input_fn=lambda _prompt: next(answers), print_fn=lambda *_a, **_k: None
    )
    interactive_result = evaluator.assess_vendor("Acme")
    programmatic_result = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Acme", financial_health="Stable", company_age=10, customer_references=8
    )
    assert interactive_result.risk_score == programmatic_result.risk_score
    assert interactive_result.financial_health == "Stable"
