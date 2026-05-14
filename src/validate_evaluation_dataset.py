"""
AI Response Evaluation Dataset Validator

This script validates an AI response evaluation CSV dataset and generates
an automated QA report.

Default input:
    data/evaluation_dataset.csv

Default output:
    reports/qa_report.txt

Example usage:
    python src/validate_evaluation_dataset.py
    python src/validate_evaluation_dataset.py --input data/evaluation2_dataset.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Set

import pandas as pd


# Required dataset columns
REQUIRED_COLUMNS = [
    "prompt",
    "response_a",
    "response_b",
    "chosen_response",
    "score_a",
    "score_b",
    "issue_type",
    "reviewer_notes",
    "category",
]


# Allowed labels for issue_type
ALLOWED_ISSUE_TYPES = {
    "accuracy_error",
    "instruction_not_followed",
    "formatting_error",
    "missing_information",
    "hallucination",
    "language_quality_issue",
    "bad_json_structure",
    "unclear_response",
}


# Allowed response choices
ALLOWED_CHOSEN_RESPONSES = {"A", "B"}


# Optional allowed categories. Keeping this list helps catch typo mistakes.
ALLOWED_CATEGORIES = {
    "cricket/sports explanation",
    "Nepali-English translation",
    "JSON formatting tasks",
    "IELTS/education content",
    "general AI assistant response evaluation",
}


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT_PATH = PROJECT_ROOT / "data" / "evaluation_dataset.csv"
DEFAULT_REPORT_PATH = PROJECT_ROOT / "reports" / "qa_report.txt"


def is_blank(value: object) -> bool:
    """Return True if a value is missing or empty after trimming spaces."""
    if pd.isna(value):
        return True
    return str(value).strip() == ""


def normalize_text(value: object) -> str:
    """Convert any cell value to stripped text."""
    if pd.isna(value):
        return ""
    return str(value).strip()


def validate_score(value: object) -> bool:
    """Validate that score is a number between 1 and 5."""
    if is_blank(value):
        return False

    try:
        score = float(value)
    except (TypeError, ValueError):
        return False

    return 1 <= score <= 5


def add_error(
    errors: List[str],
    invalid_rows: Set[int],
    row_number: int,
    message: str,
) -> None:
    """Add a row-level validation error."""
    errors.append(f"Row {row_number}: {message}")
    invalid_rows.add(row_number)


def validate_dataset(df: pd.DataFrame) -> Dict[str, object]:
    """Validate the dataset and return validation results."""
    errors: List[str] = []
    invalid_rows: Set[int] = set()

    # Check required columns first
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    extra_columns = [col for col in df.columns if col not in REQUIRED_COLUMNS]

    if missing_columns:
        errors.append(
            "Missing required columns: " + ", ".join(missing_columns)
        )
        return {
            "errors": errors,
            "invalid_rows": invalid_rows,
            "missing_columns": missing_columns,
            "extra_columns": extra_columns,
        }

    # Check duplicate prompts
    prompt_series = df["prompt"].fillna("").astype(str).str.strip()
    duplicate_prompt_mask = prompt_series.duplicated(keep=False) & (prompt_series != "")

    for index, is_duplicate in duplicate_prompt_mask.items():
        if is_duplicate:
            row_number = index + 2  # +2 because CSV row 1 is header
            add_error(
                errors,
                invalid_rows,
                row_number,
                "duplicate prompt found.",
            )

    # Row-level validation
    for index, row in df.iterrows():
        row_number = index + 2

        prompt = row["prompt"]
        response_a = row["response_a"]
        response_b = row["response_b"]
        chosen_response = normalize_text(row["chosen_response"])
        score_a = row["score_a"]
        score_b = row["score_b"]
        issue_type = normalize_text(row["issue_type"])
        reviewer_notes = row["reviewer_notes"]
        category = normalize_text(row["category"])

        if is_blank(prompt):
            add_error(errors, invalid_rows, row_number, "prompt is missing.")

        if is_blank(response_a):
            add_error(errors, invalid_rows, row_number, "response_a is missing.")

        if is_blank(response_b):
            add_error(errors, invalid_rows, row_number, "response_b is missing.")

        if chosen_response not in ALLOWED_CHOSEN_RESPONSES:
            add_error(
                errors,
                invalid_rows,
                row_number,
                "chosen_response must be A or B.",
            )

        if not validate_score(score_a):
            add_error(
                errors,
                invalid_rows,
                row_number,
                "score_a must be a number between 1 and 5.",
            )

        if not validate_score(score_b):
            add_error(
                errors,
                invalid_rows,
                row_number,
                "score_b must be a number between 1 and 5.",
            )

        if issue_type not in ALLOWED_ISSUE_TYPES:
            add_error(
                errors,
                invalid_rows,
                row_number,
                "issue_type is not allowed.",
            )

        if is_blank(reviewer_notes):
            add_error(errors, invalid_rows, row_number, "reviewer_notes is empty.")

        if is_blank(category):
            add_error(errors, invalid_rows, row_number, "category is missing.")
        elif category not in ALLOWED_CATEGORIES:
            add_error(
                errors,
                invalid_rows,
                row_number,
                "category is not in the allowed category list.",
            )

    return {
        "errors": errors,
        "invalid_rows": invalid_rows,
        "missing_columns": missing_columns,
        "extra_columns": extra_columns,
    }


def get_distribution(df: pd.DataFrame, column_name: str) -> Dict[str, int]:
    """Return value counts for a column, ignoring blank values."""
    if column_name not in df.columns:
        return {}

    clean_series = df[column_name].dropna().astype(str).str.strip()
    clean_series = clean_series[clean_series != ""]
    return clean_series.value_counts().to_dict()


def build_report(
    df: pd.DataFrame,
    input_path: Path,
    validation_result: Dict[str, object],
) -> str:
    """Build the QA report text."""
    errors: List[str] = validation_result["errors"]  # type: ignore[assignment]
    invalid_rows: Set[int] = validation_result["invalid_rows"]  # type: ignore[assignment]
    missing_columns: List[str] = validation_result["missing_columns"]  # type: ignore[assignment]
    extra_columns: List[str] = validation_result["extra_columns"]  # type: ignore[assignment]

    total_rows = len(df)
    invalid_row_count = len(invalid_rows)
    valid_row_count = total_rows - invalid_row_count

    issue_distribution = get_distribution(df, "issue_type")
    category_distribution = get_distribution(df, "category")

    lines: List[str] = []

    lines.append("AI Response Evaluation Dataset QA Report")
    lines.append("=======================================")
    lines.append("")
    lines.append(f"Input file: {input_path}")
    lines.append(f"Total rows checked: {total_rows}")
    lines.append(f"Valid rows: {valid_row_count}")
    lines.append(f"Invalid rows: {invalid_row_count}")
    lines.append("")

    lines.append("Column Check")
    lines.append("------------")
    if missing_columns:
        lines.append("Missing columns: " + ", ".join(missing_columns))
    else:
        lines.append("Missing columns: None")

    if extra_columns:
        lines.append("Extra columns: " + ", ".join(extra_columns))
    else:
        lines.append("Extra columns: None")
    lines.append("")

    lines.append("Issue Type Distribution")
    lines.append("-----------------------")
    if issue_distribution:
        for issue_type, count in issue_distribution.items():
            lines.append(f"{issue_type}: {count}")
    else:
        lines.append("No issue type data found.")
    lines.append("")

    lines.append("Category Distribution")
    lines.append("---------------------")
    if category_distribution:
        for category, count in category_distribution.items():
            lines.append(f"{category}: {count}")
    else:
        lines.append("No category data found.")
    lines.append("")

    lines.append("Data Quality Errors")
    lines.append("-------------------")
    if errors:
        for error in errors:
            lines.append(error)
    else:
        lines.append("No data quality errors found.")
    lines.append("")

    lines.append("QA Summary")
    lines.append("----------")
    if errors:
        lines.append(
            "Dataset needs review. Fix the listed errors and run the validation script again."
        )
    else:
        lines.append("Dataset passed all validation checks.")

    return "\n".join(lines)


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Validate an AI response evaluation dataset and generate a QA report."
    )

    parser.add_argument(
        "--input",
        type=str,
        default=str(DEFAULT_INPUT_PATH),
        help="Path to the CSV dataset file. Default: data/evaluation_dataset.csv",
    )

    parser.add_argument(
        "--report",
        type=str,
        default=str(DEFAULT_REPORT_PATH),
        help="Path where the QA report will be saved. Default: reports/qa_report.txt",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    input_path = Path(args.input)
    report_path = Path(args.report)

    # If relative path is given, resolve it from the project root.
    if not input_path.is_absolute():
        input_path = PROJECT_ROOT / input_path

    if not report_path.is_absolute():
        report_path = PROJECT_ROOT / report_path

    if not input_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {input_path}")

    try:
        df = pd.read_csv(input_path)
    except pd.errors.ParserError as error:
        raise ValueError(
            f"Could not parse CSV file. Check commas, quotes, and line breaks. Details: {error}"
        ) from error

    validation_result = validate_dataset(df)
    report = build_report(df, input_path, validation_result)

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding="utf-8")

    total_rows = len(df)
    invalid_rows = len(validation_result["invalid_rows"])
    valid_rows = total_rows - invalid_rows

    print("Validation complete.")
    print(f"Total rows checked: {total_rows}")
    print(f"Valid rows: {valid_rows}")
    print(f"Invalid rows: {invalid_rows}")
    print(f"QA report saved to: {report_path}")


if __name__ == "__main__":
    main()
