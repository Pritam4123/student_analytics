from student_analytics.analytics.insights import generate_insights


def test_generate_insights_basic():
    metrics = {
        "pass_percentage": 45
    }
    segment_metrics = {}
    anomalies = {
        "high_score_low_attendance": 2
    }

    insights = generate_insights(metrics, segment_metrics, anomalies)

    assert isinstance(insights, list)
    assert len(insights) > 0
    
def test_generate_insights_no_anomalies():
    metrics = {"pass_percentage": 80}
    segment_metrics = {}
    anomalies = {"high_score_low_attendance": 0}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert isinstance(insights, list)

def test_generate_insights_empty_inputs():
    # should handle empty inputs without raising
    insights = generate_insights({}, {}, {})
    assert isinstance(insights, list)

def test_generate_insights_with_segment_metrics():
    metrics = {"pass_percentage": 60}
    segment_metrics = {"grade_10": {"pass_percentage": 50}}
    anomalies = {"high_score_low_attendance": 1}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert isinstance(insights, list)

def test_generate_insights_low_pass():
    metrics = {"pass_percentage": 50}
    segment_metrics = {}
    anomalies = {}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert "Overall pass percentage is low; intervention required." in insights

def test_generate_insights_attendance_insight():
    metrics = {"pass_percentage": 60}
    segment_metrics = {
        "passed": {"avg_attendance": 90},
        "failed": {"avg_attendance": 70}
    }
    anomalies = {}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert "Attendance strongly correlates with passing outcome." in insights

def test_generate_insights_anomaly_high_score_low_attendance():
    metrics = {"pass_percentage": 80}
    segment_metrics = {}
    anomalies = {"high_score_low_attendance": 1}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert "Some high-performing students have low attendance." in insights

def test_generate_insights_anomaly_low_score_high_attendance():
    metrics = {"pass_percentage": 80}
    segment_metrics = {}
    anomalies = {"low_score_high_attendance": 1}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert "Some students attend regularly but still perform poorly." in insights

def test_generate_insights_no_insights():
    metrics = {"pass_percentage": 80}
    segment_metrics = {}
    anomalies = {"high_score_low_attendance": 0}

    insights = generate_insights(metrics, segment_metrics, anomalies)
    assert "No significant insights detected." in insights
