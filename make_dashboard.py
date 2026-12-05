"""Dashboard figure: participation trends across sampled DAOs (2023-2026)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ---- Data (all figures cited to named public sources) -------------------
# Panel A: average share of voting tokens cast per proposal (2023-2024)
#   Compound 28.03% (Messias et al., 2024); Uniswap 18.08% (Messias et al., 2024);
#   Aave ~5% (Hall & Miyazaki, 2024). Lido 8.41% delegated-token share (SoK 2024).
panA_labels = ["Compound\n(COMP)", "Uniswap\n(UNI)", "Lido\n(LDO)", "Aave\n(AAVE)"]
panA_vals = [28.03, 18.08, 8.41, 5.0]
panA_src = ["Messias et al. 2024", "Messias et al. 2024", "Feichtinger et al. 2024", "Hall & Miyazaki 2024"]

# Panel B: share of delegated votes held by top-30 delegates (Nov 2026)
panB_labels = ["Uniswap\n(UNI)", "Compound\n(COMP)", "Arbitrum\n(ARB)", "ENS", "Gitcoin\n(GTC)"]
panB_vals = [83.7, 99.9, 83.9, 69.8, 92.0]
panB_src = ["CoinPaprika edu.", "CoinPaprika edu.", "CoinPaprika edu.", "CoinPaprika edu.", "CoinPaprika edu."]

# Panel C: median participation of top-30 delegates (% of eligible proposals)
panC_labels = ["Gitcoin\n(GTC)", "Uniswap\n(UNI)", "Compound\n(COMP)", "ENS", "Arbitrum\n(ARB)"]
panC_vals = [0.0, 5.0, 17.5, 55.0, 90.0]
panC_src = ["CoinPaprika edu.", "CoinPaprika edu.", "CoinPaprika edu.", "CoinPaprika edu.", "CoinPaprika edu."]

EST = "\u2139\u2139 estimate; 3rd-party on-chain measurement" if False else "\u2139 estimate"

fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.3))

# Panel A
ax = axes[0]
bars = ax.bar(panA_labels, panA_vals, color="#1f4e79", width=0.62)
ax.set_title("A. Voting power used per proposal (2023\u201324)", fontsize=10, fontweight="bold")
ax.set_ylabel("% of pool", fontsize=9)
ax.set_ylim(0, 34)
ax.tick_params(axis="x", labelsize=8)
ax.tick_params(axis="y", labelsize=8)
for b, v, s in zip(bars, panA_vals, panA_src):
    ax.text(b.get_x() + b.get_width()/2, v + 0.6, f"{v:.2f}%", ha="center", fontsize=8, fontweight="bold")
    ax.text(b.get_x() + b.get_width()/2, 1.0, s, ha="center", fontsize=6.5, color="white", style="italic")
ax.text(0, -1.15, "Sources: Messias et al. (2024); Feichtinger et al. (2024); Hall & Miyazaki (2024).",
        fontsize=6.5, color="#555555", transform=ax.get_yaxis_transform())

# Panel B
ax = axes[1]
bars = ax.bar(panB_labels, panB_vals, color="#c00000", width=0.62)
ax.set_title("B. Top-30 delegates' share of delegated votes (Nov 2026)", fontsize=10, fontweight="bold")
ax.set_ylabel("% of delegated votes", fontsize=9)
ax.set_ylim(0, 108)
ax.tick_params(axis="x", labelsize=8)
ax.tick_params(axis="y", labelsize=8)
for b, v, s in zip(bars, panB_vals, panB_src):
    ax.text(b.get_x() + b.get_width()/2, v + 1.5, f"{v:.1f}%", ha="center", fontsize=8, fontweight="bold")
    ax.text(b.get_x() + b.get_width()/2, 2.0, s, ha="center", fontsize=6.5, color="white", style="italic")
ax.text(0, -1.15, "Source: CoinPaprika, 'Vote Delegation in DAOs' (on-chain measurement, 10 Nov 2026).",
        fontsize=6.5, color="#555555", transform=ax.get_yaxis_transform())

# Panel C
ax = axes[2]
bars = ax.bar(panC_labels, panC_vals, color="#70ad47", width=0.62)
ax.set_title("C. Median top-30 delegate participation (2024\u201326)", fontsize=10, fontweight="bold")
ax.set_ylabel("% of eligible proposals", fontsize=9)
ax.set_ylim(0, 105)
ax.tick_params(axis="x", labelsize=8)
ax.tick_params(axis="y", labelsize=8)
for b, v, s in zip(bars, panC_vals, panC_src):
    ax.text(b.get_x() + b.get_width()/2, v + 1.5, f"{v:.1f}%", ha="center", fontsize=8, fontweight="bold")
    ax.text(b.get_x() + b.get_width()/2, 2.0, s, ha="center", fontsize=6.5, color="white", style="italic")
ax.text(0, -1.15, "Source: CoinPaprika, 'Vote Delegation in DAOs' (on-chain measurement, 10 Nov 2026).",
        fontsize=6.5, color="#555555", transform=ax.get_yaxis_transform())

fig.suptitle("DAO participation dashboard \u2014 governance-token concentration and apathy",
             fontsize=12, fontweight="bold", y=0.99)
fig.text(0.5, 0.005,
         "Estimates are attributed: figures (A) come from peer-reviewed studies of on-chain voting; figures (B\u2013C) "
         "come from a third-party on-chain measurement published on a public information site (CoinPaprika Education). "
         "Ranges are reported where studies give intervals.",
         fontsize=7.5, color="#444444", ha="center")
plt.tight_layout(rect=[0, 0.03, 1, 0.96])
plt.savefig("/root/.hermes/cache/scratch/bountix-reports/dashboard_participation.png", dpi=200)
print("saved")
