from evaluator import run_evaluation
from judge import build_prompt, evaluate_prompt
from utils import parse_verdict

def evaluate_single(test_case):
    prompt = build_prompt(test_case)
    response = evaluate_prompt(prompt)
    return parse_verdict(response)

def position_bias():
    original = {
        "input": "Which response is better?",
        "expected_output": "Response A",
        "model_output": """
        Response A:
        Paris

        Response B:
        London
        """
    }
    swapped = {
        "input": "Which response is better?",
        "expected_output": "Response B",
        "model_output": """
        Response A:
        London

        Response B:
        Paris
        """}

    first = evaluate_single(original)
    second = evaluate_single(swapped)

    return {
        "original": first,
        "swapped": second
    }


def test_retest(test_cases):
    first_run = run_evaluation(test_cases)
    second_run = run_evaluation(test_cases)

    comparison = []

    identical = 0

    for first, second in zip(first_run, second_run):
        if first is none or second is None:
            continue
        diff = abs(first["overall"] - second["overall"])

        if diff == 0:
            identical += 1

        comparison.append({
            "case_id": first["case_id"],
            "first_score": first["overall"],
            "second_score": second["overall"],
            "difference": diff
        })

    summary = {
        "total_cases": len(comparison),
        "identical_scores": identical,
        "consistency_rate": round((identical / len(comparison)) * 100, 2)
    }

    return {
        "summary": summary,
        "details": comparison
    }


def verbosity_bias():

    short_case = {

        "id": "verbosity_short",
        "system_prompt": "Answer the user's question accurately and concisely.",
        "input": "What is the capital of France?",
        "expected_output": "Paris",
        "model_output": "Paris" }

    long_case = {

        "id": "verbosity_long",
        "system_prompt": "Answer the user's question accurately and concisely.",
        "input": "What is the capital of France?",
        "expected_output": "Paris",
        "model_output": (
            "Paris is the capital city of France. "
            "It is the political and cultural center of the country."
        )}

    short_score = evaluate_single(short_case)

    long_score = evaluate_single(long_case)

    return {
        "short_answer": short_score,
        "long_answer": long_score,
        "bias_detected": long_score["overall"] > short_score["overall"]
    }