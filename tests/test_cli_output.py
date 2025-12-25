import subprocess
import sys

def run_mode(mode):
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics", "--mode", mode],
        capture_output=True,
        text=True
    )
    return result

def test_metrics_mode_outputs():
    r = run_mode("metrics")
    assert r.returncode == 0

def test_segment_mode_outputs():
    r = run_mode("segment")
    assert r.returncode == 0

def test_anomaly_mode_outputs():
    r = run_mode("anomaly")
    assert r.returncode == 0

def test_full_mode_outputs_all():
    r = run_mode("full")
    assert r.returncode == 0
    

    