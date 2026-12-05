# -*- coding: utf-8 -*-
"""Shared reportlab primitives for the Bountix review (cmx7t75ai03v3kc2p2lsp6zk3)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                               PageBreak, HRFlowable, KeepTogether, Image)

NAVY = HexColor("#1f3a5f")
BLUE = HexColor("#2e6da4")
GREY = HexColor("#555555")
LIGHT = HexColor("#e8eef5")
RULE = HexColor("#9fb3c8")

st_title = ParagraphStyle('T', fontName='Helvetica-Bold', fontSize=21, leading=27,
                         alignment=TA_CENTER, textColor=NAVY)
st_kicker = ParagraphStyle('K', fontName='Helvetica-Bold', fontSize=12, leading=16,
                          alignment=TA_CENTER, textColor=BLUE)
st_sub = ParagraphStyle('S', fontName='Helvetica', fontSize=12.5, leading=18,
                       alignment=TA_CENTER, textColor=HexColor("#222222"))
st_meta = ParagraphStyle('M', fontName='Helvetica', fontSize=9, leading=13.5,
                        alignment=TA_CENTER, textColor=GREY)
st_h1 = ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=15, leading=19,
                      textColor=NAVY, spaceBefore=10, spaceAfter=6)
st_h2 = ParagraphStyle('H2', fontName='Helvetica-Bold', fontSize=11.8, leading=15.5,
                      textColor=BLUE, spaceBefore=10, spaceAfter=3)
st_h3 = ParagraphStyle('H3', fontName='Helvetica-BoldOblique', fontSize=10, leading=13.5,
                      textColor=NAVY, spaceBefore=7, spaceAfter=2)
st_body = ParagraphStyle('B', fontName='Helvetica', fontSize=8.9, leading=12.1,
                        alignment=TA_JUSTIFY, spaceAfter=5)
st_bull = ParagraphStyle('BL', parent=st_body, leftIndent=13, bulletIndent=4,
                        spaceAfter=2.5, alignment=TA_LEFT)
st_small = ParagraphStyle('SM', fontName='Helvetica', fontSize=8.0, leading=10.8,
                         textColor=GREY, spaceAfter=4, alignment=TA_JUSTIFY)
st_tiny = ParagraphStyle('TS', fontName='Helvetica', fontSize=7.4, leading=9.8,
                        textColor=GREY, spaceAfter=3, alignment=TA_JUSTIFY)
st_cap = ParagraphStyle('CP', fontName='Helvetica-Oblique', fontSize=8.2, leading=11,
                       textColor=GREY, spaceBefore=1, spaceAfter=7)
st_cell = ParagraphStyle('C', fontName='Helvetica', fontSize=7.6, leading=10.0,
                        alignment=TA_LEFT, spaceAfter=0)
st_cellc = ParagraphStyle('CC', parent=st_cell, alignment=TA_CENTER)
st_cellxs = ParagraphStyle('CX', fontName='Helvetica', fontSize=6.6, leading=8.8,
                          alignment=TA_LEFT, spaceAfter=0)
st_cellxsw = ParagraphStyle('CXW', parent=st_cellxs, fontName='Helvetica-Bold', textColor=colors.white)
st_cellw = ParagraphStyle('CW', parent=st_cell, fontName='Helvetica-Bold', textColor=colors.white)
st_quote = ParagraphStyle('Q', parent=st_body, leftIndent=10, rightIndent=10,
                         textColor=HexColor("#333333"), spaceBefore=3, spaceAfter=6,
                         backColor=HexColor("#f4f7fa"), borderPadding=5)
st_toc1 = ParagraphStyle('TOC1', fontName='Helvetica-Bold', fontSize=10.5, leading=16,
                        textColor=NAVY)
st_toc2 = ParagraphStyle('TOC2', fontName='Helvetica', fontSize=9, leading=13.5,
                        leftIndent=12, textColor=HexColor("#333333"))
st_toc3 = ParagraphStyle('TOC3', fontName='Helvetica-Oblique', fontSize=8.4, leading=12,
                        leftIndent=24, textColor=GREY)

E = []


def p(t, s=st_body):
    E.append(Paragraph(t, s))


def h1(t, page_break=True):
    if page_break:
        E.append(PageBreak())
    E.append(Paragraph(t, st_h1))
    E.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceBefore=1, spaceAfter=6))


def h2(t):
    E.append(Paragraph(t, st_h2))


def h3(t):
    E.append(Paragraph(t, st_h3))


def bul(items):
    for it in items:
        E.append(Paragraph(it, st_bull, bulletText="\u2022"))


def table(header, rows, widths, fs=None, repeat=1):
    data = [[Paragraph(h, st_cellw) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), st_cell) for c in r])
    t = Table(data, colWidths=widths, repeatRows=repeat)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.4, RULE),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, LIGHT]),
        ('LEFTPADDING', (0, 0), (-1, -1), 3.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3.5),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    E.append(t)
    E.append(Spacer(1, 4))


def callout(title, text):
    E.append(KeepTogether([
        Paragraph("<b>%s</b>" % title, st_h3),
        Paragraph(text, st_quote),
    ]))


def note(t):
    E.append(Paragraph(t, st_tiny))
