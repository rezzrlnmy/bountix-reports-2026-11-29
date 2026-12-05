#!/usr/bin/env python3
"""Figures for the Bountix second-life battery report (cmxahvzwi00cso30xoo7qx28w)."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = os.path.dirname(os.path.abspath(__file__))

NAVY = "#12314f"
TEAL = "#0f6b6c"
SAND = "#e8dccb"
GREY = "#5b6770"
LIGHT = "#dbe4ea"


def _style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#b9c4cc")
    ax.spines["bottom"].set_color("#b9c4cc")
    ax.tick_params(colors=GREY, labelsize=8)
    ax.grid(axis="y", color="#e3e8eb", linewidth=0.7)
    ax.set_axisbelow(True)


def fig1_degradation():
    fig, ax = plt.subplots(figsize=(7.2, 3.15), dpi=220)
    x = list(range(0, 2101, 25))
    y = [100 - 20 * (i / 1500.0) for i in x]
    ax.axhspan(70, 80, color=SAND, alpha=0.85, zorder=0)
    ax.axhspan(0, 70, color=LIGHT, alpha=0.7, zorder=0)
    ax.plot(x, y, color=NAVY, linewidth=2.0, zorder=3)
    ax.axhline(80, color=TEAL, linewidth=1.2, linestyle="--")
    ax.axhline(70, color=TEAL, linewidth=1.2, linestyle="--")
    ax.text(1880, 80.8, "EV end-of-life threshold (80% nominal)", ha="right", va="bottom", fontsize=7.2, color=TEAL)
    ax.text(1880, 71.0, "Second-life minimum (70% nominal)", ha="right", va="bottom", fontsize=7.2, color=TEAL)
    ax.text(150, 88, "EV service window", fontsize=7.6, color=GREY)
    ax.text(150, 62, "Below second-life minimum: recycle", fontsize=7.6, color=GREY)
    ax.set_xlim(0, 2100)
    ax.set_ylim(55, 105)
    ax.set_xlabel("Equivalent full cycles (illustrative)", fontsize=8, color=GREY)
    ax.set_ylabel("Capacity retention (% of nominal)", fontsize=8, color=GREY)
    ax.set_title("Capacity retention and the two thresholds that route a pack",
                 fontsize=9.5, color=NAVY, loc="left", pad=8)
    _style(ax)
    fig.tight_layout()
    path = os.path.join(OUT, "blx_fig1_degradation.png")
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def fig2_cost_stack():
    labels = ["Low acquisition\n($3/kWh)", "Mid acquisition\n($30/kWh)", "High acquisition\n($70/kWh)"]
    repurpose = [12, 12, 12]
    acquire = [3, 30, 70]
    asm_low = [127, 127, 127]
    asm_high = [144, 144, 144]
    x = range(len(labels))
    fig, ax = plt.subplots(figsize=(7.2, 3.0), dpi=220)
    b1 = ax.bar(x, repurpose, 0.52, color=TEAL, label="Repurposing ($12/kWh)")
    b2 = ax.bar(x, acquire, 0.52, bottom=repurpose, color="#7fa8b8", label="Acquisition of used packs")
    b3 = ax.bar(x, asm_low, 0.52, bottom=[r + a for r, a in zip(repurpose, acquire)],
                color=SAND, edgecolor="#b9a98f", linewidth=0.6, label="Assembly, low ($127/kWh)")
    b4 = ax.bar(x, [h - l for l, h in zip(asm_low, asm_high)], 0.52,
                bottom=[r + a + l for r, a, l in zip(repurpose, acquire, asm_low)],
                color="white", edgecolor="#b9a98f", linewidth=0.6, label="Assembly, high ($144/kWh)")
    for i, (a, lo, hi) in enumerate(zip(acquire, [r + a + l for r, a, l in zip(repurpose, acquire, asm_low)],
                                       [r + a + h for r, a, h in zip(repurpose, acquire, asm_high)])):
        ax.text(i, hi + 18, f"${lo:.0f}-{hi:.0f}\n$/kWh", ha="center", fontsize=7.2, color=NAVY)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=7.6, color=GREY)
    ax.set_ylabel("Cost per kWh of BESS capacity (US$)", fontsize=8, color=GREY)
    ax.set_ylim(0, 290)
    ax.set_title("Illustrative battery cost stack for a 10 MWh system (author's arithmetic)",
                 fontsize=9.5, color=NAVY, loc="left", pad=8)
    ax.legend(fontsize=6.8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2)
    _style(ax)
    fig.tight_layout()
    path = os.path.join(OUT, "blx_fig2_cost_stack.png")
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def _crf(r, n):
    return r * (1 + r) ** n / ((1 + r) ** n - 1)


def fig3_lcos():
    lives = [8, 10, 12, 15]
    E = 10000.0
    cycles, dod, rte = 350, 0.90, 0.85
    throughput = E * cycles * dod * rte / 1e6  # GWh/yr
    oem = 8 * 2500  # $/yr fixed O&M
    rows = {}
    for acq in (3, 30, 70):
        vals = []
        for n in lives:
            capex = (acq + 12 + 138.5) * E
            annual = capex * _crf(0.07, n) + oem
            vals.append(annual / throughput / 1000.0)
        rows[acq] = vals
    fig, ax = plt.subplots(figsize=(7.2, 3.0), dpi=220)
    for acq, color, marker in ((3, TEAL, "o"), (30, "#7fa8b8", "s"), (70, NAVY, "^")):
        ax.plot(lives, rows[acq], marker=marker, linewidth=1.9, color=color,
                label=f"Acquisition ${acq}/kWh")
    ax.axhline(211, color=GREY, linewidth=1.1, linestyle=":")
    ax.text(8.05, 218, "New BESS benchmark, 211 $/MWh [17]", fontsize=6.9, color=GREY)
    ax.set_xlabel("Remaining second-life life (years)", fontsize=8, color=GREY)
    ax.set_ylabel("Screening LCOS (US$/MWh)", fontsize=8, color=GREY)
    ax.set_xticks(lives)
    ax.set_ylim(0, 330)
    ax.set_title("Screening LCOS sensitivity to remaining life and acquisition price",
                 fontsize=9.5, color=NAVY, loc="left", pad=8)
    ax.legend(fontsize=7.2, frameon=False, loc="upper left")
    _style(ax)
    fig.tight_layout()
    path = os.path.join(OUT, "blx_fig3_lcos.png")
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


if __name__ == "__main__":
    for f in (fig1_degradation, fig2_cost_stack, fig3_lcos):
        print(f(), os.path.getsize(f()))