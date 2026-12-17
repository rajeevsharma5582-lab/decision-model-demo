import pytest
from stats_util import z_score,  percentage_change,  rank_options,  classify_score,  moving_average,  weighted_mean,  normalize_scores,  count_above,  value_range,  mean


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


import pytest
from stats_util import proportion_above

def test_proportion_above_basic():
    assert proportion_above([1, 2, 3, 4, 5], 2) == 0.6

def test_proportion_above_none():
    assert proportion_above([1, 2, 3], 5) == 0.0

def test_proportion_above_all():
    assert proportion_above([2, 3, 4], 1) == 1.0

def test_proportion_above_empty():
    with pytest.raises(ValueError):
        proportion_above([], 1)


def test_count_above_with_floats():
    assert count_above([1.5, 2.5, 3.5], 2.0) == 2


import pytest
from stats_util import normalize_scores

def test_normalize_scores_standard():
    assert normalize_scores([1, 2, 3, 4, 5]) == [0.0, 0.25, 0.5, 0.75, 1.0]

def test_normalize_scores_constant():
    assert normalize_scores([5, 5, 5]) == [0.0, 0.0, 0.0]

def test_normalize_scores_empty():
    with pytest.raises(ValueError):
        normalize_scores([])

def test_normalize_scores_single():
    assert normalize_scores([42]) == [0.0]


def test_count_above_with_floats():
    assert count_above([1.5, 2.5, 3.5], 2.0) == 2


import pytest
from stats_util import weighted_mean

def test_weighted_mean_valid():
    assert weighted_mean([1, 2, 3], [1, 2, 1]) == pytest.approx(2.0)
    assert weighted_mean([10, 20], [0.5, 1.5]) == pytest.approx(17.5)

def test_weighted_mean_unequal_lengths():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [1])

def test_weighted_mean_empty():
    with pytest.raises(ValueError):
        weighted_mean([], [])
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [])

def test_weighted_mean_negative_weights():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [1, -1])

def test_weighted_mean_zero_total_weight():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [0, 0])


import pytest
from stats_util import population_stddev

def test_population_stddev_empty():
    with pytest.raises(ValueError):
        population_stddev([])

def test_population_stddev_single():
    assert population_stddev([5]) == 0.0

def test_population_stddev_constant():
    assert population_stddev([3, 3, 3, 3]) == 0.0

def test_population_stddev_basic():
    # Population stddev of [2, 4, 4, 4, 5, 5, 7, 9]
    # Mean = 5, Squared diffs = [9, 1, 1, 1, 0, 0, 4, 16], Sum = 32
    # Variance = 32 / 8 = 4, StdDev = 2.0
    values = [2, 4, 4, 4, 5, 5, 7, 9]
    assert population_stddev(values) == 2.0


def test_weighted_mean_zero_total_weight():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [0, 0])


import pytest
from stats_util import moving_average

def test_moving_average_window_one():
    assert moving_average([1, 2, 3], 1) == [1.0, 2.0, 3.0]

def test_moving_average_standard():
    assert moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]

def test_moving_average_invalid_windows():
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], 0)
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], -1)
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], 4)


def test_weighted_mean_zero_total_weight():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [0, 0])


import pytest
from stats_util import classify_score

def test_classify_score_low():
    assert classify_score(5, 10, 20) == 'low'
    assert classify_score(9.9, 10, 20) == 'low'

def test_classify_score_medium():
    assert classify_score(10, 10, 20) == 'medium'
    assert classify_score(15, 10, 20) == 'medium'
    assert classify_score(19.9, 10, 20) == 'medium'

def test_classify_score_high():
    assert classify_score(20, 10, 20) == 'high'
    assert classify_score(25, 10, 20) == 'high'

def test_classify_score_invalid_thresholds():
    with pytest.raises(ValueError):
        classify_score(15, 20, 10)
    with pytest.raises(ValueError):
        classify_score(15, 15, 15)


def test_weighted_mean_zero_total_weight():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [0, 0])


import pytest
from stats_util import rank_options

def test_rank_options_basic():
    scores = {"apple": 10, "banana": 25, "cherry": 15}
    assert rank_options(scores) == ["banana", "cherry", "apple"]

def test_rank_options_ties():
    # Insertion order should be preserved for equal scores
    scores = {"apple": 10, "banana": 20, "cherry": 20, "date": 5}
    assert rank_options(scores) == ["banana", "cherry", "apple", "date"]

def test_rank_options_empty():
    scores = {}
    assert rank_options(scores) == []

def test_rank_options_input_unchanged():
    scores = {"a": 1, "b": 2}
    scores_copy = scores.copy()
    rank_options(scores)
    assert scores == scores_copy


import pytest
from stats_util import clamp


def test_clamp_within_range():
    assert clamp(5, 0, 10) == 5


def test_clamp_below_low():
    assert clamp(-5, 0, 10) == 0


def test_clamp_above_high():
    assert clamp(15, 0, 10) == 10


def test_clamp_equal_bounds():
    assert clamp(5, 5, 5) == 5


def test_clamp_invalid_bounds():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)


def test_rank_options_input_unchanged():
    scores = {"a": 1, "b": 2}
    scores_copy = scores.copy()
    rank_options(scores)
    assert scores == scores_copy


import pytest
from stats_util import percentage_change

def test_percentage_change_increase():
    assert percentage_change(100, 150) == 50.0

def test_percentage_change_decrease():
    assert percentage_change(200, 100) == -50.0

def test_percentage_change_zero_old_raises_value_error():
    with pytest.raises(ValueError):
        percentage_change(0, 100)


def test_rank_options_input_unchanged():
    scores = {"a": 1, "b": 2}
    scores_copy = scores.copy()
    rank_options(scores)
    assert scores == scores_copy


import pytest
from stats_util import z_score

def test_z_score_basic():
    values = [2, 4, 4, 4, 5, 5, 7, 9]
    # mean = 5, population std dev = 2
    assert z_score(7, values) == 1.0
    assert z_score(3, values) == -1.0
    assert z_score(5, values) == 0.0

def test_z_score_empty_values():
    with pytest.raises(ValueError):
        z_score(5, [])

def test_z_score_constant_values():
    with pytest.raises(ValueError):
        z_score(5, [5, 5, 5, 5])
