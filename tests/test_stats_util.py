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
from stats_util import median

def test_median_odd_number_of_elements():
    assert median([3, 1, 2]) == 2

def test_median_even_number_of_elements():
    assert median([4, 1, 3, 2]) == 2.5

def test_median_single_element():
    assert median([42]) == 42

def test_median_empty_raises_value_error():
    with pytest.raises(ValueError):
        median([])

def test_median_original_input_unchanged():
    original = [3, 1, 2]
    copy = list(original)
    median(original)
    assert original == copy
