# -*- coding: utf-8 -*-
"""Generate the four charts used in the green ammonia report."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import bnd_data as d

OUT = os.path.dirname(os.path.abspath(__file__))
NAVY = "#14263B"
AMBER = "#B26B0A"
MUTED = "#5B6673"
LIGHT = "#C9CED5"
plt.rcParams.update({"font.size": 7.4, "font.family": "DejaVu Sans",
                    "axes.edgecolor": "#C9CED5", "axes.linewidth": 0.6})


def fig_cost_curve():
    xs = [x for x in range(20, 101, 5)]
    fig, ax = plt.subplots(figsize=(6.9, 2.9), dpi=300)
    for cap, lab, col in [(1400, "CAPEX 1,400/kW", "#2F6E8F"),
                         (2000, "CAPEX 2,000/kW (base)", NAVY),
                         (2600, "CAPEX 2,600/kW", AMBER)]:
        ys = [d.lcao(x, cap, 0.60, 0.64, 50, 65) for x in xs]
        ax.plot(xs, ys, label=lab, color=col, lw=1.5)
    ax.axhline(490, color=MUTED, ls="--", lw=1.0)
    ax.text(97, 505, "Conventional ammonia, CFR NW Europe USD 490/t (Platts via 2026 press reporting)",
            ha="right", fontsize=6.1, color=MUTED)
    ax.set_xlabel("Electricity price (USD/MWh)")
    ax.set_ylabel("LCOA (USD per tonne NH3)")
    ax.set_title("LCOA is an electricity-price function; CAPEX sets the spread", loc="left", fontsize=8.2, color=NAVY)
    ax.grid(color="#E6E8EB", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=6.6, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_cost_curve.png"))
    plt.close(fig)


def fig_hubs():
    rows = d.hub_rows()
    labels = [r[0] for r in rows]
    vals = [float(r[6].replace("$", "").replace(",", "")) for r in rows]
    fig, ax = plt.subplots(figsize=(6.9, 2.7), dpi=300)
    bars = ax.bar(labels, vals, color=["#2F6E8F"] * len(vals), width=0.62)
    bars[vals.index(max(vals))].set_color(AMBER)
    ax.axhline(728, color=MUTED, ls="--", lw=1.0)
    ax.text(len(vals) - 0.4, 745, "Yanbu base case USD 728/t", ha="right", fontsize=6.2, color=MUTED)
    ax.set_ylabel("LCOA (USD/t)")
    ax.set_title("Hub spread is driven by electricity price and capital cost", loc="left", fontsize=8.2, color=NAVY)
    ax.grid(axis="y", color="#E6E8EB", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xticklabels(labels, rotation=38, ha="right", fontsize=6.4)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_hubs.png"))
    plt.close(fig)


def fig_routes():
    rows = d.route_rows()
    labels = [r[0] for r in rows]
    vals = [float(r[7].replace("$", "").replace(",", "")) for r in rows]
    km = [float(r[4].replace(",", "")) for r in rows]
    fig, ax = plt.subplots(figsize=(6.9, 2.9), dpi=300)
    cols = [AMBER if "Suez" in r[8] else "#2F6E8F" for r in rows]
    ax.bar(labels, vals, color=cols, width=0.66)
    for x, v, k in zip(range(len(vals)), vals, km):
        ax.text(x, v + 1.5, f"{k/1000:.1f}k", ha="center", fontsize=5.4, color=MUTED, rotation=90)
    ax.set_ylabel("Freight (USD/t of NH3)")
    ax.set_xlabel("Route (amber = Suez-bound; label above bar = sea distance, thousand km)")
    ax.set_title("Freight is a small but non-zero adder; Suez toll dominates short-haul sails",
                 loc="left", fontsize=8.2, color=NAVY)
    ax.grid(axis="y", color="#E6E8EB", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xticklabels(labels, rotation=40, ha="right", fontsize=6.4)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_routes.png"))
    plt.close(fig)


def fig_trajectory():
    yrs = list(range(2025, 2036))
    low = [d.trajectory(y, "low") for y in yrs]
    base = [d.trajectory(y, "base") for y in yrs]
    high = [d.trajectory(y, "high") for y in yrs]
    fig, ax = plt.subplots(figsize=(6.9, 2.8), dpi=300)
    ax.plot(yrs, low, color="#2F6E8F", lw=1.6, label="Low: all-announced CAPEX, best resources")
    ax.plot(yrs, base, color=NAVY, lw=2.0, label="Base: FID pipeline, 55% load")
    ax.plot(yrs, high, color=AMBER, lw=1.6, ls="--", label="High: FID slips, high-cost sites")
    ax.axhline(490, color=MUTED, lw=1.0, ls=":")
    ax.text(2025.2, 502, "Conventional ammonia USD 490/t", fontsize=6.1, color=MUTED)
    ax.set_ylabel("LCOA (USD/t)")
    ax.set_xlabel("Year")
    ax.set_title("Base case crosses the fossil benchmark near 2032-2034 on best sites only",
                 loc="left", fontsize=8.2, color=NAVY)
    ax.grid(color="#E6E8EB", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=6.4, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_trajectory.png"))
    plt.close(fig)


if __name__ == "__main__":
    fig_cost_curve(); fig_hubs(); fig_routes(); fig_trajectory()
    print("figures written")
