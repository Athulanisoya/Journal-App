from datetime import datetime

class JournalEntry:
    def __init__(self, content, mood, created_at=None, entry_id=None):
        self.id = entry_id
        self.content = content
        self.mood = mood
        self.created_at = created_at or datetime.now()

    def __repr__(self):
        return f"<JournalEntry(id={self.id}, mood={self.mood}, created_at={self.created_at})>"

    def to_dict(self):
        return {
            "id": self.id,
            "content": self.content,
            "mood": self.mood,
            "created_at": self.created_at
        }

    @staticmethod
    def from_db_row(row):
        """
        Convert a DB row (tuple) into a JournalEntry object
        Expected format: (id, content, mood, created_at)
        """
        return JournalEntry(
            content=row[1],
            mood=row[2],
            created_at=row[3],
            entry_id=row[0]
        )