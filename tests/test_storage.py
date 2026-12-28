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
