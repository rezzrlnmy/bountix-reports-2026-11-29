"""Builder for the CSA scalability research report (bounty cmx4lf6iq023lkc2pv11ebdze)."""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate, CondPageBreak,
)
from reportlab.platypus.tableofcontents import TableOfContents

import content_cmx4lf6iq023lkc2pv11ebdze_a as content_a
import content_cmx4lf6iq023lkc2pv11ebdze_b as content_b
import content_cmx4lf6iq023lkc2pv11ebdze_c as content_c
import content_cmx4lf6iq023lkc2pv11ebdze_d as content_d
import content_cmx4lf6iq023lkc2pv11ebdze_e as content_e

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4lf6iq023lkc2pv11ebdze.pdf"

NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#0f6f6c")
SAND = colors.HexColor("#f2ede4")
LIGHT = colors.HexColor("#e8eef2")
GREY = colors.HexColor("#4a5560")

ss = getSampleStyleSheet()

body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.7,
    leading=13.6, alignment=TA_JUSTIFY, spaceAfter=6.5, textColor=colors.HexColor("#1b2430"),
)
body_small = ParagraphStyle("body_small", parent=body, fontSize=8.8, leading=12.2, spaceAfter=4)
h1 = ParagraphStyle(
    "h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=19, leading=23,
    textColor=NAVY, spaceBefore=14, spaceAfter=9, keepWithNext=1,
)
h2 = ParagraphStyle(
    "h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13.4, leading=17,
    textColor=TEAL, spaceBefore=11, spaceAfter=5, keepWithNext=1,
)
h3 = ParagraphStyle(
    "h3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=11, leading=14,
    textColor=NAVY, spaceBefore=8, spaceAfter=4, keepWithNext=1,
)
bullet = ParagraphStyle(
    "bullet", parent=body, leftIndent=12, bulletIndent=3, spaceAfter=3.5,
    alignment=TA_LEFT,
)
num = ParagraphStyle(
    "num", parent=body, leftIndent=15, firstLineIndent=-15, spaceAfter=4,
    alignment=TA_LEFT,
)
title = ParagraphStyle(
    "title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=27, leading=31,
    textColor=colors.white, alignment=TA_LEFT, spaceAfter=0,
)
subtitle = ParagraphStyle(
    "subtitle", parent=body, fontName="Helvetica", fontSize=12.6, leading=17,
    textColor=colors.HexColor("#dfe8ee"), alignment=TA_LEFT, spaceAfter=0,
)
kicker = ParagraphStyle(
    "kicker", parent=body, fontName="Helvetica-Bold", fontSize=8.6, leading=11,
    textColor=colors.HexColor("#9fc7c4"), alignment=TA_LEFT, spaceAfter=4,
)
cover_meta = ParagraphStyle(
    "cover_meta", parent=body, fontSize=9.2, leading=13.5, textColor=colors.HexColor("#26313c"),
    alignment=TA_LEFT, spaceAfter=3,
)
callout_title = ParagraphStyle(
    "callout_title", parent=body, fontName="Helvetica-Bold", fontSize=10, leading=13,
    textColor=NAVY, spaceAfter=3,
)
callout_body = ParagraphStyle(
    "callout_body", parent=body, fontSize=9.1, leading=12.6, spaceAfter=0,
    alignment=TA_LEFT,
)
toc_style = ParagraphStyle("toc", parent=body, fontSize=9.6, leading=14, alignment=TA_LEFT, spaceAfter=2)
ref_style = ParagraphStyle(
    "ref", parent=body, fontSize=8.7, leading=11.6, alignment=TA_LEFT, spaceAfter=3.5,
)
caption = ParagraphStyle(
    "caption", parent=body, fontSize=8.4, leading=11, textColor=GREY,
    alignment=TA_LEFT, spaceBefore=2, spaceAfter=9,
)


def P(t, s=body):
    return Paragraph(t, s)


def B(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def N(i, t):
    return Paragraph(f"<b>{i}.</b>&nbsp;&nbsp;{t}", num)


def C(title_text, text):
    inner = [
        Paragraph(title_text, callout_title),
        Paragraph(text, callout_body),
    ]
    t = Table([[inner]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([Spacer(1, 4), t, Spacer(1, 8)])


def TBL(caption_text, header, rows, widths, font=8.0, header_bg=NAVY, zebra=True):
    data = [[Paragraph(h, ParagraphStyle(
        "th", parent=body, fontSize=font, leading=font + 2.2, textColor=colors.white,
        alignment=TA_LEFT, spaceAfter=0,
    )) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), ParagraphStyle(
            "td", parent=body, fontSize=font, leading=font + 2.2, alignment=TA_LEFT, spaceAfter=0,
        )) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c4cc")),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f4f7f8")))
    t.setStyle(TableStyle(style))
    return [Spacer(1, 5), Paragraph(caption_text, caption), t, Spacer(1, 8)]


