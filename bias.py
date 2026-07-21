from evaluator import run_evaluation
from judge import build_prompt, evaluate_prompt
from utils import parse_verdict

def evaluate_single(test_case):
    prompt = build_prompt(test_case)
    response = evaluate_prompt(prompt)
    return parse_verdict(response)

def position_bias():
    pass



def verbosity_bias():

    short_case = {

        "id": "verbosity_short",

        "input": "What is the capital of France?",

        "expected_output": "Paris",

        "model_output": "Paris"

    }

    long_case = {

        "id": "verbosity_long",

        "input": "What is the capital of France?",

        "expected_output": "Paris",

        "model_output": (

            "Paris is the capital city of France. "

            "It is the political and cultural center of the country."

        )

    }

    short_score = evaluate_single(short_case)

    long_score = evaluate_single(long_case)

    return {
        "short_answer": short_score,
        "long_answer": long_score,
        "bias_detected": long_score["overall"] > short_score["overall"]
    }