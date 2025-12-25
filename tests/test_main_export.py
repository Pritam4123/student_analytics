import subprocess
import sys

def test_cli_runs_full_with_export():
    result = subprocess.run(
        [sys.executable, "-m", "student_analytics", "--mode", "full", "--export"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
