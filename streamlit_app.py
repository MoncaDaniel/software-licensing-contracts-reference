"""Interactive demo for the Software Licensing Contract Reference tool.

Thin UI layer only -- all requirement/escrow/negotiation/vendor-risk logic
lives in contract_reference/ and is exercised here exactly as a library
consumer would use it. See DISCLAIMER.md for what this tool is and isn't.
"""

import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from contract_reference.customer_contracts import CustomerContractBuilder
from contract_reference.escrow_management import EscrowManagement
from contract_reference.models import ContractContext, ContractReport
from contract_reference.negotiation_framework import NegotiationFramework
from contract_reference.regulatory_reference import RegulatoryReference
from contract_reference.reporter import PDFReporter
from contract_reference.vendor_contracts import VendorContractEvaluator
from contract_reference.vendor_risk_assessment import VendorRiskEvaluator
from i18n import LANGUAGES, get_translator

REPO_URL = "https://github.com/MoncaDaniel/software-licensing-contracts-reference"

st.set_page_config(page_title="Software Licensing Contract Reference", page_icon="📑", layout="wide")

# ---------------------------------------------------------------------------
# Language selector
# ---------------------------------------------------------------------------
if "lang" not in st.session_state:
    st.session_state.lang = "en"

with st.sidebar:
    lang_code = st.selectbox(
        "🌐 " + LANGUAGES[st.session_state.lang],
        options=list(LANGUAGES.keys()),
        format_func=lambda code: LANGUAGES[code],
        index=list(LANGUAGES.keys()).index(st.session_state.lang),
    )
    st.session_state.lang = lang_code

t = get_translator(st.session_state.lang)

with st.sidebar:
    st.markdown(f"[{t('source_link')}]({REPO_URL})")

ACTION_LABELS = {
    "Require": t("action_require"),
    "Negotiate": t("action_negotiate"),
    "Defer": t("action_defer"),
    "Strategic Flag": t("action_strategic"),
}

# ---------------------------------------------------------------------------
# Header + disclaimer
# ---------------------------------------------------------------------------
st.title(t("app_title"))
st.caption(t("app_subtitle"))
st.warning(f"⚠️ {t('disclaimer_banner')}")

# ---------------------------------------------------------------------------
# Perspective toggle
# ---------------------------------------------------------------------------
perspective = st.radio(
    t("perspective_label"),
    options=["Vendor", "Customer"],
    format_func=lambda k: {"Vendor": t("perspective_buying"), "Customer": t("perspective_selling")}[k],
    horizontal=True,
)

# ---------------------------------------------------------------------------
# Context form
# ---------------------------------------------------------------------------
st.header(t("context_header"))

c1, c2 = st.columns(2)

context = ContractContext(contract_type=perspective)

with c1:
    context.product_name = st.text_input(t("product_name_label"), placeholder=t("product_name_placeholder"))

    if perspective == "Vendor":
        software_type_key = st.selectbox(
            t("software_type_label"),
            options=["Enterprise", "Critical Infrastructure", "AI-enabled", "SaaS"],
            format_func=lambda k: {
                "Enterprise": t("software_type_enterprise"),
                "Critical Infrastructure": t("software_type_critical"),
                "AI-enabled": t("software_type_ai"),
                "SaaS": t("software_type_saas"),
            }[k],
        )
        context.software_type = software_type_key
        context.support_duration_years = st.number_input(t("support_duration_label"), min_value=0, max_value=30, value=5)
    else:
        licensing_model_key = st.selectbox(
            t("licensing_model_label"),
            options=["Perpetual", "SaaS", "Subscription"],
            format_func=lambda k: {
                "Perpetual": t("licensing_model_perpetual"),
                "SaaS": t("licensing_model_saas"),
                "Subscription": t("licensing_model_subscription"),
            }[k],
        )
        context.licensing_model = licensing_model_key
        customer_type_key = st.selectbox(
            t("customer_type_label"),
            options=["Enterprise", "Critical Infrastructure", "SMB"],
            format_func=lambda k: {
                "Enterprise": t("customer_type_enterprise"),
                "Critical Infrastructure": t("customer_type_critical"),
                "SMB": t("customer_type_smb"),
            }[k],
        )
        context.customer_type = customer_type_key

with c2:
    context.handles_industrial_data = st.checkbox(t("handles_industrial_data_label"))
    context.has_ai = st.checkbox(t("has_ai_label"))
    context.target_countries = st.multiselect(
        t("target_countries_label"),
        options=["EU", "US", "UK", "Asia", "Other"],
        default=["EU"],
        placeholder=t("multiselect_placeholder"),
    )

# ---------------------------------------------------------------------------
# Generate checklist
# ---------------------------------------------------------------------------
generate_clicked = st.button(t("generate_button"), type="primary")

