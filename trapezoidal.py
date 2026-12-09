def trapezoidal(f, a, b, n):

    h = (b - a) / n
    total = f(a) + f(b)

    for i in range(1, n):

        x = a + i * h
        total += 2 * f(x)

    return (h / 2) * total

def f(x):
    return x**2

errors = []
exact = 8 / 3

for n in [2, 4, 8, 16, 32, 64, 128]:

    result = trapezoidal(f, 0, 2, n)
    error = abs(exact - result)
    errors.append(error)
    print(f"n = {n:<5} Approximation = {result:.10f} Error = {error:.10e}")