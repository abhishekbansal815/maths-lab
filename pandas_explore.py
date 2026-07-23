import numpy as np
import pandas as pd

# ── Create a realistic dataset ────────────────────────────
np.random.seed(42)

n = 100  # 100 students

data = {
    "student_id": range(1, n + 1),
    "name": [f"Student_{i}" for i in range(1, n + 1)],
    "maths": np.random.normal(loc=65, scale=15, size=n).clip(0, 100).round(1),
    "physics": np.random.normal(loc=60, scale=18, size=n).clip(0, 100).round(1),
    "chemistry": np.random.normal(loc=55, scale=20, size=n).clip(0, 100).round(1),
    "attendance": np.random.randint(60, 100, size=n),
}

df = pd.DataFrame(data)

# Introduce some missing values (realistic)
df.loc[np.random.choice(n, 5, replace=False), "maths"] = np.nan
df.loc[np.random.choice(n, 3, replace=False), "physics"] = np.nan

print("=== Dataset Overview ===")
print(df.head(8))
print(f"\nShape: {df.shape}")  # (rows, columns)

# ── Basic Inspection ──────────────────────────────────────
print("\n=== Data Types ===")
print(df.dtypes)

print("\n=== Missing Values ===")
print(df.isnull().sum())

print("\n=== Statistical Summary ===")
print(df.describe().round(2))

# ── Data Cleaning ─────────────────────────────────────────
# Fill missing marks with column median (better than mean for skewed data)
df["maths"] = df["maths"].fillna(df["maths"].median())
df["physics"] = df["physics"].fillna(df["physics"].median())

print("\n=== After Cleaning — Missing Values ===")
print(df.isnull().sum())

# ── Feature Engineering ───────────────────────────────────
# Add aggregate columns
df["total"] = df[["maths", "physics", "chemistry"]].sum(axis=1)
df["average"] = df[["maths", "physics", "chemistry"]].mean(axis=1).round(2)


# Add grade column based on average
def assign_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 65:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 35:
        return "D"
    else:
        return "F"


df["grade"] = df["average"].apply(assign_grade)

# ── Filtering & Querying ──────────────────────────────────
print("\n=== Top 5 Students by Average ===")
print(
    df.nlargest(5, "average")[
        ["student_id", "maths", "physics", "chemistry", "average", "grade"]
    ]
)

print("\n=== Students who failed (grade F) ===")
failed = df[df["grade"] == "F"]
print(f"Count: {len(failed)}")
print(failed[["student_id", "average", "attendance"]])

print("\n=== Grade Distribution ===")
print(df["grade"].value_counts().sort_index())

# ── Groupby Analysis ──────────────────────────────────────
print("\n=== Average Scores by Grade ===")
print(df.groupby("grade")[["maths", "physics", "chemistry"]].mean().round(2))

# ── Correlation ───────────────────────────────────────────
print("\n=== Correlation Matrix ===")
corr = df[["maths", "physics", "chemistry", "attendance", "average"]].corr()
print(corr.round(3))

# ── Save to CSV ───────────────────────────────────────────
df.to_csv("students.csv", index=False)
print("\n✓ Saved to students.csv")
