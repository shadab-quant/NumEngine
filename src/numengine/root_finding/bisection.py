import math

def bisection(f, a, b, tolerance=1e-6, max_iterations=100):

    if not isinstance(max_iterations, int) or isinstance(max_iterations, bool) or max_iterations <= 0:
        raise ValueError("max_iterations must be positive")

    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be positive")

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Interval endpoints must be finite")
    
    if a >= b:
        raise ValueError("Invalid interval: a must be less than b")

    fa = f(a)
    fb = f(b)

    if not math.isfinite(fa) or not math.isfinite(fb):
        raise ValueError("Function values must be finite")
    if fa == 0:
        return a, 0

    if fb == 0:
        return b, 0

    if (fa > 0) == (fb > 0):
        raise ValueError("Invalid interval: no sign change")

    iterations = 0

    while iterations < max_iterations:

        midpoint = a + (b - a) / 2
        fm = f(midpoint)

        iterations += 1

        if fm == 0 or (b - a) / 2 <= tolerance:
            return midpoint, iterations

        if (fa > 0) != (fm > 0):
            b = midpoint
            fb = fm
        else:
            a = midpoint
            fa = fm

    raise RuntimeError("Bisection method did not converge")
