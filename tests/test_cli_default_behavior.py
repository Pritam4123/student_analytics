import subprocess
import sys
import os

def test_default_mode_disallowed_by_default(tmp_path, monkeypatch):
    # run without --mode
    env = os.environ.copy()
    env.pop("STUDENT_ANALYTICS_ALLOW_DEFAULT", None)
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics"],
        capture_output=True,
        text=True,
        env=env
    )
    # parse_args logic should detect missing explicit mode and exit 2
    assert result.returncode == 2

def test_default_mode_allowed_with_env(monkeypatch):
    monkeypatch.setenv("STUDENT_ANALYTICS_ALLOW_DEFAULT", "1")
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0