import math


def midpoint(f, a, b, n):

    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("n must be a positive integer")

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Interval endpoints must be finite")

    if a == b:
        return 0.0

    h = (b - a) / n

    if not math.isfinite(h) or h == 0:
        raise ValueError("Invalid step size")

    def midpoint_values():
        for i in range(n):
            x = a + (i + 0.5) * h
            value = f(x)

            if not math.isfinite(value):
                raise ValueError("Function values must be finite")

            yield value

    try:
        total = math.fsum(midpoint_values())
    except OverflowError:
        raise ValueError("Numerical overflow during integration")

    result = h * total

    if not math.isfinite(result):
        raise ValueError("Integration produced a non-finite result")

    return result