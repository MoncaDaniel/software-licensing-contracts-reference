# Usage Guide

## 1. Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Build a contract context

Interactively:

```python
from contract_reference.questionnaire import ContractQuestionnaire

context = ContractQuestionnaire().ask_user()
```

Or programmatically -- buying path:

```python
from contract_reference.models import ContractContext

context = ContractContext(
    contract_type="Vendor",              # you are the BUYER
    product_name="Signaling Platform",
    software_type="Critical Infrastructure",  # Enterprise / Critical Infrastructure / AI-enabled / SaaS
    handles_industrial_data=True,
    has_ai=True,
    target_countries=["EU"],
    support_duration_years=10,
)
```

Or programmatically -- selling path:

```python
context = ContractContext(
    contract_type="Customer",            # you are the SELLER
    product_name="Fleet Analytics",
    licensing_model="SaaS",              # Perpetual / SaaS / Subscription
    customer_type="Critical Infrastructure",  # Enterprise / Critical Infrastructure / SMB
    handles_industrial_data=True,
    target_countries=["EU"],
)
```

## 3. Generate the requirement checklist

```python
from contract_reference.vendor_contracts import VendorContractEvaluator
from contract_reference.customer_contracts import CustomerContractBuilder

if context.contract_type == "Vendor":
    requirements = VendorContractEvaluator().evaluate_vendor_contract(context)
else:
    requirements = CustomerContractBuilder().build_customer_contract(context)

for r in requirements:
    print(r.category, "-", r.clause_name, "-", r.negotiation_difficulty)
```

## 4. Check escrow need

```python
from contract_reference.escrow_management import EscrowManagement

escrow = EscrowManagement().assess_escrow_need(context)
print(escrow.needed, escrow.reason, escrow.estimated_annual_cost)
print(EscrowManagement().explain_escrow_options())  # agent options, deposits, triggers
```

## 5. Score a specific vendor (buying path)

```python
from contract_reference.vendor_risk_assessment import VendorRiskEvaluator

assessment = VendorRiskEvaluator().assess_vendor_from_data(
    vendor_name="Acme Signaling Systems",
    financial_health="Stable",   # Strong / Stable / At Risk / Unknown
    company_age=12,
    customer_references=8,
)
print(assessment.risk_score, assessment.escrow_likelihood, assessment.escrow_recommendation)
```

## 6. Get the negotiation strategy

```python
from contract_reference.negotiation_framework import NegotiationFramework

strategy_text = NegotiationFramework().get_negotiation_strategy(requirements)
print(strategy_text)  # Require / Negotiate / Defer, tactics, cost-impact reference
```

## 7. Pull regulatory references and timeline warnings

```python
from contract_reference.regulatory_reference import RegulatoryReference

reg = RegulatoryReference()
print(reg.get_applicable_regulations(context))
print(reg.get_timeline_warnings(context))
```

## 8. Generate the PDF report

```python
from contract_reference.models import ContractReport
from contract_reference.reporter import PDFReporter

report = ContractReport(
    contract_type=context.contract_type,
    context=context,
    requirements=requirements,
    vendor_assessment=assessment if context.contract_type == "Vendor" else None,
    escrow_assessment=escrow,
    regulatory_timeline_warnings=reg.get_timeline_warnings(context),
    critical_flags=[r.description for r in requirements if r.category == "Strategic" and "🔴" in r.description],
    next_steps=["Circulate checklist to legal counsel.", "Confirm escrow budget with finance."],
)
PDFReporter().generate_report(report, "contract_checklist.pdf")
```

The disclaimer is rendered on every report and cannot be suppressed.

## Sample data

`examples/example_vendor_requirements.json`,
`examples/example_customer_contract.json`, and
`examples/example_escrow_assessment.json` show ready-made context/output
pairs for both perspectives.
