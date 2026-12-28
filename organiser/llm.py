import os
from datetime import date
from typing import Optional

from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError

from organiser.models import NoteAnalysis
from organiser.prompts import SYSTEM_PROMPT, build_user_prompt

load_dotenv(override=True)


class LlmError(Exception):
    """The AI call failed or returned unusable data."""


def _default_client():
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")
    if not api_key or not model:
        raise LlmError("GROQ_API_KEY and GROQ_MODEL must be set in your .env file.")
    return Groq(api_key=api_key), model


def analyse_note(text: str, today: Optional[date] = None,
                 client=None, model: Optional[str] = None) -> NoteAnalysis:
    if not text.strip():
        raise LlmError("The note is empty, so there is nothing to analyse.")

    if client is None:
        client, model = _default_client()

    today = today or date.today()
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_user_prompt(text, today)},
    ]

    for attempt in range(2):                      # one try, one retry
        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0,
                response_format={"type": "json_object"},
            )
            raw = response.choices[0].message.content
        except Exception as err:
            raise LlmError(f"The AI request failed: {err}") from err

        try:
            return NoteAnalysis.model_validate_json(raw)
        except ValidationError as err:
            if attempt == 1:
                raise LlmError(f"The AI returned invalid data twice: {err}") from err
            messages.append({"role": "assistant", "content": raw})
            messages.append({
                "role": "user",
                "content": f"That was invalid: {err}. Return only valid JSON in the required format.",
            })