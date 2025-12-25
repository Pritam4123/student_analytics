import pandas as pd


def calculate_metrics(df: pd.DataFrame) -> dict:
    total = len(df)
    passed = (df["final_result"] == "Pass").sum()
    failed = total - passed

    return {
        "avg_math": df["math_score"].mean(),
        "avg_reading": df["reading_score"].mean(),
        "avg_writing": df["writing_score"].mean(),
        "pass_percentage": (passed / total) * 100 if total else 0.0,
        "fail_percentage": (failed / total) * 100 if total else 0.0,
        "total_students": total,
    }


def split_by_result(df: pd.DataFrame):
    passed = df[df["final_result"] == "Pass"]
    failed = df[df["final_result"] == "Fail"]
    return passed, failed


def calculate_segment_metrics(passed: pd.DataFrame, failed: pd.DataFrame) -> dict:
    result = {}

    if not passed.empty:
        result["passed"] = {
            "math_avg": passed["math_score"].mean(),
            "reading_avg": passed["reading_score"].mean(),
            "writing_avg": passed["writing_score"].mean(),
            "count": len(passed),
        }
    else:
        result["passed"] = {"count": 0}

    if not failed.empty:
        result["failed"] = {
            "math_avg": failed["math_score"].mean(),
            "reading_avg": failed["reading_score"].mean(),
            "writing_avg": failed["writing_score"].mean(),
            "count": len(failed),
        }
    else:
        result["failed"] = {"count": 0}

    return result


def segmented_analysis(df: pd.DataFrame) -> dict:
    passed, failed = split_by_result(df)

    return {
        "avg_scores_by_result": calculate_segment_metrics(passed, failed),
        "correlations": df[
            ["math_score", "reading_score", "writing_score", "attendance_rate", "study_hours"]
        ].corr().to_dict(),
    }


def detect_anomalies(
    df: pd.DataFrame,
    high_score: int = 85,
    low_score: int = 40,
    low_attendance: int = 60,
    high_attendance: int = 90,
) -> dict:
    high_score_low_attendance = df[
        (df["math_score"] >= high_score) &
        (df["attendance_rate"] <= low_attendance)
    ]

    low_score_high_attendance = df[
        (df["math_score"] <= low_score) &
        (df["attendance_rate"] >= high_attendance)
    ]

    low_study_hours_passed = 0
    if "study_hours" in df.columns and "final_result" in df.columns:
        low_study_hours_passed = len(df[
            (df["study_hours"] <= 1) &
            (df["final_result"] == "Pass")
        ])

    high_study_hours_failed = 0
    if "study_hours" in df.columns and "final_result" in df.columns:
        high_study_hours_failed = len(df[
            (df["study_hours"] >= 5) &
            (df["final_result"] == "Fail")
        ])

    return {
        "high_score_low_attendance": len(high_score_low_attendance),
        "low_score_high_attendance": len(low_score_high_attendance),
        "low_study_hours_passed": low_study_hours_passed,
        "high_study_hours_failed": high_study_hours_failed,
    }
