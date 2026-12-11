import math


def secant(f, x0, x1, tolerance=1e-6, max_iterations=100):

    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be positive")

    if not math.isfinite(x0) or not math.isfinite(x1):
        raise ValueError("Initial guesses must be finite")

    if not isinstance(max_iterations, int) or isinstance(max_iterations, bool) or max_iterations <= 0:
         raise ValueError("max_iterations must be a positive integer")
    
    for iteration in range(1, max_iterations + 1):

        f0 = f(x0)
        f1 = f(x1)

        denominator = f1 - f0

        if denominator == 0:
            raise ValueError("Denominator is zero")

        if not math.isfinite(denominator):
             raise ValueError("Denominator must be finite")
        
        x2 = x1 - f1 * (x1 - x0) / denominator

        if not math.isfinite(x2):
             raise ValueError("Iteration produce a non-finite value")
        
        if abs(x2 - x1) < tolerance:
            return x2, iteration

        x0, x1 = x1, x2

    raise RuntimeError("Secant method did not converge")
