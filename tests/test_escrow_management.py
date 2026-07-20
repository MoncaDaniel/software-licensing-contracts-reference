"""Tests for escrow-need assessment and reference material."""

from contract_reference.escrow_management import EscrowManagement, MARKET_HEURISTIC_NOTE
from contract_reference.models import ContractContext


def test_escrow_needed_for_critical_infrastructure_vendor_purchase(vendor_critical_context):
    result = EscrowManagement().assess_escrow_need(vendor_critical_context)
    assert result.needed is True


def test_escrow_optional_for_standard_vendor_purchase(vendor_enterprise_context):
    result = EscrowManagement().assess_escrow_need(vendor_enterprise_context)
    assert result.needed is False


def test_escrow_needed_for_critical_infrastructure_customer(customer_perpetual_context):
    result = EscrowManagement().assess_escrow_need(customer_perpetual_context)
    assert result.needed is True


def test_escrow_not_needed_for_smb_customer():
    ctx = ContractContext(contract_type="Customer", licensing_model="Perpetual", customer_type="SMB")
    result = EscrowManagement().assess_escrow_need(ctx)
    assert result.needed is False


def test_escrow_cost_estimate_is_positive_when_needed(vendor_critical_context):
    result = EscrowManagement().assess_escrow_need(vendor_critical_context)
    assert result.estimated_annual_cost > 0


def test_escrow_cost_estimate_zero_when_not_needed(vendor_enterprise_context):
    result = EscrowManagement().assess_escrow_need(vendor_enterprise_context)
    assert result.estimated_annual_cost == 0


def test_release_conditions_specified_when_needed(vendor_critical_context):
    result = EscrowManagement().assess_escrow_need(vendor_critical_context)
    assert len(result.release_conditions) >= 3
    assert any("bankrupt" in c.lower() for c in result.release_conditions)


def test_agent_recommendation_provided_when_needed(customer_perpetual_context):
    result = EscrowManagement().assess_escrow_need(customer_perpetual_context)
    assert result.agent_recommendation


def test_third_party_beneficiary_true_for_critical_infrastructure(vendor_critical_context):
    result = EscrowManagement().assess_escrow_need(vendor_critical_context)
    assert result.third_party_beneficiary is True


def test_third_party_beneficiary_false_when_not_needed(vendor_enterprise_context):
    result = EscrowManagement().assess_escrow_need(vendor_enterprise_context)
    assert result.third_party_beneficiary is False


def test_reason_explains_why_escrow_is_or_isnt_needed(vendor_critical_context, vendor_enterprise_context):
    needed = EscrowManagement().assess_escrow_need(vendor_critical_context)
    not_needed = EscrowManagement().assess_escrow_need(vendor_enterprise_context)
    assert needed.reason
    assert not_needed.reason


def test_explain_escrow_options_includes_agent_types():
    text = EscrowManagement().explain_escrow_options()
    assert "escrow.com" in text.lower() or "law firm" in text.lower()
    assert "release trigger" in text.lower()


def test_explain_escrow_options_includes_market_heuristic_disclaimer():
    text = EscrowManagement().explain_escrow_options()
    assert MARKET_HEURISTIC_NOTE in text
    assert "not verified statistics" in MARKET_HEURISTIC_NOTE.lower()


def test_explain_escrow_options_lists_deposit_contents():
    text = EscrowManagement().explain_escrow_options()
    assert "source code" in text.lower()
    assert "build" in text.lower()


def test_unrecognized_contract_type_returns_not_needed():
    ctx = ContractContext(contract_type="Something Else")
    result = EscrowManagement().assess_escrow_need(ctx)
    assert result.needed is False
