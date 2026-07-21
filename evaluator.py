def calculate_metrics(results):
    total = len(results)

    if total== 0:
        return {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "pass_rate": 0.0
        }
    
    metrics = {
        "average_correctness": 0,
        "average_faithfulness": 0,
        "average_completeness": 0,
        "average_instruction_following": 0,
        "average_tone": 0,
        "average_overall": 0
    }

    for result in results:
        metrics["average_correctness"] += result["correctness"]
        metrics["average_faithfulness"] += result["faithfulness"]
        metrics["average_completeness"] += result["completeness"]
        metrics["average_instruction_following"] += result["instruction_following"]
        metrics["average_tone"] += result["tone"]
        metrics["average_overall"] += result["overall"]

    for key in metrics:
        metrics[key] /= total

    return metrics

