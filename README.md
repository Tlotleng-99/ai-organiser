# AI Project Organiser 

An AI-powered project organiser that transforms unstructured notes into meaningful summaries and actionable tasks.

The application uses artificial intelligence to analyse notes, identify important information, categorise content and extract action items. Extracted tasks are stored in a database so they can be managed and tracked.

##  Project Objectives

- Convert unstructured notes into organised information.
- Generate concise AI-powered summaries.
- Automatically categorise notes.
- Extract actionable tasks from notes.
- Identify task priorities, owners and due dates when provided.
- Store notes and action items in an SQLite database.
- Track task progress and completion.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | AI-powered note analysis |
| Pydantic | Data validation |
| SQLite | Database storage |
| Streamlit | Dashboard interface |
| Pytest | Automated testing |
| Git & GitHub | Version control |
| GitHub Actions | CI/CD automation |

##  Project Structure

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
│
├── dashboard.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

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

Add your Groq API configuration:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model
```

Replace the placeholders with your actual Groq API key and supported model name.

**Important:** Never upload your `.env` file or API key to GitHub.

## Running the Application

Start the Streamlit dashboard using:

```bash
streamlit run dashboard.py
```

The application will open in your browser.

You can also access it at:

```text
http://localhost:8501
```

## Running Tests

The project uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

Run individual test files:

```bash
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

##Development Workflow

The project follows an incremental development approach:

1. Write tests before implementing new functionality.
2. Implement the required functionality.
3. Run automated tests using Pytest.
4. Fix errors and improve the implementation.
5. Commit changes using Git.
6. Push changes to GitHub.
7. Use GitHub Actions to automate code checks and testing.

#Project Status

The backend includes AI integration, data validation, service logic and SQLite storage.

The Streamlit dashboard is currently being developed to provide an interface for analysing notes, viewing summaries and managing action items.

**Kuseni Tlotleng**

Software Engineering Student | Aspiring Software & Cloud Developer

GitHub: [Tlotleng-99](https://github.com/Tlotleng-99)
LinkedIn: https://www.linkedin.com/in/kuseni-tlotleng-950080318
---

*Built as a practical software engineering project to explore artificial intelligence, application development, database management and automated testing.*
