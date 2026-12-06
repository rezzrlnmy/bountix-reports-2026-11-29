"""Shared reportlab kit for the Bountix policy brief.

Style, page furniture and table helpers only. No content.
"""
import re

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate,
)

NAVY = HexColor("#14213D")
SLATE = HexColor("#3D4C59")
ACCENT = HexColor("#1F6F8B")
LIGHT = HexColor("#EDF2F6")
LIGHT2 = HexColor("#F7F9FA")
RULE = HexColor("#C3CFD8")
AMBER = HexColor("#9A5B00")
GREEN = HexColor("#1E5B3C")

BODY_FONT = "LibSerif"
SANS = "LibSans"

BODY = ParagraphStyle(
    "body", fontName=BODY_FONT, fontSize=9.5, leading=13.0,
    alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=HexColor("#1B1B1B"),
)
BODY_TIGHT = ParagraphStyle("bodytight", parent=BODY, spaceAfter=2.5)
LEAD = ParagraphStyle(
    "lead", parent=BODY, fontSize=10.6, leading=14.6, textColor=SLATE, spaceAfter=8,
)
H1 = ParagraphStyle(
    "h1", fontName=SANS, fontSize=16.5, leading=19.5, textColor=NAVY,
    spaceBefore=14, spaceAfter=7, keepWithNext=1,
)
H2 = ParagraphStyle(
    "h2", fontName=SANS, fontSize=11.6, leading=14.5, textColor=ACCENT,
    spaceBefore=10, spaceAfter=4, keepWithNext=1,
)
H3 = ParagraphStyle(
    "h3", fontName=SANS, fontSize=9.9, leading=12.6, textColor=NAVY,
    spaceBefore=7, spaceAfter=3, keepWithNext=1,
)
BULLET = ParagraphStyle(
    "bullet", parent=BODY, leftIndent=11, bulletIndent=2, spaceAfter=3.2,
    alignment=TA_LEFT,
)
CAPTION = ParagraphStyle(
    "caption", fontName=SANS, fontSize=7.4, leading=9.6, textColor=SLATE,
    spaceBefore=2, spaceAfter=9,
)
SOURCE = ParagraphStyle(
    "source", fontName=BODY_FONT, fontSize=7.9, leading=10.2, textColor=SLATE,
    spaceBefore=2, spaceAfter=7,
)
NOTE = ParagraphStyle(
    "note", parent=BODY, fontSize=8.4, leading=11.2, textColor=SLATE,
    backColor=LIGHT2, borderColor=RULE, borderWidth=0.6, borderPadding=6,
    spaceBefore=4, spaceAfter=8,
)
CELL = ParagraphStyle(
    "cell", fontName=SANS, fontSize=7.0, leading=8.8, textColor=HexColor("#1B1B1B"),
)
CELL_B = ParagraphStyle("cellb", parent=CELL, fontName=f"{SANS}-Bold")
CELL_H = ParagraphStyle(
    "cellh", fontName=f"{SANS}-Bold", fontSize=7.0, leading=8.8, textColor=white,
)
CELL_S = ParagraphStyle("cells", parent=CELL, fontSize=6.5, leading=8.2)


PROSE = []

_TAG = re.compile(r"<[^>]+>")


def _rec(text):
    if isinstance(text, str):
        PROSE.append(_TAG.sub(" ", text))


def p(text, style=BODY):
    _rec(text)
    return Paragraph(text, style)


def bullet(text):
    _rec(text)
    return Paragraph(text, BULLET, bulletText="\u2022")


def h1(num, text):
    return Paragraph(f"{num}&nbsp;&nbsp;{text}", H1)


def h2(text):
    return Paragraph(text, H2)


def h3(text):
    return Paragraph(text, H3)


def estimate(text):
    return f'<font color="#9A5B00"><b>[ESTIMATE]</b></font> {text}'


def source(text):
    return Paragraph(text, SOURCE)


