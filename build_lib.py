# -*- coding: utf-8 -*-
"""Build script: remote-work research report (Bountix cmx8867gj047fkc2p7xcoei2r)."""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, NextPageTemplate, Flowable,
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics.charts.legends import Legend
from reportlab.graphics import renderPDF

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8867gj047fkc2p7xcoei2r.pdf"

NAVY = colors.HexColor("#16324f")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#e8eef2")
GREY = colors.HexColor("#5b6770")
RULE = colors.HexColor("#b9c4cc")

PAGE_W, PAGE_H = A4
LM = RM = 22 * mm
TM = 24 * mm
BM = 20 * mm

# ----------------------------------------------------------------------------- styles
def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.0, leading=11.9, alignment=TA_JUSTIFY,
                textColor=colors.HexColor("#1b1b1b"), spaceAfter=3.5)
    base.update(kw)
    return ParagraphStyle(name, **base)

body = S("body")
body_l = S("body_l", alignment=TA_LEFT)
small = S("small", fontSize=7.4, leading=9.9, alignment=TA_LEFT, textColor=GREY, spaceAfter=2)
caption = S("caption", fontSize=8.2, leading=10.6, alignment=TA_LEFT, textColor=NAVY,
            fontName="Helvetica-Bold", spaceBefore=4, spaceAfter=1)
source = S("source", fontSize=6.9, leading=9.0, alignment=TA_LEFT, textColor=GREY, spaceAfter=7)
h1 = S("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=17.5, alignment=TA_LEFT,
       textColor=NAVY, spaceBefore=2, spaceAfter=7, keepWithNext=1)
h2 = S("h2", fontName="Helvetica-Bold", fontSize=10.8, leading=13.4, alignment=TA_LEFT,
       textColor=TEAL, spaceBefore=8, spaceAfter=3, keepWithNext=1)
h3 = S("h3", fontName="Helvetica-BoldOblique", fontSize=10.0, leading=13.0, alignment=TA_LEFT,
       textColor=NAVY, spaceBefore=7, spaceAfter=2, keepWithNext=1)
bullet = S("bullet", alignment=TA_LEFT, spaceAfter=2.5, leftIndent=10, bulletIndent=1)
quote = S("quote", fontSize=9.0, leading=12.6, alignment=TA_LEFT, leftIndent=12,
          rightIndent=12, textColor=colors.HexColor("#333333"), spaceBefore=3, spaceAfter=6)
title_style = S("title_style", fontName="Helvetica-Bold", fontSize=25, leading=30,
                alignment=TA_CENTER, textColor=NAVY, spaceAfter=8)
subtitle = S("subtitle", fontName="Helvetica", fontSize=13, leading=17.5,
             alignment=TA_CENTER, textColor=TEAL, spaceAfter=6)
toc_style = S("toc", fontSize=9.4, leading=14, alignment=TA_LEFT, spaceAfter=1)


def P(t, st=body):
    return Paragraph(t, st)


def B(items, st=bullet):
    return [Paragraph(x, st, bulletText="\u2022") for x in items]


def caption_block(num, text, src):
    return [
        P(f"Table {num}. {text}", caption) if num.startswith("T") else
        P(f"Figure {num}. {text}", caption),
        P(src, source),
    ]


def make_table(rows, widths, header=True, font=7.3, pad=3.2, align_center_cols=None):
    data = []
    for i, r in enumerate(rows):
        line = []
        for c in r:
            if isinstance(c, Paragraph):
                line.append(c)
            else:
                st = S("tc", fontSize=font, leading=font + 2.0, alignment=TA_LEFT, spaceAfter=0)
                if i == 0 and header:
                    st = S("tcb", fontSize=font, leading=font + 2.0, alignment=TA_LEFT,
                           fontName="Helvetica-Bold", textColor=colors.white, spaceAfter=0)
                elif align_center_cols and i in align_center_cols:
                    st = S("tcc", fontSize=font, leading=font + 2.0, alignment=TA_CENTER, spaceAfter=0)
                line.append(Paragraph(str(c), st))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 0.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad - 0.6),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


# ----------------------------------------------------------------------------- figures (original drawings)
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


def bar_chart(values, labels, title, colors_=None, width=470, height=190, xmax=None,
              xlabel="", ylabel="", fmt="{:.0f}"):
    d = Drawing(width, height)
    d.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    if colors_ is None:
        colors_ = [TEAL] * len(values)
    bc = VerticalBarChart()
    bc.x = 46
    bc.y = 34
    bc.width = width - 96
    bc.height = height - 92
    bc.data = [values]
    bc.categoryAxis.categoryNames = labels
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.8
    bc.categoryAxis.labels.angle = -28
    bc.categoryAxis.labels.dy = -2
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = xmax if xmax else max(max(values) * 1.18, 1)
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.8
    bc.valueAxis.labels.visible = 1
    bc.bars[0].fillColor = TEAL
    bc.bars[0].strokeColor = TEAL
    bc.barWidth = 13
    bc.barDirection = "vertical"
    for i, v in enumerate(values):
        bc.bars[0].fillColor = colors_ if isinstance(colors_, list) else colors_
    d.add(bc)
    d.add(String(width / 2, height - 16, title, fontName="Helvetica-Bold",
                 fontSize=8.2, fillColor=NAVY, textAnchor="middle"))
    if xlabel:
        d.add(String(width / 2, 12, xlabel, fontName="Helvetica", fontSize=6.8, fillColor=GREY, textAnchor="middle"))
    if ylabel:
        d.add(String(8, height / 2, ylabel, fontName="Helvetica", fontSize=6.8, fillColor=GREY,
                     textAnchor="middle", angle=90))
    return d


def grouped_chart(series, labels, title, width=470, height=210, xmax=None):
    """series: list of (name, values, color)"""
    d = Drawing(width, height)
    d.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    bc = VerticalBarChart()
    bc.x = 48
    bc.y = 36
    bc.width = width - 104
    bc.height = height - 96
    bc.groupSpacing = 8
    bc.categoryAxis.categoryNames = labels
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.8
    bc.categoryAxis.labels.angle = -20
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = xmax if xmax else max(max(v) for _, v, _ in series) * 1.2
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.8
    bc.data = [v for _, v, _ in series]
    for i, (nm, v, col) in enumerate(series):
        bc.bars[i].fillColor = col
        bc.bars[i].strokeColor = col
    d.add(bc)
    d.add(String(width / 2, height - 16, title, fontName="Helvetica-Bold",
                 fontSize=8.2, fillColor=NAVY, textAnchor="middle"))
    leg = Legend()
    leg.x = width - 210
    leg.y = height - 40
    leg.fontName = "Helvetica"
    leg.fontSize = 6.8
    leg.columnNumber = 1
    leg.colorNamePairs = [(v[2], v[0]) for v in series]
    d.add(leg)
    return d


def fig_note(num, text, src, width=470):
    out = []
    if num.startswith("F"):
        out.append(P(f"Figure {num}. {text}", caption))
    else:
        out.append(P(f"Table {num}. {text}", caption))
    out.append(P(src, source))
    return out