import os

import numpy as np
import sympy as sp


def run_math_experiment():
    print(f"Current Working Dir: {os.getcwd()}")

    # NumPy Use: 2D Array / Matrix create karna
    np_matrix = np.array([[1, 2], [3, 4]])
    print(f"NumPy Matrix:\n{np_matrix}")

    # SymPy Use: Symbolic variable aur equation solve karna
    t = sp.Symbol("t")
    expr = sp.sin(t) + sp.cos(t)
    diff_expr = sp.diff(expr, t)
    print(f"SymPy Derivative of sin(t)+cos(t): {diff_expr}")


if __name__ == "__main__":
    run_math_experiment()
