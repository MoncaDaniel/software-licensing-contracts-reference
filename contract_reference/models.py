"""Data structures for the Software Licensing Contract Reference tool.

Plain data containers. Contract *logic* (which clauses apply, what's
negotiable) lives in vendor_contracts.py / customer_contracts.py / etc.

Terminology note: `contract_type` has two values that name a *perspective*,
not a party category -- worth stating explicitly because it's an easy mix-up:
  - "Vendor"   -> your organization is the BUYER, evaluating a vendor's
                  contract before acquiring software (see vendor_contracts.py)
  - "Customer" -> your organization is the SELLER, drafting a contract to
                  license software to its own customers (see customer_contracts.py)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

DEFAULT_DISCLAIMER = (
    "This tool provides contract guidance only. All agreements must be reviewed "
    "by qualified legal counsel. Regulatory requirements vary by jurisdiction. "
    "This tool does not guarantee legal compliance."
)


@dataclass
class ContractContext:
    """Business context that determines which contract requirements apply."""

    contract_type: str = "Vendor"  # "Vendor" (buying) or "Customer" (selling)
    product_name: str = ""

    # Buying-path fields (contract_type == "Vendor")
    software_type: str = ""  # "Enterprise" / "Critical Infrastructure" / "AI-enabled" / "SaaS"
    support_duration_years: Optional[int] = None

    # Selling-path fields (contract_type == "Customer")
    licensing_model: str = ""  # "Perpetual" / "SaaS" / "Subscription"
    customer_type: str = ""  # "Enterprise" / "Critical Infrastructure" / "SMB"

    # Shared fields
    handles_industrial_data: bool = False
    has_ai: bool = False
    target_countries: List[str] = field(default_factory=list)


@dataclass
class ContractRequirement:
    """One clause/requirement in the checklist output."""

    category: str  # "CRA" / "NIS2" / "Data Act" / "AI Act" / "Standard" / "Strategic"
    clause_name: str
    description: str
    sample_language: str
    why_required: str
    negotiation_difficulty: str  # "Easy" / "Medium" / "Hard" / "N/A"
    typical_push_back: str
    when_critical: str


@dataclass
class VendorRiskAssessment:
    """Evaluation of a specific vendor's viability, feeding the escrow decision."""

    vendor_name: str = ""
    company_age: int = 0
    financial_health: str = "Unknown"  # "Strong" / "Stable" / "At Risk" / "Unknown"
    customer_references: int = 0
    support_track_record: str = ""
    escrow_likelihood: str = "Low"  # "Essential" / "High" / "Medium" / "Low"
    risk_score: int = 5  # 1-10
    escrow_recommendation: str = ""


@dataclass
class EscrowAssessment:
    """Whether escrow is needed, and how it should be structured."""

    needed: bool = False
    reason: str = ""
    escrow_type: str = ""
    estimated_annual_cost: int = 0
    release_conditions: List[str] = field(default_factory=list)
    agent_recommendation: str = ""
    third_party_beneficiary: bool = False


@dataclass
class ContractReport:
    """Full output of a contract-context evaluation run."""

    contract_type: str = ""
    context: Optional[ContractContext] = None
    requirements: List[ContractRequirement] = field(default_factory=list)
    vendor_assessment: Optional[VendorRiskAssessment] = None
    escrow_assessment: Optional[EscrowAssessment] = None
    regulatory_timeline_warnings: List[str] = field(default_factory=list)
    critical_flags: List[str] = field(default_factory=list)
    next_steps: List[str] = field(default_factory=list)
    generated_at: datetime = field(default_factory=datetime.utcnow)
    disclaimer: str = DEFAULT_DISCLAIMER
