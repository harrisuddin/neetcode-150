"""
Tests for Design File System (LeetCode 1166)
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
FileSystem = _solution_mod.FileSystem


def test_create_and_get():
    fs = FileSystem()
    assert fs.createPath("/a", 1) is True
    assert fs.get("/a") == 1


def test_create_nested_path():
    fs = FileSystem()
    assert fs.createPath("/leet", 1) is True
    assert fs.createPath("/leet/code", 2) is True
    assert fs.get("/leet/code") == 2


def test_create_without_parent_fails():
    fs = FileSystem()
    assert fs.createPath("/c/d", 1) is False
    assert fs.get("/c/d") == -1


def test_create_existing_path_fails():
    fs = FileSystem()
    assert fs.createPath("/a", 1) is True
    assert fs.createPath("/a", 2) is False
    assert fs.get("/a") == 1
