# AI Response Evaluation & Data Quality QA Tool

A Python-based portfolio project for evaluating AI-generated responses, reviewing annotation quality, validating structured CSV data, and generating an automated QA report.

---

## Overview

This project simulates a small LLM response evaluation workflow. It uses a synthetic dataset of AI-style response pairs, where each row contains a prompt, two responses, response scores, a chosen better response, an issue label, reviewer notes, and a task category.

The dataset is created for portfolio practice. The prompts and response pairs are synthetic, while the evaluation fields are manually reviewed to demonstrate human judgment in AI response evaluation and data quality review.

---

## What This Project Demonstrates

* AI response evaluation
* LLM output comparison
* Data annotation using fixed guidelines
* Response scoring from 1 to 5
* Issue labeling
* Reviewer note writing
* CSV dataset validation
* Automated QA report generation
* Basic Python and pandas data quality checks

---

## Repository Structure

```txt
ai-response-evaluation-qa/
│
├── data/
│   └── evaluation_dataset.csv
│
├── guidelines/
│   └── annotation_guidelines.md
│
├── reports/
│   └── qa_report.txt
│
├── src/
│   └── validate_evaluation_dataset.py
│
├── README.md
└── requirements.txt
```

---

## Dataset

Dataset file:

```txt
data/evaluation_dataset.csv
```

The dataset contains 60 examples across 5 categories.

| Category                                 | Rows |
| ---------------------------------------- | ---: |
| cricket/sports explanation               |   12 |
| Nepali-English translation               |   12 |
| JSON formatting tasks                    |   12 |
| IELTS/education content                  |   12 |
| general AI assistant response evaluation |   12 |

### Columns

| Column            | Description                       |
| ----------------- | --------------------------------- |
| `prompt`          | User question or instruction.     |
| `response_a`      | First AI-style response.          |
| `response_b`      | Second AI-style response.         |
| `chosen_response` | Better response: `A` or `B`.      |
| `score_a`         | Score for response A from 1 to 5. |
| `score_b`         | Score for response B from 1 to 5. |
| `issue_type`      | Main quality issue label.         |
| `reviewer_notes`  | Manual reviewer explanation.      |
| `category`        | Task category.                    |

---

## Annotation Guidelines

The annotation guidelines are stored in:

```txt
guidelines/annotation_guidelines.md
```

The guidelines define how to score responses, choose the better response, assign issue labels, and write reviewer notes.

### Scoring Scale

| Score | Meaning                                                            |
| ----: | ------------------------------------------------------------------ |
|     5 | Excellent: accurate, complete, clear, and follows instructions.    |
|     4 | Good: mostly correct with a minor issue.                           |
|     3 | Acceptable: useful but incomplete or partially follows the prompt. |
|     2 | Poor: major issues or weak response.                               |
|     1 | Incorrect or unusable.                                             |

### Allowed Issue Types

```txt
accuracy_error
instruction_not_followed
formatting_error
missing_information
hallucination
language_quality_issue
bad_json_structure
unclear_response
```

---

## Validation Script

Validation script:

```txt
src/validate_evaluation_dataset.py
```

The script checks for:

* Missing required fields
* Invalid `chosen_response` values
* Scores outside the 1–5 range
* Invalid issue labels
* Empty reviewer notes
* Duplicate prompts
* Missing or invalid categories
* Missing or extra columns

It then generates a QA report at:

```txt
reports/qa_report.txt
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## How to Run

Run from the project root folder:

```bash
python src/validate_evaluation_dataset.py
```

Expected output:

```txt
Validation complete.
Total rows checked: 60
Valid rows: 60
Invalid rows: 0
QA report saved to: reports/qa_report.txt
```

---

## QA Report Summary

The generated report includes:

* Total rows checked
* Valid and invalid row counts
* Column check results
* Issue type distribution
* Category distribution
* Data quality errors
* Final QA summary

Current result:

```txt
Total rows checked: 60
Valid rows: 60
Invalid rows: 0
```

---

## Sample QA Report Output

```txt
Issue Type Distribution
-----------------------
accuracy_error: 22
language_quality_issue: 10
missing_information: 8
instruction_not_followed: 7
formatting_error: 5
bad_json_structure: 4
hallucination: 2
unclear_response: 2

Category Distribution
---------------------
cricket/sports explanation: 12
Nepali-English translation: 12
JSON formatting tasks: 12
IELTS/education content: 12
general AI assistant response evaluation: 12

Data Quality Errors
-------------------
No data quality errors found.
```

---

## Tools Used

* Python
* Pandas
* CSV
* Markdown
* VS Code
* GitHub

---

## Resume Line

**AI Response Evaluation & Data Quality QA Tool**
Built a Python-based portfolio project for evaluating AI-generated responses using annotation guidelines, response scoring, issue labeling, reviewer notes, and automated dataset validation. Generated QA reports showing issue distribution, category distribution, invalid rows, and data quality results.

---

## Project Status

Completed first version.

```txt
Dataset rows: 60
Valid rows: 60
Invalid rows: 0
```
