"""Tests for the contract-context questionnaire, using injected input/print
so no real stdin/stdout is needed."""

from contract_reference.models import ContractContext
from contract_reference.questionnaire import ContractQuestionnaire


def make_questionnaire(answers):
    it = iter(answers)
    return ContractQuestionnaire(input_fn=lambda _prompt: next(it), print_fn=lambda *_a, **_k: None)


def test_capture_contract_type_vendor():
    answers = ["Product X", "1", "1", "no", "no", "", "5"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.contract_type == "Vendor"


def test_capture_contract_type_customer():
    answers = ["Product X", "2", "1", "1", "no", "no", ""]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.contract_type == "Customer"


def test_capture_software_type_for_vendor_path():
    answers = ["Signaling", "1", "2", "no", "no", "", "10"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.software_type == "Critical Infrastructure"


def test_capture_licensing_model_for_customer_path():
    answers = ["Platform", "2", "2", "1", "no", "no", ""]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.licensing_model == "SaaS"


def test_capture_customer_type_for_customer_path():
    answers = ["Platform", "2", "1", "2", "no", "no", ""]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.customer_type == "Critical Infrastructure"


def test_handle_industrial_data_question():
    answers = ["Product", "1", "1", "yes", "no", "", "3"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.handles_industrial_data is True


def test_handle_ai_question():
    answers = ["Product", "1", "1", "no", "yes", "", "3"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.has_ai is True


def test_target_markets_parsed():
    answers = ["Product", "1", "1", "no", "no", "EU, US, Asia", "3"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.target_countries == ["EU", "US", "Asia"]


def test_support_duration_captured_for_vendor_path():
    answers = ["Product", "1", "1", "no", "no", "", "7"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.support_duration_years == 7


def test_support_duration_not_asked_for_customer_path():
    answers = ["Product", "2", "1", "1", "no", "no", ""]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.support_duration_years is None


def test_returns_valid_contract_context_object():
    answers = ["Product", "1", "1", "no", "no", "", "3"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert isinstance(context, ContractContext)


def test_out_of_range_selection_falls_back_to_default():
    answers = ["Product", "99", "1", "no", "no", "", "3"]
    q = make_questionnaire(answers)
    context = q.ask_user()
    assert context.contract_type == "Vendor"
