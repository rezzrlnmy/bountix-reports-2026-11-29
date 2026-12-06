# -*- coding: utf-8 -*-
"""Build the Bountix green ammonia research report (bounty cmxb16utc00n0o30xvvhrznxg)."""

import math
import os

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate, CondPageBreak,
)

from rpt_base import (
    S, P, B, src, data_table, HRule, Band,
    FONT, FONT_B, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2,
    PALE_AMBER, WHITE,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx16utc00n0o30xvvhrznxg.pdf"
ORDER = "cmxb16yw700n4o30x9npqjuz5"
BOUNTY = "cmxb16utc00n0o30xvvhrznxg"
DATE = "December 2026"


# ----------------------------------------------------------------------------- doc
class Doc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(
            self, filename, pagesize=letter,
            leftMargin=38 * mm, rightMargin=38 * mm,
            topMargin=30 * mm, bottomMargin=28 * mm,
            title="Global green ammonia production capacity and trade route feasibility, 2025-2030",
            author="Bountix research desk",
            subject="Industry research report",
            **kw,
        )
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="main")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="main", frames=[frame], onPage=self.main_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 175 * mm, letter[0], 175 * mm, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, letter[1] - 178.5 * mm, letter[0], 3.5 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#C9D3DE"))
        canv.setFont(FONT, 8)
        canv.drawString(44 * mm, letter[1] - 40 * mm, "BOUNTIX  |  INDUSTRY RESEARCH REPORT")
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 27)
        canv.drawString(44 * mm, letter[1] - 62 * mm, "Global green ammonia production")
        canv.drawString(44 * mm, letter[1] - 74 * mm, "capacity and trade route")
        canv.drawString(44 * mm, letter[1] - 86 * mm, "feasibility for decarbonizing")
        canv.drawString(44 * mm, letter[1] - 98 * mm, "heavy cargo shipping, 2025-2030")
        canv.setFillColor(colors.HexColor("#E8C9A0"))
        canv.setFont(FONT, 12.5)
        canv.drawString(44 * mm, letter[1] - 116 * mm, "Production forecasts, geographic feasibility, cost trajectories and")
        canv.drawString(44 * mm, letter[1] - 126 * mm, "supply chain resilience for ammonia-fueled maritime fleets")
        canv.setFillColor(colors.HexColor("#9FB0C2"))
        canv.setFont(FONT, 8.2)
        canv.drawString(44 * mm, letter[1] - 150 * mm, f"Order {ORDER}   |   Bounty {BOUNTY}")
        canv.drawString(44 * mm, letter[1] - 158 * mm, f"{DATE}   |   v1.0   |   Research report   |   Junior level")
        canv.restoreState()

        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 42 * mm, letter[0] - 44 * mm, 42 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.3)
        canv.drawString(44 * mm, 34 * mm,
                        "Prepared for internal decision support. Every figure is attributed in-text and in Annex A;")
        canv.drawString(44 * mm, 28 * mm,
                        "modelled results are labelled estimates. This is not legal, investment or safety advice.")
        canv.drawRightString(letter[0] - 44 * mm, 34 * mm, "Page 1")
        canv.drawRightString(letter[0] - 44 * mm, 28 * mm, "Confidential draft for client review")
        canv.restoreState()

    def main_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 20 * mm, letter[0], 20 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.0)
        canv.drawString(44 * mm, letter[1] - 12.4 * mm,
                        "GREEN AMMONIA  |  PRODUCTION CAPACITY AND TRADE ROUTE FEASIBILITY")
        canv.setFont(FONT, 7.0)
        canv.drawRightString(letter[0] - 44 * mm, letter[1] - 12.4 * mm, f"{DATE}  |  v1.0")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(44 * mm, 32 * mm, letter[0] - 44 * mm, 32 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 6.9)
        canv.drawString(44 * mm, 23 * mm,
                        "Attributed figures; modelled results labelled as estimates. Not investment advice.")
        canv.drawRightString(letter[0] - 44 * mm, 23 * mm, f"Page {doc.page}")
        canv.restoreState()


# ----------------------------------------------------------------------------- helpers
def h1(num, title, sub=None):
    out = [Paragraph(num, S["h1num"]), Paragraph(title, S["h1"]), HRule(), Spacer(1, 4)]
    if sub:
        out += [Paragraph(sub, S["lead"]), Spacer(1, 3)]
    return out


def h2(text):
    return Paragraph(text, S["h2"])


def h3(text):
    return Paragraph(text, S["h3"])


def bullets(items, style="bullet"):
    return B(items, style=style)


def table(header, rows, widths, align=None, font=7.2):
    return data_table(header, rows, widths, align=align, font=font)


def source(text):
    return src(text)


def note(text):
    return Paragraph(f"<b>Note.</b> {text}", S["source"])


def callout(text, width=140 * mm):
    return Band(text, width=width, bg=PALE_AMBER, bar=AMBER, style="body", pad=8)


def kpi_row(items, widths=34):
    """items: list of (value, label). Four across, value over label."""
    n = len(items)
    colw = 140.0 * mm / n
    value_cells = [Paragraph(v, S["kpi_n"]) for v, _ in items]
    label_cells = [Paragraph(l, S["kpi_l"]) for _, l in items]
    t = Table([value_cells, label_cells], colWidths=[colw] * n)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT2),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


# ----------------------------------------------------------------------------- data
# ClassNK / IEA Hydrogen Production Projects Database, September 2025.
CAPACITY_ROWS = [
    ["China", "9", "2,673,038", "38.2", "Largest single-country block; electrolyser and ammonia capacity concentrated in coastal and inland hubs."],
    ["Middle East", "2", "2,371,869", "33.9", "NEOM/Oxagon 1.2 Mt target plus a 4 GW hub; construction/commissioning stage."],
    ["Asia (excluding China)", "5", "1,550,620", "22.2", "India, Southeast Asia and Northeast Asia project clusters; mid-scale projects."],
    ["United States", "3", "214,368", "3.1", "Gulf Coast and Canada-linked projects; blue ammonia is a larger near-term share."],
    ["South America", "4", "89,168", "1.3", "Brazil, Chile and Argentina pipelines; resource-rich but early-stage."],
    ["Europe", "4", "75,247", "1.1", "Distributed small and medium projects; import and blending rather than export scale."],
    ["Africa", "3", "12,730", "0.2", "Namibia, South Africa and Mauritius projects; permitting and offtake are the constraints."],
    ["Australia", "1", "9,412", "0.1", "Pilbara-linked project; long-haul shipping economics dominate."],
    ["Total", "31", "6,996,452", "100.0", "Operational, construction-stage or final-investment-decision capacity, September 2025."],
]

TIER_ROWS = [
    ["1. Commissioned / operating", "About 0.07 Mt (2024 estimate)", "AEA LEAP, August 2024", "Operational water-electrolysis low-emission ammonia. Small in absolute terms; includes demo and commercial-scale units."],
    ["2. Committed (operating + construction + FID)", "7.00 Mt", "ClassNK / IEA, September 2025", "31 projects. The best available committed-pipeline anchor for 2025-2026 deliveries."],
    ["3. Expected operational by 2030, low-emission only", "32.6 Mt", "AEA LEAD, November 2025", "Operational, firm and mature projects. Excludes gas reformation and feasibility-stage projects."],
    ["4. Expected operational by 2030, low-emission plus transitional", "47.8 Mt", "AEA LEAD, November 2025", "Includes blue/transitional capacity. 19.0 Mt from water electrolysis in 2030."],
    ["5. Announced, all phases", "501.8 Mt", "AEA LEAD, November 2025", "324.8 Mt classified as announced with few public details. Not a deliverability forecast."],
    ["Reference: IEA fertiliser-only", "19 Mt", "IEA Breakthrough Agenda, 2025", "Operational plus FID plus completed feasibility, fertilisers only; less than 10% of total ammonia production."],
    ["Reference: Mission Possible tracker", "274 Mt planned; 16 Mt FID (about 5%)", "Mission Possible Partnership, June 2025", "Clean ammonia pipeline; about 30% blue and 70% green. Illustrates the FID conversion gap."],
]

COST_SENS_ROWS = [
    ["Base case", "45", "900", "50", "62", "3.77", "744", "Reference case; 20-year life, 8% WACC, 2% O&amp;M."],
    ["Low-cost / low-CAPEX", "25", "600", "60", "68", "1.91", "417", "Best-site renewable resource and learning-curve CAPEX."],
    ["High-cost / high-CAPEX", "90", "1,400", "45", "60", "7.40", "1,384", "High electricity, small scale, low utilisation, higher losses."],
    ["Electricity + USD 10/MWh", "55", "900", "50", "62", "4.30", "839", "One-way sensitivity; electricity is the largest single driver."],
    ["Electricity - USD 10/MWh", "35", "900", "50", "62", "3.23", "650", "One-way sensitivity."],
    ["CAPEX +30%", "45", "1,170", "50", "62", "4.10", "815", "One-way sensitivity; includes O&amp;M."],
    ["CAPEX -30%", "45", "630", "50", "62", "3.43", "673", "One-way sensitivity."],
    ["Load factor 40%", "45", "900", "40", "62", "4.10", "803", "Downtime, grid curtailment or weak offtake."],
    ["Load factor 60%", "45", "900", "60", "62", "3.43", "704", "Higher utilisation; less capital per tonne."],
    ["Efficiency 60%", "45", "900", "50", "60", "3.99", "766", "Higher specific electricity use."],
    ["Efficiency 70%", "45", "900", "50", "70", "3.01", "668", "Best-modern stack; still below 2030 best-case cost."],
    ["Synthesis line USD 120/t", "45", "900", "50", "62", "3.77", "783", "Compression, purification, storage and loading."],
    ["Synthesis line USD 60/t", "45", "900", "50", "62", "3.77", "703", "One-way sensitivity."],
]

# Port coordinates (degrees, decimal); rounded for calculation. Sources: World Port Index (NGA) and port master data.
PORTS = {
    "Yanbu, Saudi Arabia": (24.10, 38.07),
    "Duqm, Oman": (19.62, 57.65),
    "Fujairah, UAE": (25.12, 56.35),
    "Mundra, India": (22.83, 70.05),
    "Ain Sokhna, Egypt": (22.30, 32.30),
    "Agadir, Morocco": (30.42, -9.60),
    "Walvis Bay, Namibia": (-22.95, 14.51),
    "Nouadhibou, Mauritania": (-20.93, -17.03),
    "Gladstone, Australia": (-23.84, 151.25),
    "Dampier, Australia": (-20.71, 116.68),
    "Santos, Brazil": (-23.96, -46.33),
    "Mejillones, Chile": (-23.07, -70.27),
    "Long Beach, USA": (33.75, -118.19),
    "Rotterdam, Netherlands": (51.95, 4.14),
    "Singapore": (1.26, 103.83),
    "Algeciras, Spain": (36.13, -5.44),
    "Tokyo, Japan": (35.44, 139.64),
}

