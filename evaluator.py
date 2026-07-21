from judge import build_prompt, evaluate_prompt
from utils import parse_verdict

def calculate_metrics(results):
    total = len(results)

    metrics = {
        "total_cases": total,
        "average_correctness": 0,
        "average_faithfulness": 0,
        "average_completeness": 0,
        "average_instruction_following": 0,
        "average_tone": 0,
        "average_overall": 0,
        "pass_rate": 0
    }

    passed = 0

    for result in results:
        metrics["average_correctness"] += result["correctness"]
        metrics["average_faithfulness"] += result["faithfulness"]
        metrics["average_completeness"] += result["completeness"]
        metrics["average_instruction_following"] += result["instruction_following"]
        metrics["average_tone"] += result["tone"]
        metrics["average_overall"] += result["overall"]

        if result["overall"] >= 3:
            passed += 1

    for key in [
        "average_correctness",
        "average_faithfulness",
        "average_completeness",
        "average_instruction_following",
        "average_tone",
        "average_overall"
    ]:
        metrics[key] /= total

    metrics["pass_rate"] = passed / total

    return metrics

def run_evaluation(test_cases, prompt_version="v1"):
    results = []

    for test in test_cases:
        prompt = build_prompt(test, prompt_version)
        response=evaluate_prompt(prompt)
        verdict = parse_verdict(response)
        if verdict:
            verdict["case_id"] = test.get("id")
            results.append(verdict)
    return results

def compare_prompts(test_cases):
    results_v1 = run_evaluation(test_cases, "v1")

    results_v2 = run_evaluation(test_cases, "v2")

    report_v1 = calculate_metrics(results_v1)

    report_v2 = calculate_metrics(results_v2)

    return {
        "Prompt V1": report_v1,
        "Prompt V2": report_v2,
        "winner": (
            "Prompt V1"
            if report_v1["average_overall"] >= report_v2["average_overall"]
            else "Prompt V2"
        )}