def callout(title, body, fill=LIGHT, bar=ACCENT):
    _rec(body)
    inner = [[Paragraph(f"<b>{title}</b>", ParagraphStyle(
        "ct", fontName=SANS, fontSize=8.6, leading=11, textColor=NAVY, spaceAfter=3)),
        Paragraph(body, ParagraphStyle(
            "cb", fontName=BODY_FONT, fontSize=8.6, leading=11.4, textColor=HexColor("#1B1B1B")))]]
    t = Table(inner, colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), fill),
        ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def data_table(header, rows, widths, font=CELL, header_font=CELL_H, repeat=1):
    data = [[Paragraph(h, header_font) for h in header]]
    for r in rows:
        data.append([c if isinstance(c, Paragraph) else Paragraph(str(c), font) for c in r])
    t = Table(data, colWidths=widths, repeatRows=repeat, hAlign="LEFT")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def _decor(canv, doc, title, right):
    canv.saveState()
    w, h = A4
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(20 * mm, h - 17 * mm, w - 20 * mm, h - 17 * mm)
    canv.setFont(SANS, 6.9)
    canv.setFillColor(SLATE)
    canv.drawString(20 * mm, h - 15.4 * mm, title)
    canv.drawRightString(w - 20 * mm, h - 15.4 * mm, right)
    canv.line(20 * mm, 16 * mm, w - 20 * mm, 16 * mm)
    canv.setFont(SANS, 7.2)
    canv.drawString(20 * mm, 12.2 * mm, "Bountix policy brief  |  public sources only  |  6 December 2026")
    canv.restoreState()


def _decor_land(canv, doc, title, right):
    canv.saveState()
    w, h = landscape(A4)
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(16 * mm, h - 16 * mm, w - 16 * mm, h - 16 * mm)
    canv.setFont(SANS, 6.9)
    canv.setFillColor(SLATE)
    canv.drawString(16 * mm, h - 14.6 * mm, title)
    canv.drawRightString(w - 16 * mm, h - 14.6 * mm, right)
    canv.line(16 * mm, 15 * mm, w - 16 * mm, 15 * mm)
    canv.setFont(SANS, 7.2)
    canv.drawString(16 * mm, 11.4 * mm, "Bountix policy brief  |  public sources only  |  6 December 2026")
    canv.restoreState()


def make_doc(path, title, right_meta):
    from reportlab.pdfgen import canvas as rl_canvas

    class Canv(rl_canvas.Canvas):
        def __init__(self, *a, **kw):
            rl_canvas.Canvas.__init__(self, *a, **kw)
            self._saved = []

        def showPage(self):
            self._saved.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            total = len(self._saved)
            for state in self._saved:
                self.__dict__.update(state)
                self.setFont(SANS, 7.2)
                self.setFillColor(SLATE)
                self.drawRightString(A4[0] - 20 * mm, 12.2 * mm, f"Page {self._pageNumber} of {total}")
                rl_canvas.Canvas.showPage(self)
            rl_canvas.Canvas.save(self)

    doc = BaseDocTemplate(
        path, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm, topMargin=21 * mm, bottomMargin=20 * mm,
        title=title, author="Bountix research desk", subject="Comparative policy brief",
    )
    frame_p = Frame(20 * mm, 20 * mm, A4[0] - 40 * mm, A4[1] - 44 * mm, id="p")
    W, H = landscape(A4)
    frame_l = Frame(16 * mm, 18 * mm, W - 32 * mm, H - 38 * mm, id="l")
    doc.addPageTemplates([
        PageTemplate(id="portrait", frames=[frame_p], pagesize=A4,
                    onPage=lambda c, d: _decor(c, d, title, right_meta)),
        PageTemplate(id="landscape", frames=[frame_l], pagesize=landscape(A4),
                    onPage=lambda c, d: _decor_land(c, d, title, right_meta)),
    ])
    return doc