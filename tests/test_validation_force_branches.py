import pandas as pd
import pytest
from student_analytics.analytics.validation import validate_dataframe

def base_df():
    return pd.DataFrame({
        "math_score": [80],
        "reading_score": [80],
        "writing_score": [80],
        "attendance_rate": [80],
        "study_hours": [2],
        "final_result": ["Pass"]
    })

def test_pass_valid_dataframe():
    df = base_df()
    assert validate_dataframe(df) is True

def test_fail_invalid_final_result_case():
    df = base_df()
    df["final_result"] = ["pass"]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_scores_above_100():
    df = base_df()
    df["math_score"] = [110]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_negative_study_hours():
    df = base_df()
    df["study_hours"] = [-1]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_non_numeric_attendance():
    df = base_df()
    df["attendance_rate"] = ["abc"]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_non_numeric_study_hours():
    df = base_df()
    df["study_hours"] = ["abc"]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_business_rule_passed_low_attendance():
    df = base_df()
    df["attendance_rate"] = [70]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_business_rule_passed_low_avg():
    df = base_df()
    df["math_score"] = [30]
    df["reading_score"] = [30]
    df["writing_score"] = [30]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_business_rule_suspicious():
    df = base_df()
    df["attendance_rate"] = [0]
    df["study_hours"] = [2]
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_missing_columns():
    df = pd.DataFrame({"math_score": [80]})
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_nulls():
    df = base_df()
    df.loc[0, "math_score"] = None
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_empty():
    df = pd.DataFrame()
    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_not_dataframe():
    with pytest.raises(TypeError):
        validate_dataframe("not df")
