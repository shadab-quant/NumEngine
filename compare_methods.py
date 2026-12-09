
from euler import euler
from heun import heun


def f(t, y):
    return -2 * y


step_sizes = [0.1, 0.05, 0.025, 0.01]
exact = 0.1353352832

previous_euler_error = None
previous_heun_error = None

print("Step Size | Euler Error | Euler Reduction | Heun Error | Heun Reduction")

for h in step_sizes:
    _, euler_values = euler(f, 1, 0, 1, h)
    _, heun_values = heun(f, 1, 0, 1, h)

    euler_error = abs(euler_values[-1] - exact)
    heun_error = abs(heun_values[-1] - exact)

    if previous_euler_error is None:
        euler_reduction = "-"
        heun_reduction = "-"
    else:
        euler_reduction = previous_euler_error / euler_error
        heun_reduction = previous_heun_error / heun_error

    print(
        f"{h:<10} | {euler_error:.8f} | "
        f"{str(euler_reduction):<15} | {heun_error:.8f} | "
        f"{heun_reduction}"
    )

    previous_euler_error = euler_error
    previous_heun_error = heun_error
