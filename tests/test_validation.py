import pandas as pd
import pytest
from student_analytics.analytics.validation import validate_dataframe
from student_analytics.utils.errors import ValidationError


def test_validate_student_data_valid():
    df = pd.DataFrame({
        "math_score": [80, 70],
        "reading_score": [75, 85],
        "writing_score": [78, 88],
        "attendance_rate": [90, 95],
        "study_hours": [2, 3],
        "final_result": ["Pass", "Pass"]
    })

    validate_dataframe(df)  # Should not raise

def test_validate_dataframe_valid():
    df = pd.DataFrame({
        "math_score": [80, 70],
        "reading_score": [75, 65],
        "writing_score": [78, 68],
        "attendance_rate": [90, 85],
        "study_hours": [3, 2],
        "final_result": ["Pass", "Fail"]
    })
    validate_dataframe(df)  # Should not raise


def test_validate_dataframe_missing_column():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [75]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_negative_score():
    df = pd.DataFrame({
        "math_score": [-10],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Fail"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_suspicious_records():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [0],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_score_above_100():
    df = pd.DataFrame({
        "math_score": [110],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_invalid_attendance():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [-10],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_negative_study_hours():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [-1],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_invalid_final_result():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Unknown"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_passed_low_attendance():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [70],  # below 75
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_passed_low_avg_score():
    df = pd.DataFrame({
        "math_score": [30],
        "reading_score": [30],
        "writing_score": [30],  # avg < 40
        "attendance_rate": [90],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_suspicious_study_hours():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [0],
        "study_hours": [1],  # study_hours > 0 but attendance = 0
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_non_numeric_scores():
    df = pd.DataFrame({
        "math_score": ["abc"],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_non_numeric_attendance():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": ["abc"],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_non_numeric_study_hours():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": ["abc"],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_returns_true():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    result = validate_dataframe(df)
    assert result is True


def test_validate_dataframe_missing_some_columns():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        # missing writing_score, attendance_rate, study_hours, final_result
    })
    with pytest.raises(ValidationError, match="Missing required columns"):
        validate_dataframe(df)


def test_validate_dataframe_non_numeric_scores_coerce():
    df = pd.DataFrame({
        "math_score": ["abc"],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValidationError, match="Non-numeric values found in score columns"):
        validate_dataframe(df)


def test_validate_dataframe_suspicious_study_hours_zero_attendance():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [0],
        "study_hours": [1],  # >0 but attendance=0
        "final_result": ["Fail"]  # Not Pass, so attendance check doesn't trigger
    })
    with pytest.raises(ValidationError, match="Suspicious records"):
        validate_dataframe(df)
