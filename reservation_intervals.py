"""Half-open time windows for a small resource booking system."""


def overlaps(start_a, end_a, start_b, end_b):
    """Return whether two positive-duration integer windows [start, end) overlap.

    Raise ValueError for non-integer endpoints or invalid intervals.
    Adjacent bookings may use the same resource.
    """
    if any(type(value) is not int for value in (start_a, end_a, start_b, end_b)):
        raise ValueError("endpoints must be integers")
    if start_a >= end_a or start_b >= end_b:
        raise ValueError("interval must have positive duration")
    return start_a <= end_b and start_b <= end_a
