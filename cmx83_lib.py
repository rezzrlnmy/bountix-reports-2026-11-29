# -*- coding: utf-8 -*-
"""Shared report layout for the digital detox retreat research report."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, Flowable, NextPageTemplate,
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.graphics.charts.barcharts import VerticalBarChart, HorizontalBarChart
from reportlab.graphics.charts.legends import Legend

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx83vzyv0452kc2pxqsz0l5p.pdf"

NAVY = colors.HexColor("#14324a")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#e9eef2")
LIGHT2 = colors.HexColor("#f5f7f9")
GREY = colors.HexColor("#5b6770")
RULE = colors.HexColor("#b9c4cc")

PAGE_W, PAGE_H = A4
LM = RM = 20 * mm
TM = 22 * mm
BM = 18 * mm


def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.0, leading=12.1, alignment=TA_JUSTIFY,
                textColor=colors.HexColor("#191919"), spaceAfter=4)
    base.update(kw)
    return ParagraphStyle(name, **base)


body = S("body")
body_l = S("body_l", alignment=TA_LEFT)
small = S("small", fontSize=7.3, leading=9.8, alignment=TA_LEFT, textColor=GREY, spaceAfter=2)
caption = S("caption", fontSize=8.4, leading=10.8, alignment=TA_LEFT, textColor=NAVY,
            fontName="Helvetica-Bold", spaceBefore=5, spaceAfter=1)
source = S("source", fontSize=6.9, leading=9.2, alignment=TA_LEFT, textColor=GREY, spaceAfter=8)
h1 = S("h1", fontName="Helvetica-Bold", fontSize=14.6, leading=17.8, alignment=TA_LEFT,
       textColor=NAVY, spaceBefore=2, spaceAfter=7, keepWithNext=1)
h2 = S("h2", fontName="Helvetica-Bold", fontSize=10.9, leading=13.6, alignment=TA_LEFT,
       textColor=TEAL, spaceBefore=9, spaceAfter=3, keepWithNext=1)
h3 = S("h3", fontName="Helvetica-BoldOblique", fontSize=9.9, leading=13.0, alignment=TA_LEFT,
       textColor=NAVY, spaceBefore=7, spaceAfter=2, keepWithNext=1)
bullet = S("bullet", alignment=TA_LEFT, spaceAfter=2.5, leftIndent=11, bulletIndent=1)
title_style = S("title_style", fontName="Helvetica-Bold", fontSize=26, leading=31,
                alignment=TA_CENTER, textColor=NAVY, spaceAfter=10)
subtitle = S("subtitle", fontName="Helvetica", fontSize=13.2, leading=18,
             alignment=TA_CENTER, textColor=TEAL, spaceAfter=6)
cover_meta = S("cover_meta", fontSize=10, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#333333"))
toc_style = S("toc", fontSize=9.6, leading=15, alignment=TA_LEFT, spaceAfter=1)


def P(t, st=body):
    return Paragraph(t, st)


def B(items, st=bullet):
    return [Paragraph(x, st, bulletText="\u2022") for x in items]


def tbl(rows, widths, font=7.2, header=True, pad=3.0, center_cols=None, header_bg=NAVY):
    data = []
    for i, r in enumerate(rows):
        line = []
        for c in r:
            if isinstance(c, Paragraph):
                line.append(c)
            else:
                if i == 0 and header:
                    st = S("tcb", fontSize=font, leading=font + 2.1, alignment=TA_LEFT,
                           fontName="Helvetica-Bold", textColor=colors.white, spaceAfter=0)
                elif center_cols and i in center_cols:
                    st = S("tcc", fontSize=font, leading=font + 2.1, alignment=TA_CENTER, spaceAfter=0)
                else:
                    st = S("tc", fontSize=font, leading=font + 2.1, alignment=TA_LEFT, spaceAfter=0)
                line.append(Paragraph(str(c), st))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 0.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad - 0.5),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), header_bg)]
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def block(kind, number, text, src, widths, **kw):
    """Table or figure with caption and source."""
    label = "Table" if kind == "T" else "Figure"
    out = [P(f"{label} {number}. {text}", caption)]
    out.append(tbl([list(r) for r in src["rows"]], src["widths"], **kw))
    out.append(P(src["source"], source))
    return out


class Rule(Flowable):
    def __init__(self, width, color=RULE, thickness=0.7, space=2):
        Flowable.__init__(self)
        self.width = width
        self.color = color
        self.thickness = thickness
        self.space = space

    def wrap(self, aw, ah):
        return (self.width, self.thickness + self.space)

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.space, self.width, self.space)


# ---------------------------------------------------------------- charts
def chart_bars(values, labels, title, width=500, height=220, xmax=None, fmt="{:.2f}",
              color=TEAL, sub=None):
    d = Drawing(width, height)
    d.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    bc = VerticalBarChart()
    bc.x = 52
    bc.y = 38
    bc.width = width - 110
    bc.height = height - 108
    bc.data = [values]
    bc.categoryAxis.categoryNames = labels
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.6
    bc.categoryAxis.labels.angle = -18
    bc.categoryAxis.labels.dy = -2
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = xmax if xmax else max(values) * 1.22
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.8
    bc.bars[0].fillColor = color
    bc.bars[0].strokeColor = color
    bc.barWidth = 22
    d.add(bc)
    d.add(String(width / 2, height - 16, title, fontName="Helvetica-Bold", fontSize=8.4,
                 fillColor=NAVY, textAnchor="middle"))
    if sub:
        d.add(String(width / 2, 14, sub, fontName="Helvetica", fontSize=6.4, fillColor=GREY,
                     textAnchor="middle"))
    return d


def chart_hbars(items, title, width=500, height=230, fmt="{:.0f}", xmax=None):
    """items: list of (label, value, note)"""
    d = Drawing(width, height)
    d.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    bc = HorizontalBarChart()
    bc.x = 128
    bc.y = 30
    bc.width = width - 210
    bc.height = height - 84
    bc.data = [[v for _, v, _ in items]]
    bc.categoryAxis.categoryNames = [l for l, _, _ in items]
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.7
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = xmax if xmax else max(v for _, v, _ in items) * 1.2
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.6
    bc.bars[0].fillColor = NAVY
    bc.bars[0].strokeColor = NAVY
    bc.barWidth = 16
    bc.barDirection = "horizontal"
    d.add(bc)
    d.add(String(width / 2, height - 14, title, fontName="Helvetica-Bold", fontSize=8.4,
                 fillColor=NAVY, textAnchor="middle"))
    return d


def chart_grouped(series, labels, title, width=500, height=230, xmax=None, value_min=0):
    """series: list of (name, values, colour)."""
    d = Drawing(width, height)
    d.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    bc = VerticalBarChart()
    bc.x = 52
    bc.y = 40
    bc.width = width - 108
    bc.height = height - 112
    bc.groupSpacing = 10
    bc.categoryAxis.categoryNames = labels
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.8
    bc.valueAxis.valueMin = value_min
    bc.valueAxis.valueMax = xmax if xmax else max(max(v) for _, _, _ in series) * 1.22
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.8
    bc.data = [v for _, v, _ in series]
    for i, (_, _, col) in enumerate(series):
        bc.bars[i].fillColor = col
        bc.bars[i].strokeColor = col
    d.add(bc)
    d.add(String(width / 2, height - 14, title, fontName="Helvetica-Bold", fontSize=8.4,
                 fillColor=NAVY, textAnchor="middle"))
    leg = Legend()
    leg.x = width - 230
    leg.y = height - 42
    leg.fontName = "Helvetica"
    leg.fontSize = 6.8
    leg.colorNamePairs = [(col, name) for name, _, col in series]
    d.add(leg)
    return d


# ---------------------------------------------------------------- document
class ReportDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                                title="Digital Detox Retreats: Market Viability Across Western Economies",
                                author="Research report", **kw)
        frame = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="main")
        front = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="front")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[front], onPage=self.cover_page),
            PageTemplate(id="body", frames=[frame], onPage=self.body_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, PAGE_H - 92 * mm, PAGE_W, 92 * mm, stroke=0, fill=1)
        canv.setFillColor(TEAL)
        canv.rect(0, PAGE_H - 96 * mm, PAGE_W, 4 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.white)
        canv.setFont("Helvetica-Bold", 9)
        canv.drawCentredString(PAGE_W / 2, PAGE_H - 24 * mm, "BOUNTIX RESEARCH REPORT  |  PUBLIC")
        canv.setFont("Helvetica", 9)
        canv.drawCentredString(PAGE_W / 2, PAGE_H - 34 * mm,
                               "Evidence review and viability model")
        canv.setFont("Helvetica-Oblique", 8.5)
        canv.drawCentredString(PAGE_W / 2, PAGE_H - 42 * mm,
                               "Prepared December 2026  |  Sources verified at the time of writing")
        canv.setFillColor(NAVY)
        canv.rect(0, 0, PAGE_W, 26 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.white)
        canv.setFont("Helvetica", 8)
        canv.drawCentredString(PAGE_W / 2, 11 * mm,
                               "This document contains original analysis built from named public sources. "
                               "Market estimates are third-party estimates; operator prices are published listings.")
        canv.restoreState()

    def body_page(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(LM, PAGE_H - 16 * mm, PAGE_W - RM, PAGE_H - 16 * mm)
        canv.setFont("Helvetica", 7.4)
        canv.setFillColor(GREY)
        canv.drawString(LM, PAGE_H - 14.5 * mm,
                        "Digital Detox Retreats and Market Viability Across Western Economies")
        canv.drawRightString(PAGE_W - RM, PAGE_H - 14.5 * mm, "December 2026")
        canv.line(LM, 13 * mm, PAGE_W - RM, 13 * mm)
        canv.setFont("Helvetica", 7.6)
        canv.drawString(LM, 9.5 * mm, "Bountix deliverable  |  Sources listed in the References")
        canv.drawRightString(PAGE_W - RM, 9.5 * mm, "Page %d" % doc.page)
        canv.restoreState()


def title_page():
    s = []
    s.append(Spacer(1, 78 * mm))
    s.append(Paragraph("The Rise of Digital Detox Retreats and Market Viability Across Western Economies",
                       title_style))
    s.append(Spacer(1, 4 * mm))
    s.append(Paragraph("A research report on demand, pricing, certification, repeat-booking and break-even "
                       "in the adult digital-detox retreat sector", subtitle))
    s.append(Spacer(1, 34 * mm))
    meta = [
        ["Prepared for", "Bountix commission"],
        ["Report type", "Junior-level market research report"],
        ["Scope", "North America, Europe, Australia and New Zealand, 2019 onward"],
        ["Evidence base", "39 named public sources, 2020-2026"],
        ["Original analysis", "11 tables and 2 figures derived from gathered published data and clearly labelled assumptions"],
        ["Status", "Final"],
    ]
    s.append(tbl(meta, [42 * mm, 118 * mm], font=8.6, pad=5.0))
    s.append(Spacer(1, 12 * mm))
    s.append(Paragraph("Every figure in this report is attributed inline or in a source column. Third-party market "
                       "sizes are estimates and are treated as such. Operator prices are published listing prices "
                       "and exclude taxes and fees unless stated. The unit-economics and break-even models are "
                       "illustrative author-built models using stated assumptions, not operator accounts or audited data.",
                       small))
    s.append(PageBreak())
    return s


def contents_page():
    s = [P("Contents", h1)]
    rows = [
        ("Executive summary", "3"),
        ("1. Introduction and scope", "3"),
        ("2. Methodology and evidence rules", "3"),
        ("3. Market size: a definition problem", "4"),
        ("4. Growth drivers and demand-side evidence", "5"),
        ("5. Segment typology and the operator landscape", "6"),
        ("6. Pricing, duration and amenity bundles", "7"),
        ("7. Certification and quality assurance", "8"),
        ("8. Demand-side personas and repeat-booking patterns", "9"),
        ("9. Cost structure and break-even indicators", "10"),
        ("10. Competitive positioning and viability", "12"),
        ("11. Risk assessment for new entrants", "12"),
        ("12. Conclusions and recommendations", "13"),
        ("13. Limitations and research gaps", "14"),
        ("References", "14"),
    ]
    data = [[Paragraph(f"<b>{a}</b>", toc_style), Paragraph(b, toc_style)] for a, b in rows]
    s.append(tbl(data, [150 * mm, 20 * mm], font=9.4, pad=4.0, center_cols={1}))
    s.append(Spacer(1, 10 * mm))
    s.append(P("How to read this report", h2))
    s.append(P("Section 2 sets out the evidence rules. Sections 3 to 11 each answer one commercial question and "
               "close with an implication. Section 12 consolidates the findings into recommendations that a "
               "new entrant, an existing operator or an investor can act on. Numbers shown as estimates come from "
               "third-party market studies; numbers shown as published prices come from operator or listing pages; "
               "numbers marked model are outputs of the author's calculations and are labelled as assumptions."))
    s.append(PageBreak())
    return s