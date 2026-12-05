#!/usr/bin/env python3
"""Build the Bountix research report PDF (return-rate reduction in sustainable apparel)."""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7r1e6p03tvkc2pndsynsnh.pdf"

NAVY = HexColor("#12324a")
TEAL = HexColor("#0f6b6b")
LIGHT = HexColor("#eef3f5")
RULE = HexColor("#b9c7cc")
GREY = HexColor("#4d5b61")

PW, PH = A4
LM = RM = 19 * mm
TM = 24 * mm
BM = 20 * mm
CW = PW - LM - RM

body = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9.4, leading=12.8,
    alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=HexColor("#1b2428"),
)
body_tight = ParagraphStyle("body_tight", parent=body, spaceAfter=3)
bullet = ParagraphStyle(
    "bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3, alignment=TA_LEFT,
)
h1 = ParagraphStyle(
    "h1", fontName="Helvetica-Bold", fontSize=13.6, leading=16.5, textColor=NAVY,
    spaceBefore=12, spaceAfter=5,
)
h2 = ParagraphStyle(
    "h2", fontName="Helvetica-Bold", fontSize=10.6, leading=13.5, textColor=TEAL,
    spaceBefore=8, spaceAfter=3,
)
small = ParagraphStyle(
    "small", fontName="Helvetica", fontSize=7.5, leading=9.4,
    textColor=GREY, alignment=TA_LEFT,
)
cell = ParagraphStyle(
    "cell", fontName="Helvetica", fontSize=7.1, leading=8.8,
    textColor=HexColor("#1b2428"), alignment=TA_LEFT, spaceAfter=0,
)
cell_b = ParagraphStyle("cell_b", parent=cell, fontName="Helvetica-Bold")
cell_h = ParagraphStyle(
    "cell_h", fontName="Helvetica-Bold", fontSize=7.1, leading=8.8,
    textColor=HexColor("#ffffff"), alignment=TA_LEFT, spaceAfter=0,
)
title_st = ParagraphStyle(
    "title", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=NAVY,
    alignment=TA_LEFT, spaceAfter=4,
)
subtitle = ParagraphStyle(
    "subtitle", fontName="Helvetica", fontSize=11, leading=14.5, textColor=TEAL,
    alignment=TA_LEFT, spaceAfter=4,
)
meta = ParagraphStyle(
    "meta", fontName="Helvetica", fontSize=8.2, leading=11, textColor=GREY,
    alignment=TA_LEFT, spaceAfter=1,
)


def footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(LM, BM - 6 * mm, PW - RM, BM - 6 * mm)
    canv.setFont("Helvetica", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(LM, BM - 11 * mm, "Return-rate reduction in sustainable apparel retail  |  Research report  |  December 2026")
    canv.drawRightString(PW - RM, BM - 11 * mm, "Page %d" % doc.page)
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
    title="Return-Rate Reduction in Sustainable Apparel Retail",
    author="Independent research report",
    subject="Evidence and feasibility of return-rate reduction initiatives",
)
frame = Frame(LM, BM, CW, PH - TM - BM, id="main", leftPadding=0, rightPadding=0,
              topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

story = []

# ---------------------------------------------------------------- title block
story.append(Paragraph("Return-Rate Reduction in Sustainable Apparel Retail", title_st))
story.append(Paragraph(
    "Evidence and feasibility of intervention strategies across global markets",
    subtitle))
story.append(Spacer(1, 4))
story.append(Table(
    [[Paragraph(
        "Independent research report  |  December 2026  |  Prepared for the Bountix research-report pipeline<br/>"
        "Scope: interventions deployed by sustainable apparel retailers worldwide  |  Evidence base: peer-reviewed studies, "
        "industry surveys, agency briefings and case studies<br/>"
        "No client-specific data were used. All figures are attributed to a named source or labelled as an estimate.",
        meta)]],
    colWidths=[CW],
    style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]),
))
story.append(Spacer(1, 8))

