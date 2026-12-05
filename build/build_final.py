# -*- coding: utf-8 -*-
"""Build the Bountix behavioural-drivers report from content1-content4."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                               Spacer, Table, TableStyle, PageBreak, NextPageTemplate)

import content1 as C1
import content2 as C2
import content3 as C3
import content4 as C4

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4nk83x0248kc2pkdycmwgv.pdf"

NAVY = colors.HexColor("#123b52")
ACCENT = colors.HexColor("#1d6f4f")
LIGHT = colors.HexColor("#eaf1f0")
GREY = colors.HexColor("#4a4a4a")

body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.0,
                     alignment=TA_JUSTIFY, spaceAfter=6, textColor=colors.HexColor("#111111"))
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16, leading=20,
                   textColor=NAVY, spaceBefore=2, spaceAfter=10)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.4, leading=14.5,
                   textColor=ACCENT, spaceBefore=11, spaceAfter=5)
caption = ParagraphStyle("caption", fontName="Helvetica-Bold", fontSize=8.3, leading=11,
                        textColor=NAVY, spaceBefore=8, spaceAfter=4)
src = ParagraphStyle("src", fontName="Helvetica", fontSize=8.0, leading=10.4,
                    alignment=TA_LEFT, leftIndent=13, firstLineIndent=-13, spaceAfter=4.5)
title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=23, leading=28,
                      textColor=NAVY, alignment=TA_CENTER, spaceAfter=8)
subtitle = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=12, leading=16,
                         textColor=GREY, alignment=TA_CENTER, spaceAfter=14)
meta_label = ParagraphStyle("ml", fontName="Helvetica-Bold", fontSize=8.4, leading=11,
                           textColor=NAVY)
meta_val = ParagraphStyle("mv", fontName="Helvetica", fontSize=8.4, leading=11)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.0, leading=8.9, alignment=TA_LEFT)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)


def P(t, s=body):
    return Paragraph(t, s)


def tbl(spec):
    data = [[Paragraph(str(c), cellh) for c in spec["headers"]]]
    for r in spec["rows"]:
        data.append([Paragraph(str(c), cell) for c in r])
    avail = A4[0] - 3.6 * cm
    widths = [x * avail / float(sum(spec["widths"])) for x in spec["widths"]]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9fb3b8")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]))
    cap = spec.get("title", "")
    if spec.get("caption"):
        cap = (cap + " " + spec["caption"]).strip()
    return [P(cap, caption), t, Spacer(1, 8)]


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
            if str(val.get("title", "")).startswith("Table 8"):
                continue
            out.extend(tbl(val))
        elif kind == "src":
            out.append(P(val, src))
    return out


def cover():
    els = [Spacer(1, 1.6 * cm)]
    els.append(P("Research report", ParagraphStyle("kick", parent=subtitle, fontSize=9.5,
                                                  textColor=ACCENT, spaceAfter=12)))
    els.append(P(C1.TITLE, title))
    els.append(P(C1.SUBTITLE, subtitle))
    meta = [[P(k, meta_label), P(v, meta_val)] for k, v in [
        ("Client", C1.CLIENT),
        ("Date", C1.DATE),
        ("Status", C1.STATUS),
        ("Scope", "High-income consumer markets: United States, United Kingdom, Germany, France/EU, Japan, Canada and Australia"),
        ("Method", "Structured review of peer-reviewed studies, official statistics and industry surveys; original synthesis in Table 7"),
        ("Evidence", "21 named public sources, 2023-2026"),
    ]]
    t = Table(meta, colWidths=[3.3 * cm, 13.9 * cm], hAlign="CENTER")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#c9d2dc")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    els.append(t)
    els.append(Spacer(1, 1.2 * cm))
    els.append(P("This report was prepared for the Bountix research pipeline. It contains original synthesis "
                 "and author-assigned ratings; the ratings are hypotheses for testing, not measurements. "
                 "Figures are attributed to named sources with years. Estimates and assumptions are labelled. "
                 "The report does not establish causality for any specific company.", 
                 ParagraphStyle("disc", parent=body, fontSize=8.4, leading=11.8, textColor=GREY)))
    return els


def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawCentredString(A4[0] / 2, 1.08 * cm, "Page %d" % canv.getPageNumber())
    canv.restoreState()


def header(canv, doc):
    canv.saveState()
    canv.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4,
                     leftMargin=1.7 * cm, rightMargin=1.7 * cm,
                     topMargin=1.9 * cm, bottomMargin=1.9 * cm,
                     title="Behavioural Drivers Behind Consumer Willingness to Pay Premiums for Certified Regenerative Agriculture Products in High-Income Markets",
                     author="Prepared by the research team",
                     subject="Consumer willingness to pay for certified regenerative agriculture")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame], onPage=lambda c, d: None),
    PageTemplate(id="body", frames=[frame], onPage=header),
])

story = cover()
story.append(NextPageTemplate("body"))
story.append(PageBreak())
story.extend(flow(C1.BLOCKS[1:]))
story.extend(flow(C2.BLOCKS))
story.extend(flow(C3.BLOCKS))
story.extend(flow(C4.BLOCKS))

doc.build(story)
print("built", OUT, os.path.getsize(OUT))