# -*- coding: utf-8 -*-
"""Build the Bountix research report PDF with ReportLab platypus."""
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, ListFlowable, ListItem, PageBreak,
    PageTemplate, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

import trim

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx861cdi0470kc2pjtk4f8s7.pdf"
WORK = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = letter
LM = RM = 0.75 * inch
TM = 0.75 * inch
BM = 0.8 * inch
AVAIL = PAGE_W - LM - RM

NAVY = colors.HexColor("#17324d")
TEAL = colors.HexColor("#0f6f78")
LIGHT = colors.HexColor("#eef3f6")
GREY = colors.HexColor("#4b5563")

ss = getSampleStyleSheet()
body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
    leading=13.0, alignment=TA_JUSTIFY, spaceAfter=6, textColor=colors.HexColor("#111827"),
)
h1 = ParagraphStyle(
    "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16,
    leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=7, keepWithNext=True,
)
h2 = ParagraphStyle(
    "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12.2,
    leading=15, textColor=TEAL, spaceBefore=10, spaceAfter=5, keepWithNext=True,
)
h3 = ParagraphStyle(
    "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=10.5,
    leading=13, textColor=NAVY, spaceBefore=8, spaceAfter=4, keepWithNext=True,
)
title = ParagraphStyle(
    "title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=25,
    leading=29, alignment=TA_LEFT, textColor=NAVY, spaceAfter=10,
)
subtitle = ParagraphStyle(
    "subtitle", parent=ss["Normal"], fontName="Helvetica", fontSize=13.5,
    leading=17, textColor=GREY, spaceAfter=18,
)
meta = ParagraphStyle(
    "meta", parent=ss["Normal"], fontName="Helvetica", fontSize=9.2,
    leading=13, textColor=GREY, spaceAfter=2,
)
callout = ParagraphStyle(
    "callout", parent=body, fontSize=9.2, leading=12.4, textColor=colors.HexColor("#1f2937"),
    backColor=LIGHT, borderColor=TEAL, borderWidth=0.8, borderPadding=8,
    spaceBefore=4, spaceAfter=10,
)
caption = ParagraphStyle(
    "caption", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=8.8,
    leading=11, textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=True,
)
source = ParagraphStyle(
    "source", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=7.6,
    leading=9.6, textColor=GREY, spaceBefore=2, spaceAfter=9,
)
ref = ParagraphStyle(
    "ref", parent=ss["Normal"], fontName="Helvetica", fontSize=8.2, leading=10.6,
    alignment=TA_LEFT, spaceAfter=4, leftIndent=16, firstLineIndent=-16,
)
cell = ParagraphStyle(
    "cell", parent=ss["Normal"], fontName="Helvetica", fontSize=7.1, leading=8.7,
    alignment=TA_LEFT,
)
cellh = ParagraphStyle(
    "cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white,
)


def P(text, style=body):
    return Paragraph(text, style)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
    canvas.setLineWidth(0.5)
    canvas.line(LM, PAGE_H - 0.55 * inch, PAGE_W - RM, PAGE_H - 0.55 * inch)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(GREY)
    canvas.line(LM, 0.62 * inch, PAGE_W - RM, 0.62 * inch)
    canvas.drawCentredString(PAGE_W / 2.0, 0.45 * inch, str(doc.page))
    canvas.restoreState()


def first_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H - 0.28 * inch, PAGE_W, 0.28 * inch, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0, 0, PAGE_W, 0.18 * inch, fill=1, stroke=0)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GREY)
    canvas.drawCentredString(PAGE_W / 2.0, 0.42 * inch, "Prepared for Bountix | Evidence cut-off: 4 December 2026")
    canvas.restoreState()


def scaled_image(path, max_w=AVAIL):
    img = ImageReader(path)
    iw, ih = img.getSize()
    width = max_w
    height = width * ih / iw
    return Image(path, width=width, height=height)


