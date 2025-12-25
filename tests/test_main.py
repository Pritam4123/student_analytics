import subprocess
import sys


def test_cli_metrics_runs():
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics", "--mode", "metrics"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0


def test_cli_anomaly_runs():
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics", "--mode", "anomaly"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0


def test_cli_full_runs():
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics", "--mode", "full"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
