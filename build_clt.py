#!/usr/bin/env python3
"""Build the Bountix CLT research report PDF with reportlab 5.1.0."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                              PageBreak, Table, TableStyle, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8iw4y804gykc2pu799fjwd.pdf"
NAVY = colors.HexColor("#12314f")
TEAL = colors.HexColor("#1f6f78")
GREY = colors.HexColor("#e8ecee")
LGREY = colors.HexColor("#f5f7f8")


def styles():
    s = {}
    s["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=25,
                               alignment=TA_CENTER, textColor=NAVY, spaceAfter=6)
    s["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=12.5, leading=16,
                                  alignment=TA_CENTER, textColor=colors.HexColor("#33475b"), spaceAfter=4)
    s["meta"] = ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=11.5,
                              alignment=TA_CENTER, textColor=colors.HexColor("#4a5a68"))
    s["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=18,
                            textColor=NAVY, spaceBefore=14, spaceAfter=6)
    s["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.5, leading=14.5,
                            textColor=TEAL, spaceBefore=9, spaceAfter=3)
    s["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=13.1,
                              alignment=TA_JUSTIFY, spaceAfter=5.5)
    s["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=8, leading=10.5,
                               alignment=TA_JUSTIFY, textColor=colors.HexColor("#33475b"))
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=11, bulletIndent=3, spaceAfter=3)
    s["ref"] = ParagraphStyle("ref", fontName="Helvetica", fontSize=8.1, leading=10.6,
                             alignment=TA_JUSTIFY, spaceAfter=3.4, leftIndent=11, firstLineIndent=-11)
    s["exec"] = ParagraphStyle("exec", fontName="Helvetica", fontSize=9.2, leading=12.6,
                              alignment=TA_JUSTIFY, spaceAfter=5)
    s["th"] = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.1, leading=8.6,
                            textColor=colors.white)
    s["td"] = ParagraphStyle("td", fontName="Helvetica", fontSize=6.9, leading=8.4)
    s["tdb"] = ParagraphStyle("tdb", parent=s["td"], fontName="Helvetica-Bold")
    return s


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(GREY)
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.75 * cm, A4[0] - 2 * cm, 1.75 * cm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#5b6b78"))
    canvas.drawString(2 * cm, 1.35 * cm, "Bountix research report | Community land trusts in high-cost metropolitan markets")
    canvas.drawRightString(A4[0] - 2 * cm, 1.35 * cm, "Page %d" % doc.page)
    canvas.restoreState()


def table_block(S):
    header = [Paragraph(x, S["th"]) for x in
              ["Case and model", "Tenure", "Affordability metric", "Outcome", "Limitations"]]
    rows = [
            ["Burlington, Vermont, USA: Champlain Housing Trust (CHT), municipal-backed CLT since 1984",
             "Shared-equity; CLT owns land, household owns dwelling, 99-year lease",
             "Resale-restricted; 56.6% AMI at purchase, 53.4% at resale (Davis & Stokes, 2009)",
             "3,015 apartments, 706 shared-equity homes, 3,600+ households; 205 resales 1988-2008, 5.65% gain (2009; 2026 testimony)",
             "Subsidy and grant dependence; stewardship costs; scarce land"],
            ["Boston, USA: Dudley Neighbors Inc. (DNI), formed 1988 from the Dudley Street Neighborhood Initiative",
             "CLT owns 30+ of 64 acres; owner-occupied, limited-equity co-ops and rentals",
             "Restricted resale; 227 homes (97 owner-occupied, 77 co-op, 53 rental)",
             "Transformed 30+ blighted acres into 227 homes, two urban farms and 25,000 sq ft commercial space; used eminent domain with city cooperation",
             "Concentrated acquisition raises displacement and compensation questions; heavy governance demands"],
            ["Toronto, Canada: Parkdale Neighbourhood Land Trust (PNLT), founded 2014",
             "CLT holds land for community use; rental and shared-equity housing; charitable arm acquires",
             "Income-targeted rentals; below-market or mission-driven acquisition",
             "200+ households preserved; 86 community-owned properties, 241 affordable units, 226 in planning/construction (2025)",
             "No statutory recognition in Canada or Ontario; financing and tax treatment uncertain; capacity is binding"],
            ["Vancouver, Canada: Community Land Trust of British Columbia, a federation of co-operative housing societies",
             "CLT owns or holds land; co-operative societies and non-profits operate homes",
             "Below-market rent and co-operative ownership; city land leased at a nominal fee",
             "337-unit Sawmill Crescent (220 rental + 117 co-op) on city land assessed above $13 million; 154-unit Davie Village and 112-unit 1220 Seymour projects",
             "Dependence on public capital and operating grants; politically sensitive land disposal; limited independent evaluation"],
            ["London, UK: London CLT and Forest CLT, community-led housing providers",
             "CLT owns land and ground-leases homes; shared ownership and London Affordable Rent products",
             "Below-market shared ownership; London Affordable Rent tied to local income and rents",
             "34 homes built by London CLT, target of 500 over ten years across seven boroughs; St Clements (23) and Citizens House (11) launched direct sales",
             "Small scale relative to need; reliance on grants and cross-subsidy; slower pre-development"],
            ["Portland, Oregon, USA: Proud Ground (formerly Portland Community Land Trust), founded 1999",
             "CLT owns land; households own the dwelling under an affordability covenant and resale formula",
             "Mortgage-qualified low- and moderate-income buyers; resale values restricted; recent projects below $300,000",
             "530 homes in the land trust, 150 in the pipeline; first and largest CLT in Oregon and the Pacific Northwest; $100,000 city seed grant",
             "Land assembly in high-price neighbourhoods; reliance on city seed and programme funding; limited rental production"],
        ]
    data = [header] + [[Paragraph(c, S["tdb"] if i == 0 else S["td"]) for i, c in enumerate(r)] for r in rows]
    t = Table(data, colWidths=[3.55 * cm, 2.75 * cm, 3.55 * cm, 4.25 * cm, 2.9 * cm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aaab4")),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LGREY]),
    ]))
    return t


def build(exec_summary, sections, references, table_note):
    S = styles()
    doc = BaseDocTemplate(OUT, pagesize=A4,
                         leftMargin=2 * cm, rightMargin=2 * cm,
                         topMargin=1.9 * cm, bottomMargin=2.1 * cm,
                         title="Community land trusts as affordable-housing solutions in high-cost metropolitan markets",
                         author="Bountix research report", subject="CLT research report")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

    story = []
    story.append(Spacer(1, 1.1 * cm))
    story.append(Paragraph("Community land trusts as affordable-housing solutions in high-cost metropolitan markets", S["title"]))
    story.append(Spacer(1, 0.25 * cm))
    story.append(Paragraph("A cited research report on governance, financing, outcomes, comparability and scalability", S["subtitle"]))
    story.append(Spacer(1, 0.18 * cm))
    story.append(Paragraph("Bountix bounty cmx8iw4y804gykc2pu799fjwd | Research report | December 2026", S["meta"]))
    story.append(Spacer(1, 0.35 * cm))
    story.append(Table([[""]], colWidths=[doc.width], rowHeights=[2],
                      style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
    story.append(Spacer(1, 0.45 * cm))
    story.append(Paragraph("Executive summary", S["h1"]))
    for p in exec_summary:
        story.append(Paragraph(p, S["exec"]))
    story.append(PageBreak())

    for heading, paras in sections:
        story.append(Paragraph(heading, S["h1"]))
        for kind, text in paras:
            if kind == "p":
                story.append(Paragraph(text, S["body"]))
            elif kind == "b":
                story.append(Paragraph(text, S["bullet"], bulletText="\u2022"))
            elif kind == "table":
                story.append(Paragraph("Table 1. Comparative assessment of six CLT and CLT-like cases", S["h2"]))
                story.append(table_block(S))
                story.append(Spacer(1, 0.18 * cm))
                story.append(Paragraph(table_note, S["small"]))
                story.append(Spacer(1, 0.25 * cm))
            elif kind == "caption":
                story.append(Paragraph(text, S["small"]))

    story.append(PageBreak())
    story.append(Paragraph("References", S["h1"]))
    story.append(Paragraph("All sources were consulted for this report. Citations follow APA 7th edition; where a source is a web page or report without a formal publication date, the year of access or the organisation is given.", S["small"]))
    story.append(Spacer(1, 0.2 * cm))
    for ref in references:
        story.append(Paragraph(ref, S["ref"]))

    doc.build(story)
    return doc


if __name__ == "__main__":
    import content_clt_a as ca
    import content_clt_b as cb
    import content_clt_c as cc
    build(ca.EXEC_SUMMARY, ca.SECTIONS_A[:2] + cc.SECTIONS_C + cb.SECTIONS_B, cb.REFERENCES, ca.TABLE_NOTE)
    print("built", OUT)