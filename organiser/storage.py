import sqlite3


class Storage:

    def __init__(self, db_path):
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.create_tables()

    def create_tables(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                summary TEXT NOT NULL,
                category TEXT NOT NULL
            )
        """)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS action_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                note_id INTEGER NOT NULL,
                task TEXT NOT NULL,
                owner TEXT,
                due_date TEXT,
                priority TEXT NOT NULL,
                status TEXT NOT NULL,
                FOREIGN KEY (note_id) REFERENCES notes(id)
            )
        """)

        self.connection.commit()

    def save_note(self, summary, category):
        cursor = self.connection.execute(
            """
            INSERT INTO notes (summary, category)
            VALUES (?, ?)
            """,
            (summary, category)
        )

        self.connection.commit()
        return cursor.lastrowid

    def save_action_item(self, note_id, task, owner,
                         due_date, priority, status):
        cursor = self.connection.execute(
            """
            INSERT INTO action_items
            (note_id, task, owner, due_date, priority, status)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (note_id, task, owner, due_date, priority, status)
        )

        self.connection.commit()
        return cursor.lastrowid
    def get_all_items(self):
        cursor = self.connection.execute(
            """
            SELECT * FROM action_items
            """
        )

        items = cursor.fetchall()
        return [dict(item) for item in items]

    def get_items_by_status(self, status):
        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT * FROM action_items WHERE status = ?",
            (status,)
        )

        return [dict(row) for row in cursor.fetchall()]
    def mark_completed(self, item_id):
        self.connection.execute(
            """
            UPDATE action_items
            SET status = ?
            WHERE id = ?
            """,
            ("done", item_id)
        )

        self.connection.commit()

    def get_all_notes(self):
        cursor = self.connection.execute(
            """
            SELECT * FROM notes
            ORDER BY id DESC
            """
        )

        notes = cursor.fetchall()
        return [dict(note) for note in notes]

    def get_items_by_note_id(self, note_id):
        cursor = self.connection.execute(
            """
            SELECT * FROM action_items
            WHERE note_id = ?
            ORDER BY id
            """,
            (note_id,)
        )

        items = cursor.fetchall()
        return [dict(item) for item in items]

    def close(self):
        self.connection.close()