# ---------------------------------------------------------------- executive summary
story.append(Paragraph("Executive summary", h1))
story.append(Paragraph(
    "Returns are a structural cost in apparel retail and a direct threat to the economics of circular business models. "
    "Published rates cluster around one in four online apparel orders in the United States and United Kingdom "
    "(Coresight Research, 2023; Retail Economics and ZigZag, 2025) and around one in five garments sold online in "
    "Europe (European Environment Agency, 2024). High return rates compress margin, add transport and sorting emissions, "
    "and can end in destruction when items cannot be resold (European Environment Agency, 2024). For resale and rental "
    "models, the same reverse flows can be an operating asset if volumes and quality are controlled.",
    body))
story.append(Paragraph(
    "This report reviews six intervention families: fit information and sizing technology; pre-purchase consultation; "
    "take-back, resale and trade-in; subscription rental; return-policy and order design; and reverse-logistics "
    "consolidation. It finds that:", body_tight))
story.append(Paragraph(
    "<b>Fit information has the strongest controlled evidence.</b> A randomised field experiment at a large online apparel "
    "retailer found that virtual fit information raised conversion and order value while reducing returns and multi-size "
    "home try-on orders (Gallino and Moreno, 2018). The study is single-retailer and measurement-based, not generative "
    "augmented reality, so its effect size should not be generalised.", bullet, bulletText="\u2022"))
story.append(Paragraph(
    "<b>Large published reductions in vendor and trade claims are not comparable.</b> Figures in the 25\u201360% range "
    "circulate without a common denominator, control group or audit; they are treated here as directional only.",
    bullet, bulletText="\u2022"))
story.append(Paragraph(
    "<b>Take-back and resale change the return ledger, not always the return rate.</b> WRAP\u2019s 2026 measurement programme "
    "across four UK brands and five schemes reported a \u00a3300 customer-lifetime-value uplift and a 77.4% "
    "return-to-purchase rate in one scheme, alongside an estimated \u00a32.3bn UK resale opportunity (WRAP, 2026).",
    bullet, bulletText="\u2022"))
story.append(Paragraph(
    "<b>Rental models face structural churn and inventory decay.</b> One former UK fashion-rental company retained only "
    "20\u201330% of new customers beyond two to three months, and its stock deteriorated in attractiveness over the rental "
    "cycle (Relenda, 2022).", bullet, bulletText="\u2022"))
story.append(Paragraph(
    "<b>No single family reliably delivers a double-digit reduction.</b> Outcomes depend on category, price point, "
    "channel and return policy. The practical pattern is a bundled programme, piloted against a control group with a "
    "pre-specified return-rate and return-cost metric.", bullet, bulletText="\u2022"))
story.append(Paragraph(
    "Feasibility differs by business model. Direct-to-consumer brands can capture first-party fit and return-reason data; "
    "marketplaces depend on pooled data and platform policy; rental operators must build reverse logistics before they "
    "can manage quality; and brick-and-mortar hybrids can use existing store capacity as a return node. Implementation "
    "barriers are cost, cross-border complexity and adoption friction, and evidence quality varies from randomised "
    "trials to single-company case studies.", body))
story.append(PageBreak())

# ---------------------------------------------------------------- 1. Introduction
story.append(Paragraph("1. Introduction, scope and method", h1))
story.append(Paragraph(
    "Apparel has one of the highest return rates of any retail category. A return is not only a logistics event: it "
    "creates reverse transport, sorting, inspection, repackaging, markdown and disposal costs, and it destroys the margin "
    "on the original sale. For brands positioning on sustainability, returns also carry an environmental cost that does "
    "not appear in the income statement. The European Environment Agency estimates that one fifth of clothing sold online "
    "in Europe is returned, and that 22\u201343% of returned online clothing ends up destroyed (European Environment Agency, "
    "2024).", body))
story.append(Paragraph(
    "<b>Scope.</b> The review covers inventory return-reduction interventions deployed by sustainable apparel retailers "
    "worldwide. It evaluates effectiveness claims using retailer disclosures, third-party case studies, industry surveys "
    "and peer-reviewed findings where available, and compares feasibility across direct-to-consumer (DTC), marketplace "
    "resale, subscription rental and brick-and-mortar hybrid models. It also examines implementation barriers: technology "
    "cost, cross-border logistics complexity and customer-adoption friction.", body))
