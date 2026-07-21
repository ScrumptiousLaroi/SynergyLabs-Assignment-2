import ollama
from config import MODEL_NAME

def build_prompt(test_case, version="v1"):
    """
    Build a prompt for the AI model based on the test case.

    Args:
        test_case (dict): A dictionary containing the test case details.
    """

    prompt = f"""
        You are an impartial AI evaluator.

        Evaluate the model output using the following criteria:

        - Correctness
        - Faithfulness
        - Completeness
        - Instruction Following
        - Tone

        User Input : {test_case['input']}
        System Prompt: {test_case['system_prompt']}
        Model Output: {test_case['model_output']}
        Expected Output: {test_case['expected_output']}

        Return ONLY valid JSON with the following structure:
        {{
            "correctness": 0-5,
            "faithfulness": 0-5,
            "completeness": 0-5,
            "instruction_following": 0-5,
            "tone": 0-5,
            "overall": 0-5,
            "reason": "short explanation of the evaluation"
        }}
    """
    if version == "v1":
        return prompt
    elif version == "v2":
        return prompt

def evaluate_prompt(prompt):
    """
    Evaluate the prompt using the specified AI model.

    Args:
        prompt (str): The prompt to be evaluated.

    Returns:
        dict: The evaluation result as a dictionary.
    """

    response = ollama.chat(
        model = MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format = "json",
        options={
            "temperature": 0,
        }
    )
    return response["message"]["content"]