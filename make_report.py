# -*- coding: utf-8 -*-
"""Build the four-day-week research report PDF with reportlab platypus."""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.colors import HexColor
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                               NextPageTemplate)
from reportlab.pdfgen import canvas as rl_canvas

import c1, c2, c3

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4j9y6y0226kc2p02iiiysn.pdf"
TITLE = "The Four-Day Week in 2026"


def make_styles():
    return {
        "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=25,
                               leading=29, alignment=TA_CENTER, spaceAfter=8),
        "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=13.5,
                                  leading=17, alignment=TA_CENTER,
                                  textColor=HexColor("#33475b"), spaceAfter=10),
        "lead": ParagraphStyle("lead", fontName="Helvetica", fontSize=10.2, leading=14.5,
                              alignment=TA_JUSTIFY, spaceAfter=8),
        "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15, leading=18,
                            spaceBefore=12, spaceAfter=7, textColor=HexColor("#1f3a5f")),
        "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.4, leading=14.5,
                            spaceBefore=10, spaceAfter=4, textColor=HexColor("#2c4a6b")),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.1,
                              alignment=TA_JUSTIFY, spaceAfter=6),
        "small": ParagraphStyle("small", fontName="Helvetica-Oblique", fontSize=7.8,
                               leading=10.2, alignment=TA_JUSTIFY, spaceBefore=2,
                               spaceAfter=8, textColor=HexColor("#333333")),
        "source": ParagraphStyle("source", fontName="Helvetica", fontSize=8.1, leading=10.8,
                                alignment=TA_JUSTIFY, leftIndent=14, firstLineIndent=-14,
                                spaceAfter=5),
    }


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
            self.draw_footer(total)
            rl_canvas.Canvas.showPage(self)
        rl_canvas.Canvas.save(self)

    def draw_footer(self, total):
        self.saveState()
        self.setStrokeColor(HexColor("#b9c2cc"))
        self.setLineWidth(0.5)
        self.line(18 * mm, 14 * mm, A4[0] - 18 * mm, 14 * mm)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(HexColor("#444444"))
        self.drawString(18 * mm, 10.5 * mm, TITLE + "  |  Research report  |  3 December 2026")
        self.drawRightString(A4[0] - 18 * mm, 10.5 * mm, "Page %d of %d" % (self._pageNumber, total))
        self.restoreState()


def header(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(HexColor("#55606c"))
    canv.drawString(18 * mm, A4[1] - 14 * mm, "Global Shift Toward Four-Day Workweek Models")
    canv.drawRightString(A4[0] - 18 * mm, A4[1] - 14 * mm, "Bountix research report")
    canv.setStrokeColor(HexColor("#b9c2cc"))
    canv.setLineWidth(0.5)
    canv.line(18 * mm, A4[1] - 16.5 * mm, A4[0] - 18 * mm, A4[1] - 16.5 * mm)
    canv.restoreState()


def main():
    styles = make_styles()
    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=22 * mm, bottomMargin=20 * mm,
        title=TITLE, author="Bountix research desk",
        subject="Four-day workweek adoption, productivity and wellbeing, 2020-2026",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=header),
        PageTemplate(id="body", frames=[frame], onPage=header),
    ])

    story = [NextPageTemplate("body")]
    story += c1.build(styles)
    story += c2.build(styles)
    story += c3.build(styles)

    doc.build(story, canvasmaker=NumberedCanvas)
    print("WROTE", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()