story.append(Paragraph(
    "<b>Method and evidence grading.</b> This is a structured source review, not a meta-analysis. Findings are graded by "
    "design: <b>peer reviewed</b> (external review, for example a randomised field experiment); <b>industry or agency "
    "data</b> (surveys and briefings from research bodies or trade associations; method disclosed but not replicated); "
    "<b>vendor or platform data</b> (measured by a party selling the intervention; useful for scale, weak for causal "
    "attribution); <b>case study</b> (one company or programme, often self-reported; establishes feasibility, not "
    "magnitude); and <b>anecdotal or trade press</b> (no disclosed method; illustrates practice only).", body))
story.append(Paragraph(
    "Figures are used as published. Where sources use different denominators, the report says so rather than reconciling "
    "them. Where evidence is thin, the text says so. No figure is presented as a measured effect unless the source "
    "reports it.", body))

# ---------------------------------------------------------------- 2. Baseline
story.append(Paragraph("2. What the baseline looks like, and how it is measured", h1))
story.append(Paragraph(
    "Return-rate comparisons are frequently misleading because numerator and denominator differ. A rate can be calculated "
    "on orders, units or sales value; it may include or exclude exchanges, cancelations and fraud; and it may cover a "
    "market, a channel or a single brand. Loop Returns reported 23.2% as an adjusted rate across 22 million Shopify "
    "apparel returns between January and October 2024, while reporting 14.5% of apparel sales value for the same period "
    "(Loop Returns, 2024). Coresight Research put the US online apparel rate at 24.4% for the twelve months to March 2023, "
    "from a survey of apparel decision-makers (Coresight Research, 2023). Appriss Retail and Deloitte estimated that "
    "24.52% of US online sales were returned in 2024, across all categories (Appriss Retail and Deloitte, 2024). The "
    "National Retail Federation and Happy Returns put all US retail returns at 16.9% of sales, or about $890 billion, in "
    "2024 (National Retail Federation and Happy Returns, 2024).", body))
story.append(Paragraph(
    "The gap between all-retail and apparel figures is the point: category and channel both matter. Online returns are "
    "roughly three times the in-store rate. The European Environment Agency estimates the European average for clothing "
    "bought online at 20%, and notes that online return rates are up to three times those in physical stores "
    "(European Environment Agency, 2024).", body))
story.append(Paragraph("Table 1. Published online apparel and fashion return rates by market", h2))
t1_data = [
    [Paragraph("Market", cell_h), Paragraph("Reported rate and what it counts", cell_h),
     Paragraph("Channel and definition", cell_h), Paragraph("Source, year", cell_h)],
    [Paragraph("United States", cell_b), Paragraph("24.4% of online apparel orders returned", cell),
     Paragraph("Survey of apparel decision-makers; 12 months to March 2023", cell),
     Paragraph("Coresight Research, 2023", cell)],
    [Paragraph("United States", cell_b), Paragraph("23.2% adjusted rate across 22m Shopify apparel returns", cell),
     Paragraph("Observed returns, January\u2013October 2024; 14.5% of apparel sales value", cell),
     Paragraph("Loop Returns, 2024", cell)],
    [Paragraph("United Kingdom", cell_b), Paragraph("23.6% of clothing orders returned", cell),
     Paragraph("Share of ecommerce clothing orders", cell),
     Paragraph("Retail Economics and ZigZag, 2025", cell)],
    [Paragraph("Germany", cell_b), Paragraph("35.9% in the online fashion channel", cell),
     Paragraph("Fashion companies\u2019 online sales; own stores 19.2%, wholesale 16.3%", cell),
     Paragraph("GermanFashion Modeverband, 2025", cell)],
    [Paragraph("Europe", cell_b), Paragraph("20% average for clothing bought online", cell),
     Paragraph("Multi-country estimate; up to three times the physical-store rate", cell),
     Paragraph("European Environment Agency, 2024", cell)],
    [Paragraph("China", cell_b), Paragraph("50\u201360% of women\u2019s apparel bought online", cell),
     Paragraph("Widely attributed to livestream commerce, a large share of online fashion", cell),
     Paragraph("CCTV News / People\u2019s Daily, 2025", cell)],
    [Paragraph("India", cell_b), Paragraph("30\u201335% for fashion and footwear online", cell),
     Paragraph("Industry estimate for online fashion and footwear", cell),
     Paragraph("Return Prime, 2024", cell)],
]
t1 = Table(t1_data, colWidths=[42, 118, 196, 131], repeatRows=1)
t1.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(KeepTogether([t1]))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "Note: these figures are not a like-for-like series. They differ in period, sample, channel and denominator, and some "
    "are estimates. They establish that returns are concentrated in online apparel and vary widely by market.", small))

