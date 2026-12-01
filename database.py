
import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "data" / "paperpilot.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                summary TEXT,
                word_count INTEGER DEFAULT 0,
                created_at TEXT NOT NULL
            )
        """)


def save_document(filename, summary, word_count):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO documents
            (filename, summary, word_count, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            filename,
            summary,
            word_count,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))


def get_documents():
    with get_connection() as connection:
        cursor = connection.execute("""
            SELECT id, filename, summary, word_count, created_at
            FROM documents
            ORDER BY id DESC
        """)
        return cursor.fetchall()


def delete_document(document_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM documents WHERE id = ?",
            (document_id,)
        )
