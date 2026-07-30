"""
Student Data Analysis Tool
--------------------------
Cleans and analyzes a student performance dataset using Pandas.

What this script does:
1. Loads raw student data from CSV
2. Cleans the data (handles missing values)
3. Applies grouping and filtering to generate summaries
4. Prints key insights and trends
5. Saves cleaned data + summary reports to the outputs/ folder
"""

import os
import pandas as pd

DATA_PATH = "student_data.csv"
OUTPUT_DIR = "outputs"


def load_data(path: str) -> pd.DataFrame:
    """Load the raw student dataset."""
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns from {path}")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values and clean up the dataset."""
    df = df.copy()

    print("\nMissing values before cleaning:")
    print(df.isna().sum())

    # Fill numeric missing values with the column median (robust to outliers)
    numeric_cols = ["study_hours_per_week", "attendance_percentage", "exam_score"]
    for col in numeric_cols:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)

    # Round for readability
    df[numeric_cols] = df[numeric_cols].round(1)

    print("\nMissing values after cleaning:")
    print(df.isna().sum())

    return df


def generate_summaries(df: pd.DataFrame) -> dict:
    """Apply grouping/filtering to generate useful summaries."""
    summaries = {}

    # Average exam score by subject
    summaries["avg_score_by_subject"] = (
        df.groupby("subject")["exam_score"].mean().round(1).sort_values(ascending=False)
    )

    # Average exam score by grade
    summaries["avg_score_by_grade"] = (
        df.groupby("grade")["exam_score"].mean().round(1).sort_values(ascending=False)
    )

    # Attendance vs performance: students with attendance below 75%
    low_attendance = df[df["attendance_percentage"] < 75]
    summaries["low_attendance_avg_score"] = round(low_attendance["exam_score"].mean(), 1)
    summaries["low_attendance_count"] = len(low_attendance)

    # High performers: exam score above 85
    high_performers = df[df["exam_score"] > 85]
    summaries["high_performers_count"] = len(high_performers)
    summaries["high_performers_avg_study_hours"] = round(
        high_performers["study_hours_per_week"].mean(), 1
    )

    # Study hours vs exam score correlation
    summaries["study_hours_score_correlation"] = round(
        df["study_hours_per_week"].corr(df["exam_score"]), 2
    )

    # Gender breakdown
    summaries["avg_score_by_gender"] = (
        df.groupby("gender")["exam_score"].mean().round(1)
    )

    return summaries


def print_insights(summaries: dict) -> None:
    """Print key findings to the console."""
    print("\n" + "=" * 50)
    print("KEY INSIGHTS")
    print("=" * 50)

    print("\nAverage exam score by subject:")
    print(summaries["avg_score_by_subject"])

    print("\nAverage exam score by grade:")
    print(summaries["avg_score_by_grade"])

    print(
        f"\nStudents with attendance below 75%: "
        f"{summaries['low_attendance_count']} "
        f"(avg score: {summaries['low_attendance_avg_score']})"
    )

    print(
        f"\nHigh performers (score > 85): {summaries['high_performers_count']} students, "
        f"averaging {summaries['high_performers_avg_study_hours']} study hours/week"
    )

    print(
        f"\nCorrelation between study hours and exam score: "
        f"{summaries['study_hours_score_correlation']}"
    )

    print("\nAverage exam score by gender:")
    print(summaries["avg_score_by_gender"])


def save_outputs(df: pd.DataFrame, summaries: dict) -> None:
    """Save cleaned data and summary tables to the outputs folder."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df.to_csv(f"{OUTPUT_DIR}/cleaned_student_data.csv", index=False)
    summaries["avg_score_by_subject"].to_csv(f"{OUTPUT_DIR}/avg_score_by_subject.csv")
    summaries["avg_score_by_grade"].to_csv(f"{OUTPUT_DIR}/avg_score_by_grade.csv")
    summaries["avg_score_by_gender"].to_csv(f"{OUTPUT_DIR}/avg_score_by_gender.csv")

    print(f"\nCleaned data and summaries saved to '{OUTPUT_DIR}/' folder.")


def main():
    df = load_data(DATA_PATH)
    df_clean = clean_data(df)
    summaries = generate_summaries(df_clean)
    print_insights(summaries)
    save_outputs(df_clean, summaries)


if __name__ == "__main__":
    main()
