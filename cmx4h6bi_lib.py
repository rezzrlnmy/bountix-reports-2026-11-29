# -*- coding: utf-8 -*-
"""Builds the Bountix research report: cybersecurity skills gap and digital transformation."""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                               Spacer, Table, TableStyle, PageBreak, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PDF = os.path.join(OUT, "bountix_cmx4h6bi70224kc2pvqd17y84.pdf")

NAVY = colors.HexColor("#14263B")
INK = colors.HexColor("#1D2733")
GREY = colors.HexColor("#5B6773")
LIGHT = colors.HexColor("#EEF2F6")
RULE = colors.HexColor("#C3CCD5")
AMBER = colors.HexColor("#8A4B08")
PALE_AMBER = colors.HexColor("#FBF1E3")

try:
    pdfmetrics.registerFont(TTFont("Inter", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("Inter-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("Inter-It", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"))
    pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-It")
    BODY = "Inter"
except Exception:
    BODY = "Helvetica"

ss = getSampleStyleSheet()

def st(name, **kw):
    base = dict(fontName=BODY, fontSize=9.2, leading=12.2, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "title": st("title", fontName=BODY + "-Bold", fontSize=19.0, leading=22.0,
                alignment=TA_LEFT, spaceAfter=4),
    "kicker": st("kicker", fontSize=7.6, leading=9.2, textColor=AMBER,
                 fontName=BODY + "-Bold", alignment=TA_LEFT, spaceAfter=5),
    "sub": st("sub", fontSize=10.4, leading=13.4, textColor=colors.HexColor("#33414F"),
              alignment=TA_LEFT, spaceAfter=7),
    "meta": st("meta", fontSize=7.7, leading=10.0, alignment=TA_LEFT,
               textColor=colors.HexColor("#3C4854")),
    "h1": st("h1", fontName=BODY + "-Bold", fontSize=13.0, leading=15.8, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=10, spaceAfter=4),
    "h2": st("h2", fontName=BODY + "-Bold", fontSize=10.1, leading=12.8, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=7, spaceAfter=2),
    "b": st("b", spaceAfter=4.4),
    "bul": st("bul", leftIndent=11, bulletIndent=2, spaceAfter=2.6),
    "small": st("small", fontSize=7.6, leading=9.8, textColor=GREY, alignment=TA_LEFT, spaceAfter=3),
    "cell": st("cell", fontSize=7.0, leading=8.6, alignment=TA_LEFT, spaceAfter=0),
    "cellb": st("cellb", fontName=BODY + "-Bold", fontSize=7.0, leading=8.6,
                alignment=TA_LEFT, spaceAfter=0),
    "cellh": st("cellh", fontName=BODY + "-Bold", fontSize=7.0, leading=8.6,
                textColor=colors.white, alignment=TA_LEFT, spaceAfter=0),
    "callout": st("callout", fontSize=8.6, leading=11.2, alignment=TA_LEFT,
                  textColor=colors.HexColor("#3A2A12"), spaceAfter=0),
    "bib": st("bib", fontSize=8.0, leading=10.4, alignment=TA_LEFT, spaceAfter=4.4),
}

def P(t, s="b"):
    return Paragraph(t, S[s])

def B(t):
    return Paragraph(t, S["bul"], bulletText="\u2022")

def table(header, rows, widths):
    data = [[Paragraph(h, S["cellh"]) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), S["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    cmds = [("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("GRID", (0, 0), (-1, -1), 0.35, RULE),
            ("LEFTPADDING", (0, 0), (-1, -1), 3.4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3.4),
            ("TOPPADDING", (0, 0), (-1, -1), 2.6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F6F8FA")))
    t.setStyle(TableStyle(cmds))
    return t

def callout(title, body, kind="amber"):
    bg, bar = (PALE_AMBER, AMBER) if kind == "amber" else (LIGHT, NAVY)
    t = Table([[Paragraph(f"<b>{title}</b><br/>{body}", S["callout"])]], colWidths=[7.06 * inch])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg),
                          ("LINEBEFORE", (0, 0), (0, -1), 2.4, bar),
                          ("LEFTPADDING", (0, 0), (-1, -1), 7),
                          ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                          ("TOPPADDING", (0, 0), (-1, -1), 5),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t

class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        BaseDocTemplate.__init__(self, fn, pagesize=letter,
            leftMargin=0.72 * inch, rightMargin=0.72 * inch,
            topMargin=0.80 * inch, bottomMargin=0.72 * inch, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="n")
        self.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=self.deco)])

    def deco(self, c, d):
        c.saveState()
        c.setStrokeColor(RULE); c.setLineWidth(0.5)
        y = letter[1] - 0.64 * inch
        c.line(0.72 * inch, y, letter[0] - 0.72 * inch, y)
        c.setFont(BODY, 6.9); c.setFillColor(GREY)
        c.drawString(0.72 * inch, letter[1] - 0.57 * inch,
                     "Bountix research  |  Cybersecurity skills gap and digital transformation")
        c.drawRightString(letter[0] - 0.72 * inch, letter[1] - 0.57 * inch,
                         "Order cmx4h6bi70224kc2pvqd17y84")
        c.line(0.72 * inch, 0.60 * inch, letter[0] - 0.72 * inch, 0.60 * inch)
        c.drawString(0.72 * inch, 0.46 * inch,
                     "Public sources only. All estimates labelled. Not legal or investment advice.")
        c.drawRightString(letter[0] - 0.72 * inch, 0.46 * inch, f"Page {c.getPageNumber()}")
        c.restoreState()

B = []


def make(path):
    doc = Doc(path, title="The cybersecurity skills gap and its impact on enterprise digital-transformation roadmaps")
    doc.build(B)
