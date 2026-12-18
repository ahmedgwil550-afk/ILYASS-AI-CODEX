from scripts.benchmark import CASES, evaluate_responses, score_response


def test_benchmark_scores_required_concepts():
    case = CASES[0]
    result = score_response(
        "Use a for loop to visit each item in a list. For example, print(item).",
        case,
    )
    assert result["score"] >= 0.75
    assert result["passed"]


def test_benchmark_fails_empty_response():
    result = evaluate_responses({})
    assert result["average_score"] == 0
    assert result["passed"] is False
    assert len(result["cases"]) == len(CASES)
