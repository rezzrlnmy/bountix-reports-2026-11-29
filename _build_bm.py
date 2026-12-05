# -*- coding: utf-8 -*-
"""Build the Bountix drone-delivery regulatory research report PDF and verify it."""

import importlib
import os
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate, Frame, NextPageTemplate, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "bountix_cmx8iw9uj04h6kc2pzxwm8qv1.pdf")


def load(name, attr=None):
    mod = importlib.import_module(name)
    return getattr(mod, attr) if attr else mod


front = load("_front")
refs = load("_refs")
final = load("_final_body")
s8 = load("_s8")
s12 = load("_s1_s2")
s56 = load("_s5_s6")

S1 = list(final.S1) if hasattr(final, "S1") else list(s12.S1)
S2 = list(final.S2)
S3 = list(final.S3)
S4 = list(final.S4)
S5 = list(s56.S5)
S6 = list(s56.S6)
S7 = list(final.S7)[:-1]  # drop the closing synthesis paragraph to respect the word cap

_SENT = re.compile(r'(?<=[.!?])\s+(?=[A-Z"(])')


def trim(paras, target):
    paras = list(paras)
    guard = 0
    while sum(len(p.split()) for p in paras) > target and guard < 8:
        guard += 1
        i = max(range(len(paras)), key=lambda k: len(paras[k].split()))
        parts = _SENT.split(paras[i].strip())
        if len(parts) < 2:
            break
        new = " ".join(parts[:-1]).strip()
        if len(new.split()) < 70:
            break
        paras[i] = new
    return paras


S7 = trim(S7, 1120)
S8 = list(final.S8)

S1 = list(s12.S1) + [
    "The evidence is documentary: regulator publications, peer-reviewed modelling and operator disclosures, with no primary interviews. "
    "Where sources conflict, both figures and their basis are reported and modelled results are labelled estimates, because the policy question turns on direction and order of magnitude rather than a single number. "
    "The report is organised in eight sections, each stating the rule, the gap and the implication."
]

S3 = [final.S3[0]]  # placeholder replaced below
S3 = [
    "BVLOS means flying beyond the visual line of sight of the remote pilot, which regulators treat as elevated risk because the pilot cannot see and avoid other aircraft (ICAO, 2026). "
    + final.S3[0]
] + final.S3[1:]

S5 = list(s56.S5[:1]) + [
    "U-space services are not a single product. They can include deconfliction, geographic and function restrictions, approval and notification, and access to flight and meteorological data, and they are designed to be combined in a defined set rather than all offered at once (EASA, 2026a). "
    "A delivery operator therefore has to know which services its route requires, whether the provider is certified for them, and what happens when one is unavailable: without deconfliction it must segregate or fly only in approved corridors, without notification it may not know that another operator is using the corridor. "
    "Airdata and remote identification reduce the need for that segregation by making aircraft and control links visible, but they do not resolve separation in complex traffic (EASA, 2023). "
    "The governance question is who pays for the layer and whether a delivery operator can buy a slice of it on equal terms; a scheme used only by delivery operators would not deliver the density the business case needs."
] + list(s56.S5[1:])

SECTIONS = [
    ("1. Introduction, context and scope", S1),
    ("2. Airworthiness and operational rules", S2),
    ("3. BVLOS authority and certification paths", S3),
    ("4. Infrastructure: vertiports, landing, comms and ground handling", S4),
    ("5. Airspace integration, U-space and data links", S5),
    ("6. Insurance, liability and public acceptance", S6),
    ("7. Cost, rollout constraints and case markets", S7),
    ("8. Comparative assessment, readiness, limitations and conclusions", S8),
]


def wc(s):
    return len(str(s).split())


BODY_WORDS = sum(wc(p) for _, secs in SECTIONS for p in secs if isinstance(p, str))

ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.4,
                     leading=12.6, spaceAfter=5.5, alignment=TA_JUSTIFY, textColor=colors.HexColor("#111111"))
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16,
                   leading=19, spaceBefore=4, spaceAfter=8, textColor=colors.HexColor("#12355b"))
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                   leading=14, spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#1b5e7a"))
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=6.6, leading=8.1)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")
CELLC = ParagraphStyle("cellc", parent=CELL, alignment=TA_CENTER)
REF = ParagraphStyle("ref", fontName="Helvetica", fontSize=8.2, leading=10.6, spaceAfter=4,
                    leftIndent=11, firstLineIndent=-11, alignment=TA_JUSTIFY)
TITLESTYLE = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=24, leading=28,
                           alignment=TA_CENTER, textColor=colors.HexColor("#12355b"))
SUBT = ParagraphStyle("st", fontName="Helvetica", fontSize=12.5, leading=16, alignment=TA_CENTER,
                     textColor=colors.HexColor("#33475b"))
METASTYLE = ParagraphStyle("m", fontName="Helvetica", fontSize=9, leading=13, alignment=TA_CENTER)
DESTYLE = ParagraphStyle("d", fontName="Helvetica-Oblique", fontSize=8.4, leading=10.5,
                        alignment=TA_CENTER, textColor=colors.HexColor("#444444"))


def P(t, s=BODY):
    return Paragraph(t, s)


def table(spec, widths, font=CELL):
    header = [Paragraph(str(h), CELLB) for h in spec["header"]]
    rows = [header] + [[Paragraph(str(c), font) for c in r] for r in spec["rows"]]
    t = Table(rows, colWidths=[w * cm for w in widths], repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa7b1")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6ee")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7f9")]),
    ]))
    return t


