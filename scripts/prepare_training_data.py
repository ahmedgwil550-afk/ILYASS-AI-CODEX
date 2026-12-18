"""Export positive feedback as review-only candidates; this does not train a model."""
import json
import re
from pathlib import Path

from app.services.feedback import FeedbackStore

SECRET_PATTERNS = [
    re.compile(r"""(?i)(api[_-]?key|access[_-]?token|password|secret)\s*[:=]\s*['"]?[^\s,'"]+"""),
    re.compile(r"(?i)-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def looks_sensitive(text: str) -> bool:
    return any(pattern.search(text) for pattern in SECRET_PATTERNS)


def export_candidates(candidates, output: Path):
    output.parent.mkdir(parents=True, exist_ok=True)
    written = skipped = 0
    with output.open("w", encoding="utf-8") as handle:
        for item in candidates:
            task = item["task"].strip()
            answer = item["response"].strip()
            if not task or not answer or looks_sensitive(task) or looks_sensitive(answer):
                skipped += 1
                continue
            handle.write(json.dumps({
                "messages": [
                    {"role": "user", "content": task},
                    {"role": "assistant", "content": answer}
                ],
                "review_status": "REQUIRES_HUMAN_REVIEW"
            }, ensure_ascii=False) + "\n")
            written += 1
    return written, skipped


def main():
    store = FeedbackStore()
    written, skipped = export_candidates(
        store.reviewed_candidates(), Path("data/training_candidates.jsonl")
    )
    print(f"Candidate rows: {written}; skipped by basic secret scan: {skipped}")
    print("Review every row manually before any training.")
    print("No model training was started.")


if __name__ == "__main__":
    main()
