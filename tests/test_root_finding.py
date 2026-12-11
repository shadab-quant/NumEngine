import pytest
import math
from numengine.root_finding.bisection import bisection
from numengine.root_finding.newton_raphson import newton_raphson
from numengine.root_finding.secant import secant
from numengine.root_finding.fixed_point import fixed_point


def test_bisection_finds_root():

    f = lambda x: x**2 - 4

    root, iterations = bisection(f, 0, 3, tolerance=1e-8)

    assert abs(root - 2) < 1e-8
    assert iterations > 0

def test_bisection_endpoint_root():

    f = lambda x: x**2 - 4

    root, iterations = bisection(f, 2, 3)
    assert root == 2 
    assert iterations == 0

def test_bisection_rejects_invalid_interval():

    f = lambda x: x**2 - 4

    with pytest.raises(ValueError):
        bisection(f, 3, 4)

def test_bisection_rejects_invalid_tolerance():

    f = lambda x: x**2 - 4

    with pytest.raises(ValueError):
        bisection(f, 0, 4, tolerance=0)

def test_bisection_rejects_nan_tolerance():

    f = lambda x: x**2 - 4

    with pytest.raises(ValueError):
        bisection(f, 1, 3, tolerance=float("nan"))

def test_bisection_rejects_nan_infinite_endpoints():
    with pytest.raises(ValueError):
        bisection(lambda x: x**2 -2, float("nan"), 2)

    with pytest.raises(ValueError):
        bisection(lambda x: x**2 - 2, 0, float("inf"))

def bisection_rejects_non_finite_fundtion_values():

    def f(x):
        return float("nan") if x == 0 else x - 1

    with pytest.raises(ValueError):
        bisection(f, 0, 2)

@pytest.mark.parametrize("iterations", [0, -1, 2.5, True])
def bisection_rejects_max_iterations(iterations):
    with pytest.raises(ValueError):
        bisection(lambda x: x**2 - 2, 0, 2, max_iterations=iterations)

def test_bisection_handles_large_endpoints():
    def f(x):
        return x - 1.25e308

    root, iterations = bisection(
        f, 1e308, 1.5e308, tolerance=1e292
    )

    assert math.isfinite(root)
    assert abs(root - 1.25e308) < 1e292
    assert iterations > 0

def test_newton_raphson_finds_root():

    f = lambda x:  x**2 -2
    df = lambda x: 2 * x

    root, iterations = newton_raphson(f, df, 1.0)

    assert root == pytest.approx(2**0.5, abs=1e-10)
    assert iterations > 0

def test_newton_raphson_rejects_zero_derivative():

    f = lambda x: x**3 + 1
    df = lambda x: 3 * x**2

    with pytest.raises(ValueError):
        newton_raphson(f, df, 0)

def test_newton_raphson_rejects_invalid_tolerance():

    f = lambda x: x**2 - 2
    df = lambda x: 2 * x

    with pytest.raises(ValueError):
        newton_raphson(f, df, 1, tolerance=0)

def test_newton_raphson_insufficient_iterations():

    f = lambda x: x**2 - 2
    df = lambda x: 2 * x

    with pytest.raises(RuntimeError):
        newton_raphson(f, df, 1, max_iterations=1)

def test_newton_raphson_rejects_nan_tolerance():

    f = lambda x: x**2 - 2
    df = lambda x: 2 * x

    with pytest.raises(ValueError):
        newton_raphson(f, df, 1, tolerance=float("nan"))

def test_newton_rejects_non_finite_initial_guess():
    with pytest.raises(ValueError):
        newton_raphson(lambda x: x**2 - 4,
                       lambda x: 2*x,
                       float("inf"))


def test_newton_rejects_non_finite_function_value():
    with pytest.raises(ValueError):
        newton_raphson(lambda x: float("nan"),
                       lambda x: 2*x,
                       2.0)


def test_newton_rejects_non_finite_derivative():
    with pytest.raises(ValueError):
        newton_raphson(lambda x: x**2 - 4,
                       lambda x: float("inf"),
                       2.0)


def test_newton_rejects_non_finite_iterate():
    with pytest.raises(ValueError):
        newton_raphson(lambda x: 1e308,
                       lambda x: 1e-308,
                       1.0)

