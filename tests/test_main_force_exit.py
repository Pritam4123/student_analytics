import pytest
import argparse
import student_analytics.main as main_mod

def test_main_keyboard_interrupt(monkeypatch):
    monkeypatch.setattr(main_mod, "parse_args", lambda: argparse.Namespace(mode="metrics", export=False))
    monkeypatch.setattr(main_mod, "run_pipeline", lambda _: (_ for _ in ()).throw(KeyboardInterrupt))
    assert main_mod.main() == 1
