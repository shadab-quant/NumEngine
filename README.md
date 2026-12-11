# NumEngine

A Python library implementing numerical methods for scientific computing, numerical analysis, and quantitative applications.

NumEngine provides reusable implementations of classical numerical algorithms with input validation, numerical stability checks, and automated testing.

## Features

- **Root Finding:** Bisection, Newton-Raphson, Secant, and Fixed-Point methods.
- **Numerical Differentiation:** Forward, Backward, and Central Difference.
- **Numerical Integration:** Midpoint, Trapezoidal, and Simpson's rules.
- **Ordinary Differential Equations:** Euler, Heun, and Runge-Kutta 4th Order (RK4).
- **Error Analysis:** Absolute and Relative Error calculations.

## Installation

```bash
pip install numengine
```

## Quick Start

```python
from numengine import (
    bisection,
    simpson,
    central_difference,
    rk4,
)

# Root finding: solve x² - 10 = 0
root, iterations = bisection(
    lambda x: x**2 - 10,
    1,
    4
)

# Numerical integration: integrate x² from 0 to 2
area = simpson(lambda x: x**2, 0, 2, n=100)

# Numerical differentiation: derivative of x² at x=3
derivative = central_difference(lambda x: x**2, 3, 1e-5)

print(root, area, derivative)
```

## Project Structure

```text
src/
└── numengine/
    ├── root_finding/
    ├── differentiation/
    ├── integration/
    ├── ode/
    └── utilities/

tests/
examples/
docs/
```

## Development

Clone the repository and install development dependencies:

```bash
git clone YOUR_REPOSITORY_URL
cd Numerical_Methods
pip install -e ".[dev]"
```

Run the test suite:

```bash
pytest -v
```

## Technologies

- Python
- NumPy
- SciPy
- Matplotlib
- Pytest

## License

License information will be added when a license is selected.

## Documentation

- [Numerical Methods](docs/methods.md) — mathematical foundations, algorithms, and convergence properties.
- [Software Design](docs/design.md) — package architecture, public API, validation, and testing strategy.