
# Numerical Methods

NumEngine implements classical numerical algorithms for solving mathematical problems that may be difficult or impractical to solve analytically.

This document summarizes the mathematical foundations and expected accuracy of the implemented methods.

## 1. Root Finding

Root-finding methods approximate a solution to:

\[
f(x)=0
\]

### Bisection Method

Requires a continuous function on an interval \([a,b]\) where:

\[
f(a)f(b)<0
\]

The interval is repeatedly divided into two halves. The half containing a sign change is retained.

The midpoint is:

\[
c=\frac{a+b}{2}
\]

The method is guaranteed to converge to at least one root when the continuity and sign-change conditions hold.

Its convergence is linear. The interval width decreases by a factor of two per iteration.

### Newton-Raphson Method

Uses the tangent line to approximate the next root:

\[
x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}
\]

Newton-Raphson can converge very quickly near a simple root when the initial guess is sufficiently close and the derivative is nonzero.

Its local convergence is typically quadratic near a simple root.

### Secant Method

Approximates the derivative using two previous function evaluations:

\[
x_{n+1}
=
x_n-
f(x_n)
\frac{x_n-x_{n-1}}{f(x_n)-f(x_{n-1})}
\]

Unlike Newton-Raphson, it does not require an analytical derivative.

Its local convergence order is approximately 1.618 under suitable conditions.

### Fixed-Point Iteration

Rewrites the problem as:

\[
x=g(x)
\]

and repeatedly applies:

\[
x_{n+1}=g(x_n)
\]

A common sufficient condition for local convergence is:

\[
|g'(x)|<1
\]

near the fixed point.

The choice of the function \(g\) and the initial guess strongly influences convergence.

## 2. Numerical Differentiation

Numerical differentiation approximates derivatives using function evaluations.

For a sufficiently smooth function \(f(x)\) and step size \(h\):

### Forward Difference

\[
f'(x)\approx\frac{f(x+h)-f(x)}{h}
\]

Truncation error: \(O(h)\).

### Backward Difference

\[
f'(x)\approx\frac{f(x)-f(x-h)}{h}
\]

Truncation error: \(O(h)\).

### Central Difference

\[
f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}
\]

Truncation error: \(O(h^2)\).

Central difference generally provides better accuracy for sufficiently smooth functions at comparable step sizes.

### Step-Size Considerations

Choosing \(h\) involves balancing two sources of error:

- Truncation error increases as the step size becomes larger.
- Floating-point round-off error can become significant as the step size becomes extremely small.

Therefore, reducing the step size indefinitely does not guarantee improved accuracy.

## 3. Numerical Integration

Numerical integration approximates a definite integral:

\[
I=\int_a^b f(x)\,dx
\]

The interval is divided into \(n\) subintervals with width:

\[
h=\frac{b-a}{n}
\]

### Midpoint Rule

\[
I\approx h\sum_{i=0}^{n-1}
f\left(a+\left(i+\frac12\right)h\right)
\]

Composite midpoint rule has global truncation error \(O(h^2)\) for sufficiently smooth functions.

### Trapezoidal Rule

\[
I\approx h\left[
\frac{f(a)+f(b)}{2}
+\sum_{i=1}^{n-1}f(a+ih)
\right]
\]

Composite trapezoidal rule has global truncation error \(O(h^2)\) for sufficiently smooth functions.

### Simpson's Rule

\[
I\approx\frac{h}{3}
\left[
f(a)+f(b)
+4\sum_{\substack{i=1\\i\text{ odd}}}^{n-1}f(a+ih)
+2\sum_{\substack{i=2\\i\text{ even}}}^{n-2}f(a+ih)
\right]
\]

Composite Simpson's rule has global truncation error \(O(h^4)\) for sufficiently smooth functions.

Simpson's rule requires an even number of subintervals.

## 4. Ordinary Differential Equations

NumEngine implements numerical methods for initial-value problems:

\[
\frac{dy}{dt}=f(t,y),\qquad y(t_0)=y_0
\]

The methods approximate the solution at successive time points.

### Euler Method

\[
y_{n+1}=y_n+h f(t_n,y_n)
\]

First-order method with global error \(O(h)\).

### Heun's Method

First calculates a predictor:

\[
k_1=f(t_n,y_n)
\]

\[
y^*=y_n+hk_1
\]

Then calculates a corrected value:

\[
k_2=f(t_n+h,y^*)
\]

\[
y_{n+1}=y_n+\frac{h}{2}(k_1+k_2)
\]

Second-order method with global error \(O(h^2)\).

### Fourth-Order Runge-Kutta (RK4)

Calculates four slope estimates:

\[
k_1=f(t_n,y_n)
\]

\[
k_2=f\left(t_n+\frac h2,y_n+\frac h2k_1\right)
\]

\[
k_3=f\left(t_n+\frac h2,y_n+\frac h2k_2\right)
\]

\[
k_4=f(t_n+h,y_n+hk_3)
\]

The next solution value is:

\[
y_{n+1}=y_n+\frac h6(k_1+2k_2+2k_3+k_4)
\]

RK4 is a fourth-order method with global error \(O(h^4)\).

## 5. Error Analysis

NumEngine provides:

### Absolute Error

\[
E_{\text{absolute}}=|x_{\text{true}}-x_{\text{approx}}|
\]

Measures the magnitude of the approximation error.

### Relative Error

\[
E_{\text{relative}}
=
\frac{|x_{\text{true}}-x_{\text{approx}}|}
{|x_{\text{true}}|}
\]

Measures error relative to the magnitude of the true value.

Relative error is undefined when the true value is zero.

## 6. Important Numerical Considerations

Numerical results can be affected by:

- Floating-point representation limitations.
- Round-off and truncation errors.
- Catastrophic cancellation.
- Poor initial guesses in iterative methods.
- Ill-conditioned mathematical problems.
- Step-size selection.

The theoretical convergence orders described above assume suitable smoothness and other method-specific conditions. They do not guarantee convergence for every input.
