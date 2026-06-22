import sympy as sp

x, y, t = sp.symbols("x y t")

# ── Differentiation ───────────────────────────────────────
f = sp.sin(x**2) * sp.exp(-x)

print("=== Differentiation ===")
print(f"f(x)   = {f}")
print(f"f'(x)  = {sp.diff(f, x)}")
print(f"f''(x) = {sp.diff(f, x, 2)}")

# ── Integration ───────────────────────────────────────────
print("\n=== Integration ===")
g = x**3 * sp.exp(x)
print(f"∫ x³eˣ dx  = {sp.integrate(g, x)}")

# Definite integral — exact answer
result = sp.integrate(sp.sin(x), (x, 0, sp.pi))
print(f"∫₀^π sin(x) dx = {result}")  # prints 2, not 1.999999

# ── Solving Equations ─────────────────────────────────────
print("\n=== Solving ===")

# Quadratic
solutions = sp.solve(x**2 - 5 * x + 6, x)
print(f"x² - 5x + 6 = 0  →  x = {solutions}")

# System of equations
sol = sp.solve([2 * x + y - 5, x - y + 1], [x, y])
print(f"2x+y=5, x-y=-1   →  {sol}")

# ── Taylor Series ─────────────────────────────────────────
print("\n=== Taylor Series ===")
print(f"sin(x) around 0  = {sp.series(sp.sin(x), x, 0, 8)}")
print(f"e^x    around 0  = {sp.series(sp.exp(x), x, 0, 6)}")

# ── Limits ────────────────────────────────────────────────
print("\n=== Limits ===")
print(f"lim(x→0) sin(x)/x  = {sp.limit(sp.sin(x) / x, x, 0)}")
print(f"lim(x→∞) (1+1/x)^x = {sp.limit((1 + 1 / x) ** x, x, sp.oo)}")
