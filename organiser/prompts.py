# These rules tell the AI exactly what it must return.
from datetime import date

CATEGORIES = ["Work", "Study", "Personal", "Project", "Other"]

SYSTEM_PROMPT = f"""
You are an assistant that turns messy notes into a short summary and a list of action items.

What to do:
- Write a short summary of the notes (one to three sentences).
- Choose one category from this list: {", ".join(CATEGORIES)}.
- Extract every action item, meaning something a person still needs to do.
- For each action item give the task, owner, due date, priority and status.

Rules:
- Never invent information. Only use what the notes say.
- owner: the person responsible, or null if the notes do not say who.
- due_date: a date in YYYY-MM-DD format, or null if the notes give no date.
- If a date is relative (for example "tomorrow" or "next Friday"), work it out from
  today's date, which is given in the user message.
- priority: "high", "medium" or "low". Use high only for urgent or clearly important
  tasks, and medium when unsure.
- status: always "open".
- Do not turn general discussion, or things that are already done, into action items.
- Return only a JSON object. No markdown and no extra text.
"""

# Shape of the reply. These values are only an example of the format.
RESPONSE_FORMAT = """
{
    "summary": "A short example summary.",
    "category": "Work",
    "action_items": [
        {
            "task": "Example task",
            "owner": null,
            "due_date": null,
            "priority": "medium",
            "status": "open"
        }
    ]
}
"""


# The user message: today's date, the format, then the notes.
def build_user_prompt(notes: str, today: date) -> str:
    return (
        f"Today is {today.isoformat()} ({today.strftime('%A')}).\n\n"
        "Return JSON in this format. The values are only an example, so do not copy them:\n"
        f"{RESPONSE_FORMAT}\n"
        f"Notes to analyse:\n{notes}"
    )