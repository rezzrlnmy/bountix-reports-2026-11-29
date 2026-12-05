"""Report layout kit for the digital-microfinance research report (Bountix)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle, PageBreak, NextPageTemplate,
                               KeepTogether, BaseDocTemplate, Frame, PageTemplate,
                               NextPageTemplate)
from reportlab.pdfgen import canvas as rl_canvas

PAGE_W, PAGE_H = A4
LM = RM = 44
TM = 56
BM = 50
CW = PAGE_W - LM - RM  # 507

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#0f6b6b")
LIGHT = colors.HexColor("#e8eef2")
LIGHT2 = colors.HexColor("#f4f7f9")
GREY = colors.HexColor("#4d4d4d")
RULE = colors.HexColor("#b9c6cf")
AMBER = colors.HexColor("#8a5a00")
RED = colors.HexColor("#8c1f1f")


def _styles():
    base = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=base["Title"], fontName="Helvetica-Bold",
                               fontSize=24, leading=28, textColor=NAVY, alignment=TA_LEFT,
                               spaceAfter=10)
    s["subtitle"] = ParagraphStyle("subtitle", parent=base["Normal"], fontName="Helvetica",
                                  fontSize=11.5, leading=15, textColor=GREY, alignment=TA_LEFT,
                                  spaceAfter=12)
    s["h1"] = ParagraphStyle("h1", parent=base["Heading1"], fontName="Helvetica-Bold",
                            fontSize=15.5, leading=19, textColor=NAVY, spaceBefore=10,
                            spaceAfter=7, keepWithNext=1)
    s["h2"] = ParagraphStyle("h2", parent=base["Heading2"], fontName="Helvetica-Bold",
                            fontSize=12.2, leading=15, textColor=TEAL, spaceBefore=10,
                            spaceAfter=4, keepWithNext=1)
    s["h3"] = ParagraphStyle("h3", parent=base["Heading3"], fontName="Helvetica-BoldOblique",
                            fontSize=10.2, leading=13, textColor=colors.HexColor("#222222"),
                            spaceBefore=8, spaceAfter=3, keepWithNext=1)
    s["body"] = ParagraphStyle("body", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=9.2, leading=12.4, alignment=TA_JUSTIFY, spaceAfter=6)
    s["bodyc"] = ParagraphStyle("bodyc", parent=s["body"], alignment=TA_LEFT)
    s["small"] = ParagraphStyle("small", parent=base["BodyText"], fontName="Helvetica",
                               fontSize=8.0, leading=10.6, alignment=TA_LEFT, textColor=GREY,
                               spaceAfter=3)
    s["caption"] = ParagraphStyle("caption", parent=base["BodyText"], fontName="Helvetica-Oblique",
                                 fontSize=8.0, leading=10.4, textColor=GREY, alignment=TA_LEFT,
                                 spaceBefore=2, spaceAfter=9)
    s["cell"] = ParagraphStyle("cell", parent=base["BodyText"], fontName="Helvetica",
                              fontSize=7.0, leading=8.7, alignment=TA_LEFT, spaceAfter=0)
    s["cellb"] = ParagraphStyle("cellb", parent=s["cell"], fontName="Helvetica-Bold")
    s["cellw"] = ParagraphStyle("cellw", parent=s["cell"], fontName="Helvetica-Bold",
                               textColor=colors.white)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=12, bulletIndent=4,
                                spaceAfter=3)
    s["quote"] = ParagraphStyle("quote", parent=s["body"], leftIndent=14, rightIndent=10,
                               fontName="Helvetica-Oblique", textColor=colors.HexColor("#2b2b2b"),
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


def B(text):
    return Paragraph(text, STYLES["bullet"], bulletText="-")


def SP(h=6):
    return Spacer(1, h)


def caption(text):
    return Paragraph(text, STYLES["caption"])


def table(data, widths, header=True, pad=3.0, bold_first_col=False):
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
                continue
            st = "cellw" if (header and i == 0) else "cellb" if bold_first_col and j == 0 else "cell"
            out.append(Paragraph(str(cell), STYLES[st]))
        rows.append(out)
    if sum(widths) > CW + 2:
        print("WIDTH WARN sum=%.1f CW=%.1f widths=%r first=%r" % (sum(widths), CW, [round(w,1) for w in widths], str(rows[0][0])[:40]))
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY)]
        for i in range(1, len(rows)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def box(flowables, bg=LIGHT, border=TEAL, pad=8):
    """Single-cell shaded box for callouts."""
    t = Table([[flowables]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, border),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad - 2),
    ]))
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
        self.line(LM, BM - 14, PAGE_W - RM, BM - 14)
        self.setFont("Helvetica", 7.2)
        self.setFillColor(GREY)
        self.drawString(LM, BM - 24, "Digital microfinance lending platforms: cross-regional evidence, 2019-2026")
        self.drawRightString(PAGE_W - RM, BM - 24, "Page %d of %d" % (self._pageNumber, total))
        self.restoreState()


def build_doc(path, story, title, subject):
    doc = BaseDocTemplate(
        path, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
        title=title, author="Bountix research desk", subject=subject,
        creator="ReportLab 5.1.0",
    )
    frame = Frame(LM, BM, CW, PAGE_H - TM - BM, id="body", leftPadding=0, rightPadding=0,
                  topPadding=0, bottomPadding=0)
    cover_frame = Frame(LM, BM, CW, PAGE_H - TM - BM, id="cover", leftPadding=0,
                       rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover_frame]),
        PageTemplate(id="body", frames=[frame], onPage=lambda c, d: _header(c, d)),
    ])
    doc.build(story, canvasmaker=NumberedCanvas)
    return doc


def _header(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(LM, PAGE_H - TM + 24, PAGE_W - RM, PAGE_H - TM + 24)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(LM, PAGE_H - TM + 17, "Research report | Commissioned for order cmx4yblqu02ghkc2p8qytdr1l")
    canv.drawRightString(PAGE_W - RM, PAGE_H - TM + 17, "Bountix | 4 December 2026")
    canv.restoreState()