story.append(Paragraph(
    "<b>Why returns happen.</b> Fit and sizing are the most frequently cited driver: in Coresight Research\u2019s US apparel "
    "survey, 53% of respondents named size or fit as the top reason for online apparel returns (Coresight Research, "
    "2023). Other drivers include a gap between product description and the item received, delivery and returns terms, "
    "price and promotion expectations, and the ability to order several sizes and return the rest. Free or generous "
    "returns increase conversion but also return volume, and long return windows can reduce the resale value of returned "
    "stock (European Environment Agency, 2024). Returns are therefore partly an information problem and partly a pricing "
    "and policy problem, needing different levers.", body))

# ---------------------------------------------------------------- 3. Interventions
story.append(Paragraph("3. Intervention evidence", h1))

story.append(Paragraph("3.1 Fit information and sizing technology", h2))
story.append(Paragraph(
    "<b>What it is.</b> Virtual fitting rooms, size-recommendation engines and measurement-based fit tools give a shopper "
    "an estimate of how a garment will fit, from body measurements or a rendered image. Commercial forms range from a "
    "size-assist recommendation to a full augmented-reality try-on.", body))
story.append(Paragraph(
    "<b>Evidence.</b> The strongest controlled study is Gallino and Moreno (2018), published in the <i>Manufacturing &amp; "
    "Service Operations Management</i>. The authors ran randomised field experiments at a large Latin American online "
    "apparel retailer, assigning customers to a treatment group with virtual fit information or a control group without "
    "it. Treatment customers converted at higher rates, placed larger orders, and were less likely to return items or to "
    "order multiple sizes of the same product to try at home. This is peer-reviewed evidence with a credible design, but "
    "it comes from one retailer over a limited period, and the tool used measurements rather than a photorealistic render.",
    body))
story.append(Paragraph(
    "<b>Mechanism and limits.</b> Fit information reduces uncertainty and narrows the expectation gap between what a "
    "shopper imagines and what arrives, and it can reduce bracketing, which creates two parcels for one item. Accuracy "
    "depends on the model and garment, and an inaccurate fit can increase returns. Industry claims of 25\u201360% reductions "
    "typically lack a control group and a common definition; they should inform ambition, not targets. A 2024 pre-print on "
    "interactive try-on notes that user studies measure stated confidence, not actual return behaviour.", body))

story.append(Paragraph("3.2 Pre-purchase consultation and advisory service", h2))
story.append(Paragraph(
    "<b>Evidence.</b> The evidence base is weaker. The peer-reviewed literature identified for this review does not "
    "provide a controlled estimate of return reduction attributable to consultation alone. The closest evidence concerns "
    "adoption of circular models: a systematic review of 57 peer-reviewed articles finds that cost, product performance "
    "and condition, lack of ownership and social acceptance are the most frequently named barriers (Consumer Resistance "
    "to Circular Fashion, 2025). That supports the value of clear communication and trust, but does not isolate "
    "consultation as a return-reduction intervention. Brand disclosures and practitioner accounts describe better "
    "outcomes where advice is embedded in the journey, but these are not independently verified.", body))
