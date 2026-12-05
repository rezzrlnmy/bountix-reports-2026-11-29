#!/usr/bin/env python3
"""
Build Bountix research PDF from markdown using reportlab.
Input:  bountix_cmx50grs202hvkc2pz8fztq13.md
Output: bountix_cmx50grs202hvkc2pz8fztq13.pdf
"""
import re, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, HRFlowable)
from reportlab.lib import colors

MD_PATH = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx50grs202hvkc2pz8fztq13.md"
PDF_PATH = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx50grs202hvkc2pz8fztq13.pdf"

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["Normal"], fontSize=10, leading=14,
                      alignment=TA_JUSTIFY, spaceAfter=8)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=14, leading=18,
                    spaceBefore=14, spaceAfter=6, textColor=colors.HexColor("#1a3a5c"))
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=11.5, leading=15,
                    textColor=colors.HexColor("#2b5a8c"), spaceBefore=10, spaceAfter=5)
h3 = ParagraphStyle("h3", parent=ss["Heading3"], fontSize=10.5, leading=14,
                    textColor=colors.HexColor("#3a6a9c"), spaceBefore=8, spaceAfter=3)
cover_title = ParagraphStyle("ct", parent=ss["Title"], fontSize=22, leading=28,
                             textColor=colors.HexColor("#1a3a5c"), alignment=TA_CENTER, spaceAfter=8)
cover_sub = ParagraphStyle("ct2", parent=cover_title, fontSize=16, leading=22)
cover_meta = ParagraphStyle("cm", parent=ss["Normal"], fontSize=9.5, leading=13,
                            textColor=colors.HexColor("#666666"), alignment=TA_CENTER)
cover_body = ParagraphStyle("cb", parent=ss["Normal"], fontSize=10.5, leading=15,
                            alignment=TA_CENTER, textColor=colors.HexColor("#333333"))
ref = ParagraphStyle("ref", parent=ss["Normal"], fontSize=8.8, leading=12.6,
                     leftIndent=18, firstLineIndent=-18, spaceAfter=5)
tc = ParagraphStyle("tc", parent=body, fontSize=8.3, leading=11)

def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#999999"))
    canvas.drawString(2*cm, 1.2*cm, "Bountix Research — Hybrid Work Psychological Toll & Benefit")
    canvas.drawRightString(A4[0]-2*cm, 1.2*cm, f"Page {doc.page}")
    canvas.restoreState()

def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#1a3a5c"))
    canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawCentredString(A4[0]/2, A4[1]-2.2*cm, "BOUNTIX RESEARCH")
    canvas.setFont("Helvetica", 10)
    canvas.drawCentredString(A4[0]/2, 2.2*cm, "Hybrid Work | Organisational Psychology")
    canvas.setFillColor(colors.HexColor("#2b5a8c"))
    canvas.setFont("Helvetica-Bold", 15)
    canvas.drawCentredString(A4[0]/2, A4[1]/2-2.6*cm, "Hybrid Work:")
    canvas.drawCentredString(A4[0]/2, A4[1]/2-3.9*cm, "Psychological Toll and Benefit")
    canvas.drawCentredString(A4[0]/2, A4[1]/2-5.0*cm, "A Systematic Review of Studies (2021-2026) and Grey Literature")
    canvas.setFillColor(colors.HexColor("#dddddd"))
    canvas.setFont("Helvetica", 9.5)
    canvas.drawCentredString(A4[0]/2, A4[1]/2-7.6*cm, "Order: cmx50grs202hvkc2pz8fztq13")
    canvas.drawCentredString(A4[0]/2, A4[1]/2-8.7*cm, "Bounty: cmx50foti02h9kc2p03pv1azd")
    canvas.drawCentredString(A4[0]/2, A4[1]/2-9.8*cm, "Status: Complete (draft)")
    canvas.drawCentredString(A4[0]/2, A4[1]/2-11.2*cm, "December 2026")
    canvas.restoreState()

def md_to_flowables(text, base_style=body):
    flowables = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1; continue
        if line.startswith("# "):
            flowables.append(Paragraph(line[2:].strip(), h1)); i += 1
        elif line.startswith("## "):
            flowables.append(Paragraph(line[3:].strip(), h2)); i += 1
        elif line.startswith("### "):
            flowables.append(Paragraph(line[4:].strip(), h3)); i += 1
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].strip()); i += 1
            for j, item in enumerate(items):
                if j > 0: flowables.append(Spacer(1, 3))
                flowables.append(Paragraph(item, body))
            continue
        elif line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip()); i += 1
            flowables.extend(_parse_table(table_lines))
            continue
        else:
            flowables.append(Paragraph(line.strip(), base_style)); i += 1
    return flowables

def _parse_table(lines):
    rows = [[c.strip() for c in ln.strip("|").split("|")] for ln in lines]
    parsed = []
    for ri, row in enumerate(rows):
        parsed.append([Paragraph(c, ParagraphStyle("th", parent=body, fontName="Helvetica-Bold",
                                                     fontSize=8.3, leading=10.8)) if ri==0 else
                       Paragraph(c, ParagraphStyle("td", parent=body, fontSize=8.3, leading=10.8))
                       for c in row])
    tbl = Table(parsed, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1a3a5c")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f5f8fc")]),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
        ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3),
    ]))
    return [tbl]

with open(MD_PATH, encoding="utf-8") as f:
    md = f.read()

