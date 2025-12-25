import pandas as pd
from student_analytics.db.connection import get_engine
from student_analytics.db.queries import STUDENT_PERFORMANCE_QUERY
from student_analytics.analytics.validation import validate_dataframe
from student_analytics.analytics.data_validation import validate_student_data
from student_analytics.config.settings import ANOMALY_THRESHOLDS

def load_data():
    engine = get_engine()
    df = pd.read_sql(STUDENT_PERFORMANCE_QUERY, engine)

    if df is None or df.empty:
        raise RuntimeError("No data returned from database")

    validate_dataframe(df)
    validate_student_data(df)
    return df

def _safe_mean(df, col):
    if df is None or df.empty:
        return 0.0
    if col not in df.columns:
        return 0.0
    s = pd.to_numeric(df[col], errors="coerce").dropna()
    return 0.0 if s.empty else round(s.mean(), 2)

def calculate_metrics(df):
    if df is None or df.empty:
        return {}

    total_students = len(df)

    if "final_result" not in df.columns:
        return {}

    passed = df[df["final_result"] == "Pass"]
    failed = df[df["final_result"] == "Fail"]

    insights = {
        "avg_math": _safe_mean(df, "math_score"),
        "avg_reading": _safe_mean(df, "reading_score"),
        "avg_writing": _safe_mean(df, "writing_score"),
        "pass_percentage": round((len(passed) / total_students) * 100, 2) if total_students else 0,
        "fail_percentage": round((len(failed) / total_students) * 100, 2) if total_students else 0,
        "avg_attendance_passed": _safe_mean(passed, "attendance_rate"),
        "avg_study_hours_passed": _safe_mean(passed, "study_hours")
    }

    return insights

def segmented_analysis(df):
    report = {}

    if df is None or df.empty or "final_result" not in df.columns:
        return report

    grouped = df.groupby("final_result")

    # only select cols that exist
    score_cols = [c for c in ["math_score", "reading_score", "writing_score"] if c in df.columns]
    if score_cols:
        report["avg_scores_by_result"] = grouped[score_cols].mean().round(2)
    else:
        report["avg_scores_by_result"] = pd.DataFrame()

    if "attendance_rate" in df.columns:
        report["avg_attendance_by_result"] = grouped["attendance_rate"].mean().round(2)
    else:
        report["avg_attendance_by_result"] = pd.Series(dtype=float)

    if "study_hours" in df.columns:
        report["avg_study_hours_by_result"] = grouped["study_hours"].mean().round(2)
    else:
        report["avg_study_hours_by_result"] = pd.Series(dtype=float)

    corr_cols = [c for c in ["math_score", "reading_score", "writing_score", "attendance_rate", "study_hours"] if c in df.columns]
    if corr_cols:
        correlations = df[corr_cols].corr().round(2)
    else:
        correlations = pd.DataFrame()

    report["correlations"] = correlations

    return report

def split_by_result(df):
    if df is None or df.empty or "final_result" not in df.columns:
        return pd.DataFrame(), pd.DataFrame()
    passed = df[df["final_result"] == "Pass"]
    failed = df[df["final_result"] == "Fail"]
    return passed, failed

def calculate_segment_metrics(passed, failed):
    if (passed is None or passed.empty) and (failed is None or failed.empty):
        return {
            "passed": {"count": 0},
            "failed": {"count": 0}
        }

    p_count = 0 if passed is None else len(passed)
    f_count = 0 if failed is None else len(failed)

    return {
        "passed": {
            "count": p_count,
            "avg_math": _safe_mean(passed, "math_score"),
            "avg_attendance": _safe_mean(passed, "attendance_rate"),
            "avg_study_hours": _safe_mean(passed, "study_hours"),
        },
        "failed": {
            "count": f_count,
            "avg_math": _safe_mean(failed, "math_score"),
            "avg_attendance": _safe_mean(failed, "attendance_rate"),
            "avg_study_hours": _safe_mean(failed, "study_hours"),
        }
    }

def detect_anomalies(
    df,
    high_score=75,
    low_score=40,
    low_attendance=55,
    high_attendance=90,
):
    if df is None or df.empty:
        return {}

    # allow global overrides from settings
    if isinstance(ANOMALY_THRESHOLDS, dict):
        high_score = ANOMALY_THRESHOLDS.get("high_score", high_score)
        low_score = ANOMALY_THRESHOLDS.get("low_score", low_score)
        low_attendance = ANOMALY_THRESHOLDS.get("low_attendance", low_attendance)
        high_attendance = ANOMALY_THRESHOLDS.get("high_attendance", high_attendance)

    anomalies = {}

    if "math_score" in df.columns and "attendance_rate" in df.columns:
        anomalies["high_score_low_attendance"] = int(len(
            df[(pd.to_numeric(df["math_score"], errors="coerce") >= high_score) &
               (pd.to_numeric(df["attendance_rate"], errors="coerce") < low_attendance)]
        ))
        anomalies["low_score_high_attendance"] = int(len(
            df[(pd.to_numeric(df["math_score"], errors="coerce") < low_score) &
               (pd.to_numeric(df["attendance_rate"], errors="coerce") >= high_attendance)]
        ))
    else:
        anomalies["high_score_low_attendance"] = 0
        anomalies["low_score_high_attendance"] = 0

    return anomalies