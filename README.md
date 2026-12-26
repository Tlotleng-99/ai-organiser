# ai-organiser
# AI Organiser

An AI-powered tool that turns messy notes into a short summary and a list of action items, then keeps those items in one place so I can see what is due, what is done and what matters most. It can also sort uploaded notes files into categories.

Built for The Innoverse Junior Developer application.

> **Status:** [TODO: say honestly what works today and what does not yet]

## What it does

- **Makes sense of notes.** Paste meeting notes, a voice-note transcript or any messy text. It returns a short summary and action items, with an owner and a due date only when the text gives them.
- **Keeps me organised.** Every action item is stored in one place across all notes, with a status (open or done), a priority and a link back to the note it came from.
- **My own idea:** [TODO: describe the one creative feature you chose, for example grouping by project, a "today" view, or sorting uploaded files into categories, and why you would use it yourself]

[TODO: add one or two screenshots in a `docs/` folder and link them here]

## How to run it

Requirements: Python 3.10 or newer.

```bash
git clone https://github.com/Tlotleng-99/ai-organiser.git
cd ai-organiser

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # then open .env and add your own key
streamlit run app.py
```

Open the address that Streamlit prints (usually http://localhost:8501).

### Settings

| Variable | What it is |
|---|---|
| `AI_API_KEY` | Your API key for the AI provider. Never commit this. |
| `AI_MODEL` | The model name to use. [TODO: say which one you tested with] |

The `.env` file is ignored by Git. Only `.env.example` is in the repository.

### Run the tests

```bash
pytest
```

The tests use a fake AI response, so they run without an internet connection or an API key.

## Try it with the sample notes

The `samples/` folder has three different sets of notes to test with:

| File | What it tests |
|---|---|
| `meeting_notes.txt` | [TODO: for example, clear owners and dates] |
| `voice_note.txt` | [TODO: for example, rambling text with relative dates like "next Friday"] |
| `study_plan.txt` | [TODO: for example, tasks with no clear owner or date] |

[TODO: add the output you got for each sample, or link to a saved output file]

## How it works

```
notes (text or uploaded file)
        |
        v
  service.py  -- adds today's date, calls --> llm.py --> AI model
        |                                         |
        |  <-- JSON reply, validated by models.py <-
        v
  storage.py (SQLite)  -->  app.py (Streamlit screens)
```

- `organiser/models.py` defines what a valid result looks like (Pydantic).
- `organiser/prompts.py` holds the prompt.
- `organiser/llm.py` is the only file that talks to the AI, so changing provider means changing one file.
- `organiser/storage.py` saves and queries notes and action items in SQLite.
- `organiser/service.py` ties these together.

## Decisions I made and why

[TODO: write 4 to 6 short decisions in your own words. Ideas to cover:]

- **Why Python and Streamlit:** [TODO]
- **Why SQLite:** [TODO]
- **Why the AI must return JSON that I validate:** [TODO]
- **Why missing owners and dates stay empty instead of being guessed:** [TODO]
- **Why I pass today's date to the model:** [TODO]
- **Why I chose my creative feature:** [TODO]

## Hard cases I handled

| Case | What the tool does |
|---|---|
| No owner in the notes | [TODO] |
| No due date in the notes | [TODO] |
| Relative dates such as "next Friday" | [TODO] |
| The AI returns invalid JSON | [TODO, for example retry once, then show a clear error] |
| Empty or unreadable input | [TODO] |

## How I used AI to build it

[TODO: be specific and honest. Which AI tools did you use, for what (planning, writing the prompt, writing code, writing tests, debugging), and how did you check what they produced?]

## One place the AI got it wrong

**What happened:** [TODO: describe a real example, such as an invented date, a wrong owner, invalid JSON or a bug in generated code]

**How I noticed:** [TODO]

**What I did about it:** [TODO]

## Known limitations

[TODO: list what does not work yet or only works sometimes. Being honest here is a strength.]

## What I would improve with more time

[TODO: for example, better duplicate detection, reminders, sign-in for multiple users, deployment, support for more file types]

## Privacy

Notes and uploaded files are sent to the AI provider to be analysed. Do not use documents that contain sensitive personal information. The sample notes in this repository are made up.

## Author

Kuseni Tlotleng
GitHub: https://github.com/Tlotleng-99
LinkedIn: https://www.linkedin.com/in/kuseni-tlotleng-950080318