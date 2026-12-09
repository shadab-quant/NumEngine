def secant(f, x0, x1, tolerance=1e-6, max_iterations=100):
    iterations = 0

    while iterations < max_iterations:
        f0 = f(x0)
        f1 = f(x1)

        denominator = f1 - f0

        if denominator == 0:
            raise ValueError("Denominator is zero")

        x2 = x1 - f1 * (x1 - x0) / denominator

        iterations += 1

        if abs(x2 - x1) < tolerance:
            return x2, iterations


        x0 = x1
        x1 = x2

    raise RuntimeError("the secant method did not converge")


def f(x):
    return x**2 - 10

root, iterations = secant(f, 3, 4)
print("Root:", root)
print("Iterations:", iterations)
print("Residual:", f(root))

def g(x):
    return x**3 - 2*x - 5

root, iterations = secant(g, 2, 3)
print("Root:", root)
print("Iterations:", iterations)
print("Residual:", g(root))