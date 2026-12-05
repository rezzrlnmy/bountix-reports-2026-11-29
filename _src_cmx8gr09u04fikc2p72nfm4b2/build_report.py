# -*- coding: utf-8 -*-
"""Build the Bountix research report PDF (bounty cmx8gr09u04fikc2p72nfm4b2)."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether)

import part1, part2, part3

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8gr09u04fikc2p72nfm4b2.pdf"
BOUNTY = "cmx8gr09u04fikc2p72nfm4b2"

EXEC_SUMMARY = """
This report maps the global upcycled, or upscaled, food-ingredients market and the pathways by which those ingredients reach mainstream retail shelves. It is a narrative desk review of public sources retrieved in December 2026. The unit of analysis is the input that a manufacturer buys, specifies and qualifies, not the finished product. That distinction matters because ingredient markets trade on specifications, scale economies and qualification cycles, while product markets trade on taste, brand and shelf placement.

There is no single agreed definition of upcycled. The most widely cited formulation requires three elements: an ingredient that otherwise would not have gone to human consumption, a verifiable supply chain, and a positive environmental outcome. The European Union has no legal definition of the term; Regulation (EU) 2015/2283 governs novel foods and Regulation (EU) No 1169/2011 prohibits misleading claims, but neither defines "upcycled". That absence is a commercial as well as a legal problem: claims rest on substantiation and voluntary certification rather than on a statutory standard.

Published market estimates diverge by more than an order of magnitude. Meticulous Research values the upcycled food-ingredients market at USD 1.78 billion in 2025, USD 1.96 billion in 2026 and USD 4.90 billion by 2036, a 9.6 per cent CAGR. An earlier Fact.MR estimate, reported by Ohr (2022), put the market at USD 275.3 million in 2022. Growth Market Reports (2025) values the broader functional-ingredients market at USD 4.2 billion in 2024, rising to USD 8.3 billion by 2033. These are modelled estimates with different boundaries, not measurements. The report uses them comparatively and flags the variance rather than selecting a single figure.

Fibres are the largest ingredient-type segment at 34.0 per cent of 2026 value, and bakery and snacks the largest application at 30.0 per cent; North America is the largest region at 36.0 per cent, with Europe the fastest-growing at a 10.5 per cent CAGR. Protein isolates and concentrates carry the strongest public price data: in North America in October 2024, pea concentrate was USD 1.39/lb against isolate at USD 2.55/lb, while soy concentrate was EUR 2.71/kg against isolate at EUR 5.48/kg in Europe. Inulin data are even less reliable: IndexBox reports 79,000 tonnes and USD 251 million for 2024, while Ken Research reports 211,000 tonnes and USD 1,189 million for 2025, a gap that reflects product boundaries and revenue bases.

Processing converts a perishable stream into a specifiable input through collection, pretreatment, extraction, concentration and drying, with extrusion and high-moisture extrusion determining protein texture. Food safety is the gate: Boopathi et al. (2026) treat by-products as secondary risk matrices, and Kaur et al. (2026) find a fragmented regulatory landscape and a thin evidence base, with only 49 of 9,127 articles on plant and seaweed protein safety addressing heavy metals, 31 mycotoxins, 23 microbial risks and 20 allergens.

