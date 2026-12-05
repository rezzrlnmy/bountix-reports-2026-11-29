#!/usr/bin/env python3
"""Build the research report PDF for bounty cmx4lf2c6023dkc2pfed7ntiq."""
import os
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate,
)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
OUT = os.path.join(BASE, "bountix_cmx4lf2c6023dkc2pfed7ntiq.pdf")
CONTENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "report_cmx4lf2c6023dkc2pfed7ntiq.md")

NAVY = colors.HexColor("#14304f")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#e8eef2")
GREY = colors.HexColor("#5b6770")


def rich(t):
    """Escape text and support **bold** markers."""
    parts = re.split(r"(\*\*.*?\*\*)", t)
    out = []
    for p in parts:
        if p.startswith("**") and p.endswith("**") and len(p) > 4:
            out.append("<b>" + escape(p[2:-2]) + "</b>")
        else:
            out.append(escape(p))
    return "".join(out)


def P(t, style="body"):
    return Paragraph(rich(t), STYLES[style])


def H1(t):
    return Paragraph(rich(t), STYLES["h1"])


def H2(t):
    return Paragraph(rich(t), STYLES["h2"])


def H3(t):
    return Paragraph(rich(t), STYLES["h3"])


def B(t):
    return Paragraph(rich(t), STYLES["bullet"], bulletText="\u2022")


def table(data, widths, header=True, font=7.4, first_col_bold=False):
    scale = 174.0 / sum(widths)
    col_widths = [w * scale * mm for w in widths]
    rows = []
    for i, row in enumerate(data):
        cells = []
        for j, c in enumerate(row):
            st = "th" if (header and i == 0) else "td"
            if j == 0 and first_col_bold and not (header and i == 0):
                st = "tdb"
            cells.append(Paragraph(rich(c), STYLES[st]))
        rows.append(cells)
    t = Table(rows, colWidths=col_widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9fb0bc")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        cmds += [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ]
    t.setStyle(TableStyle(cmds))
    return t


def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 12 * mm, "Global supply-chain resilience strategies in SME food manufacturing")
    canv.drawRightString(192 * mm, 12 * mm, "Page %d" % doc.page)
    canv.setStrokeColor(colors.HexColor("#c8d2d8"))
    canv.setLineWidth(0.4)
    canv.line(18 * mm, 16 * mm, 192 * mm, 16 * mm)
    canv.restoreState()


STYLES = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=22, leading=27,
                           textColor=NAVY, alignment=TA_CENTER, spaceAfter=6),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=12.5, leading=17,
                              textColor=TEAL, alignment=TA_CENTER, spaceAfter=10),
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15.5, leading=19,
                        textColor=NAVY, spaceBefore=14, spaceAfter=7),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=15,
                        textColor=NAVY, spaceBefore=10, spaceAfter=5),
    "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.2, leading=13,
                        textColor=colors.HexColor("#2b4a63"), spaceBefore=8, spaceAfter=4),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=13.4,
                          alignment=TA_JUSTIFY, spaceAfter=5.5),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.4, leading=13.2,
                            alignment=TA_JUSTIFY, leftIndent=11, bulletIndent=2, spaceAfter=3),
    "th": ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.2, leading=9,
                        textColor=colors.white),
    "td": ParagraphStyle("td", fontName="Helvetica", fontSize=7.0, leading=9),
    "tdb": ParagraphStyle("tdb", fontName="Helvetica-Bold", fontSize=7.0, leading=9),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8.2, leading=11.5,
                           textColor=GREY, alignment=TA_JUSTIFY, spaceAfter=4),
    "kicker": ParagraphStyle("kicker", fontName="Helvetica-Bold", fontSize=9, leading=12,
                            textColor=TEAL, alignment=TA_CENTER, spaceAfter=4),
    "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=9.2, leading=13.5,
                          alignment=TA_CENTER, textColor=colors.HexColor("#2b3a45")),
}


T1 = table(
    [
        ["Region", "Dominant structural constraint", "Strategies most often documented",
         "Observed association with recovery / margin outcome", "Evidence strength", "Principal risk of the strategy"],
        ["Europe", "Tight labour and energy costs; strong compliance load; fragmented retail buyers",
         "Near-shoring within EU; dual sourcing; forward contracts; inventory pooling via distributors",
         "Mixed: faster recovery where contracts were long-dated; margin pressure where compliance costs rose faster than prices",
         "Moderate", "Compliance-driven complexity can outweigh resilience gains for small firms"],
        ["North America", "High input and freight costs; concentrated retail and packaging supply",
         "Multi-sourcing; near-shoring to Mexico/Canada; safety-stock recalibration; supplier audit programmes",
         "Faster recovery associated with dual sourcing and retained supplier relationships; margin erosion where buffer cost was not passed through",
         "Moderate", "Buffer investment can be stranded if demand normalises"],
        ["Sub-Saharan Africa", "Weak cold chain, road and storage infrastructure; thin working capital",
         "Local/regional sourcing; smaller, more frequent batches; mobile money payments; informal distributor relationships",
         "Mixed: proximity and local sourcing reduced exposure, but low buffer capacity limited protection against price spikes",
         "Limited", "Local sourcing can narrow choice and raise unit cost"],
        ["Southeast Asia", "Export dependence; concentrated processing clusters; pandemic lockdowns",
         "Dual sourcing; inventory recalibration; digital order tracking; multi-country logistics routing",
         "Moderate: firms with digital visibility and at least two routing options recovered faster; those single-routed were exposed",
         "Moderate", "Digitalisation requires capital and data discipline SMEs may lack"],
        ["Latin America", "Exchange-rate volatility; long inland distances; concentrated imports",
         "Local sourcing; forward contracts in local currency; safety stock; near-shoring to Mexico/USMCA",
         "Mixed: local sourcing and currency hedging helped; firms without pricing power absorbed input-cost rises",
         "Limited to moderate", "Hedging and contracts require credit access SMEs may not have"],
    ],
    [20, 30, 38, 42, 20, 28], font=7.0,
)

