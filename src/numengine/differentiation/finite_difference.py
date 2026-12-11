import math


def _validate_inputs(x, h):
    if not math.isfinite(x):
        raise ValueError("Evaluation point must be finite")

    if not math.isfinite(h) or h == 0:
        raise ValueError("Step size must be finite and nonzero")


def _evaluate(f, x):
    if not math.isfinite(x):
        raise ValueError("Evaluation point must be finite")

    value = f(x)

    if not math.isfinite(value):
        raise ValueError("Function value must be finite")

    return value


def _validate_result(result):
    if not math.isfinite(result):
        raise ValueError("Derivative result must be finite")

    return result


def forward_difference(f, x, h):
    _validate_inputs(x, h)
    result = (_evaluate(f, x + h) - _evaluate(f, x)) / h
    return _validate_result(result)


def backward_difference(f, x, h):
    _validate_inputs(x, h)
    result = (_evaluate(f, x) - _evaluate(f, x - h)) / h
    return _validate_result(result)


def central_difference(f, x, h):
    _validate_inputs(x, h)

    denominator = 2 * h

    if not math.isfinite(denominator) or denominator == 0:
        raise ValueError("Invalid denominator")

    result = (_evaluate(f, x + h) - _evaluate(f, x - h)) / denominator
    return _validate_result(result)