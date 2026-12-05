#!/usr/bin/env python3
"""Build the Bountix research report PDF from a light markdown source."""
import re
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate)

SRC = sys.argv[1] if len(sys.argv) > 1 else "report.md"
OUT = sys.argv[2] if len(sys.argv) > 2 else "bountix_report.pdf"

NAVY = HexColor("#12263a")
ACCENT = HexColor("#1f6f8b")
LIGHT = HexColor("#eef3f7")
GREY = HexColor("#4a4a4a")

ss = getSampleStyleSheet()
styles = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=24,
                           leading=29, textColor=NAVY, alignment=TA_CENTER, spaceAfter=10),
    "subtitle": ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica", fontSize=13,
                              leading=18, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=6),
    "meta": ParagraphStyle("meta", parent=ss["Normal"], fontName="Helvetica", fontSize=9.5,
                          leading=14, textColor=GREY, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17,
                        leading=21, textColor=NAVY, spaceBefore=4, spaceAfter=10,
                        pageBreakBefore=1),
    "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13,
                        leading=17, textColor=ACCENT, spaceBefore=12, spaceAfter=6),
    "h3": ParagraphStyle("h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=10.8,
                        leading=14, textColor=NAVY, spaceBefore=9, spaceAfter=4),
    "body": ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
                          leading=13.4, alignment=TA_JUSTIFY, spaceAfter=6),
    "bullet": ParagraphStyle("bullet", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.5,
                            leading=13.0, alignment=TA_JUSTIFY, leftIndent=12, bulletIndent=2,
                            spaceAfter=3),
    "callout": ParagraphStyle("callout", parent=ss["BodyText"], fontName="Helvetica-Oblique",
                             fontSize=9.3, leading=12.8, textColor=NAVY),
    "cell": ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.2,
                          leading=9.0, alignment=TA_LEFT),
    "cellb": ParagraphStyle("cellb", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=7.2,
                           leading=9.0, alignment=TA_LEFT, textColor=white),
}


def make_table(rows, widths=None, header=True):
    data = []
    for i, row in enumerate(rows):
        line = []
        for j, val in enumerate(row):
            st = "cellb" if (header and i == 0) else "cell"
            line.append(Paragraph(str(val).replace("\n", "<br/>"), styles[st]))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="CENTER")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, HexColor("#9fb3c0")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
        for r in range(1, len(data)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(HexColor("#c9d6df"))
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 16 * mm, 192 * mm, 16 * mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 11.5 * mm, "Cross-Border Data-Flow Regulations and Distributed Remote Teams")
    canvas.drawRightString(192 * mm, 11.5 * mm, "Page %d" % doc.page)
    canvas.restoreState()


def cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, 250 * mm, 210 * mm, 60 * mm, stroke=0, fill=1)
    canvas.setFillColor(white)
    canvas.setFont("Helvetica-Bold", 20)
    canvas.drawString(20 * mm, 282 * mm, "RESEARCH REPORT")
    canvas.setFont("Helvetica", 11)
    canvas.drawString(20 * mm, 272 * mm, "Evidence review for Bountix assignment cmx4nkcbu024gkc2pds3ee44w")
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(20 * mm, 14 * mm, "Prepared 3 December 2026  |  Public sources only  |  No paid or private data")
    canvas.restoreState()


def main():
    with open(SRC, encoding="utf-8") as f:
        raw = f.read().split("\n")

    doc = BaseDocTemplate(
        OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=20 * mm, bottomMargin=22 * mm,
        title="Cross-Border Data-Flow Regulations and Distributed Remote Teams",
        author="Research report", subject="Regulatory research report",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=cover),
        PageTemplate(id="main", frames=[frame], onPage=header_footer),
    ])

    story = []
    i = 0
    first_h1 = True
    main_switched = False
    while i < len(raw):
        line = raw[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.strip() == "[[PB]]":
            if not main_switched:
                story.append(NextPageTemplate("main"))
                main_switched = True
            story.append(PageBreak())
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(raw) and raw[i].strip().startswith("|"):
                cells = [c.strip() for c in raw[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                ncols = max(len(r) for r in rows)
                rows = [r + [""] * (ncols - len(r)) for r in rows]
                avail = doc.width
                if len(rows[0]) == 2:
                    widths = [avail * 0.34, avail * 0.66]
                elif len(rows[0]) == 3:
                    widths = [avail * 0.22, avail * 0.39, avail * 0.39]
                elif len(rows[0]) == 4:
                    widths = [avail * 0.20, avail * 0.27, avail * 0.27, avail * 0.26]
                elif len(rows[0]) == 5:
                    widths = [avail * 0.17, avail * 0.21, avail * 0.21, avail * 0.21, avail * 0.20]
                else:
                    widths = [avail / ncols] * ncols
                story.append(make_table(rows, widths))
                story.append(Spacer(1, 8))
            continue
        if line.startswith("### "):
            story.append(Paragraph(line[4:], styles["h3"]))
            i += 1
            continue
        if line.startswith("## "):
            story.append(Paragraph(line[3:], styles["h2"]))
            i += 1
            continue
        if line.startswith("# "):
            if not first_h1:
                first_h1 = False
            story.append(Paragraph(line[2:], styles["h1"]))
            story.append(Spacer(1, 4))
            i += 1
            continue
        if line.startswith("> "):
            t = Table([Paragraph(line[2:], styles["callout"])], colWidths=[doc.width])
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
                ("BOX", (0, 0), (-1, -1), 0.6, ACCENT),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]))
            story.append(t)
            story.append(Spacer(1, 6))
            i += 1
            continue
        if line.startswith("- "):
            story.append(Paragraph(line[2:], styles["bullet"], bulletText="•"))
            i += 1
            continue
        if i == 0 and line.startswith("TITLE:"):
            story.append(Spacer(1, 50 * mm))
            story.append(Paragraph(line[6:], styles["title"]))
            i += 1
            continue
        if i == 1 and line.startswith("SUBTITLE:"):
            story.append(Paragraph(line[9:], styles["subtitle"]))
            i += 1
            continue
        if i == 2 and line.startswith("META:"):
            story.append(Paragraph(line[5:], styles["meta"]))
            i += 1
            continue
        story.append(Paragraph(line, styles["body"]))
        i += 1

    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    main()