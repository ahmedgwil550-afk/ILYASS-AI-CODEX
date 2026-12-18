import os
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

class FeedbackStore:
    def __init__(self):
        configured = os.getenv("FEEDBACK_DB", "data/feedback.sqlite3")
        self.path = Path(configured).expanduser()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.path) as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task TEXT NOT NULL,
                    response TEXT NOT NULL,
                    rating TEXT NOT NULL CHECK (rating IN ('helpful', 'needs_improvement')),
                    created_at TEXT NOT NULL
                )
            """)

    def save(self, task: str, response: str, rating: str):
        if rating not in {"helpful", "needs_improvement"}:
            raise ValueError("Unsupported feedback rating")
        with sqlite3.connect(self.path) as connection:
            connection.execute(
                "INSERT INTO feedback(task, response, rating, created_at) VALUES (?, ?, ?, ?)",
                (task[:6000], response[:20000], rating, datetime.now(timezone.utc).isoformat()),
            )
        return {"saved": True, "rating": rating}

    def learning_status(self):
        with sqlite3.connect(self.path) as connection:
            rows = connection.execute(
                "SELECT rating, COUNT(*) FROM feedback GROUP BY rating"
            ).fetchall()
        counts = dict(rows)
        helpful = counts.get("helpful", 0)
        needs_work = counts.get("needs_improvement", 0)
        return {
            "total_feedback": helpful + needs_work,
            "helpful": helpful,
            "needs_improvement": needs_work,
            "training_ready": False,
            "message": "Ratings are evaluation signals, not verified training examples. Human review is required."
        }

    def reviewed_candidates(self):
        with sqlite3.connect(self.path) as connection:
            connection.row_factory = sqlite3.Row
            rows = connection.execute(
                "SELECT task, response, rating, created_at FROM feedback WHERE rating='helpful' ORDER BY id"
            ).fetchall()
        return [dict(row) for row in rows]
