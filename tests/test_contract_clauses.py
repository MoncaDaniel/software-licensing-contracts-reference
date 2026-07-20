"""Tests for the sample contract language library."""

from contract_reference.contract_clauses_db import all_clause_names, get_sample_language


def test_sample_language_provided_for_license_grant():
    samples = get_sample_language("License Grant")
    assert len(samples) > 0


def test_sample_language_is_realistic_contract_prose():
    samples = get_sample_language("Security-by-Design Warranty")
    assert "warrant" in samples[0].lower()


def test_audit_rights_language_includes_key_requirement():
    samples = get_sample_language("Audit Rights")
    assert any("audit" in s.lower() for s in samples)


def test_data_access_language_mentions_machine_readable_format():
    samples = get_sample_language("Data Access Rights")
    assert any("machine-readable" in s.lower() or "structured" in s.lower() for s in samples)


def test_incident_reporting_language_mentions_timeline():
    samples = get_sample_language("Incident Reporting (72-hour)")
    assert any("hour" in s.lower() for s in samples)


def test_escrow_language_mentions_source_code_and_build():
    samples = get_sample_language("Source Code Escrow")
    assert any("source code" in s.lower() for s in samples)
    assert any("build" in s.lower() for s in samples)


def test_ai_documentation_language_mentions_training_data():
    samples = get_sample_language("AI Documentation (Training Data, Testing)")
    assert any("training data" in s.lower() for s in samples)


def test_unknown_clause_returns_empty_list_not_error():
    samples = get_sample_language("Totally Made Up Clause")
    assert samples == []


def test_multiple_examples_available_for_license_grant():
    samples = get_sample_language("License Grant")
    assert len(samples) >= 2


def test_multiple_examples_available_for_audit_rights():
    samples = get_sample_language("Audit Rights")
    assert len(samples) >= 2


def test_all_clause_names_nonempty():
    assert len(all_clause_names()) >= 10


def test_all_clauses_have_at_least_one_sample():
    for name in all_clause_names():
        assert len(get_sample_language(name)) >= 1


def test_returned_list_is_a_copy_not_internal_reference():
    samples = get_sample_language("License Grant")
    samples.append("mutated")
    fresh = get_sample_language("License Grant")
    assert "mutated" not in fresh


def test_data_residency_language_mentions_european_union():
    samples = get_sample_language("Data Residency")
    assert any("european union" in s.lower() for s in samples)


def test_support_duration_language_is_adaptable_placeholder():
    samples = get_sample_language("Support Duration")
    assert any("[n]" in s.lower() for s in samples)
