"""Independent PA-01 regression fixture."""

def sum_squares(values):
    """Return the sum of squared integers, consuming the iterable in a single pass.

    Return zero for an empty iterable.
    """
    total = 0
    for value in values:
        total += value * value
    return total
