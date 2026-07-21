from utils import load_test_suite, save_results, parse_verdict, save_metrics
from judge import build_prompt, evaluate_prompt
from evaluator import calculate_metrics


def main():
    test_cases = load_test_suite("datasets/suite.json")

    print(f"loaded {len(test_cases)} test cases. \n")

    results = []

    for test in test_cases:       
        prompt = build_prompt(test)
        evaluation = evaluate_prompt(prompt)
        verdict = parse_verdict(evaluation)
        if verdict:
            results.append(verdict)

    save_results(results, "outputs/results.json")

    report = calculate_metrics(results)
    save_metrics(report, "outputs/metrics.json")

if __name__ == "__main__":
    main()