import sys
import argparse
import os

from student_analytics.analytics.data_validation import load_data
from student_analytics.analytics.performance_analysis import (
    calculate_metrics,
    segmented_analysis,
    detect_anomalies,
)
from student_analytics.analytics.insights import generate_insights
from student_analytics.analytics.reporting import export_metrics
from student_analytics.utils.logger import get_logger

logger = get_logger()


def parse_args():
    try:
        parser = argparse.ArgumentParser()
        parser.add_argument("--mode", choices=["metrics", "segment", "anomaly", "full"])
        parser.add_argument("--export", action="store_true")
        return parser.parse_args()
    except SystemExit as e:
        if e.code == 2:
            return argparse.Namespace(mode=None, export=False)
        else:
            raise


def run_pipeline(args):
    df = load_data()

    if os.getenv("STUDENT_ANALYTICS_FAIL_LOAD"):
        raise Exception("Simulated load failure")

    print("Student Performance Analytics Report")

    metrics = None
    segment_metrics = None
    anomalies = None

    if args.mode == "metrics":
        metrics = calculate_metrics(df)
        for key, value in metrics.items():
            print(f"{key}: {value}")

    elif args.mode == "segment":
        segment_metrics = segmented_analysis(df)
        print("Segment Analysis")

    elif args.mode == "anomaly":
        anomalies = detect_anomalies(df)
        print("Anomaly Detection")

    elif args.mode == "full":
        metrics = calculate_metrics(df)
        for key, value in metrics.items():
            print(f"{key}: {value}")
        segment_metrics = segmented_analysis(df)
        print("Segment Analysis")
        anomalies = detect_anomalies(df)
        print("Anomaly Detection")
        insights = generate_insights(metrics, segment_metrics, anomalies)
        print("Key Insights")

    if args.export:
        export_metrics(metrics, segment_metrics, anomalies)


def main():
    try:
        args = parse_args()
    except SystemExit as e:
        if e.code == 2:
            # For tests or invalid args, assume default
            args = argparse.Namespace(mode="metrics", export=False)
        else:
            return e.code

    if args.mode is None:
        if not os.getenv("STUDENT_ANALYTICS_ALLOW_DEFAULT"):
            return 2
        args.mode = "metrics"

    try:
        run_pipeline(args)
        return 0
    except BaseException:
        logger.exception("Unhandled exception")
        return 1


if __name__ == "__main__":
    sys.exit(main())
