"""Simple drift checks: has the input data changed compared with a reference period?"""
import math  # logarithm


def psi(reference: list[float], current: list[float], bins: int = 5) -> float:
    """Population Stability Index. Rule of thumb: < 0.1 stable, 0.1 to below 0.25 some drift, >= 0.25 big drift."""
    low, high = min(reference), max(reference)  # the reference range
    width = (high - low) / bins or 1.0  # width of one bin (avoid zero)

    def shares(values):  # share of values per bin
        counts = [0] * bins  # one counter per bin
        for v in values:  # place every value
            i = int((v - low) / width)  # find the bin number
            i = max(i, 0)  # keep values below the range in the first bin
            i = min(i, bins - 1)  # keep values above the range in the last bin
            counts[i] += 1  # count it
        return [max(c / len(values), 0.0001) for c in counts]  # shares, never exactly zero

    ref, cur = shares(reference), shares(current)  # both distributions
    score = 0.0
    for r, c in zip(ref, cur):
        score += (c - r) * math.log(c / r)
    return round(score, 4)


def drift_label(value: float) -> str:
    """Turn a PSI value into a word an on-call engineer understands."""
    if value < 0.1:  # small change
        return "stable"
    if value < 0.25:
        return "moderate drift"
    return "major drift"
