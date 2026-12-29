from organiser.service import OrganiserService
from organiser.storage import Storage


def create_service(llm, db_path="organiser.db"):
    storage = Storage(db_path)

    service = OrganiserService(
        llm=llm,
        storage=storage
    )

    return service