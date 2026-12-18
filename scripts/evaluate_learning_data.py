"""Validate the structure of the review-only candidate dataset.

This checks format and review flags only. It does not judge answer correctness,
remove all personal data, approve examples, or train model weights.
"""
import json
from pathlib import Path
import sys


def validate(path: Path):
    if not path.exists():
        print(f"Dataset not found: {path}")
        return 0, 0
    valid = invalid = 0
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                messages = item["messages"]
                assert isinstance(messages, list) and len(messages) == 2
                assert messages[0]["role"] == "user" and messages[0]["content"].strip()
                assert messages[1]["role"] == "assistant" and messages[1]["content"].strip()
                assert item["review_status"] == "REQUIRES_HUMAN_REVIEW"
                valid += 1
            except (ValueError, KeyError, TypeError, AssertionError):
                print(f"Invalid candidate at line {line_number}")
                invalid += 1
    print(f"Structurally valid: {valid}; invalid: {invalid}")
    print("Human review is still mandatory. No fine-tuning was performed.")
    return valid, invalid


if __name__ == "__main__":
    _, invalid_count = validate(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/training_candidates.jsonl"))
    raise SystemExit(1 if invalid_count else 0)
