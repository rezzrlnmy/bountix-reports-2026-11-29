# -*- coding: utf-8 -*-
"""Generate the report's original figures."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG = os.path.join(os.path.dirname(__file__), "figures")
os.makedirs(FIG, exist_ok=True)

NAVY = "#12355b"
TEAL = "#0f6b6b"
ORANGE = "#c55a11"
GREY = "#7f7f7f"
LIGHT = "#c9d6e2"


def save(fig, name):
    path = os.path.join(FIG, name)
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


# Figure 1: internet use, 2015 vs 2023
def figure1():
    countries = ["Brazil", "India", "Kenya", "Indonesia"]
    y2015 = [58.33, 14.90, 16.59, 22.06]
    y2023 = [84.15, 60.25, 32.07, 69.21]
    x = np.arange(len(countries))
    w = 0.36
    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    b1 = ax.bar(x - w / 2, y2015, w, label="2015", color=LIGHT, edgecolor=NAVY, linewidth=0.6)
    b2 = ax.bar(x + w / 2, y2023, w, label="2023", color=NAVY)
    for bars in (b1, b2):
        for b in bars:
            ax.annotate(f"{b.get_height():.1f}", (b.get_x() + b.get_width() / 2, b.get_height()),
                        ha="center", va="bottom", fontsize=7)
    ax.set_ylabel("Population using the internet (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(countries)
    ax.set_ylim(0, 100)
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_title("Internet use rose in all four countries, but the 2023 gap remains wide", fontsize=9.5)
    return save(fig, "fig1_internet_use.png")


# Figure 2: mobile vs fixed broadband per 100, 2023
def figure2():
    countries = ["Brazil", "India", "Kenya", "Indonesia"]
    mobile = [101.02, 80.56, 120.61, 125.24]
    fixed = [22.4, 2.7, 2.4, 4.8]
    x = np.arange(len(countries))
    w = 0.36
    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    b1 = ax.bar(x - w / 2, mobile, w, label="Mobile subscriptions per 100", color=TEAL)
    b2 = ax.bar(x + w / 2, fixed, w, label="Fixed broadband subscriptions per 100 (est.)", color=ORANGE)
    for bars in (b1, b2):
        for b in bars:
            ax.annotate(f"{b.get_height():.1f}", (b.get_x() + b.get_width() / 2, b.get_height()),
                        ha="center", va="bottom", fontsize=7)
    ax.set_ylabel("Subscriptions per 100 people, 2023")
    ax.set_xticks(x)
    ax.set_xticklabels(countries)
    ax.set_ylim(0, 145)
    ax.legend(frameon=False, fontsize=7.6, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_title("Mobile reach exceeds fixed-broadband reach in all four cases", fontsize=9.5)
    return save(fig, "fig2_broadband.png")


# Figure 3: telehealth retention, high-risk US veterans (comparator only)
def figure3():
    labels = ["Became a regular\ntelehealth user\n(2020-21)", "Continued as a\nregular user\n(year 2)",
              "Retention of new\nusers, year 2", "Retention of new\nvideo/secure-messaging\nusers, year 2"]
    values = [92.7, 83.4, 38.2, 81.7]
    colors = [NAVY, TEAL, ORANGE, GREY]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    bars = ax.bar(range(len(values)), values, color=colors, width=0.62)
    for b, v in zip(bars, values):
        ax.annotate(f"{v:.1f}%", (b.get_x() + b.get_width() / 2, b.get_height()),
                    ha="center", va="bottom", fontsize=8)
    ax.set_xticks(range(len(values)))
    ax.set_xticklabels(labels, fontsize=7.2)
    ax.set_ylabel("Percent")
    ax.set_ylim(0, 105)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_title("Retention is high for continuing users but much lower for new users", fontsize=9.5)
    return save(fig, "fig3_retention.png")


# Figure 4: cross-case barrier matrix (author's thematic assessment)
def figure4():
    barriers = ["Infrastructure", "Affordability", "Digital literacy", "Cultural trust"]
    countries = ["Brazil", "India", "Kenya", "Indonesia"]
    # 1 = low constraint, 5 = high constraint; author assessment from cited sources
    data = np.array([
        [2, 4, 5, 3],   # Brazil
        [4, 4, 4, 3],   # India
        [5, 5, 4, 4],   # Kenya
        [4, 4, 4, 4],   # Indonesia
    ])
    fig, ax = plt.subplots(figsize=(6.8, 3.0))
    im = ax.imshow(data, cmap="YlOrRd", vmin=1, vmax=5, aspect="auto")
    ax.set_xticks(range(len(barriers)))
    ax.set_xticklabels(barriers, fontsize=8)
    ax.set_yticks(range(len(countries)))
    ax.set_yticklabels(countries, fontsize=8.5)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            ax.text(j, i, f"{data[i, j]}", ha="center", va="center", fontsize=9,
                    color="black" if data[i, j] < 4 else "white")
    ax.set_title("Relative constraint by barrier (1 = low, 5 = high; author's assessment)", fontsize=9)
    fig.colorbar(im, ax=ax, shrink=0.8, label="Constraint rating")
    return save(fig, "fig4_barriers.png")


if __name__ == "__main__":
    print(figure1())
    print(figure2())
    print(figure3())
    print(figure4())
