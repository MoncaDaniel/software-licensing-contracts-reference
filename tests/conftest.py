"""Shared pytest fixtures for the contract reference test suite."""

import pytest

from contract_reference.models import ContractContext


@pytest.fixture
def vendor_enterprise_context():
    return ContractContext(contract_type="Vendor", software_type="Enterprise", product_name="Test Product")


@pytest.fixture
def vendor_critical_context():
    return ContractContext(
        contract_type="Vendor",
        software_type="Critical Infrastructure",
        product_name="Signaling Platform",
        handles_industrial_data=True,
        has_ai=True,
    )


@pytest.fixture
def vendor_saas_data_context():
    return ContractContext(
        contract_type="Vendor",
        software_type="SaaS",
        product_name="Fleet Analytics",
        handles_industrial_data=True,
    )


@pytest.fixture
def customer_perpetual_context():
    return ContractContext(
        contract_type="Customer",
        licensing_model="Perpetual",
        customer_type="Critical Infrastructure",
        product_name="Control System",
    )


@pytest.fixture
def customer_saas_critical_context():
    return ContractContext(
        contract_type="Customer",
        licensing_model="SaaS",
        customer_type="Critical Infrastructure",
        handles_industrial_data=True,
        product_name="Hosted Monitoring",
    )


@pytest.fixture
def customer_subscription_enterprise_context():
    return ContractContext(
        contract_type="Customer",
        licensing_model="Subscription",
        customer_type="Enterprise",
        product_name="Business Suite",
    )
