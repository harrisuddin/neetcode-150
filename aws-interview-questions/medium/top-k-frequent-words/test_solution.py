"""
Tests for Top K Frequent Words (LeetCode 692)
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


def test_basic_frequency():
    sol = Solution()
    result = sol.topKFrequentWords(["i", "love", "leetcode", "i", "love", "coding"], 2)
    assert result == ["i", "love"]


def test_lexicographic_tiebreak():
    sol = Solution()
    result = sol.topKFrequentWords(["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4)
    assert result == ["the", "is", "sunny", "day"]


def test_single_word():
    sol = Solution()
    result = sol.topKFrequentWords(["a", "a", "a", "b", "b", "c"], 1)
    assert result == ["a"]


def test_k_equals_unique():
    sol = Solution()
    result = sol.topKFrequentWords(["a", "b", "c"], 3)
    assert result == ["a", "b", "c"]