if generate_clicked:
    if perspective == "Vendor":
        requirements = VendorContractEvaluator().evaluate_vendor_contract(context)
    else:
        requirements = CustomerContractBuilder().build_customer_contract(context)

    escrow = EscrowManagement().assess_escrow_need(context)
    reg = RegulatoryReference()
    regulations = reg.get_applicable_regulations(context)
    warnings = reg.get_timeline_warnings(context)
    negotiation = NegotiationFramework()

    st.header(t("results_header"))

    if warnings:
        st.subheader(t("timeline_warnings_header"))
        for w in warnings:
            st.warning(w)

    st.subheader(t("regulations_header"))
    if regulations:
        for ref in regulations:
            if ref.startswith("  "):
                st.markdown(f"  ↳ {ref.strip()}")
            else:
                st.markdown(f"**{ref}**")
    else:
        st.write(t("no_regulations"))

    st.subheader(t("requirements_header"))
    st.caption(t("reference_text_note"))
    rows = [
        {
            t("col_category"): r.category,
            t("col_clause"): r.clause_name,
            t("col_difficulty"): r.negotiation_difficulty,
            t("col_action"): ACTION_LABELS.get(negotiation.classify_requirement(r), r.when_critical),
        }
        for r in requirements
    ]
    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)

    if requirements:
        st.subheader(t("clause_detail_header"))
        clause_names = [r.clause_name for r in requirements]
        selected_name = st.selectbox(t("clause_detail_select"), options=clause_names)
        selected_req = next(r for r in requirements if r.clause_name == selected_name)
        st.markdown(f"**{t('sample_language_label')}**")
        st.info(selected_req.sample_language)
        st.markdown(f"**{t('why_required_label')}**")
        st.write(selected_req.why_required)
        st.markdown(f"**{t('pushback_label')}**")
        st.write(selected_req.typical_push_back)

    st.subheader(t("escrow_header"))
    if escrow.needed:
        st.success(t("escrow_needed_yes"))
        st.write(f"**{t('escrow_reason_label')}:** {escrow.reason}")
        st.write(f"**{t('escrow_type_label')}:** {escrow.escrow_type}")
        st.write(
            f"**{t('escrow_cost_label')}:** ${escrow.estimated_annual_cost:,} "
            f"_{t('escrow_cost_heuristic_note')}_"
        )
        st.write(f"**{t('escrow_agent_label')}:** {escrow.agent_recommendation}")
    else:
        st.info(t("escrow_needed_no"))
        if escrow.reason:
            st.write(escrow.reason)

    st.subheader(t("negotiation_header"))
    buckets = {"Require": [], "Negotiate": [], "Defer": [], "Strategic Flag": []}
    for r in requirements:
        buckets[negotiation.classify_requirement(r)].append(r.clause_name)
    nc1, nc2, nc3 = st.columns(3)
    with nc1:
        st.markdown(f"**{t('action_require')}**")
        for name in buckets["Require"]:
            st.markdown(f"- {name}")
    with nc2:
        st.markdown(f"**{t('action_negotiate')}**")
        for name in buckets["Negotiate"]:
            st.markdown(f"- {name}")
    with nc3:
        st.markdown(f"**{t('action_defer')}**")
        for name in buckets["Defer"]:
            st.markdown(f"- {name}")
    if buckets["Strategic Flag"]:
        st.markdown(f"**{t('action_strategic')}**")
        for name in buckets["Strategic Flag"]:
            st.markdown(f"- {name}")

    with st.expander(t("negotiation_reference_header")):
        st.text(negotiation.get_negotiation_strategy(requirements))

    report = ContractReport(
        contract_type=perspective,
        context=context,
        requirements=requirements,
        escrow_assessment=escrow,
        regulatory_timeline_warnings=warnings,
        critical_flags=[r.description for r in requirements if r.category == "Strategic" and "🔴" in r.description],
        next_steps=[],
    )
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as pdf_tmp:
        PDFReporter().generate_report(report, pdf_tmp.name)
        pdf_bytes = Path(pdf_tmp.name).read_bytes()
    Path(pdf_tmp.name).unlink(missing_ok=True)

    st.download_button(
        t("download_pdf_button"),
        data=pdf_bytes,
        file_name=f"{(context.product_name or 'contract-checklist').replace(' ', '_')}.pdf",
        mime="application/pdf",
        type="primary",
    )

# ---------------------------------------------------------------------------
# Optional vendor risk calculator (buying side only)
# ---------------------------------------------------------------------------
if perspective == "Vendor":
    st.divider()
    with st.expander(t("vendor_risk_header")):
        st.caption(t("vendor_risk_caption"))
        vc1, vc2 = st.columns(2)
        with vc1:
            vendor_name = st.text_input(t("vendor_name_label"))
            financial_health_key = st.selectbox(
                t("financial_health_label"),
                options=["Strong", "Stable", "At Risk", "Unknown"],
                format_func=lambda k: {
                    "Strong": t("financial_health_strong"),
                    "Stable": t("financial_health_stable"),
                    "At Risk": t("financial_health_at_risk"),
                    "Unknown": t("financial_health_unknown"),
                }[k],
                index=1,
            )
        with vc2:
            company_age = st.number_input(t("company_age_label"), min_value=0, max_value=100, value=10)
            customer_references = st.number_input(t("customer_references_label"), min_value=0, max_value=1000, value=5)

        if st.button(t("calculate_button")):
            assessment = VendorRiskEvaluator().assess_vendor_from_data(
                vendor_name=vendor_name or "Vendor",
                financial_health=financial_health_key,
                company_age=int(company_age),
                customer_references=int(customer_references),
            )
            m1, m2 = st.columns(2)
            m1.metric(t("risk_score_label"), f"{assessment.risk_score}/10")
            m2.metric(t("escrow_likelihood_label"), assessment.escrow_likelihood)
            st.info(f"**{t('recommendation_label')}:** {assessment.escrow_recommendation}")

st.divider()
st.caption(t("footer_text"))
