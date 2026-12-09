def simpson(f, a, b, n):

    if n <= 0 or n % 2 != 0:
        raise ValueError("n must be a positive even number")

    h = (b - a) / n
    total = f(a) + f(b)

    for i in range(1, n):

        x = a + i * h

        if i % 2 == 0:
            total += 2 * f(x)
        else:
            total += 4 * f(x)

    return (h / 3) * total

def f(x):
    return x**4


exact = 32 / 5

for n in [2, 4, 8, 16, 32, 64]:

    result = simpson(f, 0, 2, n)

    error = abs(exact - result)

    print(
        f"n = {n:<5} "
        f"Approximation = {result:.10f} "
        f"Error = {error:.10e}"
    )