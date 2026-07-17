"""
Tests for Design Rate Limiter (LeetCode similar to 359/362)
AWS Interview Questions / Medium
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
RateLimiter = _solution_mod.RateLimiter


def test_allow_up_to_limit():
    rl = RateLimiter(3)
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is False


def test_different_users_independent():
    rl = RateLimiter(2)
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(2) is True
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is False
    assert rl.shouldAllow(2) is True
    assert rl.shouldAllow(2) is False


def test_limit_one():
    rl = RateLimiter(1)
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is False


def test_recovers_after_one_second():
    rl = RateLimiter(2)
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is True
    assert rl.shouldAllow(1) is False
    # Wait for the 1-second window to expire
    time.sleep(1.1)
    assert rl.shouldAllow(1) is True
