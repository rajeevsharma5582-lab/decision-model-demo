# stats_util.py


def mean(values):
    if not values:
        raise ValueError("List is empty")
    return float(sum(values)) / len(values)
