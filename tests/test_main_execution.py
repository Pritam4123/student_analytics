from student_analytics.main import main, run_pipeline
import sys
import pytest
import argparse
from unittest.mock import patch

def test_main_metrics(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--mode", "metrics"])
    assert main() == 0

def test_main_anomaly(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--mode", "anomaly"])
    assert main() == 0

def test_main_full(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--mode", "full"])
    assert main() == 0


def test_run_pipeline_metrics(capfd):
    args = argparse.Namespace(mode="metrics", export=False)
    print("test")
    run_pipeline(args)
    captured = capfd.readouterr()
    assert "test" in captured.out
    assert "Student Performance Analytics Report" in captured.out
    assert "avg_math" in captured.out


def test_run_pipeline_anomaly(capfd):
    args = argparse.Namespace(mode="anomaly", export=False)
    run_pipeline(args)
    captured = capfd.readouterr()
    assert "Student Performance Analytics Report" in captured.out
    assert "Anomaly Detection" in captured.out


def test_run_pipeline_segment(capfd):
    args = argparse.Namespace(mode="segment", export=False)
    run_pipeline(args)
    captured = capfd.readouterr()
    assert "Student Performance Analytics Report" in captured.out
    assert "Segment Analysis" in captured.out


def test_run_pipeline_full(capfd):
    args = argparse.Namespace(mode="full", export=False)
    run_pipeline(args)
    captured = capfd.readouterr()
    assert "avg_math" in captured.out
    assert "Segment Analysis" in captured.out
    assert "Anomaly Detection" in captured.out
    assert "Key Insights" in captured.out


def test_main_default_mode(monkeypatch):
    monkeypatch.setattr("os.getenv", lambda key: "1" if key == "STUDENT_ANALYTICS_ALLOW_DEFAULT" else None)
    monkeypatch.setattr(sys, "argv", ["prog"])
    assert main() == 0


def test_main_no_mode_no_env(monkeypatch):
    monkeypatch.setattr("os.getenv", lambda key: None)
    monkeypatch.setattr(sys, "argv", ["prog"])
    assert main() == 2


def test_main_exception(monkeypatch):
    monkeypatch.setattr("os.getenv", lambda key: "1" if key == "STUDENT_ANALYTICS_FAIL_LOAD" else None)
    monkeypatch.setattr(sys, "argv", ["prog", "--mode", "metrics"])
    assert main() == 1


def test_main_no_exit_metrics(monkeypatch, capsys):
    monkeypatch.setattr(sys, "exit", lambda code: None)  # prevent exit
    monkeypatch.setattr(sys, "argv", ["prog", "--mode", "metrics"])
    main()
    captured = capsys.readouterr()
    # No prints, just check it runs without error


def test_main_no_exit_full(monkeypatch, capsys):
    monkeypatch.setattr(sys, "exit", lambda code: None)  # prevent exit
    monkeypatch.setattr(sys, "argv", ["prog", "--mode", "full"])
    main()
    captured = capsys.readouterr()
    # No prints, just check it runs without error


def test_run_pipeline_export(capsys):
    with patch("student_analytics.analytics.reporting.export_metrics", lambda *args: None):
        args = argparse.Namespace(mode="metrics", export=True)
        run_pipeline(args)
        captured = capsys.readouterr()
        assert "Report exported successfully" in captured.out


def test_parse_args_invalid_mode(monkeypatch):
    monkeypatch.setattr("sys.argv", ["prog", "--mode", "invalid"])
    from student_analytics.main import parse_args
    args = parse_args()
    assert args.mode is None
    assert args.export is False


def test_main_mode_none_without_env(monkeypatch):
    monkeypatch.setattr("os.getenv", lambda key: None)
    monkeypatch.setattr("sys.argv", ["prog"])
    assert main() == 2


def test_main_mode_none_with_env(monkeypatch):
    monkeypatch.setattr("os.getenv", lambda key: "1" if key == "STUDENT_ANALYTICS_ALLOW_DEFAULT" else None)
    monkeypatch.setattr("sys.argv", ["prog"])
    assert main() == 0
