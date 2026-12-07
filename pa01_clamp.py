"""Independent PA-01 regression fixture."""

def clamp(value, minimum, maximum):
    """Restrict value to the inclusive interval from minimum to maximum.

    Args:
        value: The value to compare against the bounds.
        minimum: The inclusive lower bound.
        maximum: The inclusive upper bound, which must not be less than
            minimum. Equal bounds are permitted.

    Returns:
        minimum if value is less than minimum, maximum if value is greater
        than maximum, or value itself otherwise, including when value is
        equal to either bound.

    Raises:
        ValueError: If minimum is greater than maximum. This condition is
            checked before comparing value against either bound.
    """
    if minimum > maximum:
        raise ValueError("minimum exceeds maximum")
    if value < minimum:
        return minimum
    if value > maximum:
        return maximum
    return value
