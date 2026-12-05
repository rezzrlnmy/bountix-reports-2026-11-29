#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the cited Bountix literature review PDF for cmx4f06z7020qkc2p9dj4yncd.

Deliverable: a 20-28 page cited research report (PDF) with abstract, introduction,
methodology (PRISMA flow), five thematic clusters, synthesis table, gap analysis, conclusion,
and annotated bibliography of 36 sources.
"""
import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import HexColor
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, HRFlowable)

# Ensure content modules resolve when run from any directory.
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
_CONTENT = os.path.join(_HERE, "content")
if _CONTENT not in sys.path:
    sys.path.insert(0, _CONTENT)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4f06z7020qkc2p9dj4yncd.pdf"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ---------- shared styles ----------
NAVY = colors.HexColor("#1f3a5f")
BLUE = colors.HexColor("#2e6da4")
GREY = colors.HexColor("#555555")

st_title = ParagraphStyle('Title', fontName='Helvetica-Bold', fontSize=21, leading=27,
                          alignment=TA_CENTER, textColor=NAVY)
st_kicker = ParagraphStyle('Kicker', fontName='Helvetica-Bold', fontSize=13, leading=16,
                           alignment=TA_CENTER, textColor=BLUE)
st_sub = ParagraphStyle('Sub', fontName='Helvetica', fontSize=13.5, leading=19,
                        alignment=TA_CENTER, textColor=HexColor("#444444"))
st_meta = ParagraphStyle('Meta', fontName='Helvetica', fontSize=9.3, leading=14,
                         alignment=TA_CENTER, textColor=GREY)
st_h1 = ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=15, leading=19,
                       textColor=NAVY, spaceBefore=14, spaceAfter=6)
st_h2 = ParagraphStyle('H2', fontName='Helvetica-Bold', fontSize=12.5, leading=16,
                       textColor=BLUE, spaceBefore=10, spaceAfter=4)
st_h3 = ParagraphStyle('H3', fontName='Helvetica-Bold', fontSize=10.8, leading=14,
                       textColor=NAVY, spaceBefore=8, spaceAfter=3)
st_body = ParagraphStyle('Body', fontName='Helvetica', fontSize=10, leading=14.5,
                         alignment=TA_JUSTIFY, spaceAfter=6)
st_bullet = ParagraphStyle('Bullet', parent=st_body, leftIndent=16, bulletIndent=6, spaceAfter=3)
st_small = ParagraphStyle('Small', fontName='Helvetica', fontSize=8.6, leading=12,
                          textColor=GREY, spaceAfter=4)
st_cap = ParagraphStyle('Cap', fontName='Helvetica-Oblique', fontSize=8.6, leading=12,
                        textColor=GREY, spaceBefore=2, spaceAfter=8)
st_cell = ParagraphStyle('Cell', fontName='Helvetica', fontSize=8.6, leading=11.5,
                         alignment=TA_LEFT, spaceAfter=0)
st_cellw = ParagraphStyle('CellW', parent=st_cell, fontName='Helvetica-Bold',
                          textColor=colors.white)

# ---------- assemble story ----------
story = []

# Title page
story.append(Spacer(1, 2.6*cm))
story.append(Paragraph("LITERATURE REVIEW", st_kicker))
story.append(Spacer(1, 0.55*cm))
story.append(Paragraph(
    "Effectiveness of Structured Peer-to-Peer Knowledge-Transfer Rituals in "
    "Distributed Engineering Teams Across Time Zones", st_title))
story.append(Spacer(1, 0.35*cm))
story.append(HRFlowable(width="55%", thickness=1, color=NAVY))
story.append(Spacer(1, 0.7*cm))
story.append(Paragraph("A structured literature review of peer-reviewed and industry research, 2018\u20132025", st_sub))
story.append(Spacer(1, 0.95*cm))
story.append(Paragraph("Order <b>cmx4f06z7020qkc2p9dj4yncd</b> &nbsp;\u2022&nbsp; Research domain: research report", st_meta))
story.append(Spacer(1, 0.35*cm))
story.append(Paragraph(
    "Development methodology: junior. Preparation: public-source research only. No Bountix submission, no credentials, no funds.",
    st_meta))
story.append(PageBreak())

# ---- abstract ----
from content_abstract import ELEMENTS as ABSTRACT
story.extend(ABSTRACT)
story.append(PageBreak())

# ---- table of contents + introduction ----
from content_intro import ELEMENTS as INTRO
story.extend(INTRO)
story.append(PageBreak())

# ---- methodology ----
from content_method import ELEMENTS as METHOD
story.extend(METHOD)
story.append(PageBreak())

# ---- thematic findings ----
from content_clusters import ELEMENTS as CLUSTERS
story.extend(CLUSTERS)
story.append(PageBreak())

# ---- synthesis + gap analysis + conclusion ----
from content_synthesis import ELEMENTS as SYNTHESIS
story.extend(SYNTHESIS)
story.append(PageBreak())

# ---- annotated bibliography ----
from content_refs import ELEMENTS as REFS
story.extend(REFS)

# ---------- build PDF ----------
doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                        topMargin=16*mm, bottomMargin=16*mm,
                        title="Literature review: effectiveness of structured peer-to-peer knowledge-transfer rituals in distributed engineering teams across time zones",
                        author="Research agent (Bountix cmx4f06z7020qkc2p9dj4yncd)")
doc.build(story)
print("BUILT", OUT)
