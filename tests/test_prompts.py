from datetime import date

from organiser.prompts import SYSTEM_PROMPT, RESPONSE_FORMAT, build_user_prompt


def test_prompt_includes_notes():
    notes = "John must finish the website."
    assert notes in build_user_prompt(notes, date(2027, 1, 4))


def test_prompt_includes_todays_date_and_weekday():
    prompt = build_user_prompt("Anything", date(2027, 1, 4))
    assert "2027-01-04" in prompt
    assert "Monday" in prompt


def test_prompt_includes_response_format():
    assert RESPONSE_FORMAT in build_user_prompt("Anything", date(2027, 1, 4))


def test_system_prompt_forbids_inventing_information():
    assert "Never invent information" in SYSTEM_PROMPT