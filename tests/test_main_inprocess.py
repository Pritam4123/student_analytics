import types
import pandas as pd
import pytest

import student_analytics.main as main_mod

def sample_df():
    return pd.DataFrame({
        "math_score": [80, 40],
        "reading_score": [70, 50],
        "writing_score": [75, 45],
        "attendance_rate": [90, 60],
        "study_hours": [3, 1],
        "final_result": ["Pass", "Fail"]
    })

def test_main_metrics_mode(monkeypatch, capsys):
    monkeypatch.setattr(main_mod, "parse_args", lambda: types.SimpleNamespace(mode="metrics", export=False, verbose=False, dry_run=False))
    monkeypatch.setattr(main_mod, "load_data", lambda: sample_df())
    assert main_mod.main() == 0

def test_main_full_with_export(monkeypatch, capsys):
    monkeypatch.setattr(main_mod, "parse_args", lambda: types.SimpleNamespace(mode="full", export=True, verbose=False, dry_run=False))
    monkeypatch.setattr(main_mod, "load_data", lambda: sample_df())
    monkeypatch.setattr(main_mod, "export_metrics", lambda *args, **kwargs: None)
    assert main_mod.main() == 0

def test_main_empty_df_exits(monkeypatch):
    monkeypatch.setattr(main_mod, "parse_args", lambda: types.SimpleNamespace(mode="full", export=False, verbose=False, dry_run=False))
    monkeypatch.setattr(main_mod, "load_data", lambda: pd.DataFrame())
    assert main_mod.main() == 1

def test_main_fail_hook_env(monkeypatch):
    monkeypatch.setenv("STUDENT_ANALYTICS_FAIL_LOAD", "1")
    monkeypatch.setattr(main_mod, "parse_args", lambda: types.SimpleNamespace(mode="full", export=False, verbose=False, dry_run=False))
    assert main_mod.main() == 1
