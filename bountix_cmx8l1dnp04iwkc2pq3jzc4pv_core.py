#!/usr/bin/env python3
"""Build the Bountix research report PDF with ReportLab (remote/gig mental health)."""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, NextPageTemplate, KeepTogether, ListFlowable, ListItem
)
from reportlab.platypus.tableofcontents import TableOfContents

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8l1dnp04iwkc2pq3jzc4pv.pdf"
NAVY = colors.HexColor("#14213D")
TEAL = colors.HexColor("#0F6E6E")
LIGHT = colors.HexColor("#E8EEF2")
LIGHT2 = colors.HexColor("#F5F7F9")
GREY = colors.HexColor("#5B6570")
RULE = colors.HexColor("#C9D2D9")

PAGE_W, PAGE_H = letter
LM = RM = 0.72 * inch
TM = 0.92 * inch
BM = 0.82 * inch
CONTENT_W = PAGE_W - LM - RM


def styles():
    ss = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold",
                               fontSize=27, leading=31, textColor=NAVY, alignment=TA_LEFT,
                               spaceAfter=10)
    s["subtitle"] = ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica",
                                  fontSize=13.2, leading=17, textColor=TEAL, alignment=TA_LEFT,
                                  spaceAfter=8)
    s["covermeta"] = ParagraphStyle("covermeta", parent=ss["Normal"], fontName="Helvetica",
                                   fontSize=9.5, leading=14, textColor=colors.HexColor("#2B3440"))
    s["h1"] = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                            fontSize=17, leading=20.5, textColor=NAVY, spaceBefore=16,
                            spaceAfter=7, keepWithNext=1)
    s["h2"] = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold",
                            fontSize=12.6, leading=15.5, textColor=TEAL, spaceBefore=11,
                            spaceAfter=4, keepWithNext=1)
    s["h3"] = ParagraphStyle("h3", parent=ss["Heading3"], fontName="Helvetica-Bold",
                            fontSize=10.4, leading=13, textColor=colors.HexColor("#24313F"),
                            spaceBefore=8, spaceAfter=3, keepWithNext=1)
    s["body"] = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica",
                              fontSize=9.35, leading=12.9, alignment=TA_JUSTIFY,
                              spaceAfter=5.5, textColor=colors.HexColor("#1C252E"))
    s["bodyc"] = ParagraphStyle("bodyc", parent=s["body"], alignment=TA_LEFT)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=13, bulletIndent=4,
                                spaceAfter=3.2)
    s["small"] = ParagraphStyle("small", parent=s["body"], fontSize=8.1, leading=10.6,
                               textColor=GREY, alignment=TA_LEFT, spaceAfter=3)
    s["caption"] = ParagraphStyle("caption", parent=s["body"], fontSize=8.0, leading=10.2,
                                 textColor=GREY, alignment=TA_LEFT, spaceBefore=2, spaceAfter=8)
    s["tc"] = ParagraphStyle("tc", parent=s["body"], fontSize=7.7, leading=9.7,
                            alignment=TA_LEFT, spaceAfter=0)
    s["tcb"] = ParagraphStyle("tcb", parent=s["tc"], fontName="Helvetica-Bold",
                             textColor=colors.white)
    s["tch"] = ParagraphStyle("tch", parent=s["tc"], fontName="Helvetica-Bold",
                             textColor=colors.white, fontSize=7.9)
    s["toc1"] = ParagraphStyle("toc1", parent=s["body"], fontSize=10, leading=15,
                              textColor=NAVY, fontName="Helvetica-Bold", spaceAfter=1)
    s["toc2"] = ParagraphStyle("toc2", parent=s["body"], fontSize=9, leading=13,
                              leftIndent=16, textColor=colors.HexColor("#2B3440"))
    s["ref"] = ParagraphStyle("ref", parent=s["body"], fontSize=8.15, leading=10.8,
                             leftIndent=20, firstLineIndent=-20, alignment=TA_LEFT,
                             spaceAfter=4.5, textColor=colors.HexColor("#1C252E"))
    s["model"] = ParagraphStyle("model", parent=s["body"], fontSize=9.2, leading=12.6,
                               spaceAfter=4)
    return s


