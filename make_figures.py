"""Seven sourced figures + supplementary PNG chart pack for the Bountix report."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
os.makedirs(ASSETS, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "axes.edgecolor": "#4a4a4a",
    "axes.linewidth": 0.8,
    "figure.dpi": 200,
    "savefig.bbox": "tight",
})

NAVY = "#1f3b73"
TEAL = "#0f8b8d"
ORANGE = "#d1495b"
GOLD = "#e0a526"
GREY = "#7a7a7a"
LIGHT = "#d9e2f3"


def footer(fig, text):
    fig.text(0.01, -0.02, text, ha="left", va="top", fontsize=7.2, color="#333333", wrap=True)


def save(fig, name):
    path = os.path.join(ASSETS, name)
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return path


def style(ax, ylab, xlab="Year"):
    ax.set_ylabel(ylab, fontsize=9.5)
    ax.set_xlabel(xlab, fontsize=9.5)
    ax.grid(axis="y", color="#cccccc", linewidth=0.6, alpha=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# ---------------------------------------------------------------- Figure 1
def fig1():
    years = ["2023", "2024", "2025"]
    additions = [42, 77.1, 108]
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    bars = ax.bar(years, additions, color=[NAVY, TEAL, GOLD], width=0.55)
    bars[1].set_hatch("//")
    bars[1].set_edgecolor("white")
    for b, v in zip(bars, additions):
        ax.text(b.get_x() + b.get_width() / 2, v + 2.5, f"{v:,.1f} GW",
                ha="center", fontsize=9.5, fontweight="bold")
    ax.set_ylim(0, 125)
    style(ax, "New battery storage capacity added (GW per year)", "Calendar year")
    ax.set_title("Figure 1. Global battery storage capacity additions, 2023–2025")
    ax.text(0.0, 1.02, "Total additions (utility-scale + behind-the-meter)", transform=ax.transAxes,
            fontsize=8.6, color="#333333")
    footer(fig, "Source: IEA (2024) for 2023 (42 GW); IEA (2026) for 2025 (108 GW, +40% y/y). "
                "2024 (77.1 GW) is derived as 108 / 1.40 and is hatched; it is not an IEA-published figure. "
                "Units: gigawatts (GW) of power capacity. Date range: calendar years 2023–2025.")
    return save(fig, "fig1_global_additions.png")


# ---------------------------------------------------------------- Figure 2
def fig2():
    years = ["2023", "2024"]
    installed = [66.7, 104.1]          # thousand residential systems
    cumulative = [219.0, 333.0]        # thousand cumulative systems
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    x = np.arange(len(years))
    w = 0.36
    b1 = ax.bar(x - w / 2, installed, w, label="Residential systems installed in year", color=NAVY)
    b2 = ax.bar(x + w / 2, cumulative, w, label="Cumulative residential systems in operation", color=LIGHT,
                edgecolor=NAVY, linewidth=0.8)
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 6, f"{b.get_height():,.0f}k",
                    ha="center", fontsize=9)
    ax.set_xticks(x, years)
    ax.set_ylim(0, 390)
    style(ax, "Number of residential battery systems (thousands)", "Year")
    ax.set_title("Figure 2. United States: residential battery systems installed and in operation, 2023–2024")
    ax.legend(frameon=False, fontsize=8.4, loc="upper left")
    ax.text(0.0, 1.02, "Residential = behind-the-meter household systems; 2024 total BESS installations were 104,800",
            transform=ax.transAxes, fontsize=8.4, color="#333333")
    footer(fig, "Sources: NREL (2024), Spring 2024 Solar Industry Update (2023: 66,700 residential of 67,700 total; "
                "219,000 cumulative, 215,005 residential); EIA (2025), 2025 Battery Storage Figures "
                "(2024: 104,100 residential of 104,800 total; 333,000 cumulative, 29.3 GWac / 74.7 GWh). "
                "Units: thousands of systems. Date range: year-end 2023 and 2024.")
    return save(fig, "fig2_us_systems.png")


# ---------------------------------------------------------------- Figure 3
def fig3():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9))
    ax = axes[0]
    labels = ["2023", "2024"]
    vals = [4.2, 5.9]
    bars = ax.bar(labels, vals, color=[GREY, NAVY], width=0.5)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.12, f"{v:.1f}%", ha="center", fontsize=9.5, fontweight="bold")
    ax.set_ylim(0, 7.4)
    style(ax, "Share of residential solar systems with a battery (%)", "Year")
    ax.set_title("US national (EIA-861)", fontsize=10.5)

    ax = axes[1]
    labels = ["Pre-2023\n(NEM 2.0)", "Oct 2023\n(NEM 3.0 begins)", "Apr 2024", "2024\n(average)"]
    vals = [10, 20, 50, 60]
    bars = ax.bar(labels, vals, color=[GREY, GOLD, ORANGE, TEAL], width=0.6)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v}%", ha="center", fontsize=8.8)
    ax.set_ylim(0, 72)
    style(ax, "Storage attachment rate on new residential PV (%)", "Interconnection period")
    ax.set_title("California (NBT)", fontsize=10.5)
    fig.suptitle("Figure 3. Residential solar-to-battery attachment, United States and California, 2023–2024",
                 fontsize=11.5, fontweight="bold", y=1.04)
    footer(fig, "Sources: HyreSolar (2026) analysis of EIA Form EIA-861 (297,550 of 5,077,543 residential solar systems paired, "
                "5.9%, end-2024; 190,224 of 4,529,000, 4.2%, end-2023); LBNL (2024) technical brief and EIA data reported by "
                "PV Magazine (2024) for California (10% under NEM 2.0, ~20% Oct 2023, >50% Apr 2024, ~60% average 2024). "
                "Units: percent of new or stock residential PV systems paired with a battery. "
                "Date range: year-end 2023–2024 (California: Oct 2023–Apr 2024).")
    return save(fig, "fig3_attachment.png")


# ---------------------------------------------------------------- Figure 4
def fig4():
    years = ["2021", "2022", "2023", "2024", "2025"]
    units = [344175, 564787, 1173959, 1751007, 2318094]
    gwh = [3.8, 6.4, 12.6, 18.8, 25.6]
    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    x = np.arange(len(years))
    bars = ax.bar(x, units, color=[LIGHT, LIGHT, NAVY, NAVY, TEAL], width=0.58)
    for b, v in zip(bars, units):
        ax.text(b.get_x() + b.get_width() / 2, v + 45000, f"{v/1e6:.2f}m", ha="center", fontsize=8.6)
    ax.set_xticks(x, years)
    ax.set_ylim(0, 2900000)
    style(ax, "Cumulative home battery units in operation (units)", "Year end")
    ax2 = ax.twinx()
    ax2.plot(x, gwh, color=ORANGE, marker="o", linewidth=2.2, label="Usable energy (GWh)")
    for xi, v in zip(x, gwh):
        ax2.text(xi + 0.08, v + 0.9, f"{v:.1f}", color=ORANGE, fontsize=8.8)
    ax2.set_ylabel("Usable energy (GWh)", fontsize=9.5, color=ORANGE)
    ax2.tick_params(axis="y", colors=ORANGE)
    ax2.set_ylim(0, 32)
    for s in ("top",):
        ax2.spines[s].set_visible(False)
    ax.set_title("Figure 4. Germany: cumulative home battery units and usable energy, 2021–2025")
    ax.text(0.0, 1.02, "BNetzA Marktstammdatenregister year-end stock; plants under 30 kWh usable classified as home batteries",
            transform=ax.transAxes, fontsize=8.3, color="#333333")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, ["Cumulative units (bars, left axis)"] + l2, frameon=False, fontsize=8.4, loc="upper left")
    footer(fig, "Source: Bundesnetzagentur Marktstammdatenregister, via Solar Analytica (2026) full-data export of 22 November 2026 "
                "(year-end series) and BSW-Solar (2025) fact sheet (2024: 580,000 new home systems, 1.8 million cumulative, "
                "8.5 kWh average, 4.9 GWh new, 15.4 GWh cumulative home storage). "
                "Units: units and gigawatt-hours of usable energy. Date range: 31 December 2021–2025.")
    return save(fig, "fig4_germany.png")


# ---------------------------------------------------------------- Figure 5
def fig5():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 4.0))
    ax = axes[0]
    labels = ["End-2024\nstock", "H2 2025\nnew sales", "End-2025\nstock"]
    vals = [185.8, 183.2, 454.5]
    bars = ax.bar(labels, vals, color=[GREY, ORANGE, NAVY], width=0.55)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 9, f"{v:,.1f}k", ha="center", fontsize=9)
    ax.set_ylim(0, 530)
    style(ax, "Battery units (thousands)", "Period")
    ax.set_title("Australia: sales and stock", fontsize=10.5)

    ax = axes[1]
    labels = ["2025\n(1 Jul–31 Dec)", "2026\n(year to date)"]
    systems = [207.6, 375.0]
    gwh = [46.36, 81.11]
    x = np.arange(2)
    w = 0.36
    b1 = ax.bar(x - w / 2, systems, w, color=NAVY, label="Validated solar battery systems")
    ax2 = ax.twinx()
    b2 = ax2.bar(x + w / 2, gwh, w, color=GOLD, label="Usable capacity (GWh)")
    for b, v in zip(b1, systems):
        ax.text(b.get_x() + b.get_width() / 2, v + 8, f"{v:,.1f}k", ha="center", fontsize=8.8)
    for b, v in zip(b2, gwh):
        ax2.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.1f}", ha="center", fontsize=8.8, color="#8a5a00")
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 450)
    ax2.set_ylim(0, 100)
    style(ax, "Systems (thousands)", "Period")
    ax2.set_ylabel("Usable capacity (GWh)", fontsize=9.5, color="#8a5a00")
    ax2.tick_params(axis="y", colors="#8a5a00")
    ax.set_title("Australia: validated CER installations", fontsize=10.5)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7.6, loc="upper left")
    fig.suptitle("Figure 5. Australia: battery unit sales, installed stock and validated capacity, 2024–2026",
                 fontsize=11.3, fontweight="bold", y=1.03)
    footer(fig, "Sources: Clean Energy Council/SunWiz (2026) Rooftop solar and storage report (H2 2025: 183,245 units sold, 4x prior year; "
                "stock 185,798 at end-2024 and 454,473 at end-2025); Clean Energy Regulator (2026) small-scale installation postcode data "
                "(207,606 systems / 46.36 GWh from 1 Jul 2025; 375,043 systems / 81.11 GWh in 2026 to date). "
                "Units: thousands of systems, thousands of units, GWh usable. Date ranges as labelled; 2026 is year-to-date.")
    return save(fig, "fig5_australia.png")


# ---------------------------------------------------------------- Figure 6
def fig6():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9))
    ax = axes[0]
    labels = ["FY2021", "FY2025"]
    units = [133.8, 154.0]
    gwh = [0.97, 1.55]
    x = np.arange(2)
    w = 0.36
    b1 = ax.bar(x - w / 2, units, w, color=NAVY, label="Systems shipped (thousand)")
    ax2 = ax.twinx()
    b2 = ax2.bar(x + w / 2, gwh, w, color=TEAL, label="Capacity shipped (GWh)")
    for b, v in zip(b1, units):
        ax.text(b.get_x() + b.get_width() / 2, v + 3, f"{v:,.1f}k", ha="center", fontsize=8.8)
    for b, v in zip(b2, gwh):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.05, f"{v:.2f}", ha="center", fontsize=8.8, color="#0b5f61")
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 195)
    ax2.set_ylim(0, 2.1)
    style(ax, "Systems shipped (thousand)", "Fiscal year")
    ax2.set_ylabel("Capacity shipped (GWh)", fontsize=9.5, color="#0b5f61")
    ax2.tick_params(axis="y", colors="#0b5f61")
    ax.set_title("Annual shipments (JEMA, 14 firms)", fontsize=10.5)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7.6, loc="upper left")

    ax = axes[1]
    labels = ["FY2021\ncumulative", "FY2025\ncumulative"]
    units = [624.6, 1136.1]
    gwh = [4.43, 9.57]
    x = np.arange(2)
    w = 0.36
    b1 = ax.bar(x - w / 2, units, w, color=LIGHT, edgecolor=NAVY, label="Cumulative systems (thousand)")
    ax2 = ax.twinx()
    b2 = ax2.bar(x + w / 2, gwh, w, color=GOLD, label="Cumulative capacity (GWh)")
    for b, v in zip(b1, units):
        ax.text(b.get_x() + b.get_width() / 2, v + 25, f"{v:,.1f}k", ha="center", fontsize=8.8)
    for b, v in zip(b2, gwh):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.25, f"{v:.2f}", ha="center", fontsize=8.8, color="#8a5a00")
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 1400)
    ax2.set_ylim(0, 12)
    style(ax, "Cumulative systems (thousand)", "Fiscal year")
    ax2.set_ylabel("Cumulative capacity (GWh)", fontsize=9.5, color="#8a5a00")
    ax2.tick_params(axis="y", colors="#8a5a00")
    ax.set_title("Cumulative shipments (JEMA)", fontsize=10.5)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7.6, loc="upper left")
    fig.suptitle("Figure 6. Japan: stationary lithium-ion battery system shipments, FY2021 and FY2025",
                 fontsize=11.2, fontweight="bold", y=1.04)
    footer(fig, "Sources: IEA-PVPS (2022) Country Report Japan (FY2021: 133,759 systems / 972,355 kWh; cumulative 624,551 / 4,425,845 kWh, JEMA); "
                "JEMA statistics via Olmack (2026) (FY2025: 154,000 systems / 1.55 GWh; cumulative 1,136,132 / 9.57 GWh). "
                "JEMA covers grid-connected stationary lithium-ion systems from 14 manufacturers; small commercial units are included. "
                "Units: thousands of systems and GWh. Date range: FY2021 (Apr 2021–Mar 2022) and FY2025 (Apr 2025–Mar 2026).")
    return save(fig, "fig6_japan.png")


# ---------------------------------------------------------------- Figure 7
def fig7():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.9))
    ax = axes[0]
    years = ["2020", "2021", "2022", "2023", "2024", "2025"]
    prices = [137, 132, 151, 139, 115, 108]
    ax.plot(years, prices, color=NAVY, marker="o", linewidth=2.2)
    for xi, v in zip(years, prices):
        ax.text(xi, v + 6, f"{v}", ha="center", fontsize=8.6)
    ax.axhline(70, color=ORANGE, linestyle="--", linewidth=1.6)
    ax.text(5.05, 74, "2025 stationary segment: 70", color=ORANGE, fontsize=8.2, ha="right")
    ax.set_ylim(50, 180)
    style(ax, "Average pack price (US$/kWh)", "Year")
    ax.set_title("Global lithium-ion pack price", fontsize=10.5)

    ax = axes[1]
    labels = ["Pack\n(2025)", "Installed\nUS residential\n(H1 2026)"]
    vals = [108, 1159]
    bars = ax.bar(labels, vals, color=[TEAL, ORANGE], width=0.5)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 35, f"{v:,}", ha="center", fontsize=9.5, fontweight="bold")
    ax.set_ylim(0, 1350)
    style(ax, "Cost (US$/kWh of usable capacity)", "Product basis")
    ax.set_title("Pack vs installed cost, United States", fontsize=10.5)
    fig.suptitle("Figure 7. Lithium-ion pack prices and the installed-cost premium, 2020–2026",
                 fontsize=11.3, fontweight="bold", y=1.04)
    footer(fig, "Sources: BNEF (2025) Lithium-Ion Battery Price Survey via Solar Reviews (2026) for 2020–2025 pack prices "
                "(137, 132, 151, 139, 115, 108) and the 70 stationary-segment figure for 2025; EnergySage quotes reported by "
                "Solar Reviews (2026) for US residential installed cost of 1,159/kWh in H1 2026 (13.5 kWh system at 15,647). "
                "Units: US dollars per kilowatt-hour. Date range: 2020–2026.")
    return save(fig, "fig7_prices.png")


FIGURES = [fig1, fig2, fig3, fig4, fig5, fig6, fig7]

if __name__ == "__main__":
    paths = [f() for f in FIGURES]
    for p in paths:
        print(p, os.path.getsize(p))

    # Supplementary chart pack: 7 panels + title panel
    fig, axes = plt.subplots(4, 2, figsize=(13.2, 15.0))
    axes = axes.flatten()
    for ax in axes[7:]:
        ax.axis("off")
    axes[7].axis("off")
    axes[7].text(0.5, 0.5, "Chart pack\ncompanion to\nbountix_cmx56va7w02lskc2pumyd8q17.pdf\n\nSeven sourced figures:\n1 global additions\n2 US systems\n3 US/California attachment\n4 Germany stock\n5 Australia stock/validated\n6 Japan shipments\n7 prices and installed cost",
                 ha="center", va="center", fontsize=11, linespacing=1.6, color="#1f3b73")
    for ax, name, title in zip(axes[:7],
                              ["fig1_global_additions.png", "fig2_us_systems.png", "fig3_attachment.png",
                               "fig4_germany.png", "fig5_australia.png", "fig6_japan.png", "fig7_prices.png"],
                              ["Global additions 2023-2025", "US residential systems 2023-2024",
                               "Solar-to-battery attachment", "Germany home batteries 2021-2025",
                               "Australia units and validated capacity", "Japan shipments FY2021/FY2025",
                               "Pack vs installed cost"]):
        img = plt.imread(os.path.join(ASSETS, name))
        ax.imshow(img)
        ax.axis("off")
        ax.set_title(title, fontsize=10, pad=4)
    fig.suptitle("Supplementary chart pack: home battery storage, five high-income markets, 2021–2026",
                 fontsize=15, fontweight="bold", y=0.995)
    pack = os.path.join(ASSETS, "chart_pack.png")
    fig.savefig(pack, dpi=170, facecolor="white", bbox_inches="tight")
    print(pack, os.path.getsize(pack))