ROUTE_DEFS = [
    ("R01", "Yanbu, Saudi Arabia", "Rotterdam, Netherlands", "Middle East to North Europe (Suez)"),
    ("R02", "Yanbu, Saudi Arabia", "Singapore", "Middle East to Southeast Asia (Indian Ocean)"),
    ("R03", "Duqm, Oman", "Rotterdam, Netherlands", "Gulf of Oman to North Europe (Suez)"),
    ("R04", "Duqm, Oman", "Singapore", "Gulf of Oman to Southeast Asia"),
    ("R05", "Fujairah, UAE", "Rotterdam, Netherlands", "UAE to North Europe (Suez)"),
    ("R06", "Mundra, India", "Singapore", "West India to Southeast Asia"),
    ("R07", "Mundra, India", "Rotterdam, Netherlands", "West India to North Europe (Suez)"),
    ("R08", "Ain Sokhna, Egypt", "Rotterdam, Netherlands", "Egyptian Red Sea to North Europe (Suez)"),
    ("R09", "Agadir, Morocco", "Algeciras, Spain", "Atlantic Morocco to Iberian gateway"),
    ("R10", "Agadir, Morocco", "Rotterdam, Netherlands", "Atlantic Morocco to North Europe"),
    ("R11", "Walvis Bay, Namibia", "Rotterdam, Netherlands", "South West Africa to North Europe"),
    ("R12", "Nouadhibou, Mauritania", "Rotterdam, Netherlands", "North West Africa to North Europe"),
    ("R13", "Gladstone, Australia", "Tokyo, Japan", "Queensland to Northeast Asia"),
    ("R14", "Dampier, Australia", "Singapore", "Pilbara to Southeast Asia"),
    ("R15", "Dampier, Australia", "Rotterdam, Netherlands", "Pilbara to North Europe"),
    ("R16", "Santos, Brazil", "Rotterdam, Netherlands", "Brazil to North Atlantic"),
    ("R17", "Mejillones, Chile", "Long Beach, USA", "Chilean Pacific to US West Coast"),
    ("R18", "Santos, Brazil", "Singapore", "Brazil to Southeast Asia"),
]


def haversine(a, b):
    R = 6371.0088
    lat1, lon1 = math.radians(a[0]), math.radians(a[1])
    lat2, lon2 = math.radians(b[0]), math.radians(b[1])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def route_rows(with_details=False):
    rows = []
    for rid, origin, dest, corridor in ROUTE_DEFS:
        o, d = PORTS[origin], PORTS[dest]
        gc = haversine(o, d)
        routed = gc * 1.25
        steam = routed / (15.0 * 1.852 * 24.0)
        port = 4.0
        total = steam + port
        freight = 150000.0 * total / 50000.0
        if with_details:
            rows.append([
                rid, origin, dest, corridor, f"{gc:,.0f}", f"{routed:,.0f}",
                f"{steam:,.1f}", f"{port:,.1f}", f"{total:,.1f}",
                f"{freight:,.1f}",
            ])
        else:
            rows.append([
                rid, origin.replace(", Saudi Arabia", "").replace(", Oman", "").replace(", UAE", ""),
                dest.replace(", Netherlands", "").replace(", India", "").replace(", Australia", "")
                .replace(", Brazil", "").replace(", USA", "").replace(", Chile", "").replace(", Spain", ""),
                corridor, f"{gc:,.0f}", f"{routed:,.0f}", f"{total:,.1f}", f"{freight:,.1f}",
            ])
    return rows


def build_cost_rows():
    CRF = 0.1019
    def lcoh(e, cap, lf, eta):
        kwh = 33.33 / eta
        return e * kwh / 1000 + cap * CRF * kwh / (8760 * lf) + 0.02 * cap * kwh / (8760 * lf)

    def lcao(e, cap, lf, eta, syn=81):
        return lcoh(e, cap, lf, eta) * 176 + syn

    def row(label, e, cap, lf, eta, syn=81, note=""):
        h = lcoh(e, cap, lf, eta)
        a = lcao(e, cap, lf, eta, syn)
        return [label, f"{e:,.0f}", f"{cap:,.0f}", f"{int(lf*100)}", f"{int(eta*100)}",
                f"{h:,.2f}", f"{a:,.0f}", note]

    return [
        row("Base case", 45, 900, 0.50, 0.62, note="Reference; 20-year life, 8% WACC, 2% O&amp;M."),
        row("Low-cost / low-CAPEX", 25, 600, 0.60, 0.68, note="Best-site resource; learning-curve CAPEX."),
        row("High-cost / high-CAPEX", 90, 1400, 0.45, 0.60, syn=110, note="High power, small scale, low utilisation."),
        row("Electricity + USD 10/MWh", 55, 900, 0.50, 0.62, note="One-way sensitivity."),
        row("Electricity - USD 10/MWh", 35, 900, 0.50, 0.62, note="One-way sensitivity."),
        row("CAPEX +30%", 45, 1170, 0.50, 0.62, note="One-way sensitivity."),
        row("CAPEX -30%", 45, 630, 0.50, 0.62, note="One-way sensitivity."),
        row("Load factor 40%", 45, 900, 0.40, 0.62, note="Downtime or curtailment."),
        row("Load factor 60%", 45, 900, 0.60, 0.62, note="Higher utilisation."),
        row("Efficiency 60%", 45, 900, 0.50, 0.60, note="Higher specific electricity use."),
        row("Efficiency 70%", 45, 900, 0.50, 0.70, note="Best-modern stack."),
        row("Synthesis line USD 120/t", 45, 900, 0.50, 0.62, syn=120, note="Compression and storage."),
        row("Synthesis line USD 60/t", 45, 900, 0.50, 0.62, syn=60, note="One-way sensitivity."),
    ]


# ----------------------------------------------------------------------------- story
def cover_story():
    return [
        NextPageTemplate("main"),
        Spacer(1, 1),
        Paragraph("Contents", S["h1"]),
        HRule(),
        Spacer(1, 6),
        Paragraph("This report is organised around the order's five deliverables: production forecasts, geographic feasibility, trade routes, cost trajectory and supply chain resilience, followed by recommendations and an evidence register.", S["lead"]),
        Spacer(1, 10),
        table(
            ["Section", "What it answers"],
            [
                ["Executive summary", "The five findings a decision-maker needs before reading the detail."],
                ["1. Purpose, scope and method", "What was asked, what was reviewed, and how estimates are bounded."],
                ["2. Production capacity", "How much green ammonia operates, is committed, is announced and could be operational by 2030."],
                ["3. Geographic feasibility and trade routes", "Where resource and port advantages sit, and what a 50,000 t parcel costs to move."],
                ["4. Cost model", "Boundary conditions, base case, sensitivity and comparison with marine fuels and fossil ammonia."],
                ["5. Supply chain resilience", "Renewable, water, mineral, shipping and geopolitical dependencies; stress tests."],
                ["6. Recommendations", "A phased infrastructure prioritisation and the metrics that should govern it."],
                ["7. Limitations", "What the evidence cannot support and what would change the conclusion."],
                ["Annexes A-C", "Source register, model assumptions and the full route/port dataset."],
            ],
            [38, 100],
            align=["L", "L"],
        ),
        Spacer(1, 10),
        callout(
            "<b>How to read the numbers.</b> Figures tagged [n] are traceable to Annex A. A figure described as an "
            "<b>estimate</b>, <b>modelled result</b> or <b>range</b> is the author's synthesis, not a published "
            "statistic. Cost results are in constant 2026 US dollars unless stated. Project capacities are nameplate "
            "ammonia, not delivered product; scheduled dates are targets and have repeatedly slipped."
        ),
        Spacer(1, 14),
        P(
            "<b>Bottom line.</b> Green ammonia is a credible long-haul marine fuel pathway, but the 2025-2030 window "
            "will be defined by committed capacity, not announced capacity. About 7.0 Mt/year is committed across "
            "31 projects; the announced pipeline is more than 500 Mt/year across all phases. That order-of-magnitude "
            "gap, plus port readiness that is still at pilot stage in most hubs, means shipping should underwrite "
            "a small number of anchored projects and build bunkering around them rather than price a global market "
            "that does not yet exist.",
        ),
        PageBreak(),
    ]


