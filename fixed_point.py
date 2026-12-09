def fixed_point(g, x0, tolerance=1e-6, max_iterations=100):

    x = x0
    x_previous = None

    for iterations in range(1, max_iterations + 1):
        x1 = g(x)

        if abs(x1 - x) < tolerance:
            return x1, iterations

        if x_previous is not None and abs(x1 - x_previous) < tolerance:
           raise RuntimeError("Oscillation detected")

        x_previous = x
        x = x1

    raise RuntimeError("Fixed Point did not converge")

def g(x):
   # return 0.5 * (x + 10/x)
    return 10/x

root, iterations = fixed_point(g, 3)
print("Root:", root)
print("Iterations:", iterations)
print("Residual:", root**2 - 10)
