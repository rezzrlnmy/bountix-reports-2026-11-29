# -*- coding: utf-8 -*-
"""Shared styles, helpers and figures for the Bountix research report."""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, KeepTogether, NextPageTemplate, Flowable,
)
from reportlab.platypus.tableofcontents import TableOfContents

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_PDF = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4yasei02frkc2pvhrr1f8l.pdf"

NAVY = colors.HexColor("#14213D")
NAVY2 = colors.HexColor("#1F3A68")
ACCENT = colors.HexColor("#B23A2E")
TEAL = colors.HexColor("#0F6B6B")
LIGHT = colors.HexColor("#EEF2F7")
LIGHT2 = colors.HexColor("#F7F9FC")
GREY = colors.HexColor("#5B6472")
RULE = colors.HexColor("#C9D2DE")

PW, PH = A4
LM = RM = 20 * mm
TM = 24 * mm
BM = 20 * mm
CW = PW - LM - RM


# ---------------------------------------------------------------- styles
def make_styles():
    ss = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold",
                               fontSize=30, leading=34, textColor=NAVY, alignment=TA_LEFT,
                               spaceAfter=6)
    s["subtitle"] = ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica",
                                  fontSize=14.5, leading=19, textColor=ACCENT, spaceAfter=10)
    s["cover_meta"] = ParagraphStyle("cover_meta", parent=ss["Normal"], fontName="Helvetica",
                                    fontSize=9.5, leading=14, textColor=colors.HexColor("#2B3445"))
    s["h1"] = ParagraphStyle("H1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                            fontSize=19, leading=23, textColor=NAVY, spaceBefore=4, spaceAfter=10)
    s["h1front"] = ParagraphStyle("h1front", parent=s["h1"], spaceBefore=0, spaceAfter=10)
    s["h2"] = ParagraphStyle("H2", parent=ss["Heading2"], fontName="Helvetica-Bold",
                            fontSize=13.5, leading=17, textColor=NAVY2, spaceBefore=12, spaceAfter=6)
    s["h3"] = ParagraphStyle("H3", parent=ss["Heading3"], fontName="Helvetica-BoldOblique",
                            fontSize=11, leading=14, textColor=TEAL, spaceBefore=9, spaceAfter=4)
    s["body"] = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica",
                              fontSize=9.6, leading=13.6, alignment=TA_JUSTIFY, spaceAfter=6)
    s["bodyc"] = ParagraphStyle("bodyc", parent=s["body"], spaceAfter=3)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=11, bulletIndent=2,
                                spaceAfter=3.5, alignment=TA_LEFT)
    s["small"] = ParagraphStyle("small", parent=s["body"], fontSize=8.2, leading=11.2,
                               textColor=GREY, alignment=TA_LEFT, spaceAfter=4)
    s["caption"] = ParagraphStyle("caption", parent=s["small"], fontSize=8.0, leading=10.6,
                                 textColor=GREY, alignment=TA_LEFT, spaceBefore=2, spaceAfter=10)
    s["cell"] = ParagraphStyle("cell", parent=s["body"], fontSize=7.9, leading=10.0,
                              alignment=TA_LEFT, spaceAfter=0)
    s["cellb"] = ParagraphStyle("cellb", parent=s["cell"], fontName="Helvetica-Bold")
    s["cellh"] = ParagraphStyle("cellh", parent=s["cell"], fontName="Helvetica-Bold",
                               textColor=colors.white, fontSize=8.0, leading=10.2)
    s["callout"] = ParagraphStyle("callout", parent=s["body"], fontSize=9.2, leading=13,
                                 alignment=TA_LEFT, spaceAfter=0)
    s["toc1"] = ParagraphStyle("toc1", fontName="Helvetica-Bold", fontSize=10.2, leading=16,
                              textColor=NAVY, leftIndent=0)
    s["toc2"] = ParagraphStyle("toc2", fontName="Helvetica", fontSize=9.0, leading=13.5,
                              textColor=colors.HexColor("#33405A"), leftIndent=14)
    s["quote"] = ParagraphStyle("quote", parent=s["body"], fontName="Helvetica-Oblique",
                               fontSize=9.8, leading=14, leftIndent=12, rightIndent=12,
                               textColor=colors.HexColor("#2B3445"), spaceBefore=4, spaceAfter=8)
    return s