class Doc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                leftMargin=20 * mm, rightMargin=20 * mm,
                                topMargin=20 * mm, bottomMargin=18 * mm, **kw)
        frame = Frame(20 * mm, 18 * mm, 170 * mm, 262 * mm, id="normal")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover_page),
            PageTemplate(id="body", frames=[frame], onPage=self.body_page),
        ])

    def cover_page(self, canv, doc):
        canv.saveState()
        canv.setFillColor(NAVY)
        canv.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        canv.setFillColor(TEAL)
        canv.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, fill=1, stroke=0)
        canv.setFillColor(colors.HexColor("#0b2238"))
        canv.rect(0, 0, A4[0], 42 * mm, fill=1, stroke=0)
        canv.restoreState()

    def body_page(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(colors.HexColor("#c9d2d8"))
        canv.setLineWidth(0.5)
        canv.line(20 * mm, 272 * mm, 190 * mm, 272 * mm)
        canv.setFont("Helvetica", 7.6)
        canv.setFillColor(GREY)
        canv.drawString(20 * mm, 276 * mm, "CSA scalability in high-income urban and suburban markets")
        canv.drawRightString(190 * mm, 276 * mm, "Research report | December 2026")
        canv.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
        canv.drawString(20 * mm, 11 * mm, "Bountix research report | cmx4lf6iq023lkc2pv11ebdze")
        canv.drawRightString(190 * mm, 11 * mm, f"Page {doc.page}")
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == "h1":
                self.notify("TOCEntry", (0, flowable.getPlainText(), self.page))
            elif style == "h2":
                self.notify("TOCEntry", (1, flowable.getPlainText(), self.page))


def cover_story():
    story = []
    story.append(Spacer(1, 52 * mm))
    story.append(P("BOUNTIX RESEARCH REPORT", kicker))
    story.append(P("Scalability challenges of community-supported agriculture models in high-income urban and suburban markets", title))
    story.append(Spacer(1, 6 * mm))
    story.append(P(
        "An evidence review of demand, supply and hybrid scaling experiments in North America, Western Europe, "
        "Australia and New Zealand, with an original scaling-readiness framework and a prioritised roadmap for operators.",
        subtitle))
    story.append(Spacer(1, 34 * mm))
    meta = [
        ["Report type", "Long-form research report (7,000\u201310,000 words)"],
        ["Evidence window", "2017\u20132026, with foundational benchmarks where noted"],
        ["Regions", "North America, Western Europe, Australia, New Zealand"],
        ["Sources", f"{len(content_e.SOURCES)} named sources, including peer-reviewed studies, official statistics and operator disclosures"],
        ["Framework", "CSA Scaling-Readiness Framework (six dimensions, five-point scale)"],
        ["Status", "Final for submission"],
    ]
    mt = Table([[Paragraph(f"<b>{a}</b>", cover_meta), Paragraph(b, cover_meta)] for a, b in meta],
               colWidths=[42 * mm, 120 * mm])
    mt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#33506b")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(mt)
    story.append(Spacer(1, 10 * mm))
    story.append(P(
        "Prepared by the research desk. This report synthesises publicly available evidence; it is not investment, legal "
        "or agronomic advice. Estimates are labelled as estimates and every figure is attributed to a named source.",
        ParagraphStyle("disc", parent=body, fontSize=8.2, leading=11.4, textColor=colors.HexColor("#a9b6c0"),
                       alignment=TA_LEFT, spaceAfter=0)))
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())
    return story


def toc_story():
    rows = [
        "Executive summary",
        "1. Framing the scalability question",
        "2. Scope, method and evidence base",
        "3. The scale baseline and the measurement problem",
        "4. Demand-side analysis",
        "5. Supply-side analysis",
        "6. Scaling experiments: what the cases show",
        "7. A scaling-readiness framework",
        "8. A prioritised roadmap for operators",
        "9. Limitations and research gaps",
        "10. Conclusion",
        "Sources",
    ]
    data = [[Paragraph(a, ParagraphStyle("toc_a", parent=body, fontSize=9.6, leading=14))] for a in rows]
    t = Table(data, colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#d5dce1")),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return [P("Contents", h1), Spacer(1, 6), t, PageBreak()]


def flatten(items):
    out = []
    for item in items:
        if isinstance(item, list):
            out.extend(flatten(item))
        else:
            out.append(item)
    return out


DROP = {
    'content_cmx4lf6iq023lkc2pv11ebdze_a': {8, 12, 19, 27, 30},
    'content_cmx4lf6iq023lkc2pv11ebdze_b': {9, 12, 15, 24, 27, 33, 34},
    'content_cmx4lf6iq023lkc2pv11ebdze_c': {4, 11, 18, 19},
    'content_cmx4lf6iq023lkc2pv11ebdze_d': {6, 17, 21},
    'content_cmx4lf6iq023lkc2pv11ebdze_e': {7},
}


def build():
    doc = Doc(OUT)
    story = []
    story += cover_story()
    story += toc_story()
    for mod in (content_a, content_b, content_c, content_d, content_e):
        name = mod.__name__
        keep = [i for i, b in enumerate(mod.BLOCKS) if i not in DROP.get(name, set())]
        story += flatten([mod.BLOCKS[i] for i in keep])
    doc.multiBuild(story)
    from pypdf import PdfReader, PdfWriter
    rd = PdfReader(OUT)
    wr = PdfWriter()
    for pg in rd.pages:
        wr.add_page(pg)
    wr.add_metadata({
        "/Title": "Scalability challenges of community-supported agriculture models in high-income urban and suburban markets",
        "/Author": "Bountix research report",
        "/Subject": "Demand-side, supply-side and hybrid scaling evidence with a scaling-readiness framework",
        "/Creator": "reportlab",
    })
    with open(OUT, "wb") as f:
        wr.write(f)


if __name__ == "__main__":
    build()