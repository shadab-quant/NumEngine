import pytest
from numengine.integration.midpoint import midpoint
from numengine.integration.trapezoidal import trapezoidal
from numengine.integration.simpson import simpson


def test_midpoint_accuracy():

    f = lambda x: x**2 

    result = midpoint(f, 0, 2, 100)

    assert abs(8/3 - result) < 1e-3

def test_midpoint_rejects_invalid_n():

    f = lambda x: x**2

    with pytest.raises(ValueError):
       midpoint(f, 0, 2, 0)

@pytest.mark.parametrize("n", [10, 20, 40, 80])
def test_midpoint_convergence(n):

    f = lambda x: x**2
    exact = 8 / 3

    coarse = abs(exact - midpoint(f, 0, 2, n))
    fine = abs(exact - midpoint(f, 0, 2, 2*n))

    assert fine < coarse
    assert coarse / fine == pytest.approx(4)

@pytest.mark.parametrize("n", [0, -1, 2.5, True])
def test_midpoint_rejects_invalid_subinterval_count(n):
    with pytest.raises(ValueError):
        midpoint(lambda x: x**2, 0, 1, n)


def test_midpoint_rejects_non_finite_endpoints():
    with pytest.raises(ValueError):
        midpoint(lambda x: x**2, 0, float("inf"), 10)


def test_midpoint_rejects_non_finite_function_values():
    with pytest.raises(ValueError):
        midpoint(lambda x: float("nan"), 0, 1, 10)


def test_midpoint_zero_interval():
    result = midpoint(lambda x: x**2, 2, 2, 10)
    assert result == 0.0


def test_midpoint_reversed_interval():
    result = midpoint(lambda x: x, 1, 0, 100)
    assert result == pytest.approx(-0.5)

def test_trapezoidal_accuracy():

    f = lambda x: x**2

    result = trapezoidal(f, 0, 2, 100)

    assert result == pytest.approx(8/3, 1e-3)

def test_trapezoidal_rejects_invalid_n():

    f = lambda x: x**2

    with pytest.raises(ValueError):
        trapezoidal(f, 0, 2, 0)

@pytest.mark.parametrize("n", [10, 20, 40, 80])
def test_trapezoidal_convergence(n):
    f = lambda x: x**2
    exact = 8 / 3

    coarse = abs(trapezoidal(f, 0, 2, n) - exact)
    fine = abs(trapezoidal(f, 0, 2, 2*n) - exact)

    assert fine < coarse
    assert coarse / fine == pytest.approx(4)

def test_trapezoidal_rejects_invalid_n():
    with pytest.raises(ValueError):
        trapezoidal(lambda x: x**2, 0, 1, 2.5)


def test_trapezoidal_rejects_non_finite_endpoints():
    with pytest.raises(ValueError):
        trapezoidal(lambda x: x**2, 0, float("inf"), 10)


def test_trapezoidal_rejects_non_finite_function_values():
    with pytest.raises(ValueError):
        trapezoidal(lambda x: float("nan"), 0, 1, 10)


def test_trapezoidal_zero_interval():
    result = trapezoidal(lambda x: x**2, 2, 2, 10)
    assert result == 0.0


def test_trapezoidal_reversed_interval():
    result = trapezoidal(lambda x: x, 1, 0, 100)
    assert result == pytest.approx(-0.5)

@pytest.mark.parametrize("n", [0, -1, 2.5, True])
def test_trapezoidal_rejects_invalid_subinterval_count(n):
    with pytest.raises(ValueError):
        trapezoidal(lambda x: x**2, 0, 1, n)

def test_simpson_accuracy():
    f = lambda x: x**3 - 2 * x**2 + 3 * x + 1

    result = simpson(f, 0, 2, 10)

    assert result == pytest.approx(20/3)

def test_simpson_rejects_odd_n():
    f = lambda x: x**2

    with pytest.raises(ValueError):
        simpson(f, 0, 2, 5)

def test_simpson_rejects_zero_n():
    f = lambda x: x**2

    with pytest.raises(ValueError):
        simpson(f, 0, 2, 0)

@pytest.mark.parametrize("n", [10, 20, 40, 80])
def test_simpson_convergence(n):

    f = lambda x: x**4
    exact = 32 / 5

    coarse = abs(simpson(f, 0, 2, n) - exact)
    fine = abs(simpson(f, 0, 2, 2*n) - exact)


    assert fine < coarse
    assert coarse / fine == pytest.approx(16)

@pytest.mark.parametrize("n", [0, -2, 3, 2.5, True])
def test_simpson_rejects_invalid_n(n):
    with pytest.raises(ValueError):
        simpson(lambda x: x**2, 0, 1, n)


def test_simpson_rejects_non_finite_function_values():
    with pytest.raises(ValueError):
        simpson(lambda x: float("nan"), 0, 1, 10)


def test_simpson_reversed_interval():
    result = simpson(lambda x: x**2, 1, 0, 100)
    assert result == pytest.approx(-1 / 3)