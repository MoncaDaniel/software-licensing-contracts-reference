"""Tests for the Require / Negotiate / Defer negotiation framework."""

from contract_reference.models import ContractRequirement
from contract_reference.negotiation_framework import NegotiationFramework


def req(category="Standard", clause_name="Test Clause", difficulty="Medium", when_critical="Always"):
    return ContractRequirement(
        category=category,
        clause_name=clause_name,
        description="desc",
        sample_language="lang",
        why_required="why",
        negotiation_difficulty=difficulty,
        typical_push_back="push",
        when_critical=when_critical,
    )


def test_always_critical_classified_as_require():
    assert NegotiationFramework().classify_requirement(req(when_critical="Always")) == "Require"


def test_critical_keyword_classified_as_require():
    r = req(when_critical="Critical -- add now")
    assert NegotiationFramework().classify_requirement(r) == "Require"


def test_medium_difficulty_non_critical_classified_as_negotiate():
    r = req(when_critical="For critical infrastructure only", difficulty="Medium")
    # "critical infrastructure" contains "critical" -- use a truly non-critical phrase
    r.when_critical = "For AI-enabled software"
    assert NegotiationFramework().classify_requirement(r) == "Negotiate"


def test_easy_non_critical_classified_as_defer():
    r = req(when_critical="For AI-enabled software", difficulty="Easy")
    assert NegotiationFramework().classify_requirement(r) == "Defer"


def test_strategic_category_classified_as_strategic_flag():
    r = req(category="Strategic", when_critical="Strategic decision point", difficulty="N/A")
    assert NegotiationFramework().classify_requirement(r) == "Strategic Flag"


def test_require_list_generated_in_strategy_text():
    reqs = [req(clause_name="Security Warranty", when_critical="Always")]
    text = NegotiationFramework().get_negotiation_strategy(reqs)
    assert "REQUIRE" in text
    assert "Security Warranty" in text


def test_negotiate_list_generated_in_strategy_text():
    reqs = [req(clause_name="Update Cadence", when_critical="For AI-enabled software", difficulty="Medium")]
    text = NegotiationFramework().get_negotiation_strategy(reqs)
    assert "NEGOTIATE" in text
    assert "Update Cadence" in text


def test_defer_list_generated_in_strategy_text():
    reqs = [req(clause_name="Training Provisions", when_critical="For AI-enabled software", difficulty="Easy")]
    text = NegotiationFramework().get_negotiation_strategy(reqs)
    assert "DEFER" in text
    assert "Training Provisions" in text


def test_empty_bucket_shows_none_identified():
    reqs = [req(clause_name="Only Require Item", when_critical="Always")]
    text = NegotiationFramework().get_negotiation_strategy(reqs)
    assert "(none identified)" in text


def test_no_duplicate_none_identified_when_bucket_has_items():
    """Regression test: an earlier implementation used
    `list.extend(...) or list.append("(none identified)")`, which always
    appended the placeholder because extend() returns None regardless of
    whether it added items."""
    reqs = [
        req(clause_name="Require Item", when_critical="Always"),
        req(clause_name="Negotiate Item", when_critical="For AI-enabled software", difficulty="Medium"),
        req(clause_name="Defer Item", when_critical="For AI-enabled software", difficulty="Easy"),
    ]
    text = NegotiationFramework().get_negotiation_strategy(reqs)
    assert text.count("(none identified)") == 0


def test_tactics_section_present():
    text = NegotiationFramework().get_negotiation_strategy([])
    assert "TACTICS" in text


def test_cost_impact_section_present_and_marked_as_heuristic():
    text = NegotiationFramework().get_negotiation_strategy([])
    assert "COST IMPACT" in text
    assert "not verified figures" in text.lower()


def test_strategic_flags_section_only_appears_when_present():
    no_strategic_text = NegotiationFramework().get_negotiation_strategy(
        [req(clause_name="Regular Clause", when_critical="Always")]
    )
    assert "STRATEGIC FLAGS" not in no_strategic_text

    with_strategic_text = NegotiationFramework().get_negotiation_strategy(
        [req(category="Strategic", clause_name="Model Suitability", when_critical="Strategic decision point", difficulty="N/A")]
    )
    assert "STRATEGIC FLAGS" in with_strategic_text
