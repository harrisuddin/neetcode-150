"""
Tests for String Compression (LeetCode 443)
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
Solution = _solution_mod.Solution


def test_basic_compression():
    sol = Solution()
    chars = ["a", "a", "b", "b", "c", "c", "c"]
    length = sol.compress(chars)
    assert length == 6
    assert chars[:length] == ["a", "2", "b", "2", "c", "3"]


def test_single_chars():
    sol = Solution()
    chars = ["a"]
    length = sol.compress(chars)
    assert length == 1
    assert chars[:length] == ["a"]


def test_multi_digit_count():
    sol = Solution()
    chars = ["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]
    length = sol.compress(chars)
    assert length == 4
    assert chars[:length] == ["a", "b", "1", "2"]


def test_no_compression_needed():
    sol = Solution()
    chars = ["a", "b", "c"]
    length = sol.compress(chars)
    assert length == 3
    assert chars[:length] == ["a", "b", "c"]
