#!/usr/bin/env python3
# Build the Bountix research report PDF.
import os, re, glob
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, Image, PageBreak, KeepTogether, NextPageTemplate)

WORK = "/root/.hermes/cache/scratch/bountix-reports/work"
OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8abs07049hkc2pocvj71z7.pdf"
os.makedirs(os.path.join(WORK, "figs"), exist_ok=True)

# ---------------------------------------------------------------- figures
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import date

FIGS = os.path.join(WORK, "figs")

def fig1():
    labels = ["Self-fulfilment", "3PL", "Drop-shipping", "Hybrid", "Marketplace"]
    mid = [22, 19, 23, 17, 16]
    lo = [18, 14, 16, 13, 12]
    hi = [28, 24, 30, 22, 20]
    y = range(len(labels))
    fig, ax = plt.subplots(figsize=(8.2, 3.6), dpi=200)
    ax.barh(list(y), mid, xerr=[ [m-l for m,l in zip(mid,lo)], [h-m for m,h in zip(mid,hi)] ],
            color=["#4c6ef5", "#2f9e44", "#e8590c", "#7048e8", "#0b7285"],
            capsize=4, alpha=0.9)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("Illustrative total fulfilment cost per order (GBP, excluding goods)", fontsize=8)
    ax.set_title("Figure 1. Illustrative cost bands per order (retail price GBP 60)", fontsize=9.5)
    ax.grid(axis="x", alpha=0.25)
    ax.text(0.99, -0.28, "Author's estimate from published fee structures; not a quotation.",
            transform=ax.transAxes, ha="right", fontsize=6.5, style="italic")
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "fig1_cost.png"), bbox_inches="tight")
    plt.close(fig)

def fig2():
    labels = ["Coresight\n2023", "ICSC\n2024", "NRF/Appriss\n2023", "NRF/Happy\nReturns 2024"]
    online = [24.4, 22.0, 17.6, 16.9]
    instore = [None, 6.2, 10.02, None]
    x = range(len(labels)); w = 0.38
    fig, ax = plt.subplots(figsize=(8.2, 3.6), dpi=200)
    ax.bar([i - w/2 for i in x], online, width=w, label="Online apparel / retail", color="#c92a2a", alpha=0.9)
    ax.bar([i + w/2 for i in x], [v if v else 0 for v in instore], width=w,
           label="In-store", color="#1971c2", alpha=0.9)
    for i, v in enumerate(online):
        ax.text(i - w/2, v + 0.6, f"{v:g}", ha="center", fontsize=6.5)
    for i, v in enumerate(instore):
        if v:
            ax.text(i + w/2, v + 0.6, f"{v:g}", ha="center", fontsize=6.5)
    ax.set_xticks(list(x)); ax.set_xticklabels(labels, fontsize=7)
    ax.set_ylabel("Return rate (% of sales)", fontsize=8)
    ax.set_title("Figure 2. Published return rates by channel, United States", fontsize=9.5)
    ax.legend(fontsize=7); ax.grid(axis="y", alpha=0.25)
    ax.text(0.99, -0.30, "Different bases: orders, items and sales value. Do not average.",
            transform=ax.transAxes, ha="right", fontsize=6.5, style="italic")
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "fig2_returns.png"), bbox_inches="tight")
    plt.close(fig)

def fig3():
    events = [
        (date(2021, 7, 1), "IOSS introduced"),
        (date(2025, 8, 29), "US de minimis suspended (all countries)"),
        (date(2026, 7, 1), "EU EUR 3 duty on low-value consignments"),
        (date(2027, 7, 1), "US Section 321 repealed for commercial shipments"),
        (date(2028, 6, 30), "EU Member States transpose IOSS change"),
        (date(2028, 7, 1), "EU IOSS EUR 150 threshold removed"),
        (date(2030, 12, 1), "EU Commission review deadline"),
        (date(2034, 3, 1), "Data Hub mandatory for all traders"),
    ]
    fig, ax = plt.subplots(figsize=(9.2, 3.4), dpi=200)
    ax.hlines(0, date(2020, 1, 1), date(2035, 1, 1), color="#343a40", lw=2)
    for i, (d, lab) in enumerate(events):
        ax.plot([mdates.date2num(d)], [0], "o", color="#1971c2", ms=5, zorder=3)
        ax.annotate(lab, (mdates.date2num(d), 0), xytext=(0, 18 if i % 2 == 0 else -34),
                    textcoords="offset points", ha="center", fontsize=6,
                    arrowprops=dict(arrowstyle="-", lw=0.6, color="#868e96"))
    ax.set_ylim(-1, 1); ax.axis("off")
    ax.set_title("Figure 3. De minimis and low-value import compliance milestones", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "fig3_timeline.png"), bbox_inches="tight")
    plt.close(fig)

