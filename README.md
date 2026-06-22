# Maths Lab 📐🚀

A comprehensive mathematical sandbox exploring computational, analytical, and symbolic mathematics in Python. This repository bridges pure mathematical logic with high-performance numerical computing using the **"Maths Trinity"** (NumPy, SciPy, SymPy) along with environment benchmarking, advanced linting, and extension tooling verification.

## 🧮 The Maths Trinity

This laboratory is centered around three foundational scientific computing libraries:

- **NumPy** → Efficient numerical arrays, vectorization, and linear algebra.
- **SciPy** → Numerical analysis, optimization, integration, and root-finding algorithms.
- **SymPy** → Exact symbolic mathematics, algebraic manipulation, calculus, and analytical reasoning.

Together, they form the mathematical backbone of modern scientific computing, optimization, simulation, and machine learning workflows in Python.

---

## 📂 Repository Structure

```text
maths-lab/
├── explore.py
├── quadratic_solver.py
├── matrix_calculus.py
├── numpy_explore.py
├── scipy_explore.py
├── sympy_explore.py
├── combined.py
├── requirements.txt
├── README.md
└── sympy_numpy_plot.png
```

> Note: The local `.venv/` directory is intentionally omitted because virtual environments are machine-specific and are typically excluded from version control.

---

## 🏛️ Project Architecture & Ecosystem

The lab is split into foundational discovery modules and advanced core library explorations:

### Foundational Discovery & Verification

- `explore.py`  
  Environment validation script inspecting executable paths, active working directories, and Python runtimes (specifically crafted to test local Python installations and environment triggers).

- `quadratic_solver.py`  
  Symbolic quadratic equation root solver using exact radical representations (retained explicitly to evaluate symbolic calculation capabilities).

- `matrix_calculus.py`  
  A multi-library framework demonstrating basic NumPy 2D-array generation alongside SymPy symbolic calculus, purposefully structured to test automated import sorting and formatting behaviors.

### Advanced Core Trinity Exploration

- `numpy_explore.py`  
  Advanced linear algebra operations including dense matrix solving $\left(Ax = b\right)$, eigenvalues/eigenvectors computation, determinants, rank, traces, and matrix inversion.

  Also serves as an introductory playground for computational linear algebra, demonstrating how matrix transformations, determinants, eigen-structures, and numerical solvers connect abstract mathematical theory to efficient numerical implementations.

- `scipy_explore.py`  
  High-level numerical methods optimizing complex cost functions, executing adaptive Gaussian quadrature integration $\left(\int_{0}^{\pi} \sin(x) dx\right)$, and calculating nonlinear roots (Dottie Number).

  The module also acts as an entry point into numerical analysis concepts such as gradient-based optimization, adaptive quadrature methods, and robust root-finding algorithms.

- `sympy_explore.py`  
  Computer Algebra System (CAS) playground solving exact analytical limits $\left(\lim_{x \to \infty} \left(1 + \frac{1}{x}\right)^x = e\right)$, Taylor series expansions, symbolic derivatives, and systems of linear equations.

  Demonstrates exact symbolic computation as a contrast to floating-point numerical methods, highlighting the strengths and limitations of symbolic mathematics in scientific computing workflows.

- `combined.py`  
  The production mathematical workflow. Derives analytical gradients symbolically in SymPy, cross-compiles them into vectorized NumPy code blocks via `sp.lambdify`, evaluates them over continuous domains, and plots the dynamic gradients.

  Serves as a bridge between symbolic mathematics and numerical computing, illustrating a miniature version of the workflow later used by scientific computing frameworks and machine learning systems.

---

## 📚 Mathematical Concepts Covered

This laboratory intentionally explores the intersection of mathematics, computation, and scientific programming through the following core concepts:

- Linear Systems of Equations
- Matrix Transformations
- Determinants and Rank
- Eigenvalues and Eigenvectors
- Numerical Optimization
- Numerical Integration
- Root Finding
- Symbolic Differentiation
- Symbolic Integration
- Taylor Series Expansions
- Limits and Asymptotics
- Symbolic-to-Numerical Compilation
- Function Visualization

These topics collectively demonstrate the transition from abstract mathematical reasoning to practical numerical implementations used in modern scientific computing.

---

## 📦 Dependencies

The project dependencies are maintained inside:

`requirements.txt`

Core libraries currently used:

- NumPy
- SciPy
- SymPy
- Matplotlib

Additional tooling may be added in future exploration phases.

---

## 🛠️ Development Tools & VS Code Extensions

This sandbox was actively used to configure and test a modern Python developer workflow inside WSL2. The environment is verified against the following key tools and IDE extensions:

- **Python & Jupyter:** Managed virtual environments securely via `uv` for lightning-fast workspace containment and library installations.
- **Ruff:** Verified for blazing-fast static code analysis, auto-formatting, and strict `isort` compliance (import order enforcement during multi-library scripts like `matrix_calculus.py`).
- **Error Lens:** Integrated to catch compilation issues, unreferenced variables, and syntax warnings directly in-line inside scripts like `explore.py`.
- **GitLens:** Configured to monitor seamless localized version control tracing, active branch commits, and repository history tracking before syncing with remote.

---

## 🛠️ How to Replicate

Follow these exact steps to clone, configure, and execute the entire workspace locally:

### 1. Create Virtual Environment

```bash
uv venv
```

### 2. Activate Environment

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Run the Sandbox Scripts

```bash
python explore.py
python quadratic_solver.py
python matrix_calculus.py
python numpy_explore.py
python scipy_explore.py
python sympy_explore.py
python combined.py
```

### 5. View Generated Graphical Output

```bash
explorer.exe sympy_numpy_plot.png
```

---

## 📸 Generated Output

The script `combined.py` generates:

`sympy_numpy_plot.png`

This figure visualizes both the symbolic function and its analytically derived gradient after conversion into a NumPy-compatible numerical pipeline.

### Preview

![Symbolic to Numerical Pipeline Output](sympy_numpy_plot.png)

Future versions of this repository may include additional screenshots, richer visual demonstrations, and interactive mathematical visualizations.

---

## 🔭 Future Exploration Roadmap

Potential future directions include:

- Automatic Differentiation
- Reverse Mode Automatic Differentiation (Backpropagation)
- PyTorch Autograd
- Computational Graphs
- GPU-Accelerated Mathematical Computing
- JAX and Functional Differentiation
- Symbolic vs Numerical vs Automatic Differentiation
- Large-Scale Optimization
- Scientific Machine Learning Workflows
- High-Dimensional Gradient Computation
- Mathematical Foundations of Deep Learning

These topics naturally extend the ideas introduced in this repository and represent the next stage in the progression from classical mathematics toward modern AI, optimization, and scientific computing systems.

---

## ⭐ Repository Status

Current focus areas:

- Computational Mathematics
- Scientific Computing
- Numerical Analysis
- Symbolic Mathematics
- Python Tooling & Environment Engineering
- Foundations for Optimization and Machine Learning

This repository serves as a personal mathematical laboratory for exploring how abstract mathematical ideas transition into executable computational systems.

---

## 📄 License

This repository is currently intended for educational and exploratory purposes.

A formal open-source license (such as the MIT License) may be added in future versions.