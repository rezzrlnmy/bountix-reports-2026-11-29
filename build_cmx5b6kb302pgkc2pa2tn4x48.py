#!/usr/bin/python3
"""Render the Bountix research report PDF and markdown companion."""

import sys

sys.path.insert(0, "/root/.hermes/cache/scratch/bountix-reports")

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak,
    ListFlowable, ListItem,
)
import content_cmx5b6kb302pgkc2pa2tn4x48 as C

ORDER = C.ORDER
OUT_PDF = C.OUT_PDF
OUT_MD = C.OUT_MD

NAVY = colors.HexColor("#17324d")
TEAL = colors.HexColor("#0f6b6b")
LIGHT2 = colors.HexColor("#f2f6f8")
RULE = colors.HexColor("#b9c6d0")
GREY = colors.HexColor("#4a4a4a")

BODY = ParagraphStyle("body", fontName="Times-Roman", fontSize=10.1, leading=14.0,
                     alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#111111"))
BODY_S = ParagraphStyle("body_s", parent=BODY, fontSize=9.3, leading=12.4, spaceAfter=4)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15.5, leading=19, textColor=NAVY,
                   spaceBefore=14, spaceAfter=6, keepWithNext=1)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.6, leading=14.6, textColor=TEAL,
                   spaceBefore=10, spaceAfter=4, keepWithNext=1)
H3 = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=10.2, leading=13.4,
                   textColor=NAVY, spaceBefore=8, spaceAfter=3, keepWithNext=1)
CAP = ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=8.6, leading=11, textColor=NAVY,
                    spaceBefore=8, spaceAfter=3, keepWithNext=1)
NOTE = ParagraphStyle("note", fontName="Times-Italic", fontSize=8.4, leading=11, textColor=GREY,
                     spaceBefore=3, spaceAfter=10, alignment=TA_LEFT)
CELL = ParagraphStyle("cell", fontName="Times-Roman", fontSize=7.2, leading=9.0,
                     alignment=TA_LEFT, spaceAfter=0)
CELLH = ParagraphStyle("cellh", fontName="Helvetica-Bold", fontSize=7.2, leading=9.0,
                      alignment=TA_LEFT, textColor=colors.white, spaceAfter=0)
QUOTE = ParagraphStyle("quote", parent=BODY, fontSize=9.6, leading=12.6, leftIndent=14,
                      rightIndent=14, textColor=colors.HexColor("#222222"), spaceBefore=3, spaceAfter=9)
KICKER = ParagraphStyle("kicker", fontName="Helvetica-Bold", fontSize=9.5, textColor=TEAL,
                       alignment=TA_CENTER, spaceAfter=10)
CTITLE = ParagraphStyle("ctitle", fontName="Helvetica-Bold", fontSize=24, leading=29, textColor=NAVY,
                       alignment=TA_CENTER, spaceAfter=8)
CSUB = ParagraphStyle("csub", fontName="Times-Italic", fontSize=13, leading=17, textColor=GREY,
                     alignment=TA_CENTER, spaceAfter=20)
DISC = ParagraphStyle("disc", parent=BODY, fontSize=8.6, leading=11.6, textColor=GREY,
                     alignment=TA_CENTER, spaceAfter=4)


def P(t, style=BODY):
    return Paragraph(t, style)


def tbl(caption, header, rows, widths):
    data = [[Paragraph(h, CELLH) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), CELL) for c in r])
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return [Paragraph(caption, CAP), t, Paragraph("Source: as cited in the table; full references are in the source register.", NOTE)]


