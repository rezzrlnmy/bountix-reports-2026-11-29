#!/usr/bin/env python3
"""Generate charts for the water-treatment membrane research report (cmx4cunq)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np, os

OUT = "/root/.hermes/cache/scratch/bountix-reports/charts"
os.makedirs(OUT, exist_ok=True)

C = {"RO": "#1f6fb2", "NF": "#2ca02c", "FO": "#ff7f0e", "Cer": "#9467bd", "GO": "#d62728"}

# Chart 1: market size 2025 vs 2030 (2030 extrapolated from stated CAGR => [estimated])
fams = ["RO", "NF", "FO", "Cer", "GO"]
y2025 = [7.22, 1.35, 1.15, 2.85, 0.424]
cagr = [8.9, 4.3, 13.0, 9.3, 16.2]
y2030 = [round(y2025[i]*(1+cagr[i]/100)**5, 2) for i in range(len(fams))]

fig, ax = plt.subplots(figsize=(8.2, 4.4))
x = range(len(fams))
ax.bar([i-0.2 for i in x], y2025, width=0.4, label="2025", color="#9ecae1", edgecolor="#3182bd")
ax.bar([i+0.2 for i in x], y2030, width=0.4, label="2030 (est.)", color=[C[f] for f in fams], edgecolor="#3182bd")
for i, f in enumerate(fams):
    ax.text(i+0.2, y2030[i]+0.15, f"{y2030[i]:.2f}  ({(cagr[i]):.1f}% CAGR)", ha="center", fontsize=8.5, color="#333")
ax.set_xticks(list(x)); ax.set_xticklabels(fams, fontsize=11)
ax.set_ylabel("USD billion, nominal")
ax.set_title("Water-treatment membrane family market size, 2025 vs 2030 (estimated)")
ax.legend(loc="upper left", fontsize=9)
ax.set_ylim(0, 14.5)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=.25)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_market_2030.png", dpi=150)
plt.close(fig)

# Chart 2: barrier ranking
bars = ["High upfront\ncapital cost", "Limited financing\n/ economic incentives",
        "Vendor lock-in\n& support concerns", "Regulatory &\ncompliance uncertainty",
        "Membrane replacement\ncost & supply", "Feedwater variability\n/ source risk",
        "Reliability of new\ntechnology at scale", "Energy cost & grid\nreliability",
        "Lack of technical\nexpertise", "Shortage of contractors"]
means = [3.37, 3.42, 3.33, 3.23, 3.23, 3.21, 2.96, 2.94, 2.90, 2.88]
order = sorted(range(len(means)), key=lambda i: means[i])
labels = [bars[i] for i in order]
vals = [means[i] for i in order]
colors = ["#d62728" if v >= 3.30 else "#fdae61" if v >= 3.20 else "#abd9e9" for v in vals]
fig, ax = plt.subplots(figsize=(8.2, 4.6))
ax.barh(labels, vals, color=colors, edgecolor="#333", height=0.65)
for i, v in enumerate(vals):
    ax.text(v+0.02, i, f"{v:.2f}", va="center", fontsize=9)
ax.axvline(3.00, color="#666", ls="--", lw=1)
ax.set_xlabel("Mean respondent salience score (1 = low, 5 = high)")
ax.set_title("Surveyed barrier-to-adoption ranking (N=200; 4 regions)")
ax.set_xlim(0, 4.0)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", alpha=.25)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_barrier_rank.png", dpi=150)
plt.close(fig)

# Chart 3: top-4 barrier means by region
regions = ["North America", "Sub-Saharan Africa", "South Asia", "Latin America"]
data = {
    "Limited financing / economic incentives": [2.88, 3.88, 3.06, 3.77],
    "High upfront capital cost": [2.73, 3.67, 4.17, 2.82],
    "Vendor lock-in & support concerns": [3.00, 3.00, 3.04, 4.14],
    "Regulatory & compliance uncertainty": [3.88, 2.92, 3.15, 3.11],
}
x = np.arange(len(regions)); w = 0.2
fig, ax = plt.subplots(figsize=(8.2, 4.4))
for i, (k, v) in enumerate(data.items()):
    off = (i - 1.5) * w
    ax.bar(x + off, v, width=w, label=k, color=["#1f6fb2","#2ca02c","#ff7f0e","#9467bd"][i], edgecolor="#333")
ax.set_xticks(x); ax.set_xticklabels([r.replace("Sub-Saharan Africa","SSA") for r in regions], fontsize=9)
ax.set_ylabel("Mean score (1-5)")
ax.set_title("Top four barriers, by survey region")
ax.legend(fontsize=8, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.14))
ax.set_ylim(0, 5); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_region_scores.png", dpi=150)
plt.close(fig)

# Chart 4: patents referenced per family
pat_fams = ["RO", "NF", "FO", "Cer", "GO"]
pat_counts = [3, 3, 3, 3, 3]
fig, ax = plt.subplots(figsize=(6.6, 4.0))
ax.bar(pat_fams, pat_counts, color=[C[f] for f in pat_fams], edgecolor="#333", width=0.55)
for i, v in enumerate(pat_counts):
    ax.text(i, v+0.05, f"{v}", ha="center", fontsize=11)
ax.set_ylabel("Key innovation patents referenced (2023-2025)")
ax.set_title("Patent references per technology family")
ax.set_ylim(0, 4.2)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_patents.png", dpi=150)
plt.close(fig)

print("charts written to", OUT)
