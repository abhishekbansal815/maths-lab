import numpy as np

# ── Matrices ─────────────────────────────────────────────
A = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], dtype=float)

b = np.array([8, -11, -3], dtype=float)

# Solve Ax = b  (system of linear equations)
x = np.linalg.solve(A, b)
print("Solution x =", x)
# Should give: [2. 3. -1.]

# Verify: Ax should equal b
print("Verification Ax =", A @ x)

# ── Eigenvalues ──────────────────────────────────────────
M = np.array([[4, -2], [1, 1]])

eigenvalues, eigenvectors = np.linalg.eig(M)
print("\nEigenvalues  :", eigenvalues)
print("Eigenvectors :\n", eigenvectors)

# ── Matrix properties ────────────────────────────────────
print("\nDeterminant  :", np.linalg.det(M))
print("Rank         :", np.linalg.matrix_rank(M))
print("Trace        :", np.trace(M))
print("Inverse      :\n", np.linalg.inv(M))
