# Maths Lab 📐🚀

A comprehensive mathematical sandbox exploring computational, analytical, symbolic, statistical, and visual mathematics in Python. This repository bridges pure mathematical reasoning with high-performance numerical computing using the **"Maths Trinity"** (NumPy, SciPy, SymPy), extends into **data analysis with Pandas**, and explores **scientific visualization with Matplotlib**, while simultaneously serving as a playground for Python tooling, environment engineering, and scientific computing workflows.

The long-term objective of this laboratory is to understand how abstract mathematical ideas gradually evolve into executable computational systems used in optimization, simulation, scientific computing, statistics, data science, and machine learning.

## 🧮 The Mathematical Computing Foundation

This laboratory currently revolves around five major scientific computing libraries:

- **NumPy** → Efficient numerical arrays, vectorization, broadcasting, and linear algebra.
- **SciPy** → Numerical analysis, optimization, integration, interpolation, and root-finding algorithms.
- **SymPy** → Exact symbolic mathematics, algebraic manipulation, calculus, and analytical reasoning.
- **Pandas** → Data manipulation, cleaning, aggregation, statistical summaries, feature engineering, and tabular analysis.
- **Matplotlib** → Foundational scientific visualization library for creating publication-quality statistical and mathematical plots.

Together, these libraries form the backbone of modern scientific computing, numerical mathematics, statistics, optimization, simulation, visualization, and machine learning workflows in Python.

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
├── pandas_explore.py
├── matplotlib_explore.py
├── students.csv
├── sympy_numpy_plot.png
├── student_analysis.png
├── exploration.ipynb
├── requirements.txt
└── README.md
```

> Note: The local `.venv/` directory is intentionally omitted because virtual environments are machine-specific and are typically excluded from version control.

---

## 🏛️ Project Architecture & Ecosystem

The laboratory is intentionally organized as a progressive mathematical learning environment. Each script focuses on one family of computational ideas before gradually combining them into richer scientific workflows.

### Foundational Discovery & Verification

- `explore.py`  
  Environment validation script inspecting executable paths, active working directories, Python runtimes, and installation verification. Designed primarily to validate Python and WSL2 development environments.

- `quadratic_solver.py`  
  Symbolic quadratic equation solver producing exact radical expressions. Serves as the first exploration into symbolic mathematics.

- `matrix_calculus.py`  
  Multi-library playground combining NumPy matrices with SymPy symbolic differentiation while simultaneously validating automated import formatting and development tooling.

---

### Numerical Computing

- `numpy_explore.py`

  Covers computational linear algebra including

  - Matrix creation
  - Broadcasting
  - Dense linear systems
  - Matrix inversion
  - Determinants
  - Rank
  - Trace
  - Eigenvalues
  - Eigenvectors

  Demonstrates how abstract linear algebra becomes efficient numerical computation.

---

### Numerical Analysis

- `scipy_explore.py`

  Introduces classical numerical analysis through

  - Function optimization
  - Adaptive numerical integration
  - Nonlinear equation solving
  - Root finding

  while exposing the mathematical intuition behind scientific algorithms used throughout engineering and applied mathematics.

---

### Symbolic Mathematics

- `sympy_explore.py`

  Computer Algebra System (CAS) exploration covering

  - Symbolic differentiation
  - Symbolic integration
  - Limits
  - Taylor Series
  - Systems of equations

  Demonstrates exact analytical computation as a complement to floating-point numerical methods.

---

### Symbolic → Numerical Bridge

- `combined.py`

  Demonstrates a miniature symbolic-to-numerical workflow:

  1. Construct symbolic expressions.
  2. Differentiate analytically.
  3. Compile symbolic expressions into efficient NumPy functions using `sp.lambdify`.
  4. Evaluate numerically.
  5. Visualize the resulting functions.

  This mirrors the workflow adopted by modern scientific computing libraries and machine learning frameworks.

---

### Statistical Data Analysis

- `pandas_explore.py`

  A realistic student-performance dataset is generated and analyzed to introduce practical data analysis workflows.

  Topics explored include:

  - Dataset creation
  - Missing value inspection
  - Data cleaning using median imputation
  - Descriptive statistics
  - Feature engineering
  - Total and average computation
  - Grade assignment
  - Filtering and querying
  - Sorting
  - GroupBy analysis
  - Correlation matrices
  - CSV export

  Rather than isolated toy examples, the script demonstrates a complete end-to-end tabular data workflow resembling real-world analysis pipelines.

---

### Scientific Visualization

- `matplotlib_explore.py`

  Visualizes the generated student dataset through multiple complementary plot types assembled into a single dashboard.

  Current visualizations include:

  - Histogram
  - Bar Chart
  - Scatter Plot
  - Regression Trend Line
  - Horizontal Bar Chart with Error Bars
  - Box Plot

  The module introduces the philosophy that different visualization techniques answer different mathematical questions rather than merely displaying data.

---

### Interactive Scientific Exploration

- `exploration.ipynb`

  Jupyter notebook used to interactively explore and verify the scientific Python stack inside the `maths-lab` environment.

  The notebook demonstrates:

  - Scientific library version verification
  - Symbolic integration with SymPy
  - Automatic LaTeX rendering of mathematical expressions
  - Inline mathematical visualization with Matplotlib
  - Pandas-based dataset aggregation
  - Python-loop vs NumPy-vectorized numerical computation
  - Basic execution-time benchmarking

  The notebook serves as an interactive layer connecting the repository's individual computational Python exploration scripts with exploratory scientific-computing workflows.

---

## 📚 Mathematical Concepts Covered

This laboratory intentionally explores the intersection of mathematics, statistics, computation, visualization, and scientific programming.

### Linear Algebra

- Linear Systems of Equations
- Matrix Transformations
- Determinants
- Rank
- Trace
- Eigenvalues
- Eigenvectors

### Numerical Mathematics

- Numerical Optimization
- Numerical Integration
- Root Finding
- Floating Point Computation

### Symbolic Mathematics

- Symbolic Differentiation
- Symbolic Integration
- Taylor Series
- Limits
- Symbolic Equation Solving
- Symbolic-to-Numerical Compilation

### Statistics & Data Analysis

- Dataset Inspection
- Descriptive Statistics
- Mean
- Median
- Standard Deviation
- Correlation Matrix
- Feature Engineering
- Data Filtering
- Data Aggregation
- GroupBy Operations
- Grade Classification
- Missing Value Detection
- Median Imputation

### Scientific Visualization

- Histograms
- Scatter Plots
- Bar Charts
- Horizontal Bar Charts
- Error Bars
- Regression Trend Lines
- Box Plots
- Statistical Dashboards

### Interactive Scientific Computing

- Jupyter Notebook Workflows
- Cell-by-Cell Interactive Execution
- Symbolic Mathematics Rendering
- Inline Mathematical Visualization
- Interactive Data Exploration
- Numerical Performance Benchmarking
- Python-Level Iteration vs NumPy Vectorization

Collectively these topics illustrate how mathematical theory transforms into practical computational workflows used throughout modern scientific computing.

---

## 📦 Dependencies

Project dependencies are maintained inside:

`requirements.txt`

Current core libraries include:

- NumPy
- SciPy
- SymPy
- Pandas
- Matplotlib
- JupyterLab
- IPykernel

Additional libraries will be incorporated as the laboratory expands into statistics, visualization, optimization, automatic differentiation, and machine learning.

---

## 🛠️ Development Tools & VS Code Extensions

This sandbox simultaneously served as a verification platform for configuring a modern Python development environment inside WSL2.

Verified tooling includes:

- **Python & Jupyter:** Managed isolated Python environments using `uv`, with JupyterLab and `ipykernel` used for interactive scientific exploration.
- **Cursor & WSL2:** Developed and executed the interactive Jupyter workflow inside Cursor using the WSL2 Ubuntu environment and the registered `Python (maths-lab)` kernel.
- **Ruff:** Static analysis, formatting, linting, and import organization.
- **Error Lens:** Inline diagnostics directly inside the editor.
- **GitLens:** Repository history, blame tracking, and Git integration.

The repository therefore documents not only mathematical exploration but also reproducible scientific Python development practices.

---

## 🛠️ How to Replicate

Follow these exact steps to clone, configure, and execute the complete mathematical laboratory locally.

### 1. Create a Virtual Environment

```bash
uv venv
```

### 2. Activate the Environment

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Set Up JupyterLab

Register the project environment as a Jupyter kernel:

```bash
python -m ipykernel install --user --name=maths-lab --display-name="Python (maths-lab)"
```

Verify the registered kernel:

```bash
jupyter kernelspec list
```

For standalone browser-based exploration:

```bash
jupyter lab --no-browser
```

Alternatively, open `exploration.ipynb` in Cursor within the WSL2 environment and select Python (maths-lab) as the notebook kernel.

### 5. Run the Core Mathematical Exploration

```bash
python explore.py
python quadratic_solver.py
python matrix_calculus.py
python numpy_explore.py
python scipy_explore.py
python sympy_explore.py
python combined.py
```

### 6. Run the Statistical Analysis Workflow

```bash
python pandas_explore.py
```

This generates

- `students.csv`

containing the cleaned and feature-engineered student dataset.

### 7. Generate the Visualization Dashboard

```bash
python matplotlib_explore.py
```

This creates

- `student_analysis.png`

containing the complete six-panel visualization dashboard.

### 8. View Generated Images

```bash
explorer.exe sympy_numpy_plot.png
explorer.exe student_analysis.png
```

---

## 📸 Generated Output

The repository currently produces several computational, graphical, and interactive outputs.

### 1. Symbolic → Numerical Pipeline

Generated by:

`combined.py`

Output:

`sympy_numpy_plot.png`

This figure visualizes both the symbolic function and its analytically derived gradient after conversion into a NumPy-compatible numerical workflow.

### Preview

![Symbolic to Numerical Pipeline Output](sympy_numpy_plot.png)

---

### 2. Student Performance Dashboard

Generated by:

`matplotlib_explore.py`

Output:

`student_analysis.png`

The dashboard demonstrates multiple complementary visualization techniques applied to the same dataset.

Current visualizations include:

- Histogram
- Grade Distribution
- Maths vs Physics Scatter Plot
- Attendance vs Average Regression Plot
- Horizontal Bar Chart with Error Bars
- Box Plot

### Preview

![Student Performance Dashboard](student_analysis.png)

Future versions of this repository may include richer statistical dashboards, interactive visualizations, and comparative mathematical graphics.

---

### 3. Interactive Exploration

- `exploration.ipynb` — Jupyter notebook containing interactive verification and exploration of the NumPy, SciPy, SymPy, Pandas, and Matplotlib stack.

---

## 🔭 Future Exploration Roadmap

Potential future directions include:

### Mathematical Computing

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

### Statistical Computing

- Advanced Statistical Estimators
- Probability Distributions
- Statistical Inference
- Hypothesis Testing
- Confidence Intervals
- Regression Analysis
- Time Series Foundations

### Data Analysis

- Advanced Feature Engineering
- Data Transformation Pipelines
- Categorical Encoding
- Feature Scaling
- Exploratory Data Analysis (EDA)

### Missing Data Analysis

Future detailed study may include:

- MCAR
- MAR
- MNAR
- Mean / Median / Mode Imputation
- Forward Fill / Backward Fill
- Interpolation
- KNN Imputation
- Regression Imputation
- Random Forest & XGBoost Imputation
- Multiple Imputation (MICE)
- Bayesian Imputation
- Expectation-Maximization (EM)
- Deep Learning Based Imputation

### Scientific Visualization

Future visualization libraries may include:

- Seaborn
- Plotly
- Bokeh
- Altair
- Vega

along with

- Interactive Dashboards
- Statistical Visualization
- Pair Plots
- Heatmaps
- Distribution Visualizations
- Correlation Visualizations
- 3D Mathematical Plots
- Optimization Landscapes

These topics naturally extend the ideas introduced throughout this repository and represent the progression from computational mathematics toward modern scientific computing, statistics, optimization, visualization, and AI.

---

## ⭐ Repository Status

Current primary focus areas include:

- Computational Mathematics
- Scientific Computing
- Numerical Analysis
- Symbolic Mathematics
- Statistical Computing
- Data Analysis
- Scientific Visualization
- Python Tooling & Environment Engineering
- Foundations for Optimization and Machine Learning

This repository serves as a personal mathematical laboratory for exploring how abstract mathematical ideas transition into executable computational systems while gradually connecting mathematics, statistics, scientific computing, and machine learning.

---

## 📄 License

This repository is currently intended for educational and exploratory purposes.

A formal open-source license (such as the MIT License) may be added in future versions.