def midpoint(f, a, b, n):

    if n <= 0:
        raise ValueError("n must be positive")
    h = (b - a) / n

    total = 0

    for i in range(n):
        x = a + (i + 0.5) * h
        total += f(x)

    return h * total

def f(x):
    return x**2


exact = 8 / 3

for n in [2, 4, 8, 16, 32, 64]:

    result = midpoint(f, 0, 2, n)

    error = abs(exact - result)

    print(
        f"n = {n:<5} "
        f"Approximation = {result:.10f} "
        f"Error = {error:.10e}"
    )