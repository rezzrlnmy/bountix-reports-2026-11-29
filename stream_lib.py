"""Shared reportlab scaffolding for the streaming-churn insight report."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable)

WORKSPACE = "/root/.hermes/cache/scratch/bountix-reports"
FIGDIR = os.path.join(WORKSPACE, "figs")
OUTPDF = os.path.join(WORKSPACE, "bountix_cmxbbw3r700smo30xdt50pplc.pdf")

NAVY = colors.HexColor("#14263B")
AMBER = colors.HexColor("#8A4B08")
SLATE = colors.HexColor("#4A5A6A")
PALE = colors.HexColor("#E8ECF0")
ROW = colors.HexColor("#F4F6F8")
RULE = colors.HexColor("#B9C2CC")

FONT = "DejaVuSans"
FONT_B = "DejaVuSans-Bold"
FONT_I = "DejaVuSans-Oblique"
FONT_BI = "DejaVuSans-BoldOblique"

for name, path in {
    "DejaVuSans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "DejaVuSans-Bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "DejaVuSans-Oblique": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf",
    "DejaVuSans-BoldOblique": "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf",
}.items():
    pdfmetrics.registerFont(TTFont(name, path))


def body_style(size=8.7, leading=11.5, before=0, after=5, color=NAVY, align=TA_LEFT):
    return ParagraphStyle("body", fontName=FONT, fontSize=size, leading=leading,
                         textColor=color, spaceBefore=before, spaceAfter=after, alignment=align)


BODY = body_style()
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=11, bulletIndent=2, spaceAfter=2.6)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.4, leading=9.4, textColor=SLATE)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=7.0, leading=8.9, textColor=SLATE, spaceBefore=2, spaceAfter=7)
CAP = ParagraphStyle("cap", parent=BODY, fontSize=7.4, leading=9.3, textColor=NAVY, spaceBefore=3, spaceAfter=1)
H1 = ParagraphStyle("h1", fontName=FONT_B, fontSize=15.0, leading=18.0, textColor=NAVY, spaceBefore=2, spaceAfter=4)
H2 = ParagraphStyle("h2", fontName=FONT_B, fontSize=10.6, leading=13.0, textColor=NAVY, spaceBefore=9, spaceAfter=3)
H3 = ParagraphStyle("h3", fontName=FONT_B, fontSize=9.0, leading=11.4, textColor=AMBER, spaceBefore=6, spaceAfter=2)
TCELL = ParagraphStyle("tcell", fontName=FONT, fontSize=7.0, leading=8.9, textColor=NAVY)
TCELL_B = ParagraphStyle("tcellb", parent=TCELL, fontName=FONT_B)
TCELL_H = ParagraphStyle("tcellh", parent=TCELL, fontName=FONT_B, textColor=colors.white)
TCELL_S = ParagraphStyle("tcells", parent=TCELL, fontSize=6.8, leading=8.5)
COVER_T = ParagraphStyle("covert", fontName=FONT_B, fontSize=27, leading=31, textColor=colors.white)
COVER_S = ParagraphStyle("covers", fontName=FONT, fontSize=12.2, leading=16, textColor=colors.HexColor("#D8DEE5"))
COVER_M = ParagraphStyle("coverm", fontName=FONT, fontSize=8.6, leading=12, textColor=colors.HexColor("#C9D2DB"))


def P(text, style=BODY):
    return Paragraph(text, style)


def bullets(items, style=BULLET):
    return [Paragraph(t, style, bulletText="\u2022") for t in items]


def callout(title, text, bg=PALE, bar=AMBER):
    inner = [[Paragraph(f'<font name="DejaVuSans-Bold" color="#8A4B08" size="8.6">{title}</font>', BODY)],
             [Paragraph(text, ParagraphStyle("cot", parent=BODY, fontSize=8.2, leading=10.8, spaceAfter=0))]]
    t = Table(inner, colWidths=[6.86 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return [Spacer(1, 3), t, Spacer(1, 7)]


def data_table(header, rows, widths, font=7.0, header_bg=NAVY, zebra=True, align_first_left=True):
    hs = ParagraphStyle("th", parent=TCELL_H, fontSize=font)
    cs = ParagraphStyle("tc", parent=TCELL, fontSize=font)
    hdr = [Paragraph(h, hs) for h in header]
    data = [hdr]
    for r in rows:
        data.append([c if isinstance(c, Paragraph) else Paragraph(str(c), cs) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), ROW))
    t.setStyle(TableStyle(cmds))
    return t


def figure(path, caption, source, width=6.45 * inch, extra=None):
    from PIL import Image as PILImage
    iw, ih = PILImage.open(path).size
    h = width * ih / iw
    story = [Image(path, width=width, height=h), Spacer(1, 2)]
    story.append(Paragraph(caption, CAP))
    story.append(Paragraph(source, NOTE))
    if extra:
        story.append(Paragraph(extra, NOTE))
    return story


def source_line(text):
    return Paragraph(f'<font color="#4A5A6A" size="7.0">Source: {text}</font>', NOTE)


class Report(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=letter,
                                leftMargin=0.65 * inch, rightMargin=0.65 * inch,
                                topMargin=0.80 * inch, bottomMargin=0.68 * inch,
                                title="Consumer subscription churn in streaming services",
                                author="Research desk", subject="Data insight report", **kw)
        frame = Frame(self.leftMargin, self.bottomMargin,
                      self.width, self.height, id="main")
        self.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=self.decorate)])

    def decorate(self, canv, doc):
        canv.saveState()
        if doc.page > 1:
            canv.setStrokeColor(NAVY)
            canv.setLineWidth(0.9)
            canv.line(0.65 * inch, letter[1] - 0.62 * inch, letter[0] - 0.65 * inch, letter[1] - 0.62 * inch)
            canv.setFont(FONT, 7.0)
            canv.setFillColor(SLATE)
            canv.drawString(0.65 * inch, letter[1] - 0.55 * inch,
                            "Consumer subscription churn in streaming services")
            canv.drawRightString(letter[0] - 0.65 * inch, letter[1] - 0.55 * inch,
                                "Data insight report  |  December 2026")
            canv.setStrokeColor(RULE)
            canv.setLineWidth(0.5)
            canv.line(0.65 * inch, 0.62 * inch, letter[0] - 0.65 * inch, 0.62 * inch)
            canv.setFont(FONT, 7.0)
            canv.drawString(0.65 * inch, 0.47 * inch, "OECD-focused evidence review  |  Post-2022 data  |  Public sources only")
            canv.drawRightString(letter[0] - 0.65 * inch, 0.47 * inch, f"Page {doc.page}")
        else:
            canv.setFillColor(NAVY)
            canv.rect(0, 0, letter[0], letter[1], stroke=0, fill=1)
        canv.restoreState()