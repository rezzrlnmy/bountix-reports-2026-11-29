# -*- coding: utf-8 -*-
"""Generate the three figures used in the vertical-farming report."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "vf_figs")
os.makedirs(OUT, exist_ok=True)

NAVY = "#12314f"
TEAL = "#0f6f6c"
SAND = "#d9c9a8"
GREY = "#5b6773"
LIGHT = "#e8eef2"


def fig_energy():
    studies = [
        ("Stanghellini & Katzin, optimal", 4.4),
        ("Blom et al., low PPFD", 5.3),
        ("Eaton et al., optimised", 6.2),
        ("Zhang & Kacira, low DLI", 7.1),
        ("Zhang & Kacira, high DLI", 8.3),
        ("Martin et al., commercial Sweden", 10.0),
        ("Eaton et al., reference", 12.2),
        ("CBVF, Netherlands (measured)", 14.7),
        ("Graamans et al.", 15.5),
        ("Blom et al.", 14.8),
        ("Talbot et al.", 18.0),
        ("Ohyama et al.", 18.7),
    ]
    studies = sorted(studies, key=lambda x: x[1])
    labels = [s[0] for s in studies]
    vals = [s[1] for s in studies]
    y = np.arange(len(studies))
    fig, ax = plt.subplots(figsize=(9.2, 4.4), dpi=220)
    ax.axvspan(10, 18, color="#dfe9ec", zorder=0, label="Typical commercial band, 10-18 kWh/kg")
    ax.barh(y, vals, color=TEAL, height=0.62, zorder=2)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.4)
    ax.set_xlabel("Specific energy consumption, kWh per kg fresh lettuce", fontsize=8.5)
    ax.set_xlim(0, 21)
    ax.grid(axis="x", color="#d5dde2", linewidth=0.6, zorder=1)
    ax.set_axisbelow(True)
    for yi, v in zip(y, vals):
        ax.text(v + 0.35, yi, f"{v:.1f}", va="center", fontsize=7.0, color=NAVY)
    ax.legend(loc="lower right", fontsize=7.2, frameon=False)
    ax.set_title("Reported lettuce energy intensity is not one number", fontsize=10.5,
                 color=NAVY, loc="left", pad=8)
    fig.text(0.01, 0.01,
             "Source: values converted from the ranges reported in Pennisi et al. (2025), Arcasi et al. (2024) and "
             "Stanghellini & Katzin (2024). Optimised values are not directly comparable with measured full-facility values.",
             fontsize=6.4, color=GREY)
    fig.tight_layout(rect=[0, 0.04, 1, 1])
    path = os.path.join(OUT, "fig_energy_intensity.png")
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def fig_cost():
    labels = ["Solar-backed\nUSD 0.04/kWh", "Gulf industrial\nUSD 0.12/kWh", "High tariff\nUSD 0.20/kWh"]
    energy = [0.40, 1.20, 2.00]
    water = [0.01, 0.01, 0.01]
    nutrients = [0.15, 0.15, 0.15]
    labour = [0.80, 0.80, 0.80]
    packaging = [0.25, 0.25, 0.25]
    capex = [0.35, 0.35, 0.35]
    x = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(9.2, 4.2), dpi=220)
    bottom = np.zeros(3)
    series = [
        ("Energy", energy, NAVY),
        ("Capex amortisation", capex, TEAL),
        ("Labour", labour, SAND),
        ("Packaging and transport", packaging, "#8aa5b1"),
        ("Nutrients and substrate", nutrients, "#b9c4cc"),
        ("Desalinated water", water, "#5f8fa8"),
    ]
    for name, vals, color in series:
        ax.bar(x, vals, bottom=bottom, width=0.52, label=name, color=color,
               edgecolor="white", linewidth=0.6)
        bottom += np.array(vals)
    for xi, total in zip(x, bottom):
        ax.text(xi, total + 0.08, f"USD {total:.2f}/kg", ha="center", fontsize=8.2,
                color=NAVY, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.0)
    ax.set_ylabel("Estimated cost per kg fresh lettuce (USD)", fontsize=8.5)
    ax.set_ylim(0, 4.2)
    ax.grid(axis="y", color="#d5dde2", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.legend(fontsize=7.0, frameon=False, ncol=2, loc="upper left")
    ax.set_title("Energy price moves the total, but capex and labour dominate the range",
                 fontsize=10.5, color=NAVY, loc="left", pad=8)
    fig.text(0.01, 0.01,
             "Illustrative stack: 10 kWh/kg; 9 L/kg desalinated water at USD 1.00/m3; nutrients USD 0.15/kg; "
             "labour USD 0.80/kg; packaging/transport USD 0.25/kg; capex USD 0.35/kg (EUR 2,500/m2 of floor area, "
             "1,000 m2 floor, 800 t/yr, 12-year life, 80% utilisation). Labour and capex are estimates, not bids.",
             fontsize=6.2, color=GREY)
    fig.tight_layout(rect=[0, 0.07, 1, 1])
    path = os.path.join(OUT, "fig_cost_stack.png")
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def fig_regional():
    regions = ["Gulf states", "North Africa", "Central Asia", "South-western US", "Australia", "Mediterranean coast"]
    columns = ["Water\nscarcity", "Electricity\nprice", "Cooling\nload", "Capex and\nfinance", "Local crop\nmarket", "Policy\nsupport"]
    # 5 = severe barrier / weak support; 1 = mild / strong
    data = np.array([
        [5, 3, 5, 4, 3, 3],
        [5, 3, 4, 3, 3, 3],
        [5, 4, 4, 4, 2, 2],
        [4, 4, 4, 3, 3, 3],
        [4, 4, 3, 3, 2, 2],
        [3, 3, 3, 3, 3, 3],
    ])
    fig, ax = plt.subplots(figsize=(9.2, 4.0), dpi=220)
    im = ax.imshow(data, cmap="YlOrRd", vmin=1, vmax=5, aspect="auto")
    ax.set_xticks(np.arange(len(columns)))
    ax.set_xticklabels(columns, fontsize=7.6)
    ax.set_yticks(np.arange(len(regions)))
    ax.set_yticklabels(regions, fontsize=8.0)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            ax.text(j, i, str(data[i, j]), ha="center", va="center", fontsize=8.0,
                    color="white" if data[i, j] >= 4 else "#1b2430")
    ax.set_xticks(np.arange(-0.5, len(columns), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(regions), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.6)
    ax.tick_params(which="minor", bottom=False, left=False)
    cbar = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cbar.set_label("Barrier intensity (1 mild, 5 severe)", fontsize=7.5)
    ax.set_title("Regional barrier profile is an analyst score, not a measured index", fontsize=10.5,
                 color=NAVY, loc="left", pad=8)
    fig.text(0.01, 0.01,
             "Scores summarise the qualitative discussion in Sections 7 and 9. They are not peer-reviewed and should not be "
             "used for project appraisal without site-specific data.",
             fontsize=6.4, color=GREY)
    fig.tight_layout(rect=[0, 0.04, 1, 1])
    path = os.path.join(OUT, "fig_regional.png")
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


if __name__ == "__main__":
    print(fig_energy())
    print(fig_cost())
    print(fig_regional())