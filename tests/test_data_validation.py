import pandas as pd
import pytest
from unittest.mock import patch
from student_analytics.analytics.data_validation import validate_student_data
from student_analytics.utils.errors import ValidationError

def test_valid_data_passes():
    df = pd.DataFrame({
        "math_score": [80, 70],
        "reading_score": [75, 85],
        "writing_score": [78, 88],
        "attendance_rate": [90, 95],
        "study_hours": [2, 3],
        "final_result": ["Pass", "Pass"]
    })

    cleaned = validate_student_data(df)
    assert len(cleaned) == 2


def test_invalid_scores_removed():
    df = pd.DataFrame({
        "math_score": [80, -10],
        "reading_score": [75, 85],
        "writing_score": [78, 88],
        "attendance_rate": [90, 95],
        "study_hours": [2, 3],
        "final_result": ["Pass", "Pass"]
    })

    cleaned = validate_student_data(df)
    assert len(cleaned) == 1


def test_invalid_final_result_removed():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [75],
        "writing_score": [78],
        "attendance_rate": [90],
        "study_hours": [2],
        "final_result": ["UNKNOWN"]
    })

    cleaned = validate_student_data(df)
    assert cleaned.empty


def test_empty_dataframe_raises_error():
    with pytest.raises(ValidationError):
        validate_student_data(pd.DataFrame())


def test_missing_column_raises_error():
    df = pd.DataFrame({"math_score": [80]})
    with pytest.raises(ValidationError):
        validate_student_data(df)


def test_null_values_raises_error():
    df = pd.DataFrame({
        "math_score": [80, None],
        "reading_score": [75, 85],
        "writing_score": [78, 88],
        "attendance_rate": [90, 95],
        "study_hours": [2, 3],
        "final_result": ["Pass", "Pass"]
    })
    with pytest.raises(ValidationError):
        validate_student_data(df)


def test_invalid_attendance_rate_raises_error():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [75],
        "writing_score": [78],
        "attendance_rate": [150],  # invalid >100
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_student_data(df)


def test_not_dataframe_raises_error():
    with pytest.raises(ValidationError):
        validate_student_data("not a df")

def test_load_data_invalid_path():
    from student_analytics.analytics.data_validation import load_data
    from student_analytics.utils.errors import DataLoadError
    with pytest.raises(DataLoadError):
        load_data("nonexistent.csv")

def test_load_data_with_path():
    from student_analytics.analytics.data_validation import load_data
    def mock_read_csv(path):
        return pd.DataFrame({
            "math_score": [80],
            "reading_score": [70],
            "writing_score": [60],
            "attendance_rate": [90],
            "study_hours": [2],
            "final_result": ["Pass"]
        })
    with patch('student_analytics.analytics.data_validation.pd.read_csv', mock_read_csv):
        df = load_data("dummy.csv")
        assert len(df) == 1


def test_validate_student_data_filters_invalid_final_result():
    df = pd.DataFrame({
        "math_score": [80, 70],
        "reading_score": [75, 85],
        "writing_score": [78, 88],
        "attendance_rate": [90, 95],
        "study_hours": [2, 3],
        "final_result": ["Pass", "UNKNOWN"]
    })

    cleaned = validate_student_data(df)
    assert len(cleaned) == 1  # only the Pass row remains
    assert cleaned.iloc[0]["final_result"] == "Pass"


def test_validate_student_data_empty_dataframe():
    df = pd.DataFrame()
    with pytest.raises(ValidationError):
        validate_student_data(df)


def test_validate_student_data_filters_multiple_invalid_final_results():
    df = pd.DataFrame({
        "math_score": [80, 70, 60],
        "reading_score": [75, 85, 65],
        "writing_score": [78, 88, 68],
        "attendance_rate": [90, 95, 85],
        "study_hours": [2, 3, 1],
        "final_result": ["Pass", "UNKNOWN", "Fail"]
    })

    cleaned = validate_student_data(df)
    assert len(cleaned) == 2  # Pass and Fail remain, UNKNOWN removed
    assert set(cleaned["final_result"]) == {"Pass", "Fail"}


def test_validate_student_data_filters_all_invalid_final_results():
    df = pd.DataFrame({
        "math_score": [80, 70],
        "reading_score": [75, 85],
        "writing_score": [78, 88],
        "attendance_rate": [90, 95],
        "study_hours": [2, 3],
        "final_result": ["UNKNOWN1", "UNKNOWN2"]
    })

    cleaned = validate_student_data(df)
    assert cleaned.empty  # All invalid, so empty


def test_load_data_with_invalid_final_result():
    from student_analytics.analytics.data_validation import load_data
    def mock_read_csv(path):
        return pd.DataFrame({
            "math_score": [80, 70],
            "reading_score": [75, 85],
            "writing_score": [78, 88],
            "attendance_rate": [90, 95],
            "study_hours": [2, 3],
            "final_result": ["Pass", "UNKNOWN"]
        })
    with patch('student_analytics.analytics.data_validation.pd.read_csv', mock_read_csv):
        df = load_data("dummy.csv")
        assert len(df) == 1  # UNKNOWN filtered out
        assert df.iloc[0]["final_result"] == "Pass"
