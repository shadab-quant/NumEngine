import pytest
from numengine.differentiation.finite_difference import(
    forward_difference, backward_difference, central_difference
)

def test_forward_difference_accuracy():
    f = lambda x: x**3
    result = forward_difference(f, 2, 1e-4)

    assert result == pytest.approx(12, abs=1e-3)


def test_backward_difference_accuracy():
    f = lambda x: x**3
    result = backward_difference(f, 2, 1e-4)

    assert result == pytest.approx(12, abs=1e-3)


def test_central_difference_accuracy():
    f = lambda x: x**3
    result = central_difference(f, 2, 1e-4)

    assert result == pytest.approx(12, abs=1e-5)

def test_differentiation_rejects_non_finite_step():
    with pytest.raises(ValueError):
        central_difference(lambda x: x**2, 1, float("inf"))


def test_differentiation_rejects_non_finite_function_values():
    with pytest.raises(ValueError):
        central_difference(lambda x: float("nan"), 1, 0.01)

@pytest.mark.parametrize("method", [forward_difference, backward_difference, central_difference])
def test_differentiation_rejects_zero_step(method):

    f = lambda x: x**2
    with pytest.raises(ValueError):
        method(f, 2, 0)


@pytest.mark.parametrize("h", [0.1, 0.05, 0.25])
def test_forward_difference_convergence(h):

    f = lambda x: x**3

    coarse = abs(forward_difference(f, 2, 2*h) - 12)
    fine = abs(forward_difference(f, 2, h) - 12)

    assert fine < coarse
    assert coarse / fine == pytest.approx(2, rel=0.05)


@pytest.mark.parametrize("h", [0.1, 0.05, 0.25])
def test_central_difference_convergence(h):

    f = lambda x: x**3

    coarse = abs(central_difference(f, 2, 2*h) - 12)
    fine = abs(central_difference(f, 2, h) - 12)

    assert fine < coarse
    assert coarse / fine == pytest.approx(4)