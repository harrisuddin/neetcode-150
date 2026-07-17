"""
Tests for Moving Average from Data Stream (LeetCode 346)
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
MovingAverage = _solution_mod.MovingAverage


def test_basic_average():
    ma = MovingAverage(3)
    assert ma.next(1) == 1.0
    assert ma.next(10) == 5.5
    assert ma.next(3) == (1 + 10 + 3) / 3


def test_sliding_window():
    ma = MovingAverage(3)
    ma.next(1)
    ma.next(10)
    ma.next(3)
    # Window now full; next call evicts 1
    assert ma.next(5) == (10 + 3 + 5) / 3


def test_window_size_one():
    ma = MovingAverage(1)
    assert ma.next(4) == 4.0
    assert ma.next(0) == 0.0


def test_partial_window():
    ma = MovingAverage(5)
    assert ma.next(1) == 1.0
    assert ma.next(2) == 1.5
    assert ma.next(3) == 2.0
