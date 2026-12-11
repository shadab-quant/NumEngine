import math

from numengine.root_finding import newton_raphson, bisection
from numengine.differentiation import central_difference, forward_difference, backward_difference
from numengine.utilities import absolute_error
from numengine.integration import simpson
from numengine.ode import rk4

def test_root_finding_differentiation_workflow():

    def f(x):
        return x**2 - 10

    def df(x):
        return 2*x

    # Step 1: Find the root
    root, iterations = newton_raphson(f, df, 3)

    # Step 2: Approximate derivative at computed root
    derivative = central_difference(f, root, 1e-5)

    # Step 3: Calculate root error
    exact_root = math.sqrt(10)
    root_error = absolute_error(exact_root, root)

    # Verify root accuracy
    assert root_error < 1e-9

    # Verify derivative accuracy
    assert abs(derivative - 2*root) < 1e-8

    # Verify Newton-Raphson actually iterated
    assert iterations > 0

    # Complete workflow accuracy
    assert abs(derivative - 2*exact_root) < 1e-8

def test_simpson_with_error_analysis():

    f = lambda x: x**3

    approximation = simpson(f, 0, 2, 10)
    exact_value = 4.0
    error = absolute_error(exact_value, approximation)

    assert error < 1e-10

def test_rk4_with_error_analysis():

    def f(t, y):
        return -2 * y

    times, values = rk4(f, 1, 0, 1, 0.01)

    numerical_value = values[-1]
    exact_value = math.exp(-2)
    error = absolute_error(exact_value, numerical_value)

    assert error < 1e-8

def test_bisection_and_newton_agree():
    def f(x):
        return x**2 - 10

    def df(x):
        return 2*x

    bisection_root, _ = bisection(f, 3, 4)
    newton_root, _ = newton_raphson(f, df, 3)

    exact_root = math.sqrt(10)

    assert abs(bisection_root - exact_root) < 1e-6
    assert abs(newton_root - exact_root) < 1e-9
    assert abs(bisection_root - newton_root) < 1e-6

def test_differentiation_methods_agree():
    def f(x):
        return x ** 2

    x = 3
    h = 1e-5
    exact_derivative = 6

    forward = forward_difference(f, 3, h)
    backward = backward_difference(f, 3, h)
    central = central_difference(f, 3, h)

    assert abs(forward - exact_derivative) < 1e-4
    assert abs(backward - exact_derivative) < 1e-4
    assert abs(central - exact_derivative) < 1e-8