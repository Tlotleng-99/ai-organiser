# AI Project Organiser

An AI-powered project organiser that transforms unstructured notes into structured summaries, categories and actionable tasks.

The application uses a Large Language Model (LLM) to analyse notes, identify important information and extract action items. It stores notes and tasks in an SQLite database, allowing users to track their progress and manage completed work through an interactive dashboard.

## Live Application

**Live Demo:** https://ai-organiser-g66n.onrender.com

**GitHub Repository:** https://github.com/Tlotleng-99/ai-organiser

## Project Overview

The AI Project Organiser was developed to help users organise meeting notes, project discussions and everyday tasks.

Instead of manually extracting tasks from lengthy notes, users can submit unstructured text and let the AI organise the information into a structured format.

The application identifies:
- A short summary of the submitted notes.
- An appropriate category for the notes.
- Action items and tasks.
- Task owners, when explicitly provided.
- Due dates, when explicitly provided.
- Task priorities.
- Task completion status.

The application also provides a dashboard for viewing saved notes, monitoring tasks and tracking progress.

## Features

### AI Note Analysis
- Analyse unstructured notes using the Groq API.
- Generate concise summaries.
- Automatically categorise notes.
- Extract actionable tasks from submitted information.
- Identify task owners and due dates when provided.
- Assign priorities to extracted tasks.

### Dashboard
- View total tasks.
- Monitor open tasks.
- Monitor completed tasks.
- Get an overview of project progress.

### Action Item Management
- View extracted action items.
- Filter tasks by status.
- View task owners, due dates and priorities.
- Mark tasks as completed.
- Track outstanding work.

### Saved Notes
- Store analysed notes in an SQLite database.
- Retrieve previously saved notes.
- View summaries and categories.
- View action items associated with each note.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | AI-powered note analysis |
| Pydantic | Data validation and structured AI responses |
| SQLite | Database and data storage |
| Streamlit | Interactive web application |
| Pytest | Automated testing |
| Ruff | Code linting and quality checks |
| Git | Version control |
| GitHub | Source code management |
| GitHub Actions | Continuous Integration (CI) |
| Render | Cloud deployment |

## Application Architecture

The application follows a modular structure, separating the user interface, AI integration, business logic, data models and database operations.

### Main Components

- **dashboard.py:** Provides the Streamlit dashboard and application interface.
- **organiser/llm.py:** Handles communication with the Groq API and AI response processing.
- **organiser/prompts.py:** Contains the system instructions and prompt-building logic.
- **organiser/models.py:** Defines and validates the application's data models.
- **organiser/service.py:** Handles business logic and coordinates application operations.
- **organiser/storage.py:** Manages SQLite database operations.
- **tests/:** Contains automated tests for the application's main components.

### Application Workflow

1. The user submits unstructured notes through the Streamlit interface.
2. The application sends the notes to the AI integration.
3. The Groq API analyses the information and returns structured data.
4. Pydantic validates the AI response.
5. The service layer processes the validated information.
6. The summary, category and action items are stored in SQLite.
7. The dashboard displays the organised information.
8. Users can monitor tasks and mark completed items.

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
├── screenshots/
│
├── dashboard.py
├── app.py
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or newer.
- Git.
- A Groq account and API key.

### 1. Clone the Repository

```bash
git clone https://github.com/Tlotleng-99/ai-organiser.git
```

Navigate into the project directory:

```bash
cd ai-organiser
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Git Bash:**

```bash
source .venv/Scripts/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

You can use `.env.example` as a reference.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Replace `your_groq_api_key` with your actual Groq API key.

**Security:** Never commit your `.env` file or expose your API key in source code. The `.env` file is excluded through `.gitignore`.

### 5. Run the Application

Start the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## Testing

The application uses Pytest for automated testing.

Run the complete test suite:

```bash
pytest -v
```

The test suite covers:

- Application functionality.
- AI integration.
- Data model validation.
- Prompt construction.
- Business logic.
- Database operations.

### Code Quality

The project uses Ruff to check code quality and formatting issues.

Run Ruff:

```bash
ruff check .
```

Automatically fix supported linting issues:

```bash
ruff check . --fix
```

## Continuous Integration (CI/CD)

GitHub Actions is used to automate code quality checks and testing.

The workflow is configured to run checks when changes are pushed to GitHub.

The pipeline includes:

1. Setting up the Python environment.
2. Installing project dependencies.
3. Running Ruff code quality checks.
4. Running automated tests with Pytest.

This helps identify issues before changes are merged or deployed.

## Cloud Deployment

The application is deployed using **Render**.

### Deployment Configuration

| Setting | Configuration |
|---|---|
| Hosting platform | Render |
| Runtime | Python 3 |
| Branch | main |
| Build command | `pip install -r requirements.txt` |
| Start command | `streamlit run dashboard.py --server.address 0.0.0.0 --server.port $PORT` |
| Deployment region | Frankfurt, Germany |
| Compute | Free instance |

### Environment Variables

The following environment variables are configured securely in Render:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

The application is configured for automatic deployment when new commits are pushed to the connected GitHub repository.

### Deployment Considerations

- The free Render instance can spin down after a period of inactivity.
- The application may take some time to load after being idle.
- The free instance does not provide persistent disk storage.
- SQLite data may be lost when the service restarts or is redeployed.

The current deployment is intended for demonstration and portfolio purposes.

## Future Improvements

Potential future enhancements include:

- User authentication and account management.
- Persistent cloud database storage.
- Project creation and organisation.
- Improved task management and filtering.
- More advanced AI-powered project insights.
- Additional dashboard analytics.
- Better error handling and user feedback.

## Project Status

The application has been developed, tested and deployed.

Current capabilities include AI-powered note analysis, structured task extraction, SQLite storage, task management, dashboard reporting, automated testing and cloud deployment.

## Author

**Kuseni Tlotleng**

Software Engineering Student | Aspiring Cloud Engineer 

- GitHub: https://github.com/Tlotleng-99

