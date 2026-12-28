from organiser.storage import Storage
from organiser.service import OrganiserService


def create_service(llm, db_path="organiser.db"):
    storage = Storage(db_path)

    service = OrganiserService(
        llm=llm,
        storage=storage
    )

    return service