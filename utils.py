import json

def load_test_suite(file_path):
    """
    Load a test suite from a JSON file.

    Args:
        file_path (str): The path to the JSON file containing the test suite.
        """
    with open(file_path, 'r') as file:
        return json.load(file)
    
import json
import re

def parse_verdict(response):
    """
    Parse the evaluation response from the AI model.

    Args:
        response (str): The response returned by the AI model.

    Returns:
        dict | None
    """

    if not response:
        print("Empty response received from model")
        return None

    # Remove markdown code fences if present
    response = re.sub(r"^```(?:json)?", "", response.strip(), flags=re.IGNORECASE)
    response = re.sub(r"```$", "", response.strip())

    # Try parsing directly
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        pass

    # Extract the first JSON object from the response
    match = re.search(r"\{.*\}", response, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    print("Invalid JSON received from model")
    print("Raw response:")
    print(response)

    return None

def save_results(results, filename):
    with open(filename, 'w') as file:
        json.dump(results, file, indent=4)

def save_metrics(metrics, filename):
    with open(filename, 'w') as file:
        json.dump(metrics, file, indent=4)

def save_comparison(comparison, filename):
    with open(filename, 'w') as file:
        json.dump(comparison, file, indent=4)
    