import pandas as pd
import pytest
from student_analytics.analytics.data_validation import validate_student_data

def test_invalid_attendance():
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [70],
        "writing_score": [60],
        "attendance_rate": [150],  # invalid
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError):
        validate_student_data(df)

def test_missing_column():
    df = pd.DataFrame({
        "math_score": [80]
    })
    with pytest.raises(ValueError):
        validate_student_data(df)
