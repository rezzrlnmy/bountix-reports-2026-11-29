"""Shared styles and block helpers for the CSA report."""

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, KeepTogether

NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#0f6f6c")
SAND = colors.HexColor("#f2ede4")
GREY = colors.HexColor("#4a5560")

ss = getSampleStyleSheet()

body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.7,
    leading=13.6, alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1b2430"),
)
body_small = ParagraphStyle("body_small", parent=body, fontSize=8.8, leading=12.2, spaceAfter=4)
h1 = ParagraphStyle(
    "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=19, leading=23,
    textColor=NAVY, spaceBefore=14, spaceAfter=9, keepWithNext=1,
)
h2 = ParagraphStyle(
    "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13.4, leading=17,
    textColor=TEAL, spaceBefore=11, spaceAfter=5, keepWithNext=1,
)
h3 = ParagraphStyle(
    "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=11, leading=14,
    textColor=NAVY, spaceBefore=8, spaceAfter=4, keepWithNext=1,
)
bullet = ParagraphStyle(
    "bullet", parent=body, leftIndent=12, bulletIndent=3, spaceAfter=3.5, alignment=TA_LEFT,
)
num = ParagraphStyle(
    "num", parent=body, leftIndent=15, firstLineIndent=-15, spaceAfter=4, alignment=TA_LEFT,
)
title = ParagraphStyle(
    "title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=27, leading=31,
    textColor=colors.white, alignment=TA_LEFT, spaceAfter=0,
)
subtitle = ParagraphStyle(
    "subtitle", parent=body, fontName="Helvetica", fontSize=12.6, leading=17,
    textColor=colors.HexColor("#dfe8ee"), alignment=TA_LEFT, spaceAfter=0,
)
kicker = ParagraphStyle(
    "kicker", parent=body, fontName="Helvetica-Bold", fontSize=8.6, leading=11,
    textColor=colors.HexColor("#9fc7c4"), alignment=TA_LEFT, spaceAfter=4,
)
cover_meta = ParagraphStyle(
    "cover_meta", parent=body, fontSize=9.2, leading=13.5, textColor=colors.HexColor("#26313c"),
    alignment=TA_LEFT, spaceAfter=3,
)
callout_title = ParagraphStyle(
    "callout_title", parent=body, fontName="Helvetica-Bold", fontSize=10, leading=13,
    textColor=NAVY, spaceAfter=3,
)
callout_body = ParagraphStyle(
    "callout_body", parent=body, fontSize=9.1, leading=12.6, spaceAfter=0, alignment=TA_LEFT,
)
ref_style = ParagraphStyle(
    "ref", parent=body, fontSize=8.7, leading=11.6, alignment=TA_LEFT, spaceAfter=3.5,
)
caption = ParagraphStyle(
    "caption", parent=body, fontSize=8.4, leading=11, textColor=GREY,
    alignment=TA_LEFT, spaceBefore=2, spaceAfter=9,
)


def P(t, s=body):
    return Paragraph(t, s)


def B(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def N(i, t):
    return Paragraph(f"<b>{i}.</b>&nbsp;&nbsp;{t}", num)


def C(title_text, text):
    inner = [Paragraph(title_text, callout_title), Paragraph(text, callout_body)]
    t = Table([[inner]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([Spacer(1, 4), t, Spacer(1, 8)])


def TBL(caption_text, header, rows, widths, font=8.0, header_bg=NAVY, zebra=True):
    data = [[Paragraph(h, ParagraphStyle(
        "th", parent=body, fontSize=font, leading=font + 2.2, textColor=colors.white,
        alignment=TA_LEFT, spaceAfter=0,
    )) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), ParagraphStyle(
            "td", parent=body, fontSize=font, leading=font + 2.2, alignment=TA_LEFT, spaceAfter=0,
        )) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c4cc")),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f4f7f8")))
    t.setStyle(TableStyle(style))
    return [Spacer(1, 5), Paragraph(caption_text, caption), t, Spacer(1, 8)]