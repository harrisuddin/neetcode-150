"""
Tests for Design Log Storage System (LeetCode 635)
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
LogSystem = _solution_mod.LogSystem


def test_retrieve_by_year():
    log = LogSystem()
    log.put(1, "2017:01:01:23:59:59")
    log.put(2, "2017:01:02:23:59:59")
    log.put(3, "2018:01:01:23:59:59")
    result = log.retrieve("2016:01:01:01:01:01", "2017:12:31:23:59:59", "Year")
    assert sorted(result) == [1, 2]


def test_retrieve_by_hour():
    log = LogSystem()
    log.put(1, "2017:01:01:23:59:59")
    log.put(2, "2017:01:02:01:00:00")
    result = log.retrieve("2017:01:01:20:00:00", "2017:01:01:23:59:59", "Hour")
    assert result == [1]


def test_retrieve_by_second():
    log = LogSystem()
    log.put(1, "2017:01:01:23:59:58")
    log.put(2, "2017:01:01:23:59:59")
    log.put(3, "2017:01:01:23:59:00")
    result = log.retrieve("2017:01:01:23:59:58", "2017:01:01:23:59:59", "Second")
    assert sorted(result) == [1, 2]


def test_retrieve_empty():
    log = LogSystem()
    log.put(1, "2017:01:01:23:59:59")
    result = log.retrieve("2018:01:01:00:00:00", "2018:12:31:23:59:59", "Year")
    assert result == []