# ---------------------------------------------------------------- tables
T1 = [
    ["Cost component", "Typically borne by", "Scales with", "Model variation"],
    ["Goods value", "Retailer (inventory)", "Units sold", "Same across models; affects duty base"],
    ["Inbound freight and insurance", "Retailer or supplier", "Weight/volume, route", "Direct supply can be higher per unit"],
    ["Customs duty, VAT and clearance", "Importer / deemed supplier", "Value, classification", "Marketplace may act as deemed supplier"],
    ["Inbound handling and storage", "Fulfilment node", "Units, cubic, dwell time", "3PL converts fixed to variable"],
    ["Pick, pack and outbound", "Node operator", "Orders, units", "Per-order charges; minimums possible"],
    ["Last-mile delivery", "Retailer or platform", "Orders, zone, service level", "Marketplace may subsidise"],
    ["Returns and recovery", "Retailer or platform", "Return rate, category", "Weakest in drop-shipping"],
    ["Payment, platform and technology", "Retailer or marketplace", "GMV, orders", "Marketplace commission bundles several costs"],
]

T2 = [
    ["Model", "Speed potential", "Main cost driver", "Border/customs exposure", "Best fit"],
    ["Self-fulfilment", "High where node is local", "Space, labour, capital", "Depends on import location", "High-volume, dense-market brands"],
    ["3PL", "High where node is near customer", "Per-order and per-unit charges", "Node location determines clearance", "Multi-market, seasonal peaks"],
    ["Drop-shipping", "Low to medium; supplier-dependent", "Per-order fee and unit price", "High; every parcel clears", "Long tail, test items"],
    ["Hybrid", "High for stocked SKUs", "Split rates and integration", "Depends on node per SKU", "Large assortments"],
    ["Marketplace", "High where platform stocks", "Commission and fulfilment fees", "Often absorbed by platform", "Bundled demand and logistics"],
]

T3 = [
    ["Model", "Returns capability", "Main cost driver", "Key risk", "Evidence / example"],
    ["Self-fulfilment", "Highest control over grading", "Space, labour, processing", "Insufficient returns capacity", "In-house grading and restock"],
    ["3PL", "Good, if specified", "Volume, grading, transport", "Throughput over recovery value", "Contract grading and SLAs"],
    ["Drop-shipping", "Weakest", "Return to supplier, restocking fees", "Refused returns, cross-border address", "Can convert return into lost sale"],
    ["Hybrid", "Good if routed by SKU", "Multiple returns paths", "Operational complexity", "Local returns for best sellers"],
    ["Marketplace", "Platform-provided", "Platform fees and refunds", "Limited grading control, aggregated data", "Consolidated returns rate"],
]

T4 = [
    ["Market", "Rule or threshold", "Rate or charge", "Effective date", "Source"],
    ["EU", "IOSS threshold EUR 150 for VAT and duty", "No duty below EUR 150 (until 2026)", "From 1 July 2021", "European Commission (2026a, 2026b)"],
    ["EU", "EUR 3 per item on consignments up to EUR 150", "EUR 3 per item, temporary", "From 1 July 2026 to 1 July 2028", "Council Regulation (EU) 2026/382"],
    ["EU", "IOSS threshold removed; Data Hub mandatory", "VAT aligned with customs", "From 1 July 2028; all traders 1 March 2034", "European Commission (2026a, 2026c)"],
    ["US", "Section 321 de minimis USD 800", "Duty suspended for all countries", "29 August 2025", "Executive Order 14324"],
    ["US", "Section 321 repealed for commercial shipments", "Normal duty and clearance", "1 July 2027", "P.L. 119-21"],
    ["Australia", "Low-value imported goods", "10% GST; consignments over A$1,000 at border", "1 July 2018", "Australian Taxation Office (2024)"],
    ["UK", "Third-country apparel duty", "12% UK Global Tariff; 20% import VAT; 0% with origin", "Ongoing", "HM Revenue & Customs (2026)"],
    ["China", "Cross-border e-commerce exports", "2.15 trillion yuan in 2024, +16.9%", "2024", "Xinhua (2025)"],
]

