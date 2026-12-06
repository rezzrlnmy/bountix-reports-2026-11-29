"""Shared reportlab scaffolding for the Bountix market-entry report."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate, CondPageBreak, Flowable,
)
from reportlab.platypus.tableofcontents import TableOfContents

FONT = "DejaVu"
FONT_B = "DejaVu-B"
NAVY = colors.HexColor("#14263B")
AMBER = colors.HexColor("#8A4B08")
INK = colors.HexColor("#1D2733")
MUTED = colors.HexColor("#5B6673")
RULE = colors.HexColor("#C9CED5")
LIGHT = colors.HexColor("#EEF1F4")
LIGHT2 = colors.HexColor("#F7F8F9")
PALE_AMBER = colors.HexColor("#F6EEE3")
WHITE = colors.white

_W = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
_WB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
pdfmetrics.registerFont(TTFont(FONT, _W))
pdfmetrics.registerFont(TTFont(FONT_B, _WB))
pdfmetrics.registerFontFamily(FONT, normal=FONT, bold=FONT_B, italic=FONT, boldItalic=FONT_B)


def st(name, **kw):
    base = dict(fontName=FONT, fontSize=7.6, leading=9.9, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=3.6)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "body": st("body"),
    "bodyc": st("bodyc", alignment=TA_LEFT, spaceAfter=3),
    "lead": st("lead", fontSize=9.0, leading=12.2, textColor=colors.HexColor("#2B3644")),
    "h1": st("h1", fontName=FONT_B, fontSize=15, leading=18.5, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=2, spaceAfter=2),
    "h1num": st("h1num", fontName=FONT_B, fontSize=8.4, leading=10, textColor=AMBER,
                alignment=TA_LEFT, spaceBefore=0, spaceAfter=1),
    "h2": st("h2", fontName=FONT_B, fontSize=10.2, leading=13, textColor=NAVY,
             alignment=TA_LEFT, spaceBefore=8, spaceAfter=3),
    "h3": st("h3", fontName=FONT_B, fontSize=9.2, leading=11.8, textColor=AMBER,
             alignment=TA_LEFT, spaceBefore=5, spaceAfter=2),
    "bullet": st("bullet", leftIndent=11, bulletIndent=2, spaceAfter=2.6, alignment=TA_LEFT),
    "caption": st("caption", fontSize=7.0, leading=9.0, textColor=MUTED,
                  alignment=TA_LEFT, spaceBefore=2, spaceAfter=7),
    "tcell": st("tcell", fontSize=6.6, leading=8.3, alignment=TA_LEFT, spaceAfter=0),
    "tcellc": st("tcellc", fontSize=6.6, leading=8.3, alignment=TA_CENTER, spaceAfter=0),
    "thead": st("thead", fontName=FONT_B, fontSize=6.6, leading=8.3, textColor=WHITE,
                alignment=TA_LEFT, spaceAfter=0),
    "theadc": st("theadc", fontName=FONT_B, fontSize=6.6, leading=8.3, textColor=WHITE,
                 alignment=TA_CENTER, spaceAfter=0),
    "source": st("source", fontSize=7.1, leading=9.2, textColor=MUTED, alignment=TA_LEFT, spaceAfter=6),
    "kpi_n": st("kpi_n", fontName=FONT_B, fontSize=16, leading=18, textColor=NAVY, alignment=TA_CENTER, spaceAfter=0),
    "kpi_l": st("kpi_l", fontSize=7.1, leading=9.2, textColor=MUTED, alignment=TA_CENTER, spaceAfter=0),
    "toc0": st("toc0", fontName=FONT_B, fontSize=9.4, leading=13.5, textColor=NAVY,
               alignment=TA_LEFT, spaceAfter=1),
    "toc1": st("toc1", fontSize=8.4, leading=11.6, textColor=INK, alignment=TA_LEFT,
               leftIndent=14, spaceAfter=0.5),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


def B(items, style="bullet"):
    return [Paragraph(f"<bullet>&bull;</bullet>{t}", S[style]) for t in items]


def src(text):
    return Paragraph(f"<b>Source.</b> {text}", S["source"])


def data_table(header, rows, widths, align=None, header_bg=NAVY, font=7.5, repeat=1):
    """header: list[str]; rows: list[list[str]]; widths in inches."""
    tot = float(sum(widths))
    if tot > 5.45:
        k = 5.45 / tot
        widths = [w * k for w in widths]
    align = align or ["L"] + ["C"] * (len(header) - 1)
    amap = {"L": "left", "C": "center", "R": "right"}
    hdr = [Paragraph(h, S["thead"] if i == 0 else S["theadc"]) for i, h in enumerate(header)]
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            sty = S["tcell"] if align[i] == "L" else S["tcellc"]
            cells.append(Paragraph(str(c), sty))
        body.append(cells)
    t = Table([hdr] + body, colWidths=[w * inch for w in widths], repeatRows=repeat, hAlign="CENTER")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, RULE),
        ("GRID", (0, 0), (-1, -1), 0.25, RULE),
    ]
    for i in range(1, len(body) + 1):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


class HRule(Flowable):
    def __init__(self, width=100 * mm, thickness=0.9, color=AMBER, space=3):
        Flowable.__init__(self)
        self.width, self.thickness, self.color, self.space = width, thickness, color, space

    def wrap(self, aw, ah):
        return (self.width, self.thickness + self.space * 2)

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.space, self.width, self.space)


class Band(Flowable):
    """Full-width tinted band with a paragraph inside."""
    def __init__(self, text, width=100 * mm, bg=PALE_AMBER, bar=AMBER, style="body", pad=7):
        Flowable.__init__(self)
        self.text, self.width, self.bg, self.bar, self.style, self.pad = text, width, bg, bar, style, pad

    def wrap(self, aw, ah):
        p = Paragraph(self.text, S[self.style])
        w, h = p.wrap(self.width - 2 * self.pad, 1000)
        self._p = p
        return (self.width, h + 2 * self.pad + 3)

    def draw(self):
        self.canv.setFillColor(self.bg)
        self.canv.rect(0, 0, self.width, self.height, stroke=0, fill=1)
        self.canv.setFillColor(self.bar)
        self.canv.rect(0, 0, 2.2, self.height, stroke=0, fill=1)
        self._p.drawOn(self.canv, self.pad, self.pad + 1.5)


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=letter,
                                leftMargin=38 * mm, rightMargin=38 * mm,
                                topMargin=30 * mm, bottomMargin=28 * mm,
                                title="Modular Furniture Market-Entry Feasibility Study",
                                author="Bountix research desk", **kw)
        frame = Frame(self.leftMargin, self.bottomMargin,
                      self.width, self.height, id="main", showBoundary=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="main", frames=[frame], onPage=self.main_page),
        ])

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == "h1" and self.page > 1:
                text = flowable.getPlainText()
                if text.strip() != "Contents":
                    self.notify("TOCEntry", (0, text, self.page))

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 118 * mm, letter[0], 118 * mm, stroke=0, fill=1)
        canv.setFillColor(AMBER)
        canv.rect(0, letter[1] - 121 * mm, letter[0], 3 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#9FB0C2"))
        canv.setFont(FONT, 7.6)
        canv.drawString(52 * mm, 18 * mm, "BOUNTIX  |  MARKET-ENTRY FEASIBILITY RESEARCH  |  ORDER cmxbbwstc00syo30xg2xyx4")
        canv.drawRightString(letter[0] - 52 * mm, 18 * mm, "December 2026")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(52 * mm, 24 * mm, letter[0] - 52 * mm, 24 * mm)
        canv.restoreState()

    def main_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, letter[1] - 22 * mm, letter[0], 22 * mm, stroke=0, fill=1)
        canv.setFillColor(WHITE)
        canv.setFont(FONT_B, 7.4)
        canv.drawString(52 * mm, letter[1] - 13.4 * mm, "MODULAR FURNITURE  |  MARKET-ENTRY FEASIBILITY STUDY")
        canv.setFont(FONT, 7.4)
        canv.drawRightString(letter[0] - 52 * mm, letter[1] - 13.4 * mm, "December 2026  |  v1.0")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.6)
        canv.line(52 * mm, 34 * mm, letter[0] - 52 * mm, 34 * mm)
        canv.setFillColor(MUTED)
        canv.setFont(FONT, 7.2)
        canv.drawString(52 * mm, 24 * mm, "Prepared for internal decision support. Figures are attributed in-text and in the source register.")
        canv.drawRightString(letter[0] - 52 * mm, 24 * mm, f"Page {doc.page}")
        canv.restoreState()