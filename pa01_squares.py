"""Independent PA-01 regression fixture."""

def sum_squares(values):
    """Accumulate squares in a single pass over the iterable, returning 0 if empty."""
    total = 0
    for value in values:
        total += value * value
    return total
