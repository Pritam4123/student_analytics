import pandas as pd
from student_analytics.analytics.performance_analysis import (
    calculate_metrics,
    calculate_segment_metrics,
    detect_anomalies
)

def test_calculate_metrics_all_fail():
    df = pd.DataFrame({
        "math_score": [30, 40],
        "reading_score": [35, 45],
        "writing_score": [32, 42],
        "attendance_rate": [60, 65],
        "study_hours": [1, 2],
        "final_result": ["Fail", "Fail"]
    })

    metrics = calculate_metrics(df)

    assert metrics["pass_percentage"] == 0.0
    assert metrics["total_students"] == 2


def test_calculate_metrics_all_pass():
    df = pd.DataFrame({
        "math_score": [80, 90],
        "reading_score": [85, 88],
        "writing_score": [82, 87],
        "attendance_rate": [95, 92],
        "study_hours": [3, 4],
        "final_result": ["Pass", "Pass"]
    })

    metrics = calculate_metrics(df)

    assert metrics["pass_percentage"] == 100.0


def test_calculate_segment_metrics_only_passed():
    passed = pd.DataFrame({
        "math_score": [80],
        "reading_score": [85],
        "writing_score": [82],
        "attendance_rate": [95],
        "study_hours": [3],
    })

    failed = pd.DataFrame()

    result = calculate_segment_metrics(passed, failed)

    assert result["failed"]["count"] == 0
    assert result["passed"]["count"] == 1


def test_detect_anomalies_no_anomalies():
    df = pd.DataFrame({
        "math_score": [70],
        "reading_score": [72],
        "writing_score": [75],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Pass"]
    })

    anomalies = detect_anomalies(
        df,
        high_score=90,
        low_score=30,
        low_attendance=40,
        high_attendance=95
    )

    assert anomalies["high_score_low_attendance"] == 0
    assert anomalies["low_score_high_attendance"] == 0
    assert anomalies["low_study_hours_passed"] == 0
    assert anomalies["high_study_hours_failed"] == 0
