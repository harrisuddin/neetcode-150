"""
Tests for Sliding Window Median (LeetCode 480)
AWS Interview Questions / Hard
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution_median", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
Solution = _solution_mod.Solution


def test_example_1():
    sol = Solution()
    result = sol.medianSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3)
    assert result == [1.0, -1.0, -1.0, 3.0, 5.0, 6.0]


def test_example_2():
    sol = Solution()
    result = sol.medianSlidingWindow([1, 2, 3, 4, 2, 3, 1, 4, 2], 3)
    assert result == [2.0, 3.0, 3.0, 3.0, 2.0, 3.0, 2.0]


def test_even_window():
    sol = Solution()
    result = sol.medianSlidingWindow([1, 2, 3, 4], 4)
    assert result == [2.5]


def test_window_equals_array():
    sol = Solution()
    result = sol.medianSlidingWindow([1, 2, 3], 3)
    assert result == [2.0]
