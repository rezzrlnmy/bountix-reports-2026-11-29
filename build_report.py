#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Bountix research-report PDF on the global TIC sector (reportlab 5.1.0)."""
import os
import re
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas as _canvas

sys.path.insert(0, "/root/.hermes/cache/scratch/bountix-reports")
from content_1 import SECTIONS as C1
from content_2 import SECTIONS as C2
from content_3 import SECTIONS as C3
# ---- content source lists (content files define 'SECTIONS' under aliases C1/C2/C3)
SECTIONS = C1 + C2 + C3
# Normalize the 4-tuple 'TABLE' entries used in the content files
NORMALIZED = []
for item in SECTIONS:
    if item[0] == "TABLE" and len(item) == 4:
        spec, pkind, ptext = item[1], item[2], item[3]
        NORMALIZED.append(("TABLE", spec))
        if pkind == "P" and ptext:
            NORMALIZED.append(("P", ptext))
    else:
        NORMALIZED.append(item)
SECTIONS = NORMALIZED

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx5q6oss030gkc2p55uj6t4y.pdf"

# ---------- word counting ----------
def count_words(text):
    return len(re.findall(r"\S+", text))

TOTAL = 0
def tally(item):
    global TOTAL
    kind, payload = item
    if kind == "P":
        TOTAL += count_words(payload)
    elif kind == "TABLE":
        t = payload
        TOTAL += count_words(t.get("caption", ""))
        TOTAL += count_words(" ".join(t.get("header", [])))
        for row in t.get("rows", []):
            TOTAL += count_words(" ".join(str(c) for c in row))
    elif kind in ("H1", "H2", "H3", "APPENDIX"):
        TOTAL += count_words(payload)

for item in SECTIONS:
    tally(item)

# ---------- styles ----------
NAVY  = colors.HexColor("#1F3864")
BLUE  = colors.HexColor("#2E5496")
GREY  = colors.HexColor("#595959")
LIGHT = colors.HexColor("#D9E2F3")

st_title   = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=NAVY, alignment=TA_CENTER)
st_sub     = ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=BLUE, alignment=TA_CENTER)
st_meta    = ParagraphStyle("meta", fontName="Helvetica", fontSize=10, leading=14, textColor=GREY, alignment=TA_CENTER)
st_h1      = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=8)
st_toc_title = ParagraphStyle("toc_title", fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=NAVY, spaceBefore=14, spaceAfter=8)
st_h2      = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=BLUE, spaceBefore=10, spaceAfter=5)
st_h3      = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=10.5, leading=13, textColor=GREY, spaceBefore=8, spaceAfter=4)
st_body    = ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.2, alignment=TA_JUSTIFY, spaceAfter=6)
st_bullet  = ParagraphStyle("bullet", parent=st_body, leftIndent=14, bulletIndent=4, spaceAfter=4)
st_note    = ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=8, leading=10.5, textColor=GREY, spaceAfter=6)
st_caption = ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=NAVY, spaceBefore=6, spaceAfter=3)
st_tblcell = ParagraphStyle("tc", fontName="Helvetica", fontSize=8.3, leading=10.5)
st_tblcell_b = ParagraphStyle("tcb", parent=st_tblcell, fontName="Helvetica-Bold")
st_tblhead = ParagraphStyle("th", parent=st_tblcell, fontName="Helvetica-Bold", textColor=colors.white)

def P(text):
    return Paragraph(text, st_body)

def B(text):
    return Paragraph(text, st_bullet, bulletText="\u2022")

def H1(text):
    return Paragraph(text, st_h1, anchorText=text)

def H2(text):
    return Paragraph(text, st_h2, anchorText=text)

def H3(text):
    return Paragraph(text, st_h3, anchorText=text)

def NOTE(text):
    return Paragraph(text, st_note)

def make_table(spec):
    caption = Paragraph(spec["caption"], st_caption)
    header = [Paragraph(h, st_tblhead) for h in spec["header"]]
    rows = []
    for r in spec["rows"]:
        rows.append([Paragraph(str(c), st_tblcell) for c in r])
    t = Table([header] + rows, colWidths=spec["widths"], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B7C4D9")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F6FB")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return [caption, t]

