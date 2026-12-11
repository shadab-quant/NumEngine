import math
def trapezoidal(f, a, b, n):

    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("n must be positive integer")

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Interval endpoints must be finite")

    if a == b:
        return 0.0
    
    h = (b - a) / n

    if not math.isfinite(h) or h == 0:
        raise ValueError("Invalid step size")

    fa = f(a)
    fb = f(b)

    if not math.isfinite(fa) or not math.isfinite(fb):
        raise ValueError("Function values must be finite")
    
    def weighted_terms():
        yield fa / 2

        for i in range(1, n):
            x = a + i * h
            value = f(x)

            if not math.isfinite(value):
                raise ValueError("Function values must be finite")

            yield value

        yield fb / 2

    try:
        result = h * math.fsum(weighted_terms())
    except OverflowError:
        raise ValueError("Numerical overflow during integration")

    if not math.isfinite(result):
        raise ValueError("Integration produced a non-finite result")

    return result