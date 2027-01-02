## Try it quickly

1. Open **Add notes**.
2. Choose one of the files from the **samples** dropdown (they are also in the `samples/` folder).
3. Click **Analyse and save**, then look at **Action items** and **Saved notes**.

The data on the live site is stored in SQLite and is lost when Render restarts, so the app can look
empty again after a restart. The sample notes are made up. Please do not paste anything private,
because notes are sent to the Groq API to be analysed.

## Decisions I made and why

- **Validate everything the AI returns.** The model's reply is parsed with Pydantic. If it is
  invalid, the app retries once and sends the validation error back to the model. If it is still
  invalid, the user sees a clear error and nothing is saved.
- **Never guess missing information.** Owner and due date are optional. If the notes do not say who
  or when, the tool stores nothing instead of inventing a value. Blank answers such as "unknown"
  or "n/a" are treated as missing.
- **Give the model today's date.** Every request includes today's date and weekday, so a phrase
  like "next Friday" can be turned into a real date.
- **Group tasks by urgency.** Open tasks are sorted into Overdue, Today, This week, Later and
  No date, because "what needs my attention first" is the question I would ask myself. This is
  my own idea for how the tool organises things.
- **Keep the AI behind one module.** Only `organiser/llm.py` talks to the model, and the model
  name and key are settings, so changing provider or model does not touch the rest of the code.
- **Use SQLite.** It needs no setup and is enough for a demo. The trade-off is that the free
  Render instance loses the data on restart.
- **Use `?` placeholders in every SQL query,** so text from notes can never be treated as SQL.
- **Test without the internet.** The tests replace the AI with a fake response, so they run in
  CI without an API key and the suite stays fast and repeatable.
- **Do not add features late.** I chose to make what exists reliable, tested and documented
  instead of adding more.

## How I used AI to build it

I used AI assistants as a pair programmer and a reviewer, and I used the Groq API inside the
product itself.

- **Planning:** to break the brief into stages (data model, prompt, AI call, storage, screens,
  tests, deployment) and to decide what to leave out.
- **Writing code and tests:** to draft the data model, the prompt, the SQLite storage and the
  Streamlit screens, and to suggest tests. I typed or pasted the code into my own project and ran
  it myself.
- **Debugging:** to read error messages from pytest, Ruff, GitHub Actions and Groq and work out
  the cause.
- **In the product:** the Groq model turns messy notes into a summary, a category and action items.

How I checked the AI's work:

- I ran the tests after every change, and added tests for behaviour I cared about (missing owners
  and dates, invalid AI replies, saving and reading data).
- I ran the three sample notes and read the output against what the notes really say.
- I let Ruff and the GitHub Actions pipeline judge the code, not just my own reading.
- I followed my own README on a fresh clone to check that the steps really work.

[Add the names of the tools you used, for example "Claude" or "ChatGPT".]

## One place the AI got it wrong

**What happened:** The AI assistant gave me a starter configuration with the model
`llama-3.3-70b-versatile`. When I ran the app, Groq returned a 404 `model_not_found` error,
because my free account no longer had access to that model. The advice was out of date.

**How I noticed:** the error message from the provider named the model and said it did not exist
or I did not have access to it. It then took me a while to find that the new model name in my
`.env` was not being used: an older value was still being picked up.

**What I did about it:**
- I checked Groq's current model list and switched to `openai/gpt-oss-20b`.
- I changed the code to load the project's `.env` file with `override=True`, so an old value set
  elsewhere on my computer cannot win.
- Because the model name was already a setting and not hard-coded, the fix touched one line.
  I now treat model names in any AI-generated advice as something to verify.

**Smaller mistakes I also caught:** generated code that used `field_validator` without importing
it (the tests failed when pytest collected them), and generated code that failed my Ruff rules
(lines that were too long, a lambda assigned to a name, unsorted imports), which would have
failed the CI pipeline. The tests and Ruff caught them before they reached the repository.

[Optional: add one mistake the Groq model itself made on a sample note, such as an invented date
or owner, and what you changed in the prompt. Look at your saved outputs in `samples/`.]

## Known limitations

- Data is stored in SQLite on the free Render instance, so it is lost on restart.
- Relative dates such as "next Friday" depend on the model reading today's date correctly.
- A vague date such as "the 12th" (no month) may be guessed wrongly, so it should be checked.
- There are no user accounts, so everyone sees the same notes.
- The first load after a period of inactivity is slow, because of the free instance.

## What I would improve with more time

- Move storage to a hosted database such as PostgreSQL so data survives restarts.
- Add user accounts so each person only sees their own notes.
- Ask the user to confirm the AI's guesses for ambiguous dates instead of storing them.
- Add an evaluation set of notes with expected answers, to measure how well the prompt performs
  when I change it.
- Support uploaded files (text, PDF, Word) and sort them into categories.