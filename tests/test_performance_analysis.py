import pandas as pd
from student_analytics.analytics.performance_analysis import (
    calculate_metrics,
    split_by_result,
    calculate_segment_metrics,
    detect_anomalies
)

def sample_df():
    return pd.DataFrame({
        "math_score": [80, 40],
        "reading_score": [70, 50],
        "writing_score": [75, 45],
        "attendance_rate": [90, 60],
        "study_hours": [3, 1],
        "final_result": ["Pass", "Fail"]
    })


def test_calculate_metrics():
    df = sample_df()
    metrics = calculate_metrics(df)

    assert "avg_math" in metrics
    assert metrics["pass_percentage"] == 50.0


def test_split_by_result():
    df = sample_df()
    passed, failed = split_by_result(df)

    assert len(passed) == 1
    assert len(failed) == 1


def test_segment_metrics():
    df = sample_df()
    passed, failed = split_by_result(df)

    segments = calculate_segment_metrics(passed, failed)
    assert "passed" in segments
    assert "failed" in segments


def test_detect_anomalies():
    df = pd.DataFrame({
        "math_score": [85, 30, 80],
        "reading_score": [90, 25, 70],
        "writing_score": [88, 20, 75],
        "attendance_rate": [50, 95, 90],  # low for high score, high for low score, normal
        "study_hours": [3, 1, 2],
        "final_result": ["Pass", "Fail", "Pass"]
    })
    anomalies = detect_anomalies(df)

    assert "high_score_low_attendance" in anomalies
    assert "low_score_high_attendance" in anomalies
    assert anomalies["high_score_low_attendance"] == 1  # first row
    assert anomalies["low_score_high_attendance"] == 1  # second row


def test_detect_anomalies_with_study_hours():
    df = pd.DataFrame({
        "math_score": [80, 90],
        "reading_score": [70, 85],
        "writing_score": [75, 88],
        "attendance_rate": [80, 85],
        "study_hours": [0, 6],  # low study hours, high study hours
        "final_result": ["Pass", "Fail"]
    })
    anomalies = detect_anomalies(df)

    assert anomalies["low_study_hours_passed"] == 1  # first row: study_hours <=1 and Pass
    assert anomalies["high_study_hours_failed"] == 1  # second row: study_hours >=5 and Fail


def test_calculate_segment_metrics_empty_passed():
    df = pd.DataFrame({
        "math_score": [40],
        "reading_score": [50],
        "writing_score": [45],
        "attendance_rate": [60],
        "study_hours": [1],
        "final_result": ["Fail"]
    })
    passed, failed = split_by_result(df)
    segments = calculate_segment_metrics(passed, failed)
    assert segments["passed"]["count"] == 0
    assert segments["failed"]["count"] == 1


def test_calculate_segment_metrics_empty_failed():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [75],
        "attendance_rate": [90],
        "study_hours": [3],
        "final_result": ["Pass"]
    })
    passed, failed = split_by_result(df)
    segments = calculate_segment_metrics(passed, failed)
    assert segments["passed"]["count"] == 1
    assert segments["failed"]["count"] == 0


def test_detect_anomalies_missing_study_hours():
    df = pd.DataFrame({
        "math_score": [85, 30],
        "reading_score": [90, 25],
        "writing_score": [88, 20],
        "attendance_rate": [50, 95],
        "final_result": ["Pass", "Fail"]
    })
    # study_hours column is missing
    anomalies = detect_anomalies(df)

    assert anomalies["low_study_hours_passed"] == 0  # should be 0 when column missing
    assert anomalies["high_study_hours_failed"] == 0  # should be 0 when column missing
