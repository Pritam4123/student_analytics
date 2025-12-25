import pandas as pd
from student_analytics.analytics.performance_analysis import calculate_metrics

def test_calculate_metrics_basic():
    df = pd.DataFrame({
        "math_score": [80, 50],
        "reading_score": [70, 60],
        "writing_score": [75, 55],
        "attendance_rate": [90, 85],
        "study_hours": [3, 2],
        "final_result": ["Pass", "Fail"]
    })

    metrics = calculate_metrics(df)

    assert metrics["pass_percentage"] == 50.0
    assert metrics["fail_percentage"] == 50.0
