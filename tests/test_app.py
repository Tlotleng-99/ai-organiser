
from unittest.mock import Mock

from organiser.app import create_service
from organiser.service import OrganiserService
from organiser.storage import Storage


def test_create_service_returns_organiser_service(tmp_path):
    llm = Mock()
    db_path = tmp_path / "test.db"

    service = create_service(llm, db_path)

    assert isinstance(service, OrganiserService)


def test_create_service_initialises_storage(tmp_path):
    llm = Mock()
    db_path = tmp_path / "test.db"

    service = create_service(llm, db_path)

    assert isinstance(service.storage, Storage)
    assert db_path.exists()

    service.storage.close()


def test_create_service_connects_llm(tmp_path):
    llm = Mock()

    service = create_service(llm, tmp_path / "test.db")

    assert service.llm is llm

    service.storage.close()


def test_application_processes_and_saves_note(tmp_path):
    llm = Mock()

    llm.analyse_note.return_value = {
        "summary": "Study Python",
        "category": "Education",
        "action_items": [
            {
                "task": "Complete Python exercises",
                "owner": None,
                "due_date": None,
                "priority": "medium",
                "status": "open"
            }
        ]
    }

    service = create_service(
        llm,
        tmp_path / "integration.db"
    )

    result = service.process_note("I need to study Python.")

    items = service.get_all_items()

    assert result["summary"] == "Study Python"
    assert len(items) == 1
    assert items[0]["task"] == "Complete Python exercises"

    service.storage.close()

