
from unittest.mock import Mock
import pytest

from organiser.service import OrganiserService


@pytest.fixture
def mock_dependencies():
    llm = Mock()
    storage = Mock()

    storage.save_note.return_value = 1
    storage.save_action_item.return_value = 10

    return llm, storage


def test_process_note_saves_note_and_action_items(mock_dependencies):
    llm, storage = mock_dependencies

    llm.analyse_note.return_value = {
        "summary": "Study for Java",
        "category": "Education",
        "action_items": [
            {
                "task": "Complete Java exercises",
                "owner": None,
                "due_date": None,
                "priority": "medium",
                "status": "open"
            },
            {
                "task": "Review Java notes",
                "owner": None,
                "due_date": None,
                "priority": "low",
                "status": "open"
            }
        ]
    }

    service = OrganiserService(llm, storage)

    result = service.process_note("I need to study Java.")

    storage.save_note.assert_called_once_with(
        "Study for Java",
        "Education"
    )

    assert storage.save_action_item.call_count == 2

    storage.save_action_item.assert_any_call(
        1,
        "Complete Java exercises",
        None,
        None,
        "medium",
        "open"
    )

    storage.save_action_item.assert_any_call(
        1,
        "Review Java notes",
        None,
        None,
        "low",
        "open"
    )

    assert result is not None


def test_process_note_returns_saved_note_id(mock_dependencies):
    llm, storage = mock_dependencies

    llm.analyse_note.return_value = {
        "summary": "Prepare for assessment",
        "category": "Education",
        "action_items": []
    }

    service = OrganiserService(llm, storage)

    result = service.process_note("I have an assessment.")

    assert storage.save_note.return_value == 1
    assert result is not None


def test_process_note_handles_no_action_items(mock_dependencies):
    llm, storage = mock_dependencies

    llm.analyse_note.return_value = {
        "summary": "Team meeting",
        "category": "Work",
        "action_items": []
    }

    service = OrganiserService(llm, storage)

    result = service.process_note("We had a team meeting.")

    storage.save_note.assert_called_once()
    storage.save_action_item.assert_not_called()

    assert result is not None


def test_process_note_handles_empty_note(mock_dependencies):
    llm, storage = mock_dependencies

    service = OrganiserService(llm, storage)

    with pytest.raises(ValueError):
        service.process_note("")

    storage.save_note.assert_not_called()
    storage.save_action_item.assert_not_called()
