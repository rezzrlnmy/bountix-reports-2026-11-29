"""Shared ReportLab helpers for the carbon labelling research report."""

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

PAGE_W, PAGE_H = A4
MARGIN = 18 * mm

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#eaf1f4")
RULE = colors.HexColor("#9fb6c0")
GREY = colors.HexColor("#4d5b63")

ss = getSampleStyleSheet()

STYLES = {
    "title": ParagraphStyle(
        "title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=27,
        leading=31, textColor=NAVY, alignment=TA_LEFT, spaceAfter=6 * mm,
    ),
    "subtitle": ParagraphStyle(
        "subtitle", parent=ss["Normal"], fontName="Helvetica", fontSize=13.5,
        leading=18, textColor=TEAL, alignment=TA_LEFT, spaceAfter=4 * mm,
    ),
    "kicker": ParagraphStyle(
        "kicker", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=9,
        leading=12, textColor=GREY, alignment=TA_LEFT, spaceAfter=2 * mm,
    ),
    "h1": ParagraphStyle(
        "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17,
        leading=21, textColor=NAVY, spaceBefore=7 * mm, spaceAfter=3.5 * mm,
        keepWithNext=1,
    ),
    "h2": ParagraphStyle(
        "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12.5,
        leading=16, textColor=TEAL, spaceBefore=4.5 * mm, spaceAfter=2 * mm,
        keepWithNext=1,
    ),
    "h3": ParagraphStyle(
        "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=10.5,
        leading=14, textColor=NAVY, spaceBefore=3.5 * mm, spaceAfter=1.5 * mm,
        keepWithNext=1,
    ),
    "body": ParagraphStyle(
        "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
        leading=13.6, alignment=TA_JUSTIFY, spaceAfter=3.2 * mm, textColor=colors.HexColor("#1b1b1b"),
    ),
    "lead": ParagraphStyle(
        "lead", parent=ss["BodyText"], fontName="Helvetica", fontSize=10.4,
        leading=14.8, alignment=TA_JUSTIFY, spaceAfter=3.5 * mm,
    ),
    "bullet": ParagraphStyle(
        "bullet", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
        leading=13.4, alignment=TA_JUSTIFY, leftIndent=5 * mm, firstLineIndent=-3.2 * mm,
        spaceAfter=1.8 * mm,
    ),
    "caption": ParagraphStyle(
        "caption", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=8.6,
        leading=11.5, textColor=NAVY, alignment=TA_LEFT, spaceBefore=2 * mm, spaceAfter=1 * mm,
    ),
    "source": ParagraphStyle(
        "source", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=7.4,
        leading=9.6, textColor=GREY, alignment=TA_LEFT, spaceAfter=3.5 * mm,
    ),
    "toc": ParagraphStyle(
        "toc", parent=ss["Normal"], fontName="Helvetica", fontSize=10, leading=16,
        textColor=colors.HexColor("#1b1b1b"), alignment=TA_LEFT,
    ),
    "bib": ParagraphStyle(
        "bib", parent=ss["Normal"], fontName="Helvetica", fontSize=8.5, leading=11.6,
        alignment=TA_JUSTIFY, leftIndent=7 * mm, firstLineIndent=-7 * mm, spaceAfter=2.4 * mm,
    ),
    "small": ParagraphStyle(
        "small", parent=ss["Normal"], fontName="Helvetica", fontSize=8.2, leading=11,
        textColor=colors.HexColor("#1b1b1b"), alignment=TA_LEFT,
    ),
    "cell": ParagraphStyle(
        "cell", parent=ss["Normal"], fontName="Helvetica", fontSize=7.4, leading=9.6,
        alignment=TA_LEFT, textColor=colors.HexColor("#1b1b1b"),
    ),
    "cellb": ParagraphStyle(
        "cellb", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=7.4, leading=9.6,
        alignment=TA_LEFT, textColor=colors.white,
    ),
    "callout": ParagraphStyle(
        "callout", parent=ss["Normal"], fontName="Helvetica", fontSize=9.2, leading=13,
        alignment=TA_JUSTIFY, textColor=colors.HexColor("#1b1b1b"),
    ),
}


def P(text, style="body"):
    return Paragraph(text, STYLES[style])


def H1(text):
    return Paragraph(text, STYLES["h1"])


def H2(text):
    return Paragraph(text, STYLES["h2"])


def H3(text):
    return Paragraph(text, STYLES["h3"])


def B(text):
    return Paragraph(text, STYLES["bullet"])


def CAP(text):
    return Paragraph(text, STYLES["caption"])


def SRC(text):
    return Paragraph(text, STYLES["source"])


def figure(path, width_mm, caption_text, source_text):
    img = Image(path, width=width_mm * mm, height=width_mm * mm * 0.62)
    return KeepTogether([
        img,
        CAP(caption_text),
        SRC(source_text),
        Spacer(1, 2 * mm),
    ])


def table(data, widths_mm, header=True, font=7.4, align_center_cols=None, repeat=1):
    """Build a styled table from a list of lists of Paragraph/str."""
    rows = []
    for i, row in enumerate(data):
        out = []
        for j, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                out.append(cell)
            else:
                st = STYLES["cellb"] if (header and i == 0) else STYLES["cell"]
                out.append(Paragraph(str(cell), st))
        rows.append(out)
    t = Table(rows, colWidths=[w * mm for w in widths_mm], repeatRows=repeat if header else 0)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ]
    if align_center_cols:
        for c in align_center_cols:
            cmds.append(("ALIGN", (c, 0), (c, -1), "CENTER"))
    t.setStyle(TableStyle(cmds))
    return t


def callout(title, text):
    inner = [
        Paragraph(f"<b>{title}</b>", STYLES["callout"]),
        Spacer(1, 1.5 * mm),
        Paragraph(text, STYLES["callout"]),
    ]
    t = Table([[inner]], colWidths=[PAGE_W - 2 * MARGIN - 12 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f3f7f8")),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t
