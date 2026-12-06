"""Generate the five exhibit PNGs for the streaming-churn insight report.
All inputs are figures reported by the named sources listed in the report bibliography.
No data is modelled in these exhibits.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = "/root/.hermes/cache/scratch/bountix-reports/figs"
os.makedirs(OUT, exist_ok=True)

NAVY = "#14263B"
AMBER = "#8A4B08"
SLATE = "#4A5A6A"
LIGHT = "#C9D2DB"
PALE = "#E8ECF0"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.2,
    "axes.edgecolor": SLATE,
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "axes.titlesize": 9.2,
    "axes.titleweight": "bold",
    "figure.dpi": 220,
})


def style(ax, ylab=None, xlab=None):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if ylab:
        ax.set_ylabel(ylab, fontsize=7.6)
    if xlab:
        ax.set_xlabel(xlab, fontsize=7.6)
    ax.grid(axis="y", color=PALE, linewidth=0.8)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 1
fig, axes = plt.subplots(1, 2, figsize=(7.15, 3.0), gridspec_kw={"width_ratios": [1.15, 1]})

ax = axes[0]
labels = ["Deloitte US\n(+$5/mo)", "Bango US\n(12 mo)", "Bango EU\n(12 mo)", "Bango Italy\n(12 mo)"]
vals = [61, 22, 42, 48]
bars = ax.bar(labels, vals, color=[NAVY, SLATE, SLATE, AMBER], width=0.68)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v}%", ha="center", fontsize=8, fontweight="bold", color=NAVY)
ax.set_ylim(0, 74)
ax.set_ylabel("% of respondents", fontsize=7.6)
style(ax, ylab="% of respondents")
ax.set_title("A. Price-triggered cancellation\n(stated intent vs. reported behaviour)", loc="left", pad=7)

ax = axes[1]
labels2 = ["Content limitation\n(Europe)", "Increasing prices\n(Europe)", "Competitive price\n(no subscription)"]
vals2 = [54, 4, 56]
bars = ax.barh(labels2[::-1], vals2[::-1], color=[AMBER, SLATE, NAVY], height=0.6)
for b, v in zip(bars, vals2[::-1]):
    ax.text(v + 1.5, b.get_y() + b.get_height() / 2, f"{v}%", va="center", fontsize=8, fontweight="bold", color=NAVY)
ax.set_xlim(0, 70)
ax.set_xlabel("% ranking the reason first", fontsize=7.6)
style(ax, xlab="% ranking the reason first")
ax.set_title("B. First-ranked reason to\nconsider unsubscribing", loc="left", pad=7)

fig.text(0.01, -0.06, "Sources: Deloitte US Digital Media Trends 2025 (n=3,575; Oct-Nov 2025); Bango Subscription Snapshot, 3Gem fieldwork 24-30 Sep 2026 (n=2,500 US adults); Bango European Subscription Wars (n=5,000 EU adults); Oliver Wyman Media Consumer Survey 2024. Panels mix stated intent with reported behaviour; bases differ and are not directly comparable.",
         fontsize=5.6, color=SLATE, ha="left", va="top")
fig.tight_layout()
save(fig, "fig1_price_vs_content.png")

# ---------------------------------------------------------------- Figure 2
fig, axes = plt.subplots(1, 2, figsize=(7.15, 2.95), gridspec_kw={"width_ratios": [1.25, 1]})

ax = axes[0]
x = [0, 1, 2]
gross = [5.0, 5.2, 5.3]
net = [2.8, 3.5, 3.1]
w = 0.36
b1 = ax.bar([i - w / 2 for i in x], gross, width=w, color=NAVY, label="Gross churn")
b2 = ax.bar([i + w / 2 for i in x], net, width=w, color=AMBER, label="Net churn (after resubscribes)")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.12, f"{b.get_height():.1f}", ha="center", fontsize=7.2, color=NAVY)
ax.set_xticks(x)
ax.set_xticklabels(["2024 year-end", "Aug 2024", "Sep 2024"], fontsize=7.4)
ax.set_ylim(0, 6.4)
ax.set_ylabel("% of prior-month subs", fontsize=7.4)
style(ax, ylab="% of prior-month subs")
ax.legend(frameon=False, fontsize=7.0, loc="upper right")
ax.set_title("A. Premium SVOD gross vs. net churn", loc="left", pad=7)

ax = axes[1]
labels = ["2024", "2025"]
growth = [12, 7]
bars = ax.bar(labels, growth, color=[SLATE, NAVY], width=0.55)
for b, v in zip(bars, growth):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"+{v}%", ha="center", fontsize=8.4, fontweight="bold", color=NAVY)
ax.set_ylim(0, 16)
ax.set_ylabel("% YoY subscriber growth", fontsize=7.6)
style(ax, ylab="% YoY subscriber growth")
ax.set_title("B. Category subscriber growth\n(premium SVOD, 9 US services)", loc="left", pad=7)

fig.text(0.01, -0.06, "Source: Antenna State of Subscriptions 2024 and 2025 year-in-review / Q1'26 reports (US-only, excludes free tiers, MVPD/telco distribution and select bundles). Weighted average churn. 2025 average 4.6%; 2025 growth +7% vs +12% in 2024.",
         fontsize=5.9, color=SLATE, ha="left", va="top")
fig.tight_layout()
save(fig, "fig2_churn.png")

# ---------------------------------------------------------------- Figure 3
fig, axes = plt.subplots(1, 2, figsize=(7.15, 2.85))

ax = axes[0]
years = ["2020", "2021", "2022", "2023"]
vals = [510, 633, 633, 481]
bars = ax.bar(years, vals, color=[LIGHT, LIGHT, LIGHT, AMBER], width=0.62)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 12, f"{v}", ha="center", fontsize=7.8, fontweight="bold", color=NAVY)
ax.set_ylim(0, 760)
ax.set_ylabel("Scripted US series", fontsize=7.6)
style(ax, ylab="Scripted US series")
ax.set_title("A. US scripted series releases", loc="left", pad=7)

ax = axes[1]
yrs = ["2022", "2024"]
v2 = [395, 279]
bars = ax.bar(yrs, v2, color=[SLATE, NAVY], width=0.5)
for b, v in zip(bars, v2):
    ax.text(b.get_x() + b.get_width() / 2, v + 8, f"{v}", ha="center", fontsize=8.4, fontweight="bold", color=NAVY)
ax.set_ylim(0, 470)
ax.set_ylabel("Original series", fontsize=7.6)
style(ax, ylab="Original series")
ax.set_title("B. Original series, four global\nstreamers (measured markets)", loc="left", pad=7)

fig.text(0.01, -0.065, "Sources: Ampere Analysis, cited in IBC (24 Jan 2024), for US scripted series; Digital i, Are You Still Watching? (2024), reported via senalnews and Advanced Television (22 May 2025), for 2022 vs 2024 original series across Netflix, Disney+, Max and Prime Video. Measured territories differ between panels.",
         fontsize=5.9, color=SLATE, ha="left", va="top")
fig.tight_layout()
save(fig, "fig3_content.png")

# ---------------------------------------------------------------- Figure 4
fig, ax = plt.subplots(figsize=(7.15, 2.7))
x = [0, 1, 2]
w = 0.26
a = [17, 18, 25]
b = [11, 10, 11]
c = [49, 51, 46]
ax.bar([i - w for i in x], a, width=w, color=AMBER, label="Cancelled, no re-subscription intended")
ax.bar(x, b, width=w, color=NAVY, label="Cancelled, intends to re-subscribe")
ax.bar([i + w for i in x], c, width=w, color=LIGHT, label="Neither subscribed nor cancelled")
for xi, vals in ((x, a), (x, b), (x, c)):
    for i, v in zip(xi, vals):
        ax.text(i + (xi.index(i) - 1) * w, v + 1.2, f"{v}", ha="center", fontsize=7.0, color=NAVY)
ax.set_xticks(x)
ax.set_xticklabels(["2021", "2022", "2023"], fontsize=8)
ax.set_ylim(0, 62)
ax.set_ylabel("% of all respondents", fontsize=7.6)
style(ax, ylab="% of all respondents")
ax.legend(frameon=False, fontsize=6.9, loc="upper center", ncol=1)
ax.set_title("UK paid streaming: cancellation incidence and return intention, prior 12 months", loc="left", pad=7)

fig.text(0.01, -0.075, "Source: Deloitte Digital Consumer Trends, UK, 2021-2023 (weighted bases 4,015 / 4,011 / 4,150 respondents aged 16-75). Categories overlap: respondents could both cancel and later re-subscribe.",
         fontsize=6.0, color=SLATE, ha="left", va="top")
fig.tight_layout()
save(fig, "fig4_uk_churn.png")

# ---------------------------------------------------------------- Figure 5
fig, ax = plt.subplots(figsize=(7.15, 2.75))
labels = ["More likely to retain if offered\nvia a lower-cost bundle",
          "Cancelled a service they wanted\nto keep (no pause / downgrade)",
          "Pay extra for features previously\nincluded (ads-free, downloads, 4K)",
          "Cancelled a subscription following\na price increase (12 months)"]
vals = [61, 40, 49, 22]
y = list(range(len(labels)))
bars = ax.barh(y, vals, color=[NAVY, AMBER, SLATE, SLATE], height=0.62)
for i, v in enumerate(vals):
    ax.text(v + 1.5, i, f"{v}%", va="center", fontsize=8.2, fontweight="bold", color=NAVY)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=7.0)
ax.invert_yaxis()
ax.set_xlim(0, 72)
ax.set_xlabel("% of U.S. adults", fontsize=7.6)
style(ax, xlab="% of U.S. adults")
ax.set_title("Retention levers and price-triggered cancellation, U.S. adults", loc="left", pad=7)

fig.text(0.01, -0.085, "Source: Bango Subscription Snapshot, conducted by 3Gem, fieldwork 24-30 Sep 2026, n=2,500 U.S. adults, released 12 Nov 2026. Self-reported; 12-month recall.",
         fontsize=6.1, color=SLATE, ha="left", va="top")
fig.tight_layout()
save(fig, "fig5_levers.png")

print("figures written:", sorted(os.listdir(OUT)))