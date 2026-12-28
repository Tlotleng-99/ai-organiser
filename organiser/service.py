class OrganiserService:
    def __init__(self, llm, storage):
        self.llm = llm
        self.storage = storage


    def process_note(self, note):

        if not note or not note.strip():
            raise ValueError("Note cannot be empty")

        analysis = self.llm.analyse_note(note)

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