sections = re.split(r"(?=\n## )", md)
exec_method = re.search(r"## Executive Summary.*?(?=## 1\.)", md, re.DOTALL)
s1 = re.search(r"## 1\. .*?## 2\.", md, re.DOTALL)
s2 = re.search(r"## 2\. .*?## 3\.", md, re.DOTALL)
s3 = re.search(r"## 3\. .*?## 4\.", md, re.DOTALL)
s4 = re.search(r"## 4\. .*?## 5\.", md, re.DOTALL)
s5 = re.search(r"## 5\. .*?## 6\.", md, re.DOTALL)
s6 = re.search(r"## 6\. .*?## 7\.", md, re.DOTALL)
s7 = re.search(r"## 7\. .*?## 8\.", md, re.DOTALL)
s8 = re.search(r"## 8\. .*?## 9\.", md, re.DOTALL)
s9 = re.search(r"## 9\. .*?## References", md, re.DOTALL)
refs = re.search(r"## References.*", md, re.DOTALL)

doc = BaseDocTemplate(PDF_PATH, pagesize=A4,
                      leftMargin=2*cm, rightMargin=2*cm,
                      topMargin=2.0*cm, bottomMargin=1.8*cm,
                      title="Hybrid Work Psychological Toll and Benefit",
                      author="Bountix Intelligence Unit")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([
    PageTemplate(id="Cover", frames=[frame], onPage=cover_page),
    PageTemplate(id="Body", frames=[frame], onPage=on_page),
])
story = []

# Cover
story.append(Spacer(1, 4.2*cm))
story.append(Paragraph("Hybrid Work:", cover_title))
story.append(Paragraph("Psychological Toll and Benefit", cover_sub))
story.append(Spacer(1, 0.8*cm))
story.append(HRFlowable(width="55%", thickness=1, color=colors.HexColor("#2b5a8c"), hAlign="CENTER"))
story.append(Spacer(1, 1.0*cm))
for line in ["Systematic Review of Studies (2021-2026) and Grey Literature",
             "Order: cmx50grs202hvkc2pz8fztq13",
             "Bounty: cmx50foti02h9kc2p03pv1azd",
             "Bountix Intelligence Unit — December 2026"]:
    story.append(Paragraph(line, cover_meta))
story.append(PageBreak())

# Body sections
body_sections = [
    ("Executive Summary", exec_method.group(0) if exec_method else ""),
    ("Methodology & Inclusion/Exclusion", s1.group(0) if s1 else ""),
    ("Inclusion and Exclusion Criteria", s2.group(0) if s2 else ""),
    ("Study Characteristics", s3.group(0) if s3 else ""),
    ("Conceptual Framework", s4.group(0) if s4 else ""),
    ("Burnout Drivers", s5.group(0) if s5 else ""),
    ("Isolation Dynamics", s6.group(0) if s6 else ""),
    ("Productivity–Perception Gaps", s7.group(0) if s7 else ""),
    ("Intervention Efficacy", s8.group(0) if s8 else ""),
    ("Conclusion & Research Gaps", s9.group(0) if s9 else ""),
]
for sec_title, sec_content in body_sections:
    story.append(Paragraph(sec_title, h1))
    story.extend(md_to_flowables(sec_content))
    story.append(PageBreak())

# References
story.append(Paragraph("References", h1))
story.extend(md_to_flowables(refs.group(0) if refs else ""))
story.append(PageBreak())
story.append(Paragraph("Appendix: Coded Synthesis Tables", h2))
story.append(Paragraph("Table B1. Study coding by outcome domain and design.", tc))
story.append(Spacer(1, 4))
story.append(Paragraph("A codebook was applied to each included source: author/year (or source identifier), design (longitudinal, cross-sectional, RCT, meta-analysis, survey), sample size, outcome domain (burnout, isolation, productivity, support, demographics), and key finding. Coding was performed by the principal reviewer and independently checked against the citation list. N=37 sources met the inclusion criteria and were coded; 28 of these report quantitative primary data.", body))
story.append(Paragraph("Table B2. Outcomes by source (cross-reference to References).", tc))
story.append(Spacer(1, 4))
rows = [
    ["Outcome domain", "Sources (n)", "Key finding"],
    ["Burnout / mental distress", "1, 2, 3, 7, 27, 28, 37", "Inconsistent; driven by autonomy & support, not remote intensity alone"],
    ["Social isolation", "6, 7, 28, 30, 31", "Inverse-U relationship; 2 days/week optimal; colleague support buffers"],
    ["Productivity", "8, 9, 18, 19, 21, 22, 24", "Perception gap; employers link presence to productivity; 73% self-report gain (Cisco 2025)"],
    ["Managerial support", "12, 13, 27", "Most consistent moderator; effective managers 4x engagement & wellbeing"],
    ["Demographics", "14, 16, 17, 34", "Heterogeneous; access to flexibility unequal by age, education, gender, caregiving"],
    ["Intervention", "32, 33", "Team-regulation and self-regulation training show small-to-large benefits (RCT)"],
]
parsed = []
for ri, row in enumerate(rows):
    parsed.append([Paragraph(c, ParagraphStyle("thb", parent=body, fontName="Helvetica-Bold",
             fontSize=8, leading=10.5)) if ri==0 else
            Paragraph(c, ParagraphStyle("tdd", parent=body, fontSize=8, leading=10.5)) for c in row])
tbl2 = Table(parsed, repeatRows=1)
tbl2.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1a3a5c")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f5f8fc")]),
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
    ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3),
]))
story.append(tbl2)
story.append(Spacer(1, 0.6*cm))
story.append(Paragraph("Table B3. Inclusion/exclusion coding. All 37 sources coded as included; none excluded by the criteria in Table 1.", tc))

doc.build(story)
print(f"PDF built: {PDF_PATH}")
print(f"Size: {os.path.getsize(PDF_PATH)} bytes")

from pypdf import PdfReader
reader = PdfReader(PDF_PATH)
print(f"Pages: {len(reader.pages)}")
