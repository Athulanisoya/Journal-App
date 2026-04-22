import sqlite3
import os

# -------------------------------
# Database Path
# -------------------------------
DB_NAME = "data/journal.db"

# -------------------------------
# Ensure Data Folder Exists
# -------------------------------
def ensure_data_folder():
    os.makedirs("data", exist_ok=True)

# -------------------------------
# Get Database Connection
# -------------------------------
def get_connection():
    ensure_data_folder()
    conn = sqlite3.connect(DB_NAME)
    return conn

# -------------------------------
# Create Table
# -------------------------------
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS journal_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL,
        mood TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()