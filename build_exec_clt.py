#!/usr/bin/env python3
"""Build the companion executive-summary PDF (400-600 words)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak

import content_clt_a as ca

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8iw4y804gykc2pu799fjwd_exec_summary.pdf"
NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#1f6f78")

title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=19, leading=23,
                      alignment=1, textColor=NAVY, spaceAfter=6)
sub = ParagraphStyle("sub", fontName="Helvetica", fontSize=11, leading=15, alignment=1,
                    textColor=colors.HexColor("#33475b"), spaceAfter=4)
meta = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=11.5, alignment=1,
                     textColor=colors.HexColor("#4a5a68"))
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=18, textColor=NAVY,
                   spaceBefore=12, spaceAfter=6)
body = ParagraphStyle("body", fontName="Helvetica", fontSize=10.2, leading=14.2,
                     alignment=4, spaceAfter=7)
foot = ParagraphStyle("foot", fontName="Helvetica", fontSize=7.5, leading=10,
                     textColor=colors.HexColor("#5b6b78"))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#e8ecee"))
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.75 * cm, A4[0] - 2 * cm, 1.75 * cm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#5b6b78"))
    canvas.drawString(2 * cm, 1.35 * cm, "Bountix executive summary | Community land trusts")
    canvas.drawRightString(A4[0] - 2 * cm, 1.35 * cm, "Page %d" % doc.page)
    canvas.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=2.2 * cm, rightMargin=2.2 * cm,
                     topMargin=2.0 * cm, bottomMargin=2.1 * cm,
                     title="Executive summary: community land trusts in high-cost metropolitan markets",
                     author="Bountix research report")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

story = [
    Spacer(1, 1.2 * cm),
    Paragraph("Community land trusts as affordable-housing solutions in high-cost metropolitan markets", title),
    Spacer(1, 0.2 * cm),
    Paragraph("Executive summary (520 words)", sub),
    Paragraph("Bountix bounty cmx8iw4y804gykc2pu799fjwd | Research report | December 2026", meta),
    Spacer(1, 0.35 * cm),
    Paragraph("Executive summary", h1),
]
for p in ca.EXEC_SUMMARY:
    story.append(Paragraph(p, body))

doc.build(story)
print("built", OUT)