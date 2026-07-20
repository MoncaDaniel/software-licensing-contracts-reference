"""Tests for regulatory reference data -- these double as regression tests
against the citation/date errors identified during review (wrong CRA/Data
Act regulation numbers, wrong Data Act urgency framing, a fabricated AI Act
deadline)."""

from contract_reference.models import ContractContext
from contract_reference.regulatory_reference import RegulatoryReference


def test_cra_identified_for_vendor_context(vendor_enterprise_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_enterprise_context))
    assert "Cyber Resilience Act" in refs


def test_cra_citation_is_correct_not_2599(vendor_enterprise_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_enterprise_context))
    assert "2024/2847" in refs
    assert "2024/2599" not in refs


def test_nis2_identified_for_critical_infrastructure(vendor_critical_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_critical_context))
    assert "NIS2" in refs


def test_no_nis2_for_non_critical_context(vendor_enterprise_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_enterprise_context))
    assert "NIS2" not in refs


def test_data_act_identified_when_handles_industrial_data(vendor_saas_data_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_saas_data_context))
    assert "Data Act" in refs


def test_data_act_citation_and_date_are_correct(vendor_saas_data_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_saas_data_context))
    assert "2023/2854" in refs
    assert "2024/2897" not in refs
    assert "12 Sept 2025" in refs


def test_ai_act_identified_when_has_ai(vendor_critical_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_critical_context))
    assert "AI Act" in refs


def test_no_ai_act_when_no_ai(vendor_enterprise_context):
    refs = " ".join(RegulatoryReference().get_applicable_regulations(vendor_enterprise_context))
    assert "AI Act" not in refs


def test_ai_act_note_explicitly_rules_out_fabricated_august_13_deadline():
    """The note names and rules out the fabricated 'Aug 13, 2026' date rather
    than silently omitting it, so a reader who saw that date elsewhere is
    told directly that it doesn't correspond to anything real."""
    ctx = ContractContext(contract_type="Vendor", software_type="AI-enabled", has_ai=True)
    refs = " ".join(RegulatoryReference().get_applicable_regulations(ctx))
    assert "no separate 'aug 13, 2026'" in refs.lower()


def test_data_act_timeline_warning_generated_for_saas_with_industrial_data(vendor_saas_data_context):
    warnings = RegulatoryReference().get_timeline_warnings(vendor_saas_data_context)
    assert any("Data Act" in w for w in warnings)


def test_data_act_timeline_warning_frames_general_applicability_as_overdue(vendor_saas_data_context):
    warnings = RegulatoryReference().get_timeline_warnings(vendor_saas_data_context)
    combined = " ".join(warnings)
    assert "overdue" in combined.lower()


def test_no_data_act_warning_without_industrial_data(vendor_enterprise_context):
    warnings = RegulatoryReference().get_timeline_warnings(vendor_enterprise_context)
    assert not any("Data Act" in w for w in warnings)


def test_ai_act_timeline_warning_generated_when_has_ai(vendor_critical_context):
    warnings = RegulatoryReference().get_timeline_warnings(vendor_critical_context)
    assert any("Digital Omnibus" in w for w in warnings)


def test_no_warnings_for_minimal_context():
    ctx = ContractContext(contract_type="Vendor", software_type="Enterprise")
    warnings = RegulatoryReference().get_timeline_warnings(ctx)
    assert warnings == []
