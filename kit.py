"""Shared layout kit for the Bountix agentic-AI landscape report."""

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, NextPageTemplate, KeepTogether,
)
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing, String

NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#0F6E6E")
LIGHT = colors.HexColor("#EAF0F4")
RULE = colors.HexColor("#B9C6CF")
GREY = colors.HexColor("#4A5A66")

BODY = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9.4, leading=13.6,
    alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1B2733"),
)
BODY_SM = ParagraphStyle("bodysm", parent=BODY, fontSize=8.7, leading=12.4, spaceAfter=5)
LEAD = ParagraphStyle(
    "lead", parent=BODY, fontSize=10.4, leading=15.0, textColor=colors.HexColor("#243443"),
    spaceAfter=8,
)
H1 = ParagraphStyle(
    "h1", fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=NAVY,
    spaceBefore=16, spaceAfter=8, keepWithNext=1,
)
H2 = ParagraphStyle(
    "h2", fontName="Helvetica-Bold", fontSize=12.6, leading=16, textColor=TEAL,
    spaceBefore=12, spaceAfter=5, keepWithNext=1,
)
H3 = ParagraphStyle(
    "h3", fontName="Helvetica-Bold", fontSize=10.4, leading=14, textColor=NAVY,
    spaceBefore=9, spaceAfter=4, keepWithNext=1,
)
BULLET = ParagraphStyle(
    "bullet", parent=BODY, leftIndent=12, bulletIndent=3, spaceAfter=3.5, alignment=TA_LEFT,
)
CAPTION = ParagraphStyle(
    "caption", fontName="Helvetica-Oblique", fontSize=8.2, leading=10.6,
    textColor=GREY, spaceBefore=3, spaceAfter=10, alignment=TA_LEFT,
)
NOTE = ParagraphStyle(
    "note", parent=BODY_SM, fontSize=8.2, leading=11.2, textColor=colors.HexColor("#2B3A46"),
    backColor=LIGHT, borderColor=RULE, borderWidth=0.6, borderPadding=6,
    spaceBefore=4, spaceAfter=9,
)
CELL = ParagraphStyle(
    "cell", fontName="Helvetica", fontSize=6.6, leading=8.2, textColor=colors.HexColor("#1B2733"),
)
CELLB = ParagraphStyle(
    "cellb", parent=CELL, fontName="Helvetica-Bold",
)
CELLH = ParagraphStyle(
    "cellh", parent=CELL, fontName="Helvetica-Bold", textColor=colors.white, fontSize=6.9,
)
CELL_S = ParagraphStyle("cells", parent=CELL, fontSize=6.1, leading=7.5)


class Builder:
    def __init__(self, story):
        self.s = story

    def h1(self, text):
        self.s.append(Paragraph(text, H1))

    def h2(self, text):
        self.s.append(Paragraph(text, H2))

    def h3(self, text):
        self.s.append(Paragraph(text, H3))

    def p(self, text, style=BODY):
        self.s.append(Paragraph(text, style))

    def lead(self, text):
        self.s.append(Paragraph(text, LEAD))

    def bullets(self, items, style=BULLET):
        for it in items:
            self.s.append(Paragraph(it, style, bulletText="\u2022"))

    def note(self, text):
        self.s.append(Paragraph(text, NOTE))

    def spacer(self, h=6):
        self.s.append(Spacer(1, h))

    def pagebreak(self):
        self.s.append(PageBreak())

    def landscape_start(self):
        self.s.append(NextPageTemplate("landscape"))
        self.s.append(PageBreak())

    def portrait_start(self):
        self.s.append(NextPageTemplate("portrait"))
        self.s.append(PageBreak())

    def table(self, data, widths, header=True, font=6.6, repeat=1, align_center=None):
        t = Table(data, colWidths=widths, repeatRows=repeat if header else 0)
        cmds = [
            ("GRID", (0, 0), (-1, -1), 0.4, RULE),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]
        if header:
            cmds += [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
            ]
        t.setStyle(TableStyle(cmds))
        self.s.append(t)
        self.s.append(Spacer(1, 3))

    def caption(self, text):
        self.s.append(Paragraph(text, CAPTION))

    def figure(self, draw, width, height, caption_text):
        self.s.append(draw)
        self.caption(caption_text)


def make_chart(title, categories, series, colors_list, width=470, height=220, y_title=""):
    d = Drawing(width, height)
    bc = VerticalBarChart()
    bc.x = 42
    bc.y = 28
    bc.width = width - 62
    bc.height = height - 58
    bc.data = series
    bc.categoryAxis.categoryNames = categories
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 6.6
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 6.6
    bc.barWidth = 13
    bc.groupSpacing = 12
    bc.barLabels.nudge = 3
    bc.barLabels.fontName = "Helvetica"
    bc.barLabels.fontSize = 6.2
    bc.barLabels.visible = True
    for i, c in enumerate(colors_list):
        c = colors.HexColor(c) if isinstance(c, str) else c
        bc.bars[i].fillColor = c
        bc.bars[i].strokeColor = c
    if y_title:
        pass
    d.add(bc)
    return d


def header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 15 * mm, w - 18 * mm, 15 * mm)
    canvas.setFont("Helvetica", 7.4)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 11 * mm, "Global Competitive Landscape of Agentic AI Tools for Small Business Operations")
    canvas.drawRightString(w - 18 * mm, 11 * mm, "Page %d" % doc.page)
    canvas.setFont("Helvetica", 7.0)
    canvas.drawString(18 * mm, h - 12 * mm, "Bountix research report  |  December 2026  |  Draft for client review")
    canvas.restoreState()


def cover_bg(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 96 * mm, w, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(TEAL)
    canvas.rect(0, h - 100 * mm, w, 4 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#0B1722"))
    canvas.rect(0, 0, w, 34 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(18 * mm, 14 * mm, "Prepared for Bountix  |  Research report  |  December 2026")
    canvas.drawRightString(w - 18 * mm, 14 * mm, "Confidential - client review draft")
    canvas.restoreState()


def build_pdf(path, story, title, author="Research team"):
    doc = BaseDocTemplate(
        path, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm, topMargin=20 * mm, bottomMargin=20 * mm,
        title=title, author=author, subject="Agentic AI for small business operations",
    )
    fw = A4[0] - 36 * mm
    fh = A4[1] - 40 * mm
    frame_p = Frame(18 * mm, 20 * mm, fw, fh, id="p")
    lw, lh = landscape(A4)
    frame_l = Frame(16 * mm, 18 * mm, lw - 32 * mm, lh - 38 * mm, id="l")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[Frame(18 * mm, 20 * mm, A4[0] - 36 * mm, A4[1] - 60 * mm, id="c")],
                     onPage=cover_bg),
        PageTemplate(id="portrait", frames=[frame_p], onPage=header_footer),
        PageTemplate(id="landscape", frames=[frame_l], onPage=header_footer),
    ])
    doc.build(story)
