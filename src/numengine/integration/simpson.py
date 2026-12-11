import math


def simpson(f, a, b, n):

    if not isinstance(n, int) or isinstance(n, bool) or n <= 0 or n % 2 != 0:
        raise ValueError("n must be a positive even integer")

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Interval endpoints must be finite")

    if a == b:
        return 0.0

    h = (b - a) / n

    if not math.isfinite(h) or h == 0:
        raise ValueError("Invalid step size")

    def weighted_values():
        fa = f(a)
        fb = f(b)

        if not math.isfinite(fa) or not math.isfinite(fb):
            raise ValueError("Function values must be finite")

        yield fa
        yield fb

        for i in range(1, n):
            x = a + i * h
            value = f(x)

            if not math.isfinite(value):
                raise ValueError("Function values must be finite")

            yield 4 * value if i % 2 != 0 else 2 * value

    try:
        total = math.fsum(weighted_values())
        result = (h / 3) * total
    except OverflowError:
        raise ValueError("Numerical overflow during integration")

    if not math.isfinite(result):
        raise ValueError("Integration produced a non-finite result")

    return result