"""Independent PA-01 regression fixture."""

def clamp(value, minimum, maximum):
    if minimum > maximum:
        raise ValueError("minimum exceeds maximum")
    return min(max(value, minimum), maximum)
