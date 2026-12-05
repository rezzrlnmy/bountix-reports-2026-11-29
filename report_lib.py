"""Shared styles and helpers for the Bountix land-registry report."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfgen import canvas as rl_canvas


PAGE_W, PAGE_H = A4
LM = RM = 46
TM = 58
BM = 52
CONTENT_W = PAGE_W - LM - RM

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#0f6b6b")
LIGHT = colors.HexColor("#e8eef2")
LIGHT2 = colors.HexColor("#f5f7f9")
GREY = colors.HexColor("#4d4d4d")
RULE = colors.HexColor("#b9c6cf")


def _styles():
    base = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=base["Title"], fontName="Helvetica-Bold",
                               fontSize=23, leading=27, textColor=NAVY, alignment=TA_LEFT,
                               spaceAfter=10)
    s["subtitle"] = ParagraphStyle("subtitle", parent=base["Normal"], fontName="Helvetica",
                                  fontSize=11.5, leading=15, textColor=GREY, alignment=TA_LEFT,
                                  spaceAfter=14)
    s["h1"] = ParagraphStyle("h1", parent=base["Heading1"], fontName="Helvetica-Bold",
                            fontSize=15.5, leading=19, textColor=NAVY, spaceBefore=16,
                            spaceAfter=7, keepWithNext=1)
    s["h2"] = ParagraphStyle("h2", parent=base["Heading2"], fontName="Helvetica-Bold",
                            fontSize=12.2, leading=15, textColor=TEAL, spaceBefore=11,
                            spaceAfter=4, keepWithNext=1)
    s["h3"] = ParagraphStyle("h3", parent=base["Heading3"], fontName="Helvetica-BoldOblique",
                            fontSize=10.2, leading=13, textColor=colors.HexColor("#222222"),
                            spaceBefore=8, spaceAfter=3, keepWithNext=1)
    s["body"] = ParagraphStyle("body", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=9.4, leading=13.1, alignment=TA_JUSTIFY,
                              spaceAfter=6)
    s["bodyc"] = ParagraphStyle("bodyc", parent=s["body"], alignment=TA_LEFT)
    s["small"] = ParagraphStyle("small", parent=base["BodyText"], fontName="Helvetica",
                               fontSize=8.1, leading=10.8, alignment=TA_LEFT, textColor=GREY,
                               spaceAfter=3)
    s["caption"] = ParagraphStyle("caption", parent=base["BodyText"], fontName="Helvetica-Oblique",
                                 fontSize=8.1, leading=10.6, textColor=GREY, alignment=TA_LEFT,
                                 spaceBefore=2, spaceAfter=10)
    s["cell"] = ParagraphStyle("cell", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=7.1, leading=8.8, alignment=TA_LEFT, spaceAfter=0)
    s["cellb"] = ParagraphStyle("cellb", parent=s["cell"], fontName="Helvetica-Bold")
    s["cellw"] = ParagraphStyle("cellw", parent=s["cell"], fontName="Helvetica-Bold",
                               textColor=colors.white)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=11, bulletIndent=3,
                                spaceAfter=3)
    s["quote"] = ParagraphStyle("quote", parent=s["body"], leftIndent=14, rightIndent=10,
                               fontName="Helvetica-Oblique", textColor=colors.HexColor("#333333"),
                               borderColor=RULE, borderWidth=0, borderPadding=0,
                               spaceBefore=4, spaceAfter=8)
    return s


STYLES = _styles()


def P(text, style="body"):
    return Paragraph(text, STYLES[style])


def H1(text):
    return Paragraph(text, STYLES["h1"])


def H2(text):
    return Paragraph(text, STYLES["h2"])


def H3(text):
    return Paragraph(text, STYLES["h3"])


def SP(h=6):
    return Spacer(1, h)


def caption(text):
    return Paragraph(text, STYLES["caption"])


def make_table(data, widths, header=True, font=7.1, repeat=1, pad=3.0):
    """data: list of rows; each cell may be str or Paragraph. Strings become cell paragraphs."""
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
            else:
                st = "cellw" if (header and i == 0) else "cell"
                out.append(Paragraph(str(cell), STYLES[st]))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=repeat if header else 0, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 2.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY)]
        for i in range(1, len(rows)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


class NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        rl_canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self._footer(total)
            rl_canvas.Canvas.showPage(self)
        rl_canvas.Canvas.save(self)

    def _footer(self, total):
        if self._pageNumber <= 1:
            return
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(LM, BM - 16, PAGE_W - RM, BM - 16)
        self.setFont("Helvetica", 7.4)
        self.setFillColor(GREY)
        self.drawString(LM, BM - 27, "Blockchain land registries: barriers, enablers and evidence")
        self.drawRightString(PAGE_W - RM, BM - 27, f"Page {self._pageNumber} of {total}")
        self.restoreState()


def on_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(LM, PAGE_H - TM + 22, PAGE_W - RM, PAGE_H - TM + 22)
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(LM, PAGE_H - TM + 15, "Research report | 4 December 2026")
    canv.drawRightString(PAGE_W - RM, PAGE_H - TM + 15, "Bountix commission")
    canv.restoreState()


def para_cell(text, bold=False):
    return Paragraph(text, STYLES["cellb" if bold else "cell"])