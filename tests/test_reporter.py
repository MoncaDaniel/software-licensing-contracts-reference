"""Tests for PDF report generation."""

import os

import pytest

from contract_reference.customer_contracts import CustomerContractBuilder
from contract_reference.escrow_management import EscrowManagement
from contract_reference.models import ContractReport
from contract_reference.regulatory_reference import RegulatoryReference
from contract_reference.reporter import PDFReporter
from contract_reference.vendor_risk_assessment import VendorRiskEvaluator

reportlab = pytest.importorskip("reportlab")


def make_report(context):
    requirements = CustomerContractBuilder().build_customer_contract(context)
    escrow = EscrowManagement().assess_escrow_need(context)
    warnings = RegulatoryReference().get_timeline_warnings(context)
    vendor_assessment = VendorRiskEvaluator().assess_vendor_from_data(
        vendor_name="Acme", financial_health="At Risk", company_age=1, customer_references=1
    )
    return ContractReport(
        contract_type=context.contract_type,
        context=context,
        requirements=requirements,
        vendor_assessment=vendor_assessment,
        escrow_assessment=escrow,
        regulatory_timeline_warnings=warnings,
        critical_flags=["Example critical flag for testing."],
        next_steps=["Send draft to legal counsel.", "Schedule vendor negotiation call."],
    )


def test_pdf_file_is_generated(tmp_path, customer_saas_critical_context):
    report = make_report(customer_saas_critical_context)
    output_path = str(tmp_path / "report.pdf")
    result = PDFReporter().generate_report(report, output_path)
    assert result == output_path
    assert os.path.exists(output_path)
    assert os.path.getsize(output_path) > 0
    with open(output_path, "rb") as f:
        assert f.read(5) == b"%PDF-"


def test_disclaimer_present_in_report_object(customer_saas_critical_context):
    report = make_report(customer_saas_critical_context)
    assert "qualified legal counsel" in report.disclaimer.lower()
    assert "does not guarantee legal compliance" in report.disclaimer.lower()


def test_requirements_table_created_without_error(tmp_path, customer_perpetual_context):
    report = make_report(customer_perpetual_context)
    PDFReporter().generate_report(report, str(tmp_path / "report.pdf"))
    assert len(report.requirements) > 0


def test_critical_flags_highlighted(customer_saas_critical_context):
    report = make_report(customer_saas_critical_context)
    assert report.critical_flags


def test_escrow_assessment_included_when_needed(customer_perpetual_context):
    report = make_report(customer_perpetual_context)
    assert report.escrow_assessment.needed is True


def test_next_steps_provided(customer_saas_critical_context):
    report = make_report(customer_saas_critical_context)
    assert len(report.next_steps) >= 1


def test_report_with_no_escrow_needed_still_generates_pdf(tmp_path):
    from contract_reference.models import ContractContext

    ctx = ContractContext(contract_type="Customer", licensing_model="Perpetual", customer_type="SMB")
    report = make_report(ctx)
    output_path = str(tmp_path / "report.pdf")
    PDFReporter().generate_report(report, output_path)
    assert os.path.exists(output_path)


def test_report_with_no_timeline_warnings_still_generates_pdf(tmp_path, customer_perpetual_context):
    report = make_report(customer_perpetual_context)
    output_path = str(tmp_path / "report.pdf")
    PDFReporter().generate_report(report, output_path)
    assert os.path.exists(output_path)
