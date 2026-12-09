def heun(f, y0, t0, t_end, h):

    if h <= 0:
        raise ValueError("step size must be greater that zero")

    if t_end <= t0:
        raise ValueError("End time must be greater than initial time")

    t = t0
    y = y0

    times = [t]
    values = [y]

    while t < t_end - 1e-10:

        step = min(h, t_end - t)

        k1 = f(t, y)

        y_pred = y + h * k1

        k2 = f(t + step, y_pred)

        y = y + (h / 2) * (k1 + k2)

        t = t + h

        times.append(t)
        values.append(y)


    return times, values

def f(t, y):
    return -2 * y


times, values = heun(f, 1, 0, 1, 0.1)

for t, y in zip(times, values):
    print(f"t = {t:.1f}, y = {y:.6f}")

print("\nFinal value:", values[-1])
