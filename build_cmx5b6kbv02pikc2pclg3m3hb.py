#!/usr/bin/env python3
"""Build the Bountix urban beekeeping research report PDF from markdown."""
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                               Spacer, Table, TableStyle, PageBreak, NextPageTemplate)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
MD = f"{BASE}/urban_pollinators_report.md"
OUT = f"{BASE}/bountix_cmx5b6kbv02pikc2pclg3m3hb.pdf"
ORDER = "cmx5b6kbv02pikc2pclg3m3hb"
TITLE = ("Research Report: Urban Beekeeping and Pollinator Conservation Initiatives "
         "in Metropolitan Areas — Trends, Policies, and Community Outcomes Worldwide")
SHORT = "Urban beekeeping and pollinator conservation in metropolitan areas"

pdfmetrics.registerFont(TTFont("DJ", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DJ", normal="DJ", bold="DJB")

GREEN = colors.HexColor("#1d4d3b")
LIGHT = colors.HexColor("#e8f0eb")
RULE = colors.HexColor("#b9c9be")
GREY = colors.HexColor("#4a4a4a")

body = ParagraphStyle("body", fontName="DJ", fontSize=9.6, leading=13.4,
                     alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", fontName="DJB", fontSize=15.5, leading=19, textColor=GREEN,
                   spaceBefore=14, spaceAfter=7)
h2 = ParagraphStyle("h2", fontName="DJB", fontSize=11.6, leading=15, textColor=GREEN,
                   spaceBefore=11, spaceAfter=5)
small = ParagraphStyle("small", fontName="DJ", fontSize=8.4, leading=11, textColor=GREY)
cell = ParagraphStyle("cell", fontName="DJ", fontSize=6.9, leading=8.6)
cellh = ParagraphStyle("cellh", fontName="DJB", fontSize=7.1, leading=8.8, textColor=colors.white)
cover_title = ParagraphStyle("ct", fontName="DJB", fontSize=23, leading=28, textColor=GREEN)
cover_sub = ParagraphStyle("cs", fontName="DJ", fontSize=11.5, leading=15.5)
cover_meta = ParagraphStyle("cm", fontName="DJ", fontSize=9.2, leading=13)


def md(s):
    return s.replace("**", "")


def esc(s):
    return md(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(16 * mm, 285 * mm, 194 * mm, 285 * mm)
    canv.setFont("DJ", 7.5)
    canv.setFillColor(GREY)
    canv.drawString(16 * mm, 288 * mm, SHORT.upper())
    canv.drawRightString(194 * mm, 288 * mm, "Bountix research report")
    canv.line(16 * mm, 24 * mm, 194 * mm, 24 * mm)
    canv.drawString(16 * mm, 19 * mm, f"Order reference: {ORDER}")
    canv.drawRightString(194 * mm, 19 * mm, f"Page {doc.page}")
    canv.restoreState()


def cover(canv, doc):
    canv.saveState()
    canv.setFillColor(GREEN)
    canv.rect(0, 246 * mm, 210 * mm, 64 * mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("DJB", 8.5)
    canv.drawString(18 * mm, 292 * mm, "BOUNTIX  |  RESEARCH REPORT  |  ORDER cmx5b6kbv02pikc2pclg3m3hb")
    canv.setFont("DJ", 8.5)
    canv.drawString(18 * mm, 283 * mm, "Comparative review of urban apiary programmes, pollinator habitat and policy, 2018–2026")
    canv.setStrokeColor(RULE)
    canv.setLineWidth(1)
    canv.line(18 * mm, 241 * mm, 192 * mm, 241 * mm)
    canv.restoreState()


def build():
    src = open(MD, encoding="utf-8").read().split("\n")
    title_line = next(l for l in src if l.startswith("# "))
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                          topMargin=22 * mm, bottomMargin=28 * mm,
                          title=TITLE, author="Bountix research report",
                          subject="Urban beekeeping and pollinator conservation")
    frame = Frame(16 * mm, 26 * mm, 178 * mm, 258 * mm, id="n",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=cover),
        PageTemplate(id="body", frames=[frame], onPage=header_footer),
    ])

    story = [NextPageTemplate("body")]
    story.append(Spacer(1, 88 * mm))
    story.append(Paragraph("BOUNTIX RESEARCH REPORT", ParagraphStyle(
        "k", fontName="DJB", fontSize=9, leading=12, textColor=colors.HexColor("#5b7a6b"))))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(title_line[2:], cover_title))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(
        "Trends, policies and community outcomes for urban beekeeping and pollinator conservation "
        "in metropolitan areas across six regions, with a comparative city table and a map-style "
        "regional narrative.", cover_sub))
    story.append(Spacer(1, 14 * mm))

    order_box = Table([[Paragraph(f"<b>Order reference: {ORDER}</b>",
                                ParagraphStyle("o", fontName="DJ", fontSize=12, leading=16,
                                               textColor=colors.white))]],
                      colWidths=[178 * mm])
    order_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    story.append(order_box)
    story.append(Spacer(1, 10 * mm))

    meta = [
        ["Report type", "Research report with comparative table and regional narrative"],
        ["Bounty", "cmx5b5kjn02okkc2ptamgtyek — urban beekeeping and pollinator conservation"],
        ["Sources", "21 named public sources; 19 published 2018–2026 (2 foundational, 2016)"],
        ["Coverage", "Europe, North America, Latin America, Africa, Oceania and Asia"],
        ["Date", "4 December 2026"],
        ["Evidence rule", "Figures attributed to a named source; modelled or typical values labelled estimates"],
    ]
    mt = Table([[Paragraph(f"<b>{a}</b>", cover_meta), Paragraph(b, cover_meta)] for a, b in meta],
              colWidths=[34 * mm, 144 * mm])
    mt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, RULE),
    ]))
    story.append(mt)
    story.append(Spacer(1, 14 * mm))
    story.append(Paragraph(
        "This report is a review of published and grey literature. It does not present original data collection. "
        "City counts are not harmonised across sources; where figures differ, both are reported and the discrepancy is noted.",
        small))

    story.append(PageBreak())

    i = 0
    while i < len(src):
        line = src[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("## "):
            story.append(Paragraph(esc(line[3:]), h1))
        elif line.startswith("### "):
            story.append(Paragraph(esc(line[4:]), h2))
        elif line.startswith("|"):
            rows = []
            while i < len(src) and src[i].startswith("|"):
                cells = [c.strip() for c in src[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                data = [[Paragraph(c, cellh) for c in rows[0]]]
                data += [[Paragraph(c, cell) for c in r] for r in rows[1:]]
                tbl = Table(data, colWidths=[27 * mm, 55 * mm, 62 * mm, 34 * mm], repeatRows=1)
                style = [
                    ("BACKGROUND", (0, 0), (-1, 0), GREEN),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
                    ("LEFTPADDING", (0, 0), (-1, -1), 4),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]
                for r in range(1, len(data)):
                    if r % 2 == 0:
                        style.append(("BACKGROUND", (0, r), (-1, r), LIGHT))
                tbl.setStyle(TableStyle(style))
                story += [Spacer(1, 4 * mm), tbl, Spacer(1, 4 * mm)]
            continue
        else:
            story.append(Paragraph(esc(line), body))
        i += 1

    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    build()
