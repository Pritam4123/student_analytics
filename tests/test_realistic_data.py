import pandas as pd
from student_analytics.analytics.performance_analysis import calculate_metrics

def test_realistic_score_ranges():
    df = pd.DataFrame({
        "math_score": [0, 100, 55],
        "reading_score": [10, 95, 60],
        "writing_score": [20, 85, 70],
        "attendance_rate": [0, 100, 75],
        "study_hours": [0, 10, 3],
        "final_result": ["Fail", "Pass", "Pass"]
    })

    metrics = calculate_metrics(df)

    assert 0 <= metrics["pass_percentage"] <= 100
