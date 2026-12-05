import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate)

import content_a as A
import content_b as B
import content_c as C

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lf05d0239kc2pf44oez4p.pdf"
NAVY = colors.HexColor("#1b2a41")
ACCENT = colors.HexColor("#2f5d8a")
LIGHT = colors.HexColor("#eef2f7")
GREY = colors.HexColor("#5b6570")

body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.6, leading=13.4,
                     alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#111111"))
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16.5, leading=20,
                   textColor=NAVY, spaceBefore=4, spaceAfter=10)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.6, leading=15,
                   textColor=ACCENT, spaceBefore=11, spaceAfter=5)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=12, bulletIndent=4, spaceAfter=3)
caption = ParagraphStyle("caption", fontName="Helvetica-Bold", fontSize=8.4, leading=11,
                        textColor=NAVY, spaceBefore=8, spaceAfter=4)
src = ParagraphStyle("src", fontName="Helvetica", fontSize=8.1, leading=10.6,
                    alignment=TA_LEFT, leftIndent=14, firstLineIndent=-14, spaceAfter=5.5,
                    textColor=colors.HexColor("#1a1a1a"))
title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=25, leading=29,
                      textColor=NAVY, alignment=TA_LEFT, spaceAfter=10)
subtitle = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=12.2, leading=16,
                         textColor=GREY, alignment=TA_LEFT, spaceAfter=16)
meta_label = ParagraphStyle("ml", fontName="Helvetica-Bold", fontSize=8.6, leading=11.5, textColor=NAVY)
meta_val = ParagraphStyle("mv", fontName="Helvetica", fontSize=8.6, leading=11.5)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.2, leading=9.0, alignment=TA_LEFT)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)


def P(t, s=body):
    return Paragraph(t, s)


def tbl(spec):
    data = [[Paragraph(c, cellh) for c in spec["header"]]]
    for r in spec["rows"]:
        data.append([Paragraph(str(c), cell) for c in r])
    avail = A4[0] - 3.8 * cm
    w = spec["widths"]
    f = avail / float(sum(w))
    widths = [x * f * cm for x in w]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b9c2cc")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]
    # bold the total row if present
    if spec["rows"] and "total" in str(spec["rows"][-1][0]).lower():
        style.append(("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#dbe4ee")))
        style.append(("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"))
    t.setStyle(TableStyle(style))
    return [P(spec["caption"], caption), t, Spacer(1, 8)]


def flow(blocks):
    out = []
    for kind, val in blocks:
        if kind == "h1":
            out.append(PageBreak())
            out.append(P(val, h1))
        elif kind == "h2":
            out.append(P(val, h2))
        elif kind == "p":
            out.append(P(val, body))
        elif kind == "table":
            out.extend(tbl(val))
        elif kind == "src":
            out.append(P(val, src))
    return out


def cover():
    els = [Spacer(1, 2.2 * cm)]
    els.append(P("Research report", ParagraphStyle("kick", parent=subtitle, fontSize=9.5,
                                                   textColor=ACCENT, spaceAfter=10)))
    els.append(P(A.TITLE, title))
    els.append(P(A.SUBTITLE, subtitle))
    meta = [[P(k, meta_label), P(v, meta_val)] for k, v in A.META]
    t = Table(meta, colWidths=[3.4 * cm, 13.0 * cm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#c9d2dc")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    els.append(t)
    els.append(Spacer(1, 1.2 * cm))
    els.append(P("Scope: fully distributed start-ups with roughly 10 to 200 employees, segmented by company "
                 "size and geographic dispersion. Evidence: 21 named public sources, 2015-2026. "
                 "Two original frameworks: an eight-barrier taxonomy and a weighted decision matrix.",
                 ParagraphStyle("scope", parent=body, fontSize=9.2, leading=13, textColor=GREY)))
    els.append(Spacer(1, 1.6 * cm))
    els.append(P("This document contains original synthesis and author-assigned weights. It is not a systematic "
                 "review and does not establish causality for any specific company. Figures are attributed to "
                 "named sources; estimates and assumptions are labelled as such.",
                 ParagraphStyle("disc", parent=body, fontSize=8.2, leading=11.5, textColor=GREY)))
    return els


def footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#c9d2dc"))
    canv.setLineWidth(0.4)
    canv.line(1.9 * cm, 1.55 * cm, A4[0] - 1.9 * cm, 1.55 * cm)
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(1.9 * cm, 1.15 * cm, "Async adoption and productivity outcomes | Bountix report cmx4lf05d0239kc2pf44oez4p")
    canv.drawRightString(A4[0] - 1.9 * cm, 1.15 * cm, "Page %d" % canv.getPageNumber())
    canv.restoreState()


def header(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(1.9 * cm, A4[1] - 1.35 * cm, "Adoption barriers and productivity outcomes of asynchronous communication tools")
    canv.drawRightString(A4[0] - 1.9 * cm, A4[1] - 1.35 * cm, "Research report")
    canv.setStrokeColor(colors.HexColor("#dde3ea"))
    canv.line(1.9 * cm, A4[1] - 1.5 * cm, A4[0] - 1.9 * cm, A4[1] - 1.5 * cm)
    canv.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4,
                     leftMargin=1.9 * cm, rightMargin=1.9 * cm,
                     topMargin=2.0 * cm, bottomMargin=2.0 * cm,
                     title="Adoption Barriers and Productivity Outcomes of Asynchronous Communication Tools among Fully Distributed Start-ups",
                     author="Research report", subject="Bountix research report")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame], onPage=lambda c, d: None),
    PageTemplate(id="body", frames=[frame], onPage=header),
])

story = cover()
story.append(NextPageTemplate("body"))
story.append(PageBreak())
story.extend(flow(A.EXEC))
story.extend(flow(A.METHOD))
story.extend(flow(A.INTRO))
story.extend(flow(B.LIT))
story.extend(flow(B.TAXONOMY))
story.extend(flow(B.PRODUCTIVITY))
story.extend(flow(C.DECISION))
story.extend(flow(C.LIMITATIONS))
story.extend(flow(C.CONCLUSION))
story.append(PageBreak())
story.extend(flow(C.DELIVERABLES))
story.extend(flow(C.SOURCES))

doc.build(story)
print("built", OUT, os.path.getsize(OUT))
