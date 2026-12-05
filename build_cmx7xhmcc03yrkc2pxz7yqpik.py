#!/usr/bin/env python3
"""Build the subscription-fatigue research report PDF and Markdown companion."""
import importlib.util
import re
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

BASE = os.path.dirname(os.path.abspath(__file__))
BRIEF_ID = "cmx7xhmcc03yrkc2pxz7yqpik"
PDF_PATH = os.path.join(BASE, f"bountix_{BRIEF_ID}.pdf")
MD_PATH = os.path.join(BASE, f"bountix_{BRIEF_ID}.md")
CONTENT_PATH = os.path.join(BASE, f"content_{BRIEF_ID}.py")

spec = importlib.util.spec_from_file_location("report_content", CONTENT_PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
BLOCKS = mod.BLOCKS


def wc(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-\.\$/%]*", text))


def body_words():
    total = 0
    for kind, value in BLOCKS:
        if kind == "table":
            total += wc(value["caption"]) + sum(wc(h) for h in value["headers"])
            total += sum(wc(c) for row in value["rows"] for c in row)
        elif kind == "ref":
            continue
        elif kind in ("title", "subtitle", "meta", "h1", "h2", "p", "bullet", "callout", "small"):
            total += wc(value)
    return total


def ref_words():
    return sum(wc(v) for k, v in BLOCKS if k == "ref")


# ----------------------------------------------------------------------------
# Markdown companion
# ----------------------------------------------------------------------------

def md_table(table):
    lines = ["| " + " | ".join(table["headers"]) + " |",
             "| " + " | ".join("---" for _ in table["headers"]) + " |"]
    for row in table["rows"]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def build_markdown():
    out = []
    for kind, value in BLOCKS:
        if kind == "title":
            out.append(f"# {value}\n")
        elif kind == "subtitle":
            out.append(f"*{value}*\n")
        elif kind == "meta":
            out.append(f"*{value}*\n")
        elif kind == "rule":
            out.append("---\n")
        elif kind == "h1":
            out.append(f"\n## {value}\n")
        elif kind == "h2":
            out.append(f"### {value}\n")
        elif kind == "p":
            out.append(f"{value}\n")
        elif kind == "bullet":
            out.append(f"- {value}\n")
        elif kind == "callout":
            out.append(f"> {value}\n")
        elif kind == "small":
            out.append(f"*{value}*\n")
        elif kind == "ref":
            out.append(f"- {value}")
        elif kind == "table":
            out.append(f"**{value['caption']}**\n")
            out.append(md_table(value))
            out.append("")
    return "\n".join(out)


with open(MD_PATH, "w", encoding="utf-8") as f:
    f.write(build_markdown())

# ----------------------------------------------------------------------------
# PDF
# ----------------------------------------------------------------------------

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FONT_REG = "DejaVuSans"
FONT_BOLD = "DejaVuSans-Bold"
FONT_ITAL = "DejaVuSans-Oblique"
FONT_BI = "DejaVuSans-BoldOblique"

import subprocess  # noqa: E402

for name, path in [
    (FONT_REG, os.path.join(FONT_DIR, "DejaVuSans.ttf")),
    (FONT_BOLD, os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")),
    (FONT_ITAL, os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")),
    (FONT_BI, os.path.join(FONT_DIR, "DejaVuSans-BoldOblique.ttf")),
]:
    if not os.path.exists(path):
        raise SystemExit(f"Missing font: {path}")

from reportlab.pdfbase import pdfmetrics  # noqa: E402
from reportlab.pdfbase.ttfonts import TTFont  # noqa: E402

pdfmetrics.registerFont(TTFont(FONT_REG, os.path.join(FONT_DIR, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont(FONT_BOLD, os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont(FONT_ITAL, os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont(FONT_BI, os.path.join(FONT_DIR, "DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFontFamily(
    FONT_REG, normal=FONT_REG, bold=FONT_BOLD, italic=FONT_ITAL, boldItalic=FONT_BI
)

NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#0F6B6B")
LIGHT = colors.HexColor("#EEF3F6")
GRID = colors.HexColor("#B9C6CE")
GREY = colors.HexColor("#5A6672")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="ReportTitle", fontName=FONT_BOLD, fontSize=21, leading=25,
    textColor=NAVY, alignment=TA_LEFT, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="ReportSubtitle", fontName=FONT_REG, fontSize=11, leading=14,
    textColor=colors.HexColor("#33414F"), spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="ReportMeta", fontName=FONT_REG, fontSize=8, leading=10.5,
    textColor=GREY, spaceAfter=10,
))
styles.add(ParagraphStyle(
    name="H1X", fontName=FONT_BOLD, fontSize=14.5, leading=18,
    textColor=NAVY, spaceBefore=12, spaceAfter=6,
))
styles.add(ParagraphStyle(
    name="H2X", fontName=FONT_BOLD, fontSize=11.5, leading=14.5,
    textColor=TEAL, spaceBefore=9, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="BodyX", fontName=FONT_REG, fontSize=9.3, leading=12.2,
    alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=colors.HexColor("#1A242D"),
))
styles.add(ParagraphStyle(
    name="BulletX", parent=styles["BodyX"], leftIndent=12, bulletIndent=3,
    spaceAfter=4.5, bulletFontName=FONT_REG, bulletFontSize=9.3,
))
styles.add(ParagraphStyle(
    name="CalloutX", fontName=FONT_REG, fontSize=8.6, leading=11.2,
    leftIndent=8, rightIndent=8, backColor=colors.HexColor("#F3F7F8"),
    borderColor=GRID, borderWidth=0.6, borderPadding=7, spaceBefore=5, spaceAfter=8,
    textColor=colors.HexColor("#1A242D"),
))
styles.add(ParagraphStyle(
    name="SmallX", fontName=FONT_ITAL, fontSize=7.8, leading=10,
    textColor=GREY, spaceBefore=4, spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="RefX", fontName=FONT_REG, fontSize=8.2, leading=10.6,
    leftIndent=14, firstLineIndent=-14, spaceAfter=5.5,
    alignment=TA_LEFT, textColor=colors.HexColor("#1A242D"),
))
styles.add(ParagraphStyle(
    name="TableHead", fontName=FONT_BOLD, fontSize=7.6, leading=9.4,
    textColor=colors.white,
))
styles.add(ParagraphStyle(
    name="TableCell", fontName=FONT_REG, fontSize=7.2, leading=9.0,
    textColor=colors.HexColor("#1A242D"),
))
styles.add(ParagraphStyle(
    name="CaptionX", fontName=FONT_BOLD, fontSize=8.4, leading=10.8,
    textColor=NAVY, spaceBefore=7, spaceAfter=3,
))


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont(FONT_REG, 7.2)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, A4[1] - 13 * mm, "Subscription Fatigue Among Millennials and Gen Z")
    canvas.drawRightString(A4[0] - 18 * mm, A4[1] - 13 * mm, "Research report | 4 December 2026")
    canvas.setStrokeColor(GRID)
    canvas.setLineWidth(0.4)
    canvas.line(18 * mm, A4[1] - 15.5 * mm, A4[0] - 18 * mm, A4[1] - 15.5 * mm)
    canvas.setFont(FONT_REG, 7.2)
    canvas.drawCentredString(A4[0] / 2, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(
    PDF_PATH,
    pagesize=A4,
    leftMargin=18 * mm,
    rightMargin=18 * mm,
    topMargin=20 * mm,
    bottomMargin=17 * mm,
    title="Subscription Fatigue Among Millennials and Gen Z",
    author="Research report",
    subject="Global behavioural survey synthesis of digital-media and software subscriptions",
)
frame = Frame(
    doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main",
    leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
)
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=header_footer)])

story = []
ref_index = 0

for kind, value in BLOCKS:
    if kind == "title":
        story.append(Paragraph(value, styles["ReportTitle"]))
    elif kind == "subtitle":
        story.append(Paragraph(value, styles["ReportSubtitle"]))
    elif kind == "meta":
        story.append(Paragraph(value, styles["ReportMeta"]))
    elif kind == "rule":
        story.append(HRFlowable(width="100%", thickness=1.1, color=TEAL, spaceBefore=2, spaceAfter=8))
    elif kind == "h1":
        story.append(Paragraph(value, styles["H1X"]))
    elif kind == "h2":
        story.append(Paragraph(value, styles["H2X"]))
    elif kind == "p":
        story.append(Paragraph(value, styles["BodyX"]))
    elif kind == "bullet":
        story.append(Paragraph(value, styles["BulletX"], bulletText="•"))
    elif kind == "callout":
        story.append(Paragraph(value, styles["CalloutX"]))
    elif kind == "small":
        story.append(Paragraph(value, styles["SmallX"]))
    elif kind == "ref":
        ref_index += 1
        story.append(Paragraph(f"{ref_index}. {value}", styles["RefX"]))
    elif kind == "table":
        caption = Paragraph(value["caption"], styles["CaptionX"])
        available = doc.width
        total_w = sum(value["widths"])
        col_widths = [w * available / total_w for w in value["widths"]]
        data = [[Paragraph(h, styles["TableHead"]) for h in value["headers"]]]
        for row in value["rows"]:
            data.append([Paragraph(c, styles["TableCell"]) for c in row])
        table = Table(data, colWidths=col_widths, repeatRows=1, splitByRow=1)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("GRID", (0, 0), (-1, -1), 0.4, GRID),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ]))
        story.append(KeepTogether([caption, table, Spacer(1, 4)]))

doc.build(story)

# ----------------------------------------------------------------------------
# Verification
# ----------------------------------------------------------------------------

from pypdf import PdfReader  # noqa: E402

reader = PdfReader(PDF_PATH)
pages = len(reader.pages)
text = "\n".join((page.extract_text() or "") for page in reader.pages)
pdf_words = len(re.findall(r"\S+", text))

placeholders = ["TODO", "TBD", "Lorem ipsum", "[insert", "PLACEHOLDER", "XXX"]
found = [p for p in placeholders if p.lower() in text.lower()]
print(f"PDF: {PDF_PATH}")
print(f"pages: {pages}")
print(f"pdf whitespace tokens: {pdf_words}")
print(f"body words (excl refs, incl tables): {body_words()}")
print(f"reference words: {ref_words()}")
print(f"total source words (body+refs): {body_words() + ref_words()}")
print(f"placeholder hits: {found}")
print(f"chars: {len(text)}")
print(f"first 120: {text[:120]!r}")
print(f"last 160: {text[-160:]!r}")
print(f"markdown: {MD_PATH}")