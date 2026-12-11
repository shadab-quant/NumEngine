import math


def _validate_inputs(y0, t0, t_end, h):
    if not all(math.isfinite(v) for v in (y0, t0, t_end, h)):
        raise ValueError("Inputs must be finite")

    if h <= 0:
        raise ValueError("Step size must be positive")

    if t_end <= t0:
        raise ValueError("End time must be greater than initial time")


def _evaluate(f, t, y):
    slope = f(t, y)

    if not math.isfinite(slope):
        raise ValueError("ODE function must return a finite value")

    return slope


def _validate_state(y):
    if not math.isfinite(y):
        raise ValueError("Solution became non-finite")