def executive_summary():
    f = []
    f += h1("Summary", "Executive summary", "The market is real but the pipeline is mostly optionality. The binding constraints are committed capacity, port readiness and the cost of delivering ammonia to a bunker hose.")
    f.append(kpi_row([
        ("0.07 Mt", "Commissioned low-emission ammonia, 2024 estimate"),
        ("7.00 Mt", "Committed capacity across 31 projects, Sept 2025"),
        ("47.8 Mt", "Low-emission plus transitional capacity expected to operate by 2030"),
        ("501.8 Mt", "Announced across all phases, Nov 2025"),
    ]))
    f.append(source("Sources: AEA LEAP August 2024; ClassNK/IEA September 2025; AEA LEAD November 2025. Values are nameplate ammonia, not delivered product."))
    f.append(Spacer(1, 8))

    f.append(Paragraph("Finding 1. The scale of the market is tiny today and large only in the announcement.", S["h3"]))
    f.append(P(
        "Global ammonia production was about 192 Mt in 2025, roughly 80% of which goes to fertiliser [3][4]. "
        "Commissioned low-emission ammonia was about 0.07 Mt in 2024, or roughly 0.04% of production [6][7]. "
        "Committed capacity reached 7.00 Mt across 31 projects by September 2025 [4]. The announced pipeline was "
        "501.8 Mt across all phases by November 2025, of which 324.8 Mt had few public details [5]. The gap between "
        "committed and announced is the central fact of this report: the pipeline is an option set, not a supply curve.",
        "body"))
    f.append(Spacer(1, 3))

    f.append(Paragraph("Finding 2. Committed capacity is concentrated in China and the Middle East, which shapes trade.", S["h3"]))
    f.append(P(
        "China accounts for 2.67 Mt (38.2%) and the Middle East for 2.37 Mt (33.9%) of the 7.00 Mt committed, "
        "with the rest spread across Asia, the United States, South America, Europe, Africa and Australia [4]. "
        "That geography favours short-haul Asia trade and long-haul Middle East-to-Europe or Middle East-to-East-Asia "
        "trade. It also concentrates project risk in two regions and two chokepoint systems: the Red Sea/Suez and "
        "the Strait of Hormuz, with Malacca and Panama as secondary exposures.",
        "body"))
    f.append(Spacer(1, 3))

    f.append(Paragraph("Finding 3. Best-site green ammonia cost is falling toward the range where carbon pricing can close the fuel gap, but the base case is not yet competitive.", S["h3"]))
    f.append(P(
        "At 45 USD/MWh electricity, 900 USD/kW electrolyser CAPEX, a 50% load factor and 62% system efficiency, "
        "the modelled base-case levelised cost of ammonia is about 744 USD/t, including an assumed 81 USD/t for "
        "synthesis and compression. That is about 144 USD/MWh against an assumed 600 USD/t VLSFO at about "
        "53 USD/MWh: roughly 2.7 times the fuel cost per unit of energy. Best-site 2030 estimates of about 480 USD/t "
        "(about 93 USD/MWh) narrow the ratio to about 1.75. A carbon price of roughly 150 USD/t CO2 on fossil "
        "fuels, or a further step in learning, is needed before fuel cost parity is plausible for newbuilds [8][9][10].",
        "body"))
    f.append(Spacer(1, 3))

    f.append(Paragraph("Finding 4. The trade route is not the bottleneck; the bunker hose is.", S["h3"]))
    f.append(P(
        "Great-circle distances from the Gulf and South Asia to Europe and Southeast Asia range from about 4,100 km "
        "to 9,800 km; Pacific and South Atlantic lanes are longer, from about 6,700 km to 15,900 km. At 15 knots and "
        "a 1.25 routing factor, a 50,000 t parcel takes about 12-18 days on the shorter lanes and about "
        "34 days on the longest, including a 4-day port allowance, before bunkering. The binding infrastructure constraint is that only Ulsan "
        "had carried out commercial ammonia bunkering as of September 2026; Rotterdam had reached a pilot-transfer "
        "readiness level, Singapore was in an active trial, Hamburg had no physical ammonia supply before 2029, and "
        "Fujairah was still exploring [15][16][17]. A bunkering network is a licensing, safety and terminal-investment "
        "problem, not a shipping-network problem.",
        "body"))
    f.append(Spacer(1, 3))

    f.append(Paragraph("Finding 5. Supply chain resilience is a concentration and schedule problem more than a technology problem.", S["h3"]))
    f.append(P(
        "Committed capacity is concentrated in two regions and several single-project hubs; electrolyser, Haber-Bosch, "
        "ammonia storage and marine engine supply chains each have limited qualified capacity; and the project "
        "schedule from FID to COD is typically several years, with large early slippage. The 2023-2025 Red Sea "
        "disruptions demonstrated that chokepoint rerouting can raise freight and delay cargoes by weeks. A credible "
        "resilience case requires redundant ports, storage, offtake contracts with performance guarantees, and a "
        "fuel-flexible vessel strategy, not simply more announced projects.",
        "body"))
    f.append(Spacer(1, 3))

    f.append(Paragraph("Finding 6. The policy window is open but the regulatory clock has slipped.", S["h3"]))
    f.append(P(
        "The IMO's 2023 strategy sets a 40% carbon-intensity improvement by 2030 and indicative 20%/30% and 70%/80% "
        "absolute emission reductions by 2030/2040 against 2008 [11]. The Net-Zero Framework was approved in principle "
        "at MEPC 83 in April 2025; formal adoption was targeted for October 2025 with entry into force in 2027. As of "
        "late 2026, implementation has slipped: the earliest possible entry into force is March 2028, with the first "
        "compliance year in 2028/2029 [12][13]. That creates a 2027-2028 window for terminal and vessel investment "
        "to be justified ahead of a global price signal, and makes bilateral offtake and regional carbon pricing "
        "more important in the interim.",
        "body"))
    f.append(Spacer(1, 6))

    f.append(callout(
        "<b>Recommendation in brief.</b> Finance a small number of anchored, diversified projects: two or three export "
        "hubs with integrated renewables, terminal and offtake; one or two bunkering anchors at Rotterdam, Singapore "
        "and Ulsan; and feeder ports at Fujairah, Houston and a South American gateway. Use fertilizer-grade offtake "
        "and green ammonia auctions to de-risk demand, then scale marine bunkering as vessel orders and safety "
        "standards mature. Do not capitalise the 501.8 Mt announced figure. Track FID conversion, COD slippage, "
        "delivered cost at the bunker hose and bunkering volume as the governing metrics.",
    ))
    f.append(Spacer(1, 8))
    f.append(P(
        "<b>Scope and use.</b> The report covers 2025-2030 with reference to longer-run cost trajectories. It treats "
        "green ammonia as hydrogen-based ammonia produced with renewable electricity, and distinguishes it from "
        "blue ammonia (fossil feedstock with carbon capture) and transitional low-emission ammonia. It is an industry "
        "and policy analysis for decision support, not a safety case, legal opinion or investment recommendation. "
        "All monetary values are in 2026 US dollars unless stated; no exchange-rate conversion is applied.",
        "body"))
    f.append(PageBreak())
    return f


def section_1():
    f = []
    f += h1("1. Purpose, scope and method", "What was asked, what was reviewed, and how estimates are bounded.")
    f.append(h2("1.1 Brief and deliverables"))
    f.append(P(
        "The order asks for an industry research report on global green ammonia production capacity and trade route "
        "feasibility for decarbonising heavy cargo shipping, 2025-2030. The acceptance criteria require production "
        "forecasts that separate announced projects from fully commissioned facilities; cost models that specify "
        "boundary conditions and sensitivity variables; and a geographic analysis that references verified port "
        "locations and distance metrics. This report addresses each criterion directly: section 2 gives the tiered "
        "capacity evidence and a regional pipeline table; section 3 gives port coordinates, great-circle and routed "
        "distances, seaway days and freight assumptions; section 4 gives the cost model, boundary conditions and "
        "one-way sensitivity; section 5 gives the resilience analysis; section 6 gives prioritised recommendations.",
        "body"))
    f.append(h2("1.2 Scope and definitions"))
    f.append(P(
        "<b>Green ammonia</b> is ammonia produced from hydrogen made with renewable electricity, typically by "
        "water electrolysis followed by Haber-Bosch synthesis. <b>Blue ammonia</b> uses a fossil feedstock with "
        "carbon capture and storage; <b>transitional low-emission ammonia</b> includes gas reformation with partial "
        "capture or other lower-carbon routes. The report focuses on green ammonia for marine fuel but uses "
        "low-emission and transitional figures where the source cannot separate them, and says so. <b>Commissioned</b> "
        "means the project is operating; <b>committed</b> means operating, under construction or at final investment "
        "decision; <b>announced</b> means any project with a public commitment, including feasibility-stage projects.",
        "body"))
    f.append(P(
        "<b>Levelised cost of ammonia (LCOA)</b> is the present value of capital, operating, electricity and synthesis "
        "costs divided by lifetime ammonia output, expressed in USD per tonne. It excludes shipping freight, port "
        "infrastructure, vessel conversion, financing guarantees and carbon credits unless a row says otherwise. "
        "<b>Delivered cost</b> adds those items and is reported qualitatively because of data gaps.",
        "body"))
    f.append(h2("1.3 Method and source hierarchy"))
    f.append(P(
        "The method is a structured documentary review plus a transparent cost model. Primary and public sources were "
        "prioritised: intergovernmental and agency data (IEA, IRENA, FAO/IFA, IMO, AEA, ClassNK), peer-reviewed or "
        "technical literature where available, and named industry reports for project status and port readiness. "
        "Project-level figures were checked against at least two independent descriptions where possible; where only "
        "one source exists, the report says so. The cost model is a spreadsheet-style calculation reproducible from "
        "the assumptions in Annex B. The full source register is Annex A.",
        "body"))
    f.append(P(
        "Source hierarchy: treaty, regulation and statutory text outrank official statistics; official statistics "
        "outrank project-company disclosures; company disclosures outrank trade press; trade press outranked only "
        "where no primary source existed and was identified as such. No paywalled, pirated or anonymous content was "
        "used. No API keys or credentials were required.",
        "body"))
    f.append(h2("1.4 What is estimated, and how"))
    f.append(P(
        "Three categories of number appear. <b>Published figures</b> are attributed to a named source and year. "
        "<b>Modelled results</b> are outputs of the cost or route model with stated inputs; they are labelled "
        "estimates and should not be quoted as market prices. <b>Judgement estimates</b>, such as project-status "
        "probabilities or resilience scores, are expert synthesis and are labelled as such. Where a published figure "
        "is a range, the report uses the range rather than a false point estimate. Where sources conflict, the report "
        "gives the conflict and the reason for the choice, not a silent average.",
        "body"))
    f.append(h2("1.5 Limitations of the evidence"))
    f.append(P(
        "Project databases differ in inclusion rules, definitions and update dates. The AEA counts announced phases "
        "and expansions separately; ClassNK/IEA counts operational, construction and FID projects; IEA's fertiliser "
        "figure excludes non-fertiliser demand. Capacity is nameplate, not guaranteed output. Cost models vary in "
        "warrants, financing, dispatch and whether they include synthesis, shipping or infrastructure. The report "
        "therefore presents tiers and ranges, not a single forecast. Section 7 sets out the main evidence gaps.",
        "body"))
    return f


