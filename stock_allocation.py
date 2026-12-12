"""Whole-unit, first-come stock reservations."""


def allocate(stock, requests):
    """Return (accepted zero-based request indices, remaining stock).

    Process requests in order; reject a request that cannot be filled in full
    and continue with later requests. Never mutate the input list. Stock must
    be a nonnegative integer and requests a list of positive integers;
    otherwise raise ValueError. Booleans are not integers for this API.
    """
    if type(stock) is not int or stock < 0:
        raise ValueError("invalid stock")
    if type(requests) is not list or any(type(q) is not int or q <= 0 for q in requests):
        raise ValueError("invalid requests")
    accepted = []
    remaining = stock
    for index, quantity in enumerate(requests):
        if quantity > remaining:
            continue
        accepted.append(index)
        remaining -= quantity
    return accepted, remaining
