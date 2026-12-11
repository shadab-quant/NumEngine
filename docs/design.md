
# NumEngine — Software Design

## 1. Project Overview

NumEngine is a modular Python library for numerical computing.

Its purpose is to provide reusable implementations of numerical algorithms with:

- Clear function interfaces.
- Input validation.
- Numerical safety checks.
- Automated testing.
- Separation between library code and demonstration scripts.

The project uses a `src` layout to separate installable package code from tests, examples, and documentation.

## 2. Project Architecture

```text
src/
└── numengine/
    ├── __init__.py
    ├── root_finding/
    ├── differentiation/
    ├── integration/
    ├── ode/
    └── utilities/

tests/
examples/
docs/
```

### Package Modules

| Module | Responsibility |
|---|---|
| root_finding | Solving nonlinear equations |
| differentiation | Approximating derivatives |
| integration | Approximating definite integrals |
| ode | Solving initial-value problems |
| utilities | Error analysis and supporting functionality |

Each module has its own `__init__.py` to expose its public functions.

The top-level `numengine/__init__.py` also exposes the main functions for convenient imports.

## 3. Public API

NumEngine supports imports such as:

```python
from numengine import (
    bisection,
    newton_raphson,
    secant,
    fixed_point,
    forward_difference,
    backward_difference,
    central_difference,
    midpoint,
    trapezoidal,
    simpson,
    euler,
    heun,
    rk4,
    absolute_error,
    relative_error,
)
```

This provides a consistent entry point without requiring users to know the internal module structure.

## 4. Input Validation and Defensive Programming

Numerical algorithms can behave unpredictably when given invalid inputs.

NumEngine validates important inputs before performing calculations.

Examples include:

- Positive, finite tolerances.
- Valid iteration limits.
- Finite initial guesses.
- Valid integration intervals.
- Valid step sizes.
- Even subinterval counts for Simpson's rule.
- Finite function evaluations and numerical results.

Invalid inputs raise `ValueError`.

When an iterative method cannot converge within its allowed iterations, it raises `RuntimeError`.

These checks help prevent invalid numerical results from silently propagating through calculations.

## 5. Numerical Reliability

NumEngine considers common sources of numerical error.

### Floating-Point Limitations

Computers represent real numbers using finite-precision floating-point formats. Consequently, some decimal values cannot be represented exactly.

### Numerical Stability

Mathematically equivalent expressions may behave differently when evaluated using floating-point arithmetic.

The implementation and examples explore stable formulations and cancellation effects.

### Summation Accuracy

The integration routines use `math.fsum()` to improve the accuracy of summing floating-point values.

### Non-Finite Values

The library checks for non-finite inputs and intermediate results where appropriate to prevent invalid numerical values from silently entering later calculations.

## 6. Ordinary Differential Equation Design

The ODE methods share common validation and evaluation helpers in the private module:

```text
numengine/ode/_common.py
```

This avoids repeating the same validation logic across Euler, Heun, and RK4.

The current ODE interface supports scalar initial values and scalar solution states.

Each solver returns:

```python
times, values
```

where:

- `times` contains the computed time points.
- `values` contains the corresponding approximate solution values.

The final integration step can be shortened to reach the requested end time.

## 7. Testing Strategy

NumEngine uses Pytest for automated testing.

The test suite covers:

### Unit Testing

Individual algorithms are tested independently for correctness and expected behavior.

### Edge-Case Testing

Tests cover invalid inputs, non-finite values, zero denominators, and other important failure conditions.

### Numerical Accuracy Testing

Numerical results are compared with known analytical solutions or expected mathematical properties.

### Convergence Testing

The effect of reducing step sizes is tested against the expected convergence behavior of numerical methods.

### Integration Testing

Multiple components are tested together to verify that their interfaces and outputs work correctly.

Run the complete test suite:

```bash
pytest -v
```

## 8. Examples

The `examples/` directory contains standalone experiments demonstrating:

- Convergence comparisons between numerical methods.
- Catastrophic cancellation.
- Stable and unstable mathematical formulations.
- Floating-point representation and machine epsilon.
- Numerical differentiation error versus step size.

These scripts are kept separate from the installable library code.

## 9. Current Scope and Future Development

The current version focuses on classical numerical methods and scalar-valued problems.

Potential future extensions include:

- Vector-valued ODE systems.
- Adaptive step-size methods.
- Additional root-finding and integration algorithms.
- More advanced error estimation.
- Performance benchmarking.
- Continuous integration and automated package publishing.

The design keeps numerical implementations modular so additional methods can be introduced without restructuring the entire package.
