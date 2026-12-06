# -*- coding: utf-8 -*-
"""Shared report scaffold for the Bountix 3D-printed housing research report."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, NextPageTemplate, KeepTogether, HRFlowable, ListFlowable, ListItem,
)

PAGE_W, PAGE_H = letter
LM = RM = 20 * mm
TM = 22 * mm
BM = 20 * mm
CONTENT_W = PAGE_W - LM - RM

NAVY = colors.HexColor("#14243B")
NAVY2 = colors.HexColor("#243B55")
AMBER = colors.HexColor("#B96A1F")
INK = colors.HexColor("#1E2733")
MUTED = colors.HexColor("#5C6875")
RULE = colors.HexColor("#D8D2C6")
LIGHT = colors.HexColor("#F4F1EA")
PALE = colors.HexColor("#FBF7EF")
WHITE = colors.white

FONT = "Helvetica"
FONT_B = "Helvetica-Bold"
FONT_I = "Helvetica-Oblique"


def st(name, **kw):
    base = dict(fontName=FONT, fontSize=9.4, leading=13.0, textColor=INK,
                alignment=TA_JUSTIFY, spaceBefore=0, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "body": st("body", spaceAfter=6),
    "bodyc": st("bodyc", spaceAfter=6, alignment=TA_LEFT),
    "lead": st("lead", fontSize=11.2, leading=15.2, textColor=NAVY2, spaceAfter=8),
    "h1": st("h1", fontName=FONT_B, fontSize=19, leading=23, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=4, spaceAfter=4, keepWithNext=1),
    "h2": st("h2", fontName=FONT_B, fontSize=13.2, leading=17, textColor=NAVY2,
             alignment=TA_LEFT, spaceBefore=11, spaceAfter=4, keepWithNext=1),
    "h3": st("h3", fontName=FONT_B, fontSize=10.6, leading=14, textColor=INK,
             alignment=TA_LEFT, spaceBefore=8, spaceAfter=3, keepWithNext=1),
    "bullet": st("bullet", spaceAfter=3, alignment=TA_LEFT),
    "caption": st("caption", fontSize=7.8, leading=10.4, textColor=MUTED,
                  alignment=TA_LEFT, spaceBefore=3, spaceAfter=8),
    "cell": st("cell", fontSize=7.9, leading=10.2, alignment=TA_LEFT, spaceAfter=0),
    "cellb": st("cellb", fontName=FONT_B, fontSize=7.9, leading=10.2, alignment=TA_LEFT, spaceAfter=0),
    "cellw": st("cellw", fontName=FONT_B, fontSize=7.8, leading=10.0, textColor=WHITE,
                alignment=TA_LEFT, spaceAfter=0),
    "small": st("small", fontSize=7.8, leading=10.6, textColor=MUTED, alignment=TA_LEFT),
    "toc1": st("toc1", fontName=FONT_B, fontSize=10, leading=15, textColor=NAVY, alignment=TA_LEFT),
    "toc2": st("toc2", fontSize=9, leading=13, textColor=INK, alignment=TA_LEFT, leftIndent=10),
    "cover_title": st("cover_title", fontName=FONT_B, fontSize=30, leading=34, textColor=WHITE, alignment=TA_LEFT),
    "cover_sub": st("cover_sub", fontSize=13, leading=18, textColor=colors.HexColor("#D9E2EC"), alignment=TA_LEFT),
    "cover_meta": st("cover_meta", fontSize=8.2, leading=12, textColor=colors.HexColor("#AFC0D2"), alignment=TA_LEFT),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


def H1(text):
    return Paragraph(text, S["h1"])


def H2(text):
    return Paragraph(text, S["h2"])


def H3(text):
    return Paragraph(text, S["h3"])


def BULLETS(items, style="bullet"):
    return ListFlowable(
        [ListItem(Paragraph(x, S[style]), leftIndent=12, value="\u2022") for x in items],
        bulletType="bullet", start="\u2022", leftIndent=12, bulletFontName=FONT,
        bulletFontSize=8, spaceBefore=1, spaceAfter=5,
    )


def RULE(color=RULE, thick=0.7, before=2, after=8):
    return HRFlowable(width="100%", thickness=thick, color=color, spaceBefore=before, spaceAfter=after)


def data_table(rows, widths, header=True, font=7.9, header_font=7.8, first_col_bold=False,
               zebra=True, align_center_cols=None):
    """Build a wrapped table. Each cell may be a string or a Flowable."""
    align_center_cols = align_center_cols or []
    body = []
    for r, row in enumerate(rows):
        out = []
        for c, val in enumerate(row):
            if isinstance(val, Paragraph):
                out.append(val)
                continue
            if header and r == 0:
                out.append(Paragraph(str(val), S["cellw"]))
            else:
                style = "cellb" if (first_col_bold and c == 0) else "cell"
                if c in align_center_cols:
                    style = st("cellc", fontSize=font, leading=font + 2.3, alignment=TA_CENTER,
                               fontName=FONT_B if (first_col_bold and c == 0) else FONT,
                               textColor=INK, spaceAfter=0)
                out.append(Paragraph(str(val), style))
        body.append(out)

    t = Table(body, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
        ("LINEBELOW", (0, 0), (-1, -1), 0.35, RULE),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("TOPPADDING", (0, 0), (-1, 0), 5),
                 ("BOTTOMPADDING", (0, 0), (-1, 0), 5)]
    if zebra:
        for i in range(1 if header else 0, len(body)):
            if (i - (1 if header else 0)) % 2 == 1:
                cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F8F6F1")))
    t.setStyle(TableStyle(cmds))
    return t


def caption(text):
    return Paragraph(text, S["caption"])


def callout(title, text, bg=PALE, bar=AMBER):
    inner = [[Paragraph(f"<b>{title}</b>", st("ct", fontName=FONT_B, fontSize=9.2, leading=12,
                                              textColor=NAVY, alignment=TA_LEFT, spaceAfter=2))],
             [Paragraph(text, st("cb", fontSize=8.7, leading=12.2, textColor=INK, alignment=TA_JUSTIFY))]]
    t = Table(inner, colWidths=[CONTENT_W - 8 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 7),
        ("TOPPADDING", (0, 1), (-1, 1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename, title, subject, author="Bountix research desk", **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=letter,
                                leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                                title=title, subject=subject, author=author,
                                creator="Bountix research desk", **kw)
        frame_cover = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="cover", showBoundary=0)
        frame_body = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="body", showBoundary=0)
        self.addPageTemplates([
            PageTemplate(id="Cover", frames=[frame_cover], onPage=self.cover_page, pagesize=letter),
            PageTemplate(id="Body", frames=[frame_body], onPage=self.body_page, pagesize=letter),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, PAGE_H - 12 * mm, PAGE_W, 3 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#AFC0D2"))
        canv.setFont(FONT, 8)
        canv.drawString(LM, PAGE_H - 30 * mm, "BOUNTIX  |  RESEARCH REPORT  |  JUNIOR LEVEL")
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 27)
        canv.drawString(LM, PAGE_H - 62 * mm, "Commercial viability and scalability")
        canv.drawString(LM, PAGE_H - 72 * mm, "challenges of 3D-printed")
        canv.drawString(LM, PAGE_H - 82 * mm, "construction materials in")
        canv.drawString(LM, PAGE_H - 92 * mm, "affordable housing")
        canv.setFillColor(colors.HexColor("#E8C9A0"))
        canv.setFont(FONT, 13)
        canv.drawString(LM, PAGE_H - 104 * mm, "A global evidence review of cost structures, material performance,")
        canv.drawString(LM, PAGE_H - 112 * mm, "permitting, insurance and financing for low-cost housing")
        canv.setStrokeColor(colors.HexColor("#3E5470"))
        canv.setLineWidth(0.8)
        canv.line(LM, PAGE_H - 124 * mm, LM + 70 * mm, PAGE_H - 124 * mm)
        canv.setFillColor(colors.HexColor("#C9D3DE"))
        canv.setFont(FONT, 8.4)
        canv.drawString(LM, PAGE_H - 135 * mm, "Order  cmxb16yyh00nao30xgq3xs2nk")
        canv.drawString(LM, PAGE_H - 142 * mm, "Bounty  cmxb16n3v00moo30xdqqgyiie")
        canv.drawString(LM, PAGE_H - 149 * mm, "Research report  |  December 2026  |  Version 1.0")
        canv.drawString(LM, PAGE_H - 160 * mm, "Prepared by the Bountix research desk for internal decision support.")
        canv.setFillColor(colors.HexColor("#8FA3B8"))
        canv.setFont(FONT, 7.4)
        canv.drawString(LM, 22 * mm, "Every figure is attributed in-text and in Annex A. Estimates are labelled as estimates.")
        canv.drawString(LM, 17 * mm, "This report is not legal, investment or engineering advice. It is not for distribution outside the commissioning team.")
        canv.restoreState()

    def body_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, PAGE_H - 14 * mm, PAGE_W, 14 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.0)
        canv.drawString(LM, PAGE_H - 9.2 * mm, "3D-PRINTED CONSTRUCTION MATERIALS  |  AFFORDABLE HOUSING")
        canv.setFont(FONT, 7.0)
        canv.drawRightString(PAGE_W - RM, PAGE_H - 9.2 * mm, "RESEARCH REPORT  |  DECEMBER 2026")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(LM, 16 * mm, PAGE_W - RM, 16 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.0)
        canv.drawString(LM, 11 * mm, "Order cmxb16yyh00nao30xgq3xs2nk  |  Bounty cmxb16n3v00moo30xdqqgyiie")
        canv.drawRightString(PAGE_W - RM, 11 * mm, f"Page {doc.page}")
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == "h1":
                text = flowable.getPlainText()
                self.notify("TOCEntry", (0, text, self.page))


def build_document(filename, story, title, subject):
    doc = ReportDoc(filename, title, subject)
    doc.multiBuild(story)
    return doc