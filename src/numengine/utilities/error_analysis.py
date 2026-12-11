import math


def absolute_error(true_value, approximate_value):

    if not math.isfinite(true_value) or not math.isfinite(approximate_value):
        raise ValueError("Inputs must be finite")

    result = abs(true_value - approximate_value)

    if not math.isfinite(result):
        raise ValueError("Error calculation produced a non-finite result")

    return result


def relative_error(true_value, approximate_value):

    if not math.isfinite(true_value) or not math.isfinite(approximate_value):
        raise ValueError("Inputs must be finite")

    if true_value == 0:
        raise ValueError("Relative error is undefined when true value is zero")

    result = absolute_error(true_value, approximate_value) / abs(true_value)

    if not math.isfinite(result):
        raise ValueError("Relative error produced a non-finite result")

    return result