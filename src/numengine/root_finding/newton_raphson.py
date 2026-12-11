import math


def newton_raphson(f, df, x0, tolerance=1e-10, max_iterations=100):

    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be positive")

    if not math.isfinite(x0):
        raise ValueError("Initial guess must be finite")

    if (not isinstance(max_iterations, int)
            or isinstance(max_iterations, bool)
            or max_iterations <= 0):
        raise ValueError("max_iterations must be a positive integer")

    x = x0

    for iteration in range(1, max_iterations + 1):

        fx = f(x)
        derivative = df(x)

        if not math.isfinite(fx) or not math.isfinite(derivative):
            raise ValueError("Function and derivative values must be finite")

        if derivative == 0:
            raise ValueError("Derivative is zero")

        x_new = x - fx / derivative

        if not math.isfinite(x_new):
            raise ValueError("Iteration produced a non-finite value")

        if abs(x_new - x) < tolerance:
            return x_new, iteration

        x = x_new

    raise RuntimeError("Newton-Raphson did not converge")