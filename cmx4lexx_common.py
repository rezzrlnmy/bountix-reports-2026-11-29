"""Shared reportlab setup for the carbon-offset credibility report."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate, HRFlowable,
)

PAGE_W, PAGE_H = A4
LM = RM = 1.7 * cm
TM = 2.1 * cm
BM = 1.9 * cm
FRAME_W = PAGE_W - LM - RM

NAVY = colors.HexColor("#12324f")
TEAL = colors.HexColor("#0f766e")
LIGHT = colors.HexColor("#eef4f7")
LIGHT2 = colors.HexColor("#f7fafb")
GREY = colors.HexColor("#5b6770")
RULE = colors.HexColor("#c9d6dd")


def make_styles():
    ss = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle(
        "title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=27,
        leading=32, textColor=NAVY, alignment=TA_LEFT, spaceAfter=10,
    )
    s["subtitle"] = ParagraphStyle(
        "subtitle", parent=ss["Normal"], fontName="Helvetica", fontSize=14,
        leading=19, textColor=TEAL, alignment=TA_LEFT, spaceAfter=14,
    )
    s["cover_meta"] = ParagraphStyle(
        "cover_meta", parent=ss["Normal"], fontName="Helvetica", fontSize=10.5,
        leading=16, textColor=colors.HexColor("#263238"),
    )
    s["cover_small"] = ParagraphStyle(
        "cover_small", parent=ss["Normal"], fontName="Helvetica", fontSize=8.5,
        leading=12.5, textColor=GREY,
    )
    s["h1"] = ParagraphStyle(
        "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=17,
        leading=21, textColor=NAVY, spaceBefore=16, spaceAfter=8, keepWithNext=1,
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12.5,
        leading=16, textColor=TEAL, spaceBefore=11, spaceAfter=5, keepWithNext=1,
    )
    s["h3"] = ParagraphStyle(
        "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=10.8,
        leading=14, textColor=colors.HexColor("#1d4b66"), spaceBefore=8,
        spaceAfter=4, keepWithNext=1,
    )
    s["body"] = ParagraphStyle(
        "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
        leading=13.6, alignment=TA_JUSTIFY, spaceAfter=6.5,
    )
    s["body_tight"] = ParagraphStyle(
        "body_tight", parent=s["body"], spaceAfter=3.5,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", parent=s["body"], leftIndent=11, bulletIndent=3,
        spaceAfter=3.2, alignment=TA_JUSTIFY,
    )
    s["quote"] = ParagraphStyle(
        "quote", parent=s["body"], leftIndent=14, rightIndent=10,
        fontName="Helvetica-Oblique", textColor=colors.HexColor("#33424b"),
        spaceBefore=4, spaceAfter=7,
    )
    s["caption"] = ParagraphStyle(
        "caption", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=8,
        leading=10.5, textColor=GREY, spaceBefore=3, spaceAfter=9,
    )
    s["table_cell"] = ParagraphStyle(
        "table_cell", parent=ss["Normal"], fontName="Helvetica", fontSize=7.1,
        leading=8.8, alignment=TA_LEFT,
    )
    s["table_head"] = ParagraphStyle(
        "table_head", parent=s["table_cell"], fontName="Helvetica-Bold",
        textColor=colors.white, fontSize=7.3, leading=9,
    )
    s["source"] = ParagraphStyle(
        "source", parent=ss["Normal"], fontName="Helvetica", fontSize=8.4,
        leading=11.2, alignment=TA_LEFT, spaceAfter=4.5, leftIndent=13,
        firstLineIndent=-13,
    )
    s["small"] = ParagraphStyle(
        "small", parent=ss["Normal"], fontName="Helvetica", fontSize=8,
        leading=10.5, textColor=GREY,
    )
    s["kpi_num"] = ParagraphStyle(
        "kpi_num", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=17,
        leading=19, textColor=NAVY, alignment=TA_CENTER,
    )
    s["kpi_lab"] = ParagraphStyle(
        "kpi_lab", parent=ss["Normal"], fontName="Helvetica", fontSize=7.4,
        leading=9.2, textColor=GREY, alignment=TA_CENTER,
    )
    return s


def P(text, style="body"):
    return Paragraph(text, STYLES[style])


def B(text):
    return Paragraph(text, STYLES["bullet"], bulletText="•")


def H1(text):
    return Paragraph(text, STYLES["h1"])


def H2(text):
    return Paragraph(text, STYLES["h2"])


def H3(text):
    return Paragraph(text, STYLES["h3"])


def CAP(text):
    return Paragraph(text, STYLES["caption"])


def SP(h=6):
    return Spacer(1, h)


def rule():
    return HRFlowable(width="100%", thickness=0.7, color=RULE, spaceBefore=2, spaceAfter=8)


def make_table(data, widths, header=True, repeat=1):
    t = Table(data, colWidths=widths, repeatRows=repeat if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
    ]
    if header:
        cmds += [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT2]),
        ]
    else:
        cmds.append(("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT2]))
    t.setStyle(TableStyle(cmds))
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(LM, PAGE_H - TM + 1.1 * cm, PAGE_W - RM, PAGE_H - TM + 1.1 * cm)
    canvas.setFont("Helvetica", 7.2)
    canvas.setFillColor(GREY)
    canvas.drawString(LM, PAGE_H - TM + 1.35 * cm,
                      "Carbon-offset credibility and consumer trust gaps in European e-commerce")
    canvas.drawRightString(PAGE_W - RM, PAGE_H - TM + 1.35 * cm,
                          "Research report | December 2026")
    canvas.line(LM, BM - 0.7 * cm, PAGE_W - RM, BM - 0.7 * cm)
    canvas.drawString(LM, BM - 1.25 * cm,
                     "Bountix job cmx4lexx50235kc2pf0jhain9")
    canvas.drawRightString(PAGE_W - RM, BM - 1.25 * cm, "Page %d" % doc.page)
    canvas.restoreState()


def title_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H - 5.2 * cm, PAGE_W, 5.2 * cm, stroke=0, fill=1)
    canvas.setFillColor(TEAL)
    canvas.rect(0, PAGE_H - 5.45 * cm, PAGE_W, 0.25 * cm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(LM, PAGE_H - 2.15 * cm, "RESEARCH REPORT")
    canvas.setFont("Helvetica", 9)
    canvas.drawString(LM, PAGE_H - 2.65 * cm,
                     "Evidence review, programme comparison and consumer-trust assessment")
    canvas.setFillColor(colors.HexColor("#dbe7ec"))
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(LM, PAGE_H - 3.35 * cm,
                     "Scope: European online retail, 2021-2026 | Published 3 December 2026")
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(LM, 2.55 * cm,
                     "Prepared for Bountix | Job cmx4lexx50235kc2pf0jhain9")
    canvas.drawRightString(PAGE_W - RM, 2.55 * cm, "Page 1")
    canvas.restoreState()


def build_doc(path):
    doc = BaseDocTemplate(
        path, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM,
        bottomMargin=BM, title="Carbon-offset programme credibility and consumer trust gaps in European e-commerce",
        author="Independent research report", subject="Carbon offsets, e-commerce, consumer trust, EU regulation",
    )
    frame = Frame(LM, BM, FRAME_W, PAGE_H - TM - BM, id="main",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="title", frames=[frame], onPage=title_page),
        PageTemplate(id="body", frames=[frame], onPage=header_footer),
    ])
    return doc


STYLES = make_styles()