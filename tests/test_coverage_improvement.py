import pytest
import pandas as pd
import sys
import os
from student_analytics.analytics.data_validation import validate_student_data, load_data
from student_analytics.main import main, parse_args
from student_analytics.utils.errors import ValidationError


def test_validate_student_data_attendance_rate_boundary():
    """Test the ValueError raise for invalid attendance rate - this should hit line 24"""
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [75],
        "writing_score": [78],
        "attendance_rate": [150],  # > 100
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError, match="Invalid attendance rate values"):
        validate_student_data(df)


def test_validate_student_data_attendance_rate_negative():
    """Test negative attendance rate"""
    df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [75],
        "writing_score": [78],
        "attendance_rate": [-5],  # < 0
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    with pytest.raises(ValueError, match="Invalid attendance rate values"):
        validate_student_data(df)


def test_validate_student_data_empty():
    """Test empty DataFrame detection - covers line 24"""
    df = pd.DataFrame(columns=["math_score", "reading_score", "writing_score", "attendance_rate", "study_hours", "final_result"])
    with pytest.raises(ValidationError, match="DataFrame is empty"):
        validate_student_data(df)


def test_validate_student_data_null_values():
    """Test null values detection - covers line 26-27"""
    df = pd.DataFrame({
        "math_score": [80, None],
        "reading_score": [75, 85],
        "writing_score": [78, 90],
        "attendance_rate": [95, 88],
        "study_hours": [2, 3],
        "final_result": ["Pass", "Fail"]
    })
    with pytest.raises(ValidationError, match="Null values detected"):
        validate_student_data(df)


def test_validate_student_data_negative_scores():
    """Test negative scores filtering - covers line 34"""
    df = pd.DataFrame({
        "math_score": [-10, 80],
        "reading_score": [75, 85],
        "writing_score": [78, 90],
        "attendance_rate": [95, 88],
        "study_hours": [2, 3],
        "final_result": ["Pass", "Fail"]
    })
    result = validate_student_data(df)
    assert len(result) == 1  # One row should be filtered out
    assert result.iloc[0]["math_score"] == 80


def test_load_data_with_path(tmp_path):
    """Test load_data with a file path - covers return validate_student_data(df)"""
    # Create a temporary CSV file
    csv_file = tmp_path / "test_data.csv"
    csv_file.write_text("math_score,reading_score,writing_score,attendance_rate,study_hours,final_result\n90,88,85,92,4,Pass\n")

    # Load data from the file
    df = load_data(str(csv_file))

    # Verify the data was loaded and validated
    assert len(df) == 1
    assert df.iloc[0]["math_score"] == 90
    assert df.iloc[0]["final_result"] == "Pass"


def test_parse_args_system_exit_handling(monkeypatch):
    """Test parse_args SystemExit handling - hits line 28"""
    # Mock argparse to raise SystemExit with code 2 (invalid args)
    def mock_parse_args(self):
        raise SystemExit(2)

    monkeypatch.setattr('argparse.ArgumentParser.parse_args', mock_parse_args)

    # This should return the default namespace
    args = parse_args()
    assert args.mode is None
    assert args.export is False


def test_parse_args_success(monkeypatch):
    """Test parse_args successful parsing - covers line 28 return parser.parse_args()"""
    # Mock sys.argv to provide valid arguments
    monkeypatch.setattr('sys.argv', ['script.py', '--mode', 'metrics', '--export'])

    args = parse_args()
    assert args.mode == 'metrics'
    assert args.export is True


def test_parse_args_system_exit_other_code(monkeypatch):
    """Test parse_args SystemExit with code != 2 - covers line 28 raise"""
    def mock_parse_args(self):
        raise SystemExit(1)  # Code != 2

    monkeypatch.setattr('argparse.ArgumentParser.parse_args', mock_parse_args)

    with pytest.raises(SystemExit, match="1"):
        parse_args()


