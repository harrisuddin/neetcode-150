"""
Tests for Merge k Sorted Lists (LeetCode 23)
AWS Interview Questions / Hard
"""
import sys
from pathlib import Path

# Add repo root to path for lib imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))
sys.path.insert(0, str(Path(__file__).parent))

import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution_merge_k", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
Solution = _solution_mod.Solution

from lib import build_linked_list, linked_list_to_array


def test_merge_three_lists():
    sol = Solution()
    lists = [
        build_linked_list([1, 4, 5]),
        build_linked_list([1, 3, 4]),
        build_linked_list([2, 6]),
    ]
    result = sol.mergeKLists(lists)
    assert linked_list_to_array(result) == [1, 1, 2, 3, 4, 4, 5, 6]


def test_merge_empty_lists():
    sol = Solution()
    lists = []
    result = sol.mergeKLists(lists)
    assert linked_list_to_array(result) == []


def test_merge_all_empty():
    sol = Solution()
    lists = [None, None, None]
    result = sol.mergeKLists(lists)
    assert linked_list_to_array(result) == []


def test_merge_single_list():
    sol = Solution()
    lists = [build_linked_list([1, 2, 3])]
    result = sol.mergeKLists(lists)
    assert linked_list_to_array(result) == [1, 2, 3]
