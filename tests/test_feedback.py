from app.services.feedback import FeedbackStore

def test_feedback_is_saved_in_sqlite(tmp_path, monkeypatch):
    db = tmp_path / "feedback.sqlite3"
    monkeypatch.setenv("FEEDBACK_DB", str(db))
    store = FeedbackStore()
    result = store.save("Fix a bug", "Suggested a patch", "helpful")
    assert result == {"saved": True, "rating": "helpful"}
    assert db.exists()
