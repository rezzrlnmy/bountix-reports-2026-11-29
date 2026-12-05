"""Generate the three original figures for the report."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = "#16324F"
TEAL = "#2E6E7E"
GREY = "#6B7C87"


def style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#B9C6CF")
    ax.spines["bottom"].set_color("#B9C6CF")
    ax.tick_params(colors=GREY, labelsize=8)
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_color("#26303A")


def fig1():
    years = ["2023", "2024", "2025"]
    vals = [350, 472, 629]
    fig, ax = plt.subplots(figsize=(7.0, 3.2), dpi=300)
    bars = ax.bar(years, vals, width=0.52, color=[TEAL, "#3E8293", NAVY])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 12, f"${v}M", ha="center",
                fontsize=8, color="#26303A")
    ax.set_ylabel("Reported network revenue (USD millions)", fontsize=8, color="#26303A")
    ax.set_ylim(0, 740)
    ax.grid(axis="y", color="#DCE3E8", linewidth=0.7)
    ax.set_axisbelow(True)
    style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "fig1_patreon.png"), transparent=False)
    plt.close(fig)


def fig2():
    names = ["YouTube", "Instagram", "TikTok", "Twitch", "Facebook", "Patreon", "Twitter/X"]
    vals = [1.80, 1.84, 1.87, 1.90, 1.94, 2.24, 2.35]
    colors_ = [TEAL] * 5 + [NAVY, "#3E4C57"]
    fig, ax = plt.subplots(figsize=(7.0, 3.2), dpi=300)
    bars = ax.barh(names[::-1], vals[::-1], color=colors_[::-1], height=0.62)
    for b, v in zip(bars, vals[::-1]):
        ax.text(v + 0.02, b.get_y() + b.get_height() / 2, f"{v:.2f}", va="center",
                fontsize=8, color="#26303A")
    ax.axvline(2.0, color="#B9C6CF", linestyle="--", linewidth=0.9)
    ax.text(2.01, -0.75, "2.00", fontsize=7, color=GREY)
    ax.set_xlabel("Estimated Pareto exponent (lower = more unequal)", fontsize=8, color="#26303A")
    ax.set_xlim(1.7, 2.45)
    ax.grid(axis="x", color="#DCE3E8", linewidth=0.7)
    ax.set_axisbelow(True)
    style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "fig2_alpha.png"))
    plt.close(fig)


def fig3():
    labels = ["Education and\nprofessional services", "Direct membership",
              "Brand advertising", "Direct licensing", "Merchandise", "Live events"]
    base = [4.30, 3.75, 2.80, 2.60, 2.25, 2.00]
    equal = [4.33, 3.67, 3.33, 2.67, 2.33, 2.00]
    y = range(len(labels))
    fig, ax = plt.subplots(figsize=(7.0, 3.4), dpi=300)
    ax.barh([i + 0.19 for i in y], base, height=0.36, color=NAVY, label="Base weights")
    ax.barh([i - 0.19 for i in y], equal, height=0.36, color="#9FB3BE",
            label="Equal weights")
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=7.2, color="#26303A")
    ax.invert_yaxis()
    ax.set_xlim(0, 5)
    ax.set_xlabel("Composite score (1 = weakest, 5 = strongest)", fontsize=8, color="#26303A")
    ax.grid(axis="x", color="#DCE3E8", linewidth=0.7)
    ax.set_axisbelow(True)
    style(ax)
    ax.legend(frameon=False, fontsize=7.2, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "fig3_scores.png"))
    plt.close(fig)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("figures written")