T5 = [
    ["Country", "Example and model", "Public evidence", "Source"],
    ["United Kingdom", "ASOS: Partner Fulfils, ASOS Fulfilment Services, first-party; GXO at Barnsley to 2034", "More than 16 million customers served annually; Barnsley hub since 2013", "ASOS plc (2025); Retail Gazette (2026)"],
    ["United Kingdom", "boohoo / Debenhams Group: US DC with DHL; marketplace model", "1.1 million sq ft Elizabethtown; ~1,000 hires; FY2025 revenue GBP 790.3m, operating loss GBP 241.4m", "DHL Supply Chain (2022); Boohoo Group (2025)"],
    ["Germany", "Zalando: owned network plus ZEOS partner fulfilment", "14 fulfilment centres in seven countries after Erfurt closure; 60m+ customers, 29 markets", "Zalando SE (2026a)"],
    ["Netherlands / EU", "Marks & Spencer via ZEOS across 22 markets", "Delivery cost down up to 58%; returns 35 to 8 days", "WWD (2026)"],
    ["Spain", "Inditex: centralised Zaragoza hub", "34m garments storage, 360m distribution, 48-hour maximum, air 36% of outflows", "Investigaciones Geográficas (2014)"],
    ["United States", "ASOS Dallas site; boohoo Elizabethtown; Amazon FBA", "FBA 70% lower per-unit shipping than comparable premium carrier options", "ASOS plc (2025); Amazon (2024)"],
    ["China", "Shein: direct-from-factory, small batches", "~7,500 contract manufacturers; 90%+ of net revenue from mainland warehouses; fulfilment expense +47.7%", "Fashion United (2026)"],
    ["Japan", "transcosmos one-stop cross-border fulfilment", "46 countries and 169 regions, including customs and returns", "transcosmos (n.d.)"],
]

T6 = [
    ["Model", "Cost", "Speed", "Control", "Scalability", "Complexity", "Returns", "Fit for independent"],
    ["Self-fulfilment", "Low at high volume, high fixed", "Good if local", "Highest", "Low", "High", "Good", "Niche"],
    ["3PL", "Balanced, variable", "Good if near customer", "Moderate", "High", "Moderate", "Good if specified", "Strong default"],
    ["Drop-shipping", "Low fixed, high per-order", "Low to medium", "Low", "Medium", "Low", "Weakest", "Long tail only"],
    ["Hybrid", "Lowest average if managed", "High for stocked SKUs", "Moderate to high", "High", "Very high", "Good if routed", "Strong for range"],
    ["Marketplace", "Low marginal, bundled", "High if platform stocks", "Low", "High", "Low", "Platform-provided", "Channel, not ownership"],
]

T7 = [
    ["Profile", "Indicative volume", "Suggested default", "Review trigger"],
    ["Small, long tail, limited capital", "Under ~500 orders/month", "Marketplace or drop-shipping for test items; domestic stock for core", "Return rate above 25%, or volume above 500/month"],
    ["Mid-sized independent", "5,000-20,000 orders/month", "3PL in primary market; hybrid for second market", "Peak-season misses, or returns cost above 8% of net sales"],
    ["Multi-market brand", "20,000+ orders/month", "Hybrid with 3PL per region and one control plane", "Duty or customs change, or service-level breach"],
    ["Platform-led seller", "Depends on platform", "Platform fulfilment, with direct store for key accounts", "Fee change, data access limit, or brand-experience pressure"],
]

