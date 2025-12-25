import subprocess
import sys

def test_cli_fails_on_invalid_mode():
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics", "--mode", "invalid"],
        capture_output=True,
        text=True
    )
    assert result.returncode != 0


def test_cli_fails_when_data_missing(monkeypatch):
    # Use env var so subprocess run will see the failure simulation
    monkeypatch.setenv("STUDENT_ANALYTICS_FAIL_LOAD", "1")

    result = subprocess.run(
        [sys.executable, "-m", "student_analytics"],
        capture_output=True,
        text=True
    )

    assert result.returncode != 0