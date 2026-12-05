"""Generate the two original figures for the carbon labelling report."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = "/root/.hermes/cache/scratch/bountix-reports/assets"
import os
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.edgecolor": "#9fb6c0",
    "axes.linewidth": 0.7,
})

# ---------------- Figure 1: stated WTP premiums ----------------
labels = [
    "Corn (China, 2024)",
    "Milk (China, 2024)",
    "Bananas (China, 2024)",
    "Tomatoes (China, 2024)",
    "Eggs (China, 2024)",
    "Electrical/electronic goods (China, 2021)",
    "Milk (China, student sample, 2020)",
]
values = [29.73, 27.50, 26.86, 26.51, 24.26, 7.85, 3.20]
colors = ["#1f6f78"] * 5 + ["#b07a2a", "#8a979d"]

fig, ax = plt.subplots(figsize=(7.2, 3.5), dpi=300)
y = range(len(labels))
ax.barh(list(y), values, color=colors, height=0.68)
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=7.6)
ax.invert_yaxis()
ax.set_xlabel("Stated premium accepted (%) over unlabelled price", fontsize=8.2)
ax.set_xlim(0, 36)
ax.grid(axis="x", color="#d8e0e3", linewidth=0.6)
ax.set_axisbelow(True)
for i, v in enumerate(values):
    ax.text(v + 0.6, i, f"{v:.2f}%", va="center", fontsize=7.4, color="#1b1b1b")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(f"{OUT}/fig1_wtp.png", bbox_inches="tight")
plt.close(fig)

# ---------------- Figure 2: format archetypes ----------------
fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")

panels = [
    (0.25, "1. Binary / certified\n(Yes/No or\nprotected logo)",
     ["Evidence: strongest for\ncategory compliance and\nconsumer trust; weak on\nincremental reductions.",
      "Strength: simple, low\nmanufacturing cost,\ncomparability within scheme.",
      "Limit: no intensity; forces\na pass/fail choice."],
     "#12324f"),
    (3.45, "2. Numeric\n(kg CO\u2082e per\nserving/kg)",
     ["Evidence: good for\ncomparisons and budget\nconstraints; heavy in\nprocessing cost.",
      "Strength: transparent,\nreproducible, supports\nprice trade-offs.",
      "Limit: numeric literacy;\ninterpretation bias;\ncrowds out other cues."],
     "#1f6f78"),
    (6.65, "3. Graded traffic light\n(3-5 bands)",
     ["Evidence: best acceptance\nand understanding in\nlab and field trials.",
      "Strength: rapid scanning,\nrelatable, supports\nrelative choice.",
      "Limit: band boundaries;\nanchoring; gaming of\nband assignment."],
     "#b07a2a"),
]

for x, title, bullets, col in panels:
    ax.add_patch(FancyBboxPatch((x, 0.75), 3.0, 8.1, boxstyle="round,pad=0.08,rounding_size=0.15",
                               linewidth=0.9, edgecolor=col, facecolor="#f4f7f8"))
    ax.add_patch(Rectangle((x, 7.05), 3.0, 1.8, facecolor=col, edgecolor=col))
    ax.text(x + 1.5, 8.0, title, ha="center", va="center", color="white",
            fontsize=7.9, fontweight="bold", linespacing=1.25)
    ax.text(x + 0.15, 6.65, bullets[0], ha="left", va="top", fontsize=6.3, color="#1b1b1b", linespacing=1.35)
    ax.text(x + 0.15, 4.65, bullets[1], ha="left", va="top", fontsize=6.3, color="#1b1b1b", linespacing=1.35)
    ax.text(x + 0.15, 2.75, bullets[2], ha="left", va="top", fontsize=6.3, color="#1b1b1b", linespacing=1.35)

for x in (3.25, 6.45):
    ax.add_patch(FancyArrowPatch((x, 4.75), (x + 0.2, 4.75), arrowstyle="-|>",
                                mutation_scale=11, color="#5b6b72", linewidth=1.1))
ax.text(5.0, 0.15, "Archetypes, not endorsements: evidence strength differs by setting, category and outcome measured.",
        ha="center", fontsize=6.8, color="#4d5b63", style="italic")

fig.tight_layout()
fig.savefig(f"{OUT}/fig2_archetypes.png", bbox_inches="tight")
plt.close(fig)

print("figures written")
