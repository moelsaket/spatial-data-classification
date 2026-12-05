"""Describe data, compare methods and suggest a starting point."""
import bisect
import statistics

from .methods import METHODS, _prepare


def describe(values):
    data = _prepare(values, 1)
    n = len(data)
    mean = statistics.fmean(data)
    sd = statistics.pstdev(data)
    skew = sum((v - mean) ** 3 for v in data) / n / sd ** 3 if sd else 0.0
    gaps = [b - a for a, b in zip(data, data[1:])]
    span = data[-1] - data[0]
    return {
        "count": n,
        "unique": len(set(data)),
        "min": data[0],
        "max": data[-1],
        "mean": mean,
        "median": statistics.median(data),
        "std_dev": sd,
        "skewness": skew,
        "largest_gap_share": max(gaps) / span if span else 0.0,
        "most_common_share": max(data.count(v) for v in set(data)) / n,
    }


def class_counts(values, breaks):
    counts = [0] * len(breaks)
    for v in values:
        counts[min(bisect.bisect_left(breaks, v), len(breaks) - 1)] += 1
    return counts


def gvf(values, breaks):
    """Goodness of Variance Fit: 1 means no variation left inside classes."""
    data = _prepare(values, 1)
    mean = statistics.fmean(data)
    total = sum((v - mean) ** 2 for v in data)
    if total == 0:
        return 1.0
    groups = [[] for _ in breaks]
    for v in data:
        groups[min(bisect.bisect_left(breaks, v), len(breaks) - 1)].append(v)
    within = 0.0
    for group in groups:
        if group:
            m = statistics.fmean(group)
            within += sum((v - m) ** 2 for v in group)
    return 1 - within / total


def compare(values, k=5):
    results = {}
    for name, method in METHODS.items():
        try:
            breaks = method(values, k)
        except ValueError as error:
            results[name] = {"error": str(error)}
            continue
        results[name] = {
            "breaks": breaks,
            "counts": class_counts(values, breaks),
            "gvf": gvf(values, breaks),
        }
    return results


def recommend(values):
    """Rule-of-thumb suggestion. Returns (method, reason)."""
    d = describe(values)
    if d["unique"] <= 7:
        return "unique_values", "Very few distinct values: map each one directly."
    if d["most_common_share"] >= 0.5:
        return "manual", "One value dominates: give it its own class, then classify the rest."
    if d["largest_gap_share"] >= 0.25:
        return "natural_breaks", "A large gap suggests natural groups."
    if abs(d["skewness"]) >= 1:
        if d["skewness"] > 0 and d["min"] > 0:
            return "geometric_progression", "Strong right skew with positive values."
        return "quantile", "Strong skew: equal counts keep the map readable."
    if abs(d["skewness"]) < 0.5:
        return "equal_interval", "Roughly symmetric: equal widths are easy to read."
    return "natural_breaks", "Moderate skew: let the data define the groups."
