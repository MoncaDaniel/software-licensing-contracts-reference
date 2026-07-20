# Software Licensing Contract Reference

**Status:** Educational contract-guidance tool · Checklist and negotiation-prep use only
**Regulatory content verified:** July 2026 · **Recommended review cadence:** quarterly, or immediately upon a Digital Omnibus / amendment announcement
**Audience:** Legal, Procurement, and business teams negotiating software licensing agreements on either side of the table

> **Legal notice.** This repository generates contract-requirement
> checklists, illustrative sample language, and negotiation prep material
> for software licensing agreements. It does not draft final contract
> language, does not issue legal opinions, and does not substitute for
> review by qualified legal counsel. Every clause, risk score, and escrow
> figure should be treated as a starting point for review, not a
> conclusion. Full terms: [DISCLAIMER.md](DISCLAIMER.md).

## The problem

- Teams buy software without understanding the regulatory implications
  they're inheriting.
- Teams sell software without knowing what customers will demand in
  return.
- Escrow negotiations are common, poorly understood, and often handled
  inconsistently deal to deal.
- New EU regulatory deadlines mean contracts silent on data access or
  security warranties are increasingly out of step with what customers
  and regulators expect.

20 minutes with this tool produces a complete first-pass contract
requirements checklist -- not a drafted agreement, and not legal sign-off.

## Two perspectives, one tool

`ContractContext.contract_type` names a **perspective**, not a party
category -- worth internalizing before using the tool:

- **`"Vendor"`** -- your organization is the **buyer**, evaluating a
  vendor's contract before acquiring software. See `vendor_contracts.py`.
- **`"Customer"`** -- your organization is the **seller**, drafting how it
  licenses software to its own customers. See `customer_contracts.py`.

## What this tool does

1. **Questionnaire** captures contract perspective, software/licensing
   model, customer type, industrial data handling, and AI use
   (`questionnaire.py`).
2. **Requirement generation** produces a clause checklist per perspective,
   each with a plain-English rationale, illustrative sample language,
   negotiation difficulty, and typical push-back (`vendor_contracts.py`,
   `customer_contracts.py`, `contract_clauses_db.py`).
3. **Regulatory cross-reference** ties clauses back to CRA, NIS2, EU Data
   Act, and AI Act obligations, with corrected citations and
   time-sensitive warnings (`regulatory_reference.py`).
4. **Escrow guidance** assesses whether escrow is warranted and explains
   agent options, deposits, and release triggers (`escrow_management.py`).
5. **Vendor risk scoring** gives a transparent, explainable triage score
   feeding the escrow decision (`vendor_risk_assessment.py`).
6. **Negotiation framework** classifies every clause as Require / Negotiate
   / Defer, with tactics and cost-impact reference material
   (`negotiation_framework.py`).
7. **PDF report** bundles all of the above with the disclaimer on every
   copy (`reporter.py`).

## Design decisions worth knowing about

- **SaaS and critical infrastructure: strong caution, not an absolute
  ban.** Critical-infrastructure customers and their regulators frequently
  reject SaaS outright, but this tool flags it as a major strategic red
  flag requiring specific justification -- not a claim that SaaS can never
  work for this segment. Overclaiming an absolute rule would be less
  accurate and less useful than an honest "validate this before you commit."
- **Data Act urgency, correctly framed.** General Data Act applicability
  began 12 September 2025 -- if a SaaS contract doesn't already address
  data access, that's already overdue, not "2 months away." The narrower
  connected-product design obligation is the one actually due
  12 September 2026. The tool states both dates and doesn't conflate them.
- **Escrow expectations vary sharply by segment.** Critical-infrastructure
  buyers commonly expect escrow as a standard term; standard enterprise
  deals usually don't need it. Cost figures are explicitly labeled as
  market heuristics, not verified statistics (see
  [DISCLAIMER.md](DISCLAIMER.md)).
- **Vendor risk scoring is a transparent heuristic**, not a predictive
  model -- every factor and its weight is visible in
  `vendor_risk_assessment.py`, so the score is auditable rather than a
  black box.
- **Require / Negotiate / Defer, explicitly.** "What's legally required"
  and "what you can actually get a counterparty to agree to" are different
  questions -- the negotiation framework keeps them separate instead of
  producing one flat checklist.
- **Sample language is a draft, not a template.** Every clause in
  `contract_clauses_db.py` is illustrative prose meant to give a legal
  reviewer something concrete to edit, explicitly not vetted for use as-is.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```python
from contract_reference.questionnaire import ContractQuestionnaire
from contract_reference.vendor_contracts import VendorContractEvaluator
from contract_reference.customer_contracts import CustomerContractBuilder
from contract_reference.escrow_management import EscrowManagement
from contract_reference.regulatory_reference import RegulatoryReference
from contract_reference.models import ContractReport
from contract_reference.reporter import PDFReporter

context = ContractQuestionnaire().ask_user()  # or build ContractContext directly

if context.contract_type == "Vendor":
    requirements = VendorContractEvaluator().evaluate_vendor_contract(context)
else:
    requirements = CustomerContractBuilder().build_customer_contract(context)

report = ContractReport(
    contract_type=context.contract_type,
    context=context,
    requirements=requirements,
    escrow_assessment=EscrowManagement().assess_escrow_need(context),
    regulatory_timeline_warnings=RegulatoryReference().get_timeline_warnings(context),
)
PDFReporter().generate_report(report, "contract_checklist.pdf")
```

Full walkthrough including vendor risk scoring and the negotiation
framework: [docs/USAGE_GUIDE.md](docs/USAGE_GUIDE.md).

## Testing

```bash
pytest --cov=contract_reference --cov-report=term-missing
```

132 tests, 97% coverage as of this writing.

## What this tool is NOT

- Not legal advice, and not a substitute for qualified legal counsel.
- Not an automated compliance certification system.
- Not a source of vetted, ready-to-sign contract language.
- Not a source of verified market statistics for escrow costs or
  negotiation benchmarks -- those are explicitly labeled heuristics.

Full disclaimer: [DISCLAIMER.md](DISCLAIMER.md). Contract-element glossary:
[docs/CONTRACT_ELEMENTS.md](docs/CONTRACT_ELEMENTS.md). Negotiation
playbook: [docs/NEGOTIATION_GUIDE.md](docs/NEGOTIATION_GUIDE.md).

## Regulatory currency note

Regulatory content was verified against EUR-Lex and legislative tracking
sources as of **July 2026**, including the 2026 Digital Omnibus political
agreement deferring AI Act high-risk deadlines. See
[docs/REGULATORY_CONTEXT.md](docs/REGULATORY_CONTEXT.md) for citations and
the specific corrections applied versus commonly circulated (incorrect)
figures -- including a fabricated "AI Act deadline: Aug 13, 2026" that does
not correspond to any actual milestone.

## Governance & maintenance

- **Content ownership:** treat a legal/procurement function as the required
  reviewer for `regulatory_reference.py`, `contract_clauses_db.py`, and any
  market-heuristic figures in `escrow_management.py` /
  `negotiation_framework.py` -- these are the substantive content, not just
  code.
- **Review trigger events:** a Digital Omnibus or amending act, a new
  Member State NIS2 transposition, a CRA delegated/implementing act, or a
  material shift in escrow market pricing.
- **Reporting an inaccuracy:** open an issue tagged `regulatory-accuracy`
  or `market-data` with a citation to the primary source.
- **Versioning:** tag a release whenever regulatory or clause content
  changes, independent of code-only releases, so a report can be traced
  back to the content version that produced it.
