import pytest
from stats_util import mean


def test_mean_normal():
    assert mean([1, 2, 3, 4, 5]) == 3.0


def test_mean_single():
    assert mean([42]) == 42.0


def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])


from stats_util import count_above


def test_count_above_empty():
    assert count_above([], 5) == 0


def test_count_above_none_exceed():
    assert count_above([1, 2, 3, 4, 5], 5) == 0
    assert count_above([1, 2, 3], 10) == 0


def test_count_above_some_exceed():
    assert count_above([1, 5, 10, 3, 8], 5) == 2


def test_count_above_all_exceed():
    assert count_above([6, 7, 8], 5) == 3


def test_count_above_with_floats():
    assert count_above([1.5, 2.5, 3.5], 2.0) == 2