T2 = table(
    [
        ["Strategy", "Mechanism", "Cost / trade-off", "Fit for an SME with no dedicated supply-chain team",
         "Evidence grade"],
        ["Dual / multi-sourcing", "A second qualified source substitutes when the first fails",
         "Duplicate qualification, dual inventory and possibly higher unit price",
         "High for low-volume SKUs; use a split-qualification list, not full parallel lines",
         "Strong"],
        ["Near-shoring / proximity", "Shorter lead times and fewer hand-offs",
         "Higher unit cost or loss of scale economies; requires a viable local base",
         "Medium: realistic where a qualified supplier exists within the delivery radius",
         "Moderate"],
        ["Safety-stock recalibration", "Buffer absorbs lead-time and demand variability",
         "20\u201330% of buffer value per year in carrying cost (estimate); capital tied up",
         "High only for a small basket of critical inputs; otherwise consumes liquidity",
         "Strong"],
        ["Demand and lead-time data", "Better forecasts reduce the buffer needed for the same service level",
         "Time, basic software and discipline; low capital cost",
         "High: the cheapest leverage for a two-person team",
         "Strong"],
        ["Collaborative relationships", "Information sharing and joint planning with suppliers and customers",
         "Requires trust, contract clarity and time",
         "Medium-high where a small number of partners can be embedded",
         "Moderate"],
        ["Digital visibility", "Shared traceability and stock-position data",
         "Integration cost; data quality; vendor lock-in",
         "Low-medium: start with one critical lane and one shared template",
         "Moderate"],
        ["Contractual risk allocation", "Price formulas, force-majeure clauses and volume commitments",
         "Legal cost; inflexibility; relationship strain",
         "Medium: standard clauses plus a review at renewal",
         "Moderate"],
    ],
    [28, 36, 40, 42, 28], font=7.0,
)

T3 = table(
    [
        ["Risk", "Pathway", "Regional exposure", "Mitigation", "Indicator"],
        ["Single-source failure", "One supplier, one plant, one lane stops",
         "All regions; highest in North America and Southeast Asia where export dependence is high",
         "Dual-source critical SKUs; document qualification steps", "Share of critical SKUs with a qualified alternate"],
        ["Freight and fuel shock", "Rate spikes raise landed cost and delay orders",
         "Global; worst for import-dependent Southeast Asia and Latin America",
         "Index-linked clauses; blended transport modes; staged inventory", "Freight cost as % of COGS"],
        ["Input-price pass-through failure", "Input costs rise but pricing power is weak",
         "Latin America and Sub-Saharan Africa where margins are thin",
         "Formula pricing; forward contracts; product-mix review", "Gross margin variance to plan"],
        ["Cold-chain and shelf-life loss", "Heat, handling or storage failures spoil batches",
         "Sub-Saharan Africa; tropical Southeast Asia",
         "Cold-chain audit; shorter order cycles; buffer for fast lines only", "Post-receipt loss rate"],
        ["Working-capital squeeze", "Inventory and receivables absorb cash during disruption",
         "All regions; acute where credit is scarce",
         "Supply-chain finance; staged buffer; customer payment terms review", "Cash conversion cycle"],
        ["Compliance and documentation burden", "Due-diligence and traceability rules raise fixed costs",
         "Europe and North America; suppliers to these markets worldwide",
         "Tier-1 data template; shared audits; clarify scope with customers", "Hours per audit / compliance cost per SKU"],
        ["Demand shift or product-market loss", "Customers change channels or reformulate",
         "Global; acute for plant-based and niche processed lines",
         "Portfolio review; flexible co-manufacturing; pre-agreed capacity", "SKU revenue concentration"],
    ],
    [28, 40, 38, 42, 24], font=7.0,
)




def build():
    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm, topMargin=19 * mm, bottomMargin=19 * mm,
        title="Global supply-chain resilience strategies in SME food manufacturing, 2020-2023",
        author="Research Desk",
        subject="Research report on SME food-manufacturer resilience responses",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

    with open(CONTENT, encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    story = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].rstrip("\n")
        s = line.strip()
        if not s:
            i += 1
            continue
        if s == "[[PAGEBREAK]]":
            story.append(PageBreak())
            i += 1
            continue
        if s.startswith("[[TABLE:"):
            name = s[len("[[TABLE:"):-2]
            if name == "T1":
                story.append(T1)
            elif name == "T2":
                story.append(T2)
            elif name == "T3":
                story.append(T3)
            story.append(Spacer(1, 6))
            i += 1
            continue
        if s.startswith("### "):
            story.append(H3(s[4:]))
        elif s.startswith("%T "):
            story.append(Paragraph(rich(s[3:]), STYLES["title"]))
        elif s.startswith("%S "):
            story.append(Paragraph(rich(s[3:]), STYLES["subtitle"]))
        elif s.startswith("%K "):
            story.append(Paragraph(rich(s[3:]), STYLES["kicker"]))
        elif s.startswith("%M "):
            story.append(Paragraph(rich(s[3:]), STYLES["meta"]))
        elif s.startswith("## "):
            story.append(H2(s[3:]))
        elif s.startswith("# "):
            story.append(H1(s[2:]))
        elif s.startswith("- "):
            story.append(B(s[2:]))
        elif s.startswith("> "):
            story.append(Paragraph(rich(s[2:]), STYLES["small"]))
        else:
            story.append(P(s))
        i += 1

    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    build()