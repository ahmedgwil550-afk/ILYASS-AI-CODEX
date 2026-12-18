import sqlite3
from pathlib import Path
from datetime import datetime, timezone

class FeedbackMemory:
    def __init__(self, db_path: Path):
        self.db_path = str(db_path)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                response TEXT NOT NULL,
                rating TEXT NOT NULL,
                created_at TEXT NOT NULL
            )""")

    def save(self, task: str, response: str, rating: str):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO feedback(task,response,rating,created_at) VALUES(?,?,?,?)",
                (task, response, rating, datetime.now(timezone.utc).isoformat()),
            )
