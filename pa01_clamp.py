"""Independent PA-01 regression fixture."""

def clamp(value, minimum, maximum):
    """Clamp value to the inclusive bounds, returning in-range values unchanged.

    Raise ValueError if minimum exceeds maximum.
    """
    if minimum > maximum:
        raise ValueError("minimum exceeds maximum")
    if value < minimum:
        return minimum
    if value > maximum:
        return maximum
    return value
