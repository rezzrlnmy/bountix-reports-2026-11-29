# -*- coding: utf-8 -*-
"""Build the gig-economy OECD comparative research report (reportlab platypus)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                               Spacer, Table, TableStyle)

import gig_content1, gig_content2, gig_content3

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4h6bf8021wkc2pf0vy1d2h.pdf"

NAVY = colors.HexColor("#16324F")
ACCENT = colors.HexColor("#2E6E9E")
RULE = colors.HexColor("#B9C6D2")
LIGHT = colors.HexColor("#EAF0F6")
GREY = colors.HexColor("#444444")

ss = getSampleStyleSheet()

body = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.4,
                     leading=13.0, alignment=TA_JUSTIFY, spaceAfter=6, textColor=colors.HexColor("#111111"))
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14.5,
                   leading=18, textColor=NAVY, spaceBefore=14, spaceAfter=6)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11,
                   leading=14, textColor=ACCENT, spaceBefore=10, spaceAfter=4)
title = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21,
                      leading=25, textColor=NAVY, alignment=1, spaceAfter=8)
subtitle = ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica-Oblique",
                         fontSize=11.5, leading=15, alignment=1, textColor=colors.HexColor("#333333"),
                         spaceAfter=10)
meta = ParagraphStyle("meta", parent=ss["Normal"], fontName="Helvetica", fontSize=8.6, leading=11.5,
                     alignment=1, textColor=GREY, spaceAfter=2)
caption = ParagraphStyle("caption", parent=ss["BodyText"], fontName="Helvetica-Oblique", fontSize=8.2,
                        leading=10.6, textColor=GREY, spaceBefore=6, spaceAfter=4)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.4, leading=9.2, textColor=colors.HexColor("#111111"))
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
ref = ParagraphStyle("ref", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.2, leading=10.8,
                    leftIndent=14, firstLineIndent=-14, spaceAfter=4, alignment=TA_JUSTIFY)


STYLES = {"body": body, "h1": h1, "h2": h2, "title": title, "subtitle": subtitle,
          "meta": meta, "caption": caption, "cell": cell, "cellb": cellb, "ref": ref}


def P(t, s="body"):
    return Paragraph(t, STYLES.get(s, body))


def make_table(caption_text, header, rows, widths):
    data = [[Paragraph(h, cellb) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), cell) for c in r])
    t = Table(data, colWidths=[w * cm for w in widths], repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9AA7B1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F8FA")]),
    ]))
    return [P(caption_text, "caption"), t, Spacer(1, 8)]


TABLE1 = dict(
    caption="Table 1. Classification categories and the countries assigned to them. A country may use more than one mechanism; the table records the primary category and the principal secondary mechanism noted in the text.",
    header=["Category", "Definition", "Primary countries (and principal secondary mechanism)"],
    widths=[2.2, 7.6, 7.6],
    rows=[
        ["A", "Employee reclassification: a statutory presumption or judicial decision changes the default relationship to employment or a broader protected worker status.",
         "Spain; Portugal; Belgium; the Netherlands (judicial); the United Kingdom (worker status); Italy from 2 December 2026."],
        ["B", "Third-worker or hybrid category: a special statutory regime between employment and independent contracting.",
         "Italy (pre-2026 hetero-organisation regime); Canada (hybrid federal/provincial elements, not primary)."],
        ["C", "Portable benefits or status-neutral social protection: entitlements follow the worker across platforms.",
         "No national primary regime; a component of Portugal’s reform and the subject of Recommendation 5."],
        ["D", "Sectoral bargaining or collective rights without reclassification.",
         "France (with secondary elements in Belgium)."],
        ["E", "Standards-based regulation: enforceable minimum standards while the worker remains a contractor.",
         "Australia; Canada (primary, including federal, Ontario and British Columbia standards elements)."],
        ["F", "No dedicated framework: classification remains a matter of general law and litigation.",
         "Ireland."],
    ],
)

TABLE2 = dict(
    caption="Table 2. Policy comparison by country: approach, enactment status and coverage scope. “A” denotes employee reclassification, “B” a third-worker or hybrid category, “C” portable benefits or social protection, “D” sectoral bargaining or collective rights, and “E” standards-based regulation; “A (judicial)” and “B → A” record the mechanism or transition.",
    header=["Country", "Primary approach", "Enactment status and date", "Coverage scope"],
    widths=[2.7, 3.6, 5.6, 5.5],
    rows=[
        ["Spain", "A — delivery-sector presumption with algorithmic transparency",
         "RDL 9/2021 (11 May 2021), ratified by Law 12/2021 (28 September 2021); in force.",
         "Food and parcel delivery only; rebuttable; algorithmic-transparency duty (Workers’ Statute Art. 64.4)."],
        ["Portugal", "A, with a C component (five-factor presumption)",
         "Lei 13/2023 (3 April 2023), in force 1 May 2023; applied prospectively by a 2025 judgment.",
         "Platform work generally; five factors; social-protection measures; no retroactive conversion."],
        ["Italy", "B → A (hetero-organisation to the directive presumption)",
         "Law 91/2025 (13 June 2025) delegated transposition; D.Lgs. 208/2026 adopted July 2026, published 14 November 2026, in force 2 December 2026.",
         "Platform work on Italian territory regardless of platform establishment; pre-2026 regime remains applicable."],
        ["France", "D — sectoral bargaining and collective rights without reclassification",
         "Ordonnance 2022-492 (6 April 2022) under the enabling law of 7 February 2022; in force.",
         "VTC and bicycle/scooter delivery (nearly 100,000 workers); sectoral negotiation commission; no status change."],
        ["Belgium", "A, with a D component (eight-criteria presumption and accident insurance)",
         "Law of 28 November 2022, published 10 November 2022, in force 1 January 2023.",
         "Platform work generally; three of eight criteria, or two of the last five; rebuttable; accident insurance."],
        ["Netherlands", "A (judicial) — substance-over-form employee finding",
         "Supreme Court Deliveroo judgment of 24 March 2023; no platform statute; Deliveroo exited the market in 2025.",
         "Riders in the Deliveroo litigation; case-by-case inquiry into payment, authority, personal service, integration and entrepreneurship."],
        ["United Kingdom", "A (judicial) — “worker” status, not employee",
         "Uber BV v Aslam [2021] UKSC 5, judgment of 19 February 2021; appeal dismissed.",
         "London private-hire drivers; national minimum wage and statutory paid leave from readiness to work; no unfair-dismissal protection."],
        ["Canada", "E, with a targeted A component in British Columbia",
         "Federal Canada Labour Code amendments in force 20 June 2024; B.C. Act 2023 and Regulation 140/2024 in force 3 September 2024; Ontario DPWRA in force 1 July 2025.",
         "Federally regulated workers (federal presumption); B.C. delivery and ride-hail at $20.88 per hour; Ontario obligations without reclassification."],
        ["Australia", "E — standards-based regulation of “employee-like workers”",
         "Closing Loopholes amendments from 26 August 2024; Deactivation Code from 26 February 2025; first standards order effective 17 August 2026.",
         "Contractors meeting two of three characteristics; binding Fair Work Commission standards orders; deactivation fair-process code."],
        ["Ireland", "F — no dedicated framework; transposition pending",
         "Bill 68 of 2021 introduced 7 May 2021 and lapsed 29 January 2025; consultation closed 3 November 2025; transposition by regulations targeted for 2 December 2026.",
         "No platform statute; general-law tests (including the Karshan five-step approach); no draft transposition text at the cut-off date."],
    ],
)


def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(1.8 * cm, 1.15 * cm,
                   "Bountix research report cmx4h6bf8021wkc2pf0vy1d2h  |  Prepared 3 December 2026")
    canv.drawRightString(19.2 * cm, 1.15 * cm, "Page %d" % doc.page)
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.4)
    canv.line(1.8 * cm, 1.55 * cm, 19.2 * cm, 1.55 * cm)
    canv.restoreState()


def build(blocks, path=OUT):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                           topMargin=1.7 * cm, bottomMargin=1.9 * cm,
                           title="The Evolution of Gig-Economy Labour Protections Across OECD Member Nations",
                           author="Research report")
    story = []
    for kind, payload in blocks:
        if kind == "title":
            story.append(P(payload, "title"))
        elif kind == "subtitle":
            story.append(P(payload, "subtitle"))
        elif kind == "meta":
            story.append(P(payload, "meta"))
        elif kind == "h1":
            story.append(P(payload, "h1"))
        elif kind == "h2":
            story.append(P(payload, "h2"))
        elif kind == "p":
            story.append(P(payload))
        elif kind == "ref":
            story.append(P(payload, "ref"))
        elif kind == "table1":
            story.extend(make_table(TABLE1["caption"], TABLE1["header"], TABLE1["rows"], TABLE1["widths"]))
        elif kind == "table2":
            story.extend(make_table(TABLE2["caption"], TABLE2["header"], TABLE2["rows"], TABLE2["widths"]))
        elif kind == "pb":
            story.append(PageBreak())
        elif kind == "spacer":
            story.append(Spacer(1, payload))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    blocks = []
    blocks.extend(gig_content1.BLOCKS)
    blocks.extend(gig_content2.BLOCKS)
    blocks.extend(gig_content3.BLOCKS)
    build(blocks)
    print("built", OUT)
