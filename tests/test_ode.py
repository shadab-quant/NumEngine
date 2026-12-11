
import pytest
import math

from numengine.ode.euler import euler
from numengine.ode.heun import heun
from numengine.ode.rk4 import rk4


@pytest.mark.parametrize(
    "method,tolerance",
    [
        (euler, 0.04),
        (heun, 0.002),
        (rk4, 1e-6),
    ]
)
def test_ode_accuracy(method, tolerance):
    f = lambda t, y: -2*y

    times, values = method(f, 1, 0, 1, 0.01)

    exact = math.exp(-2)

    assert values[-1] == pytest.approx(exact, abs=tolerance)


@pytest.mark.parametrize("method", [euler, heun, rk4])
def test_ode_rejects_zero_step(method):
    f = lambda t, y: -2*y

    with pytest.raises(ValueError):
        method(f, 1, 0, 1, 0)


@pytest.mark.parametrize("method", [euler, heun, rk4])
def test_ode_rejects_invalid_interval(method):
    f = lambda t, y: -2*y

    with pytest.raises(ValueError):
        method(f, 1, 2, 1, 0.1)


@pytest.mark.parametrize("method", [euler, heun, rk4])
def test_ode_handles_partial_final_step(method):
    f = lambda t, y: -2*y

    times, values = method(f, 1, 0, 1, 0.3)

    assert times[-1] == pytest.approx(1)
    assert len(times) == len(values)


@pytest.mark.parametrize("method, expected_ratio", [(euler,2), (heun,4), (rk4, 16)])
@pytest.mark.parametrize("h", [0.05, 0.025, 0.0125])

def test_ode_convergence(method, expected_ratio, h):

    f = lambda t, y: -2*y
    exact = math.exp(-2)

    _ , coarse_values = method(f, 1, 0, 1, 2*h)
    _ , fine_values= method(f, 1, 0, 1, h)

    coarse = abs(coarse_values[-1] - exact)
    fine = abs(fine_values[-1] - exact)


    assert fine < coarse
    assert coarse / fine == pytest.approx(expected_ratio, rel=0.1)

    @pytest.mark.parametrize("method", [euler, heun, rk4])
    def test_ode_rejects_non_finite_inputs(method):
        with pytest.raises(ValueError):
            method(lambda t, y: -2*y, float("nan"), 0, 1, 0.1)


    @pytest.mark.parametrize("method", [euler, heun, rk4])
    def test_ode_rejects_non_finite_slopes(method):
        with pytest.raises(ValueError):
            method(lambda t, y: float("inf"), 1, 0, 1, 0.1)