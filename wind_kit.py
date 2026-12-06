#!/usr/bin/env python3
"""Shared styles and helpers for the offshore wind / conservation report."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak, NextPageTemplate,
)

NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#0f6f6c")
SAND = colors.HexColor("#f2ede4")
GREY = colors.HexColor("#4a5560")
LIGHT = colors.HexColor("#eef2f5")
RULE = colors.HexColor("#c9d4dc")
INK = colors.HexColor("#1b2430")

PAGE_W, PAGE_H = A4
LM = RM = 18 * mm
TM = 20 * mm
BM = 19 * mm
CONTENT_W = PAGE_W - LM - RM

ss = getSampleStyleSheet()

body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.7, leading=11.3,
    alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=INK,
)
body_tight = ParagraphStyle("body_tight", parent=body, spaceAfter=3.5)
small = ParagraphStyle("small", parent=body, fontSize=7.9, leading=10.4,
                      textColor=colors.HexColor("#33404c"))
tiny = ParagraphStyle("tiny", parent=body, fontSize=7.1, leading=9.4,
                     textColor=colors.HexColor("#3d4a56"))
cap = ParagraphStyle(
    "cap", parent=small, fontSize=7.5, leading=9.9, textColor=GREY,
    spaceBefore=2, spaceAfter=9, alignment=TA_LEFT,
)
h1 = ParagraphStyle(
    "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16.5, leading=20,
    textColor=NAVY, spaceBefore=2, spaceAfter=2, keepWithNext=1,
)
h2 = ParagraphStyle(
    "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.4, leading=14.5,
    textColor=TEAL, spaceBefore=11, spaceAfter=4, keepWithNext=1,
)
h3 = ParagraphStyle(
    "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=9.6, leading=12.6,
    textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=1,
)
kicker = ParagraphStyle(
    "kicker", parent=body, fontName="Helvetica-Bold", fontSize=8.2, leading=11,
    textColor=colors.HexColor("#9fc7c4"), alignment=TA_LEFT, spaceAfter=5,
)
cover_title = ParagraphStyle(
    "cover_title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=27, leading=31.5,
    textColor=colors.white, alignment=TA_LEFT, spaceAfter=0,
)
cover_sub = ParagraphStyle(
    "cover_sub", parent=body, fontName="Helvetica", fontSize=13, leading=17,
    textColor=colors.HexColor("#dce7ee"), alignment=TA_LEFT, spaceAfter=0,
)
cover_meta = ParagraphStyle(
    "cover_meta", parent=body, fontSize=9.0, leading=13.2, alignment=TA_LEFT, spaceAfter=3.2,
    textColor=colors.HexColor("#26313c"),
)
toc = ParagraphStyle(
    "toc", parent=body, fontSize=9.2, leading=14.2, alignment=TA_LEFT, spaceAfter=0,
)
ref = ParagraphStyle(
    "ref", parent=body, fontSize=7.6, leading=10.0, alignment=TA_LEFT, spaceAfter=3.4,
    leftIndent=15, firstLineIndent=-15,
)
bullet = ParagraphStyle(
    "bullet", parent=body, leftIndent=12, bulletIndent=3, spaceAfter=3.2, alignment=TA_LEFT,
)
numbered = ParagraphStyle(
    "numbered", parent=body, leftIndent=16, firstLineIndent=-16, spaceAfter=4, alignment=TA_LEFT,
)
callout_title = ParagraphStyle(
    "callout_title", parent=body, fontName="Helvetica-Bold", fontSize=9.8, leading=12.8,
    textColor=NAVY, spaceAfter=3,
)
callout_body = ParagraphStyle(
    "callout_body", parent=body, fontSize=9.0, leading=12.3, spaceAfter=0, alignment=TA_LEFT,
)


def P(t, s=body):
    return Paragraph(t, s)


def B(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def N(i, t):
    return Paragraph(f"<b>{i}.</b>&nbsp;&nbsp;{t}", numbered)


def H1(num, text, first=False):
    return [
        Paragraph(f"{num}. {text}", h1),
        HRFlowable(width="100%", thickness=1.2, color=TEAL, spaceBefore=1, spaceAfter=9),
    ]


def H2(text):
    return Paragraph(text, h2)


def H3(text):
    return Paragraph(text, h3)


def C(title, text, width=None):
    inner = [Paragraph(title, callout_title), Paragraph(text, callout_body)]
    t = Table([[inner]], colWidths=[width or CONTENT_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([Spacer(1, 5), t, Spacer(1, 8)])


def TBL(caption_text, header, rows, widths, font=7.3, header_bg=NAVY, zebra=True,
        first_col_bold=False):
    total_w = float(sum(widths))
    if total_w > CONTENT_W:
        widths = [w * CONTENT_W / total_w for w in widths]
    data = [[Paragraph(h, ParagraphStyle(
        "th", parent=body, fontSize=font, leading=font + 2.1, textColor=colors.white,
        alignment=TA_LEFT, spaceAfter=0,
    )) for h in header]]
    for r in rows:
        line = []
        for j, c in enumerate(r):
            st = ParagraphStyle(
                "td", parent=body, fontSize=font, leading=font + 2.1, alignment=TA_LEFT,
                spaceAfter=0,
            )
            if first_col_bold and j == 0:
                st = ParagraphStyle("tdb", parent=st, fontName="Helvetica-Bold")
            line.append(Paragraph(str(c), st))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f4f7f8")))
    t.setStyle(TableStyle(style))
    return [Spacer(1, 5), Paragraph(caption_text, cap), t, Spacer(1, 8)]


def TILE(label, value, note, width=None):
    """A single metric tile as a one-cell table."""
    inner = [
        Paragraph(label.upper(), ParagraphStyle(
            "tile_l", parent=body, fontSize=7.0, leading=9, textColor=TEAL,
            fontName="Helvetica-Bold", alignment=TA_LEFT, spaceAfter=2,
        )),
        Paragraph(value, ParagraphStyle(
            "tile_v", parent=body, fontSize=17, leading=19, textColor=NAVY,
            fontName="Helvetica-Bold", alignment=TA_LEFT, spaceAfter=2,
        )),
        Paragraph(note, ParagraphStyle(
            "tile_n", parent=body, fontSize=7.4, leading=9.6, textColor=GREY,
            alignment=TA_LEFT, spaceAfter=0,
        )),
    ]
    t = Table([[inner]], colWidths=[width or (CONTENT_W / 2.0 - 6)])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def TILES(items, cols=2):
    """items: list of (label, value, note)."""
    rows = []
    for i in range(0, len(items), cols):
        chunk = items[i:i + cols]
        row = []
        for j in range(cols):
            if j < len(chunk):
                row.append(TILE(*chunk[j], width=(CONTENT_W - 8) / 2.0))
            else:
                row.append(Spacer(1, 1))
        rows.append(row)
    t = Table(rows, colWidths=[CONTENT_W / 2.0] * cols)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return [Spacer(1, 4), t, Spacer(1, 8)]


def fig_bar(title, categories, series, colors_list, y_title, width=None, height=62 * mm,
           value_fmt="{:.0f}"):
    from reportlab.graphics.charts.barcharts import VerticalBarChart as BarChart
    from reportlab.graphics.shapes import Drawing, String
    w = width or (CONTENT_W - 4)
    d = Drawing(w, height + 14 * mm)
    bc = BarChart()
    bc.x = 8 * mm
    bc.y = 12 * mm
    bc.width = w - 18 * mm
    bc.height = height - 16 * mm
    bc.data = series
    bc.categoryAxis.categoryNames = categories
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.6
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.6
    bc.barWidth = min(9 * mm, (w - 18 * mm) / (len(categories) * 2.2))
    bc.groupSpacing = 2.5
    for i, col in enumerate(colors_list):
        bc.bars[0].fillColor = col
    bc.categoryAxis.labels.angle = 0
    d.add(bc)
    d.add(String(6 * mm, height + 8 * mm, title, fontName="Helvetica-Bold",
                fontSize=8.2, fillColor=NAVY))
    return d


def footer(canv, doc, title_short, bounty):
    canv.saveState()
    if doc.page > 1:
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(LM, PAGE_H - 14 * mm, PAGE_W - RM, PAGE_H - 14 * mm)
        canv.setFont("Helvetica", 7.0)
        canv.setFillColor(GREY)
        canv.drawString(LM, PAGE_H - 12.4 * mm,
                        f"{title_short} | Research report | 6 December 2026")
        canv.drawRightString(PAGE_W - RM, PAGE_H - 12.4 * mm, f"Bounty {bounty}")
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(LM, 14 * mm, PAGE_W - RM, 14 * mm)
    canv.setFont("Helvetica", 6.9)
    canv.setFillColor(GREY)
    canv.drawString(LM, 10.5 * mm,
                    "Self-contained research report. Figures attributed to named sources; estimates labelled. Not legal advice.")
    canv.drawRightString(PAGE_W - RM, 10.5 * mm, f"Page {doc.page}")
    canv.restoreState()


def make_doc(path, title_short, bounty, subject="Global workforce readiness in offshore wind construction"):
    doc = BaseDocTemplate(
        path, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
        title=title_short, author="Bountix research", subject=subject,
    )
    frame = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="normal",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame],
                                      onPage=lambda c, d: footer(c, d, title_short, bounty))])
    return doc