import pytest
from stats_util import mean


def test_mean_normal():
    assert mean([1, 2, 3, 4, 5]) == 3.0


def test_mean_single():
    assert mean([42]) == 42.0


def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])


import pytest
from stats_util import value_range


def test_value_range_basic():
    assert value_range([1, 5, 9]) == 8


def test_value_range_negatives():
    assert value_range([-5, -1, 3]) == 8


def test_value_range_single_value():
    assert value_range([42]) == 0


def test_value_range_empty():
    with pytest.raises(ValueError):
        value_range([])
