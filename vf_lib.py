# -*- coding: utf-8 -*-
"""Shared styles and helpers for the vertical-farming arid-regions report."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak,
    KeepTogether, Image,
)

NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#0f6f6c")
SAND = colors.HexColor("#f2ede4")
GREY = colors.HexColor("#4a5560")
LIGHT = colors.HexColor("#eef3f6")
RULE = colors.HexColor("#c9d4dc")

ss = getSampleStyleSheet()

body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.3, leading=10.8,
    alignment=TA_JUSTIFY, spaceAfter=4.6, textColor=colors.HexColor("#1b2430"),
)
body_tight = ParagraphStyle("body_tight", parent=body, spaceAfter=3.4)
small = ParagraphStyle("small", parent=body, fontSize=7.9, leading=10.4,
                      textColor=colors.HexColor("#33404c"))
tiny = ParagraphStyle("tiny", parent=body, fontSize=7.2, leading=9.4,
                     textColor=colors.HexColor("#3d4a55"))
cap = ParagraphStyle("cap", parent=small, fontSize=7.7, leading=10.0, textColor=GREY,
                    spaceBefore=2, spaceAfter=9)
title_style = ParagraphStyle(
    "cover_title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=24, leading=28,
    textColor=colors.white, alignment=TA_LEFT, spaceAfter=0,
)
sub_style = ParagraphStyle(
    "cover_sub", parent=body, fontName="Helvetica", fontSize=11.2, leading=14.8,
    textColor=colors.HexColor("#dce7ee"), alignment=TA_LEFT, spaceAfter=0,
)
kicker_style = ParagraphStyle(
    "kicker", parent=body, fontName="Helvetica-Bold", fontSize=8.2, leading=11,
    textColor=colors.HexColor("#9fc7c4"), alignment=TA_LEFT, spaceAfter=5,
)
meta = ParagraphStyle(
    "meta", parent=body, fontSize=8.5, leading=12.2, alignment=TA_LEFT, spaceAfter=2.5,
)
ref = ParagraphStyle(
    "ref", parent=body, fontSize=7.7, leading=10.1, alignment=TA_LEFT, spaceAfter=3.6,
    leftIndent=13, firstLineIndent=-13,
)
h3s = ParagraphStyle(
    "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=9.8, leading=13,
    textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=1,
)
h1s = ParagraphStyle(
    "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15, leading=18.5,
    textColor=NAVY, spaceBefore=10, spaceAfter=6, keepWithNext=1,
)
h2s = ParagraphStyle(
    "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.2, leading=14,
    textColor=TEAL, spaceBefore=8, spaceAfter=4, keepWithNext=1,
)
toc = ParagraphStyle(
    "toc", parent=body, fontSize=8.8, leading=13.2, alignment=TA_LEFT, spaceAfter=1.2,
)
callout_title = ParagraphStyle(
    "callout_title", parent=body, fontName="Helvetica-Bold", fontSize=10, leading=13,
    textColor=NAVY, spaceAfter=3,
)
callout_body = ParagraphStyle(
    "callout_body", parent=body, fontSize=9.1, leading=12.6, spaceAfter=0, alignment=TA_LEFT,
)
bullet_style = ParagraphStyle(
    "bullet", parent=body, leftIndent=12, bulletIndent=3, bulletFontName="Helvetica",
    bulletFontSize=8.3, spaceAfter=2.8, alignment=TA_LEFT,
)
num_style = ParagraphStyle(
    "num", parent=body, leftIndent=15, firstLineIndent=-15, spaceAfter=4, alignment=TA_LEFT,
)


def P(t, s=body):
    return Paragraph(t, s)


def B(t):
    return Paragraph(t, bullet_style, bulletText="\u2022")


def N(i, t):
    return Paragraph(f"<b>{i}.</b>&nbsp;&nbsp;{t}", num_style)


def C(title_text, text):
    inner = [Paragraph(title_text, callout_title), Paragraph(text, callout_body)]
    t = Table([[inner]], colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([Spacer(1, 4), t, Spacer(1, 8)])


def TBL(caption_text, header, rows, widths, font=7.0, header_bg=NAVY, zebra=True):
    cap_style = ParagraphStyle(
        "tcap", parent=cap, fontName="Helvetica-Bold", fontSize=font + 0.7, leading=font + 2.8,
        textColor=NAVY, spaceBefore=0, spaceAfter=0,
    )
    header_style = ParagraphStyle(
        "th", parent=body, fontSize=font, leading=font + 2.2, textColor=colors.white,
        alignment=TA_LEFT, spaceAfter=0,
    )
    cell_style = ParagraphStyle(
        "td", parent=body, fontSize=font, leading=font + 2.2, alignment=TA_LEFT, spaceAfter=0,
    )
    data = [[Paragraph(caption_text, cap_style)] + [""] * (len(header) - 1)]
    data.append([Paragraph(h, header_style) for h in header])
    for r in rows:
        data.append([Paragraph(str(c), cell_style) for c in r])
    t = Table(data, colWidths=widths, repeatRows=2)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), SAND),
        ("SPAN", (0, 0), (-1, 0)),
        ("BACKGROUND", (0, 1), (-1, 1), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c4cc")),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if zebra:
        for i in range(2, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f4f7f8")))
    t.setStyle(TableStyle(style))
    return [Spacer(1, 5), t, Spacer(1, 8)]


def H1(t):
    return Paragraph(t, h1s)


def H2(t):
    return Paragraph(t, h2s)


def H3(t):
    return Paragraph(t, h3s)


def img(path, width=174 * mm):
    from PIL import Image as PILImage
    w, h = PILImage.open(path).size
    return Image(path, width=width, height=width * h / w)


def T(caption_text, header, rows, widths, font=7.0):
    return TBL(caption_text, header, rows, widths, font=font)


def make_cover():
    inner = [
        Paragraph("BOUNTIX RESEARCH REPORT  |  BOUNTY cmxahvumn00cko30xg0c3tjpw", kicker_style),
        Paragraph("Energy economics and scalability barriers of vertical farming systems in arid regions worldwide", title_style),
        Spacer(1, 4),
        Paragraph("A cited assessment of cost structures, energy-efficiency metrics, commercial viability and water-energy trade-offs for controlled-environment agriculture in the world's dry regions", sub_style),
    ]
    cover = Table([[inner]], colWidths=[174 * mm])
    cover.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 16),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
    ]))
    return cover


def on_cover(canv, doc):
    pass


def on_body(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 15 * mm, 192 * mm, 15 * mm)
    canv.setFont("Helvetica", 7.0)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 10.5 * mm,
                   "Energy economics and scalability barriers of vertical farming in arid regions | "
                   "Bounty cmxahvumn00cko30xg0c3tjpw | 5 December 2026")
    canv.drawRightString(192 * mm, 10.5 * mm, "Page %d" % doc.page)
    canv.restoreState()