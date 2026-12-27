import pytest
from pydantic import ValidationError

from organiser.models import (
    ActionItem,
    NoteAnalysis,
    Priority,
    TaskStatus
)

#checking if valid item can be created
def test_create_action_item():
    action = ActionItem(
        task="Complete project",
        owner="John",
        priority=Priority.HIGH
    )

    assert action.task == "Complete project"
    assert action.owner == "John"
    assert action.priority == Priority.HIGH

#im checking my deafult values
def test_action_item_defaults():
    action = ActionItem(task="Prepare presentation")

    assert action.owner is None
    assert action.due_date is None
    assert action.priority == Priority.MEDIUM
    assert action.status == TaskStatus.OPEN

#testing an empty taks and it should not exist
def test_empty_task():
    with pytest.raises(ValidationError):
        ActionItem(task="")

#testing an inavlid priority
def test_invalid_priority():
    with pytest.raises(ValidationError):
        ActionItem(
            task="Complete project",
            priority="urgent"
        )

#testing the ai model anaylisis
def test_note_analysis():
    analysis = NoteAnalysis(
        summary="Project planning meeting",
        category="Work",
        action_items=[
            ActionItem(task="Prepare slides")
        ]
    )

    assert analysis.summary == "Project planning meeting"
    assert analysis.category == "Work"
    assert len(analysis.action_items) == 1
    assert analysis.action_items[0].task == "Prepare slides"