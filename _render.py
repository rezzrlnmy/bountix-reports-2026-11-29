"""Render the carbon credit verification research report to PDF with reportlab.
"""
import os
import glob

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, PageBreak, KeepTogether,
)
from reportlab.platypus.tableofcontents import TableOfContents

import _content_titles

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4ruya202awkc2puqk6a3dr.pdf"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ---------- styles ----------
ss = getSampleStyleSheet()

H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                    fontSize=15, leading=19, spaceBefore=16, spaceAfter=8,
                    textColor=colors.HexColor("#1a3a5c"))
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontName="Helvetica-Bold",
                    fontSize=12.5, leading=15.5, spaceBefore=12, spaceAfter=7,
                    textColor=colors.HexColor("#1a3a5c"))
H3 = ParagraphStyle("H3", parent=ss["Heading3"], fontName="Helvetica-Bold",
                    fontSize=10.5, leading=13.5, spaceBefore=9, spaceAfter=5)
P = ParagraphStyle("P", parent=ss["BodyText"], fontName="Helvetica",
                   fontSize=9.5, leading=13.5, spaceAfter=7)
BULLET = ParagraphStyle("Bullet", parent=P, leftIndent=16, bulletIndent=5,
                        spaceAfter=3)
REF = ParagraphStyle("Ref", parent=P, fontSize=8.5, leading=11.5, spaceAfter=3,
                     leftIndent=20, firstLineIndent=-16)
QUOTE = ParagraphStyle("Quote", parent=P, leftIndent=20, rightIndent=16,
                       fontName="Helvetica-Oblique", textColor=colors.HexColor("#444444"))
TITLE = ParagraphStyle("Title", parent=ss["Title"], fontName="Helvetica-Bold",
                       fontSize=24, leading=30, textColor=colors.HexColor("#1a3a5c"))
SUBTITLE = ParagraphStyle("Subtitle", parent=ss["Normal"], fontName="Helvetica",
                          fontSize=13, leading=17, textColor=colors.HexColor("#555555"))
SMALL = ParagraphStyle("Small", parent=ss["Normal"], fontSize=8, leading=10,
                       textColor=colors.HexColor("#777777"))
TOC1 = ParagraphStyle("TOC1", fontName="Helvetica-Bold", fontSize=10, leading=16,
                      textColor=colors.HexColor("#1a3a5c"))
TOC2 = ParagraphStyle("TOC2", fontName="Helvetica", fontSize=9.5, leading=14,
                      leftIndent=18, textColor=colors.HexColor("#333333"))


def h1(t): return Paragraph(_content_titles.SECTION_TITLES.get(t, t), H1)
def h2(t): return Paragraph(t, H2)
def h3(t): return Paragraph(t, H3)
def p(t): return Paragraph(t, P)
def bullet(t): return Paragraph(t, BULLET, bulletText="•")
def quote(cite, txt): return Paragraph(f"<i>{txt}</i>", QUOTE)
def ref(t): return Paragraph(t, REF)

def tbl(data, col_widths=None):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a3a5c")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7fb")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


class MyDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, **kw)
        frame = Frame(2.2*cm, 2.0*cm, A4[0]-4.4*cm, A4[1]-4.6*cm, id="main")
        self.addPageTemplates([PageTemplate(id="main", frames=[frame],
                              onPage=self._on_page)])
    def _on_page(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(colors.HexColor("#1a3a5c"))
        canv.setLineWidth(1.2)
        canv.line(2.2*cm, A4[1]-1.6*cm, A4[0]-2.2*cm, A4[1]-1.6*cm)
        canv.setFont("Helvetica", 8)
        canv.setFillColor(colors.HexColor("#666666"))
        canv.drawString(2.2*cm, A4[1]-1.4*cm, "Carbon Credit Verification: Global Standards and Double-Counting Risk")
        canv.drawRightString(A4[0]-2.2*cm, A4[1]-1.4*cm, f"Report {doc.page}")
        canv.setStrokeColor(colors.HexColor("#cccccc"))
        canv.setLineWidth(0.5)
        canv.line(2.2*cm, 1.6*cm, A4[0]-2.2*cm, 1.6*cm)
        canv.setFont("Helvetica", 8)
        canv.drawString(2.2*cm, 1.2*cm, "Bountix Research — Prepared for Bountix Admin Publisher")
        canv.drawCentredString(A4[0]/2, 1.2*cm, "Proprietary & Confidential")
        canv.drawRightString(A4[0]-2.2*cm, 1.2*cm, "Page %d" % doc.page)
        canv.restoreState()


doc = MyDocTemplate(OUT, pagesize=A4,
                    title="Global Carbon Credit Verification Standards and Double-Counting Risk",
                    author="Bountix Research")
story = []

# ---------- title page ----------
story.append(Spacer(1, 3.5*cm))
story.append(Paragraph("Global Carbon Credit Verification<br/>Standards and Double-Counting Risk", TITLE))
story.append(Spacer(1, 0.6*cm))
story.append(Paragraph("A Comparative Research Report on Voluntary and Compliance Verification Frameworks", SUBTITLE))
story.append(Spacer(1, 1.8*cm))
story.append(Paragraph("Prepared for: Bountix Admin Publisher", SUBTITLE))
story.append(Paragraph("Bountix Order: cmx4rw4b302c0kc2pn5kubjza  |  Bounty: cmx4ruya202awkc2puqk6a3dr", SMALL))
story.append(Paragraph("Date: December 2026  |  Word count target: 15,000–20,000", SMALL))
story.append(PageBreak())

# ---------- table of contents ----------
story.append(h1("Table of Contents"))
toc = TableOfContents()
toc.levelStyles = [
    ParagraphStyle("TOC1", fontName="Helvetica-Bold", fontSize=10, leading=16, textColor=colors.HexColor("#1a3a5c")),
    ParagraphStyle("TOC2", fontName="Helvetica", fontSize=9.5, leading=14, leftIndent=18, textColor=colors.HexColor("#333333")),
]
story.append(toc)
story.append(PageBreak())