story.append(Paragraph("3.3 Take-back, resale and trade-in programmes", h2))
story.append(Paragraph(
    "<b>Evidence.</b> WRAP\u2019s 2026 measurement programme, run with eBay, Reskinned and four UK clothing brands (M&amp;S, "
    "Nobodys Child, Oliver Bonas and N Brown Group/Jacamo), tracked five resale schemes across pre- and post-consumer "
    "stock from 2024 to 2025 for at least five months and up to a year (WRAP, 2026). It reports a \u00a3300 uplift in customer "
    "lifetime value where customers participated in resale takeback, a 77.4% return-to-purchase rate in one scheme, and "
    "a \u00a32.3bn UK resale revenue opportunity. This is independent NGO measurement of real pilots, stronger than vendor "
    "claims, but it is one programme, short relative to a fashion season, and relies on partner-reported data.", body))
story.append(Paragraph(
    "<b>An accounting distinction and its economics.</b> A take-back programme can increase the measured return rate while "
    "reducing net new production, because a customer who would otherwise have kept or discarded an item now returns it. "
    "It can also reduce returns of new items by offering an alternative to buying; neither effect should be claimed "
    "without a counterfactual. Research summarised in the circular fashion literature suggests retailers and brands "
    "typically retain only 25\u201340% of an item\u2019s original selling price in the secondary market, and that resale costs "
    "can reach at least \u00a35\u2013\u00a37 per item outside charity retail (PwC, as cited in Retail Gazette, 2026). The Ellen "
    "MacArthur Foundation (2021) similarly warns that resale and rental do not automatically decouple revenue from "
    "production, and that reverse logistics and sorting capability are usually the binding constraint.", body))

story.append(Paragraph("3.4 Subscription rental and access-based models", h2))
story.append(Paragraph(
    "<b>Evidence.</b> Relenda (2022) studied a former fashion-rental company for everyday garments through interviews and "
    "operational data. The strongest barrier was perceived price: renting everyday clothes was seen as too expensive. "
    "Acquisition and retention were also difficult; only 20\u201330% of new customers stayed longer than two to three months, "
    "which was not enough to return the acquisition investment. Inventory quality was the most serious operational "
    "problem, because stock invariably became less attractive over the rental cycle. A systematic review of 57 articles "
    "reaches a similar conclusion from the demand side, with cost or price the most frequently named barrier (Consumer "
    "Resistance to Circular Fashion, 2025).", body))
story.append(Paragraph(
    "<b>Mechanism and limits.</b> Rental can raise utilisation of existing stock and reduce new production if displacement "
    "is real, but return-rate metrics do not translate: a rental customer returns items by design, so a low return rate "
    "is not the objective. The objectives are utilisation, revenue per item and displacement of new purchases. Hygiene, "
    "condition, sizing and turnaround time directly affect retention. The case is single-company and retrospective, so "
    "it illustrates failure modes more reliably than typical performance.", body))

story.append(Paragraph("3.5 Return-policy and order design", h2))
story.append(Paragraph(
    "<b>Evidence.</b> The direction of the effect is supported but the size is not well established. The EEA notes that "
    "offering free returns up to 30, 50 or more days after purchase significantly affects resale potential, and that "
    "limiting the return period can increase the probability that an eventual return can be sold again (European "
    "Environment Agency, 2024). This is conditional: a shorter window helps resale economics but may increase complaints, "
    "reduce conversion and create regulatory risk. No peer-reviewed estimate of the return-rate effect of window length "
    "was identified. Quantity limits and delivery timing are plausibly effective against bracketing, but evidence is "
    "mostly practitioner-reported. In-store returns carry lower friction and higher recovery rates, and the EEA notes "
    "that online return rates are up to three times the physical-store rate, making store-based returns an asset for "
    "hybrids (European Environment Agency, 2024).", body))
story.append(Paragraph("3.6 Reverse-logistics consolidation and in-store return networks", h2))
story.append(Paragraph(
    "<b>Evidence.</b> This is the least studied family for return-rate reduction and the best evidenced for cost and "
    "recovery. The EEA documents that most returned textiles are resold or sold in outlets, but that a substantial share "
    "is destroyed, and that handling complexity and the absence of local sorting and cleaning infrastructure are major "
    "constraints (European Environment Agency, 2024). The Ellen MacArthur Foundation (2021) makes the same point "
    "structurally: fashion logistics are optimised for one-way production, and effective reverse logistics is missing in "
    "many geographies. WRAP\u2019s programme found that different stock streams offer different operational plays, and that "
    "measurement design determines whether a scheme can be optimised. Cost savings claims from logistics providers are "
    "vendor-published and were not treated as reliable.", body))
