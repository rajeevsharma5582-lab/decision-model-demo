# stats_util.py


def mean(values):
    if not values:
        raise ValueError("List is empty")
    return float(sum(values)) / len(values)


def median(values):
    if not values:
        raise ValueError("Cannot calculate median of an empty list.")
    
    sorted_values = sorted(values)
    n = len(sorted_values)
    mid = n // 2
    
    if n % 2 == 1:
        return sorted_values[mid]
    else:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2.0


def value_range(values):
    if not values:
        raise ValueError("Values list cannot be empty")
    return max(values) - min(values)


def count_above(values, threshold):
    """Counts values strictly greater than threshold.

    Equal values are not counted. Empty returns 0.
    """
    return sum(1 for v in values if v > threshold)


def proportion_above(values, threshold):
    if not values:
        raise ValueError("Values list cannot be empty.")
    count = sum(1 for v in values if v > threshold)
    return count / len(values)


def normalize_scores(values):
    if not values:
        raise ValueError("Values list cannot be empty.")
    
    min_val = min(values)
    max_val = max(values)
    
    if min_val == max_val:
        return [0.0 for _ in values]
        
    return [(v - min_val) / (max_val - min_val) for v in values]


def weighted_mean(values, weights):
    if not values or not weights:
        raise ValueError("Values and weights cannot be empty.")
    if len(values) != len(weights):
        raise ValueError("Values and weights must have the same length.")
    if any(w < 0 for w in weights):
        raise ValueError("Weights cannot be negative.")
    
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("Total weight cannot be zero.")
        
    return sum(v * w for v, w in zip(values, weights)) / total_weight


def population_stddev(values):
    """Calculate the population standard deviation of a sequence of numbers."""
    if not values:
        raise ValueError("values cannot be empty")
    
    n = len(values)
    if n <= 1:
        return 0.0
        
    mu = mean(values)
    variance = sum((x - mu) ** 2 for x in values) / n
    return variance ** 0.5


def moving_average(values, window):
    if window <= 0 or window > len(values):
        raise ValueError("Invalid window size")
    
    float_values = [float(v) for v in values]
    if window == 1:
        return float_values
        
    result = []
    current_sum = sum(float_values[:window])
    result.append(current_sum / window)
    
    for i in range(window, len(float_values)):
        current_sum += float_values[i] - float_values[i - window]
        result.append(current_sum / window)
        
    return result


def classify_score(score, low_threshold, high_threshold):
    if low_threshold >= high_threshold:
        raise ValueError("low_threshold must be strictly less than high_threshold")
    
    if score < low_threshold:
        return 'low'
    elif score < high_threshold:
        return 'medium'
    else:
        return 'high'


def rank_options(scores: dict) -> list:
    """Sorts option names by descending score, ties preserve insertion order.

    Empty mapping returns [], input mapping remains unchanged.
    """
    if not scores:
        return []
    # sorted() is stable, preserving insertion order for ties
    return sorted(scores.keys(), key=scores.get, reverse=True)


def clamp(value, low, high):
    if low > high:
        raise ValueError("low cannot be greater than high")
    return max(low, min(value, high))


def percentage_change(old, new):
    if old == 0:
        raise ValueError("old cannot be zero")
    return float(((new - old) / old) * 100)


def z_score(value, values):
    if not values:
        raise ValueError("Values list cannot be empty.")
    
    m = mean(values)
    
    # Calculate population standard deviation
    variance = sum((x - m) ** 2 for x in values) / len(values)
    stddev = variance ** 0.5
    
    if stddev == 0:
        raise ValueError("Population standard deviation cannot be zero (constant values).")
        
    return (value - m) / stddev
