# -*- coding: utf-8 -*-
"""Build the Bountix research report PDF."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, ListFlowable, ListItem)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7vcgrh03xjkc2pvfzkdb8l.pdf"

NAVY = colors.HexColor("#17324d")
TEAL = colors.HexColor("#0f6b6b")
LIGHT = colors.HexColor("#e8eef3")
LIGHT2 = colors.HexColor("#f5f8fa")
GREY = colors.HexColor("#555555")
RULE = colors.HexColor("#b9c6d0")

ss = getSampleStyleSheet()

def st(name, **kw):
    base = kw.pop("parent", ss["BodyText"])
    return ParagraphStyle(name, parent=base, **kw)

BODY = st("body", fontName="Times-Roman", fontSize=10.2, leading=14.2, alignment=TA_JUSTIFY, spaceAfter=6)
BODY_S = st("body_s", parent=BODY, fontSize=9.4, leading=12.6, spaceAfter=4)
H1 = st("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17, leading=21,
        textColor=NAVY, spaceBefore=14, spaceAfter=7)
H2 = st("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13, leading=16,
        textColor=TEAL, spaceBefore=11, spaceAfter=5)
H3 = st("h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=11, leading=14,
        textColor=NAVY, spaceBefore=8, spaceAfter=3)
SMALL = st("small", parent=BODY, fontSize=8.2, leading=10.6, textColor=GREY, alignment=TA_LEFT, spaceAfter=3)
CAP = st("cap", parent=BODY, fontSize=8.4, leading=11, textColor=GREY, alignment=TA_LEFT, spaceBefore=2, spaceAfter=8)
CELL = st("cell", parent=BODY, fontSize=7.4, leading=9.2, alignment=TA_LEFT, spaceAfter=0)
CELLB = st("cellb", parent=CELL, fontName="Helvetica-Bold")
CELLH = st("cellh", parent=CELL, fontName="Helvetica-Bold", textColor=colors.white)
CALLOUT = st("callout", parent=BODY, fontSize=9.6, leading=13, alignment=TA_LEFT, spaceAfter=0)
QUOTE = st("quote", parent=BODY, fontSize=9.8, leading=13, leftIndent=12, rightIndent=12,
           textColor=colors.HexColor("#222222"), spaceBefore=4, spaceAfter=8)

def esc(t):
    return str(t).replace("&", "&amp;")

def P(t, style=BODY):
    return Paragraph(t, style)

def B(items):
    return ListFlowable([ListItem(Paragraph(x, BODY_S), leftIndent=12, value="\u2022") for x in items],
                       bulletType="bullet", start="\u2022", leftIndent=10, bulletFontSize=8)

def N(items):
    return ListFlowable([ListItem(Paragraph(x, BODY_S), leftIndent=14) for x in items],
                       bulletType="1", leftIndent=12, bulletFontSize=8)

def TBL(caption, header, rows, widths, font=7.4, header_bg=NAVY, zebra=True):
    data = [[Paragraph(h, CELLH) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), CELL) for c in r])
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 2.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return [Paragraph(caption, CAP), t, Spacer(1, 6)]

def cover_block():
    return [
        Spacer(1, 28 * mm),
        Paragraph("RESEARCH REPORT", st("kicker", fontName="Helvetica-Bold", fontSize=9.5,
              textColor=TEAL, alignment=TA_CENTER, spaceAfter=10)),
        Paragraph("Affordable Housing Microfinance Models in Low- and Middle-Income Urban Settlements",
                  st("ctitle", fontName="Helvetica-Bold", fontSize=24, leading=29, textColor=NAVY,
                     alignment=TA_CENTER, spaceAfter=8)),
        Paragraph("Lending mechanics, borrower outcomes, and a seven-case comparative synthesis across Latin America, Africa, and Asia",
                  st("csub", fontName="Times-Italic", fontSize=13, leading=17, textColor=GREY,
                     alignment=TA_CENTER, spaceAfter=24)),
        Table([["Order ID", "cmx7vcgrh03xjkc2pvfzkdb8l"],
               ["Bounty ID", "cmx7vbi6g03wrkc2prh9z0p7j"],
               ["Category", "research-report (junior)"],
               ["Deliverable", "Cited research report with findings table and source list"],
               ["Prepared", "4 December 2026"]],
              colWidths=[42 * mm, 118 * mm],
              style=TableStyle([
                  ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                  ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                  ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                  ("TEXTCOLOR", (0, 0), (0, -1), NAVY),
                  ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT2]),
                  ("GRID", (0, 0), (-1, -1), 0.35, RULE),
                  ("LEFTPADDING", (0, 0), (-1, -1), 6),
                  ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                  ("TOPPADDING", (0, 0), (-1, -1), 5),
                  ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
              ])),
        Spacer(1, 18 * mm),
        Paragraph("This report is a desk-based synthesis of publicly available evidence. It is not financial, legal, or investment advice. "
                  "All figures are attributed to the source listed; estimates and derived comparisons are labelled as such. "
                  "No primary data were collected, and no client, borrower, or institutional data were accessed.",
                  st("disc", parent=BODY, fontSize=8.6, leading=11.6, textColor=GREY, alignment=TA_CENTER)),
        PageBreak(),
    ]

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 278 * mm, "Affordable Housing Microfinance Models")
    canvas.drawRightString(192 * mm, 278 * mm, "Research report | Order cmx7vcgrh03xjkc2pvfzkdb8l")
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(18 * mm, 274 * mm, 192 * mm, 274 * mm)
    canvas.line(18 * mm, 18 * mm, 192 * mm, 18 * mm)
    canvas.drawString(18 * mm, 12 * mm, "Desk-based synthesis; estimates labelled.")
    canvas.drawRightString(192 * mm, 12 * mm, "Page %d" % doc.page)
    canvas.restoreState()

def build(blocks):
    doc = BaseDocTemplate(OUT, pagesize=A4,
                         leftMargin=18 * mm, rightMargin=18 * mm,
                         topMargin=22 * mm, bottomMargin=22 * mm,
                         title="Affordable Housing Microfinance Models",
                         author="Research desk", subject="Cited research report")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])
    story = []
    for kind, payload in blocks:
        if kind == "cover":
            story.extend(cover_block())
        elif kind == "h1":
            story.append(Paragraph(payload, H1))
        elif kind == "h2":
            story.append(Paragraph(payload, H2))
        elif kind == "h3":
            story.append(Paragraph(payload, H3))
        elif kind == "p":
            story.append(Paragraph(payload, BODY))
        elif kind == "lead":
            story.append(Paragraph(payload, st("lead", parent=BODY, fontSize=11, leading=15,
                                            textColor=colors.HexColor("#222222"), spaceAfter=8)))
        elif kind == "small":
            story.append(Paragraph(payload, SMALL))
        elif kind == "quote":
            story.append(Paragraph(payload, QUOTE))
        elif kind == "bullets":
            story.append(B(payload))
            story.append(Spacer(1, 4))
        elif kind == "numbers":
            story.append(N(payload))
            story.append(Spacer(1, 4))
        elif kind == "table":
            story.extend(TBL(payload["caption"], payload["header"], payload["rows"],
                            payload["widths"], font=payload.get("font", 7.4)))
        elif kind == "pagebreak":
            story.append(PageBreak())
        elif kind == "spacer":
            story.append(Spacer(1, payload))
        else:
            raise ValueError(kind)
    doc.build(story)
    return OUT

class Payload(Paragraph):
    pass