story.append(Paragraph(
    "<b>Mechanism and limits.</b> Consolidation reduces transport cost per return and can enable faster collection, but it "
    "does not reduce the number of returns; it changes their cost and recoverability. Benefits depend heavily on geography, "
    "and cross-border returns are materially harder because of customs, labeling and consumer-law variation.", body))

# ---------------------------------------------------------------- 4. Matrix
story.append(Paragraph("4. Summary matrix: interventions, applicability and limitations", h1))
story.append(Paragraph(
    "Table 2 lists the six interventions against applicability conditions and known limitations. Grades follow section 1; "
    "the matrix is a judgement aid, not a scorecard.", body))
story.append(Paragraph("Table 2. Summary matrix of interventions", h2))

matrix_header = [Paragraph(x, cell_h) for x in [
    "#", "Intervention", "Applicability conditions", "Evidence and quality", "Known limitations and feasibility notes"]]
matrix_rows = [
    ["1", "Fit information and sizing technology",
     "Fit-sensitive categories; DTC or first-party data; sufficient SKU and size coverage; returns data available",
     "Randomised field experiment at one online apparel retailer: conversion and order value up, returns and multi-size orders down (Gallino and Moreno, 2018). Peer reviewed; single retailer, measurement-based tool.",
     "Accuracy varies by garment and model; photorealistic AR is less proven than measurement-based fit; vendor claims of 25\u201360% lack controls; pilot required."],
    ["2", "Pre-purchase consultation and advice",
     "High-value or low-volume categories; loyal or high-intent customers; trained staff or scalable digital advice",
     "No controlled estimate identified. Adoption barriers documented across 57 articles (cost, condition, ownership, social acceptance) (Consumer Resistance to Circular Fashion, 2025). Practitioner accounts only.",
     "Labour-intensive and costly per interaction; quality-dependent; scale limits; best combined with a fit tool, not a substitute."],
    ["3", "Take-back, resale and trade-in",
     "Brand owns customer relationship; route to market for pre-owned goods; stable assortment; item values covering processing cost",
     "NGO measurement of five schemes across four UK brands: \u00a3300 lifetime-value uplift and 77.4% return-to-purchase in one scheme; \u00a32.3bn UK opportunity (WRAP, 2026). Independent programme, short duration, partner-reported.",
     "May raise measured returns while reducing net new production; secondary-price retention often 25\u201340% and costs \u2265\u00a35\u2013\u00a37 per item; needs sorting, cleaning and pricing capability."],
    ["4", "Subscription rental",
     "Frequent-wear categories; dense urban demand; strong cleaning, repair and turnaround capability; accepted price point",
     "Single former rental company: only 20\u201330% of new customers retained beyond two to three months; inventory quality declined (Relenda, 2022). Systematic review confirms cost and condition as leading barriers (2025).",
     "Return flows are built in, so return rate is not the objective; objectives are utilisation, revenue per item and displacement; hygiene and condition risks; single-company case."],
    ["5", "Return-policy and order design",
     "All channels; segmented by category, price and customer history; legal and consumer-law review available",
     "Longer free-return windows can reduce resale value; shorter windows can improve resaleability (European Environment Agency, 2024). No peer-reviewed return-rate estimate identified.",
     "Trades off conversion, trust and cost; reputational risk if applied uniformly; regulatory variation; best as segmented policy with clear communication."],
    ["6", "Reverse-logistics consolidation and in-store returns",
     "High return density; urban or store-network footprint; partner contracts; local sorting and cleaning capability",
     "Most returned textiles are resold or outlet-sold, but a substantial share is destroyed; reverse logistics is the binding constraint (European Environment Agency, 2024; Ellen MacArthur Foundation, 2021). Cost claims from logistics providers are vendor-published.",
     "Changes cost and recoverability, not the number of returns; cross-border complexity; benefit depends on density; requires data sharing and partner integration."],
]
data = [matrix_header] + [
    [Paragraph(r[0], cell_b), Paragraph(r[1], cell_b), Paragraph(r[2], cell),
     Paragraph(r[3], cell), Paragraph(r[4], cell)] for r in matrix_rows
]
t2 = Table(data, colWidths=[16, 78, 112, 152, 129], repeatRows=1)
t2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(t2)
story.append(Spacer(1, 3))
story.append(Paragraph(
    "Note: applicability conditions describe where evidence or operational logic supports use; they are not a recommendation "
    "to deploy in every context. Evidence quality is graded by design, not by outcome size.", small))