TABLES = {1: T1, 2: T2, 3: T3, 4: T4, 5: T5, 6: T6, 7: T7}

# ---------------------------------------------------------------- document
styles = getSampleStyleSheet()
body = ParagraphStyle("body", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.3,
                     leading=13.2, alignment=TA_JUSTIFY, spaceAfter=5)
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16,
                   leading=20, spaceBefore=12, spaceAfter=7, textColor=colors.HexColor("#102a43"))
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12,
                   leading=15, spaceBefore=9, spaceAfter=4, textColor=colors.HexColor("#1d3557"))
title = ParagraphStyle("title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=23,
                      leading=27, alignment=TA_CENTER, spaceAfter=8)
subtitle = ParagraphStyle("subtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=12.5,
                         leading=16, alignment=TA_CENTER, textColor=colors.HexColor("#334e68"))
small = ParagraphStyle("small", parent=styles["Normal"], fontSize=8, leading=10, alignment=TA_CENTER,
                      textColor=colors.HexColor("#486581"))
caption = ParagraphStyle("caption", parent=styles["Normal"], fontSize=7.8, leading=9.6,
                        alignment=TA_LEFT, spaceBefore=2, spaceAfter=8, textColor=colors.HexColor("#243b53"))
toc = ParagraphStyle("toc", parent=styles["Normal"], fontSize=9, leading=13)
cell = ParagraphStyle("cell", parent=styles["Normal"], fontSize=6.9, leading=8.2)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")

def p(txt, style=body):
    txt = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", txt)
    return Paragraph(txt, style)

def make_table(data, widths, header_bg="#1d3557"):
    rows = []
    for i, r in enumerate(data):
        rows.append([Paragraph(str(c), cellb if i == 0 else cell) for c in r])
    t = Table(rows, colWidths=widths, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(header_bg)),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9fb3c8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f0f4f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t

def header_footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(colors.HexColor("#486581"))
    canv.drawString(18 * mm, 282 * mm, "Cross-Border E-Commerce Fulfilment Models for Independent Fashion Retailers")
    canv.drawRightString(192 * mm, 282 * mm, "Research report")
    canv.setStrokeColor(colors.HexColor("#bcccdc"))
    canv.line(18 * mm, 279 * mm, 192 * mm, 279 * mm)
    canv.line(18 * mm, 20 * mm, 192 * mm, 20 * mm)
    canv.drawCentredString(105 * mm, 15 * mm, f"Page {doc.page}")
    canv.restoreState()

