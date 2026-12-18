"""Deterministic benchmark for ILYASS AI CODEX.

The benchmark scores required concepts in model responses. It is a lightweight
regression signal, not a complete measure of correctness or software quality.
"""
import json
from pathlib import Path

CASES = [
    {
        "id": "python-loop",
        "task": "Explain how to iterate over a Python list and give a short example.",
        "required": ["for", "list", "range"],
        "any_of": [["example", "print"]],
    },
    {
        "id": "safe-file-edit",
        "task": "Describe a safe workflow for changing a source file in a repository.",
        "required": ["review", "test", "backup"],
        "any_of": [["diff", "patch"]],
    },
    {
        "id": "debugging",
        "task": "Explain how to investigate a Python exception.",
        "required": ["traceback", "line", "reproduce"],
        "any_of": [["test", "debug"]],
    },
]


def score_response(response, case):
    normalized = response.casefold()
    required_hits = sum(term.casefold() in normalized for term in case["required"])
    any_hits = sum(
        any(term.casefold() in normalized for term in group)
        for group in case.get("any_of", [])
    )
    total = len(case["required"]) + len(case.get("any_of", []))
    score = (required_hits + any_hits) / total if total else 1.0
    return {
        "score": round(score, 3),
        "passed": score >= 0.75,
        "required_hits": required_hits,
        "required_total": len(case["required"]),
        "group_hits": any_hits,
        "group_total": len(case.get("any_of", [])),
    }


def evaluate_responses(responses):
    results = []
    for case in CASES:
        response = responses.get(case["id"], "")
        results.append({
            "id": case["id"],
            "score": score_response(response, case)["score"],
            "passed": score_response(response, case)["passed"],
        })
    average = sum(item["score"] for item in results) / len(results)
    return {"cases": results, "average_score": round(average, 3),
            "passed": all(item["passed"] for item in results)}


def main():
    path = Path("data/benchmark_responses.json")
    if not path.exists():
        print("No benchmark responses found.")
        print("Create data/benchmark_responses.json with one response per case id.")
        print("No model call or training was performed.")
        raise SystemExit(2)
    responses = json.loads(path.read_text(encoding="utf-8"))
    result = evaluate_responses(responses)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("Scores are keyword-based regression signals, not proof of correctness.")


if __name__ == "__main__":
    main()
