"""
Tests for Design Hit Counter (LeetCode 362)
AWS Interview Questions / Easy
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from solution import HitCounter


def test_basic_hits():
    counter = HitCounter()
    counter.hit(1)
    counter.hit(2)
    counter.hit(3)
    assert counter.getHits(4) == 3


def test_hits_expire():
    counter = HitCounter()
    counter.hit(1)
    counter.hit(2)
    counter.hit(3)
    # At timestamp 301, hits at timestamp 1 should expire
    assert counter.getHits(301) == 2


def test_all_expire():
    counter = HitCounter()
    counter.hit(1)
    counter.hit(2)
    counter.hit(3)
    # At timestamp 301+, all should expire
    assert counter.getHits(310) == 0


def test_same_timestamp():
    counter = HitCounter()
    counter.hit(1)
    counter.hit(1)
    counter.hit(1)
    assert counter.getHits(1) == 3
    assert counter.getHits(300) == 3
    assert counter.getHits(301) == 0
