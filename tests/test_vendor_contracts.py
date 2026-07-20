"""Tests for the buying-path (Part A) contract requirement generator."""

from contract_reference.models import ContractContext
from contract_reference.vendor_contracts import VendorContractEvaluator


def names(reqs):
    return [r.clause_name for r in reqs]


def test_enterprise_software_gets_standard_and_cra_clauses(vendor_enterprise_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_enterprise_context)
    n = names(reqs)
    assert "License Grant" in n
    assert "Security-by-Design Warranty" in n
    assert "Vulnerability Disclosure Timeline" in n


def test_enterprise_software_does_not_get_nis2_clauses(vendor_enterprise_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_enterprise_context)
    n = names(reqs)
    assert "Audit Rights" not in n
    assert "Incident Reporting (72-hour)" not in n


def test_saas_platform_requirements_include_standard_clauses():
    ctx = ContractContext(contract_type="Vendor", software_type="SaaS")
    reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
    assert "License Grant" in names(reqs)


def test_subscription_like_saas_still_gets_cra_clauses():
    ctx = ContractContext(contract_type="Vendor", software_type="SaaS")
    reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
    assert "Security-by-Design Warranty" in names(reqs)


def test_cra_clauses_always_included(vendor_enterprise_context, vendor_critical_context):
    for ctx in (vendor_enterprise_context, vendor_critical_context):
        reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
        assert "Security-by-Design Warranty" in names(reqs)


def test_nis2_clauses_for_critical_infrastructure(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    n = names(reqs)
    assert "Audit Rights" in n
    assert "Incident Reporting (72-hour)" in n


def test_data_act_clauses_for_saas_with_industrial_data(vendor_saas_data_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_saas_data_context)
    n = names(reqs)
    assert "Data Access Rights" in n
    assert "Data Portability (Standard Format)" in n


def test_no_data_act_clauses_without_industrial_data():
    ctx = ContractContext(contract_type="Vendor", software_type="SaaS", handles_industrial_data=False)
    reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
    assert "Data Access Rights" not in names(reqs)


def test_no_data_act_clauses_for_non_saas_with_industrial_data():
    """The buying-path questionnaire never sets licensing_model -- only
    software_type. Data Act clauses should gate on software_type == 'SaaS',
    not licensing_model (a source inconsistency this module fixes)."""
    ctx = ContractContext(
        contract_type="Vendor", software_type="Enterprise", handles_industrial_data=True
    )
    reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
    assert "Data Access Rights" not in names(reqs)


def test_ai_act_clauses_for_ai_enabled_software():
    ctx = ContractContext(contract_type="Vendor", software_type="AI-enabled", has_ai=True)
    reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
    n = names(reqs)
    assert "High-Risk AI Disclosure" in n
    assert "AI Documentation (Training Data, Testing)" in n


def test_ai_act_clauses_for_critical_infrastructure_with_ai(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    assert "High-Risk AI Disclosure" in names(reqs)


def test_no_ai_act_clauses_without_ai(vendor_enterprise_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_enterprise_context)
    assert "High-Risk AI Disclosure" not in names(reqs)


def test_no_ai_act_clauses_for_enterprise_software_even_with_ai():
    ctx = ContractContext(contract_type="Vendor", software_type="Enterprise", has_ai=True)
    reqs = VendorContractEvaluator().evaluate_vendor_contract(ctx)
    assert "High-Risk AI Disclosure" not in names(reqs)


def test_escrow_required_for_critical_infrastructure(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    assert "Source Code Escrow" in names(reqs)


def test_no_escrow_clause_for_enterprise_software(vendor_enterprise_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_enterprise_context)
    assert "Source Code Escrow" not in names(reqs)


def test_sample_language_provided_for_every_requirement(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    assert all(r.sample_language for r in reqs)


def test_why_required_provided_for_every_requirement(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    assert all(r.why_required for r in reqs)


def test_every_requirement_has_a_category(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    valid_categories = {"Standard", "CRA", "NIS2", "Data Act", "AI Act", "Strategic"}
    assert all(r.category in valid_categories for r in reqs)


def test_critical_infrastructure_produces_more_requirements_than_enterprise(
    vendor_enterprise_context, vendor_critical_context
):
    enterprise_reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_enterprise_context)
    critical_reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    assert len(critical_reqs) > len(enterprise_reqs)


def test_negotiation_difficulty_is_valid_value(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    valid = {"Easy", "Medium", "Hard", "N/A"}
    assert all(r.negotiation_difficulty in valid for r in reqs)


def test_typical_push_back_provided(vendor_critical_context):
    reqs = VendorContractEvaluator().evaluate_vendor_contract(vendor_critical_context)
    assert all(r.typical_push_back for r in reqs)
