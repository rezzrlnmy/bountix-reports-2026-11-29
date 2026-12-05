"""Shared ReportLab helpers for the Bountix plant-based dairy research report."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, CondPageBreak, Image,
)
from reportlab.pdfgen import canvas as rl_canvas

PAGE_W, PAGE_H = A4
M_L, M_R, M_T, M_B = 20 * mm, 20 * mm, 24 * mm, 20 * mm
CONTENT_W = PAGE_W - M_L - M_R

GREEN = colors.HexColor("#1E4634")
GREEN_LIGHT = colors.HexColor("#E9EFEA")
GREEN_MID = colors.HexColor("#2F6B54")
RULE = colors.HexColor("#B9C9BF")
GREY = colors.HexColor("#4A4A4A")
LIGHT_GREY = colors.HexColor("#F4F6F5")


def _styles():
    s = {}
    s["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=27,
                               leading=32, textColor=colors.white, alignment=TA_LEFT,
                               spaceAfter=6)
    s["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=13.5,
                                  leading=18, textColor=colors.HexColor("#DDE8E1"),
                                  alignment=TA_LEFT)
    s["cover_meta"] = ParagraphStyle("cover_meta", fontName="Helvetica", fontSize=9.5,
                                    leading=14, textColor=colors.HexColor("#22302A"))
    s["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16.5, leading=20,
                            textColor=GREEN, spaceBefore=14, spaceAfter=7, keepWithNext=1)
    s["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12.2, leading=15.5,
                            textColor=GREEN_MID, spaceBefore=10, spaceAfter=4, keepWithNext=1)
    s["h3"] = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=10.2, leading=13,
                            textColor=colors.HexColor("#22302A"), spaceBefore=7, spaceAfter=3,
                            keepWithNext=1)
    s["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.6, leading=13.4,
                              textColor=colors.HexColor("#1B1B1B"), alignment=TA_JUSTIFY,
                              spaceAfter=5)
    s["lead"] = ParagraphStyle("lead", parent=s["body"], fontSize=10.2, leading=14.4,
                              spaceAfter=7)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=11, bulletIndent=2,
                                spaceAfter=3.2)
    s["caption"] = ParagraphStyle("caption", fontName="Helvetica-Oblique", fontSize=7.9,
                                 leading=10.4, textColor=GREY, spaceBefore=2, spaceAfter=9)
    s["tcap"] = ParagraphStyle("tcap", fontName="Helvetica-Bold", fontSize=8.6, leading=11,
                              textColor=GREEN, spaceBefore=7, spaceAfter=3, keepWithNext=1)
    s["th"] = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.6, leading=9.4,
                            textColor=colors.white, alignment=TA_LEFT)
    s["td"] = ParagraphStyle("td", fontName="Helvetica", fontSize=7.5, leading=9.3,
                            textColor=colors.HexColor("#1B1B1B"))
    s["tdb"] = ParagraphStyle("tdb", fontName="Helvetica-Bold", fontSize=7.5, leading=9.3,
                             textColor=colors.HexColor("#1B1B1B"))
    s["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=8.2, leading=11,
                               textColor=GREY, spaceAfter=5)
    s["note"] = ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=7.9, leading=10.2,
                              textColor=GREY, spaceBefore=2, spaceAfter=8)
    s["toc"] = ParagraphStyle("toc", fontName="Helvetica", fontSize=9.6, leading=15,
                             textColor=colors.HexColor("#1B1B1B"))
    s["quote"] = ParagraphStyle("quote", parent=s["body"], fontSize=9.8, leading=14,
                               leftIndent=12, rightIndent=12, textColor=GREEN,
                               fontName="Helvetica-Oblique")
    return s


S = _styles()
_tbl_count = {"n": 0}
_fig_count = {"n": 0}


def H1(text):
    return Paragraph(text, S["h1"])


def H2(text):
    return Paragraph(text, S["h2"])


def H3(text):
    return Paragraph(text, S["h3"])


def P(text, style="body"):
    return Paragraph(text, S[style])


def B(text):
    return Paragraph(text, S["bullet"], bulletText="\u2022")


def caption(text):
    return Paragraph(text, S["caption"])


def tcap(text):
    _tbl_count["n"] += 1
    return Paragraph(f"Table {_tbl_count['n']}. {text}", S["tcap"])


def fcap(text):
    _fig_count["n"] += 1
    return Paragraph(f"Figure {_fig_count['n']}. {text}", S["caption"])


def table(data, widths, header=True, font_size=None, zebra=True, align=None):
    """data: list of rows; first row is header unless header=False. Cells are strings."""
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if i == 0 and header:
                st = S["th"]
            else:
                st = S["td"]
                if font_size:
                    st = ParagraphStyle("tdx", parent=st, fontSize=font_size,
                                       leading=font_size + 1.8)
            if isinstance(cell, Paragraph):
                out.append(cell)
            else:
                out.append(Paragraph(str(cell), st))
        rows.append(out)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="CENTER")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), GREEN if header else GREEN_MID),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    if zebra:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), LIGHT_GREY))
    if align:
        for col, a in align.items():
            cmds.append(("ALIGN", (col, 1), (col, -1), a))
    t.setStyle(TableStyle(cmds))
    return t


def figure(drawing, width=168 * mm, height=72 * mm):
    return [Spacer(1, 4), drawing, Spacer(1, 2)]


class NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self._footer(total)
            super().showPage()
        super().save()

    def _footer(self, total):
        self.saveState()
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(M_L, 14 * mm, PAGE_W - M_R, 14 * mm)
        self.setFont("Helvetica", 7.4)
        self.setFillColor(GREY)
        self.drawString(M_L, 10.2 * mm, "Plant-based dairy alternatives: competitive landscape and consumer adoption, 2020\u20132025")
        self.drawRightString(PAGE_W - M_R, 10.2 * mm, f"Page {self._pageNumber} of {total}")
        self.restoreState()


def doc(path, title="Plant-Based Dairy Alternatives"):
    doc = BaseDocTemplate(
        path, pagesize=A4, leftMargin=M_L, rightMargin=M_R,
        topMargin=M_T, bottomMargin=M_B,
        title=title, author="Bountix research desk",
        subject="Competitive landscape and consumer adoption of plant-based dairy alternatives",
    )
    frame = Frame(M_L, M_B, CONTENT_W, PAGE_H - M_T - M_B, id="normal",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])
    return doc


def header_footer(canv, doc_):
    canv.saveState()
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(M_L, PAGE_H - 15 * mm, "Research report")
    canv.drawRightString(PAGE_W - M_R, PAGE_H - 15 * mm, "Bountix \u00b7 December 2026")
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(M_L, PAGE_H - 17 * mm, PAGE_W - M_R, PAGE_H - 17 * mm)
    canv.restoreState()


def cover(doc_):
    from reportlab.platypus import Flowable

    class Band(Flowable):
        def __init__(self, width, height, color=GREEN):
            Flowable.__init__(self)
            self.width = width
            self.height = height
            self.color = color

        def draw(self):
            self.canv.setFillColor(self.color)
            self.canv.rect(0, 0, self.width, self.height, stroke=0, fill=1)

    story = []
    story.append(Spacer(1, 20 * mm))
    kicker = Table([[Paragraph("RESEARCH REPORT", ParagraphStyle(
        "kickerx", fontName="Helvetica-Bold", fontSize=9, leading=12,
        textColor=colors.HexColor("#BFD4C8")))]], colWidths=[CONTENT_W - 20 * mm])
    kicker.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(kicker)
    story.append(Spacer(1, 14 * mm))
    story.append(Paragraph("Plant-Based Dairy<br/>Alternatives", S["title"]))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph(
        "Competitive landscape and consumer adoption patterns in North America and Europe, 2020\u20132025",
        S["subtitle"]))
    story.append(Spacer(1, 24 * mm))

    meta = [
        [Paragraph("<b>Prepared for</b>", S["cover_meta"]), Paragraph("Bountix order, research-report category", S["cover_meta"])],
        [Paragraph("<b>Subject</b>", S["cover_meta"]), Paragraph("Oat, almond, soy and emerging seed-based dairy alternatives", S["cover_meta"])],
        [Paragraph("<b>Coverage</b>", S["cover_meta"]), Paragraph("United States, Canada and nine European markets, 2020\u20132025", S["cover_meta"])],
        [Paragraph("<b>Evidence base</b>", S["cover_meta"]), Paragraph("28 public sources: official statistics, peer-reviewed studies, company filings and established industry reports", S["cover_meta"])],
        [Paragraph("<b>Date</b>", S["cover_meta"]), Paragraph("December 2026", S["cover_meta"])],
    ]
    mt = Table(meta, colWidths=[34 * mm, CONTENT_W - 34 * mm], hAlign="LEFT")
    mt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(mt)
    story.append(Spacer(1, 16 * mm))
    story.append(Paragraph(
        "This report is a desk review. It synthesises public sources only; no primary interviews, "
        "consumer panels or proprietary scanner data were commissioned. Figures attributed to market "
        "research firms are commercial estimates and are labelled as such. All estimates are given in "
        "nominal local currency terms as published by the source; no inflation adjustment has been applied.",
        ParagraphStyle("disc", fontName="Helvetica-Oblique", fontSize=8, leading=11.5, textColor=GREY)))
    story.append(PageBreak())
    return story