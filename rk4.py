def rk4(f, y0, t0, t_end, h):

    if h <= 0:
        raise ValueError("step size must be positive")

    if t_end <= t0:
        raise ValueError("End time must be greater than initial time")

    t = t0
    y = y0

    times = [t]
    values = [y]

    while t < t_end - 1e-12:

        step = min(h, t_end - t)

        k1 = f(t, y)
        k2 = f(t + h / 2, y + step * k1 / 2)
        k3 = f(t + h / 2, y + step * k2 / 2)
        k4 = f(t + h, y + step * k3)

        y = y + (h / 6) * ( k1 + 2*k2 + 2*k3 + k4)
        t = t + step

        times.append(t)
        values.append(y)

    return times, values

import math

f = lambda t, y: -2*y

exact = math.exp(-2)

for h in [0.1, 0.05, 0.025, 0.0125]:

    times, values = rk4(f, 1, 0, 1, h)

    error = abs(values[-1] - exact)

    print(f"h = {h:<8} Error = {error:.10e}")