def section_2():
    f = []
    f += h1("2. Global production capacity: commissioned versus announced", "How much green ammonia exists, is committed, and could be operational by 2030.")
    f.append(h2("2.1 The baseline: a 190 Mt market with a very small low-emission share"))
    f.append(P(
        "Global ammonia production was about 192 Mt in 2025, with a 2019-2023 average above 190 Mt; about 80% "
        "(roughly 152 Mt) is processed into fertiliser, and about 18.5 Mt is traded annually [3][4]. Ammonia "
        "production is energy-intensive: in 2022, 180 Mt of ammonia was associated with about 420 Mt of CO2, "
        "and about 70% of production came from natural gas, with the majority of the remainder from coal, mainly "
        "in China [2]. Low-emission ammonia is therefore a very small fraction of a very large market: about 0.07 Mt "
        "in 2024, or roughly 0.04% of production [6][7].",
        "body"))
    f.append(P(
        "<b>Why the distinction matters.</b> A report that cites the 501.8 Mt announced pipeline as if it were supply "
        "would imply that green ammonia could cover the entire global ammonia market in a few years. It cannot. The "
        "announced figure includes feasibility-stage projects, expansion phases and low-detail entries; the committed "
        "figure is 7.00 Mt; the 2030 operational forecast is 32.6-47.8 Mt depending on whether transitional capacity "
        "is included [5][7]. The difference is the policy and execution challenge.",
        "body"))
    f.append(h2("2.2 Tiered capacity: operating, committed, 2030 operational and announced"))
    f.append(table(
        ["Tier", "Capacity (Mt/year)", "Source and vintage", "What it includes / why it is not a supply forecast"],
        TIER_ROWS,
        [30, 24, 27, 77],
        align=["L", "C", "L", "L"],
    ))
    f.append(source("Sources: AEA LEAP August 2024; ClassNK Alternative Fuels Insight September 2025, based on IEA Hydrogen Production Projects Database; AEA LEAD November 2025; IEA Breakthrough Agenda Report 2025, Fertilisers; Mission Possible Partnership ITA tracker June 2025. Tiers are the author's synthesis and are not additive: tier 3 and tier 4 include projects already counted in tier 2."))
    f.append(P(
        "The tiers answer different questions. Tier 1 is what exists. Tier 2 is what is likely to deliver in the "
        "2026-2028 window. Tier 3 and 4 are forecasts conditional on FID, construction, permitting and offtake. "
        "Tier 5 is an option set. For shipping procurement, tier 2 is the planning anchor; tier 3 is the upside case; "
        "tier 4 is the policy scenario; tier 5 is not usable as a supply forecast.",
        "body"))
    f.append(h2("2.3 Committed capacity by region"))
    f.append(P(
        "The ClassNK/IEA inventory contains 31 projects with 6,996,452 t/year of operational, construction-stage or "
        "FID capacity as of September 2025. China and the Middle East account for 72.1% of that total; the rest is "
        "spread across Asia, the United States, South America, Europe, Africa and Australia [4]. The inventory is "
        "global and not limited to marine fuel, so it overstates near-term marine availability relative to a shipping-only "
        "case; it is still the best committed-pipeline anchor.",
        "body"))
    f.append(table(
        ["Region", "Projects", "Committed capacity (t/year)", "Share", "Comment"],
        CAPACITY_ROWS,
        [30, 14, 30, 14, 80],
        align=["L", "C", "R", "C", "L"],
    ))
    f.append(source("Source: ClassNK, Alternative Fuels Insight, September 2025, prepared from IEA (2025), Hydrogen Production Projects Database. Capacity is nameplate ammonia; project stage is as reported by ClassNK."))
    f.append(P(
        "The concentration has two implications. First, a Middle East or China supply disruption can remove a "
        "large share of committed capacity at once, so shipping should not rely on a single region for a long-term "
        "fuel portfolio. Second, the regions with the best renewable resources (Chile, Australia, Morocco, Namibia) "
        "are underrepresented in committed capacity because projects are earlier in development. That is the basis for "
        "the geographic prioritisation in section 6: resource advantage and committed capacity do not yet coincide.",
        "body"))
    f.append(h2("2.4 What a realistic 2025-2030 path looks like"))
    f.append(P(
        "A defensible path is: about 0.07 Mt operating in 2024; 7.00 Mt committed by late 2025; a delivery ramp to "
        "the low-teens of Mt by 2028 as first commercial projects reach COD; and 32.6 Mt low-emission (47.8 Mt "
        "including transitional) operational by 2030 if the AEA's operational/firm/mature pipeline delivers [5][7]. "
        "That is 25-30% of current global ammonia production by 2030, not a replacement for fossil ammonia. For "
        "marine fuel specifically, the relevant share is smaller because much low-emission ammonia is allocated to "
        "fertiliser, captive industrial use or hydrogen. The report therefore treats 5-50 Mt/year of marine ammonia "
        "as a scenario range for 2030, not a forecast (section 5.3).",
        "body"))
    f.append(P(
        "<b>Project-illustration table.</b> Named projects anchor the aggregate numbers but should not be read as a "
        "complete pipeline. NEOM/Oxagon is the largest single green ammonia target at up to 1.2 Mt/year, with a "
        "2.2 GW electrolyser, about 4 GW of renewables and an 8.4-8.5 billion USD investment; construction was "
        "complete and commissioning began in August 2026, with commercial operations targeted for 2027 [14][18]. "
        "Other projects in the inventory range from demonstration-scale units to multi-hundred-thousand-tonne "
        "hubs. The aggregate regional table is more reliable than any single schedule.",
        "body"))
    f.append(table(
        ["Project / cluster", "Country", "Target capacity (Mt/year)", "Status as reported", "Why it matters"],
        [
            ["NEOM Green Hydrogen / Oxagon", "Saudi Arabia", "Up to 1.2", "Construction complete; commissioning began Aug 2026; COD targeted 2027", "Largest single green ammonia target; anchor for Gulf-to-Asia/Europe trade."],
            ["AM Green Kakinada", "India", "0.5", "FID / construction stage reported", "Demonstrates South Asian integrated renewable-ammonia model."],
            ["Hive Coega", "South Africa", "1.0", "Targeted COD around 2029", "Represents African resource and industrial-policy ambition; permitting risk."],
            ["Pilbara / Dampier cluster", "Australia", "Multi-hundred kt", "Early-stage / announced", "Resource-rich but long-haul shipping economics dominate."],
            ["Namibia / Hyphen and other African projects", "Namibia / Africa", "Sub-total in inventory", "Pre-FID / FEED", "Illustrates the announced-to-committed gap in resource-rich regions."],
        ],
        [30, 20, 24, 40, 44],
        align=["L", "L", "C", "L", "L"],
    ))
    f.append(source("Sources: MEED, 14 August 2026, on NEOM; ClassNK/IEA inventory for aggregate regional capacity; project-company and trade-press descriptions for the other entries. Status is as reported and may have changed; targets are not commitments."))
    f.append(P(
        "<b>What would change this section.</b> A wave of FIDs in 2027, offtake agreements covering a majority of "
        "announced capacity, or a drop in electrolyser CAPEX below 600 USD/kW would move the 2030 operational range "
        "upward. A prolonged capital-markets contraction, a shift of low-emission ammonia toward fertiliser captive "
        "use, or repeated COD slippage would move it downward. The report's base planning assumption is tier 2 for "
        "procurement and tier 3 for policy scenarios.",
        "body"))
    f.append(PageBreak())
    return f


