# LLM-as-a-Judge Evaluation Pipeline

## Overview

This project implements an automated **LLM-as-a-Judge evaluation framework** capable of assessing AI-generated responses against expected outputs using a structured evaluation rubric.

Instead of relying on human annotators, the system uses a local Large Language Model (Qwen2.5:3B via Ollama) to evaluate responses based on multiple qualitative dimensions including correctness, faithfulness, completeness, instruction following, and tone.

The framework also includes prompt comparison, bias analysis, and automated metric generation to evaluate the reliability of the judge itself.

---

# Features

- Local LLM Judge using **Qwen2.5:3B**
- Runs completely offline using **Ollama**
- Automated evaluation pipeline
- JSON-based test suite
- Structured scoring rubric
- Prompt Version Comparison (V1 vs V2)
- Verbosity Bias Analysis
- Evaluation Metrics Generation
- JSON report generation

---

# Project Structure

```
llm-judge-pipeline/
│
├── datasets/
│   └── suite.json
│
├── outputs/
│   ├── results.json
│   ├── metrics.json
│   └── comparison.json
│
├── bias.py
├── config.py
├── evaluator.py
├── judge.py
├── main.py
├── utils.py
├── requirements.txt
└── README.md
```

---

# Evaluation Rubric

Each generated response is evaluated on a scale of **0–5** across the following dimensions:

| Criterion | Description |
|-----------|-------------|
| Correctness | Accuracy of the generated answer |
| Faithfulness | Whether the response stays grounded in the provided context |
| Completeness | Whether all important information is included |
| Instruction Following | Whether the model follows the requested instructions |
| Tone | Appropriateness and professionalism of the response |

An overall score is also generated.

---

# Workflow

```
Test Suite (JSON)
        │
        ▼
Load Test Cases
        │
        ▼
Prompt Builder
        │
        ▼
Qwen2.5:3B (Ollama)
        │
        ▼
JSON Verdict
        │
        ▼
Evaluation Pipeline
        │
        ├── Results
        ├── Metrics
        ├── Prompt Comparison
        └── Bias Analysis
```

---

# Installation

## 1. Clone Repository

```bash
git clone <repository-url>
cd llm-judge-pipeline
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Install Ollama

MacOS

```bash
brew install ollama
```

---

## 4. Download Model

```bash
ollama pull qwen2.5:3b
```

---

## 5. Verify Installation

```bash
ollama run qwen2.5:3b
```

---

# Running the Project

Execute

```bash
python main.py
```

The pipeline will:

1. Load the test suite.
2. Build evaluation prompts.
3. Evaluate each response using Qwen2.5.
4. Parse structured JSON output.
5. Generate evaluation metrics.
6. Compare prompt versions.
7. Run bias experiments.
8. Save all outputs.

---

# Prompt Design

The judge is instructed to behave as an impartial evaluator.

Each evaluation contains:

- User Input
- System Prompt
- Model Output
- Expected Output

The model returns only valid JSON:

```json
{
  "correctness": 5,
  "faithfulness": 5,
  "completeness": 5,
  "instruction_following": 5,
  "tone": 5,
  "overall": 5,
  "reason": "Short explanation"
}
```

---

# Prompt Comparison

The framework supports multiple judging prompts.

Current implementation:

- Prompt V1
- Prompt V2

Both prompts are evaluated across the same dataset and compared using average evaluation scores.

---

# Bias Analysis

The framework includes experiments to identify common LLM judge biases.

### Verbosity Bias

Checks whether longer responses receive higher scores despite conveying the same information.

### Position Bias

Checks whether answer ordering influences evaluation.

### Judge Reliability

Evaluates consistency by comparing repeated evaluations of identical inputs.

---

# Outputs

After execution, the following files are generated inside the `outputs/` directory.

### results.json

Stores the individual evaluation results for every test case.

---

### metrics.json

Contains aggregate evaluation statistics such as:

- Average Correctness
- Average Faithfulness
- Average Completeness
- Average Instruction Following
- Average Tone
- Average Overall Score
- Pass Rate

---

### comparison.json

Contains prompt comparison results including:

- Prompt V1 Metrics
- Prompt V2 Metrics
- Better Performing Prompt

---

# Technologies Used

- Python 3
- Ollama
- Qwen2.5:3B
- JSON

---

# Design Decisions

This project intentionally uses a lightweight architecture suitable for local execution.

Reasons include:

- No dependency on cloud APIs
- Fully offline execution
- Reproducible evaluations
- Modular and extensible architecture
- Easy experimentation with different judge prompts

---

# Future Improvements

Possible extensions include:

- Multiple judge models
- Ensemble judging
- Confidence calibration
- Statistical agreement metrics (Cohen's Kappa)
- Web dashboard
- Human-in-the-loop evaluation
- Support for YAML datasets

---

# Author

Puru Thakur

Built as part of the LLM-as-a-Judge evaluation assignment.