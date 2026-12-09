def f(x):
    return x**2 - 10

def df(x):
    return 2 * x

def g(x):
    return x**3 - 2*x - 5

def dg(x):
    return 3*x**2 - 2

def newton_raphson(f, df, x0, tolerance=1e-10, max_iterations=100):
    x = x0
    iterations = 0
    while iterations < max_iterations:

        if df(x) == 0:
            return ValueError("Derivative is zero")
        
        x_new = x - f(x) / df(x)
        iterations += 1

        if abs(x_new - x) < tolerance:
            return x_new, iterations

        x = x_new

    raise RuntimeError("Newton_raphson did not converge")

root, iterations = newton_raphson(f, df, 3)

print("Root:", root)
print("Iterations:", iterations)
print("Residual:", f(root))


root, iterations = newton_raphson(g, dg, 2)

print("Root:", root)
print("Iterations:", iterations)
print("Residual:", g(root))