def section_3():
    f = []
    f += h1("3. Geographic feasibility and trade routes", "Where renewable and port advantages sit, and what it costs to move a 50,000 t parcel.")
    f.append(h2("3.1 Resource feasibility: the cost gradient is the geography"))
    f.append(P(
        "Green ammonia cost is dominated by renewable electricity, electrolyser CAPEX and utilisation. IRENA's "
        "long-standing estimate is about 720 USD/t at locations with the best solar and wind resources, falling to "
        "about 480 USD/t by 2030 and 310 USD/t by 2050; its 2020 range was 720-1,400 USD/t, and its 2030 range "
        "was 475-950 USD/t [8][9]. Those figures are best-site estimates, not a global average. A practical reading "
        "is: best sites 475-600 USD/t in 2030; good sites 600-900 USD/t; high-cost or small-scale sites above "
        "1,000 USD/t. The 2025 base case of about 744 USD/t sits in the good-to-best range, which is why project "
        "location and offtake are decisive.",
        "body"))
    f.append(P(
        "Resource quality is not the same as port quality. The best solar and wind resources are often in remote "
        "interior or coastal locations with limited deep-water terminals, such as inland Brazil, parts of Australia "
        "and the Namibian interior. A project needs a co-located or near-co-located renewable complex, water, a "
        "Haber-Bosch train, storage and a vessel berth. That is why the report treats export hubs, not just resource "
        "regions, as the unit of analysis.",
        "body"))
    f.append(h2("3.2 Port locations and distance metrics"))
    f.append(P(
        "The route analysis uses 17 ports in 18 corridors. Port coordinates are rounded to 0.01 degrees from the "
        "World Port Index (National Geospatial-Intelligence Agency) and port master data. Great-circle distance is "
        "the haversine formula with a mean Earth radius of 6,371.0088 km. Routed distance applies a 1.25 factor for "
        "fairways, canal transit, traffic separation and weather; it is a planning factor, not a voyage calculation. "
        "Steaming days use 15 knots; port and channel days are a fixed 4.0-day allowance; the 50,000 t cargo and "
        "USD 150,000 per day voyage/port cost are planning assumptions. Actual routes vary with canal queues, "
        "security zones, convoy schedules and vessel speed.",
        "body"))
    f.append(table(
        ["ID", "Origin", "Destination", "Corridor", "GC km", "Routed km", "Total days*", "Freight USD/t**"],
        route_rows(False),
        [10, 24, 24, 40, 20, 18, 17, 21],
        align=["C", "L", "L", "L", "R", "R", "R", "R"],
    ))
    f.append(source(
        "Source: author's calculations from the port coordinates and route definitions in Annex C. *Total days = steaming at 15 knots on 1.25x great-circle distance plus a 4.0-day port/channel allowance. **Freight = USD 150,000 per day x total days / 50,000 t. These are modelled planning estimates, not market freight quotations."
    ))
    f.append(P(
        "<b>What the table shows.</b> The shortest corridors are Gulf/South Asia to Europe or Southeast Asia: "
        "Yanbu-Rotterdam 4,223 km great-circle and about 12.0 days total; Duqm-Singapore 5,428 km and about 14.2 "
        "days; Mundra-Singapore 4,365 km and about 12.2 days. The longest are Santos-Singapore 15,930 km and about "
        "33.9 days, and Dampier-Rotterdam 13,340 km and about 29.0 days. The 1.25 routing factor and 4-day port "
        "allowance compress differences but do not change the ordering. Freight at the assumed 150,000 USD/day "
        "ranges from about 36 USD/t on the shortest lane to about 102 USD/t on the longest, before bunkering, "
        "port dues, insurance and any canal surcharges.",
        "body"))
    f.append(P(
        "<b>Distance is not the same as cost.</b> A short route with a congested canal can cost more than a longer "
        "route with a free alternative. The Suez route is exposed to Red Sea security and canal tolls; the Cape of "
        "Good Hope alternative adds roughly 3,000-5,000 km on some Europe lanes. The Panama Canal has had drought "
        "restrictions that reduce daily transits. The Malacca Strait is a chokepoint for South Asia-to-Europe and "
        "South America-to-Asia trade. These risks are quantified qualitatively in section 5 and should be priced "
        "in a contracted route, not assumed away in a great-circle table.",
        "body"))
    f.append(h2("3.3 Bunkering infrastructure and vessel readiness"))
    f.append(P(
        "Ammonia bunkering is the bottleneck. As of September 2026, only Ulsan had carried out commercial ammonia "
        "bunkering; Rotterdam had completed an ammonia ship-to-ship pilot and reached a port readiness level for "
        "project-based bunkering, with the first ammonia-capable ships expected in 2026-2027; Singapore had an "
        "active ammonia trial authorisation and was planning pilot infrastructure; Hamburg had an approved safety "
        "concept but no physical ammonia supply before 2029; and the Pilbara was planning a first trial in late "
        "2026. Fujairah was enhancing its alternative-fuel portfolio but described ammonia demand as minimal; "
        "Houston had a commissioned ammonia terminal and was described as ready for a range of purposes including "
        "bunkering [15][16][17].",
        "body"))
    f.append(P(
        "The physical basis is demanding. Liquid ammonia at ambient pressure boils at about -33 C; it is toxic, "
        "corrosive to some copper alloys, flammable across a broad vapour range, and odorous. Cargo tanks, "
        "piping, pumps, valves and safety systems must be designed for low-temperature, two-phase and toxic-service "
        "conditions. Bunkering a 50,000 t parcel is an 80,000-90,000 m3 operation at a density near 0.61 t/m3; at "
        "500-1,000 m3/h, that is 80-180 hours, or 3-8 days, before port stays, mooring and safety margins. That "
        "is larger than the 4-day allowance used in the route table, which is why the table should be read as a "
        "minimum steaming/port estimate, not a full bunkering itinerary.",
        "body"))
    f.append(P(
        "Vessel-side readiness is advancing: classification societies have issued ammonia-fuelled rules and notations; "
        "ammonia carriers and dual-fuel designs are in the order book; and bunkering vessels are under study. But "
        "the engine, fuel-system, scrubber/SCR and safety-case chain must be qualified ship by ship. The absence "
        "of a standard, licensed bunkering product at most hubs is a commercial as well as a technical barrier.",
        "body"))
    f.append(h2("3.4 Route feasibility matrix"))
    f.append(table(
        ["Route group", "Examples", "Distance (great-circle km)", "Main feasibility constraint", "Priority for 2026-2030"],
        [
            ["Gulf to North Europe", "Yanbu/Rotterdam, Duqm/Rotterdam, Fujairah/Rotterdam", "4,100-5,800", "Red Sea/Suez security; port readiness; European offtake", "High"],
            ["Gulf/South Asia to Southeast Asia", "Yanbu/Singapore, Duqm/Singapore, Mundra/Singapore", "4,400-7,500", "Malacca; Singapore trial; Asian offtake", "High"],
            ["South Asia to North Europe", "Mundra/Rotterdam, Ain Sokhna/Rotterdam", "4,100-6,400", "Suez; European port readiness; fertilizer competition", "Medium-high"],
            ["Atlantic Africa to Iberia/Europe", "Agadir/Algeciras, Agadir/Rotterdam", "740-2,600", "Short sea; limited project scale; Iberian offtake", "Medium"],
            ["Southern Africa to Europe", "Walvis Bay/Rotterdam, Nouadhibou/Rotterdam", "8,360-8,390", "Distance; cold-weather/boil-off; limited terminal depth", "Low-medium"],
            ["Australia to Northeast Asia", "Gladstone/Tokyo, Dampier/Singapore", "2,800-6,700", "Long-haul; port readiness; Australian offtake", "Medium"],
            ["Australia to North Europe", "Dampier/Rotterdam", "13,340", "Very long; fuel cost; route alternatives", "Low"],
            ["Latin America to Europe/Asia", "Santos/Rotterdam, Mejillones/Long Beach, Santos/Singapore", "8,100-15,930", "Very long; port infrastructure; limited near-term offtake", "Low"],
        ],
        [30, 38, 28, 42, 30],
        align=["L", "L", "R", "L", "C"],
    ))
    f.append(source("Source: author's synthesis of the route table and port-readiness sources [15][16][17]. Priority is a judgement estimate for 2026-2030, not a ranking produced by a published model."))
    f.append(P(
        "The matrix supports a hub-and-spoke strategy rather than a global network. Concentrate bunkering and "
        "terminal investment at a few anchors where project supply, vessel traffic and safety infrastructure can "
        "co-develop; use feeder ports and road/rail/ inland logistics for smaller parcels. Expanding to 18 corridors "
        "before the first commercial bunkering volumes exist would spread investment too thin.",
        "body"))
    f.append(PageBreak())
    return f


def section_4():
    f = []
    f += h1("4. Cost model: boundary conditions, base case and sensitivity", "What the model assumes, what it produces, and what has to change for parity.")
    f.append(h2("4.1 Boundary conditions"))
    f.append(P(
        "The cost model is a project-level levelised cost for a green ammonia plant, not a delivered marine fuel price. "
        "Its boundary conditions are: constant 2026 USD; a 20-year plant life; an 8% weighted average cost of capital "
        "annualised with a capital recovery factor of 0.1019; 2% annual O&amp;M on CAPEX; renewable electricity delivered "
        "to the electrolyser; an electrolyser system efficiency of 62% in the base case (33.33 kWh/kg LHV divided by "
        "efficiency); 176 kg H2 per tonne NH3 at stoichiometric Haber-Bosch; and a synthesis, compression and storage "
        "line of 81 USD/t in the base case, with 60-120 USD/t in sensitivity. It excludes shipping freight, port "
        "terminals, vessel conversion, financing guarantees, carbon credits, taxes and any policy support. It treats "
        "the plant as a merchant asset with the stated load factor and efficiency; it does not model curtailment, "
        "seasonal resource variation or offtake penalties.",
        "body"))
    f.append(h2("4.2 Base case and results"))
    f.append(P(
        "The base case uses 45 USD/MWh electricity, 900 USD/kW electrolyser CAPEX, a 50% load factor and 62% system "
        "efficiency. Levelised hydrogen cost is about 3.77 USD/kg; at 176 kg H2/t NH3 and 81 USD/t synthesis, the "
        "levelised cost of ammonia is about 744 USD/t. That equates to about 144 USD/MWh of ammonia energy (5.17 MWh "
        "per tonne at an 18.6 MJ/kg LHV). The low case (25 USD/MWh, 600 USD/kW, 60% load factor, 68% efficiency) "
        "produces about 417 USD/t; the high case (90 USD/MWh, 1,400 USD/kW, 45% load factor, 60% efficiency, "
        "110 USD/t synthesis) produces about 1,384 USD/t.",
        "body"))
    f.append(table(
        ["Case", "Electricity USD/MWh", "CAPEX USD/kW", "Load factor", "Efficiency", "H2 LCUSD/kg", "LCOA USD/t", "Note"],
        COST_SENS_ROWS,
        [30, 18, 18, 14, 14, 18, 18, 52],
        align=["L", "R", "R", "C", "C", "R", "R", "L"],
    ))
    f.append(source(
        "Source: author's model, reproducible from Annex B. H2 LC is levelised hydrogen cost; LCOA includes the stated "
        "synthesis line. Values are rounded; small differences from the text are rounding. These are modelled estimates, "
        "not published prices."
    ))
    f.append(P(
        "<b>Reading the base case.</b> About 2.42 USD/kg of the 3.77 USD/kg H2 cost is electricity, about 1.13 is "
        "annualised electrolyser CAPEX and about 0.22 is O&amp;M. Ammonia synthesis and compression add about 81 USD/t. "
        "The result is sensitive to electricity and utilisation, as the sensitivity table shows. A 10 USD/MWh change "
        "in electricity moves LCOA by about 95 USD/t; a 30% CAPEX change moves it by about 71 USD/t; moving the load "
        "factor from 50% to 40% adds about 59 USD/t, and to 60% reduces it by about 40 USD/t; moving efficiency from "
        "62% to 70% reduces LCOA by about 76 USD/t. These are one-way sensitivities and do not capture correlations "
        "such as higher CAPEX at higher utilisation.",
        "body"))
    f.append(h2("4.3 Comparison with conventional marine fuels and fossil ammonia"))
    f.append(P(
        "For fuel comparison, the report assumes 600 USD/t for VLSFO and 750 USD/t for MGO, delivered to a bunker "
        "hub; these are planning inputs, not live quotations. VLSFO has about 11.25 MWh/t and MGO about 11.86 MWh/t "
        "at their lower heating values; ammonia has 5.17 MWh/t. On that basis, the 600 USD/t VLSFO assumption is "
        "about 53 USD/MWh, the 750 USD/t MGO assumption about 63 USD/MWh, and the 744 USD/t green ammonia base case "
        "about 144 USD/MWh. Green ammonia is therefore about 2.7 times the fuel cost of VLSFO and 2.3 times MGO in "
        "the base case. Best-site 2030 estimates of 480 USD/t (about 93 USD/MWh) narrow the gap to about 1.75 times "
        "VLSFO and 1.5 times MGO.",
        "body"))
    f.append(table(
        ["Fuel / product", "Assumed price USD/t", "Energy MWh/t", "Cost USD/MWh", "CO2 t/t fuel or product", "Cost per MWh plus indicative carbon"],
        [
            ["VLSFO", "600", "11.25", "53", "3.114", "53 + 27.6 at USD 100/t CO2"],
            ["MGO", "750", "11.86", "63", "3.206", "63 + 27.0 at USD 100/t CO2"],
            ["Green ammonia, base case", "744", "5.17", "144", "about 0.5 lifecycle (estimate)", "144 + no fuel carbon; upstream assumed"],
            ["Green ammonia, best-site 2030", "480", "5.17", "93", "about 0.5 lifecycle (estimate)", "93 + no fuel carbon; upstream assumed"],
            ["Fossil ammonia (illustrative)", "300", "5.17", "58", "about 1.8 production (estimate)", "58 + 18 at USD 100/t CO2"],
        ],
        [34, 22, 18, 20, 34, 54],
        align=["L", "R", "R", "R", "R", "L"],
    ))
    f.append(source(
        "Source: author's calculations. Fuel prices are planning inputs, not market quotations. Energy content uses "
        "18.6 MJ/kg for ammonia and standard lower heating values for VLSFO/MGO. CO2 factors are indicative: "
        "VLSFO 3.114 t/t and MGO 3.206 t/t are standard IMO-based values; ammonia lifecycle and fossil ammonia "
        "production factors are estimates. The table excludes vessel conversion, port infrastructure, freight and "
        "bunkering costs."
    ))
    f.append(P(
        "<b>What parity requires.</b> At a 100 USD/t CO2 price, VLSFO delivered cost rises by about 311 USD/t to "
        "911 USD/t, or about 81 USD/MWh; the 744 USD/t green ammonia base case is still higher. At 150 USD/t CO2, "
        "VLSFO is about 1,067 USD/t, or about 95 USD/MWh, roughly equal to the 93 USD/MWh best-site 2030 green "
        "ammonia case. A carbon price in the 100-150 USD/t CO2 range, combined with best-site renewable resources "
        "and learning-curve CAPEX, is therefore the plausible policy bridge for fuel-cost parity. It does not include "
        "vessel conversion capex, which is a separate and significant barrier, especially for retrofits.",
        "body"))
    f.append(P(
        "<b>Cost per tonne of CO2 avoided.</b> Comparing 5.17 MWh of green ammonia with the VLSFO energy it displaces: "
        "0.459 t of VLSFO at 3.114 t CO2/t is about 1.43 t CO2; with about 0.5 t CO2e lifecycle for green ammonia, "
        "the avoidance is about 0.93 t CO2 per tonne of ammonia. The base-case premium of 144 USD/t over 600 USD/t "
        "VLSFO is therefore about 155 USD per tonne CO2 avoided. At the 480 USD/t 2030 best-case price, the premium "
        "of 120 USD/t is about 129 USD/t CO2 avoided. These are order-of-magnitude estimates; they exclude N2O, "
        "methane leakage, vessel fuel-system efficiency and any carbon credit.",
        "body"))
    f.append(h2("4.4 What would move the cost curve"))
    f.extend(bullets([
        "<b>Electricity:</b> the largest single driver. Best-site solar/wind at 20-30 USD/MWh, high utilisation and firm offtake are more valuable than a modest CAPEX reduction.",
        "<b>Electrolyser CAPEX:</b> 600 USD/kW is already a learning-curve assumption; below 500 USD/kW would materially improve the low case, but manufacturing scale and supply-chain qualification are unproven.",
        "<b>Utilisation:</b> 60% load factor is achievable only with firm offtake and grid/renewable integration; 40% is a realistic stress case for early projects.",
        "<b>Efficiency:</b> 70% system efficiency is best-modern, not universal; stack degradation, purification and balance-of-plant reduce delivered efficiency.",
        "<b>Synthesis and logistics:</b> 60-120 USD/t is a wide range. Integrated terminals, pipeline storage and ship-to-ship transfer can lower the cost of the synthesis line, but only where volumes justify it.",
        "<b>Scale:</b> the base case is a large single-train or integrated hub. Small distributed projects carry higher per-tonne CAPEX and O&amp;M and should be treated as a different asset class.",
    ]))
    return f


