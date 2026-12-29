from types import SimpleNamespace

import pytest

from organiser.llm import LlmError, analyse_note


def fake_client(*replies):
    answers = iter(replies)
    def create(**kwargs):
        content = next(answers)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content))])
    return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))

GOOD = '{"summary": "Plan", "category": "Work", "action_items": [{"task": "Send report"}]}'

def test_valid_reply_is_returned():
    result = analyse_note("some notes", client=fake_client(GOOD), model="x")
    assert result.action_items[0].owner is None

def test_invalid_then_valid_retries():
    result = analyse_note("some notes", client=fake_client("not json", GOOD), model="x")
    assert result.summary == "Plan"

def test_invalid_twice_raises():
    with pytest.raises(LlmError):
        analyse_note("some notes", client=fake_client("bad", "bad"), model="x")

def test_empty_note_raises():
    with pytest.raises(LlmError):
        analyse_note("   ", client=fake_client(GOOD), model="x")