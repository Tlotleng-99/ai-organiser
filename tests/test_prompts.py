from organiser.prompts import (
    SYSTEM_PROMPT,
    RESPONSE_FORMAT,
    build_prompt
)


def test_prompt_includes_notes():
    notes = "John must finish the website."
    prompt = build_prompt(notes)

    assert notes in prompt


def test_prompt_includes_system_instructions():
    prompt = build_prompt("Prepare the presentation.")

    assert SYSTEM_PROMPT in prompt


def test_prompt_includes_response_format():
    prompt = build_prompt("Prepare the presentation.")

    assert RESPONSE_FORMAT in prompt