@pytest.mark.parametrize("max_iterations", [0, -1, 2.5, True])
def test_newton_rejects_invalid_max_iterations(max_iterations):
    with pytest.raises(ValueError):
        newton_raphson(
            lambda x: x**2 - 4,
            lambda x: 2*x,
            1.0,
            max_iterations=max_iterations
        )

def test_newton_detects_oscillation():
    f = lambda x: x**3 - 2*x + 2
    df = lambda x: 3*x**2 - 2

    with pytest.raises(RuntimeError):
        newton_raphson(f, df, 0, max_iterations=10)

def test_secant_finds_root():

    f = lambda x: x**2 - 2

    root , iterations = secant(f, 1, 2)

    assert root == pytest.approx(2**0.5, 1e-6)
    assert iterations > 0


def test_secant_rejects_zero_denominator():

    f = lambda x: 5

    with pytest.raises(ValueError):
        secant(f, 1, 2)

def test_secant_rejects_invalid_tolerance():

    f = lambda x: x**2 - 2

    with pytest.raises(ValueError):
        secant(f, 1, 2, tolerance=0)

def test_secant_insufficient_iterations():

    f = lambda x: x**2 - 2

    with pytest.raises(RuntimeError):
        secant(f, 1, 2, max_iterations=1)

def test_secant_rejects_nan_tolerance():

    f = lambda x: x**2 - 2

    with pytest.raises(ValueError):
        secant(f, 1, 2, tolerance=float("nan"))

def test_secant_rejects_non_finite_initial_guesses():

    f = lambda x: x**2 - 4
    with pytest.raises(ValueError):
        secant(f, 1.0, float("inf"))

def test_secant_rejects_non_finite_function_value():
    with pytest.raises(ValueError):
        secant(lambda x: float("nan"), 1.0, 2.0)

def test_secant_rejects_non_finite_denominator():
    def f(x):
        return 1e308 if x > 0 else -1e308

    with pytest.raises(ValueError):
        secant(f, -1.0, 1.0)

@pytest.mark.parametrize("max_iterations", [0, -1, 2.5, True])
def test_secant_rejects_invalid_max_iterations(max_iterations):
    with pytest.raises(ValueError):
        secant(
            lambda x: x**2 - 4,
            1.0,
            3.0,
            max_iterations=max_iterations
        )

def test_secant_rejects_non_finite_iterate():
    def f(x):
        return 1.0 if x > 0 else 0.0

    with pytest.raises(ValueError):
        secant(f, -1e308, 1e308)
 
def test_fixed_point_converges():

    g = lambda x: (x + 2) / 2

    root, iterations = fixed_point(g, 0)

    assert root == pytest.approx(2, abs=1e-6)
    assert iterations > 0


def test_fixed_point_detects_oscillation():

    g = lambda x: 2 - x

    with pytest.raises(RuntimeError, match="Oscillation detected"):
        fixed_point(g, 0)


def test_fixed_point_rejects_invalid_tolerance():

    g = lambda x: (x + 2) / 2

    with pytest.raises(ValueError):
        fixed_point(g, 0, tolerance=0)


def test_fixed_point_insufficient_iterations():

    g = lambda x: 0.99 * x + 1

    with pytest.raises(RuntimeError):
        fixed_point(g, 0, max_iterations=1)


def test_fixed_point_rejects_nan_tolerance():

    g = lambda x: (x + 2) / 2

    with pytest.raises(ValueError):
        fixed_point(g, 0, tolerance=float("nan"))

def test_fixed_point_rejects_non_finite_initial_guess():
    with pytest.raises(ValueError):
        fixed_point(lambda x: x / 2, float("inf"))


def test_fixed_point_rejects_non_finite_iterate():
    with pytest.raises(ValueError):
        fixed_point(lambda x: float("nan"), 1.0)

@pytest.mark.parametrize("max_iterations", [0, -1, 2.5, True])
def test_fixed_point_rejects_invalid_max_iterations(max_iterations):
    with pytest.raises(ValueError):
        fixed_point(
            lambda x: x / 2,
            1.0,
            max_iterations=max_iterations
        )