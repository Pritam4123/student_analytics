def generate_insights(metrics, segment_metrics, anomalies):
    insights = []

    # Pass percentage insight
    if metrics.get("pass_percentage", 100) < 60:
        insights.append("Overall pass percentage is low; intervention required.")

    # Attendance insight (defensive)
    passed = segment_metrics.get("passed")
    failed = segment_metrics.get("failed")

    if passed and failed:
        if passed.get("avg_attendance", 0) > failed.get("avg_attendance", 0):
            insights.append("Attendance strongly correlates with passing outcome.")

    # Anomaly insight
    if anomalies.get("high_score_low_attendance", 0) > 0:
        insights.append("Some high-performing students have low attendance.")

    if anomalies.get("low_score_high_attendance", 0) > 0:
        insights.append("Some students attend regularly but still perform poorly.")

    if not insights:
        insights.append("No significant insights detected.")

    return insights