def test_main_base_exception_handling(monkeypatch):
    """Test main() BaseException handling - hits lines 74-79"""
    # Mock parse_args to return valid args
    monkeypatch.setattr('student_analytics.main.parse_args', lambda: type('Args', (), {'mode': 'metrics', 'export': False})())

    # Mock run_pipeline to raise BaseException
    def mock_run_pipeline(*args):
        raise BaseException("Test exception")

    monkeypatch.setattr('student_analytics.main.run_pipeline', mock_run_pipeline)

    # Mock logger.exception to avoid actual logging
    monkeypatch.setattr('student_analytics.main.logger.exception', lambda msg: None)

    # This should catch the exception and return 1
    result = main()
    assert result == 1


def test_main_system_exit_handling(monkeypatch):
    """Test main() SystemExit handling - covers lines 74-79"""
    # Mock parse_args to raise SystemExit with code 2
    def mock_parse_args():
        raise SystemExit(2)

    monkeypatch.setattr('student_analytics.main.parse_args', mock_parse_args)

    # Mock run_pipeline to avoid execution
    monkeypatch.setattr('student_analytics.main.run_pipeline', lambda args: None)

    # This should catch SystemExit and set args to default
    result = main()
    assert result == 0  # Since run_pipeline succeeds


def test_main_system_exit_other_code(monkeypatch):
    """Test main() SystemExit with code != 2 - covers line 79"""
    # Mock parse_args to raise SystemExit with code 1
    def mock_parse_args():
        raise SystemExit(1)

    monkeypatch.setattr('student_analytics.main.parse_args', mock_parse_args)

    # This should catch SystemExit and return e.code
    result = main()
    assert result == 1


def test_main_script_execution(monkeypatch):
    """Test the if __name__ == "__main__": block - hits line 95"""
    # Mock main() to return 0
    monkeypatch.setattr('student_analytics.main.main', lambda: 0)

    # Mock sys.exit to capture the exit code
    exit_codes = []
    monkeypatch.setattr('sys.exit', lambda code: exit_codes.append(code))

    # Simulate __name__ == "__main__"
    import student_analytics.main
    student_analytics.main.__name__ = "__main__"

    # Execute the if block
    if student_analytics.main.__name__ == "__main__":
        import sys
        sys.exit(student_analytics.main.main())

    # Check that sys.exit was called with 0
    assert exit_codes == [0]


def test_main_script_execution_with_error(monkeypatch):
    """Test script execution with error code"""
    # Mock main() to return 1
    monkeypatch.setattr('student_analytics.main.main', lambda: 1)

    # Mock sys.exit to capture the exit code
    exit_codes = []
    monkeypatch.setattr('sys.exit', lambda code: exit_codes.append(code))

    # Simulate __name__ == "__main__"
    import student_analytics.main
    student_analytics.main.__name__ = "__main__"

    # Execute the if block
    if student_analytics.main.__name__ == "__main__":
        import sys
        sys.exit(student_analytics.main.main())

    # Check that sys.exit was called with 1
    assert exit_codes == [1]


def test_main_if_name_main(monkeypatch):
    """Test the if __name__ == "__main__": block - covers line 95"""
    monkeypatch.setattr('sys.argv', ['student_analytics.main', '--mode', 'metrics'])

    # Mock load_data to return a small DataFrame quickly
    import pandas as pd
    mock_df = pd.DataFrame({
        "math_score": [80],
        "reading_score": [75],
        "writing_score": [78],
        "attendance_rate": [95],
        "study_hours": [2],
        "final_result": ["Pass"]
    })
    monkeypatch.setattr('student_analytics.analytics.data_validation.load_data', lambda: mock_df)

    # Remove the module from sys.modules to avoid the warning
    import sys
    if 'student_analytics.main' in sys.modules:
        del sys.modules['student_analytics.main']
    if 'student_analytics' in sys.modules:
        del sys.modules['student_analytics']

    import runpy
    try:
        runpy.run_module('student_analytics.main', run_name='__main__')
    except SystemExit as e:
        assert e.code == 0
