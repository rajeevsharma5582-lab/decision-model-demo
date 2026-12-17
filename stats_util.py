# stats_util.py


def mean(values):
    if not values:
        raise ValueError("List is empty")
    return float(sum(values)) / len(values)


def value_range(values):
    if not values:
        raise ValueError("Values list cannot be empty")
    return max(values) - min(values)
