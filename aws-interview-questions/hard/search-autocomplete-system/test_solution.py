"""
Tests for Design Search Autocomplete System (LeetCode 642)
AWS Interview Questions / Hard
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution_autocomplete", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
AutocompleteSystem = _solution_mod.AutocompleteSystem


def test_basic_autocomplete():
    ac = AutocompleteSystem(
        ["i love you", "island", "iroman", "i love leetcode"],
        [5, 3, 2, 2],
    )
    assert ac.input("i") == ["i love you", "island", "i love leetcode"]
    assert ac.input(" ") == ["i love you", "i love leetcode"]
    assert ac.input("a") == []
    assert ac.input("#") == []


def test_stores_new_sentence():
    ac = AutocompleteSystem(["i love you", "island", "iroman"], [5, 3, 2])
    ac.input("i")
    ac.input(" ")
    ac.input("a")
    ac.input("#")  # stores "i a"
    # Now "i a" should appear in results for "i " prefix
    assert ac.input("i") == ["i love you", "island", "iroman"]
    # "i " prefix matches "i love you" (freq 5) and "i a" (freq 1)
    assert ac.input(" ") == ["i love you", "i a"]


def test_top_three_sorted():
    ac = AutocompleteSystem(
        ["a", "ab", "abc", "abcd", "abcde"],
        [1, 2, 3, 4, 5],
    )
    result = ac.input("a")
    assert result == ["abcde", "abcd", "abc"]


def test_no_match():
    ac = AutocompleteSystem(["hello", "world"], [1, 1])
    assert ac.input("x") == []
    ac.input("#")
