from organiser.models import NoteAnalysis


class OrganiserService:
    def __init__(self, llm, storage):
        self.llm = llm
        self.storage = storage


    def process_note(self, note):

        if not note or not note.strip():
            raise ValueError("Note cannot be empty")

        analysis = self.llm.analyse_note(note)
        analysis = NoteAnalysis.model_validate(analysis).model_dump(mode="json")

        note_id = self.storage.save_note(
            analysis["summary"],
            analysis["category"]
        )

 
        for item in analysis["action_items"]:

            self.storage.save_action_item(
                note_id,
                item["task"],
                item.get("owner"),
                item.get("due_date"),
                item["priority"],
                item["status"]
            )

        return {
            "note_id": note_id,
            "summary": analysis["summary"],
            "category": analysis["category"],
            "action_items": analysis["action_items"]
        }
    def get_all_items(self):
        return self.storage.get_all_items()


    def get_items_by_status(self, status):
        return self.storage.get_items_by_status(status)


    def complete_item(self, item_id):
        return self.storage.mark_completed(item_id)
    
    def get_all_notes(self):
        return self.storage.get_all_notes()
    def get_items_by_note_id(self, note_id):
        return self.storage.get_items_by_note_id(note_id)