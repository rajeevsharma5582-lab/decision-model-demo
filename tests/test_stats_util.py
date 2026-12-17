# tests/test_stats_util.py
import pytest
from stats_util import mean


def test_mean_normal():
    assert mean([1, 2, 3, 4, 5]) == 3.0


def test_mean_single():
    assert mean([42]) == 42.0


def test_mean_empty():
    with pytest.raises(ValueError):
    mean([])
