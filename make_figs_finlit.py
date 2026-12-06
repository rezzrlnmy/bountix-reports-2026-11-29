import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = "/root/.hermes/cache/scratch/bountix-reports/figures"
os.makedirs(OUT, exist_ok=True)

NAVY = "#14263B"
AMBER = "#8A4B08"
BLUE = "#2F5D7C"
GOLD = "#C58B2A"
GREY = "#8A939B"
LIGHT = "#D9DEE3"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.titlesize": 9.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 8,
    "axes.edgecolor": "#B9C0C6",
    "axes.linewidth": 0.7,
    "figure.dpi": 220,
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

def source_note(fig, text, y=-0.22):
    fig.text(0.01, y, text, ha="left", va="top", fontsize=6.2, color="#3A444D", wrap=True)

# ---------------------------------------------------------------- Figure 1
labels = [
    "Sailer & Homner (2020) motivational",
    "Sailer & Homner (2020) cognitive",
    "Agasha et al. (2026) knowledge",
    "Cannistrà et al. (2024) knowledge",
    "Kaiser & Menkhoff (2019) knowledge",
    "Sailer & Homner (2020) behavioural",
    "Kaiser & Menkhoff (2019) behaviour",
]
vals = [0.36, 0.49, 0.29, 0.313, 0.33, 0.25, 0.07]
lo = [0.18, 0.30, 0.29, 0.313, 0.33, 0.04, 0.07]
hi = [0.54, 0.69, 0.29, 0.313, 0.33, 0.46, 0.07]
meta = [True, True, False, False, True, True, True]
colors = [NAVY if m else AMBER for m in meta]

fig, ax = plt.subplots(figsize=(7.0, 3.5))
y = np.arange(len(labels))[::-1]
for yi, v, l, h, m, c in zip(y, vals, lo, hi, meta, colors):
    ax.barh(yi, v, height=0.62, color=c, alpha=0.92 if m else 0.55,
            hatch="" if m else "//", edgecolor="white", linewidth=0.6)
    if m:
        ax.errorbar(v, yi, xerr=[[v - l], [h - v]], fmt="none", ecolor="#2A3138", elinewidth=0.9, capsize=2.2)
    ax.text(v + 0.012, yi, f"{v:.3f}" if not m else f"{v:.2f}", va="center", fontsize=7, color="#20272D")

ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=7.0)
ax.axvline(0.2, color=GREY, linestyle=":", linewidth=0.9)
ax.axvline(0.5, color=GREY, linestyle="--", linewidth=0.9)
ax.set_xlabel("Standardised effect (Cohen's d / Hedges' g); 0.2 = small, 0.5 = large")
ax.set_xlim(0, 0.80)
ax.set_title("Figure 1. Learning and knowledge effects across gamified and game-based financial education")
ax.grid(axis="x", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.text(0.99, -0.20, "Solid bar = pooled meta-analytic estimate; hatched = single trial (no 95% CI reported).\nError bars = 95% CI where reported. Sources: [1][4][14][15][24].",
        transform=ax.transAxes, ha="right", va="top", fontsize=5.9, color="#3A444D")
fig.savefig(f"{OUT}/fig1_effects.png", dpi=220)
plt.close(fig)

# ---------------------------------------------------------------- Figure 2
fig, axes = plt.subplots(1, 3, figsize=(7.2, 3.0))

ax = axes[0]
arms = ["Skewness +\nearly payment +\nnon-gamified", "Skewness +\nearly payment +\ngamified"]
vals = [11, 15]
b = ax.bar(arms, vals, color=[GREY, NAVY], width=0.62)
for rect, v in zip(b, vals):
    ax.text(rect.get_x() + rect.get_width()/2, v + 0.35, f"{v}%", ha="center", fontsize=8, fontweight="bold")
ax.set_ylim(0, 18)
ax.set_ylabel("Decision to save (%)")
ax.set_title("(a) Prize-linked savings\nKenya & Uganda, N=1,571", fontsize=8.2)
ax.tick_params(axis="x", labelsize=6.1)
ax.grid(axis="y", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)

ax = axes[1]
v = [27.28, 22.90]
b = ax.bar([0 - 0.18, 0 + 0.18], v, width=0.36, color=[AMBER, GREY], label=["Gamified", "Control"])
for rect, val in zip(b, v):
    ax.text(rect.get_x() + rect.get_width()/2, val + 0.5, f"{val:.2f}%", ha="center", fontsize=7)
ax.set_xticks([0])
ax.set_xticklabels(["Share of goal\nsaved each week"], fontsize=7)
ax.set_ylim(0, 34)
ax.set_ylabel("% of saving goal")
ax.set_title("(b) Savings tracker\nN=331, 4 weeks", fontsize=8.2)
ax.legend(fontsize=6.3, frameon=False, loc="upper right")
ax.grid(axis="y", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)

ax = axes[2]
v = [37.3, 27.2]
b = ax.bar([0, 1], v, color=[NAVY, GREY], width=0.55)
for rect, val in zip(b, v):
    ax.text(rect.get_x() + rect.get_width()/2, val + 0.9, f"{val:.1f}%", ha="center", fontsize=7.5, fontweight="bold")
ax.set_xticks([0, 1])
ax.set_xticklabels(["Prize-linked\nrewards", "Standard\ninterest"], fontsize=7)
ax.set_ylim(0, 45)
ax.set_ylabel("Saved in bank account (%)")
ax.set_title("(c) Prize-linked accounts\nKenya, N=300, 9 weeks", fontsize=8.2)
ax.grid(axis="y", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)

fig.suptitle("Figure 2. Saving outcomes in randomised field experiments", fontsize=9.8, fontweight="bold", y=1.04)
fig.text(0.01, -0.30, "Panels report different outcome metrics and populations; do not pool. (a) NIER (2025), lab-in-the-field RCT, 2023–24. (b) Hashim, Scopelliti & Steinmetz (2021), field experiment. (c) Moscoe, Agot & Thirumurthy (2019), RCT; difference 10.1 pp, OR 1.62 (95% CI 0.96–2.74), not significant.",
         ha="left", va="top", fontsize=5.9, color="#3A444D", wrap=True)
fig.savefig(f"{OUT}/fig2_savings.png", dpi=220)
plt.close(fig)

# ---------------------------------------------------------------- Figure 3
fig, ax = plt.subplots(figsize=(7.0, 3.0))
x = np.arange(3)
w = 0.26
d1 = [12, 26.84, 28.29]
d7 = [6, 18.54, 17.86]
d30 = [2, 8.03, 7.88]
ax.bar(x - w, d1, width=w, color=NAVY, label="Day 1")
ax.bar(x, d7, width=w, color=GOLD, label="Day 7")
ax.bar(x + w, d30, width=w, color=GREY, label="Day 30")
for xi, arr in zip(x, zip(d1, d7, d30)):
    for dx, val in zip((-w, 0, w), arr):
        ax.text(xi + dx, val + 0.7, f"{val:g}", ha="center", fontsize=6.6)
ax.set_xticks(x)
ax.set_xticklabels(["Adjust (2025)\nfinance apps", "OneSignal (2024)\nfinance apps", "OneSignal (2024)\nall apps"], fontsize=7)
ax.set_ylabel("Retention (%)")
ax.set_ylim(0, 34)
ax.set_title("Figure 3. App retention benchmarks by vendor and category")
ax.legend(fontsize=7, frameon=False, ncol=3, loc="upper right")
ax.grid(axis="y", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.text(0.01, -0.24, "Vendor methodologies are not harmonised; these are benchmarks, not trial estimates. CleverTap (2025) separately reports 45–50% of finance-app installs uninstalled within one month and 15–25% annual retention.",
        transform=ax.transAxes, fontsize=6.2, color="#3A444D", va="top")
fig.savefig(f"{OUT}/fig3_retention.png", dpi=220)
plt.close(fig)

# ---------------------------------------------------------------- Figure 4
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1))

