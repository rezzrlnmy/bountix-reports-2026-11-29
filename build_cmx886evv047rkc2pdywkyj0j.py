"""Build engine for the Bountix creator-economy research report."""
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, KeepTogether, NextPageTemplate,
)
from reportlab.pdfgen import canvas as rl_canvas

OUT = os.path.dirname(os.path.abspath(__file__))
NAVY = colors.HexColor("#16324F")
TEAL = colors.HexColor("#2E6E7E")
LIGHT = colors.HexColor("#EAF0F4")
RULE = colors.HexColor("#B9C6CF")
GREY = colors.HexColor("#4A5A66")

S = {
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=8.4, leading=11.15,
                          alignment=TA_JUSTIFY, spaceAfter=4.2, textColor=colors.HexColor("#1B1B1B")),
    "bodyc": ParagraphStyle("bodyc", fontName="Helvetica", fontSize=8.4, leading=11.15,
                          alignment=TA_LEFT, spaceAfter=4.2, textColor=colors.HexColor("#1B1B1B")),
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16, leading=19,
                        textColor=NAVY, spaceBefore=2, spaceAfter=8),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.4, leading=14,
                        textColor=TEAL, spaceBefore=7, spaceAfter=3),
    "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=9.8, leading=12.4,
                        textColor=NAVY, spaceBefore=5, spaceAfter=2),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=7.8, leading=10.2,
                           textColor=GREY, spaceBefore=2, spaceAfter=6),
    "cell": ParagraphStyle("cell", fontName="Helvetica", fontSize=6.9, leading=8.5,
                          textColor=colors.HexColor("#1B1B1B")),
    "cellb": ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=6.9, leading=8.5,
                           textColor=colors.white),
    "cellh": ParagraphStyle("cellh", fontName="Helvetica-Bold", fontSize=7.1, leading=8.8,
                           textColor=colors.white),
    "cap": ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=8.4, leading=10.6,
                         textColor=NAVY, spaceBefore=8, spaceAfter=2),
    "src": ParagraphStyle("src", fontName="Helvetica-Oblique", fontSize=6.9, leading=8.7,
                         textColor=GREY, spaceAfter=8),
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=25, leading=29,
                           textColor=NAVY, alignment=TA_LEFT),
    "sub": ParagraphStyle("sub", fontName="Helvetica", fontSize=13, leading=17,
                         textColor=TEAL, alignment=TA_LEFT),
    "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=9.6, leading=14,
                          textColor=colors.HexColor("#22303A")),
    "quote": ParagraphStyle("quote", fontName="Helvetica-Oblique", fontSize=9.2, leading=13,
                           textColor=colors.HexColor("#22303A"), leftIndent=12, rightIndent=12,
                           spaceBefore=4, spaceAfter=6),
}

S["bodyc"] = ParagraphStyle("bodyc", parent=S["body"], alignment=TA_LEFT)


def _p(text, style="body"):
    return Paragraph(text, S[style])


class E:
    def __init__(self):
        self.f = []

    def h1(self, t, pb=True):
        if pb:
            self.f.append(PageBreak())
        self.f.append(Paragraph(t, S["h1"]))
        self.f.append(Table([[""]], colWidths=[17.0 * cm], rowHeights=[2.2],
                           style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
        self.f.append(Spacer(1, 4))

    def h2(self, t):
        self.f.append(Paragraph(t, S["h2"]))

    def h3(self, t):
        self.f.append(Paragraph(t, S["h3"]))

    def p(self, t):
        self.f.append(Paragraph(t, S["body"]))

    def pc(self, t):
        self.f.append(Paragraph(t, S["bodyc"]))

    def bullets(self, items):
        for it in items:
            self.f.append(Paragraph("&bull;&nbsp; " + it, S["bodyc"]))

    def numbered(self, items):
        for i, it in enumerate(items, 1):
            self.f.append(Paragraph(f"<b>{i}.</b>&nbsp; {it}", S["bodyc"]))

    def quote(self, t):
        self.f.append(Paragraph(t, S["quote"]))

    def table(self, caption, source, data, widths, font=7.1, header=True, first_col_bold=True):
        rows = []
        for r_i, row in enumerate(data):
            out = []
            for c_i, cell in enumerate(row):
                st = "cell"
                if header and r_i == 0:
                    st = "cellh"
                elif first_col_bold and c_i == 0 and r_i > 0:
                    st = "cellb"
                out.append(Paragraph(str(cell), S[st]))
            rows.append(out)
        t = Table(rows, colWidths=[w * cm for w in widths], repeatRows=1 if header else 0)
        cmds = [
            ("GRID", (0, 0), (-1, -1), 0.35, RULE),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
            ("TOPPADDING", (0, 0), (-1, -1), 2.0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2.0),
        ]
        if header:
            cmds.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
            for i in range(1, len(rows)):
                if i % 2 == 0:
                    cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
        t.setStyle(TableStyle(cmds))
        self.f.append(Paragraph(caption, S["cap"]))
        self.f.append(t)
        self.f.append(Paragraph(source, S["src"]))

    def fig(self, path, caption, source, width_cm=15.4):
        self.f.append(Paragraph(caption, S["cap"]))
        self.f.append(Image(path, width=width_cm * cm, height=width_cm * cm * 0.44))
        self.f.append(Paragraph(source, S["src"]))

    def note(self, title, text):
        t = Table([[Paragraph(f"<b>{title}</b>", S["bodyc"]), Paragraph(text, S["bodyc"])]],
                  colWidths=[4.0 * cm, 13.0 * cm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F3F6F8")),
            ("BOX", (0, 0), (-1, -1), 0.5, RULE),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        self.f.append(t)
        self.f.append(Spacer(1, 4))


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
        if self._pageNumber == 1:
            return
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.4)
        self.line(2.0 * cm, 1.45 * cm, 19.0 * cm, 1.45 * cm)
        self.setFont("Helvetica", 7.2)
        self.setFillColor(GREY)
        self.drawString(2.0 * cm, 1.05 * cm,
                       "Creator-economy monetisation pathways beyond social-platform revenue sharing")
        self.drawRightString(19.0 * cm, 1.05 * cm, f"Page {self._pageNumber} of {total}")
        self.restoreState()


def build(story, path):
    doc = BaseDocTemplate(
        path, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
        topMargin=1.7 * cm, bottomMargin=1.8 * cm,
        title="Creator-Economy Monetisation Pathways Beyond Social-Platform Revenue Sharing",
        author="Research Desk",
        subject="Cited research report",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="n")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])
    doc.build(story.f, canvasmaker=NumberedCanvas)