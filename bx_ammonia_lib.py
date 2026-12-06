"""Shared reportlab helpers for the green ammonia report."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate)
from reportlab.pdfgen import canvas as rl_canvas

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#0f6f6c")
LIGHT = colors.HexColor("#eef3f6")
LIGHT2 = colors.HexColor("#f7f9fa")
GREY = colors.HexColor("#5b6770")
RULE = colors.HexColor("#c9d4dc")

PAGE_W, PAGE_H = A4
MARGIN = 18 * mm

def styles():
    s = {}
    s["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=25, leading=30,
                               textColor=NAVY, alignment=TA_LEFT, spaceAfter=6)
    s["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=14, leading=19,
                                  textColor=TEAL, alignment=TA_LEFT, spaceAfter=4)
    s["cover_meta"] = ParagraphStyle("cover_meta", fontName="Helvetica", fontSize=10, leading=15,
                                    textColor=GREY, alignment=TA_LEFT)
    s["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16, leading=20,
                            textColor=NAVY, spaceBefore=14, spaceAfter=7)
    s["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=15,
                             textColor=TEAL, spaceBefore=10, spaceAfter=4)
    s["h3"] = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=10.5, leading=13.5,
                             textColor=NAVY, spaceBefore=8, spaceAfter=3)
    s["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=13.2,
                              alignment=TA_JUSTIFY, spaceAfter=5.5)
    s["bodyc"] = ParagraphStyle("bodyc", parent=s["body"], alignment=TA_LEFT)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=11, bulletIndent=3,
                                spaceAfter=3)
    s["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=7.8, leading=10.2,
                               textColor=GREY, alignment=TA_LEFT, spaceAfter=3)
    s["caption"] = ParagraphStyle("caption", fontName="Helvetica-Oblique", fontSize=8, leading=10.5,
                                 textColor=GREY, spaceBefore=2, spaceAfter=8)
    s["th"] = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.6, leading=9.6,
                            textColor=colors.white, alignment=TA_LEFT)
    s["td"] = ParagraphStyle("td", fontName="Helvetica", fontSize=7.6, leading=9.6, alignment=TA_LEFT)
    s["tdc"] = ParagraphStyle("tdc", parent=s["td"], alignment=TA_CENTER)
    s["callout"] = ParagraphStyle("callout", fontName="Helvetica", fontSize=9, leading=12.5,
                                 alignment=TA_LEFT, textColor=NAVY)
    s["toc"] = ParagraphStyle("toc", fontName="Helvetica", fontSize=9.5, leading=14, textColor=NAVY)
    return s

def P(text, style="body", s=None):
    return Paragraph(text, (s or styles())[style])

def B(text, s=None):
    return Paragraph(text, (s or styles())["bullet"], bulletText="\u2022")

def caption(text, s=None):
    return Paragraph(text, (s or styles())["caption"])

def make_table(header, rows, widths, font=7.6, header_bg=NAVY, zebra=True, align_center=None):
    st = styles()
    data = [[Paragraph(h, st["th"]) for h in header]]
    for r in rows:
        line = []
        for i, cell in enumerate(r):
            style = st["tdc"] if (align_center and i in align_center) else st["td"]
            line.append(Paragraph(str(cell), style))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t

def callout(title, text, s=None):
    st = styles()
    inner = [[Paragraph(f"<b>{title}</b>", st["callout"])],
             [Paragraph(text, st["callout"])]]
    t = Table(inner, colWidths=[PAGE_W - 2 * MARGIN - 12 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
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
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.4)
        self.line(MARGIN, 15 * mm, PAGE_W - MARGIN, 15 * mm)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(GREY)
        self.drawString(MARGIN, 11 * mm, "Green ammonia: production capacity and trade route feasibility, 2025-2030")
        self.drawRightString(PAGE_W - MARGIN, 11 * mm, f"Page {self._pageNumber} of {total}")
        self.restoreState()

def build_doc(path, front_matter):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=20 * mm, bottomMargin=20 * mm,
                          title="Global green ammonia production capacity and trade route feasibility, 2025-2030",
                          author="Bountix research deliverable",
                          subject="Industry research report")
    frame = Frame(MARGIN, 20 * mm, PAGE_W - 2 * MARGIN, PAGE_H - 40 * mm, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])
    doc.build(front_matter, canvasmaker=NumberedCanvas)