ax = axes[0]
x = np.arange(2)
w = 0.34
men = [78, 59]
women = [74, 51]
ax.bar(x - w/2, men, width=w, color=NAVY, label="Men")
ax.bar(x + w/2, women, width=w, color=GOLD, label="Women")
for xi, a, b in zip(x, men, women):
    ax.text(xi - w/2, a + 1.2, f"{a}", ha="center", fontsize=7)
    ax.text(xi + w/2, b + 1.2, f"{b}", ha="center", fontsize=7)
    ax.text(xi, max(a, b) + 6.5, f"gap {a-b} pp", ha="center", fontsize=6.8, color=AMBER)
ax.set_xticks(x)
ax.set_xticklabels(["Account ownership\n(global, 2021)", "Cash management\n(global, 2021)"], fontsize=7)
ax.set_ylim(0, 95)
ax.set_ylabel("Adults with the behaviour (%)")
ax.set_title("(a) Gender gaps in account and cash-management use", fontsize=8.2)
ax.legend(fontsize=6.8, frameon=False, loc="upper right")
ax.grid(axis="y", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)

ax = axes[1]
labels = ["Financial literacy\n(Kenya)", "Informal savings\n(Kenya)"]
men = [45.8, 17.3]
women = [38.3, 29.5]
ax.bar(np.arange(2) - w/2, men, width=w, color=NAVY, label="Men")
ax.bar(np.arange(2) + w/2, women, width=w, color=GOLD, label="Women")
for xi, a, b in zip(np.arange(2), men, women):
    ax.text(xi - w/2, a + 1.0, f"{a:.1f}", ha="center", fontsize=7)
    ax.text(xi + w/2, b + 1.0, f"{b:.1f}", ha="center", fontsize=7)
ax.set_xticks(np.arange(2))
ax.set_xticklabels(labels, fontsize=7)
ax.set_ylim(0, 60)
ax.set_ylabel("Adults reporting (%)")
ax.set_title("(b) Financial literacy and informal savings, Kenya", fontsize=8.2)
ax.legend(fontsize=6.8, frameon=False, loc="upper right")
ax.grid(axis="y", color="#E6E9EB", linewidth=0.6)
ax.set_axisbelow(True)

fig.suptitle("Figure 4. Equity gaps in access, use and literacy", fontsize=9.8, fontweight="bold", y=1.03)
fig.text(0.01, -0.30, "Demirgüç-Kunt et al. (2022) for global 2021 gender gaps; Central Bank of Kenya (2024) for Kenya. SSA women were 9 pp less likely than men to save formally and LAC women 8 pp less likely (2021); Kenya's mobile-money gender gap was 1.8 pp in 2024, down from 5.2 pp in 2021.",
         ha="left", va="top", fontsize=5.9, color="#3A444D", wrap=True)
fig.savefig(f"{OUT}/fig4_equity.png", dpi=220)
plt.close(fig)

print("figures written")