# -*- coding: utf-8 -*-
"""Generate the four report figures with matplotlib."""

import os
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "build")
os.makedirs(OUT, exist_ok=True)

NAVY = "#14213D"
NAVY2 = "#1F3A68"
ACCENT = "#B23A2E"
TEAL = "#0F6B6B"
GREY = "#5B6472"


def style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.edgecolor": "#C9D2DE",
        "axes.labelcolor": "#2B3445",
        "text.color": "#2B3445",
        "xtick.color": "#2B3445",
        "ytick.color": "#2B3445",
        "figure.dpi": 200,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "savefig.facecolor": "white",
    })


def fig_adoption():
    style()
    years = ["2023", "2024", "2025", "2026"]
    pct = [44, 62, 79, 83]
    daily = [None, None, 51, None]
    fig, ax = plt.subplots(figsize=(7.0, 3.1))
    ax.plot(years, pct, marker="o", markersize=7, linewidth=2.6, color=NAVY, label="Use at least one AI tool (all respondents)")
    for x, y in zip(years, pct):
        ax.annotate(str(y) + "%", (x, y), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=9, color=NAVY, fontweight="bold")
    ax.scatter([2], [51], color=ACCENT, s=42, zorder=5, label="Use AI tools daily (2025)")
    ax.annotate("51% daily, 2025", (2, 51), textcoords="offset points", xytext=(12, -14),
                fontsize=8, color=ACCENT)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Respondents (%)")
    ax.set_xlabel("Survey year")
    ax.grid(axis="y", color="#E3E8EF", linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower right", frameon=False, fontsize=7.8)
    fig.text(0.01, -0.06, "Sources: Stack Overflow Developer Survey 2023-2026 (S1); JetBrains State of Developer Ecosystem 2025 (S2). "
             "2026 figure covers 83% of 17,464 respondents using at least one AI tool.",
             fontsize=6.6, color=GREY)
    fig.savefig(os.path.join(OUT, "fig_adoption.png"))
    plt.close(fig)


def fig_heatmap():
    style()
    skills = [
        "AI-assisted coding and context engineering",
        "Code reading, review and verification",
        "Testing, debugging and reliability",
        "Systems design and architecture",
        "Data literacy and query work",
        "Security and secure-by-design",
        "Cloud and platform fundamentals",
        "Problem framing and requirements",
        "Communication and cross-functional work",
        "Domain and product knowledge",
        "Mathematical and algorithmic foundations",
        "Learning agility and adaptability",
        "AI governance, ethics and risk",
        "Manual implementation speed (code volume)",
    ]
    data = np.array([
        [2, 3, 4, 5, 5],
        [2, 3, 4, 5, 5],
        [2, 3, 4, 4, 5],
        [2, 3, 3, 4, 5],
        [3, 3, 4, 4, 5],
        [2, 3, 4, 4, 5],
        [2, 3, 3, 4, 4],
        [2, 3, 4, 4, 5],
        [2, 3, 4, 4, 5],
        [2, 3, 4, 4, 5],
        [3, 3, 3, 3, 4],
        [2, 3, 4, 5, 5],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
    ])
    periods = ["2022", "2023", "2024", "2025", "2026"]
    fig, ax = plt.subplots(figsize=(7.1, 4.6))
    im = ax.imshow(data, cmap="YlOrRd", vmin=1, vmax=5, aspect="auto")
    ax.set_xticks(range(5), periods)
    ax.set_yticks(range(len(skills)), skills, fontsize=7.6)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            ax.text(j, i, str(v), ha="center", va="center", fontsize=7.6,
                    color="white" if v >= 4 else "#2B3445", fontweight="bold" if v == 5 else "normal")
    ax.set_xticks(np.arange(-.5, 5, 1), minor=True)
    ax.set_yticks(np.arange(-.5, len(skills), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.4)
    ax.tick_params(which="minor", bottom=False, left=False)
    cb = fig.colorbar(im, ax=ax, fraction=0.028, pad=0.02)
    cb.set_ticks([1, 2, 3, 4, 5])
    cb.set_ticklabels(["1 falling", "2", "3", "4", "5 rising"], fontsize=7)
    cb.outline.set_visible(False)
    ax.set_xlabel("Period", labelpad=6)
    fig.text(0.01, -0.04, "Author-assigned demand index (1-5) from the cited evidence in this report; "
             "not a measured statistic. Values compare trajectories, not absolute market size.",
             fontsize=6.8, color=GREY)
    fig.savefig(os.path.join(OUT, "fig_heatmap.png"))
    plt.close(fig)


def fig_timeline():
    style()
    rows = [
        ("Nov 2022", "Tooling", "ChatGPT releases. Autocomplete and boilerplate assistance become ordinary; routine drafting tasks start to be delegated."),
        ("2022-23", "Hiring", "The junior share of developer postings falls after the release. Experience bars rise before any policy response."),
        ("2023", "Curriculum", "Copilot reaches general availability. Usage is 44% in the developer survey; CS2023 adds AI coverage and a GenAI chapter."),
        ("2024", "Evidence", "DORA documents individual productivity gains alongside slower delivery stability. Employers tighten entry requirements."),
        ("2024-25", "Skills", "Reading, verification, testing and problem framing gain relative value. Manual code volume loses value."),
        ("2025", "Adoption", "79-85% of developers use AI tools; coding agents appear; early-career employment evidence becomes public."),
        ("2025", "Curriculum", "AI literacy moves from elective to foundational. Assessment shifts toward process, review and evaluation."),
        ("2026", "Market", "83% use at least one AI tool and 26% use agents. Verification, security and governance carry a premium."),
        ("2026", "Hiring", "Fewer entry seats and more senior-heavy teams. Junior candidates are judged on judgment, not output volume."),
    ]
    fig, ax = plt.subplots(figsize=(7.2, 4.9))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, len(rows) + 0.6)
    ax.invert_yaxis()
    ax.axis("off")
    ax.plot([13, 13], [0.4, len(rows) - 0.1], color="#C9D2DE", linewidth=3, zorder=1)
    for i, (date, domain, text) in enumerate(rows):
        yy = i + 0.35
        ax.scatter(13, yy, s=120, color=[TEAL, ACCENT, NAVY2, TEAL, ACCENT, NAVY2, TEAL, ACCENT, NAVY2][i],
                   zorder=3, edgecolor="white", linewidth=1.4)
        ax.text(17, yy + 0.06, date, fontsize=9.2, fontweight="bold", color="#14213D", va="center")
        ax.text(31, yy + 0.20, domain.upper(), fontsize=6.6, fontweight="bold", color="#B23A2E", va="center")
        ax.text(31, yy - 0.20, textwrap.fill(text, 72), fontsize=7.7, color="#2B3445", va="center")
    fig.text(0.01, -0.02, "Author's synthesis of the cited sources. Entries mark evidence or practice shifts, "
             "not measured skill levels.", fontsize=6.8, color=GREY)
    fig.savefig(os.path.join(OUT, "fig_timeline.png"))
    plt.close(fig)


def fig_evidence():
    style()
    fig, ax = plt.subplots(figsize=(7.0, 3.4))
    pts = [
        ("Postings: -16.3% relative\n(junior vs senior, 12 months)", -16.3, 4.4, NAVY),
        ("Payroll: -16% relative\n(ages 22-25, exposed occupations)", -16.0, 4.0, TEAL),
        ("Payroll: about -20% for\n22-25 software developers", -20.0, 3.5, ACCENT),
        ("Vacancy study: -12.5% vs other\ncomputer/math entry roles", -12.5, 3.9, NAVY2),
        ("Employer survey: 49% say AI\nmakes it harder for juniors", 49.0, 2.2, GREY),
    ]
    for label, x, y, c in pts:
        ax.scatter(x, y, s=190, color=c, zorder=4, edgecolor="white", linewidth=1.2)
        ax.annotate(label, (x, y), textcoords="offset points", xytext=(0, 14),
                    ha="center", fontsize=6.9, color="#2B3445", linespacing=1.2)
    ax.axvline(0, color="#8A94A6", linewidth=0.9)
    ax.set_xlim(-27, 62)
    ax.set_ylim(1.2, 5.2)
    ax.set_xlabel("Estimated relative change in entry-level demand or share of respondents (different measures)")
    ax.set_ylabel("Strength of research design (analyst rating)")
    ax.grid(color="#E3E8EF", linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.text(0.01, -0.07, "Author's evidence map. Points are not directly comparable: they combine vacancy, payroll, "
             "survey and model estimates. Strength rating reflects design, sample and recency, not effect size.",
             fontsize=6.8, color=GREY)
    fig.savefig(os.path.join(OUT, "fig_evidence.png"))
    plt.close(fig)


if __name__ == "__main__":
    fig_adoption()
    fig_heatmap()
    fig_timeline()
    fig_evidence()
    print("figures written")