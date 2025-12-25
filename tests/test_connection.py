import pytest
from unittest.mock import patch
from student_analytics.db.connection import get_engine

def test_get_engine():
    with patch('student_analytics.db.connection.create_engine') as mock_engine:
        mock_engine.return_value = 'mock_engine'
        engine = get_engine()
        assert engine == 'mock_engine'
        mock_engine.assert_called_once()