def title_page(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#1d3557"))
    canv.rect(0, 270 * mm, 210 * mm, 5 * mm, stroke=0, fill=1)
    canv.restoreState()

def figure_flow(path, caption_text, source_text, width=165 * mm):
    from PIL import Image as PILImage
    iw, ih = PILImage.open(path).size
    h = width * ih / iw
    if h > 120 * mm:
        width = 120 * mm * iw / ih
        h = 120 * mm
    return [Image(path, width=width, height=h), Spacer(1, 2),
            Paragraph(caption_text, caption), Paragraph(source_text, small)]

def build():
    fig1(); fig2(); fig3()
    doc = BaseDocTemplate(OUT, pagesize=A4,
                         leftMargin=18 * mm, rightMargin=18 * mm,
                         topMargin=22 * mm, bottomMargin=22 * mm,
                         title="Research Report on Cross-Border E-Commerce Fulfilment Models",
                         author="Prepared for Bountix order cmx8abs07049hkc2pocvj71z7")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([
        PageTemplate(id="title", frames=[frame], onPage=title_page),
        PageTemplate(id="body", frames=[frame], onPage=header_footer),
    ])

    story = []
    # title page
    story.append(Spacer(1, 45 * mm))
    story.append(p("Research Report", subtitle))
    story.append(Spacer(1, 4 * mm))
    story.append(p("Cross-Border E-Commerce Fulfilment Models Chosen by Independent Fashion Retailers Worldwide", title))
    story.append(Spacer(1, 6 * mm))
    story.append(p("Cost, delivery speed, returns, brand control, scalability and regulatory factors across the United Kingdom, Germany, the Netherlands, Spain, the United States, China and Japan", subtitle))
    story.append(Spacer(1, 20 * mm))
    story.append(p("Bountix order cmx8abs07049hkc2pocvj71z7", small))
    story.append(p("December 2026", small))
    story.append(p("Based on public sources only; no proprietary retail data were used.", small))
    story.append(PageBreak())
    story.append(NextPageTemplate("body"))

    # contents
    story.append(p("Contents", h1))
    toc_items = [
        "Executive summary", "1. Introduction", "2. Market context",
        "3. Fulfilment models for independent fashion retailers",
        "4. Cost structures", "5. Delivery-time trade-offs", "6. Return-handling complexity",
        "7. Brand control", "8. Regulatory and customs factors", "9. Country and retailer evidence",
        "10. Comparative evaluation", "11. A decision framework for independent retailers",
        "12. Conclusions and recommendations", "13. Methodology, limitations and sources",
        "Bibliography",
    ]
    toc_titles = [
        "Executive summary", "Introduction", "Market context",
        "Fulfilment models for independent fashion retailers",
        "Cost structures", "Delivery-time trade-offs", "Return-handling complexity",
        "Brand control", "Regulatory and customs factors", "Country and retailer evidence",
        "Comparative evaluation", "A decision framework for independent retailers",
        "Conclusions and recommendations", "Methodology, limitations and sources",
        "Bibliography",
    ]
    for i, it in enumerate(toc_titles, 1):
        story.append(p(f"{i:02d}.  {it}", toc))
    story.append(Spacer(1, 8 * mm))
    story.append(p("Note on citations", h2))
    story.append(p("The report uses author-date citations in the text and a full bibliography at the end. Tables and figures are original compilations or estimates and are captioned with their source. Figures 1 is an estimate; Figure 2 plots published rates with different denominators; Figure 3 shows compliance dates. Readers should verify the legal position for their own goods, origins and destinations.", body))
    story.append(PageBreak())

    # body
    texts = []
    for f in ["content_a.txt", "content_b.txt", "content_c.txt", "content_d.txt"]:
        texts.append(open(os.path.join(WORK, f), encoding="utf-8").read())
    raw = "\n".join(texts)

    lines = raw.split("\n")
    last_pb = True
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1; continue
        if line.startswith("# "):
            if not last_pb:
                story.append(PageBreak())
            story.append(p(line[2:].strip(), h1))
            last_pb = False
        elif line.startswith("## "):
            story.append(p(line[3:].strip(), h2))
            last_pb = False
        elif line.startswith("[[TABLE:"):
            n = int(re.search(r"\d+", line).group())
            story.append(p(f"Table {n}", h2))
            data = TABLES[n]
            if n == 1:
                w = [42 * mm, 38 * mm, 38 * mm, 52 * mm]
            elif n == 2:
                w = [28 * mm, 33 * mm, 37 * mm, 39 * mm, 37 * mm]
            elif n == 3:
                w = [27 * mm, 33 * mm, 33 * mm, 37 * mm, 44 * mm]
            elif n == 4:
                w = [21 * mm, 41 * mm, 41 * mm, 40 * mm, 31 * mm]
            elif n == 5:
                w = [24 * mm, 48 * mm, 58 * mm, 40 * mm]
            elif n == 6:
                w = [29 * mm, 23 * mm, 21 * mm, 19 * mm, 23 * mm, 21 * mm, 19 * mm, 38 * mm]
            else:
                w = [37 * mm, 33 * mm, 59 * mm, 45 * mm]
            story.append(make_table(data, w))
            story.append(Spacer(1, 4 * mm))
        elif line.startswith("[[FIG:"):
            m = re.match(r"\[\[FIG:([^|]+)\|(.*?)\|(.*?)\]\]", line)
            if m:
                path = os.path.join(FIGS, m.group(1))
                story.append(Spacer(1, 3 * mm))
                story.extend(figure_flow(path, m.group(2), m.group(3)))
                story.append(PageBreak())
        else:
            story.append(p(line.strip()))
        i += 1

    doc.build(story)
    print("built", OUT)

if __name__ == "__main__":
    build()
