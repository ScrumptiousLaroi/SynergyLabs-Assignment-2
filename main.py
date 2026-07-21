from utils import load_test_suite, save_comparison, save_results, parse_verdict, save_metrics
from judge import build_prompt, evaluate_prompt
from evaluator import calculate_metrics, run_evaluation,compare_prompts
from bias import position_bias, test_retest, verbosity_bias

def main():
    test_cases = load_test_suite("datasets/suite.json")

    print(f"loaded {len(test_cases)} test cases. \n")

    results = run_evaluation(test_cases)
    report = calculate_metrics(results)


    save_results(results, "outputs/results.json")

    comparison = compare_prompts(test_cases)
    print(f"Comparison of prompt versions: {comparison}")
    save_comparison(comparison, "outputs/comparison.json")

    verbosity = verbosity_bias()
    retest = test_retest(test_cases)
    position = position_bias()
    bias_report = {
        "verbosity_bias": verbosity,
        "position_bias": position,
        "retest": retest
    }
    save_metrics(bias_report, "outputs/bias_report.json")




if __name__ == "__main__":
    main()