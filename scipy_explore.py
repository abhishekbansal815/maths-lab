import numpy as np
from scipy import integrate, optimize

# ── Numerical Optimization ────────────────────────────────
# Minimize f(x) = x^4 - 3x^3 + 2  (a non-trivial function)


def f(x):
    return x**4 - 3 * x**3 + 2


def f_prime(x):
    return 4 * x**3 - 9 * x**2


result = optimize.minimize(f, x0=2.0, jac=f_prime)  # start from x=2

print("=== Optimization ===")
print(f"Result: {result}")
print(f"Result.x: {result.x}")
print(f"Minimum at x    = {result.x[0]:.6f}")
print(f"Minimum value   = {result.fun:.6f}")
print(f"Converged       : {result.success}")

# ── Numerical Integration ─────────────────────────────────
# Compute ∫₀^π sin(x) dx  — exact answer is 2

result_int, error = integrate.quad(np.sin, 0, np.pi)

print("\n=== Integration ===")
print(f"∫₀^π sin(x) dx  = {result_int:.10f}")
print("Exact answer    = 2.0000000000")
print(f"Absolute error  = {error:.2e}")

# ── Solving a nonlinear equation ──────────────────────────
# Find root of: cos(x) - x = 0  (Dottie number)


def g(x):
    return np.cos(x) - x


root = optimize.brentq(g, 0, 1)
print(f"\nRoot of cos(x) = x  →  x = {root:.10f}")
print(f"Verification: cos({root:.4f}) = {np.cos(root):.10f}")
