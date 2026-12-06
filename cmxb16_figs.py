"""Generate the five exhibit figures for the BCI consumer-wellness report."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cmxb16_figs")
os.makedirs(OUT, exist_ok=True)

NAVY = "#14263B"
AMBER = "#8A4B08"
MUTED = "#5B6673"
LIGHT = "#C9CED5"
GRID = "#E3E6EA"
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.edgecolor": LIGHT,
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "figure.dpi": 170,
})


def finish(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", path)


# 1. Indexed market forecasts, 2024 = 100
fig, ax = plt.subplots(figsize=(7.1, 3.3))
years = [2024, 2026, 2028, 2030, 2032, 2034]
gvr = [100, 100 * (5594.5 / 2095.3) ** 0.5, 100 * (5594.5 / 2095.3) ** 0.75,
       100 * (5594.5 / 2095.3), None, None]
gvr_tot = [100, 100 * (6515.5 / 2435.6) ** 0.5, 100 * (6515.5 / 2435.6) ** 0.75,
          100 * (6515.5 / 2435.6), None, None]
prec = [100, 100 * (12.40 / 2.62) ** (2 / 10), 100 * (12.40 / 2.62) ** (4 / 10),
        100 * (12.40 / 2.62) ** (6 / 10), 100 * (12.40 / 2.62) ** (8 / 10),
        100 * (12.40 / 2.62)]
ax.plot(years[:4], gvr[:4], marker="o", color=NAVY, lw=2, label="Non-invasive BCI, Grand View (2024-2030)")
ax.plot(years[:4], gvr_tot[:4], marker="s", color="#4E6E8E", lw=1.6, ls="--",
        label="Total BCI, Grand View (2024-2030)")
ax.plot(years, prec, marker="^", color=AMBER, lw=2, label="Total BCI, Precedence (2024-2034)")
ax.axhline(100, color=MUTED, lw=0.8)
ax.set_xticks(years)
ax.set_ylabel("Index, 2024 = 100")
ax.set_title("Consumer-to-clinical BCI market forecasts differ by scope and horizon")
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=7, loc="upper left")
ax.text(0.99, -0.20, "Sources: Grand View Research [1][2]; Precedence Research [3]. Index is author-calculated; forecast values are as published.",
        transform=ax.transAxes, ha="right", fontsize=6.2, color=MUTED)
finish(fig, "fig1_forecast.png")

# 2. Consumer EEG headband market, two scopes
fig, ax = plt.subplots(figsize=(7.1, 3.3))
fmr_y = [2025, 2026, 2036]
fmr = [230.8, 261.0, 893.1]
dat_y = [2025, 2026, 2027, 2034]
dat = [400.0, 456.0, 519.84, 1300.78]
ax.plot(fmr_y, fmr, marker="o", color=NAVY, lw=2, label="Consumer EEG headbands, Fact.MR (2025-2036)")
ax.plot(dat_y, dat, marker="s", color=AMBER, lw=2, label="EEG headbands, DataIntelo (2025-2034)")
for x, y in zip(fmr_y, fmr):
    ax.annotate(f"${y:,.1f}m", (x, y), textcoords="offset points", xytext=(0, 7),
                ha="center", fontsize=6.6, color=NAVY)
for x, y in zip(dat_y, dat):
    ax.annotate(f"${y:,.1f}m", (x, y), textcoords="offset points", xytext=(0, -12),
                ha="center", fontsize=6.6, color=AMBER)
ax.set_xticks([2025, 2026, 2027, 2030, 2034, 2036])
ax.set_ylabel("Market value, US$ million")
ax.set_title("Consumer headband forecasts diverge by more than 70% in the 2025 base")
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=7, loc="upper left")
ax.text(0.99, -0.20, "Sources: Fact.MR [4]; DataIntelo [5]. Values are published market estimates; the two series use different scope definitions.",
        transform=ax.transAxes, ha="right", fontsize=6.2, color=MUTED)
finish(fig, "fig2_consumer.png")

# 3. Adoption barriers, UK survey
fig, ax = plt.subplots(figsize=(7.1, 3.0))
labels = ["General distrust of BCIs and vendors", "Further access to personal data",
          "Aesthetics / appearance", "Family and friend support",
          "Risk of device hacking"]
vals = [89.0, 83.0, 77.5, 75.5, 57.4]
y = range(len(labels))[::-1]
ax.barh(list(y), vals, color=[NAVY, "#2E4A68", "#4E6E8E", "#7A90A8", AMBER], height=0.62)
for yy, v in zip(y, vals):
    ax.text(v + 1.2, yy, f"{v:.1f}%", va="center", fontsize=7.2, color=NAVY)
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=7.2)
ax.set_xlim(0, 100)
ax.set_xlabel("Share of respondents rating the factor 'important' (%)")
ax.set_title("Why adults in the UK say they would not adopt a consumer BCI")
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.text(0.99, -0.24, "Source: PLOS Digital Health survey of 806 UK adults [20]. Author plotting.",
        transform=ax.transAxes, ha="right", fontsize=6.2, color=MUTED)
finish(fig, "fig3_barriers.png")

# 4. Risk heat map (author-assigned)
fig, ax = plt.subplots(figsize=(7.1, 3.9))
for i in range(1, 6):
    for j in range(1, 6):
        score = i * j
        color = "#F3E3DC" if score <= 6 else ("#F6E7C9" if score <= 12 else "#E8C9BE")
        ax.add_patch(Rectangle((i - 0.5, j - 0.5), 1, 1, facecolor=color, edgecolor="white", lw=1.2))
pts = {"R1": (4, 4), "R2": (3, 5), "R3": (4, 4), "R4": (3, 5), "R5": (4, 3),
       "R6": (3, 5), "R7": (3, 4), "R8": (3, 5), "R9": (3, 4), "R10": (4, 3),
       "R11": (4, 2), "R12": (4, 3)}
for k, (x, y) in pts.items():
    ax.text(x, y, k, ha="center", va="center", fontsize=7.4, color=NAVY, fontweight="bold")
ax.set_xlim(0.5, 5.5)
ax.set_ylim(0.5, 5.5)
ax.set_xticks(range(1, 6))
ax.set_yticks(range(1, 6))
ax.set_xlabel("Likelihood (author-assigned, 1 = rare to 5 = near-certain)")
ax.set_ylabel("Impact (author-assigned, 1 = minor to 5 = severe)")
ax.set_title("Ethical and security risk heat map, consumer non-invasive BCI")
ax.grid(False)
ax.text(0.99, -0.20, "Author-assigned assessment informed by sources [9][11][12][15][19]. Scores are judgments, not measured frequencies.",
        transform=ax.transAxes, ha="right", fontsize=6.2, color=MUTED)
finish(fig, "fig4_risk.png")

# 5. Regulatory timeline
fig, ax = plt.subplots(figsize=(7.1, 2.9))
events = [
    (2017, "FDA general-wellness\nexclusion for low-risk devices", NAVY),
    (2021, "Chile constitutional\namendment, art. 19", NAVY),
    (2024, "Colorado HB24-1058:\nneural data as sensitive data", AMBER),
    (2025, "UNESCO Recommendation\non Ethics of Neurotechnology", NAVY),
    (2025, "EU AI Act prohibitions\napply, incl. workplace emotion recognition", AMBER),
    (2026, "FDA refreshes general-wellness\nguidance (January 2026)", NAVY),
]
ax.plot([2016.5, 2026.8], [0, 0], color=LIGHT, lw=3, zorder=1)
for x, label, color in events:
    ax.scatter([x], [0], s=70, color=color, zorder=2)
    ax.text(x, 0.28, label, ha="center", va="bottom", fontsize=6.4, color=NAVY)
ax.axvline(2026.6, color=MUTED, ls=":", lw=1)
ax.text(2026.7, -0.62, "2027 horizon:\nno binding\ninternational\ninstrument", ha="left", va="top",
        fontsize=6.4, color=MUTED)
ax.set_ylim(-1.0, 1.25)
ax.set_xlim(2016, 2029)
ax.axis("off")
ax.set_title("The governance layer is fragmented and mostly not BCI-specific")
ax.text(0.99, -0.12, "Sources: FDA [16]; Chile Constitution [13]; Colorado HB24-1058 [12]; UNESCO [11]; European Commission [15].",
        transform=ax.transAxes, ha="right", fontsize=6.2, color=MUTED)
finish(fig, "fig5_timeline.png")

# 6. Neurotechnology deal flow
fig, ax = plt.subplots(figsize=(7.1, 3.0))
cats = ["2024", "2025", "2026 YTD"]
neurotech = [48, 64, 110]
bci = [3, 15, 48]
x = range(len(cats))
ax.bar([i - 0.19 for i in x], neurotech, width=0.36, color="#7A90A8", label="All neurotechnology deals")
ax.bar([i + 0.19 for i in x], bci, width=0.36, color=AMBER, label="Brain-computer / neural-interface deals")
for i, (a, b) in enumerate(zip(neurotech, bci)):
    ax.text(i - 0.19, a + 2, str(a), ha="center", fontsize=7, color=NAVY)
    ax.text(i + 0.19, b + 2, str(b), ha="center", fontsize=7, color=AMBER)
ax.set_xticks(list(x))
ax.set_xticklabels(cats)
ax.set_ylabel("Recorded deals")
ax.set_title("BCI-specific deal activity has grown faster than the wider neurotech market")
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=7)
ax.text(0.99, -0.20, "Source: NewMarketPitch [8]. 2026 is year-to-date and not annualised.",
        transform=ax.transAxes, ha="right", fontsize=6.2, color=MUTED)
finish(fig, "fig6_funding.png")