Adoption runs through three stages: pilot, qualification and scale. The binding constraint is the volume chicken-and-egg problem, which is why retail-private-label partnerships and ingredient majors matter more than direct brand-to-shelf sourcing. Private label accounted for 38.6 per cent of European grocery sales and 18.9 per cent of US sales with the Netherlands at about 47 per cent and Aldi above 75 per cent. Consumer willingness to pay is mixed: Bhatt et al. (2020) find consumers willing to pay less than for conventional foods but responsive to messaging, while Zaman et al. (2026) find a premium in two-thirds of willingness-to-pay studies. The Upcycled Certified scheme reported 105 companies, 568 products and 1.2 million tonnes diverted in the United States in 2024. The report closes with recommendations on volume contracts, specification control, substantiation and regulatory due diligence.
"""


def styles():
    ss = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold",
                               fontSize=21, leading=25, alignment=TA_CENTER, spaceAfter=8)
    s["subtitle"] = ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica",
                                  fontSize=12.5, leading=16, alignment=TA_CENTER, spaceAfter=18)
    s["h1"] = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                            fontSize=15.5, leading=19, spaceBefore=14, spaceAfter=7,
                            textColor="#1f3864", keepWithNext=1)
    s["body"] = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica",
                              fontSize=9.8, leading=13.2, alignment=TA_JUSTIFY, spaceAfter=6)
    s["small"] = ParagraphStyle("small", parent=ss["BodyText"], fontName="Helvetica",
                               fontSize=8.2, leading=10.5, alignment=TA_LEFT)
    s["cell"] = ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica",
                              fontSize=6.9, leading=8.3, alignment=TA_LEFT)
    s["cellh"] = ParagraphStyle("cellh", parent=ss["BodyText"], fontName="Helvetica-Bold",
                               fontSize=7.0, leading=8.4, alignment=TA_LEFT)
    s["ref"] = ParagraphStyle("ref", parent=ss["BodyText"], fontName="Helvetica",
                             fontSize=8.4, leading=11.0, alignment=TA_LEFT, leftIndent=12,
                             firstLineIndent=-12, spaceAfter=4)
    return s


def P(text, st):
    return Paragraph(text, st)


def make_table(spec, st, width_cm=17.0):
    widths = spec["widths"]
    scale = width_cm / sum(widths)
    data = [[P(c, st["cellh"]) for c in spec["header"]]]
    for row in spec["rows"]:
        data.append([P(c, st["cell"]) for c in row])
    t = Table(data, colWidths=[w * scale * cm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, "#8a9bb5"),
        ("BACKGROUND", (0, 0), (-1, 0), "#dce3ef"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), ["#ffffff", "#f4f6fa"]),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColorRGB(0.35, 0.35, 0.35)
    canvas.drawString(2 * cm, 1.35 * cm,
                     f"Bountix {BOUNTY} | Upscaled Food Ingredients | Page {doc.page}")
    canvas.drawRightString(19 * cm, 1.35 * cm, "Prepared 2026-12-04")
    canvas.restoreState()


def build():
    st = styles()
    doc = BaseDocTemplate(OUT, pagesize=A4,
                         leftMargin=2 * cm, rightMargin=2 * cm,
                         topMargin=2.0 * cm, bottomMargin=2.0 * cm,
                         title="Research Report on the Global Upscaled Food-Ingredients Market",
                         author="Bountix research report")
    frame = Frame(2 * cm, 2.0 * cm, 17 * cm, 25.7 * cm, id="main")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

    story = []

    # Title page
    story.append(Spacer(1, 2.0 * cm))
    story.append(P("Research Report on the Global Upscaled Food-Ingredients Market", st["title"]))
    story.append(P("and Mainstream Retail Adoption Pathways", st["subtitle"]))
    story.append(Spacer(1, 0.6 * cm))
    story.append(P("A mapped evidence review of functional ingredients derived from by-products, surplus materials and side streams, "
                   "with regulatory, formulation, price, retail and consumer analysis across five regions.", st["small"]))
    story.append(Spacer(1, 0.8 * cm))

    meta = [
        ["Bounty ID", BOUNTY],
        ["Deliverable", "Cited research report (PDF) with comparative ingredient table and reference list"],
        ["Scope", "Upcycled / upscaled food ingredients: protein isolates and concentrates, fibre fractions, cultures and postbiotics, binders, hydrocolloids, fruit and vegetable powders, oils and fats, and flavour and colour systems"],
        ["Regions", "North America; Europe; Latin America; Sub-Saharan Africa; Asia-Pacific (excluding China-specific framing)"],
        ["Jurisdictions", "European Union; United States; Republic of Korea; Singapore; Canada, plus data-gap assessment for Brazil and other Latin American markets and for South Africa and Kenya"],
        ["Sections", "8 analytical sections plus executive summary and references"],
        ["Sources", f"{len(part3.REFERENCES)} distinct named sources, including peer-reviewed reviews, legislation, agency publications and attributed market reports"],
        ["Search date", "4 December 2026"],
        ["Funding and conflicts", "No funding received; no commercial conflicts. The author has no stake in any supplier or certification body cited."],
        ["Evidence rule", "Every quantitative claim is attributed to a named source and year. Modelled figures are labelled estimates. Where no reliable public figure was found, the report says so rather than estimating."],
    ]
    mt = Table([[P(f"<b>{a}</b>", st["small"]), P(b, st["small"])] for a, b in meta],
               colWidths=[3.6 * cm, 13.4 * cm])
    mt.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, "#8a9bb5"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), "#eef1f7"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(mt)
    story.append(Spacer(1, 0.8 * cm))
    story.append(P("This report is a secondary research document. Market-size figures are commercial models and are not independently audited. "
                   "Price observations are benchmark ex-works or factory-gate data for conventional grades and are not transaction prices for upcycled grades. "
                   "Statements about regulation describe the sources retrieved and should be checked against the current text of the instrument before use.", st["small"]))
    story.append(PageBreak())

    # Executive summary
    story.append(P("Executive Summary", st["h1"]))
    for para in [p.strip() for p in EXEC_SUMMARY.strip().split("\n\n") if p.strip()]:
        story.append(P(para, st["body"]))
    story.append(PageBreak())

    # Body sections
    for mod in (part1, part2, part3):
        items = mod.PART1 if hasattr(mod, "PART1") else mod.PART2 if hasattr(mod, "PART2") else mod.PART3
        for kind, val in items:
            if kind == "h1":
                story.append(P(val, st["h1"]))
            elif kind == "p":
                story.append(P(val, st["body"]))
            elif kind == "table":
                story.append(Spacer(1, 4))
                story.append(make_table(val, st))
                story.append(Spacer(1, 8))

    # References
    story.append(PageBreak())
    story.append(P("References", st["h1"]))
    story.append(P("Sources are listed in the order in which they are first used in the text. All are public sources that were retrieved and read for this report. "
                   "Where a source is a commercial market study, the estimate is labelled as modelled and is not treated as an audited measurement.", st["small"]))
    story.append(Spacer(1, 6))
    for ref in part3.REFERENCES:
        story.append(P(ref, st["ref"]))

    doc.build(story)
    print("built", OUT)


if __name__ == "__main__":
    build()