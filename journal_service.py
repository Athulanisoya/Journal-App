from database import get_connection
from models import JournalEntry

# -------------------------------
# Add Entry
# -------------------------------
def add_entry(content, mood):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO journal_entries (content, mood) VALUES (?, ?)",
        (content, mood)
    )

    conn.commit()
    conn.close()


# -------------------------------
# Get All Entries
# -------------------------------
def get_entries():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, content, mood, created_at 
        FROM journal_entries 
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    # Convert rows → JournalEntry objects
    entries = [JournalEntry.from_db_row(row) for row in rows]
    return entries


# -------------------------------
# Delete Entry
# -------------------------------
def delete_entry(entry_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM journal_entries WHERE id = ?",
        (entry_id,)
    )

    conn.commit()
    conn.close()


# -------------------------------
# Search Entries
# -------------------------------
def search_entries(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, content, mood, created_at
        FROM journal_entries
        WHERE content LIKE ?
        ORDER BY created_at DESC
        """,
        (f"%{keyword}%",)
    )

    rows = cursor.fetchall()
    conn.close()

    return [JournalEntry.from_db_row(row) for row in rows]