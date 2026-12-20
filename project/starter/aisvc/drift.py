"""Simple drift checks: has the input data changed compared with a reference period?"""
import math  # logarithm


def psi(reference: list[float], current: list[float], bins: int = 5) -> float:
    """Population Stability Index. Rule of thumb: < 0.1 stable, 0.1 to below 0.25 some drift, >= 0.25 big drift."""
    # TODO (student): build `bins` equal-width bins between min(reference) and max(reference); count the share of each list in each bin (values outside the range go into the first or last bin); replace any share of 0 by 0.0001; return the sum over bins of (cur - ref) * ln(cur / ref), rounded to 4 decimals
    raise NotImplementedError("TODO: complete this block (see the hint above)")


def drift_label(value: float) -> str:
    """Turn a PSI value into a word an on-call engineer understands."""
    if value < 0.1:  # small change
        return "stable"
    if value < 0.25:
        return "moderate drift"
    return "major drift"
