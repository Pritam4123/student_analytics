import pandas as pd
try:
    from student_analytics.analytics.performance_analysis import segmented_analysis
except ImportError:
    from analytics.performance_analysis import segmented_analysis

def test_segmented_analysis_includes_correlations_and_means():
    df = pd.DataFrame({
        "math_score": [80, 40],
        "reading_score": [70, 50],
        "writing_score": [75, 45],
        "attendance_rate": [90, 60],
        "study_hours": [3, 1],
        "final_result": ["Pass", "Fail"]
    })
    report = segmented_analysis(df)
    assert "avg_scores_by_result" in report
    assert "correlations" in report
    assert "passed" in report["avg_scores_by_result"]
    assert "failed" in report["avg_scores_by_result"]
