import numpy as np
import matplotlib.pyplot as plt


def forward_difference(f, x, h):
    return (f(x + h) - f(x)) / (h)

def backward_difference(f, x, h):
    return (f(x) - f(x - h)) / h

def central_difference(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def f(x):
    return x ** 3

def df(x):
    return 3 * x**2

x = 2
exact = df(x)

h_values = [10**(-k) for k in range(1, 17)]
forward_errors = []
backward_errors = []
central_errors = []

print(f"Exact derivative: {exact}\n")

print(f"{'h':<12}{'Forward Error':<18}{'Backward Error':<18}{'Central Error'}")

for h in h_values:

    forward = forward_difference(f, x, h)
    backward = backward_difference(f, x, h)
    central = central_difference(f, x, h)

    error_f = abs(exact - forward)
    error_b = abs(exact - backward)
    error_c = abs(exact - central)

    forward_errors.append(error_f)
    backward_errors.append(error_b)
    central_errors.append(error_c)

    print(f"{h:<12.1e}{error_f:<18.6e}{error_b:<18.6e}{error_c:.6e}")

plt.figure(figsize=(9, 5))

plt.loglog(h_values, forward_errors, marker="o", label="Forward")
plt.loglog(h_values, backward_errors, marker="o", label="backward")
plt.loglog(h_values, central_errors, marker="o", label="central")

plt.xlabel("Step size(h)")
plt.ylabel("Absolute Errors")
plt.title("Numerical differentiation: errors vs step size")
plt.legend()
plt.grid(True)
plt.savefig("differentiation_errors.png")
plt.show()