def cover_footer(canv, doc):
    pass


def body_footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(1.9 * cm, 1.15 * cm,
                   "Regulatory frameworks and infrastructure for commercial drone delivery - research report")
    canv.drawRightString(19.1 * cm, 1.15 * cm, "Page %d" % doc.page)
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=2.0 * cm, rightMargin=2.0 * cm, topMargin=2.0 * cm, bottomMargin=1.9 * cm,
    title="Regulatory frameworks and infrastructure requirements for commercial drone delivery in last-mile logistics worldwide",
    author="Bountix research report", subject="Bounty cmx8iw9uj04h6kc2pzxwm8qv1",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="n")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame], onPage=cover_footer, pagesize=A4),
    PageTemplate(id="body", frames=[frame], onPage=body_footer, pagesize=A4),
])

story = []
story.append(Spacer(1, 3.2 * cm))
story.append(P(front.TITLE, TITLESTYLE))
story.append(Spacer(1, 0.5 * cm))
story.append(P(front.SUBTITLE, SUBT))
story.append(Spacer(1, 1.4 * cm))
for line in front.META:
    story.append(P(line, METASTYLE))
story.append(Spacer(1, 2.0 * cm))
story.append(P("Evidence cutoff: 3 December 2026. All figures are attributed to the source named in the text; "
               "modelled estimates are labelled as estimates. References follow a consistent author-date style.", DESTYLE))
story.append(NextPageTemplate("body"))
story.append(PageBreak())

story.append(P(front.EXEC_TITLE, H1))
for para in front.EXEC:
    story.append(P(para))
story.append(PageBreak())

for i, (title, paras) in enumerate(SECTIONS, start=1):
    story.append(P(title, H1))
    for j, para in enumerate(paras):
        story.append(P(para))
        if i == 8 and j == 0:
            story.append(Spacer(1, 4))
            story.append(P(s8.TABLE1["caption"], ParagraphStyle("cap", parent=BODY, fontName="Helvetica-Oblique",
                      fontSize=8.6, leading=10.8, spaceBefore=4, spaceAfter=3)))
            story.append(table(s8.TABLE1, s8.TABLE1["widths"]))
            story.append(Spacer(1, 8))
        if i == 8 and j == 3:
            story.append(Spacer(1, 4))
            story.append(P(s8.TABLE2["caption"], ParagraphStyle("cap2", parent=BODY, fontName="Helvetica-Oblique",
                      fontSize=8.6, leading=10.8, spaceBefore=4, spaceAfter=3)))
            story.append(table(s8.TABLE2, s8.TABLE2["widths"]))
            story.append(Spacer(1, 8))
    if i < len(SECTIONS):
        story.append(Spacer(1, 8))

story.append(P("References", H1))
for item in refs.REFERENCES:
    story.append(P(item, REF))

doc.build(story)

# ----------------------------------------------------------------------------
# Verification with pypdf
# ----------------------------------------------------------------------------
from pypdf import PdfReader

reader = PdfReader(OUT)
text = "\n".join((pg.extract_text() or "") for pg in reader.pages)
flat = re.sub(r"\s+", " ", text)
words = len(flat.split())

# per-section word counts from the PDF, split on section headings
marks = [(t, flat.find(t)) for t, _ in SECTIONS]
marks = [(t, pos) for t, pos in marks if pos >= 0]
marks.sort(key=lambda x: x[1])
section_pdf_words = {}
for k, (t, pos) in enumerate(marks):
    end = marks[k + 1][1] if k + 1 < len(marks) else flat.find("References", pos)
    if end < 0:
        end = len(flat)
    section_pdf_words[t] = len(flat[pos:end].split())

# source count from the reference list
src_count = len(refs.REFERENCES)

# table row count present in the PDF (count jurisdiction names in Table 1 region)
t1_names = [r[0] for r in s8.TABLE1["rows"]]
table1_present = all(n in flat for n in t1_names)

print("BUILD OK")
print("output:", OUT)
print("pages:", len(reader.pages))
print("pdf_total_words:", words)
print("prose_words:", BODY_WORDS)
print("executive_summary_words:", sum(wc(p) for p in front.EXEC))
print("sections:", len(SECTIONS))
for t, paras in SECTIONS:
    print("  section words:", wc(" ".join(paras)), "|", t)
print("pdf_section_words:", {t.split('.')[0] + "." + t.split('.')[1].strip()[:3]: v for t, v in section_pdf_words.items()})
print("table1_rows:", len(s8.TABLE1["rows"]), "table1_names_present:", table1_present)
print("table2_rows:", len(s8.TABLE2["rows"]))
print("sources:", src_count)

table_words = sum(len(str(c).split()) for spec in (s8.TABLE1, s8.TABLE2)
                  for row in [spec["header"]] + spec["rows"] for c in row)
body_total = BODY_WORDS + table_words
print("table_words:", table_words)
print("body_total_prose_plus_tables:", body_total)
print("PASS body 6000-8000:", 6000 <= body_total <= 8000)
print("PASS all sections >=800:", all(
    len(" ".join(p for p in secs if isinstance(p, str)).split()) >= 800 for _, secs in SECTIONS))
print("PASS exec 400-600:", 400 <= sum(wc(p) for p in front.EXEC) <= 600)
print("PASS sources >=25:", src_count >= 25)
print("PASS table >=6 rows:", len(s8.TABLE1["rows"]) >= 6 and len(s8.TABLE2["rows"]) >= 6)
print("PASS pages >=8:", len(reader.pages) >= 8)
