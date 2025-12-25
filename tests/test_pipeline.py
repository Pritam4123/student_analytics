from student_analytics.analytics.performance_analysis import (
    calculate_metrics,
    detect_anomalies
)
import pandas as pd

def test_full_pipeline_smoke():
    df = pd.DataFrame({
        "math_score": [80, 40],
        "reading_score": [75, 45],
        "writing_score": [70, 50],
        "attendance_rate": [90, 60],
        "study_hours": [3, 2],
        "final_result": ["Pass", "Fail"]
    })

    metrics = calculate_metrics(df)
    anomalies = detect_anomalies(df)

    assert "pass_percentage" in metrics
    assert isinstance(anomalies, dict)
