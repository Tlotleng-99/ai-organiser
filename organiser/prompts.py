#rules below are actually tell my ai what its expected to give me
SYSTEM_PROMPT = """
You are an AI assistant that organises messy notes.

Your responsibilities are:
- Summarise the notes.
- Categorise the notes.
- Extract actionable tasks.
- Identify task owners when provided.
- Identify due dates when provided.
- Assign a priority to each task.

Rules:
- Do not invent information.
- Use null when an owner is not provided.
- Use null when a due date is not provided.
- Priority must be low, medium or high.
- Default task status must be open.
- Return only valid JSON.
"""
#im using json to ally my ai to understnad and process ai responses

RESPONSE_FORMAT = """
{
    "summary": "Project planning meeting",
    "category": "Work",
    "action_items": [
        {
            "task": "Complete the website",
            "owner": "John",
            "due_date": null,
            "priority": "high",
            "status": "open"
        }
    ]
}
"""
#here im actually combining my prompts together
def build_prompt(notes: str) -> str:
    return f"""
    {SYSTEM_PROMPT}

    Expected response format:
    {RESPONSE_FORMAT}

    Notes to analyse:
    {notes}
    """