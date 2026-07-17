"""
Tests for Time Based Key-Value Store (LeetCode 981)
AWS Interview Questions / Medium
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
TimeMap = _solution_mod.TimeMap


def test_basic_set_get():
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"


def test_multiple_timestamps():
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"


def test_before_first_timestamp():
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 0) == ""


def test_missing_key():
    tm = TimeMap()
    assert tm.get("missing", 1) == ""
