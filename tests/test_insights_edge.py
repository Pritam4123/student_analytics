from student_analytics.analytics.insights import generate_insights


def test_generate_insights_no_inputs():
    insights = generate_insights(
        metrics={},
        segment_metrics={},
        anomalies={}
    )

    assert isinstance(insights, list)
