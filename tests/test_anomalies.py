import pandas as pd
from student_analytics.analytics.performance_analysis import detect_anomalies

def test_detect_anomalies():
    df = pd.DataFrame({
        "math_score": [90, 30],
        "attendance_rate": [50, 95]
    })

    anomalies = detect_anomalies(df)

    assert anomalies["high_score_low_attendance"] == 1
    assert anomalies["low_score_high_attendance"] == 1
