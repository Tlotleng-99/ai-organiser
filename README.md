
# AI Project Organiser

An AI-powered project organiser that transforms unstructured notes into meaningful summaries and actionable tasks.

The application uses the Groq API to analyse notes, identify important information, categorise content and extract action items. Notes and tasks are stored in an SQLite database and managed through an interactive Streamlit dashboard.

## Project Objectives

- Convert unstructured notes into organised information.
- Generate concise AI-powered summaries.
- Automatically categorise notes.
- Extract actionable tasks from notes.
- Identify task priorities, owners and due dates when provided.
- Store notes and action items in SQLite.
- Track task progress and completion.

## Features

### AI Note Analysis
- Generate summaries from unstructured notes.
- Automatically categorise notes.
- Extract action items.
- Identify task priorities, owners and due dates.

### Interactive Dashboard
- Display total, open and completed task counts.
- Analyse and save new notes.
- View and filter action items by status.
- Mark tasks as done.
- View previously saved notes and their associated action items.

### Database Management
- Persistent SQLite storage.
- Relational mapping between notes and action items.
- Retrieve saved notes and associated tasks.

### Testing and Automation
- Automated unit tests using Pytest.
- Code quality checks using Ruff.
- Continuous integration using GitHub Actions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | AI-powered note analysis |
| Pydantic | Data validation |
| SQLite | Database storage |
| Streamlit | Dashboard interface |
| Pytest | Automated testing |
| Ruff | Code quality and linting |
| Git & GitHub | Version control |
| GitHub Actions | CI automation |

## Project Structure

```text
ai-organiser/
│
├── organiser/
│   ├── __init__.py
│   ├── app.py
│   ├── llm.py
│   ├── models.py
│   ├── prompts.py
│   ├── service.py
│   └── storage.py
│
├── tests/
│   ├── test_app.py
│   ├── test_llm.py
│   ├── test_models.py
│   ├── test_prompts.py
│   ├── test_service.py
│   └── test_storage.py
│
├── samples/
├── .github/
│   └── workflows/
├── dashboard.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Architecture Overview

The application follows a layered architecture to separate the user interface, business logic, AI integration and database operations.

- **Presentation Layer:** Streamlit dashboard.
- **Service Layer:** Coordinates note analysis and task management.
- **AI Layer:** Groq API integration and prompt management.
- **Validation Layer:** Pydantic models.
- **Storage Layer:** SQLite database operations.

### Application Workflow

1. The user submits unstructured notes.
2. The service sends the notes for AI analysis.
3. Pydantic validates the generated response.
4. The summary and action items are stored in SQLite.
5. The dashboard displays the results.
6. The user manages and tracks task completion.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Tlotleng-99/ai-organiser.git
```

### 2. Navigate into the project

```bash
cd ai-organiser
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model
```

Replace the placeholders with your actual Groq API key and supported model name.

**Important:** Never upload your `.env` file or API key to GitHub.

## Running the Application

Start the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

Open the application in your browser:

http://localhost:8501

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run individual test files:

```bash
python -m pytest tests/test_app.py -v
python -m pytest tests/test_llm.py -v
python -m pytest tests/test_models.py -v
python -m pytest tests/test_prompts.py -v
python -m pytest tests/test_service.py -v
python -m pytest tests/test_storage.py -v
```

Run a specific test:

```bash
python -m pytest tests/test_storage.py::test_save_note -v
```

## Code Quality

Run Ruff to check code quality:

```bash
ruff check .
```

Automatically fix supported linting errors:

```bash
ruff check . --fix
```

## Continuous Integration

GitHub Actions automatically runs checks when changes are pushed to the repository.

The CI pipeline includes:

- Python environment setup.
- Dependency installation.
- Code compilation.
- Ruff linting.
- Automated Pytest execution.

## Development Workflow

The project follows an incremental, test-driven development approach:

1. Write tests for new functionality.
2. Implement the required functionality.
3. Run automated tests.
4. Fix errors and improve the implementation.
5. Commit changes using Git.
6. Push changes to GitHub.
7. Verify the GitHub Actions pipeline.

## Future Improvements

- Deploy the dashboard to the cloud.
- Add user authentication.
- Introduce task editing and deletion.
- Add email reminders for upcoming deadlines.
- Support additional AI providers.

## Project Status

Core functionality is complete.

- [x] AI integration
- [x] Data validation
- [x] SQLite storage
- [x] Streamlit dashboard
- [x] Action item management
- [x] Saved notes
- [x] Automated testing
- [x] CI automation
- [ ] Cloud deployment

## Author

**Kuseni Tlotleng**

Software Engineering Student | Aspiring Software & Cloud Developer

- GitHub: [Tlotleng-99](https://github.com/Tlotleng-99)
- LinkedIn: [Kuseni Tlotleng](https://www.linkedin.com/in/kuseni-tlotleng-950080318/)

---

*Built as a practical software engineering project to explore artificial intelligence, application development, database management and automated testing.*
