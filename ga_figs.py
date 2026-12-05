# -*- coding: utf-8 -*-
"""Generate the three data figures for the creative-agency AI report."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = "#14213D"
TEAL = "#0F6B6B"
ACCENT = "#B23A2E"
GREY = "#5B6472"
LIGHT = "#EEF2F7"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.edgecolor": "#C9D2DE",
    "axes.linewidth": 0.8,
    "axes.labelcolor": "#2B3445",
    "text.color": "#1B1B1B",
    "xtick.color": GREY,
    "ytick.color": GREY,
})


def save(fig, name):
    path = os.path.join(HERE, name)
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", path)


# ---------------------------------------------------------------- Figure 1
def fig1():
    labels = ["Early 2022", "Early 2025"]
    vals = [29.0, 25.5]
    fig, ax = plt.subplots(figsize=(6.6, 3.1))
    bars = ax.bar(labels, vals, width=0.42, color=[NAVY, TEAL])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.55, f"{v:.1f}%", ha="center",
                va="bottom", fontsize=10, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 35)
    ax.set_ylabel("Share of listed tasks\nthat are AI-exposed", fontsize=8.2)
    ax.set_title("AI-exposed tasks in job postings, United States, 2022-2025", fontsize=10.5,
                 fontweight="bold", color=NAVY, loc="left", pad=8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#E3E8EE", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.annotate("", xy=(1, 26.3), xytext=(0, 29.8),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=1.2))
    ax.text(0.5, 31.4, "-3.5 pp", ha="center", fontsize=9, color=ACCENT, fontweight="bold")
    fig.text(0.01, -0.06,
             "Source: Revelio Labs, AI labour-market analysis (2025). Estimates from AI-exposure taxonomy; "
             "not a measure of AI use.",
             fontsize=6.6, color=GREY, ha="left")
    save(fig, "ga_fig1_exposed_tasks.png")


# ---------------------------------------------------------------- Figure 2
def fig2():
    labels = ["Creative\nprofessionals\n(at work)", "In-house agency\nleaders", "Agencies\noverall", "US senior\nagency leaders"]
    vals = [83.0, 78.0, 97.7, 100.0]
    cols = [TEAL, NAVY, "#3E5C8A", ACCENT]
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    bars = ax.bar(labels, vals, width=0.58, color=cols)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.8, f"{v:.1f}%", ha="center",
                fontsize=9.5, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 118)
    ax.set_ylabel("Share reporting generative-AI use (%)", fontsize=8.2)
    ax.set_title("Generative-AI use reported by different creative labour markets", fontsize=10.5,
                 fontweight="bold", color=NAVY, loc="left", pad=8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#E3E8EE", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=7.4)
    fig.text(0.01, -0.08,
             "Sources: Adobe (2024); IHALC & Adobe (2024); Basis Technologies (2025); Sunup (2025). "
             "Samples, countries and survey modes differ; the bars are not a single weighted estimate.",
             fontsize=6.4, color=GREY, ha="left")
    save(fig, "ga_fig2_adoption.png")


# ---------------------------------------------------------------- Figure 3
def fig3():
    labels = ["All IPA\nmember agencies", "Media agencies", "Creative and other\nnon-media agencies",
              "Full-time\nstaff", "Part-time\nstaff", "Staff aged\n25 and under"]
    vals = [-6.8, 2.4, -14.3, -6.7, -9.0, -19.2]
    cols = [NAVY, TEAL, ACCENT, "#3E5C8A", "#6E86A8", "#8C2A22"]
    fig, ax = plt.subplots(figsize=(6.9, 3.2))
    bars = ax.bar(labels, vals, width=0.62, color=cols)
    ax.axhline(0, color="#8A94A0", linewidth=0.9)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + (1.1 if v >= 0 else -2.4), f"{v:+.1f}%",
                ha="center", fontsize=8.8, fontweight="bold",
                color=NAVY if v >= 0 else ACCENT)
    ax.set_ylim(-25, 10)
    ax.set_ylabel("Change in employment, 2024 to 2025 (%)", fontsize=8.2)
    ax.set_title("IPA member agency employment, 2024-2025", fontsize=10.5,
                 fontweight="bold", color=NAVY, loc="left", pad=8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#E3E8EE", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=7.2)
    fig.text(0.01, -0.08,
             "Source: IPA Agency Census 2025 (data as at 1 September 2025). Percentages are year-on-year changes in "
             "reported headcount.",
             fontsize=6.6, color=GREY, ha="left")
    save(fig, "ga_fig3_ipa.png")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()