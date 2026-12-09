def f(x):
    return x**2 - 10

def g(x):
    return x**3 - 8

def bisection(f, a, b, tolerance = 1e-6):
    if f(a) == 0:
       return a, 0

    if f(b) == 0:
       return b, 0

    if f(a) * f(b) > 0:
        raise ValueError("Invalid Interval")

    iterations = 0

    while (b - a) > tolerance:
        midpoint = (a + b) / 2
        iterations += 1

        if f(midpoint) == 0: 
            return midpoint, iterations
        
        if f(a) * f(midpoint) < 0:
            b = midpoint
        else: 
            a = midpoint

    return (a + b) / 2, iterations

root, iterations = bisection(f, 2, 4)

print("Approximate root:", root)
print("Iterations:", iterations)
print("Function value:", f(root))

root2, iterations2 = bisection(g, 2, 4)
print("Approximate root:", root2)
print("Iterations:", iterations2)
print("Function value:", g(root2))

root1, iterations1 = bisection(f, 2, 4, tolerance=1e-3)
root2, iterations2 = bisection(f, 2, 4, tolerance=1e-6)
root3, iterations3 = bisection(f, 2, 4, tolerance=1e-10)

print("Tolerance 1e-3:", root1, iterations1)
print("Tolerance 1e-6:", root2, iterations2)
print("Tolerance 1e-10:", root3, iterations3)