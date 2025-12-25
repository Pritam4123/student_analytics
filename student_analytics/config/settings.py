# student_analytics/config/settings.py

DB_CONFIG = {
    "host": "localhost",
    "database": "student_analytics_db",
    "user": "postgres",
    "password": "postgres123",
}

ANOMALY_THRESHOLDS = {
    "high_score": 70,
    "low_score": 60,
    "low_attendance": 75,
    "high_attendance": 75,
}
