# -*- coding: utf-8 -*-
"""ReportLab framework for the Bountix telemedicine equity report."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate,
                               Flowable)
from reportlab.platypus.tableofcontents import TableOfContents

OUT_DIR = "/root/.hermes/cache/scratch/bountix-reports"
BUILD_DIR = os.path.join(OUT_DIR, "_build")
os.makedirs(BUILD_DIR, exist_ok=True)

NAVY = colors.HexColor("#12355b")
TEAL = colors.HexColor("#0f6b6b")
LIGHT = colors.HexColor("#e8eef5")
GREY = colors.HexColor("#555555")
RULE = colors.HexColor("#9db4c8")

BODY_FONT = "Helvetica"
BODY_SIZE = 9.6
LEADING = 13.2


def make_styles():
    ss = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold",
                               fontSize=24, leading=29, textColor=NAVY, alignment=TA_CENTER,
                               spaceAfter=10)
    s["subtitle"] = ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica",
                                  fontSize=13, leading=17, textColor=TEAL, alignment=TA_CENTER,
                                  spaceAfter=8)
    s["cover_meta"] = ParagraphStyle("cover_meta", parent=ss["Normal"], fontName="Helvetica",
                                    fontSize=10.5, leading=15, alignment=TA_CENTER, textColor=colors.black)
    s["h1"] = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                            fontSize=16, leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=8,
                            keepWithNext=1)
    s["h2"] = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold",
                            fontSize=12, leading=15, textColor=TEAL, spaceBefore=10, spaceAfter=5,
                            keepWithNext=1)
    s["h3"] = ParagraphStyle("h3", parent=ss["Heading3"], fontName="Helvetica-BoldOblique",
                            fontSize=10.4, leading=13, textColor=colors.HexColor("#1b1b1b"),
                            spaceBefore=8, spaceAfter=4, keepWithNext=1)
    s["body"] = ParagraphStyle("body", parent=ss["BodyText"], fontName=BODY_FONT,
                              fontSize=BODY_SIZE, leading=LEADING, alignment=TA_JUSTIFY,
                              spaceAfter=5.5)
    s["bodyc"] = ParagraphStyle("bodyc", parent=s["body"], alignment=TA_LEFT)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=13, bulletIndent=4,
                                spaceAfter=3.2)
    s["quote"] = ParagraphStyle("quote", parent=s["body"], leftIndent=14, rightIndent=14,
                               fontName="Helvetica-Oblique", textColor=colors.HexColor("#333333"),
                               spaceBefore=4, spaceAfter=7)
    s["caption"] = ParagraphStyle("caption", parent=ss["Normal"], fontName="Helvetica-Bold",
                                 fontSize=8.6, leading=11, textColor=NAVY, spaceBefore=7,
                                 spaceAfter=3, keepWithNext=1)
    s["source"] = ParagraphStyle("source", parent=ss["Normal"], fontName="Helvetica-Oblique",
                                fontSize=7.7, leading=9.8, textColor=GREY, spaceBefore=2,
                                spaceAfter=7)
    s["tcell"] = ParagraphStyle("tcell", parent=ss["Normal"], fontName="Helvetica",
                               fontSize=7.5, leading=9.2, alignment=TA_LEFT)
    s["tcellb"] = ParagraphStyle("tcellb", parent=s["tcell"], fontName="Helvetica-Bold")
    s["thead"] = ParagraphStyle("thead", parent=s["tcell"], fontName="Helvetica-Bold",
                               textColor=colors.white, fontSize=7.6, leading=9.4)
    s["note"] = ParagraphStyle("note", parent=s["body"], fontSize=8.6, leading=11.4,
                              textColor=colors.HexColor("#333333"))
    s["ref"] = ParagraphStyle("ref", parent=ss["Normal"], fontName="Helvetica", fontSize=8.6,
                             leading=11.2, alignment=TA_LEFT, leftIndent=16, firstLineIndent=-16,
                             spaceAfter=4.2)
    s["toc"] = ParagraphStyle("toc", parent=ss["Normal"], fontName="Helvetica", fontSize=9.6,
                             leading=14)
    s["toc1"] = ParagraphStyle("toc1", parent=s["toc"], fontName="Helvetica-Bold", textColor=NAVY,
                              spaceBefore=4)
    s["exec"] = ParagraphStyle("exec", parent=s["body"], fontSize=9.6, leading=13.0)
    return s


S = make_styles()


def P(text, style="body"):
    return Paragraph(text, S[style])


def H1(text, key=None):
    return Paragraph(text, S["h1"])


def H2(text):
    return Paragraph(text, S["h2"])


def H3(text):
    return Paragraph(text, S["h3"])


def bullets(items, style="bullet"):
    return [Paragraph(t, S[style], bulletText="\u2022") for t in items]


def caption(text):
    return Paragraph(text, S["caption"])


def source(text):
    return Paragraph(text, S["source"])


def spacer(h=6):
    return Spacer(1, h)


class BorderedTable(Table):
    """Table with a consistent outer rule and alternating row shading."""
    def __init__(self, data, colWidths=None, header_rows=1, font_size=7.5, align="LEFT",
                 repeat=1, **kw):
        super().__init__(data, colWidths=colWidths, repeatRows=repeat, **kw)
        self._header_rows = header_rows
        self._font_size = font_size
        self._align = align


def tbl(data, widths, header_rows=1, font=7.4, align="LEFT", repeat=1, first_col_bold=False):
    """Build a styled table from raw cell strings or Paragraphs."""
    body = []
    for r, row in enumerate(data):
        out = []
        for c, val in enumerate(row):
            if isinstance(val, Paragraph):
                out.append(val)
            else:
                st = "thead" if r < header_rows else ("tcellb" if (first_col_bold and c == 0) else "tcell")
                out.append(Paragraph(str(val), S[st]))
        body.append(out)
    t = Table(body, colWidths=widths, repeatRows=repeat, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 2.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
    ]
    if header_rows:
        cmds += [("BACKGROUND", (0, 0), (-1, header_rows - 1), NAVY),
                 ("TEXTCOLOR", (0, 0), (-1, header_rows - 1), colors.white)]
    for i in range(header_rows, len(body)):
        if (i - header_rows) % 2 == 1:
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f2f6fa")))
    t.setStyle(TableStyle(cmds))
    return t


class HRFlowable(Flowable):
    def __init__(self, width, thickness=0.8, color=RULE, space=4):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.space = space
        self.height = thickness + space

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.space, self.width, self.space)


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                leftMargin=1.75 * cm, rightMargin=1.75 * cm,
                                topMargin=1.9 * cm, bottomMargin=1.7 * cm,
                                title="Telemedicine Penetration and Equity Gaps in Rural and Underserved Communities Across Middle-Income Economies",
                                author="Research report", subject="Evidence review",
                                creator="ReportLab", **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal")
        cover_frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="cover")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[cover_frame], onPage=self.cover_page),
            PageTemplate(id="body", frames=[frame], onPage=self.body_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, A4[1] - 2.6 * cm, A4[0], 2.6 * cm, stroke=0, fill=1)
        canv.setFillColor(TEAL)
        canv.rect(0, A4[1] - 2.75 * cm, A4[0], 0.15 * cm, stroke=0, fill=1)
        canv.setFillColor(NAVY)
        canv.rect(0, 0, A4[0], 1.5 * cm, stroke=0, fill=1)
        canv.setFillColor(colors.white)
        canv.setFont("Helvetica", 8)
        canv.drawCentredString(A4[0] / 2, 0.6 * cm, "Prepared for Bountix  |  Research report  |  4 December 2026")
        canv.restoreState()

    def body_page(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(1.75 * cm, A4[1] - 1.45 * cm, A4[0] - 1.75 * cm, A4[1] - 1.45 * cm)
        canv.setFont("Helvetica", 7.6)
        canv.setFillColor(GREY)
        canv.drawString(1.75 * cm, A4[1] - 1.32 * cm,
                        "Telemedicine Penetration and Equity Gaps in Rural and Underserved Communities")
        canv.drawRightString(A4[0] - 1.75 * cm, A4[1] - 1.32 * cm, "Middle-income economies")
        canv.line(1.75 * cm, 1.35 * cm, A4[0] - 1.75 * cm, 1.35 * cm)
        canv.drawString(1.75 * cm, 1.05 * cm, "Evidence review  |  December 2026")
        canv.drawRightString(A4[0] - 1.75 * cm, 1.05 * cm, "Page %d" % canv.getPageNumber())
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            text = flowable.getPlainText()
            if style == "h1":
                self.notify("TOCEntry", (0, text, self.page))
            elif style == "h2":
                self.notify("TOCEntry", (1, text, self.page))
