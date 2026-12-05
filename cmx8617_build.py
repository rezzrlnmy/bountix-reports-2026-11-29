#!/usr/bin/env python3
"""Build the Bountix research-report PDF (order cmx8617f2046skc2pzds8ixj8)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, Line, Circle, String, Rect, Polygon

import cmx8617_content_a as content_a
import cmx8617_content_b as content_b
import cmx8617_content_c as content_c

OUT = os.path.join(HERE, "bountix_cmx8617f2046skc2pzds8ixj8.pdf")
PAGE_W, PAGE_H = A4
MARGIN = 2.0 * cm
CONTENT_W = PAGE_W - 2 * MARGIN

# ---------------------------------------------------------------- fonts
FONT = "Helvetica"
FONT_B = "Helvetica-Bold"
FONT_I = "Helvetica-Oblique"
FONT_BI = "Helvetica-BoldOblique"
try:
    pdfmetrics.registerFont(TTFont("DJ", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("DJ-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("DJ-I", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"))
    pdfmetrics.registerFont(TTFont("DJ-BI", "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf"))
    FONT = FONT_B = FONT_I = FONT_BI = "DJ"
except Exception:
    pass

NAVY = colors.HexColor("#12314f")
LIGHT = colors.HexColor("#e8edf2")
GREY = colors.HexColor("#555555")
RULE = colors.HexColor("#9aa7b1")

# ---------------------------------------------------------------- styles
body = ParagraphStyle("body", fontName=FONT, fontSize=9.3, leading=12.9,
                     alignment=TA_JUSTIFY, spaceAfter=6, textColor=colors.black)
h1 = ParagraphStyle("h1", fontName=FONT_B, fontSize=14, leading=17, textColor=NAVY,
                   spaceBefore=14, spaceAfter=6, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName=FONT_B, fontSize=11, leading=14, textColor=colors.HexColor("#1d4b73"),
                   spaceBefore=10, spaceAfter=4, keepWithNext=1)
caption = ParagraphStyle("caption", fontName=FONT_B, fontSize=8.2, leading=10.5, spaceBefore=4, spaceAfter=2)
source = ParagraphStyle("source", fontName=FONT_I, fontSize=7.4, leading=9.4, textColor=GREY, spaceAfter=8)
cell = ParagraphStyle("cell", fontName=FONT, fontSize=6.9, leading=8.5)
cellb = ParagraphStyle("cellb", fontName=FONT_B, fontSize=6.9, leading=8.5, textColor=colors.white)
bib = ParagraphStyle("bib", fontName=FONT, fontSize=8.4, leading=11.2, leftIndent=1.0 * cm,
                    firstLineIndent=-1.0 * cm, spaceAfter=5, alignment=TA_JUSTIFY)
title = ParagraphStyle("title", fontName=FONT_B, fontSize=21, leading=25, alignment=TA_CENTER, textColor=NAVY)
subtitle = ParagraphStyle("subtitle", fontName=FONT, fontSize=11.5, leading=15, alignment=TA_CENTER)
small = ParagraphStyle("small", fontName=FONT, fontSize=9, leading=12, alignment=TA_CENTER, textColor=GREY)


def p(text):
    return Paragraph(text, body)


def table(spec):
    header = [Paragraph(h, cellb) for h in spec["header"]]
    rows = [header]
    for r in spec["rows"]:
        rows.append([Paragraph(str(c), cell) for c in r])
    widths = spec.get("widths") or [1] * len(spec["header"])
    total = float(sum(widths))
    colw = [CONTENT_W * (w / total) for w in widths]
    fs = spec.get("font", 6.9)
    if fs != 6.9:
        cs = ParagraphStyle("cellx", fontName=FONT, fontSize=fs, leading=fs + 1.6)
        rows = [header] + [[Paragraph(str(c), cs) for c in r] for r in spec["rows"]]
    t = Table(rows, colWidths=colw, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ]
    t.setStyle(TableStyle(style))
    return t


def figure(spec):
    d = Drawing(CONTENT_W, float(spec["height"]) * cm)
    d.add(Line(10, 30, CONTENT_W - 10, 30, strokeColor=NAVY, strokeWidth=1.6))
    return d


def fig1():
    """Figure 1: chronology timeline (built with vector primitives)."""
    W, H = CONTENT_W, 7.6 * cm
    d = Drawing(W, H)
    y0 = 3.2 * cm
    d.add(Line(1.2 * cm, y0, W - 1.2 * cm, y0, strokeColor=NAVY, strokeWidth=1.8))
    items = [
        ("2020", "NSE OTR\ncircular", 1.6),
        ("2021", "ESMA final\nreport", 6.2),
        ("2022", "SESC\nJPY 42.85m", 10.6),
        ("2023", "Korea\nKRW 11.88bn", 14.0),
        ("2024", "Citigroup\nGBP 27.77m", 15.6),
        ("2025", "LME\nGBP 9.25m", 17.0),
    ]
    x0, x1 = 2.4 * cm, W - 2.4 * cm
    span = x1 - x0
    for i, (yr, txt, _) in enumerate(items):
        x = x0 + span * i / (len(items) - 1)
        d.add(Circle(x, y0, 3.2, fillColor=colors.white, strokeColor=NAVY, strokeWidth=1.4))
        d.add(String(x, y0 + 7, yr, fontName=FONT_B, fontSize=9, fillColor=NAVY, textAnchor="middle"))
        d.add(String(x, y0 - 13, txt, fontName=FONT, fontSize=6.4, fillColor=colors.black,
                     textAnchor="middle"))
    d.add(String(W / 2, 0.55 * cm, "Figure 1. Chronology: selected instruments and enforcement actions, 2020-2025",
                 fontName=FONT, fontSize=7.2, fillColor=GREY, textAnchor="middle"))
    return d


def fig2():
    """Figure 2: cross-border compliance workflow."""
    W, H = CONTENT_W, 7.8 * cm
    d = Drawing(W, H)
    y, h = 4.2 * cm, 2.0 * cm
    boxes = [
        (1.0 * cm, y, 3.4 * cm, h, "Order logic and\nstrategy\n(DMA, algo, HFT)"),
        (4.8 * cm, y, 3.4 * cm, h, "Pre-trade limits,\nconformance\nand testing"),
        (8.6 * cm, y, 3.4 * cm, h, "Records, surveillance\nexchange\nmonitoring"),
        (12.4 * cm, y, 3.4 * cm, h, "Regulatory review,\nnotifications\nand penalties"),
    ]
    for x, yy, w, hh, txt in boxes:
        d.add(Rect(x, yy, w, hh, rx=4, fillColor=LIGHT, strokeColor=NAVY, strokeWidth=1))
        d.add(String(x + w / 2, yy + hh / 2 - 0.8 * cm, txt, fontName=FONT, fontSize=7.0,
                     fillColor=colors.black, textAnchor="middle"))
    for i in range(3):
        x1 = boxes[i][0] + boxes[i][2]
        x2 = boxes[i + 1][0]
        d.add(Line(x1 + 0.12 * cm, 5.2 * cm, x2 - 0.12 * cm, 5.2 * cm, strokeColor=NAVY, strokeWidth=1.4))
        d.add(String((x1 + x2) / 2, 5.35 * cm, "verify", fontName=FONT_I, fontSize=6, fillColor=GREY, textAnchor="middle"))
    d.add(String(W / 2, 1.0 * cm,
                 "Figure 2. Cross-border compliance workflow: evidence is produced once, mapped to each jurisdiction's tests",
                 fontName=FONT, fontSize=7.2, fillColor=GREY, textAnchor="middle"))
    return d


def render(story, blocks):
    for kind, payload in blocks:
        if kind == "h1":
            story.append(PageBreak())
            story.append(Paragraph(payload, h1))
        elif kind == "h2":
            story.append(Paragraph(payload, h2))
        elif kind == "p":
            story.append(p(payload))
        elif kind == "table":
            story.append(Paragraph(payload["caption"], caption))
            story.append(table(payload))
            story.append(Paragraph("Source: " + payload["source"], source))
        elif kind == "figure":
            story.append(Paragraph(payload["caption"], caption))
            if payload["id"] == "fig1":
                story.append(fig1())
            elif payload["id"] == "fig2":
                story.append(fig2())
            else:
                story.append(Spacer(1, 2 * cm))
            story.append(Paragraph("Source: " + payload["source"], source))


def on_page(canv, doc):
    canv.saveState()
    canv.setFont(FONT, 7.5)
    canv.setFillColor(GREY)
    canv.drawString(MARGIN, 1.15 * cm, "Bountix order cmx8617f2046skc2pzds8ixj8")
    canv.drawRightString(PAGE_W - MARGIN, 1.15 * cm, "Page %d" % doc.page)
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.4)
    canv.line(MARGIN, 1.45 * cm, PAGE_W - MARGIN, 1.45 * cm)
    canv.restoreState()


def cover():
    s = []
    s.append(Spacer(1, 4.2 * cm))
    s.append(Paragraph("Research Report", ParagraphStyle("k", fontName=FONT_B, fontSize=11, alignment=TA_CENTER, textColor=GREY, spaceAfter=14)))
    s.append(Paragraph("Regulatory Divergence in Algorithmic-Trading Oversight Across Asian and European Securities Markets, 2020-2025", title))
    s.append(Spacer(1, 0.9 * cm))
    s.append(Paragraph("A comparative study of six jurisdictions: the European Union, the United Kingdom, Japan, Singapore, India and South Korea", subtitle))
    s.append(Spacer(1, 2.2 * cm))
    meta = Table(
        [[Paragraph("Bountix order", cellb), Paragraph("cmx8617f2046skc2pzds8ixj8", cell)],
         [Paragraph("Deliverable", cellb), Paragraph("Cited research report, 6,000-8,000 words", cell)],
         [Paragraph("Coverage", cellb), Paragraph("2020-2025; six jurisdictions; legal texts, supervisory guidance and enforcement releases", cell)],
         [Paragraph("Date", cellb), Paragraph("4 December 2026", cell)]],
        colWidths=[3.6 * cm, 13.4 * cm])
    meta.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    s.append(meta)
    s.append(Spacer(1, 2.0 * cm))
    s.append(Paragraph("This report is a desk-based research document. It does not constitute legal advice. "
                      "Every figure is attributed to a named public source; estimates are labelled as estimates. "
                      "Sources are listed in the bibliography and listed by instrument in Annex A.", small))
    s.append(PageBreak())
    return s


def build():
    doc = BaseDocTemplate(OUT, pagesize=A4,
                          leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=1.8 * cm, bottomMargin=1.9 * cm,
                          title="Regulatory Divergence in Algorithmic-Trading Oversight",
                          author="Research report", subject="Bountix order cmx8617f2046skc2pzds8ixj8")
    frame = Frame(MARGIN, 1.9 * cm, CONTENT_W, PAGE_H - 3.7 * cm, id="main")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])

    story = []
    story += cover()

    story.append(Paragraph("Contents", h1))
    story.append(p("The report has ten sections: executive summary; scope, method and limitations; definitions; the European Union; "
                   "chronology and comparative definitions; jurisdictional profiles (United Kingdom, Japan, Singapore, India, South Korea); "
                   "compliance burdens on cross-border firms; enforcement actions and penalties; convergence zones and friction points; "
                   "and conclusions and recommendations. Annex A lists every cited instrument and release; the bibliography gives full references."))
    story.append(Spacer(1, 0.4 * cm))
    story.append(Table([["1", "Executive summary", "2", "5. Chronology and comparative framework"],
                       ["2", "Scope, method and limitations", "6", "6. Jurisdictional profiles"],
                       ["3", "Definitions: algorithmic, automated and high-speed", "7", "7. Compliance burdens on cross-border firms"],
                       ["4", "The European Union: review, technical standards and the AI Act", "8", "8. Enforcement actions and penalties"],
                       ["", "", "", ""],
                       ["5", "Chronology and comparative framework", "9", "9. Convergence zones and friction points"],
                       ["6", "Jurisdictional profiles", "10", "10. Conclusions and recommendations"]],
                      colWidths=[1.0 * cm, 7.0 * cm, 1.0 * cm, 8.0 * cm],
                      style=TableStyle([("FONTNAME", (0, 0), (-1, -1), FONT), ("FONTSIZE", (0, 0), (-1, -1), 9),
                                        ("BOTTOMPADDING", (0, 0), (-1, -1), 5)])))
    story.append(PageBreak())

    render(story, content_a.BLOCKS_A)
    render(story, content_b.BLOCKS_B)

    # Annex A
    story.append(PageBreak())
    story.append(Paragraph("Annex A. Cited legal texts, publications and enforcement releases", h1))
    story.append(p(content_c.ANNEX_INTRO))
    rows = [[Paragraph("Ref", cellb), Paragraph("Instrument or release", cellb),
             Paragraph("Type", cellb), Paragraph("Date", cellb)]]
    for ref, name, typ, date in content_c.ANNEX_ROWS:
        rows.append([Paragraph(ref, cell), Paragraph(name, cell), Paragraph(typ, cell), Paragraph(date, cell)])
    an = Table(rows, colWidths=[1.3 * cm, 10.9 * cm, 3.0 * cm, 1.8 * cm], repeatRows=1)
    an.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    story.append(an)
    story.append(Paragraph("Source: the report's bibliography and the cited regulator publications. "
                          "Dates are publication or decision dates; some instruments apply later.", source))

    # Bibliography
    story.append(PageBreak())
    story.append(Paragraph("Bibliography", h1))
    story.append(p(content_c.BIBLIO_INTRO))
    for i, item in enumerate(content_c.BIBLIO, 1):
        story.append(Paragraph("%d. %s" % (i, item), bib))

    doc.build(story)
    print("built", OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    build()
