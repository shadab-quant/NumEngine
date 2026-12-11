
import matplotlib.pyplot as plt

from numengine import (
    forward_difference,
    backward_difference,
    central_difference,
)

def main():

    def f(x):
        return x**3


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

        forward_errors.append(abs(exact - forward))
        backward_errors.append(abs(exact - backward))
        central_errors.append(abs(exact - central))

        print(
            f"{h:<12.1e}"
            f"{forward_errors[-1]:<18.6e}"
            f"{backward_errors[-1]:<18.6e}"
            f"{central_errors[-1]:.6e}"
        )

    plt.figure(figsize=(9, 5))

    plt.loglog(h_values, forward_errors, marker="o", label="Forward")
    plt.loglog(h_values, backward_errors, marker="o", label="Backward")
    plt.loglog(h_values, central_errors, marker="o", label="Central")

    plt.xlabel("Step size (h)")
    plt.ylabel("Absolute error")
    plt.title("Numerical differentiation: errors vs step size")
    plt.legend()
    plt.grid(True)

    plt.savefig("differentiation_errors.png", dpi=300)
    plt.show()

if __name__ == "__main__":
    main()