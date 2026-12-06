"""Independent PA-01 regression fixture."""

def sum_squares(values):
    total = 0
    for value in values:
        total += value * value
    return total
