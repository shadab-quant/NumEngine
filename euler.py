def euler(f, y0, t0, t_end, h):
    if h <= 0: 
        raise ValueError("Step size must be positive")

    if t_end <= t0:
        raise ValueError("End time must be greater than initial time")

    t = t0
    y = y0

    times = [t]
    values = [y]

    while t < t_end:
        step = min(h, t_end - t)

        y = y + step * f(t, y)
        t = t + step

        times.append(t)
        values.append(y)

    return times, values


def f(t, y):
    return -2 * y


step_sizes = [0.1, 0.05, 0.01]
exact = 0.135335

for h in step_sizes:
    times, values = euler(f, 1, 0, 1, h)

    print(f"\nStep size: {h}")

    print(f"Final numerical value: {values[-1]:.6f}")

    error = abs(values[-1] - exact)

    print(f"Error: {error:.10f}")
    print("Iterations:", len(times) - 1)