# ---------------------------------------------------------------- 5. Feasibility by model
story.append(Paragraph("5. Feasibility across business models", h1))
story.append(Paragraph(
    "The same intervention has a different cost and risk profile depending on the business model. DTC offers the "
    "strongest data and control: first-party browse, sizing, returns and reason data allow genuine control-group tests, "
    "at moderate to high technology and service cost, with direct margin capture. Fit information, consultation, "
    "segmented return policy and owned reverse logistics fit best; the main risks are technology cost and return-rate "
    "optimism. Marketplace resale achieves scale but weak causal control, because pooled data are lagged and platform "
    "policy dominates; take-back, resale, policy design and condition standards are the practical levers. Subscription "
    "rental has good utilisation and condition data but endogenous returns, high cleaning and repair costs, and "
    "unforgiving unit economics. Hybrids have mixed data and moderate cost from existing store footprint, and can use "
    "in-store returns, consolidation, in-store fit advice and resale of store returns.", body))

# ---------------------------------------------------------------- 6. Barriers
story.append(Paragraph("6. Barriers, uncertainty and measurement cautions", h1))
story.append(Paragraph(
    "<b>Technology cost.</b> Fit tools and try-on systems carry integration, content and maintenance costs that scale with "
    "SKU count and channel complexity. A tool that works in one category may need separate calibration for another. The "
    "relevant question is cost per avoided return, which depends on average order value and margin; no public dataset "
    "found here permits that calculation across categories.", body))
story.append(Paragraph(
    "<b>Cross-border logistics complexity.</b> Returns move differently across markets because of customs, labeling, "
    "consumer-law variation and carrier contracts. A policy that works in one country may be illegal or uneconomic in "
    "another. The EEA\u2019s finding that returned and unsold textiles are handled very differently across Europe reflects "
    "this, including the absence of local sorting and cleaning capacity (European Environment Agency, 2024).", body))
story.append(Paragraph(
    "<b>Measurement cautions.</b> Denominators differ (orders, units, value), so published rates are not additive. Many "
    "programmes lack a control group, so observed reductions may reflect seasonality, assortment changes or promotions. "
    "Take-back can raise the measured return rate while improving net outcomes, so the metric must be defined first. "
    "Vendor results are selected for success. Where data are limited, this report flags uncertainty rather than inferring "
    "an effect size.", body))
story.append(Paragraph(
    "<b>Greenwashing risk.</b> Returning more items is not automatically better for the environment: a scheme that "
    "collects low-value items and destroys or downcycles them can raise transport and processing impacts while producing "
    "a sustainability narrative. The EEA\u2019s estimate that 4\u20139% of textiles placed on the European market are destroyed "
    "before use (264,000\u2013594,000 tonnes a year) shows why recovery must be real to count (European Environment Agency, "
    "2024).", body))

# ---------------------------------------------------------------- 7. Conclusions
story.append(Paragraph("7. Conclusions and implications", h1))
story.append(Paragraph(
    "Return-rate reduction is achievable, but it is a portfolio problem rather than a single purchase. Three conclusions "
    "follow. Fit information is the most defensible starting point where the category is fit-sensitive and the brand "
    "controls the customer journey: it has randomised support and a clear mechanism. Take-back and resale can be "
    "economically rational and can reduce net new production, but should be evaluated on recovered value and displacement, "
    "not the return-rate figure alone. Logistics design determines whether returns are recoverable or disposable, and is "
    "often the lowest-visibility, highest-leverage investment.", body))