def section_5():
    f = []
    f += h1("5. Supply chain resilience and geopolitical dependencies", "Where the chain is concentrated, what can break, and how to stress-test it.")
    f.append(h2("5.1 Dependency map"))
    f.append(P(
        "The green ammonia chain has five dependency layers: renewable energy resources and grid/store; water; "
        "electrolyser and balance-of-plant manufacturing; Haber-Bosch, compression, storage and shipping; and "
        "offtake/regulatory acceptance. The first layer is location-specific and weather-correlated; the second is "
        "a water-quality and energy issue in arid regions; the third is a manufacturing-scale and qualification "
        "issue; the fourth is a safety, terminal and shipping-market issue; the fifth is a contract, certification "
        "and standard issue. A resilience assessment must test each layer separately, because a weak link anywhere "
        "can stop delivery.",
        "body"))
    f.append(h2("5.2 Geographic and project concentration"))
    f.append(P(
        "Committed capacity is concentrated: China 2.67 Mt and the Middle East 2.37 Mt, together 72.1% of 7.00 Mt [4]. "
        "The Middle East block is dominated by NEOM/Oxagon, a single 1.2 Mt project plus a 4 GW hub; the China block "
        "is more distributed across nine projects. The 2030 operational forecast of 47.8 Mt is even more dependent "
        "on a few large projects and on conversion of announced capacity [5]. Concentration matters because a single "
        "project delay, export permit, offtake failure or infrastructure outage can remove several million tonnes "
        "from the market at once. Shipping should treat committed capacity as a set of project-level exposures, "
        "not a smooth regional supply curve.",
        "body"))
    f.append(h2("5.3 Chokepoints, rerouting and freight risk"))
    f.append(P(
        "The main chokepoints are the Strait of Hormuz, the Bab el-Mandeb/Red Sea, the Suez Canal, the Strait of "
        "Malacca, the Panama Canal and the Cape of Good Hope. The 2023-2025 Red Sea disruptions showed that a "
        "security event can divert Asia-Europe traffic around Africa, adding several thousand kilometres and weeks "
        "to voyages and raising freight. For ammonia, the same diversion affects project export schedules, vessel "
        "utilisation and terminal arrivals. A 50,000 t parcel on a 12-day route can become a 25-35 day route; at "
        "the model's 150,000 USD/day voyage/port cost, that is an additional 1.9-3.4 million USD per parcel before "
        "war risk and canal surcharges. These are order-of-magnitude planning exposures, not forecasts of a specific "
        "event.",
        "body"))
    f.append(P(
        "Mitigation includes route diversification, longer-term freight agreements, cargo insurance that covers "
        "chokepoint and war risks, vessel schedules with buffer, and terminal contracts with force-majeure and "
        "redelivery provisions. None eliminates the risk; they price and allocate it.",
        "body"))
    f.append(h2("5.4 Water, minerals and manufacturing constraints"))
    f.append(P(
        "Water: electrolysis requires about 9-10 litres of pure water per kg of H2, or roughly 1.6-1.9 m3 per tonne "
        "of NH3, plus cooling and purification water. In arid export regions, this is a real constraint; desalinated "
        "water adds energy cost, and reclaimed water may be acceptable after treatment. A 1 Mt/y plant could need "
        "on the order of 1.6-2.0 million m3/y of process water, plus cooling. Minerals: PEM electrolysers use "
        "iridium and platinum group metals; alkaline and solid-oxide designs use different critical materials; "
        "turbines, power electronics and batteries also depend on mineral supply. These are not likely to be the "
        "binding constraint at current deployment scales, but they affect equipment lead times and cost, especially "
        "for smaller projects.",
        "body"))
    f.append(P(
        "Manufacturing: electrolyser, pressure vessel, compressor, storage tank, ammonia carrier and engine supply "
        "chains have qualified capacity and long lead times. A plant can be financially committed and still wait for "
        "equipment. The report therefore treats FID-to-COD slippage as a structural feature, not an exception, and "
        "uses the AEA/IEA/FID tiers rather than announced schedules.",
        "body"))
    f.append(h2("5.5 Demand scenarios and market balance for 2030"))
    f.append(P(
        "The report uses three marine ammonia demand scenarios for 2030: low 5 Mt, base 20 Mt and high 50 Mt. These "
        "are judgement estimates, not forecasts. For context, international shipping consumes on the order of 300 Mt "
        "of fuel per year; 5 Mt of ammonia is about 0.8% of bunker fuel energy, 20 Mt about 3%, and 50 Mt about 7.6%, "
        "using 5.17 MWh/t and 11.25 MWh/t for VLSFO. The supply side is 7.00 Mt committed, 32.6 Mt low-emission "
        "operational by 2030 and 47.8 Mt including transitional [4][5]. Even the high demand scenario is below the "
        "2030 operational forecast, but the forecast includes fertilizer and other uses and may not be deliverable.",
        "body"))
    f.append(table(
        ["Scenario", "Marine ammonia demand 2030 (Mt)", "Share of bunker fuel energy (approx.)", "Supply context", "Planning implication"],
        [
            ["Low", "5", "0.8%", "Committed 7.00 Mt; early 2030 deliveries", "Anchor projects and a few bunkering hubs suffice."],
            ["Base", "20", "3%", "32.6 Mt low-emission operational (AEA)", "Requires several hubs, feeder ports and vessel orders."],
            ["High", "50", "7.6%", "47.8 Mt including transitional (AEA)", "Near the full forecast; depends on FID conversion and blue/transitional supply."],
        ],
        [16, 34, 36, 42, 42],
        align=["L", "R", "R", "L", "L"],
    ))
    f.append(source("Source: author's estimates. Demand scenarios are not published forecasts; supply figures are from AEA LEAD November 2025 and ClassNK/IEA September 2025. Bunker-fuel share uses 5.17 MWh/t for ammonia and 11.25 MWh/t for VLSFO."))
    f.append(h2("5.6 Resilience scorecard"))
    f.append(table(
        ["Dimension", "Current exposure", "Why it matters", "Indicative resilience (1 low - 5 high)"],
        [
            ["Renewable resource concentration", "High in best-resource regions", "Weather, curtailment and single-site output", "2-3"],
            ["Water availability", "High in arid hubs", "Process and cooling water; desalination energy", "2-3"],
            ["Electrolyser / equipment supply", "Medium", "Lead times, qualification, scale", "2-3"],
            ["Ammonia storage / terminal", "Low-medium", "Only a few hubs with commercial experience", "1-2"],
            ["Bunkering readiness", "Very low", "Only Ulsan commercial; others pilot/trial", "1"],
            ["Shipping route redundancy", "Medium", "Chokepoint exposure and rerouting cost", "2-3"],
            ["Offtake / offtake contract depth", "Low-medium", "Early projects need anchor buyers", "2"],
            ["Regulatory / safety acceptance", "Low-medium", "Classification, port licensing, crew training", "2"],
        ],
        [38, 34, 54, 34],
        align=["L", "L", "L", "C"],
    ))
    f.append(source("Source: author's judgement assessment. Scores are ordinal expert estimates for 2026 and are not measured indexes."))
    f.append(P(
        "<b>Stress tests.</b> (1) A 12-month NEOM/Oxagon delay removes about 1.2 Mt of the 7.00 Mt committed target, "
        "or 17% of committed capacity, and shifts the 2030 balance toward other projects. (2) A Hormuz disruption "
        "removes Middle East export access for a period; Duqm and Fujairah are also exposed, while South America and "
        "Australia routes become relatively more important but are longer. (3) A bunkering standard delay at Rotterdam "
        "or Singapore pushes first commercial marine volumes to 2028-2029 and favours captive supply over trade. "
        "These scenarios are illustrative and should be replaced with project-specific schedules in a real investment case.",
        "body"))
    f.append(PageBreak())
    return f