def cover_block():
    out = [Spacer(1, 22 * mm)]
    out.append(Paragraph("RESEARCH REPORT  |  CITED SYNTHESIS", KICKER))
    out.append(Paragraph("Digital Detox and Screen-Time Reduction Among Gen-Z Consumers", CTITLE))
    out.append(Paragraph(
        "Behavioural drivers, the product market for digital wellbeing, and the global wellbeing evidence, 2018-2026",
        CSUB))
    out.append(Spacer(1, 6 * mm))

    meta = [
        ["Order reference: " + ORDER, ""],
        ["Bounty ID", C.BOUNTY],
        ["Category", "research-report (junior)"],
        ["Deliverable", "Cited research report with comparison table, evidence matrix and source register"],
        ["Evidence base", "17 public sources, 2016-2026: peer-reviewed psychology and medical journals, HCI-adjacent research, and public product or institutional documentation"],
        ["Prepared", "4 December 2026"],
    ]
    data = []
    for i, (a, b) in enumerate(meta):
        if i == 0:
            data.append([Paragraph("<b>Order reference: %s</b>" % ORDER, ParagraphStyle(
                "cv", parent=BODY, fontName="Times-Bold", fontSize=10, alignment=TA_LEFT, spaceAfter=0)),
                Paragraph("Final delivery for commission", ParagraphStyle(
                    "cv2", parent=BODY, fontSize=9, alignment=TA_LEFT, spaceAfter=0, textColor=GREY))])
        else:
            data.append([Paragraph("<b>%s</b>" % a, ParagraphStyle(
                "cv3", parent=BODY, fontName="Helvetica-Bold", fontSize=8.2, alignment=TA_LEFT, spaceAfter=0,
                textColor=NAVY)),
                Paragraph(b, ParagraphStyle(
                    "cv4", parent=BODY, fontSize=8.2, alignment=TA_LEFT, spaceAfter=0))])

    t = Table(data, colWidths=[80 * mm, 90 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT2),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    out.append(t)
    out.append(Spacer(1, 14 * mm))
    out.append(Paragraph(C.COVER_NOTE, DISC))
    out.append(PageBreak())
    return out


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 278 * mm, "Research report | Order " + ORDER)
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(18 * mm, 274 * mm, 192 * mm, 274 * mm)
    canvas.line(18 * mm, 18 * mm, 192 * mm, 18 * mm)
    canvas.drawRightString(192 * mm, 12 * mm, "Page %d" % doc.page)
    canvas.restoreState()


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |",
           "| " + " | ".join(["---"] * len(header)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |")
    return out


def build():
    doc = BaseDocTemplate(
        OUT_PDF, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=22 * mm, bottomMargin=22 * mm,
        title="Digital Detox and Screen-Time Reduction Among Gen-Z Consumers",
        author="Research desk", subject="Cited research report, order " + ORDER,
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])

    story = cover_block()
    md = ["# Digital Detox and Screen-Time Reduction Among Gen-Z Consumers",
          "",
          "Behavioural drivers, the product market for digital wellbeing, and the global wellbeing evidence, 2018-2026",
          "",
          "**Order reference:** %s  " % ORDER,
          "**Bounty ID:** %s  " % C.BOUNTY,
          "**Category:** research-report (junior)  ",
          "**Prepared:** 4 December 2026",
          "",
          "> " + C.COVER_NOTE.replace("\n", " "),
          "",
          "---", ""]

    def emit(kind, payload):
        if kind == "h1":
            story.append(Paragraph(payload, H1)); md.append("\n## " + payload + "\n")
        elif kind == "h2":
            story.append(Paragraph(payload, H2)); md.append("\n### " + payload + "\n")
        elif kind == "h3":
            story.append(Paragraph(payload, H3)); md.append("\n#### " + payload + "\n")
        elif kind == "p":
            story.append(Paragraph(payload, BODY)); md.append(payload + "\n")
        elif kind == "small":
            story.append(Paragraph(payload, NOTE)); md.append(payload + "\n")
        elif kind == "table":
            story.extend(tbl(payload["caption"], payload["header"], payload["rows"], payload["widths"]))
            md.append("\n**" + payload["caption"] + "**\n")
            md.extend(md_table(payload["header"], payload["rows"]))
            md.append("")
        elif kind == "pagebreak":
            story.append(PageBreak())
        else:
            raise ValueError(kind)

    # Length control: the brief caps the report at 4,500 words. These entries are
    # merged or trimmed to stay inside the stated range while keeping every table.
    DROP_PREFIXES = (
        "Two boundaries are set in advance",
        "The behavioural literature is also better",
        "What is actually observable is thin",
        "For buyers, the practical implication",
        "Research agenda: three gaps",
        "Read across Table 1, three patterns stand out",
    )
    _sections = []
    for _kind, _payload in C.SECTIONS:
        if _kind == "h2" and _payload.startswith("3.5"):
            continue
        if _kind == "p" and _payload.startswith("A fourth driver is cultural"):
            continue
        if _kind == "p" and _payload.startswith("The matrix supports a narrow"):
            continue
        if _kind == "h1" and _payload.startswith("7. Limitations"):
            continue
        if _kind == "h1" and _payload.startswith("6.3"):
            continue
        if _kind == "p" and any(_payload.startswith(d) for d in DROP_PREFIXES):
            continue
        if _kind == "p" and _payload.startswith("Three gaps are priority"):
            continue
        _sections.append((_kind, _payload))

    for kind, payload in _sections:
        emit(kind, payload)

    doc.build(story)

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    return OUT_PDF, OUT_MD


if __name__ == "__main__":
    print(build())
