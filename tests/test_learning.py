import json

from scripts.prepare_training_data import export_candidates, looks_sensitive


def test_learning_status_is_honest(tmp_path, monkeypatch):
    from app.services.feedback import FeedbackStore
    monkeypatch.setenv("FEEDBACK_DB", str(tmp_path / "feedback.sqlite3"))
    store = FeedbackStore()
    store.save("Explain a loop", "A loop repeats work.", "helpful")
    status = store.learning_status()
    assert status["total_feedback"] == 1
    assert status["helpful"] == 1
    assert status["training_ready"] is False


def test_secret_scanner():
    assert looks_sensitive("api_key = 'abc123'")
    assert looks_sensitive("password: topsecret")
    assert looks_sensitive("-----BEGIN RSA PRIVATE KEY-----")
    assert not looks_sensitive("Explain a Python function")


def test_export_writes_valid_jsonl_and_skips_secrets(tmp_path):
    output = tmp_path / "candidates.jsonl"
    candidates = [
        {"task": "Explain a loop", "response": "A loop repeats work."},
        {"task": "Use this api_key='secret123'", "response": "Unsafe example."},
        {"task": "  ", "response": "Empty task."},
    ]
    written, skipped = export_candidates(candidates, output)
    assert (written, skipped) == (1, 2)
    lines = output.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    row = json.loads(lines[0])
    assert row["review_status"] == "REQUIRES_HUMAN_REVIEW"
    assert row["messages"][0]["content"] == "Explain a loop"
