import pytest

from app.errors import LLMOutputError
from app.schemas import AskRequest, parse_answer


@pytest.fixture
def good_json() -> str:
    return '{"text": "20 days", "citations": [{"doc_id": "hr.pdf", "page": 3, "quote": "20 days of leave"}]}'


def test_parse_good(good_json):
    assert parse_answer(good_json).citations[0].page == 3


def test_parse_bad():
    bad_json = '{"text": "20 days", "citations": [{"doc_id": "hr.pdf", "quote": "20 days of leave"}]}'
    with pytest.raises(LLMOutputError):
        parse_answer(bad_json)


def test_ask_request_top_k_0():
    with pytest.raises(ValueError):
        AskRequest(question="What is leave policy?", top_k=0)


def test_ask_request_top_k_25():
    with pytest.raises(ValueError):
        AskRequest(question="What is the leave policy?", top_k=25)


def test_ask_request_blank_question():
    with pytest.raises(ValueError):
        AskRequest(question="   ", top_k=5)


def test_parse_answer_with_invalid_json():
    invalid_json = '{"text": "20 days", "citations": [{"doc_id": "hr.pdf", "page": 3, "quote": "20 days of leave"}'
    with pytest.raises(LLMOutputError):
        parse_answer(invalid_json)


def test_parse_answer_with_missing_fields():
    missing_fields_json = '{"text": "20 days"}'
    with pytest.raises(LLMOutputError):
        parse_answer(missing_fields_json)


def test_parse_answer_with_invalid_json_format():
    invalid_json = '{"text": "20 days", "citations": [{"doc_id": "hr.pdf", "page": 3, "quote": "20 days of leave"}'
    with pytest.raises(LLMOutputError):
        parse_answer(invalid_json)
