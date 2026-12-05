# -*- coding: utf-8 -*-
"""Builds the Bountix licensing/AI report, CSV matrix and one-page playbook."""
import csv, os
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, Image, PageTemplate, Paragraph,
                               Spacer, Table, TableStyle, KeepTogether, PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PDF = os.path.join(OUT, "bountix_cmx4cupw10203kc2p26fi0g1m.pdf")
CSV_PATH = os.path.join(OUT, "bountix_cmx4cupw10203kc2p26fi0g1m_classification.csv")
PLAY = os.path.join(OUT, "bountix_cmx4cupw10203kc2p26fi0g1m_playbook.pdf")

NAVY = colors.HexColor("#14263B")
INK = colors.HexColor("#1D2733")
GREY = colors.HexColor("#5B6773")
LIGHT = colors.HexColor("#EEF2F6")
RULE = colors.HexColor("#C3CCD5")
AMBER = colors.HexColor("#8A4B08")
PALE_AMBER = colors.HexColor("#FBF1E3")

try:
    pdfmetrics.registerFont(TTFont("Inter", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("Inter-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("Inter-It", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"))
    pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-It")
    BODY = "Inter"
except Exception:
    BODY = "Helvetica"

ss = getSampleStyleSheet()
def st(name, **kw):
    base = dict(fontName=BODY, fontSize=9.1, leading=12.0, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
 "title": st("title", fontName=BODY + "-Bold", fontSize=19.5, leading=22.5, alignment=TA_LEFT, spaceAfter=2),
 "kicker": st("kicker", fontSize=7.6, leading=9, textColor=AMBER, fontName=BODY + "-Bold", alignment=TA_LEFT, spaceAfter=4),
 "sub": st("sub", fontSize=10.6, leading=13.6, textColor=colors.HexColor("#33414F"), alignment=TA_LEFT, spaceAfter=6),
 "meta": st("meta", fontSize=7.9, leading=10.4, alignment=TA_LEFT, textColor=colors.HexColor("#3C4854")),
 "h1": st("h1", fontName=BODY + "-Bold", fontSize=13.2, leading=16, textColor=NAVY, alignment=TA_LEFT, spaceBefore=11, spaceAfter=4),
 "h2": st("h2", fontName=BODY + "-Bold", fontSize=10.2, leading=13, textColor=NAVY, alignment=TA_LEFT, spaceBefore=8, spaceAfter=3),
 "b": st("b", leftIndent=10, bulletIndent=2, spaceAfter=3.2),
 "small": st("small", fontSize=7.6, leading=9.8, textColor=GREY, alignment=TA_LEFT, spaceAfter=3),
 "cell": st("cell", fontSize=7.15, leading=8.7, alignment=TA_LEFT, spaceAfter=0),
 "cellb": st("cellb", fontName=BODY + "-Bold", fontSize=7.15, leading=8.7, alignment=TA_LEFT, spaceAfter=0),
 "cellh": st("cellh", fontName=BODY + "-Bold", fontSize=7.15, leading=8.7, textColor=colors.white, alignment=TA_LEFT, spaceAfter=0),
 "callout": st("callout", fontSize=8.6, leading=11.2, alignment=TA_LEFT, textColor=colors.HexColor("#3A2A12"), spaceAfter=0),
}

def P(t, s="b"):
    return Paragraph(t, S[s])

def table(header, rows, widths, fs=7.15, head_bg=NAVY, zebra=True, repeat=1):
    data = [[Paragraph(h, S["cellh"]) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), S["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=repeat, hAlign="LEFT")
    cmds = [("BACKGROUND", (0, 0), (-1, 0), head_bg),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("GRID", (0, 0), (-1, -1), 0.35, RULE),
            ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
            ("TOPPADDING", (0, 0), (-1, -1), 2.4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6)]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F6F8FA")))
    t.setStyle(TableStyle(cmds))
    return t

def callout(title, body, kind="amber"):
    bg, bar = (PALE_AMBER, AMBER) if kind == "amber" else (LIGHT, NAVY)
    t = Table([[Paragraph(f"<b>{title}</b><br/>{body}", S["callout"])]], colWidths=[7.05 * inch])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg),
                          ("LINEBEFORE", (0, 0), (0, -1), 2.4, bar),
                          ("LEFTPADDING", (0, 0), (-1, -1), 7),
                          ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                          ("TOPPADDING", (0, 0), (-1, -1), 5),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t

class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        BaseDocTemplate.__init__(self, fn, pagesize=letter,
            leftMargin=0.72 * inch, rightMargin=0.72 * inch,
            topMargin=0.78 * inch, bottomMargin=0.7 * inch, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="n")
        self.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=self.deco)])

    def deco(self, c, d):
        c.saveState()
        c.setStrokeColor(RULE); c.setLineWidth(0.5)
        c.line(0.72 * inch, letter[1] - 0.62 * inch, letter[0] - 0.72 * inch, letter[1] - 0.62 * inch)
        c.setFont(BODY, 7); c.setFillColor(GREY)
        c.drawString(0.72 * inch, letter[1] - 0.56 * inch, "Bountix research  |  Generative AI and open-source licensing")
        c.drawRightString(letter[0] - 0.72 * inch, letter[1] - 0.56 * inch, "Mid-market technology firms, worldwide")
        c.line(0.72 * inch, 0.58 * inch, letter[0] - 0.72 * inch, 0.58 * inch)
        c.drawString(0.72 * inch, 0.44 * inch, "Prepared for review. Public sources only; no client data.")
        c.drawRightString(letter[0] - 0.72 * inch, 0.44 * inch, f"Page {c.getPageNumber()}")
        c.restoreState()

def make(path, blocks, title):
    doc = Doc(path, title=title)
    doc.build(blocks)

if __name__ == "__main__":
    import content
    make(PDF, content.BLOCKS, "Generative AI and open-source licensing compliance risk")