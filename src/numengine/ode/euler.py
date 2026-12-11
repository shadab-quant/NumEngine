from ._common import _validate_inputs, _evaluate, _validate_state


def euler(f, y0, t0, t_end, h):
    _validate_inputs(y0, t0, t_end, h)

    t = t0
    y = y0

    times = [t]
    values = [y]

    while t < t_end:
        step = min(h, t_end - t)

        k1 = _evaluate(f, t, y)
        y = y + step * k1

        _validate_state(y)

        t_new = t + step

        if t_new <= t:
            raise RuntimeError("Time step is too small to advance time")

        t = t_new
        times.append(t)
        values.append(y)

    return times, values