import os
from student_analytics.analytics.reporting import export_metrics


def test_export_metrics_creates_file(tmp_path):
    metrics = {"avg_math": 70}
    segment_metrics = {}
    anomalies = {}

    output_dir = tmp_path / "outputs"
    os.makedirs(output_dir)

    export_metrics(metrics, segment_metrics, anomalies, output_dir=str(output_dir))

    files = os.listdir(output_dir)
    assert len(files) == 1
