import matplotlib
import numpy as np
import sympy as sp

matplotlib.use("Agg")  # for WSL2 without display
import matplotlib.pyplot as plt

x = sp.Symbol("x")

# Define function symbolically
f_sym = sp.sin(x) * sp.exp(-x / 3)

# Get its derivative symbolically
f_prime_sym = sp.diff(f_sym, x)
print(f"f(x)  = {f_sym}")
print(f"f'(x) = {sp.simplify(f_prime_sym)}")

# Convert to NumPy functions for numerical evaluation
f_num = sp.lambdify(x, f_sym, "numpy")
f_prime_num = sp.lambdify(x, f_prime_sym, "numpy")

# Evaluate over a range
x_vals = np.linspace(0, 4 * np.pi, 500)
y_vals = f_num(x_vals)
dy_vals = f_prime_num(x_vals)

# Plot
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))
ax1.plot(x_vals, y_vals, color="steelblue", label="f(x) = sin(x)·e^(-x/3)")
ax2.plot(x_vals, dy_vals, color="tomato", label="f'(x)")
ax1.legend()
ax2.legend()
ax1.grid(True, alpha=0.3)
ax2.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("sympy_numpy_plot.png", dpi=150)
print("\nPlot saved as sympy_numpy_plot.png")
