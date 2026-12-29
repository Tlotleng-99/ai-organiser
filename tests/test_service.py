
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
def test_get_all_items(mock_dependencies):
    llm, storage = mock_dependencies

    storage.get_all_items.return_value = [
        {"id": 1, "task": "Study Java", "status": "open"},
        {"id": 2, "task": "Build Python project", "status": "completed"}
    ]

    service = OrganiserService(llm, storage)

    result = service.get_all_items()

    storage.get_all_items.assert_called_once()
    assert len(result) == 2


def test_get_items_by_status(mock_dependencies):
    llm, storage = mock_dependencies

    storage.get_items_by_status.return_value = [
        {"id": 1, "task": "Study Java", "status": "open"}
    ]

    service = OrganiserService(llm, storage)

    result = service.get_items_by_status("open")

    storage.get_items_by_status.assert_called_once_with("open")
    assert len(result) == 1
    assert result[0]["status"] == "open"


def test_complete_item(mock_dependencies):
    llm, storage = mock_dependencies

    service = OrganiserService(llm, storage)

    service.complete_item(1)

    storage.mark_completed.assert_called_once_with(1)