# ---------- page furniture ----------
def cover_page(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, A4[1] - 26*mm, A4[0], 26*mm, stroke=0, fill=1)
    canv.setFillColor(BLUE)
    canv.rect(0, A4[1] - 30*mm, A4[0], 4*mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica", 8)
    canv.drawCentredString(A4[0]/2, A4[1] - 12*mm, "BOUNTIX BOUNTY PROGRAMME  \u2022  RESEARCH REPORT  \u2022  DRAFT FOR INTERNAL REVIEW")
    canv.restoreState()

def body_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(NAVY); canv.setLineWidth(0.6)
    canv.line(22*mm, A4[1] - 14*mm, A4[0] - 22*mm, A4[1] - 14*mm)
    canv.setFont("Helvetica", 7.5); canv.setFillColor(GREY)
    canv.drawString(22*mm, A4[1] - 12*mm, "Global independent testing, inspection and certification sector \u2014 competitive dynamics and consolidation")
    canv.drawRightString(A4[0] - 22*mm, A4[1] - 12*mm, "Report ID: bounty-cmx5q6oss030gkc2p55uj6t4y")
    canv.setStrokeColor(colors.HexColor("#AAAAAA")); canv.setLineWidth(0.4)
    canv.line(22*mm, 14*mm, A4[0] - 22*mm, 14*mm)
    canv.setFont("Helvetica", 7.5); canv.setFillColor(GREY)
    canv.drawString(22*mm, 9*mm, "Prepared for: Bountix Bounty Programme")
    canv.restoreState()

class NumberedCanvas(_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []
    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()
    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            if self._pageNumber > 1:
                self.drawRightString(A4[0] - 22*mm, 9*mm, "Page %d of %d" % (self._pageNumber, total))
            super().showPage()
        super().save()

# ---------- doc ----------
class ReportDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            sn = flowable.style.name
            if sn == "h1":
                self.notify("TOCEntry", (0, flowable.getPlainText(), self.page))
            elif sn == "h2":
                self.notify("TOCEntry", (1, flowable.getPlainText(), self.page))

story = []
story.append(NextPageTemplate("Body"))
story.append(PageBreak())
# --- cover ---
story.append(Spacer(1, 60*mm))
story.append(Paragraph("Research Report on the Global Independent Testing-and-Certification (TIC) Sector", st_title))
story.append(Spacer(1, 4*mm))
story.append(Paragraph("Competitive Dynamics and Consolidation Trends, 2019\u20132025", st_sub))
story.append(Spacer(1, 12*mm))
story.append(Paragraph("Report ID: bounty-cmx5q6oss030gkc2p55uj6t4y", st_meta))
story.append(Paragraph("Order ID: cmx5q6oss030gkc2p55uj6t4y  |  Bounty ID: cmx5ihy0306kc2pckjwwq8z", st_meta))
story.append(Paragraph("Prepared for: Bountix Bounty Programme", st_meta))
story.append(Paragraph("Prepared by: Hermes Research (verified, 2 December 2026)", st_meta))
story.append(Paragraph("Word count (report body): see verification log", st_meta))
story.append(Paragraph("Status: DRAFT for internal review \u2014 not for submission to Bountix. No funds were spent.", st_meta))
story.append(PageBreak())
# --- contents ---
toc = TableOfContents()
toc.levelStyles = [
    ParagraphStyle("toc0", fontName="Helvetica-Bold", fontSize=10, leading=15, textColor=NAVY),
    ParagraphStyle("toc1", fontName="Helvetica", fontSize=9, leading=13, textColor=GREY),
]
story.append(Paragraph("Contents", st_toc_title))
story.append(Spacer(1, 3*mm))
story.append(toc)
story.append(PageBreak())
# --- body ---
for item in SECTIONS:
    kind, payload = item
    if kind == "H1":
        story.append(Paragraph(payload, st_h1))
        story.append(Spacer(1, 2*mm))
    elif kind == "H2":
        story.append(Paragraph(payload, st_h2))
        story.append(Spacer(1, 1.5*mm))
    elif kind == "H3":
        story.append(Paragraph(payload, st_h3))
        story.append(Spacer(1, 1.5*mm))
    elif kind == "P":
        story.append(Paragraph(payload, st_body))
    elif kind == "BULLET":
        story.append(Paragraph(payload, st_bullet, bulletText="\u2022"))
    elif kind == "TABLE":
        story.extend(make_table(payload))
    elif kind == "NOTE":
        story.append(Paragraph(payload, st_note))
    elif kind == "APPENDIX":
        story.append(Paragraph(payload, st_h1))
        story.append(Spacer(1, 2*mm))

doc = ReportDoc(OUT, pagesize=A4,
                leftMargin=22*mm, rightMargin=22*mm, topMargin=26*mm, bottomMargin=22*mm,
                title="Bountix Research Report - Global TIC Sector",
                author="Hermes Research")
doc.addPageTemplates([
    PageTemplate(id="Cover", frames=[Frame(0, 0, A4[0], A4[1], id="cover")], onPage=cover_page),
    PageTemplate(id="Body", frames=[Frame(22*mm, 22*mm, A4[0]-44*mm, A4[1]-48*mm, id="body")], onPage=body_page),
])
doc.multiBuild(story, canvasmaker=NumberedCanvas)

# ---------- verification ----------
from pypdf import PdfReader
r = PdfReader(OUT)
pages = len(r.pages)
size = os.path.getsize(OUT)
print("WORD_COUNT_TOTAL:", TOTAL)
print("PAGES:", pages, " FILE_SIZE_BYTES:", size, " KB:", round(size/1024, 1))
print("PDF_WRITTEN:", OUT)
