# -*- coding: utf-8 -*-
"""Builds the 800-1,200 word policy-brief annex companion."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4pq6gw029mkc2pnxnlnmiv_annex.pdf"
ORDER = "cmx4pqyrd02ackc2pakh7ibfp"
PAGE_W, PAGE_H = A4
LM = RM = 20 * mm
TM = 22 * mm
BM = 20 * mm

styles = getSampleStyleSheet()
body = ParagraphStyle("b", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.6,
                     leading=13.4, alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=15,
                   leading=18, spaceBefore=8, spaceAfter=6, textColor=colors.HexColor("#14304f"))
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11,
                   leading=14, spaceBefore=7, spaceAfter=4, textColor=colors.HexColor("#1f4e79"))
title = ParagraphStyle("t", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=19,
                      leading=23, alignment=TA_CENTER, spaceAfter=6, textColor=colors.HexColor("#14304f"))
sub = ParagraphStyle("s", parent=styles["Normal"], fontName="Helvetica", fontSize=10.5,
                    leading=14, alignment=TA_CENTER, spaceAfter=12, textColor=colors.HexColor("#333333"))
meta = ParagraphStyle("m", parent=styles["Normal"], fontName="Helvetica", fontSize=8.6,
                     leading=12, alignment=TA_CENTER, textColor=colors.HexColor("#444444"))
cell = ParagraphStyle("c", parent=styles["Normal"], fontName="Helvetica", fontSize=7.8, leading=9.6)
cellb = ParagraphStyle("cb", parent=cell, fontName="Helvetica-Bold")
cap = ParagraphStyle("cap", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.4,
                    leading=10.5, spaceBefore=4, spaceAfter=3, textColor=colors.HexColor("#14304f"))


def table(spec):
    rows = [[P(str(x), cellb) for x in spec["header"]]]
    for r in spec["rows"]:
        rows.append([P(str(x), cell) for x in r])
    t = Table(rows, colWidths=[float(w) * 28.3465 for w in spec["widths"]], repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#8a9aa8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7fa")]),
    ]))
    return [P(spec["caption"], cap), t, Spacer(1, 6)]


def P(t, s=body):
    return Paragraph(t, s)


def on_page(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(LM, 13 * mm, "Policy-brief annex | Order %s" % ORDER)
    canv.drawRightString(PAGE_W - RM, 13 * mm, "Page %d" % doc.page)
    canv.setStrokeColor(colors.HexColor("#b9c4cf"))
    canv.line(LM, 16.5 * mm, PAGE_W - RM, 16.5 * mm)
    canv.restoreState()


def on_first(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#14304f"))
    canv.rect(0, PAGE_H - 12 * mm, PAGE_W, 12 * mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 8)
    canv.drawCentredString(PAGE_W / 2, PAGE_H - 8 * mm, "POLICY-BRIEF ANNEX  |  ORDER %s" % ORDER)
    canv.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title="Policy-brief annex: sequencing reforms for community energy cooperatives",
                      author="Independent research report", subject="Bountix order %s" % ORDER)
frame = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="n")
doc.addPageTemplates([PageTemplate(id="first", frames=[frame], onPage=on_first),
                     PageTemplate(id="later", frames=[frame], onPage=on_page)])

S = []
S.append(Spacer(1, 42 * mm))
S.append(P("Policy-brief annex", title))
S.append(P("Sequencing reforms for community-owned renewable energy cooperatives, 2019-2026", sub))
S.append(P("Order %s | Bounty cmx4pq6gw029mkc2pnxnlnmiv | 4 December 2026" % ORDER, meta))
S.append(Spacer(1, 12 * mm))
S.append(P("This is the concise policy companion to the research report. It extracts the findings that should change a funding, procurement or regulatory decision. All claims are sourced in the report. Figures are reported figures or labelled estimates; maturity scores are judgements, not measurements.", meta))
S.append(PageBreak())

S.append(P("1. Purpose and audience", h1))
S.append(P("This brief is for ministers, regulators, cooperative federations, financiers and developers who need a short, evidence-based sequence for enabling community-owned renewable energy. It assumes a market with no dedicated community energy statute, or one only partly implemented. The question is not whether community ownership is desirable, but which reforms make it financeable, connectable and governable without disproportionate costs to the wider market.", body))
S.append(P("The evidence covers Denmark, Sweden, New Zealand and Australia for 2019-2026. Denmark and Sweden have mature cooperatives but no general sharing right outside the building in Denmark and no dedicated energy-community statute in Sweden. New Zealand recognises community trusts and a small retailer purchase route but relies on grants. Australia has a certificate market and state programs, but no national feed-in tariff and a large connection queue.", body))

S.append(P("2. What the evidence supports", h1))
S.append(P("Five findings are robust enough for policy use. First, legal recognition is necessary but not sufficient. Denmark's definition confirms that a cooperative can own and control a project, yet the 2023 amendment limits sharing to the building level. Sweden's cooperative practice and certificate scheme coexist with the absence of a dedicated statute. Recognition without a right to share or a finance route leaves the model dependent on general law.", body))
S.append(P("Second, grid connection is the most consistent bottleneck. Energinet reported about 4 GW of approved solar waiting for connection in 2024 and a rise in environmental-screening duration from about 119 to 722 days. AEMO's 2026 draft plan reports 56 GW in the connections process, four years on average to full output and about 10% of applications not progressing. New Zealand's Authority reports limited visibility and unregulated charges. These are system-level figures, not cooperative-only results, but they sit in the cooperative's critical path.", body))
S.append(P("Third, export support is fragmented. Denmark uses hourly net settlement rather than a feed-in tariff. Sweden uses a 0.60 SEK per kWh tax credit up to 30,000 kWh, certificates and merchant sales. New Zealand relies on retailer purchases below 40,000 kWh per year, subject to a no-ongoing-loss condition. Australia uses certificates, state tariffs and rebates. Revenue therefore depends on several instruments and on retailer or counterparty behaviour.", body))
S.append(P("Fourth, cooperative-specific finance is absent. All four cases use general credit, grants, certificate revenue or state programs. The Australian Senate inquiry submission found that the Corporations Act makes many small investor-members costly and that investor thresholds drive compliance cost. The remedy is standardisation and pooled advice as much as new subsidy.", body))
S.append(P("Fifth, cooperative-only procurement is absent. Cooperatives compete in general tenders and auctions or rely on cooperative and company law. That is not automatically unfair, but it means the cooperative must be a credible bidder and must absorb the fixed cost of professional advice. A cooperative procurement route is a secondary lever, not a precondition.", body))

S.append(P("3. Recommended sequence", h1))
S.append(P("Sequence the reforms so that each one reduces the cost of the next. Legal clarity and connection transparency are prerequisites; finance and procurement are follow-ons. The table sets out the sequence, the reform and the evidence that justifies it.", body))
S.extend(table({
    "caption": "Table A. Proposed reform sequence",
    "header": ["Order", "Reform", "Why now", "Evidence anchor"],
    "widths": [1.1, 3.2, 4.0, 3.3],
    "rows": [
        ["1", "Define collective ownership, the sharing right and the benefit rule in one statute or regulation", "A cooperative cannot design a financing or connection plan without them", "Denmark definition plus building limit; Sweden no statute"],
        ["2", "Publish connection capacity, queue position and cost rules; offer a low-cost minimum connection and time limits", "Delay and cost uncertainty dominate project returns", "Energinet queue and screening; AEMO 56 GW and four years; NZEA transparency"],
        ["3", "Create a transparent revenue route: net settlement, certificates or a standard contract, with clear counterparty terms", "Export support should be predictable and not depend on one retailer", "Denmark hourly billing; Sweden tax credit and certificates; Australia STCs"],
        ["4", "Pool finance and standardise small-investor documentation; consider a guarantee or concessional loan fund", "Transaction cost, not only capital cost, blocks small projects", "Australian investor-threshold finding; EECA grant dependence"],
        ["5", "Open general tenders to cooperatives with equal eligibility and a community benefit test; add a cooperative route only after 1 and 2 work", "Cooperatives need a pipeline and credibility, not a separate club", "No dedicated cooperative pathway in any case"],
    ],
}))
S.append(P("If a jurisdiction can do only one thing, it should make connection rules transparent and time-bound. If it can do two, add a simple statutory sharing right. Those changes address the most frequent constraints and are within a regulator's or legislature's remit. Tax and subsidy design should follow.", body))

S.append(P("4. Indicators and monitoring", h1))
S.append(P("Track four indicators annually: cooperative generation reaching a connection offer; median time from application to connection; the share financed by cooperative equity versus grants or debt; and transaction cost as a percentage of capex. Add a fifth: the share of generation consumed on site. These are simple enough to publish and specific enough to show whether reform is working, and they address the absence of consistent project-level data.", body))
S.append(P("Publish the underlying project list where privacy allows. Without it, evaluation relies on anecdote. The ranking is a starting point, not a substitute for measurement.", body))

S.append(P("5. Risks and caveats", h1))
S.append(P("Two risks matter. First, a strong legal right without grid capacity can create a queue and a political backlash; reform should be sequenced with connection measures. Second, a cooperative procurement route can raise costs through duplicated rules and favour incumbents with legal teams. Any route should use the same technical and safety standards as general tenders, with a published eligibility rule and an independent appeal. Australia and New Zealand are two points apart on a 30-point scale; the order is stable under alternative weights, but the gap is not a judgement on community demand or social outcomes.", body))
S.append(P("The evidence is a desk review. It lacks project-level financial data, regulator interviews and indigenous and Māori ownership models, which are central to Oceania's political context. Those are research gaps. A jurisdiction should test this brief against its own connection and finance data before adopting the sequence.", body))

S.append(P("6. Source note", h1))
S.append(P("The annex draws on the report's 23 sources, including Directive (EU) 2018/2001, the European Commission's country summaries, Energinet's Annual Magazine 2024, the IEA PVPS Sweden 2024 survey, EECA's 2019 ministerial briefing, the New Zealand Electricity Act 1992, the Electricity Authority's 2025 connection paper, AEMO's Draft Integrated System Plan 2026, the Clean Energy Regulator's scheme pages, the National Community Energy Strategy and the 2019 Senate inquiry submission. Full citations and URLs are in the report.", body))


def build():
    doc.build(S)
    print("built", OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    build()