story.append(Paragraph(
    "For practitioners, a defensible sequence is: define the metric (return rate by orders and by value, plus return cost "
    "and recovery rate); establish a baseline by category and channel; pilot two or three interventions against a control "
    "group for at least one full season; pre-register success criteria; and report results with the denominator stated. "
    "Vendor claims and trade-press figures can inform pilot design, not targets. Where a control is impossible, a stepped "
    "rollout with matched stores or categories is a weaker but usable alternative.", body))
story.append(Paragraph(
    "The main uncertainty is effect size. The review found credible evidence that fit information reduces returns in at "
    "least one large retailer, and credible evidence that take-back can create value, but no body of independent, "
    "replicated estimates that would support a single industry-wide reduction figure. Anyone quoting one should be asked "
    "for the denominator, the control and the period.", body))

# ---------------------------------------------------------------- references
story.append(Paragraph("References", h1))
refs = [
    "Appriss Retail and Deloitte (2024). <i>2024 Returns Report</i>. Appriss Retail.",
    "Consumer Resistance to Circular Fashion: A Systematic Literature Review of Consumer Barriers and Innovation Resistance in Circular Business Models (2025). <i>Business Strategy and the Environment</i>. Wiley. https://doi.org/10.1002/bse.70769",
    "Coresight Research (2023). <i>The True Cost of Apparel Returns</i>. Coresight Research.",
    "Ellen MacArthur Foundation (2021). <i>Circular Business Models: Redefining Growth for a Thriving Textile Economy</i>. Ellen MacArthur Foundation.",
    "European Environment Agency (2024). <i>The destruction of returned and unsold textiles in Europe\u2019s circular economy</i>. EEA briefing, 4 March 2024. https://www.eea.europa.eu/en/analysis/publications/the-destruction-of-returned-and-unsold-textiles-in-europes-circular-economy",
    "Gallino, S. and Moreno, A. (2018). The value of fit information in online retail: Evidence from a randomized field experiment. <i>Manufacturing &amp; Service Operations Management</i>, 20(4), 767\u2013787. https://pubsonline.informs.org/doi/10.1287/msom.2017.0686",
    "GermanFashion Modeverband (2025). Return-rate data for the German fashion online channel. GermanFashion Modeverband.",
    "Loop Returns (2024). <i>Winter 2024 Benchmark: Apparel Returns</i>. Loop Returns.",
    "National Retail Federation and Happy Returns (2024). <i>2024 Retail Returns Landscape</i>. NRF and Happy Returns.",
    "Relenda, C. (2022). Drivers and barriers to fashion rental for everyday garments: an empirical analysis of a former fashion-rental company. Taylor &amp; Francis. https://doi.org/10.1080/15487733.2022.2065774",
    "Retail Economics and ZigZag (2025). Clothing return-rate data for UK online fashion. Retail Economics / ZigZag.",
    "Return Prime (2024). Online fashion and footwear return-rate estimate for India. Return Prime.",
    "WRAP (2026). <i>Turning resale ambition into evidence-backed action</i>. Case study. Waste and Resources Action Programme, 9 November 2026. https://www.wrap.ngo/resources/case-study/turning-resale-ambition-evidence-backed-action",
    "Yocabe (2026). Marketplace return rates across thirteen European markets. Yocabe.",
    "CCTV News and People\u2019s Daily (2025). Reporting on online women\u2019s apparel return rates in China. CCTV News / People\u2019s Daily.",
]
for i, r in enumerate(refs, 1):
    story.append(Paragraph(
        '<font name="Helvetica-Bold">[%d]</font>&nbsp; %s' % (i, r),
        ParagraphStyle("ref", parent=small, leftIndent=16, firstLineIndent=-16, spaceAfter=3, alignment=TA_LEFT)))

story.append(Spacer(1, 6))
story.append(Paragraph(
    "<b>About this report.</b> Prepared as an independent research deliverable from publicly available sources. No "
    "proprietary retailer data, client data or sponsor funding were used. Figures are attributed to their source as "
    "published; where sources use different definitions, the report states the difference rather than reconciling it. "
    "This report makes no investment or procurement recommendation.", small))

doc.build(story)
print("built", OUT, os.path.getsize(OUT))
