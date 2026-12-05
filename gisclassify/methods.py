"""Classification methods.

Every method returns the upper bound of each class, in ascending order.
A value belongs to the first class whose upper bound is >= the value.
The number of classes can be lower than requested when data has many ties.
"""
import math
import statistics


def _prepare(values, k):
    data = sorted(float(v) for v in values)
    if not data:
        raise ValueError("values is empty")
    if not all(math.isfinite(v) for v in data):
        raise ValueError("values must be finite numbers")
    if k < 1:
        raise ValueError("k must be at least 1")
    return data


def _unique(breaks):
    return sorted(set(breaks))


def equal_interval(values, k):
    data = _prepare(values, k)
    low, high = data[0], data[-1]
    width = (high - low) / k
    return _unique([low + width * i for i in range(1, k)] + [high])


def quantile(values, k):
    """Nearest-rank quantiles: each class gets about the same count."""
    data = _prepare(values, k)
    n = len(data)
    return _unique(data[(i * n + k - 1) // k - 1] for i in range(1, k + 1))


def geometric_progression(values, k):
    """Textbook geometric progression: bounds are min * q**i.

    Requires strictly positive values. This is not a copy of any
    vendor's "geometric interval" algorithm, so results may differ.
    """
    data = _prepare(values, k)
    low, high = data[0], data[-1]
    if low <= 0:
        raise ValueError("geometric progression needs values > 0")
    q = (high / low) ** (1 / k)
    return _unique([low * q ** i for i in range(1, k)] + [high])


def natural_breaks(values, k):
    """Fisher-Jenks optimal breaks (minimum within-class squared deviation).

    Exact dynamic programming, O(k * n^2): suited to a few thousand values.
    """
    data = _prepare(values, k)
    n = len(data)
    k = min(k, len(set(data)))
    mean = sum(data) / n
    s1, s2 = [0.0], [0.0]
    for v in data:
        s1.append(s1[-1] + (v - mean))
        s2.append(s2[-1] + (v - mean) ** 2)

    def ssd(i, j):  # squared deviation of data[i:j]
        total = s1[j] - s1[i]
        return s2[j] - s2[i] - total * total / (j - i)

    cost = [0.0] + [ssd(0, j) for j in range(1, n + 1)]
    starts = []
    for c in range(2, k + 1):
        new_cost = [math.inf] * (n + 1)
        start = [0] * (n + 1)
        for j in range(c, n + 1):
            for i in range(c - 1, j):
                total = cost[i] + ssd(i, j)
                if total < new_cost[j]:
                    new_cost[j], start[j] = total, i
        cost = new_cost
        starts.append(start)
    breaks, j = [data[-1]], n
    for start in reversed(starts):
        j = start[j]
        breaks.append(data[j - 1])
    return _unique(breaks)


def standard_deviation(values, interval=1.0):
    """Breaks at mean +/- multiples of `interval` standard deviations.

    The class count is a result, not an input.
    """
    data = _prepare(values, 1)
    if interval <= 0:
        raise ValueError("interval must be positive")
    mean = statistics.fmean(data)
    step = statistics.pstdev(data) * interval
    low, high = data[0], data[-1]
    if step == 0:
        return [high]
    first = math.ceil((low - mean) / step)
    last = math.floor((high - mean) / step)
    inner = [mean + i * step for i in range(first, last + 1)]
    return _unique([b for b in inner if low < b < high] + [high])


METHODS = {
    "equal_interval": equal_interval,
    "quantile": quantile,
    "natural_breaks": natural_breaks,
    "geometric_progression": geometric_progression,
}
