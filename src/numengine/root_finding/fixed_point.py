import math

def fixed_point(g, x0, tolerance=1e-6, max_iterations=100):

    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be positive")

    if not math.isfinite(x0):
        raise ValueError("Initial guess must be finite")

    if (not isinstance(max_iterations, int)
        or isinstance(max_iterations, bool)
        or max_iterations <= 0
        ):
        raise ValueError("Max_iterations must be a positive integer")
    x = x0
    x_previous = None

    for iteration in range(1, max_iterations + 1):

        x1 = g(x)

        if not math.isfinite(x1):
            raise ValueError("Iterations produce a non finite value")
        
        if abs(x1 - x) < tolerance:
            return x1, iteration

        if x_previous is not None and abs(x1 - x_previous) < tolerance:
            raise RuntimeError("Oscillation detected")

        x_previous = x
        x = x1

    raise RuntimeError("Fixed-point iteration did not converge")
