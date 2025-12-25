import json
import os

def export_metrics(metrics, segment_metrics, anomalies, output_dir="outputs"):
    os.makedirs(output_dir, exist_ok=True)

    report = {
        "metrics": metrics,
        "segment_metrics": segment_metrics,
        "anomalies": anomalies
    }

    output_path = os.path.join(output_dir, "student_performance_report.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    print("Report exported successfully")
    return output_path