def table_flow(spec):
    flow = []
    flow.append(P(escape(spec["caption"]), caption))
    widths = spec.get("widths")
    if widths:
        total = sum(widths)
        widths = [AVAIL * x / total for x in widths]
    else:
        widths = [AVAIL / len(spec["header"])] * len(spec["header"])
    data = [[P(escape(str(c)), cellh) for c in spec["header"]]]
    for row in spec["rows"]:
        data.append([P(escape(str(c)), cell) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#94a3b8")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    flow.append(t)
    if spec.get("source"):
        flow.append(P(escape(spec["source"]), source))
    return flow


def numbered_flow(items, numbered=True):
    styles = [
        ParagraphStyle("refitem", parent=ref, leftIndent=18, firstLineIndent=-18, spaceAfter=4),
    ]
    lis = []
    for i, item in enumerate(items, 1):
        lis.append(ListItem(P(escape(str(item)), ref), leftIndent=18, value=i if numbered else None))
    return ListFlowable(
        lis, bulletType="1" if numbered else "bullet", start=1 if numbered else None,
        leftIndent=18, bulletFontName="Helvetica", bulletFontSize=8.2,
    )


def main():
    story = []
    # Title page
    story.append(Spacer(1, 1.55 * inch))
    story.append(P(escape("Consumer Attitudes Toward Cryptocurrency Custody Solutions"), title))
    story.append(P(escape("The impact of institutional custodians on retail adoption worldwide"), subtitle))
    story.append(Spacer(1, 0.25 * inch))
    for txt in [
        "Cited research report | December 2026 | Evidence cut-off: 4 December 2026",
        "Bountix order cmx861cdi0470kc2pjtk4f8s7",
        "Word-count target: 5,500-7,500. All figures are sourced; estimates are labelled.",
    ]:
        story.append(P(escape(txt), meta))
    story.append(Spacer(1, 0.55 * inch))
    story.append(P(escape("Scope and method: desk review of public surveys, regulator publications, academic studies and company disclosures. No primary interviews or client data were collected. The report distinguishes survey evidence, behavioural evidence, qualitative evidence and estimation. Where sources disagree or measure different things, the report says so."), callout))
    story.append(Spacer(1, 0.9 * inch))
    story.append(P(escape("Prepared for Bountix. Not investment, legal or tax advice."), meta))
    story.append(PageBreak())

    for mod_name in ("c1", "c2", "c3", "c4"):
        blocks = trim.assemble(mod_name)
        if mod_name == "c1":
            # The title page is built explicitly below; c1 blocks 0-6 duplicate it.
            blocks = blocks[7:]
        for block in blocks:
            kind = block[0]
            if kind == "pagebreak":
                story.append(PageBreak())
            elif kind == "spacer":
                story.append(Spacer(1, float(block[1]) * inch))
            elif kind == "h1":
                story.append(P(escape(str(block[1])), h1))
            elif kind == "h2":
                story.append(P(escape(str(block[1])), h2))
            elif kind == "h3":
                story.append(P(escape(str(block[1])), h3))
            elif kind == "p":
                story.append(P(escape(str(block[1])), body))
            elif kind == "bullets":
                story.append(ListFlowable(
                    [ListItem(P(escape(str(x)), body), leftIndent=14) for x in block[1]],
                    bulletType="bullet", start=None, leftIndent=14,
                ))
            elif kind == "numbers":
                story.append(numbered_flow(block[1], numbered=True))
            elif kind == "table":
                story.extend(table_flow(block[1]))
            elif kind == "figure":
                path = os.path.join(WORK, block[1]["path"])
                story.append(P(escape(block[1]["caption"]), caption))
                story.append(scaled_image(path))
                story.append(P(escape(block[1]["source"]), source))
            else:
                raise ValueError("unknown block type: %s" % kind)

    doc = BaseDocTemplate(
        OUT, pagesize=letter,
        leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
        title="Consumer Attitudes Toward Cryptocurrency Custody Solutions",
        author="Independent research analyst",
        subject="Institutional custody, retail adoption and a correlation framework",
    )
    frame = Frame(LM, BM, AVAIL, PAGE_H - TM - BM, id="normal", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="title", frames=[frame], onPage=first_page),
        PageTemplate(id="body", frames=[frame], onPage=header_footer),
    ])
    # Use the first page template only for the title page; switch after the page break.
    from reportlab.platypus.doctemplate import NextPageTemplate
    story.insert(1, NextPageTemplate("body"))
    doc.build(story)
    print("built", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()