S = make_styles()


def P(txt, style="body"):
    return Paragraph(txt, S[style])


def B(items, style="bullet"):
    return [Paragraph(t, S[style], bulletText="\u2022") for t in items]


def H1(txt):
    return Paragraph(txt, S["h1"])


def H2(txt):
    return Paragraph(txt, S["h2"])


def H3(txt):
    return Paragraph(txt, S["h3"])


def caption(txt):
    return Paragraph(txt, S["caption"])


def spacer(h=6):
    return Spacer(1, h)


def rule(color=RULE, w=1, sb=2, sa=8):
    from reportlab.platypus import HRFlowable
    return HRFlowable(width="100%", thickness=w, color=color, spaceBefore=sb, spaceAfter=sa)


def callout(title, text, bg=LIGHT, border=ACCENT):
    inner = [[Paragraph("<b>%s</b>" % title, S["callout"])],
             [Paragraph(text, S["callout"])]]
    t = Table(inner, colWidths=[CW - 12])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.5, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([spacer(4), t, spacer(8)])


def table(data, widths, header=True, font=8.1, head_bg=NAVY, zebra=True, align=None):
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
                continue
            if header and i == 0:
                out.append(Paragraph(str(cell), S["cellh"]))
            else:
                st = "cellb" if (i == 0 and header) else "cell"
                out.append(Paragraph(str(cell), S[st]))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), head_bg)]
    if zebra:
        for r in range(1 if header else 0, len(rows)):
            if (r % 2 == 0):
                cmds.append(("BACKGROUND", (0, r), (-1, r), LIGHT2))
    if align:
        for col, a in align.items():
            cmds.append(("ALIGN", (col, 0), (col, -1), a))
    t.setStyle(TableStyle(cmds))
    return t


def figure(path, width, cap):
    from PIL import Image as PILImage
    iw, ih = PILImage.open(path).size
    h = width * ih / iw
    return KeepTogether([Image(path, width=width, height=h), caption(cap)])


# ---------------------------------------------------------------- document
class ReportDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                                title="Skill Demand Shifts From Generative AI Assistants Among Junior Software Developers Worldwide",
                                author="Research desk", subject="2022-2026 labour market and curriculum analysis",
                                **kw)
        frame = Frame(LM, BM, CW, PH - TM - BM, id="normal", leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="body", frames=[frame], onPage=self.body_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, PH - 70 * mm, PW, 70 * mm, stroke=0, fill=1)
        canv.setFillColor(ACCENT)
        canv.rect(0, PH - 74 * mm, PW, 4 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.white)
        canv.setFont("Helvetica-Bold", 9)
        canv.drawString(LM, PH - 30 * mm, "RESEARCH REPORT  |  GLOBAL LABOR-MARKET ANALYSIS")
        canv.setFont("Helvetica", 9)
        canv.drawString(LM, PH - 42 * mm, "2022-2026 evidence review")
        canv.setFillColor(NAVY)
        canv.setFont("Helvetica", 8)
        canv.drawString(LM, 22 * mm, "Prepared for the Bountix order. Research document; not legal, financial or career advice.")
        canv.restoreState()

    def body_page(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(LM, PH - 16 * mm, PW - RM, PH - 16 * mm)
        canv.setFont("Helvetica", 7.6)
        canv.setFillColor(GREY)
        canv.drawString(LM, PH - 13.5 * mm, "Skill Demand Shifts From Generative AI Assistants Among Junior Software Developers Worldwide")
        canv.drawRightString(PW - RM, PH - 13.5 * mm, "2022-2026 evidence review")
        canv.line(LM, 15 * mm, PW - RM, 15 * mm)
        canv.drawString(LM, 11 * mm, "Bountix research deliverable  |  Order cmx4yblp902gdkc2pwj87gkpk")
        canv.drawRightString(PW - RM, 11 * mm, "Page %d" % doc.page)
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            st = flowable.style.name.lower()
            if st == "h1":
                self.notify("TOCEntry", (0, flowable.getPlainText(), int(self.page)))
            elif st == "H2":
                self.notify("TOCEntry", (1, flowable.getPlainText(), int(self.page)))


def make_toc():
    toc = TableOfContents()
    toc.levelStyles = [S["toc1"], S["toc2"]]
    toc.dotsMinLevel = 0
    return toc