def make_styles():
    return styles()


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.6)
    canvas.line(LM, PAGE_H - 0.68 * inch, PAGE_W - RM, PAGE_H - 0.68 * inch)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(GREY)
    canvas.drawString(LM, PAGE_H - 0.60 * inch,
                     "Mental-Health Support for Remote and Gig Workers: A Global Comparative Review")
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 0.60 * inch, "Bountix research report")
    canvas.line(LM, 0.66 * inch, PAGE_W - RM, 0.66 * inch)
    canvas.drawString(LM, 0.48 * inch, "Prepared 4 December 2026")
    canvas.drawCentredString(PAGE_W / 2.0, 0.48 * inch, "Page %d" % doc.page)
    canvas.drawRightString(PAGE_W - RM, 0.48 * inch, "Confidential working paper")
    canvas.restoreState()


def title_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H - 2.55 * inch, PAGE_W, 2.55 * inch, stroke=0, fill=1)
    canvas.setFillColor(TEAL)
    canvas.rect(0, PAGE_H - 2.68 * inch, PAGE_W, 0.13 * inch, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 10.5)
    canvas.drawString(LM, PAGE_H - 0.82 * inch, "BOUNTIX  /  RESEARCH SERIES")
    canvas.setFont("Helvetica", 9)
    canvas.drawString(LM, PAGE_H - 1.02 * inch, "Report 2026-12  |  Evidence review")
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 20)
    canvas.drawString(LM, PAGE_H - 1.58 * inch, "Mental-Health Support for")
    canvas.setFont("Helvetica", 14.5)
    canvas.drawString(LM, PAGE_H - 1.86 * inch, "Isolated Remote Workers and")
    canvas.drawString(LM, PAGE_H - 2.10 * inch, "Gig-Economy Participants, Globally")
    # lower block
    y = 5.05 * inch
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica-Bold", 15)
    canvas.drawString(LM, y, "A cited, evidence-graded review of seven implemented models for")
    canvas.drawString(LM, y - 17, "geographically dispersed and platform-based workers, and what")
    canvas.drawString(LM, y - 34, "their evaluations do and do not show")
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.8)
    canvas.line(LM, y - 44, PAGE_W - RM, y - 44)
    rows = [
        ("Subject", "Statutory surveillance, employer assistance, platform-embedded care and digital or community support"),
        ("Coverage", "Japan, United States/EAP, China, United Kingdom, Singapore and Indonesia (evidence base)"),
        ("Cases", "Seven implemented models across public, employer, platform and digital delivery routes"),
        ("Evidence", "17 named public sources; four-tier grading; estimates labelled; no proprietary data"),
        ("Report type", "Research report with design typology, annotated catalog, findings table and cross-market implications"),
        ("Status", "Complete deliverable. Not submitted to Bountix."),
    ]
    yy = y - 62
    for k, v in rows:
        canvas.setFillColor(TEAL)
        canvas.setFont("Helvetica-Bold", 8.2)
        canvas.drawString(LM, yy, k.upper())
        canvas.setFillColor(colors.HexColor("#1C252E"))
        canvas.setFont("Helvetica", 8.6)
        canvas.drawString(LM + 1.45 * inch, yy, v)
        yy -= 20
    canvas.setFillColor(GREY)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(LM, 1.15 * inch,
                     "Prepared by: research desk  |  Report language: English  |  Date: 4 December 2026")
    canvas.drawString(LM, 0.98 * inch,
                     "Every figure is attributed to a named source and date; derived arithmetic is labelled an estimate.")
    canvas.drawString(LM, 0.84 * inch,
                     "No credentialed, proprietary or non-public data were used. Sources are listed in full at the end.")
    canvas.restoreState()


class Doc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            text = flowable.getPlainText()
            if style == "h1":
                self.notify("TOCEntry", (0, text, self.page))


def build(story, out=OUT):
    doc = Doc(out, pagesize=letter, leftMargin=LM, rightMargin=RM,
              topMargin=TM, bottomMargin=BM,
              title="Mental-Health Support for Isolated Remote Workers and Gig-Economy Participants",
              author="Research desk", subject="Global comparative research report")
    frame = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="body",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    title_frame = Frame(LM, BM, CONTENT_W, PAGE_H - TM - BM, id="title",
                       leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="Title", frames=[title_frame], onPage=title_page),
        PageTemplate(id="Body", frames=[frame], onPage=header_footer),
    ])
    doc.build(story)
    return out