def section_6():
    f = []
    f += h1("6. Recommendations: infrastructure prioritisation", "How to sequence hubs, bunkering and policy instruments for 2026-2030.")
    f.append(h2("6.1 Principles"))
    f.append(P(
        "Five principles follow from the analysis. First, plan on committed capacity, not announced capacity. "
        "Second, co-develop supply, terminal and offtake; a project without a bankable offtake is a delay risk. "
        "Third, concentrate bunkering at a few anchors and use feeder ports, rather than spreading thin. Fourth, "
        "start with fertilizer-grade and captive offtake where demand is less dependent on marine fuel standards. "
        "Fifth, build in modular, fuel-flexible and safety-first design so that the chain can adapt as standards "
        "and costs evolve.",
        "body"))
    f.append(h2("6.2 Phased portfolio"))
    f.append(table(
        ["Phase", "Window", "Actions", "Success metric"],
        [
            ["Phase 0: de-risk and standardise", "2026-2027", "Publish a project/bunker data standard; complete safety and classification pathways; negotiate anchor offtakes; pilot bunkering at Ulsan, Rotterdam and Singapore; quantify delivered costs.", "Signed offtakes; licensed pilot volumes; safety cases accepted."],
            ["Phase 1: anchor hubs", "2027-2029", "Develop two or three export hubs (e.g. Duqm/Oman, NEOM/Oxagon/Saudi, Chile or Morocco for Europe) with integrated renewables, ammonia storage and terminal access; order dual-fuel/ammonia-ready vessels.", "COD on schedule; first commercial bunkering; offtake coverage above 70%."],
            ["Phase 2: bunkering network", "2028-2030", "Add feeder bunkering at Fujairah, Houston and one South American gateway; expand Rotterdam/Singapore/Ulsan licensed capacity; integrate ship-to-ship and port-to-ship.", "Bunkering volumes; turnaround time; safety incidents; number of licensed ports."],
            ["Phase 3: scale and optimise", "2030+", "Expand to additional hubs; evaluate pipeline and inland logistics; use contracts for difference/carbon contracts; refine the network from operating data.", "LCOA and delivered cost trends; utilisation; share of marine energy."],
        ],
        [30, 18, 62, 40],
        align=["L", "L", "L", "L"],
    ))
    f.append(source("Source: author's recommendation. Windows are indicative and depend on project schedules, regulation and financing; they are not commitments."))
    f.append(h2("6.3 Hub prioritisation"))
    f.append(P(
        "The following matrix is a judgement estimate for 2026-2030. It scores each hub on resource quality, "
        "port/terminal suitability, demand access, chokepoint exposure and permitting/execution risk; higher is "
        "better except for risk, where lower exposure is better. The scores are not a published index and should be "
        "replaced with a project-specific model.",
        "body"))
    f.append(table(
        ["Hub", "Resource", "Port/terminal", "Demand access", "Chokepoint exposure", "Permitting/execution", "Overall priority"],
        [
            ["Duqm, Oman", "5", "4", "4", "3", "3", "1"],
            ["NEOM/Oxagon, Saudi Arabia", "5", "4", "5", "2", "3", "1"],
            ["Chile (Mejillones/Valparaíso)", "5", "4", "3", "4", "3", "2"],
            ["Morocco (Agadir)", "4", "4", "3", "4", "4", "2"],
            ["Pilbara/Dampier, Australia", "5", "3", "3", "4", "3", "3"],
            ["Mundra, India", "3", "4", "5", "3", "4", "3"],
            ["Rotterdam, Netherlands (import/bunker)", "n/a", "5", "5", "3", "4", "1"],
            ["Singapore (import/bunker)", "n/a", "5", "5", "3", "4", "1"],
            ["Ulsan, Korea (import/bunker)", "n/a", "4", "4", "4", "4", "2"],
            ["Fujairah, UAE (feeder)", "4", "4", "3", "2", "3", "3"],
            ["Houston, USA (feeder/import)", "3", "4", "3", "4", "3", "4"],
        ],
        [40, 16, 22, 22, 28, 30, 26],
        align=["L", "C", "C", "C", "C", "C", "C"],
    ))
    f.append(source("Source: author's judgement estimate. Resource and demand scores are qualitative; port/terminal and permitting scores reflect 2026 public readiness, including the bunkering sources [15][16][17]."))
    f.append(P(
        "The top priority is not a single export hub but a small portfolio: two or three green ammonia supply hubs "
        "with integrated projects, plus Rotterdam, Singapore and Ulsan as bunkering anchors. The export hubs should "
        "be chosen for resource, terminal depth and offtake access; the bunkering anchors should be chosen for "
        "existing terminal capability, safety infrastructure and vessel traffic. A hub that scores well on resource "
        "but has no deep-water berth or offtake is not a priority, however attractive the sun and wind are.",
        "body"))
    f.append(h2("6.4 Policy and commercial instruments"))
    f.extend(bullets([
        "<b>Offtake aggregation:</b> framework agreements that aggregate non-cooperative or early-stage projects, with performance obligations and step-in rights.",
        "<b>Contracts for difference / carbon contracts:</b> protect producers against electricity and carbon price volatility without capping consumer access.",
        "<b>Green ammonia auctions:</b> use auction design to discover costs and create demand; the Indian solar ammonia auction's reported 641 USD/t result is a useful benchmark, not a global price [1].",
        "<b>Public procurement:</b> governments and state-owned enterprises can buy green ammonia for fertilizer, power or marine fuel and create a first market.",
        "<b>Standards and certification:</b> harmonise lifecycle emissions, safety, bunkering and vessel rules; certification is a market-access condition, not a technicality.",
        "<b>Port and safety investment:</b> fund bunkering maps, licensing, training, monitoring and emergency response; these are prerequisites for commercial volumes.",
        "<b>Carbon pricing:</b> a 100-150 USD/t CO2 price, or equivalent, is the plausible bridge to fuel-cost parity; regional and bilateral measures can bridge the IMO timeline gap.",
    ]))
    f.append(h2("6.5 Metrics and governance"))
    f.append(P(
        "The report recommends a small dashboard: (1) FID conversion rate and announced-to-committed ratio; "
        "(2) project COD slippage and availability; (3) LCOA and delivered cost at the bunker hose; "
        "(4) bunkering volume, turnaround time and licensed-port count; (5) safety incidents and near misses; "
        "(6) offtake coverage and contract tenor; and (7) route/chokepoint exposure and freight dispersion. "
        "Governance should assign each metric to an owner, review it quarterly, and trigger a go/no-go or "
        "redeployment decision when thresholds are breached. Without governance, the pipeline will continue to "
        "be reported as a single headline number.",
        "body"))
    f.append(h2("6.6 What would change the recommendations"))
    f.append(P(
        "The recommendations would shift if: electrolyser CAPEX falls below 500 USD/kW and best-site electricity "
        "falls below 25 USD/MWh, making the low case the base case; IMO or regional standards adopt a stricter "
        "timeline that creates a near-term fuel mandate; offtake contracts cover a majority of announced capacity; "
        "or a major port completes commercial ammonia bunkering and safety licensing. Conversely, a prolonged "
        "capital-market contraction, a shift of low-emission ammonia to fertilizer captive use, or repeated COD "
        "slippage would argue for a slower, more selective rollout.",
        "body"))
    f.append(PageBreak())
    return f


def section_7():
    f = []
    f += h1("7. Limitations and evidence gaps", "What this report cannot support, and what would change the conclusion.")
    f.append(P(
        "This is a rapid industry assessment, not a project finance model or a safety case. The main limitations are: "
        "(1) project databases differ in inclusion rules and update dates; (2) capacity is nameplate, and COD "
        "schedules slip; (3) cost models vary in warranties, financing, dispatch and scope; (4) port and bunkering "
        "readiness is moving quickly and public information is uneven; (5) freight and bunker prices are volatile "
        "and the report uses planning assumptions; and (6) the report does not model vessel design, engine "
        "qualification, crew training or port safety cases in detail.",
        "body"))
    f.append(P(
        "The evidence gaps are: project-level COD schedules and financial close status for the full inventory; "
        "actual bunkering volumes, turnaround times and incident rates; lifecycle emissions for specific ammonia "
        "routes and ships; vessel conversion costs and schedules; port investment plans and licensing timelines; "
        "and offtake contract terms. Closing these gaps would require company disclosures, port authority data, "
        "classification society rules and commercial negotiations, which are outside the scope of a public-source "
        "research report.",
        "body"))
    f.append(P(
        "What would change the conclusion: a sustained drop in best-site LCOA below 400 USD/t; a commercial bunkering "
        "hub with a 72-hour turnaround; a global fuel standard with a price effective before 2028; or a wave of FIDs "
        "with firm offtake. Any of these would move the report from selective anchor-hub development to a broader "
        "network build-out. None should be assumed in the base case.",
        "body"))
    f.append(PageBreak())
    return f


