from app.services.feedback import FeedbackStore
from scripts.prepare_training_data import looks_sensitive

def test_learning_status_is_honest(tmp_path, monkeypatch):
    monkeypatch.setenv("FEEDBACK_DB", str(tmp_path / "feedback.sqlite3"))
    store = FeedbackStore()
    store.save("Explain a loop", "A loop repeats work.", "helpful")
    status = store.learning_status()
    assert status["total_feedback"] == 1
    assert status["helpful"] == 1
    assert status["training_ready"] is False

def test_secret_scanner():
    assert looks_sensitive("api_key = 'abc123'")
    assert not looks_sensitive("Explain a Python function")
