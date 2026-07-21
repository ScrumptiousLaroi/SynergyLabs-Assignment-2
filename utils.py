import json

def load_test_suite(file_path):
    """
    Load a test suite from a JSON file.

    Args:
        file_path (str): The path to the JSON file containing the test suite.
        """
    with open(file_path, 'r') as file:
        return json.load(file)
    
def parse_verdict(response):
    """
    Parse the evaluation response from the AI model.

    Args:
        response (str): The JSON response from the AI model.
    """

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        print("Invalid json received from model")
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
    