"""
Tests for Logger Rate Limiter (LeetCode 359)
AWS Interview Questions / Easy
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
Logger = _solution_mod.Logger


def test_first_message_printed():
    logger = Logger()
    assert logger.shouldPrintMessage(1, "foo") is True
    assert logger.shouldPrintMessage(2, "bar") is True


def test_duplicate_within_window_not_printed():
    logger = Logger()
    assert logger.shouldPrintMessage(1, "foo") is True
    assert logger.shouldPrintMessage(3, "foo") is False
    assert logger.shouldPrintMessage(10, "foo") is False


def test_duplicate_after_window_printed():
    logger = Logger()
    assert logger.shouldPrintMessage(1, "foo") is True
    assert logger.shouldPrintMessage(11, "foo") is True


def test_boundary_exactly_ten_seconds():
    logger = Logger()
    assert logger.shouldPrintMessage(0, "msg") is True
    assert logger.shouldPrintMessage(9, "msg") is False
    assert logger.shouldPrintMessage(10, "msg") is True
