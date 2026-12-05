# -*- coding: utf-8 -*-
"""Build the Bountix policy brief PDF (sections 1-11) with reportlab."""
import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate, KeepTogether)

from content_cmx4f0b5b020ykc2po5stf8cd_a import BLOCKS_1
from content_cmx4f0b5b020ykc2po5stf8cd_b import BLOCKS_2

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4f0b5b020ykc2po5stf8cd.pdf"
PAGE_W, PAGE_H = A4
M = 0.62 * inch
NAVY = colors.HexColor("#12324f")
GREY = colors.HexColor("#5b6770")
LIGHT = colors.HexColor("#eef2f5")

ss = getSampleStyleSheet()
title_st = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21,
                         leading=25, textColor=NAVY, alignment=TA_CENTER, spaceAfter=6)
sub_st = ParagraphStyle("sub", parent=ss["Normal"], fontName="Helvetica", fontSize=11.5,
                       leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#33414c"),
                       spaceAfter=4)
meta_st = ParagraphStyle("meta", parent=ss["Normal"], fontName="Helvetica", fontSize=8.5,
                        leading=11, alignment=TA_CENTER, textColor=GREY, spaceAfter=10)
note_st = ParagraphStyle("note", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=8.2,
                        leading=11, textColor=colors.HexColor("#3d4a54"),
                        backColor=LIGHT, borderPadding=6, spaceBefore=4, spaceAfter=12)
h1_st = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15.5,
                      leading=19, textColor=NAVY, spaceBefore=4, spaceAfter=8)
h2_st = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.8,
                      leading=15, textColor=colors.HexColor("#1d4d70"), spaceBefore=10, spaceAfter=5)
body_st = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.3,
                        leading=12.6, alignment=TA_JUSTIFY, spaceAfter=6)
bullet_st = ParagraphStyle("bullet", parent=body_st, leftIndent=12, bulletIndent=3, spaceAfter=4)
cell_st = ParagraphStyle("cell", parent=ss["Normal"], fontName="Helvetica", fontSize=7.1, leading=8.7)
cellh_st = ParagraphStyle("cellh", parent=cell_st, fontName="Helvetica-Bold", textColor=colors.white)
caption_st = ParagraphStyle("cap", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=8.2,
                           leading=10.5, textColor=GREY, spaceBefore=2, spaceAfter=10)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(M, PAGE_H - 0.45 * inch,
                     "Algorithmic price-setting in digital advertising - policy brief")
    canvas.drawRightString(PAGE_W - M, PAGE_H - 0.45 * inch, "Prepared December 2026")
    canvas.setStrokeColor(colors.HexColor("#c9d2d9"))
    canvas.setLineWidth(0.5)
    canvas.line(M, PAGE_H - 0.52 * inch, PAGE_W - M, PAGE_H - 0.52 * inch)
    canvas.line(M, 0.55 * inch, PAGE_W - M, 0.55 * inch)
    canvas.drawCentredString(PAGE_W / 2.0, 0.38 * inch, "Page %d" % doc.page)
    canvas.restoreState()


def header_footer_land(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(M, PAGE_H - 0.45 * inch,
                     "Algorithmic price-setting in digital advertising - policy brief (matrix)")
    canvas.drawRightString(PAGE_W - M, PAGE_H - 0.45 * inch, "Page %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#c9d2d9"))
    canvas.setLineWidth(0.5)
    canvas.line(M, PAGE_H - 0.52 * inch, PAGE_W - M, PAGE_H - 0.52 * inch)
    canvas.restoreState()


def P(text, style=body_st):
    return Paragraph(text, style)


def make_table(data, widths_in, font=7.1):
    rows = []
    for i, row in enumerate(data):
        rows.append([Paragraph(str(c), cellh_st if i == 0 else cell_st) for c in row])
    t = Table(rows, colWidths=[w * inch for w in widths_in], repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#aeb9c2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f6f8fa")]),
    ]))
    return t


def build():
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=0.75 * inch, bottomMargin=0.72 * inch,
                          title="Algorithmic price-setting in digital advertising - policy brief",
                          author="Bountix research brief", subject="Regulatory policy brief")
    frame_p = Frame(M, 0.72 * inch, PAGE_W - 2 * M, PAGE_H - 0.75 * inch - 0.72 * inch, id="p")
    pw, ph = landscape(A4)
    frame_l = Frame(M, 0.72 * inch, pw - 2 * M, ph - 0.75 * inch - 0.72 * inch, id="l")
    doc.addPageTemplates([
        PageTemplate(id="portrait", frames=[frame_p], pagesize=A4, onPage=header_footer),
        PageTemplate(id="landscape", frames=[frame_l], pagesize=landscape(A4), onPage=header_footer_land),
    ])

    story = []
    first_h1 = True
    for block in BLOCKS_1 + BLOCKS_2:
        kind = block[0]
        payload = block[1] if len(block) > 2 else block[1]
        widths = block[2] if len(block) > 2 else None
        if kind == "title":
            story.append(P(payload, title_st))
        elif kind == "subtitle":
            story.append(P(payload, sub_st))
        elif kind == "meta":
            story.append(P(payload, meta_st))
        elif kind == "note":
            story.append(P(payload, note_st))
        elif kind == "h1":
            if not first_h1:
                story.append(PageBreak())
            first_h1 = False
            story.append(P(payload, h1_st))
        elif kind == "h2":
            story.append(P(payload, h2_st))
        elif kind == "p":
            story.append(P(payload))
        elif kind == "b":
            story.append(Paragraph(payload, bullet_st, bulletText="-"))
        elif kind == "landscape":
            story.append(NextPageTemplate("landscape"))
            story.append(PageBreak())
        elif kind == "portrait":
            story.append(NextPageTemplate("portrait"))
        elif kind == "table":
            data = payload
            story.append(make_table(data, widths))
            story.append(Spacer(1, 8))
        else:
            raise ValueError("unknown block %r" % (kind,))

    doc.build(story)
    print("built", OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    build()
