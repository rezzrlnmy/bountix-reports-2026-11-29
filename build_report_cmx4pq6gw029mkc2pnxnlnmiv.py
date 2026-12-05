# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether)

import content_cmx4pq6gw029mkc2pnxnlnmiv as C

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4pq6gw029mkc2pnxnlnmiv.pdf"

PAGE_W, PAGE_H = A4
LM = RM = 19 * mm
TM = 22 * mm
BM = 20 * mm

styles = getSampleStyleSheet()
body = ParagraphStyle("body", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.4,
                     leading=13.2, alignment=TA_JUSTIFY, spaceAfter=5.5)
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16,
                   leading=19, spaceBefore=6, spaceAfter=8, textColor=colors.HexColor("#14304f"))
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.6,
                   leading=14.5, spaceBefore=8, spaceAfter=4, textColor=colors.HexColor("#1f4e79"))
title = ParagraphStyle("title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=24,
                      leading=28, alignment=TA_CENTER, spaceAfter=8, textColor=colors.HexColor("#14304f"))
subtitle = ParagraphStyle("subtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=13,
                         leading=17, alignment=TA_CENTER, spaceAfter=14, textColor=colors.HexColor("#333333"))
meta = ParagraphStyle("meta", parent=styles["Normal"], fontName="Helvetica", fontSize=9,
                     leading=13, alignment=TA_CENTER, textColor=colors.HexColor("#444444"))
caption = ParagraphStyle("caption", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.2,
                        leading=10.5, spaceBefore=5, spaceAfter=3, textColor=colors.HexColor("#14304f"))
cell = ParagraphStyle("cell", parent=styles["Normal"], fontName="Helvetica", fontSize=6.9,
                     leading=8.4, alignment=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
src = ParagraphStyle("src", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2,
                    leading=10.6, alignment=TA_JUSTIFY, spaceAfter=3.5)


def P(t, s=body):
    return Paragraph(t, s)


def table(spec):
    header = [P(str(x), cellb) for x in spec["header"]]
    rows = [header]
    for r in spec["rows"]:
        rows.append([P(str(x), cell) for x in r])
    t = Table(rows, colWidths=[float(w) * 28.3465 for w in spec["widths"]], repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#8a9aa8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7fa")]),
    ]))
    return [P(spec["caption"], caption), t, Spacer(1, 5)]


def on_page(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(LM, 13 * mm, "Bountix order %s | Bounty %s" % (C.ORDER_ID, C.BOUNTY_ID))
    canv.drawRightString(PAGE_W - RM, 13 * mm, "Page %d" % doc.page)
    canv.setStrokeColor(colors.HexColor("#b9c4cf"))
    canv.setLineWidth(0.4)
    canv.line(LM, 16.5 * mm, PAGE_W - RM, 16.5 * mm)
    canv.restoreState()


def on_first(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#14304f"))
    canv.rect(0, PAGE_H - 12 * mm, PAGE_W, 12 * mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 8)
    canv.drawCentredString(PAGE_W / 2, PAGE_H - 8 * mm, "RESEARCH REPORT  |  Bountix order %s" % C.ORDER_ID)
    canv.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title="Regulatory and market readiness assessment for community-owned renewable energy cooperatives",
                      author="Independent research report", subject="Bountix bounty %s" % C.BOUNTY_ID)
frame = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="normal")
doc.addPageTemplates([PageTemplate(id="first", frames=[frame], onPage=on_first),
                     PageTemplate(id="later", frames=[frame], onPage=on_page)])

story = []
story.append(Spacer(1, 55 * mm))
story.append(P(C.REPORT_TITLE, title))
story.append(Spacer(1, 4 * mm))
story.append(P(C.subtitle if hasattr(C, "subtitle") else "Community-owned renewable energy cooperatives in Northern Europe and Oceania, 2019-2026", subtitle))
story.append(Spacer(1, 18 * mm))
story.append(P("Prepared for Bountix order <b>%s</b> and bounty <b>%s</b>" % (C.ORDER_ID, C.BOUNTY_ID), meta))
story.append(Spacer(1, 3 * mm))
story.append(P("Research report | 5,000-7,000 words | 4 December 2026", meta))
story.append(Spacer(1, 22 * mm))
story.append(P("This document contains a comparative regulatory and market assessment, evidence tables, a maturity-ranking appendix and a numbered source list. It is an analytical synthesis of public sources; it is not legal advice.", meta))
story.append(PageBreak())

SKIP = {7, 23, 29, 32, 39, 44, 50, 56, 64, 69, 72, 75, 76, 77, 100, 107, 112, 120}

for idx, item in enumerate(C.BLOCKS):
    if idx in SKIP:
        continue
    kind = item[0]
    val = item[1] if len(item) > 1 else None
    if kind == "h1":
        story.append(P(val, h1))
    elif kind == "h2":
        story.append(P(val, h2))
    elif kind == "p":
        story.append(P(val))
    elif kind == "table":
        story.extend(table(val))
    elif kind == "pagebreak":
        story.append(PageBreak())
    elif kind == "meta":
        story.append(P(val, meta))

# Source list
story.append(P("Sources", h1))
story.append(P("Sources are listed with publisher, year and URL. URLs were accessed on 4 December 2026. Where a source is undated, that is shown. Statutory references are to the version in force at the stated date.", body))
for num, text, publisher, year, url in C.SOURCES:
    story.append(P("[%s] %s <i>%s</i>, %s. %s" % (num, text, publisher, year, url), src))

doc.build(story)
print("built", OUT, os.path.getsize(OUT))
