"""
Tests for Design Circular Queue (LeetCode 622)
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
MyCircularQueue = _solution_mod.MyCircularQueue


def test_basic_operations():
    q = MyCircularQueue(3)
    assert q.enQueue(1) is True
    assert q.enQueue(2) is True
    assert q.enQueue(3) is True
    assert q.enQueue(4) is False
    assert q.Rear() == 3
    assert q.isFull() is True
    assert q.deQueue() is True
    assert q.enQueue(4) is True
    assert q.Rear() == 4


def test_front_and_rear():
    q = MyCircularQueue(3)
    assert q.Front() == -1
    assert q.Rear() == -1
    q.enQueue(10)
    q.enQueue(20)
    assert q.Front() == 10
    assert q.Rear() == 20


def test_empty_and_dequeue():
    q = MyCircularQueue(2)
    assert q.isEmpty() is True
    assert q.deQueue() is False
    q.enQueue(1)
    assert q.isEmpty() is False
    assert q.deQueue() is True
    assert q.isEmpty() is True


def test_wrap_around():
    q = MyCircularQueue(3)
    q.enQueue(1)
    q.enQueue(2)
    q.enQueue(3)
    q.deQueue()
    q.deQueue()
    q.enQueue(4)
    q.enQueue(5)
    assert q.Front() == 3
    assert q.Rear() == 5
