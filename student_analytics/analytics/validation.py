import pandas as pd
from student_analytics.utils.errors import ValidationError


REQUIRED_COLUMNS = {
    "math_score",
    "reading_score",
    "writing_score",
    "attendance_rate",
    "study_hours",
    "final_result",
}


def _check_required_columns(df: pd.DataFrame):
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValidationError(f"Missing required columns: {sorted(missing)}")


def _check_nulls(df: pd.DataFrame):
    if df.isnull().values.any():
        raise ValidationError("Null values detected in dataset")


def _coerce_numeric(df: pd.DataFrame):
    score_cols = ["math_score", "reading_score", "writing_score"]

    scores = df[score_cols].apply(pd.to_numeric, errors="coerce")
    if scores.isnull().values.any():
        raise ValidationError("Non-numeric values found in score columns")
    df[score_cols] = scores

    attendance = pd.to_numeric(df["attendance_rate"], errors="coerce")
    if attendance.isnull().values.any():
        raise ValidationError("Non-numeric values found in attendance_rate")
    df["attendance_rate"] = attendance

    study_hours = pd.to_numeric(df["study_hours"], errors="coerce")
    if study_hours.isnull().values.any():
        raise ValidationError("Non-numeric values found in study_hours")
    df["study_hours"] = study_hours


def _check_ranges(df: pd.DataFrame):
    score_cols = ["math_score", "reading_score", "writing_score"]

    if (df[score_cols] < 0).values.any():
        raise ValidationError("Negative scores found")

    if (df[score_cols] > 100).values.any():
        raise ValidationError("Scores above 100 found")

    if (df["attendance_rate"] < 0).values.any() or (df["attendance_rate"] > 100).values.any():
        raise ValidationError("Invalid attendance rate detected")

    if (df["study_hours"] < 0).values.any():
        raise ValidationError("Negative study hours detected")


def _check_final_result(df: pd.DataFrame):
    if not set(df["final_result"].unique()).issubset({"Pass", "Fail"}):
        raise ValidationError("Invalid final_result values found")


def _check_business_rules(df: pd.DataFrame):
    invalid_attendance = df[
        (df["final_result"] == "Pass") &
        (df["attendance_rate"] < 75)
    ]
    if not invalid_attendance.empty:
        raise ValidationError("Passed students with attendance < 75 found")

    avg_score = (
        df["math_score"] +
        df["reading_score"] +
        df["writing_score"]
    ) / 3

    invalid_scores = df[
        (df["final_result"] == "Pass") &
        (avg_score < 40)
    ]
    if not invalid_scores.empty:
        raise ValidationError("Passed students with average score < 40 found")

    suspicious = df[
        (df["study_hours"] > 0) &
        (df["attendance_rate"] == 0)
    ]
    if not suspicious.empty:
        raise ValidationError("Suspicious records: study hours > 0 but attendance = 0")


def validate_dataframe(df: pd.DataFrame) -> None:
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame")

    if df.empty:
        raise ValidationError("DataFrame is empty")

    _check_required_columns(df)
    _check_nulls(df)
    _coerce_numeric(df)
    _check_ranges(df)
    _check_final_result(df)
    _check_business_rules(df)

    return True
