# -*- coding: utf-8 -*-
"""Build the circular-economy footwear report PDF with reportlab platypus."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                               PageBreak, KeepTogether)

import sec_a, sec_b

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4jbh9r022wkc2ptuhz3o6k.pdf"

ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.2,
                     leading=12.4, spaceAfter=5, alignment=4)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15,
                   leading=18, spaceBefore=10, spaceAfter=6, textColor=colors.HexColor("#12355b"))
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                   leading=14, spaceBefore=8, spaceAfter=4, textColor=colors.HexColor("#1b5e7a"))
H3 = ParagraphStyle("h3", parent=ss["Heading3"], fontName="Helvetica-BoldOblique", fontSize=9.8,
                   leading=12, spaceBefore=6, spaceAfter=3)
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.0, leading=8.6)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")


def P(t, s=BODY):
    return Paragraph(t, s)


def make_table(spec):
    header = [Paragraph(h, CELLB) for h in spec["header"]]
    rows = [header]
    for r in spec["rows"]:
        rows.append([Paragraph(str(c), CELL) for c in r])
    t = Table(rows, colWidths=[w * cm for w in spec["widths"]], repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa7b1")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6ee")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7f9")]),
    ]))
    return t


def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(1.8 * cm, 1.2 * cm, "Circular Economy Business Models in Global Footwear - research report")
    canv.drawRightString(19.2 * cm, 1.2 * cm, "Page %d" % doc.page)
    canv.restoreState()


def build(blocks, path=OUT):
    story = []
    for kind, payload in blocks:
        if kind == "h1":
            story.append(P(payload, H1))
        elif kind == "h2":
            story.append(P(payload, H2))
        elif kind == "h3":
            story.append(P(payload, H3))
        elif kind == "p":
            story.append(P(payload))
        elif kind == "bullet":
            story.append(Paragraph(payload, ParagraphStyle("b", parent=BODY, leftIndent=10, bulletIndent=2)))
        elif kind == "table":
            story.append(Spacer(1, 3))
            story.append(make_table(payload))
            story.append(Spacer(1, 6))
        elif kind == "pagebreak":
            story.append(PageBreak())
        else:
            raise ValueError(kind)
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                           topMargin=1.6 * cm, bottomMargin=1.8 * cm,
                           title="Circular Economy Business Models in the Global Footwear Industry",
                           author="Research report")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    blocks = sec_a.BLOCKS + sec_b.BLOCKS
    try:
        import sec_c
        blocks = blocks + sec_c.BLOCKS
    except ImportError:
        pass
    build(blocks)
    print("built", OUT, os.path.getsize(OUT))
