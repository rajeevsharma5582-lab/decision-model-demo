# stats_util.py


def mean(values):
    if not values:
        raise ValueError("List is empty")
    return float(sum(values)) / len(values)


def count_above(values, threshold):
    """Counts values strictly greater than threshold.

    Equal values are not counted. Empty returns 0.
    """
    return sum(1 for v in values if v > threshold)