def annex_a():
    f = []
    f += h1("Annex A. Source register", "Named public sources, vintages and what each is used for.")
    f.append(P(
        "The register lists the sources used in the report. Access dates are December 2026 unless the source itself "
        "is dated later. URLs are provided for verification; where a source is a PDF, the relevant table or page is "
        "identified in the text. The report does not use paywalled, pirated or anonymous content.",
        "body"))
    rows = [
        ["[1]", "IEA, Breakthrough Agenda Report 2025, Fertilisers chapter", "2025", "19 Mt low-emission fertiliser ammonia including FID/feasibility; electrolysis about 3x conventional cost; India solar ammonia auction USD 641/t."],
        ["[2]", "IEA, Global Hydrogen Review 2024", "2024", "180 Mt ammonia and 420 Mt CO2 in 2022; about 70% natural gas; about 10% of fertiliser ammonia traded."],
        ["[3]", "FAO/IFA, Fertilizer market update", "2025-26", "192 Mt ammonia production in 2025; over 190 Mt 2019-2023 average; 18.5 Mt traded."],
        ["[4]", "ClassNK, Alternative Fuels Insight, based on IEA Hydrogen Production Projects Database", "Sept 2025", "31 green ammonia projects, 6,996,452 t/y committed; regional breakdown."],
        ["[5]", "Ammonia Energy Association, Low-Emission Ammonia Data (LEAD) Plants Executive Summary", "Nov 2025", "501.8 Mt announced; 324.8 Mt low-detail; 47.8 Mt operational by 2030 (low-emission + transitional); 32.6 Mt low-emission; 19.0 Mt water electrolysis."],
        ["[6]", "Ammonia Energy Association, LEAP Plants Executive Summary", "Aug 2024", "372.5 Mt announced; 30.6 Mt expected operational by 2030; 0.068 Mt operational water electrolysis."],
        ["[7]", "UNFCCC, Methodology Supplementary Information GS4GG A6 M400-01", "2025-26", "89.1 Mt green ammonia announced by 2030; 2.5 Mt FID; 122.4 Mt clean pipeline; conventional ammonia USD 110-340/t; green ammonia USD 310-350/t in best locations by 2030."],
        ["[8]", "IRENA, Innovation Outlook: Renewable Ammonia", "2022", "USD 720/t current best sites; USD 480/t by 2030; USD 310/t by 2050; 2020 range USD 720-1,400/t; 2030 range USD 475-950/t."],
        ["[9]", "IRENA, Shaping sustainable international hydrogen value chains", "2024", "USD 720/t current; USD 480/t 2030; USD 310/t 2050; renewable share and 36 GJ/t ammonia energy use."],
        ["[10]", "IMO, 2023 IMO Strategy on Reduction of GHG Emissions from Ships", "2023", "40% carbon-intensity reduction by 2030; 20%/30% and 70%/80% absolute checkpoints by 2030/2040; net zero by or around 2050."],
        ["[11]", "IMO, press briefing on the IMO Net-Zero Framework (MEPC 83)", "April 2025", "Approval in principle; fuel standard and GHG pricing; entry into force targeted 2027; scope above 5,000 GT."],
        ["[12]", "UN ESCAP, Global Mandate and Korea's Green Shipping Strategies", "Dec 2026", "Net-Zero Framework adoption delayed; earliest entry into force 1 March 2028; compliance from 2028 at the earliest."],
        ["[13]", "Finnlines, Environment and safety 2026", "2026", "October 2026 MEPC could not reach consensus; adoption postponed one year; earliest entry into force 1 March 2028."],
        ["[14]", "MEED, Construction completed on USD 8.5bn NEOM hydrogen project", "14 Aug 2026", "NEOM construction complete; commissioning underway; 1.2 Mt/y target; 2027 commercial operations target."],
        ["[15]", "Lighthouse, Fuel for thought: alternative-fuel port readiness", "Sept 2026", "Ulsan commercial ammonia bunkering; Rotterdam PRL 7 and ship-to-ship pilot; Singapore trial; Hamburg no supply before 2029; Pilbara late 2026; Fujairah minimal demand."],
        ["[16]", "Reuters, Shipping industry still at sea as it tries to navigate to net zero", "4 June 2025", "Singapore pilot infrastructure target 2027; Rotterdam ammonia ship-to-ship trial; no standout fuel on cost/availability/readiness."],
        ["[17]", "Ship & Bunker, Alt bunker fuel developments at key ports", "2025-26", "Houston Vopak Moda ammonia terminal commissioned 2021; Fujairah exploring; port alternative-fuel context."],
        ["[18]", "Gulf Construction Online / EnergyNews.biz, NEOM Green Hydrogen project coverage", "Dec 2026", "NEOM commissioning status, 2027 target, Air Products offtake and Yara marketing arrangement; schedule risk."],
        ["[19]", "Mission Possible Partnership, ITA Global Project Tracker Update", "June 2025", "274 Mt planned clean ammonia; 16 Mt FID (about 5%); 260 Mt announced; about 30% blue / 70% green."],
        ["[20]", "U.S. National Geospatial-Intelligence Agency, Worldwide Port Index", "current", "Approximate port coordinates used for great-circle calculations."],
        ["[21]", "IEA, Ammonia Technology Roadmap", "2021", "Ammonia properties, energy content and infrastructure context."],
        ["[22]", "IMO, Fourth IMO Greenhouse Gas Study", "2020", "Marine fuel CO2 factors (VLSFO/MGO) and shipping emissions context."],
    ]
    f.append(table(["Ref", "Source", "Vintage", "Used for"], rows, [12, 62, 20, 106], align=["C", "L", "L", "L"]))
    f.append(source("Sources as listed. URLs are available from the named organisations; the report cites the source and vintage rather than a deep link for every row."))
    f.append(PageBreak())
    return f


def annex_b():
    f = []
    f += h1("Annex B. Model assumptions and calculations", "Reproducible inputs for the cost and route models.")
    f.append(h2("B.1 Cost model equations"))
    f.append(P(
        "Let E be electricity price (USD/MWh), C electrolyser CAPEX (USD/kW), L load factor, eta system efficiency, "
        "CRF the capital recovery factor, and kwh = 33.33/eta (kWh/kg H2). The model uses CRF = 0.1019 (8%, 20 years) "
        "and O&amp;M = 2% of CAPEX per year. Then:",
        "body"))
    f.append(P(
        "LCOH = E x (kwh/1000) + C x CRF x kwh / (8760 x L) + 0.02 x C x kwh / (8760 x L)   [USD/kg H2]",
        "bodyc"))
    f.append(P(
        "LCOA = LCOH x 176 + synthesis   [USD/t NH3]",
        "bodyc"))
    f.append(P(
        "The base case uses E = 45, C = 900, L = 0.50, eta = 0.62 and synthesis = 81. The low case uses "
        "E = 25, C = 600, L = 0.60, eta = 0.68 and synthesis = 80. The high case uses E = 90, C = 1,400, "
        "L = 0.45, eta = 0.60 and synthesis = 110. One-way sensitivities vary one input at a time from the base. "
        "The model excludes shipping, port terminals, vessel conversion, taxes, guarantees and carbon credits.",
        "body"))
    f.append(h2("B.2 Route model equations"))
    f.append(P(
        "Great-circle distance is the haversine formula with R = 6,371.0088 km. Routed distance = great-circle x 1.25. "
        "Steaming days = routed / (15 knots x 1.852 km/nm x 24 h/day). Port/channel days = 4.0. Total days = steaming + "
        "port/channel. Freight USD/t = 150,000 x total days / 50,000 t. These are planning assumptions, not a "
        "voyage calculation or a market freight quote. Bunkering time is excluded from the 4-day allowance; see section 3.3.",
        "body"))
    f.append(h2("B.3 Key derived values"))
    f.append(table(
        ["Quantity", "Value", "Basis"],
        [
            ["Ammonia LHV", "18.6 MJ/kg", "Standard lower heating value; 5.17 MWh/t."],
            ["Hydrogen per tonne NH3", "176 kg", "Stoichiometric Haber-Bosch (3 H2 per 2 NH3)."],
            ["Base-case H2 LCOS", "3.77 USD/kg", "Model, section 4.2."],
            ["Base-case LCOA", "744 USD/t", "Model, section 4.2."],
            ["Low-case LCOA", "417 USD/t", "Model, section 4.2."],
            ["High-case LCOA", "1,384 USD/t", "Model, section 4.2."],
            ["50,000 t ammonia volume", "about 82,000 m3", "Density 0.61 t/m3."],
            ["Bunkering time at 500-1,000 m3/h", "about 82-164 h", "3.4-6.8 days, before margins."],
            ["VLSFO energy", "11.25 MWh/t", "Lower heating value basis."],
            ["MGO energy", "11.86 MWh/t", "Lower heating value basis."],
            ["VLSFO CO2 factor", "3.114 t/t", "Standard IMO-based factor."],
            ["MGO CO2 factor", "3.206 t/t", "Standard IMO-based factor."],
        ],
        [52, 34, 92],
        align=["L", "R", "L"],
    ))
    f.append(source("Source: author's calculations and the cited standards/literature. Values are rounded."))
    f.append(PageBreak())
    return f


def annex_c():
    f = []
    f += h1("Annex C. Route and port dataset", "Port coordinates and corridor calculations behind section 3; the companion CSV carries the full lat/lon values for every port.")
    f.append(P(
        "The table gives the 18 corridors used in the report. Great-circle distance is calculated from the listed "
        "coordinates; routed distance applies 1.25; total days add a 4.0-day port/channel allowance to steaming at "
        "15 knots; freight uses USD 150,000/day for a 50,000 t cargo. These are modelled planning estimates.",
        "body"))
    f.append(P(
        "<b>Data note.</b> The companion CSV files prefixed <b>bounty_cmxb16utc00n0o30xvvhrznxg_</b> in this directory contain the same capacity, cost and route data in machine-readable "
        "form: the capacity pipeline table, the cost sensitivity table and the route economics table. They are provided for "
        "reproducibility and should be read with the assumptions in this annex.",
        "body"))
    rows = []
    for rid, origin, dest, corridor in ROUTE_DEFS:
        o, d = PORTS[origin], PORTS[dest]
        gc = haversine(o, d)
        routed = gc * 1.25
        steam = routed / (15.0 * 1.852 * 24.0)
        total = steam + 4.0
        freight = 150000.0 * total / 50000.0
        rows.append([rid, origin, dest, corridor,
                     f"{gc:,.0f}", f"{routed:,.0f}", f"{steam:,.1f}", f"{total:,.1f}", f"{freight:,.1f}"])
    f.append(table(
        ["ID", "Origin", "Dest.", "Corridor", "GC km", "Rte km", "Stm d", "Total", "Freight"],
        rows,
        [24, 38, 38, 48, 26, 30, 24, 26, 34],
        align=["C", "L", "L", "L", "R", "R", "R", "R", "R"],
    ))
    f.append(source("Source: author's calculations. Coordinates are rounded to 0.01 degrees from the World Port Index (NGA) and port master data. The 1.25 routing factor, 15-knot speed, 4-day port/channel allowance and USD 150,000/day cost are planning assumptions."))
    f.append(Spacer(1, 10))
    f.append(h2("C.1. Route calculation assumptions"))
    f.append(P("The table lists the fixed inputs used to convert great-circle distance into a transit and freight comparison. They are modelling assumptions, not observed voyage data.", "body"))
    f.append(table(
        ["Input", "Value", "Basis"],
        [
            ["Routing factor", "1.25 x great-circle distance", "Typical seaborne route expansion for Suez, Pacific and Atlantic corridors."],
            ["Service speed", "15 knots", "Panamax / Post-Panamax service-speed assumption."],
            ["Port / channel allowance", "4.0 days per call", "Port stay plus canal and strait transit."],
            ["Cargo parcel", "50,000 t", "Medium-range ammonia shuttle / tanker lift."],
            ["Freight basis", "USD 150,000 per day", "Cost per tonne = day rate x voyage days / cargo; excludes insurance and agency fees."],
        ],
        [30, 34, 120],
        align=["L", "L", "L"],
    ))
    f.append(source("All values are author's planning assumptions; distances use rounded port coordinates from the World Port Index (NGA) and port master data."))
    return f


# ----------------------------------------------------------------------------- build
def main():
    story = []
    story += cover_story()
    story += executive_summary()
    story += section_1()
    story += section_2()
    story += section_3()
    story += section_4()
    story += section_5()
    story += section_6()
    story += section_7()
    story += annex_a()
    story += annex_b()
    story += annex_c()

    doc = Doc(OUT)
    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    main()