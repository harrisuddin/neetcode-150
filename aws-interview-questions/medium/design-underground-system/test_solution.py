"""
Tests for Design Underground System (LeetCode 1396)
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
UndergroundSystem = _solution_mod.UndergroundSystem


def test_single_journey():
    us = UndergroundSystem()
    us.checkIn(45, "Leyton", 3)
    us.checkOut(45, "Waterloo", 15)
    assert us.getAverageTime("Leyton", "Waterloo") == 12.0


def test_multiple_journeys_average():
    us = UndergroundSystem()
    us.checkIn(10, "Leyton", 3)
    us.checkOut(10, "Waterloo", 15)  # 12
    us.checkIn(5, "Leyton", 10)
    us.checkOut(5, "Waterloo", 16)  # 6
    assert us.getAverageTime("Leyton", "Waterloo") == 9.0


def test_different_routes():
    us = UndergroundSystem()
    us.checkIn(1, "A", 0)
    us.checkOut(1, "B", 10)
    us.checkIn(2, "A", 0)
    us.checkOut(2, "C", 20)
    assert us.getAverageTime("A", "B") == 10.0
    assert us.getAverageTime("A", "C") == 20.0


def test_overlapping_checkins():
    us = UndergroundSystem()
    us.checkIn(1, "A", 0)
    us.checkIn(2, "A", 1)
    us.checkOut(1, "B", 5)  # 5
    us.checkOut(2, "B", 10)  # 9
    assert us.getAverageTime("A", "B") == 7.0
