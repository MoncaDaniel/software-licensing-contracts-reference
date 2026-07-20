"""Tests for the selling-path (Part B) contract requirement generator."""

from contract_reference.models import ContractContext
from contract_reference.customer_contracts import CustomerContractBuilder


def names(reqs):
    return [r.clause_name for r in reqs]


def test_perpetual_model_ok_for_critical_infrastructure(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    n = names(reqs)
    assert "Model Suitability: Perpetual" in n
    flag = next(r for r in reqs if r.clause_name == "Model Suitability: Perpetual")
    assert "generally viable" in flag.description.lower() or "🟢" in flag.description


def test_perpetual_model_includes_support_duration(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    assert "Support Duration" in names(reqs)


def test_saas_warning_for_critical_infrastructure(customer_saas_critical_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_saas_critical_context)
    n = names(reqs)
    assert "Model Suitability: SaaS for Critical Infrastructure" in n
    flag = next(r for r in reqs if r.clause_name == "Model Suitability: SaaS for Critical Infrastructure")
    assert "🔴" in flag.description


def test_saas_warning_language_is_not_absolute():
    """The strategic flag should caution strongly without claiming SaaS is
    universally impossible -- that overclaims what the tool can verify."""
    ctx = ContractContext(
        contract_type="Customer", licensing_model="SaaS", customer_type="Critical Infrastructure"
    )
    reqs = CustomerContractBuilder().build_customer_contract(ctx)
    flag = next(r for r in reqs if r.clause_name == "Model Suitability: SaaS for Critical Infrastructure")
    assert "not universally prohibited" in flag.why_required.lower()


def test_no_saas_warning_for_enterprise_customer():
    ctx = ContractContext(contract_type="Customer", licensing_model="SaaS", customer_type="Enterprise")
    reqs = CustomerContractBuilder().build_customer_contract(ctx)
    assert "Model Suitability: SaaS for Critical Infrastructure" not in names(reqs)


def test_subscription_model_ok_for_critical_infrastructure():
    ctx = ContractContext(
        contract_type="Customer", licensing_model="Subscription", customer_type="Critical Infrastructure"
    )
    reqs = CustomerContractBuilder().build_customer_contract(ctx)
    n = names(reqs)
    assert "Model Suitability: Subscription" in n
    assert "Update Cadence" in n


def test_data_act_clauses_added_for_saas_with_industrial_data(customer_saas_critical_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_saas_critical_context)
    n = names(reqs)
    assert "Data Access Rights" in n
    assert "Data Residency" in n


def test_data_act_urgency_language_reflects_already_overdue_status(customer_saas_critical_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_saas_critical_context)
    data_access = next(r for r in reqs if r.clause_name == "Data Access Rights")
    assert "overdue" in data_access.why_required.lower() or "2025" in data_access.why_required


def test_no_data_act_clauses_without_industrial_data():
    ctx = ContractContext(
        contract_type="Customer",
        licensing_model="SaaS",
        customer_type="Critical Infrastructure",
        handles_industrial_data=False,
    )
    reqs = CustomerContractBuilder().build_customer_contract(ctx)
    assert "Data Access Rights" not in names(reqs)


def test_audit_rights_required_for_critical_infrastructure_customer(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    assert "Audit Rights (OES Requirement)" in names(reqs)


def test_no_audit_rights_for_smb_customer():
    ctx = ContractContext(contract_type="Customer", licensing_model="Perpetual", customer_type="SMB")
    reqs = CustomerContractBuilder().build_customer_contract(ctx)
    assert "Audit Rights (OES Requirement)" not in names(reqs)


def test_third_party_beneficiary_for_critical_infrastructure(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    assert "Third-Party Beneficiary (Sub-operator)" in names(reqs)


def test_escrow_clause_expected_for_critical_infrastructure_customer(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    assert "Source Code Escrow" in names(reqs)


def test_support_duration_only_for_perpetual_model(customer_subscription_enterprise_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_subscription_enterprise_context)
    assert "Support Duration" not in names(reqs)


def test_update_cadence_only_for_subscription_model(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    assert "Update Cadence" not in names(reqs)


def test_smb_customer_gets_minimal_requirements():
    ctx = ContractContext(contract_type="Customer", licensing_model="Perpetual", customer_type="SMB")
    reqs = CustomerContractBuilder().build_customer_contract(ctx)
    n = names(reqs)
    assert "Audit Rights (OES Requirement)" not in n
    assert "Source Code Escrow" not in n


def test_every_requirement_has_a_category(customer_saas_critical_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_saas_critical_context)
    valid_categories = {"Standard", "CRA", "NIS2", "Data Act", "AI Act", "Strategic"}
    assert all(r.category in valid_categories for r in reqs)


def test_strategic_flags_have_na_sample_language(customer_perpetual_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_perpetual_context)
    strategic = [r for r in reqs if r.category == "Strategic"]
    assert strategic
    assert all(r.sample_language == "N/A" for r in strategic)


def test_critical_infrastructure_customer_produces_more_requirements_than_smb():
    critical_ctx = ContractContext(
        contract_type="Customer", licensing_model="Perpetual", customer_type="Critical Infrastructure"
    )
    smb_ctx = ContractContext(contract_type="Customer", licensing_model="Perpetual", customer_type="SMB")
    critical_reqs = CustomerContractBuilder().build_customer_contract(critical_ctx)
    smb_reqs = CustomerContractBuilder().build_customer_contract(smb_ctx)
    assert len(critical_reqs) > len(smb_reqs)


def test_why_required_provided_for_every_requirement(customer_saas_critical_context):
    reqs = CustomerContractBuilder().build_customer_contract(customer_saas_critical_context)
    assert all(r.why_required for r in reqs)
