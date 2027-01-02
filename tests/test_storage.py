import pytest

from organiser.storage import Storage


@pytest.fixture
def storage(tmp_path):
    db = Storage(str(tmp_path / "test.db"))
    yield db
    db.close()


def test_save_note(storage):
    note_id = storage.save_note(
        summary="Study for Java quiz",
        category="Study"
    )

    assert note_id is not None

def test_save_action_item(storage):
    note_id = storage.save_note(
        summary="Study plan",
        category="Study"
    )

    item_id = storage.save_action_item(
        note_id=note_id,
        task="Study Java",
        owner=None,
        due_date=None,
        priority="medium",
        status="open"
    )

    assert item_id is not None

def test_get_all_items(storage):
    note_id = storage.save_note("Study plan", "Study")

    storage.save_action_item(
        note_id, "Study Java", None, None, "medium", "open"
    )

    items = storage.get_all_items()

    assert len(items) == 1
    assert items[0]["task"] == "Study Java"
def test_get_items_by_status(storage):
    note_id = storage.save_note(
        summary="Study plan",
        category="Study"
    )

    storage.save_action_item(
        note_id=note_id,
        task="Study Java",
        owner=None,
        due_date=None,
        priority="medium",
        status="open"
    )

    storage.save_action_item(
        note_id=note_id,
        task="Write tests",
        owner=None,
        due_date=None,
        priority="low",
        status="completed"
    )

    items = storage.get_items_by_status("open")
    assert len(items) == 1
    assert items[0]["task"] == "Study Java"
    assert items[0]["status"] == "open"

def test_filter_items_by_status(storage):
    note_id = storage.save_note("Study plan", "Study")
    storage.save_action_item(
        note_id, "Study Java", None, None, "medium", "open"
    )
    items = storage.get_items_by_status("open")
    assert len(items) == 1
    assert items[0]["status"] == "open"


def test_mark_item_completed(storage):
    note_id = storage.save_note("Study plan", "Study")

    item_id = storage.save_action_item(
        note_id, "Study Java", None, None, "medium", "open"
    )

    storage.mark_completed(item_id)

    items = storage.get_items_by_status("done")

    assert len(items) == 1
    assert items[0]["status"] == "done"

def test_get_all_notes(storage):
    storage.save_note("Team meeting", "Work")
    storage.save_note("Study Python", "Education")

    notes = storage.get_all_notes()

    assert len(notes) == 2
    assert notes[0]["summary"] == "Study Python"
    assert notes[1]["summary"] == "Team meeting"

def test_get_items_by_note_id(storage):
    note_id = storage.save_note("Team meeting", "Work")

    storage.save_action_item(
        note_id,
        "Complete project",
        None,
        None,
        "high",
        "open"
    )

    items = storage.get_items_by_note_id(note_id)

    assert len(items) == 1
    assert items[0]["task"] == "Complete project"
    assert items[0]["note_id"] == note_id
