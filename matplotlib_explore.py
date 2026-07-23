import matplotlib
import pandas as pd

matplotlib.use("Agg")  # WSL2 has no display — save to file instead
import matplotlib.pyplot as plt
import numpy as np

# Load the data we just created
df = pd.read_csv("students.csv")

# ── Figure with multiple subplots ─────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle("Student Performance Analysis", fontsize=16, fontweight="bold")

# ── Plot 1: Score Distribution (Histogram) ────────────────
ax1 = axes[0, 0]
ax1.hist(df["maths"], bins=15, alpha=0.6, label="Maths", color="steelblue")
ax1.hist(df["physics"], bins=15, alpha=0.6, label="Physics", color="tomato")
ax1.hist(df["chemistry"], bins=15, alpha=0.6, label="Chemistry", color="seagreen")
ax1.set_title("Score Distribution")
ax1.set_xlabel("Score")
ax1.set_ylabel("Number of Students")
ax1.legend()
ax1.grid(True, alpha=0.3)

# ── Plot 2: Grade Distribution (Bar Chart) ────────────────
ax2 = axes[0, 1]
grade_counts = df["grade"].value_counts().sort_index()
colors = ["seagreen", "steelblue", "gold", "orange", "tomato"]
ax2.bar(grade_counts.index, grade_counts.values, color=colors, edgecolor="white")
ax2.set_title("Grade Distribution")
ax2.set_xlabel("Grade")
ax2.set_ylabel("Number of Students")
for i, (grade, count) in enumerate(grade_counts.items()):
    ax2.text(i, count + 0.5, str(count), ha="center", fontweight="bold")
ax2.grid(True, alpha=0.3, axis="y")

# ── Plot 3: Maths vs Physics Scatter ─────────────────────
ax3 = axes[0, 2]
grade_colors = {
    "A": "seagreen",
    "B": "steelblue",
    "C": "gold",
    "D": "orange",
    "F": "tomato",
}
for grade, color in grade_colors.items():
    mask = df["grade"] == grade
    ax3.scatter(
        df.loc[mask, "maths"],
        df.loc[mask, "physics"],
        c=color,
        label=grade,
        alpha=0.7,
        s=50,
    )
ax3.set_title("Maths vs Physics")
ax3.set_xlabel("Maths Score")
ax3.set_ylabel("Physics Score")
ax3.legend(title="Grade")
ax3.grid(True, alpha=0.3)

# ── Plot 4: Attendance vs Average (Scatter) ───────────────
ax4 = axes[1, 0]
scatter = ax4.scatter(
    df["attendance"], df["average"], c=df["average"], cmap="RdYlGn", alpha=0.7, s=60
)
plt.colorbar(scatter, ax=ax4, label="Average Score")
# Add trend line
z = np.polyfit(df["attendance"], df["average"], 1)
p = np.poly1d(z)
x_line = np.linspace(df["attendance"].min(), df["attendance"].max(), 100)
ax4.plot(x_line, p(x_line), "k--", alpha=0.5, label="Trend")
ax4.set_title("Attendance vs Average Score")
ax4.set_xlabel("Attendance (%)")
ax4.set_ylabel("Average Score")
ax4.legend()
ax4.grid(True, alpha=0.3)

# ── Plot 5: Subject Average (Horizontal Bar) ──────────────
ax5 = axes[1, 1]
subjects = ["Maths", "Physics", "Chemistry"]
averages = [df["maths"].mean(), df["physics"].mean(), df["chemistry"].mean()]
std_devs = [df["maths"].std(), df["physics"].std(), df["chemistry"].std()]
bars = ax5.barh(
    subjects,
    averages,
    xerr=std_devs,
    color=["steelblue", "tomato", "seagreen"],
    capsize=5,
    alpha=0.8,
)
ax5.set_title("Subject Averages (± std dev)")
ax5.set_xlabel("Average Score")
for bar, avg in zip(bars, averages):
    ax5.text(
        avg + 0.5,
        bar.get_y() + bar.get_height() / 2,
        f"{avg:.1f}",
        va="center",
        fontweight="bold",
    )
ax5.grid(True, alpha=0.3, axis="x")

# ── Plot 6: Box Plot ──────────────────────────────────────
ax6 = axes[1, 2]
bp = ax6.boxplot(
    [df["maths"], df["physics"], df["chemistry"]],
    tick_labels=["Maths", "Physics", "Chemistry"],
    patch_artist=True,
)
colors_box = ["steelblue", "tomato", "seagreen"]
for patch, color in zip(bp["boxes"], colors_box):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax6.set_title("Score Spread (Box Plot)")
ax6.set_ylabel("Score")
ax6.grid(True, alpha=0.3, axis="y")

plt.tight_layout()
plt.savefig("student_analysis.png", dpi=150, bbox_inches="tight")
print("✓ Plot saved as student_analysis.png")
