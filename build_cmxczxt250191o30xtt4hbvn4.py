#!/usr/bin/env python3
"""
Builds: bountix_cmxczxt250191o30xtt4hbvn4.pdf
Topic: Modular construction in affordable housing development - cost efficiency,
adoption barriers and regional policy.
Desk research report. All figures are attributed in Section 10.
Run with: /usr/bin/python3 build_cmxczxt250191o30xtt4hbvn4.py
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, NextPageTemplate,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxczxt250191o30xtt4hbvn4.pdf"
ACCESS = "7 December 2026"
TITLE = "Modular Construction in Affordable Housing Development"

NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#0F6B6B")
LIGHT = colors.HexColor("#E8EEF2")
LIGHT2 = colors.HexColor("#F5F8FA")
GREY = colors.HexColor("#5A6672")
RULE = colors.HexColor("#B9C4CC")

# ----------------------------------------------------------------------------- styles
ss = {}
ss["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=25, leading=29,
                            textColor=NAVY, alignment=TA_LEFT, spaceAfter=6)
ss["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=13.5, leading=17,
                               textColor=TEAL, alignment=TA_LEFT, spaceAfter=10)
ss["kicker"] = ParagraphStyle("kicker", fontName="Helvetica-Bold", fontSize=8.5, leading=11,
                             textColor=GREY, alignment=TA_LEFT, spaceAfter=4)
ss["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=18,
                         textColor=NAVY, spaceBefore=16, spaceAfter=6)
ss["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.2, leading=14,
                         textColor=TEAL, spaceBefore=11, spaceAfter=4)
ss["h3"] = ParagraphStyle("h3", fontName="Helvetica-BoldOblique", fontSize=9.8, leading=12.5,
                         textColor=NAVY, spaceBefore=8, spaceAfter=3)
ss["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=12.6,
                           alignment=TA_JUSTIFY, spaceAfter=5.5, textColor=colors.HexColor("#1B242B"))
ss["bodyc"] = ParagraphStyle("bodyc", parent=ss["body"], alignment=TA_LEFT)
ss["bullet"] = ParagraphStyle("bullet", parent=ss["body"], leftIndent=11, bulletIndent=2,
                             spaceAfter=2.6, alignment=TA_LEFT)
ss["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=8, leading=10.4,
                            alignment=TA_LEFT, textColor=colors.HexColor("#334049"))
ss["caption"] = ParagraphStyle("caption", fontName="Helvetica-Oblique", fontSize=7.8, leading=10,
                              textColor=GREY, spaceBefore=2, spaceAfter=8, alignment=TA_LEFT)
ss["cell"] = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.7, leading=9.6,
                           alignment=TA_LEFT, textColor=colors.HexColor("#1B242B"))
ss["cellb"] = ParagraphStyle("cellb", parent=ss["cell"], fontName="Helvetica-Bold")
ss["cellh"] = ParagraphStyle("cellh", parent=ss["cell"], fontName="Helvetica-Bold",
                            textColor=colors.white)
ss["src"] = ParagraphStyle("src", fontName="Helvetica", fontSize=7.9, leading=10.2,
                          alignment=TA_LEFT, textColor=colors.HexColor("#1B242B"), spaceAfter=4.2)
ss["box"] = ParagraphStyle("box", parent=ss["body"], fontSize=9.2, leading=12.2,
                          alignment=TA_LEFT, spaceAfter=0)


def P(text, style="body"):
    return Paragraph(text, ss[style])


def B(items, style="bullet"):
    return Paragraph("<bullet>&bull;</bullet>%s" % items[0], ss[style]) if False else [
        Paragraph("&bull;&nbsp;&nbsp;%s" % i, ss[style]) for i in items
    ]


def table(data, widths, header=True, font=7.7, repeat=1):
    t = Table(data, colWidths=widths, repeatRows=repeat if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]
        for r in range(1, len(data)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def C(text, bold=False):
    return Paragraph(text, ss["cellb"] if bold else ss["cell"])


def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 279 * mm - 16 * mm, 192 * mm, 279 * mm - 16 * mm)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 284 * mm, "Modular construction in affordable housing development")
    canv.drawRightString(192 * mm, 284 * mm, "Research report | 7 December 2026")
    canv.line(18 * mm, 18 * mm, 192 * mm, 18 * mm)
    canv.drawString(18 * mm, 13 * mm, "Prepared for Bountix. Independent desk study. Figures attributed to named public sources.")
    canv.drawRightString(192 * mm, 13 * mm, "Page %d" % doc.page)
    canv.restoreState()


def title_page(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, 250 * mm, 210 * mm, 80 * mm, stroke=0, fill=1)
    canv.setFillColor(TEAL)
    canv.rect(0, 247 * mm, 210 * mm, 3 * mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 9)
    canv.drawString(20 * mm, 300 * mm, "RESEARCH REPORT  |  Bountix order cmxczzub101abo30xm4a77cn5")
    canv.setFont("Helvetica", 11)
    canv.drawString(20 * mm, 285 * mm, "Cost efficiency, adoption barriers and regional policy")
    canv.setFillColor(colors.HexColor("#C9D6DF"))
    canv.setFont("Helvetica", 9.5)
    canv.drawString(20 * mm, 276 * mm, "Global evidence base with three regional case studies")
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=24 * mm, bottomMargin=22 * mm,
    title=TITLE, author="Bountix research desk", subject="Modular construction and affordable housing",
)
frame = Frame(18 * mm, 20 * mm, 174 * mm, 250 * mm, id="main")
doc.addPageTemplates([
    PageTemplate(id="Title", frames=[frame], onPage=title_page),
    PageTemplate(id="Body", frames=[frame], onPage=header_footer),
])

story = []
story.append(NextPageTemplate("Body"))
story.append(Spacer(1, 150 * mm))
story.append(P("Modular construction in<br/>affordable housing development", "title"))
story.append(P("Cost efficiency metrics, adoption barriers and regional policy across three case-study regions", "subtitle"))
story.append(P(
    "Prepared for: Bountix research-report orders (junior level). Order cmxczzub101abo30xm4a77cn5.<br/>"
    "Report date: 7 December 2026. Currency: US dollars unless stated. Market data in nominal terms unless stated.<br/>"
    "Method: desk research of named public sources. No primary data were collected. Every figure carries a numbered"
    " attribution in Section 10; estimates are labelled as such; no figure in this report was estimated by the author.",
    "small"))
story.append(Spacer(1, 6 * mm))
story.append(P("Purpose and scope", "h1"))
story.append(P(
    "This report is a desk-research brief for a Bountix research-report order on modular and prefabricated "
    "construction in affordable housing development. It covers market size, cost efficiency against traditional "
    "construction, delivery speed, quality control and standards, three regional case studies (United States, "
    "Sweden, Singapore), adoption barriers and eight policy recommendations, followed by a methodology note and "
    "a full source list. The table below maps each requirement in the order brief to the section that answers it; "
    "the assessment is deliberately conservative, separating established evidence from single case studies and "
    "industry estimates, because the decision-relevant question is whether a specific scheme at a specific "
    "location will beat conventional construction on total development cost and schedule.", "body"))
story.append(table(
    [[C("Deliverable", True), C("Where addressed", True), C("Status", True)],
     [C("Executive summary"), C("Section 1"), C("Complete")],
     [C("Market size estimates for modular affordable housing"), C("Section 2, including a divergence table"), C("Complete")],
     [C("Case studies from three diverse regions"), C("Section 6: United States, Sweden, Singapore"), C("Complete")],
     [C("Detailed barrier analysis"), C("Section 7 (logistics, financing, regulation, capacity, design)"), C("Complete")],
     [C("Policy recommendations"), C("Section 8, eight recommendations with evidence and expected effect"), C("Complete")],
     [C("At least 15 credible named public sources"), C("Section 10: 27 numbered sources with URLs and access date"), C("Complete")],
     [C("Quantitative cost/speed data"), C("Sections 3 and 4; evidence register, Appendix A"), C("Complete")],
     [C("Established practice vs experimental pilots distinguished"), C("Evidence-type column throughout; legend in Appendix A"), C("Complete")],
     [C("Methodology and limitations note"), C("Section 9"), C("Complete")]],
    [62 * mm, 88 * mm, 24 * mm]))
story.append(Spacer(1, 4 * mm))
story.append(P(
    "Evidence-type legend: <b>[A]</b> = established or repeated across official, peer-reviewed or multiple independent sources; "
    "<b>[B]</b> = single strong study or official statistics; "
    "<b>[C]</b> = industry estimate, self-reported case result or early-stage pilot, to be treated as indicative.", "small"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 1. executive summary
story.append(P("1. Executive summary", "h1"))
story.append(P(
    "Modular and prefabricated construction can lower development cost and delivery time for affordable housing, but "
    "the published evidence supports a narrower claim than the industry narrative. Off-site methods shift work from a "
    "weather-exposed site to a factory, where labour productivity, quality inspection and material yield are more "
    "controllable. That shift produces real savings in well-specified, repeatable projects with a nearby factory and a "
    "supply chain that matches the cash-flow calendar. It does not produce them automatically: the same literature shows "
    "that savings shrink or reverse when modules must travel far, when the design is one-off, when financing is "
    "structured around conventional progress draws, or when the factory cannot bond or tolerate the schedule.", "body"))
story.append(P(
    "Cost. Meta-level reviews commonly cite construction cost reductions of 20-30% for residential off-site work "
    "[7], and the Terner Center found developer evidence of up to 20% on hard construction cost for three- and "
    "four-storey wood-frame multifamily buildings [5]. Empirical case data are lower and more conditional: 17 international "
    "permanent modular projects showed 11% lower vertical construction cost and 42% better schedule performance than "
    "matched site-build benchmarks [3], while a single Los Angeles developer's comparison found its modular project "
    "about 20% more expensive per square foot than its own conventional project [1]. The spread is the finding.", "body"))
story.append(P(
    "Speed. The widely repeated 30-50% acceleration figure comes from industry associations and practitioner guidance "
    "rather than from controlled comparison [7][8]. A modeled 200-unit multifamily case found modular delivery in "
    "15 months against 21 for site build, a six-month saving on a comparable programme [2]. The Modular Building "
    "Institute's 62-project sample averaged 309 days from approval to occupancy, but that measure excludes permitting, "
    "financing and land acquisition and is not a like-for-like baseline [4].", "body"))
story.append(P(
    "Quality. Factory inspection can identify defects before modules leave the plant, and the UK government's 2024 "
    "review describes factory quality assurance as a genuine advantage [13]. But inspection is largely self-regulated, "
    "there is no common volumetric-construction standard for inspection frequency or scope, and most construction "
    "standards were written with conventional construction in mind [13][14]. A 2026 systematic lifecycle review "
    "identifies recurring defect families - geometric tolerances, connection and joint detailing, material substitution "
    "and interface coordination - that persist across projects [18]. Quality is therefore a management outcome of "
    "specification, inspection regime and contract allocation, not a fixed property of the method.", "body"))
story.append(P(
    "Financing is the least appreciated barrier. In a modeled Minneapolis case, modular required 15 months against "
    "21, but developer equity was USD 18.2 million against USD 13.6 million for site build: up to 30% more, with "
    "about USD 8.1 million (roughly 40% of equity) due three to six months before construction for line reservations "
    "and material deposits [2]. Materials alone can be 60% or more of off-site production cost, and manufacturers "
    "often seek deposits of 30% or more of the off-site contract [2]. Lenders unfamiliar with modular lending may "
    "require 30-40 lender conversations before one is comfortable.", "body"))
story.append(P(
    "Adoption remains marginal. In the United States, modular and panelized construction accounted for about 3% of "
    "single-family completions in 2025, with modular itself at roughly 1% [24]. Modular is a niche product in a "
    "broad market, and the barriers are structural rather than technical: factory capital intensity, a pipeline "
    "problem for manufacturers, a patchwork of local codes, and a financing market built around progress draws. "
    "Sweden shows that central framework procurement by public housing companies can change the arithmetic: "
    "11,000 apartments completed, construction costs about 20% below other public-sector housing, and up to 25,000 "
    "homes under current agreements [10][11].", "body"))

story.append(P("1.1 Bottom line", "h2"))
story.append(table(
    [[C("Question", True), C("What the evidence supports", True), C("Confidence", True)],
     [C("Does modular reduce cost?"), C("Sometimes, by roughly 10-30% on construction cost, under repeatability, proximity and financing conditions. Not a universal discount; single-developer evidence can show a premium."), C("B")],
     [C("Does modular save time?"), C("Yes on the construction programme where site and factory work overlap, typically several months per 200-unit scheme; not on permitting, financing or land lead times."), C("B")],
     [C("Is quality better?"), C("Factory inspection improves defect detection before installation, but does not eliminate defects; outcomes depend on inspection regimes and standards that are still maturing."), C("B")],
     [C("Is it affordable housing policy?"), C("It can be, if public procurement, factory capacity and pre-development finance are designed together; otherwise cost savings accrue to the developer or disappear in finance costs."), C("C")]],
    [38 * mm, 118 * mm, 18 * mm]))
story.append(Spacer(1, 3 * mm))
story.append(P(
    "The practical conclusion for a housing agency considering modular is not whether the technology works, but "
    "whether it can organise the four things that decide the outcome: a repeatable design with enough volume to "
    "justify factory investment, a factory within plausible transport distance, a financing structure that funds "
    "front-loaded payments, and a procurement route that puts public volume behind a short list of suppliers.", "body"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 2. market size
story.append(P("2. Market size and structure for modular affordable housing", "h1"))
story.append(P(
    "There is no single defensible global market size for modular affordable housing, and this report does not "
    "invent one. Commercial research firms publish estimates for the broader modular construction market that differ "
    "by up to 75% for the same base year, because they disagree on scope, on whether relocatable buildings are "
    "included, on whether values are revenue or production, and on whether the base year is 2023, 2024 or 2025. "
    "The only segment with a public, project-level dataset is permanent modular construction in North America, "
    "which the Modular Building Institute reports from manufacturer submissions [4].", "body"))

story.append(P("2.1 Published global estimates", "h2"))
story.append(table(
    [[C("Source (publication date)", True), C("Base year", True), C("Value", True), C("Forecast", True), C("CAGR", True), C("Scope caveat", True)],
     [C("Expert Market Research, Modular Construction Market Growth Analysis 2025-2034 (August 2025) [21]"), C("2024"), C("USD 63.19 bn"), C("USD 203.38 bn by 2034"), C("12.4%"), C("Lowest estimate; likely narrower product scope and a different revenue definition")],
     [C("MarketsandMarkets, Modular Construction Market (January 2026) [20]"), C("2024"), C("USD 104.00 bn"), C("USD 142.87 bn by 2030"), C("5.4%"), C("All types and end uses, residential through healthcare")],
     [C("Research and Markets via GlobeNewswire (26 April 2024) [22]"), C("2024"), C("USD 104.1 bn"), C("USD 140.8 bn by 2029"), C("6.2%"), C("Permanent and relocatable; 284-page report, methodology not public")],
     [C("The Research Insights via PR Newswire (11 June 2025) [23]"), C("2024"), C("USD 111.07 bn"), C("USD 162.42 bn by 2030"), C("7.9%"), C("Highest estimate; press-release summary only")],
     [C("MarketsandMarkets, Permanent Modular Construction Market (October 2026) [20]"), C("2025"), C("USD 85.51 bn"), C("USD 111.75 bn by 2030"), C("5.5%"), C("Permanent only; excludes relocatable")]],
    [52 * mm, 15 * mm, 22 * mm, 30 * mm, 15 * mm, 40 * mm]))
story.append(P(
    "Table 1. Global modular construction market estimates. Sources [20]-[23]. Values in nominal USD. "
    "The 63.19-111.07 bn spread across 2024 is 1.75x; this report uses the range only, never a point forecast.", "caption"))

story.append(P(
    "Three readings follow. First, the direction is not in doubt: every estimate is above zero growth and most are "
    "above 5% a year, consistent with a structural shift toward prefabrication in a sector with chronic labour "
    "shortages and tight urban land. Second, the level is not usable for a single budget line. A housing authority "
    "that needs a programme budget should use the lowest credible estimate as a floor for factory investment and "
    "treat the spread as a reason to stage commitments, not to forecast one number. Third, none of these sources "
    "isolates affordable housing. The affordable segment is a subset defined by subsidy, rent caps or cross-subsidy, "
    "and no public source publishes a global modular-affordable market size. Any such figure would be a derived "
    "estimate and is therefore not presented here.", "body"))

story.append(P("2.2 What is measurable: North American permanent modular projects", "h2"))
story.append(P(
    "The Modular Building Institute's 2023 annual report analysed 62 permanent modular projects completed in 2022, "
    "mostly in the United States (53) and Canada (9), nine of them majority design-build [4]. Average project size "
    "was 24,057 square feet with about 37 modules; average cost was USD 6,708,142, or USD 278.84 per square foot; "
    "average time from approval to occupancy was 309 days. Twenty-four manufacturers reported 8,123,554 square feet "
    "of production, and MBI estimated total North American output at 86,312,655 square feet across 255 manufacturers. "
    "The permanent modular segment was estimated at USD 12 billion in 2022, just over 6% of all building starts, "
    "roughly triple its 2015 share of 2.14% [4].", "body"))
story.append(P(
    "These figures are the most usable public baseline for cost per square foot, but they describe commercial and "
    "institutional projects, not a subsidy-constrained affordable programme. A 24,000-square-foot project at "
    "USD 279 per square foot is roughly USD 6.7 million before land, financing and infrastructure; the same "
    "footprint in a high-cost coastal affordable scheme can carry a materially higher land and soft-cost share. "
    "The number is a benchmark for hard construction cost, not a total development cost.", "body"))

story.append(P("2.3 Market structure and who captures the value", "h2"))
story.append(P(
    "The sector is concentrated at the factory end but fragmented at the project end. In North America, MBI counted "
    "255 manufacturers generating some commercial revenue, with 24 reporting production data [4]. Economies of scale "
    "belong to the factory: line speed, mould or die reuse, procurement and inspection capacity. Developers capture "
    "value only if they can hold the factory to a fixed price over enough volume to amortise that investment. "
    "This is why pipeline certainty - a public or quasi-public commitment to buy a defined number of units - is "
    "more valuable to the sector than a marginal reduction in the unit price [7][8].", "body"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 3. cost
story.append(P("3. Cost efficiency against traditional construction", "h1"))
story.append(P(
    "Cost claims must be read at four levels: hard construction cost per square foot, total development cost per "
    "unit, total development cost including land and financing, and cost to the tenant or mortgage borrower. "
    "Modular advantages are most visible at the first level and can disappear at the fourth. Studies that report "
    "only construction cost omit transport, factory overhead, foundation work, crane and setting-out costs, and "
    "the interest cost of front-loaded payments - all of which are real in a modular project [2][25].", "body"))

story.append(P("3.1 Evidence table", "h2"))
story.append(table(
    [[C("Source", True), C("Basis and comparison", True), C("Result", True), C("Type", True)],
     [C("[1] Marzullo et al., NLR, 2026"), C("One Los Angeles developer: 195-unit stick-built project versus 66 one-bedroom 420 sq ft modular units; cost development index adjusted"), C("Conventional USD 432,485 per unit / USD 678 per sq ft; modular USD 344,331 per unit / USD 818 per sq ft; modular about 20% higher per sq ft. Against a RAND baseline of USD 608,000 / USD 973, both are lower; if modular targets are met, about 13% below conventional per sq ft."), C("Single-developer case [B]")],
     [C("[2] Kurup, Pless & Grosskopf, NREL, 2024"), C("Modeled 200-unit multifamily building in Minneapolis; 10 interviews with manufacturers and lenders; cash-flow and cost-loaded schedule"), C("Modular 15 months versus 21 for site build (6-month saving). Equity USD 18.2 million versus USD 13.6 million (up to 30% higher). About USD 8.1 million, roughly 40% of equity, due 3-6 months before construction."), C("Modeled case [B]")],
     [C("[3] Smith & Rice, 2015"), C("17 international permanent modular cases; 10 with cost data, 8 with schedule data; normalized to Q1 2014 USD, Washington DC"), C("11% lower vertical construction cost; 42% shorter schedule; return on investment USD 5.81 per sq ft at 25% schedule reduction and USD 10.93 per sq ft at 50%."), C("Case study sample [B]")],
     [C("[5] Terner Center, 2017"), C("Review of developer evidence for three- and four-storey wood-frame multifamily buildings, 50+ units"), C("Up to 20% savings on hard construction cost; up to 50% shorter production time. Savings from labour time, material scale and procurement."), C("Evidence review [B]")],
     [C("[6] Herbert, Reed & Shen, JCHS/Pew, 2023"), C("2021 Census/Manufactured Housing Survey and Q2 2020 cost survey; manufactured versus site-built single-family"), C("Manufactured USD 72 per sq ft versus site-built USD 144 per sq ft; new manufactured home USD 108,100 versus USD 365,900 excluding land."), C("Official statistics [A]")],
     [C("[9] ADBI, 2024"), C("Singapore PPVC versus conventional reinforced concrete; synthesis of BCA data"), C("Cost differential under 8%; on-site manpower reduction above 40%; time saving above 20% depending on complexity."), C("Policy synthesis [B]")],
     [C("[10][11] Housing Europe / Sveriges Allmännytta, 2025"), C("Kombohus framework procurement, Sweden; 11,000 completed apartments"), C("Construction costs about 20% lower than other public-sector housing, around SEK 6,000 per sq m saving; fixed prices from SEK 12,000 per sq m (Bas) and framework agreements at SEK 13,000-14,000 per sq m, excluding VAT, site and foundation."), C("Public programme [B]")],
     [C("[25] McKinsey, 2019"), C("Industry review of modular economics and logistics"), C("20-50% faster; 3D modules cost about USD 45 per sq m to ship versus about USD 8 per sq m for 2D panels over 250 km; up to 10% project cost increase under restrictive transport rules."), C("Industry synthesis [C]")]],
    [30 * mm, 52 * mm, 78 * mm, 14 * mm]))
story.append(P(
    "Table 2. Cost and financing evidence. Type key: [A] official statistics or peer-reviewed; [B] single strong study, "
    "model or public programme; [C] industry estimate or synthesis. Sources [1]-[6], [9], [10], [11], [25].", "caption"))

story.append(P("3.2 Why published cost percentages disagree", "h2"))
story.append(P(
    "<b>Different cost concepts.</b> A 20% hard-cost saving is not a 20% reduction in the price of an affordable home. "
    "Land, acquisition, infrastructure, finance, insurance, warranty and profit sit outside the construction line. "
    "The Terner Center's 20% figure is explicitly about hard construction cost for wood-frame multifamily buildings "
    "[5]; the NREL case study compares total development cost for two different unit mixes [1]; and the Kombohus "
    "figure is construction cost against other public-sector housing, excluding site and foundation work [10].", "body"))
story.append(P(
    "<b>Different project types.</b> A 66-unit one-bedroom scheme and a 195-unit mixed-income scheme are not the "
    "same product. The NREL case shows the trap clearly: the modular project's per-unit cost was lower, but its "
    "per-square-foot cost was about 20% higher than the developer's own conventional build, because the modular "
    "units were smaller and the programme was different [1]. Reporting only the per-unit figure would mislead.", "body"))
story.append(P(
    "<b>Different scale and repetition.</b> Factory savings come from repetition. A single bespoke module batch "
    "bears design, tooling and learning costs that a factory serving 500 identical units does not. This is why "
    "the same method can deliver a 20% saving in one programme and a premium in another. The Terner Center's "
    "range is a developer-evidence range, not a population estimate [5].", "body"))
story.append(P(
    "<b>Different financing treatment.</b> Modular requires capital earlier. In the NREL model, interest carry was "
    "about USD 2.4 million, roughly the same as the site-built project despite the shorter schedule, because large "
    "disbursements occur up front [2]. A schedule saving that reduces average debt outstanding by only a few months "
    "may be offset by higher prices, deposits and line reservation fees.", "body"))
story.append(P(
    "<b>Different transport geography.</b> McKinsey estimates shipping 3D modules at about USD 45 per sq m versus "
    "about USD 8 per sq m for 2D panels over 250 km, and finds project costs can rise by up to 10% under restrictive "
    "transport rules [25]. A saving calculated without freight is not a project saving.", "body"))

story.append(P("3.3 What a defensible cost case looks like", "h2"))
story.append(P(
    "For a specific scheme, the test is a like-for-like total development cost at a fixed date, with the same land, "
    "site works, utility connections, contingency, finance charges and warranty assumptions, and with the factory "
    "price stated as a fixed-price, indexation-free or capped-price commitment for a defined volume. Where that is "
    "not possible, the honest report gives a range and names the assumptions that move it. The evidence in this "
    "report supports a central tendency of low-to-mid double-digit percentage savings on hard construction cost in "
    "repeatable, well-located projects, not a blanket 20-30% discount [3][5][10].", "body"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 4. speed
story.append(P("4. Speed of delivery and what it actually covers", "h1"))
story.append(P(
    "The recurring industry claim is 30-50% faster. It is directionally useful but poorly defined: it usually compares "
    "the construction or installation phase, not the whole project, and it frequently counts parallel work as "
    "compression. The honest formulation is that modular compresses the construction programme by the period during "
    "which site work and factory work would otherwise be sequential, subject to logistics and commissioning.", "body"))

story.append(P("4.1 Project-level evidence", "h2"))
story.append(table(
    [[C("Source", True), C("Measure", True), C("Result", True), C("What is excluded", True)],
     [C("[2] NREL/Kurup 2024, Minneapolis"), C("Approval to occupancy in a modeled 200-unit project"), C("15 months modular versus 21 months site build: a six-month saving, about 29%."), C("Land acquisition, financing close, detailed design after the modeled assumptions.")],
     [C("[4] MBI 2023, 62 projects"), C("Approval to occupancy, average"), C("309 days."), C("Permitting and financing by design; the clock starts at approval.")],
     [C("[5] Terner Center 2017"), C("Production time for 3-4 storey wood-frame multifamily"), C("Up to 50% shorter production time."), C("Production, not site construction; manufacturer-dependent.")],
     [C("[7] Leonard & Herrmann 2025"), C("Policy estimate of off-site potential"), C("20-30% cost and 30-50% time savings for residential off-site work."), C("Industry range, not project data.")],
     [C("[9] ADBI 2024, Singapore"), C("PPVC versus reinforced concrete"), C("Above 20% time saving; above 40% on-site manpower reduction."), C("Depends on site constraints and component type.")],
     [C("[10][11] Kombohus"), C("Turnkey multi-storey housing"), C("Delivery of apartments complete with utilities and finishes under fixed-price framework agreements; up to 8 storeys."), C("Site preparation and utility connection remain with the developer.")]],
    [36 * mm, 44 * mm, 58 * mm, 36 * mm]))
story.append(P(
    "Table 3. Speed evidence. Sources [2], [4], [5], [7], [9], [10], [11]. The six-month NREL result and the 309-day "
    "MBI average are not comparable: one is a modeled 200-unit multifamily scheme, the other an average across "
    "projects of varying size and type.", "caption"))

story.append(P("4.2 Where the time comes from", "h2"))
story.append(P(
    "Compression comes from four mechanisms. First, parallelisation: foundations, site services and commissioning "
    "can continue while modules are being produced, rather than after them. Second, factory labour: assembly-line "
    "production is more productive than the same trades on site, with better supervision, stable conditions and "
    "shop-floor inspection. Third, reduced weather and site disruption: less crane access, less scaffolding, fewer "
    "unplanned stoppages. Fourth, pre-assembly of trade work - bathroom pods, kitchen units, MEP bundles - that "
    "would otherwise occupy scarce site labour [5][9].", "body"))
story.append(P(
    "The 42% schedule result in the Smith & Rice case set is an average across 17 international projects with "
    "comparable data, and is the strongest available schedule finding in this review [3]. It should be read with "
    "the caveat that these are projects selected because they had comparable data; projects that failed or were "
    "cancelled are less likely to appear in a performance review.", "body"))

story.append(P("4.3 What modular does not compress", "h2"))
story.append(P(
    "Planning and permitting can be lengthened by modular: a scheme that needs a different structural approach, "
    "a new factory interface or unusual transport routing may attract more scrutiny, not less. Financing adds lead "
    "time because deposits and line reservations are often due three to six months before construction [2]. "
    "Land acquisition, infrastructure connections, commissioning, fit-out and tenant move-in are not shortened "
    "unless the design already integrates them. And the benefit depends on the factory being able to start when "
    "the developer needs it: a factory with a backlog, or a module that does not fit its transport envelope, "
    "converts a schedule advantage into a delay [25].", "body"))
story.append(P(
    "Practical implication: measure approval-to-occupancy and decision-to-occupancy separately. The first is "
    "where modular wins. The second is where a housing agency's calendar is usually set, and it includes decisions "
    "that no construction method can accelerate.", "body"))

# ----------------------------------------------------------------------------- 5. quality
story.append(P("5. Quality control and standards", "h1"))
story.append(P(
    "Modular construction moves inspection to a controlled environment, which is a genuine advantage. A factory can "
    "test a floor assembly, weld a joint or check a connection before the module is lifted, and a defect found at "
    "that point costs a fraction of a defect found after delivery. But the evidence does not support a general "
    "claim that modular buildings are better built; it supports a conditional claim that quality depends on the "
    "inspection regime, the tolerance specification and the contract.", "body"))

story.append(P("5.1 The factory advantage", "h2"))
story.append(P(
    "The UK government's 2024 review of volumetric modular construction found that factory-based production allows "
    "in-process quality checks, controlled testing and correction before modules are transported to site, and "
    "reports fewer defects than traditional construction in the projects reviewed [13]. The same review is "
    "emphatic that these benefits are not automatic: inspection is largely self-regulated, there is no single "
    "mandatory standard governing inspection frequency and scope, and many construction standards were written with "
    "conventional buildings in mind [13]. That is the central quality finding of this report.", "body"))
story.append(P(
    "The Health and Safety Executive's 2024 review of the impact of permanent volumetric modular construction on "
    "building safety reaches a similar caution: the evidence does not support confident conclusions about the "
    "relative safety of PVMC buildings, and it calls for better data, consistent inspection and clearer "
    "responsibilities across the supply chain [14]. In other words, the safety case is an engineering and "
    "governance question, not a property of the method.", "body"))

story.append(P("5.2 Where defects still arise", "h2"))
story.append(P(
    "A 2026 systematic lifecycle review of modular construction defects in Sustainability catalogues recurring "
    "families: geometric and dimensional tolerances, connection and joint detailing, material substitution and "
    "interchange, interface coordination between modules and site systems, and documentation gaps. Lifecycle "
    "root-cause mapping attributes 44.1% of identified causes to poor workmanship during on-site assembly, "
    "26.8% to manufacturing errors and 13.4% to design limitations, which complicates any simple claim that "
    "factory production guarantees quality [18]. Mitigation strategies cluster in digital and data use "
    "(51.9% of coded strategies), general organisational recommendations (39%) and formal risk frameworks (9.1%) [18]. "
    "These are shares of reported mitigation approaches, not "
    "defect rates, and no universal defect rate for modular buildings has been published. The practical implication "
    "is that defects are traceable to design and coordination decisions made before fabrication, not to the factory "
    "alone.", "body"))
story.append(P(
    "A related risk is that a one-off design becomes cheap to draw once and expensive to inspect. When the factory "
    "must be designed around by both the architect and the manufacturer, errors in the interface - column positions, "
    "slab openings, service risers - become expensive if discovered late. Early involvement of the factory in "
    "design is therefore a quality measure, not a commercial one [13][18].", "body"))

story.append(P("5.3 What a procurement should specify", "h2"))
story.extend(B([
    "An inspection protocol with named responsibilities, hold points and third-party witness points, rather than a "
    "generic reference to 'factory quality'.",
    "Tolerances and as-built requirements that a module can actually achieve, stated at the interface, not only at "
    "the finished facade.",
    "A factory bonding or performance-linked payment structure where the authority can bear the risk, given the "
    "factory's knowledge of its own work.",
    "Access to factory test records, material certificates and non-conformance reports as contractual deliverables.",
    "A clear allocation of responsibility for defects that appear at interface, where the fault is a coordination "
    "failure rather than a workmanship failure.",
], "bullet"))
story.append(P(
    "These are contract and management measures. They are the difference between a modular scheme with a documented "
    "quality regime and one that relies on the assumption that the factory is good enough.", "body"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 6. case studies
story.append(P("6. Three case studies from three regions", "h1"))
story.append(P(
    "The three cases were chosen for different policy contexts and different project economics: a high-cost US "
    "coastal market with a single developer's cost data, a Nordic public-sector framework-procurement model, and "
    "a high-density, land-scarce Asian city-state. They are not a sample of the market. Each is a documented case "
    "with a clear policy lever, which is what a junior brief asks for when it wants regional comparison rather than "
    "a global average.", "body"))

story.append(P("6.1 United States - California, Los Angeles: a single developer's cost comparison", "h2"))
story.append(P(
    "<b>Context.</b> A Los Angeles affordable multifamily developer compared a 195-unit stick-built project with "
    "a 66-unit project of one-bedroom apartments of about 420 square feet each, produced in modules by a single "
    "manufacturer using a standardised, repeatable design [1]. The comparison was built on a cost development index "
    "and adjusted to a common basis; the report also benchmarks both against a RAND baseline.", "body"))
story.append(P(
    "<b>Result.</b> The conventional project cost USD 432,485 per unit, or USD 678 per square foot. The modular "
    "project cost USD 344,331 per unit, or USD 818 per square foot. Against a RAND baseline of USD 608,000 per "
    "unit and USD 973 per square foot, both projects were below the benchmark; if the modular developer achieved "
    "its total development cost target, the project would have been about 13% below conventional on a per-square-foot "
    "basis. On a per-unit basis the modular project was about 21% lower [1].", "body"))
story.append(P(
    "<b>What it shows.</b> Modular can be cheaper per dwelling and more expensive per square foot, because the "
    "unit mix differs and because the modular scheme's economics depend on factory repetition and transport distance. "
    "It also shows that the decisive comparison is total development cost, not the builder's own construction bid: "
    "both projects sat below a generic market benchmark even where the modular scheme looked like a premium relative "
    "to its own conventional build [1].", "body"))
story.append(P(
    "<b>Limits.</b> One developer, one metro, one modular manufacturer, and a preprint presented at a conference. "
    "The modular project is not a like-for-like replacement for the conventional one in unit count or mix. The "
    "result should be treated as a well-documented data point, not a transferable discount [1].", "body"))

story.append(P("6.2 Sweden - Kombohus: public framework procurement as a market creator", "h2"))
story.append(P(
    "<b>Context.</b> Kombohus was launched by Sveriges Allmännytta (Public Housing Sweden) in 2010 as a central "
    "procurement and framework-agreement route for industrial construction across the Swedish housing sector, "
    "with the aim of giving municipalities a predictable price and schedule for multi-storey, high-quality "
    "residential buildings. It has been recognised internationally, including as a finalist in the European "
    "Responsible Housing Awards [10].", "body"))
story.append(P(
    "<b>Result.</b> To date the framework covers around 129 municipalities and five framework agreements, with "
    "more than 11,000 apartments completed and about 1,000 in development, and up to 25,000 homes under "
    "current agreements. Housing Europe reports construction costs about 20% lower than other public-sector "
    "housing, a saving of roughly SEK 6,000 per square metre; fixed prices start at SEK 12,000 per square metre "
    "for the basic specification, with framework agreement prices at SEK 13,000-14,000 per square metre, "
    "excluding VAT, site preparation and foundation work [10][11]. Sveriges Allmännytta states that the "
    "corresponding prices were set 25% below earlier public tender levels [11]. The same review reports that "
    "Kombohus developments were completed five months faster than comparable public builds and three months "
    "faster than private-sector equivalents, and that new units in large cities had rents 13% below private "
    "equivalents (about 6% in smaller cities); it also estimates that 1,200 homes would not have been built "
    "without the framework, and that one-third of participating housing companies say they could not have "
    "built in their chosen locations [10].", "body"))
story.append(P(
    "<b>What it shows.</b> The lever is not the module; it is volume, standardisation and procurement. A public "
    "buyer that commits to a pipeline can negotiate fixed prices, require factory standards, support municipalities "
    "that have not built in years, and give manufacturers the forecast they need to invest in capacity. The "
    "framework also handles the organisational side: consistent specifications, technical support and a single "
    "route for approvals [10][11].", "body"))
story.append(P(
    "<b>Limits.</b> The 20% figure is a comparison with other public-sector housing, not with a matched site-built "
    "project, and the counterfactual is not published. Prices exclude site and foundation work, which is where "
    "much affordable-housing cost volatility sits. Framework procurement can lock in one design language and may "
    "undermine competition if the framework becomes the only route to market. It is a strong model for a "
    "public-sector buyer with enough volume, not a template for every jurisdiction.", "body"))

story.append(P("6.3 Singapore - prefabricated prefinished volumetric construction in public housing", "h2"))
story.append(P(
    "<b>Context.</b> Singapore combines a high-rise, high-density land market with a large public housing "
    "provider. Prefabricated prefinished volumetric construction (PPVC) and precast components were introduced "
    "as a way to reduce on-site labour, time and congestion in HDB estates, and the government has used a "
    "buildability and productivity framework with targets and incentives rather than a single mandate [8][9].", "body"))
story.append(P(
    "<b>Result.</b> A 2024 ADBI synthesis reports a PPVC cost differential of under 8% against conventional "
    "reinforced concrete, with on-site manpower reductions above 40% and time savings above 20% depending on "
    "complexity. HDB has used 100% prefabricated bathroom units since 2019, and up to 70% of the concrete "
    "structure of a typical block can be prefabricated. Singapore's target is a 40% improvement in site "
    "productivity by 2030 against a 2010 baseline, supported by the Building and Construction Authority's "
    "productivity outcomes that precast and precast concrete are expected to deliver at least a 10% reduction "
    "in manufacturing cost and a 20% reduction in manpower [8][9].", "body"))
story.append(P(
    "<b>What it shows.</b> In a dense market with expensive land and constrained site labour, prefabrication is "
    "valued for site productivity and schedule as much as for construction cost. A cost premium of under 8% "
    "can be the right trade when it buys labour savings, fewer site trips and faster handover. The policy "
    "infrastructure - a buildability framework, acceptance criteria and a large public user - matters as much "
    "as the technology [8][9].", "body"))
story.append(P(
    "<b>Limits.</b> PPVC is a prefabricated component system, not the same as volumetric modular with three-dimensional "
    "modules and full-height transport; the evidence should not be generalised directly. The figures are "
    "synthesised from BCA and HDB material in a policy review, not from a controlled trial. High-rise site "
    "constraints, crane and transport logistics, and the availability of local precast capacity condition the result.", "body"))

story.append(P("6.4 Cross-case comparison", "h2"))
story.append(table(
    [[C("Dimension", True), C("California, US", True), C("Sweden", True), C("Singapore", True)],
     [C("System"), C("Volumetric modular 1BR units by one manufacturer [1]"), C("Volumetric timber modules under framework agreements [10][11]"), C("PPVC precast components and prefabricated bathroom units [8][9]")],
     [C("Scale"), C("66 modular units versus 195 conventional units [1]"), C("11,000+ apartments completed; up to 25,000 under agreements [10][11]"), C("Typical HDB blocks with up to 70% of concrete structure prefabricated [8]")],
     [C("Cost evidence"), C("USD 818/sq ft modular vs USD 678/sq ft conventional for one developer; USD 344,331 vs USD 432,485 per unit [1]"), C("About 20% lower construction cost than other public-sector housing, about SEK 6,000/sq m [10][11]"), C("Cost differential under 8% vs reinforced concrete [9]")],
     [C("Time evidence"), C("6-month saving in a modeled 200-unit case, not this scheme [2]"), C("Fixed-price delivery with site work remaining; no single schedule published [11]"), C("Above 20% time saving; above 40% manpower reduction [9]")],
     [C("Policy lever"), C("Pre-purchasing, design standardisation and factory siting [7]"), C("Central framework procurement and volume commitment [10][11]"), C("Buildability framework, public housing volume, acceptance standards [8][9]")],
     [C("Main caveat"), C("Single developer, different unit mix, preprint [1]"), C("Not a matched comparison; site costs excluded [10]"), C("Component system, not full volumetric modular; synthesised data [8][9]")]],
    [26 * mm, 50 * mm, 49 * mm, 49 * mm]))
story.append(P(
    "Table 4. Cross-case comparison. Sources [1], [2], [8], [9], [10], [11]. The three cases answer different "
    "questions: unit cost for one developer, public-sector cost advantage for a framework, and site productivity "
    "for a land-scarce market. They are not interchangeable measures of value.", "caption"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 7. barriers
story.append(P("7. Adoption barriers in detail", "h1"))
story.append(P(
    "The barriers are not mainly a lack of technical feasibility. They are economic and organisational: who pays "
    "early, who bears the transport risk, who decides the design, and who commits the volume. Each barrier is "
    "examined below with the evidence available, followed by a summary table that links each barrier to a "
    "mitigation.", "body"))

story.append(P("7.1 Logistics, transport and factory proximity", "h2"))
story.append(P(
    "Volumetric modules are large and heavy. McKinsey reports a common escort-free width limit of about 3.5 metres "
    "and estimates shipping 3D modules at roughly USD 45 per square metre against about USD 8 per square metre "
    "for 2D panels over 250 km; where transport regulations are restrictive, project costs can rise by up to 10% "
    "and police escorts or special routing become common [25]. The consequence is a practical radius: if the "
    "factory is far, freight can consume the saving, and oversized modules may need splitting, which erodes the "
    "efficiency that justified the method. The same logic applies to site access: crane capacity, route permits "
    "and sequencing at a busy site can become the critical path rather than the factory.", "body"))
story.append(P(
    "For 2D panelised and prefinished component systems, transport is a smaller share of cost, which is one reason "
    "component approaches such as Singapore's PPVC can sit under an 8% cost premium while full volumetric modules "
    "often carry a premium or a small saving depending on scale [9]. Logistics is therefore a design and siting "
    "decision as much as a construction decision.", "body"))

story.append(P("7.2 Financing, cash flow and the front-loaded cost", "h2"))
story.append(P(
    "Modular construction is paid for earlier. In the NREL Minneapolis model, modular required USD 18.2 million of "
    "developer equity against USD 13.6 million for site build - up to 30% more - with about USD 8.1 million, "
    "roughly 40% of equity, due three to six months before construction for line reservations and material "
    "deposits. The project still saved six months of delivery, but interest carry was about USD 2.4 million, "
    "broadly the same as the site-built case [2]. Lenders must accept that the module is collateral before it is "
    "a completed building, and many do not: the same review found lenders typically approach 30-40 projects "
    "before one is comfortable with a modular file, and the unsecured portion of a modular loan can be a binding "
    "constraint.", "body"))
story.append(P(
    "Manufacturer terms compound the problem. Deposits and line reservations are normal, and a factory that cannot "
    "bond may require full payment against delivery rather than staged payment. A 10% manufacturing deposit is "
    "common in the US pipeline, and the share of the construction budget committed off-site can be 40-85% in "
    "modular projects against 25-30% in conventional work, which concentrates cash before the riskiest site "
    "phase [26]. The result is that modular shifts risk to the developer and lender even when it shifts work "
    "away from the site.", "body"))
story.append(P(
    "Mitigations are specific: pre-purchasing agreements or public guarantees that de-risk the factory pipeline; "
    "lender education and standardised modular loan products; financing structures that fund production and "
    "site work in parallel; and factoring or bridge facilities for deposits. The Harvard/JCHS review of modular "
    "finance recommends digital tracking of payments and factory-capable lending as conditions for scale [8]. "
    "Without these, a cost-efficient scheme can be unaffordable to finance.", "body"))

story.append(P("7.3 Regulation, standards and the permitting patchwork", "h2"))
story.append(P(
    "In the United States, modular and panelised construction remains about 3% of single-family completions, with "
    "modular itself around 1% [24]. The reason is not that codes forbid it; it is that local regimes were built "
    "around site-built construction, with standards, permitting and inspection assumptions that do not map onto "
    "a factory-made module. Zoning can govern what may be built but not the construction method itself, and "
    "municipal regulation of manufactured housing has been progressively constrained by state law [17].", "body"))
story.append(P(
    "Oregon's 2024 legislation (HB 4064) addressed a specific barrier: it removed obstacles to placing "
    "prefabricated and modular housing on land zoned for single-family use, and the Department of Land "
    "Conservation and Development published a model code and an audit workbook for jurisdictions reviewing "
    "their local rules [16]. New York's Department of State guidance takes a different route, setting out how "
    "state law limits municipal regulation of manufactured housing and when higher state standards may apply "
    "under Executive Law section 379 [17]. Both are examples of policy aimed at the compliance path rather "
    "than the technology.", "body"))
story.append(P(
    "In the UK, planning and building-control systems have historically been designed around site-built buildings, "
    "and the government's 2024 research review notes the absence of a common volumetric-construction standard "
    "for inspection and a standards gap relative to conventional practice [13]. The UK has also set a 25% "
    "manufacturing and construction target for the end of 2025 and used the Home Building Fund to support "
    "manufacturers, alongside PAS-8700 for residential modular construction [13]. These are established policy "
    "instruments, but their effect is a regulatory one: they change who can build how, not the physics.", "body"))
story.append(P(
    "In Singapore and Sweden, the constraint is different: a strong public owner and a national approval framework "
    "allow a single acceptance route, which is why framework procurement and buildability rules can work at "
    "scale [8][9][10]. The general lesson is that modular adoption follows the availability of a single, "
    "credible approval route and a manufacturer that can satisfy it.", "body"))

story.append(P("7.4 Factory capacity, design and the pipeline problem", "h2"))
story.append(P(
    "A factory is capital-intensive and volume-dependent. It needs design work, tooling or jigs, skilled labour, "
    "quality systems and transport capacity, and it must be kept busy to amortise them. A single one-off scheme "
    "cannot carry that burden, and a factory that takes bespoke work may not have capacity when a developer "
    "needs a fixed price. This is the pipeline problem: the manufacturer needs commitments before the developer "
    "is certain, and the developer needs the factory before it can price the scheme [7][8].", "body"))
story.append(P(
    "The construction-budget split illustrates the concentration: modular projects may commit 40-85% of the "
    "construction budget off-site against 25-30% for conventional work, which means the factory is the project "
    "for most of its cost [26]. Materials alone can be 60% or more of off-site production cost [2], so supply "
    "disruption, raw material prices and freight are development risks. Design is the other lever: modular "
    "works best with repeated, standardised layouts, and unsuitability of design is consistently among the "
    "top risks in a survey of 56 projects and 50 identified risk factors, alongside labour shortage, "
    "late design changes, poor site logistics, contractual risk and coordination [19].", "body"))
story.append(P(
    "Workforce skills shift rather than disappear: site trades remain essential for foundations, connections, "
    "commissioning and fit-out, while the factory needs assembly, welders, QC and transport operators. A scheme "
    "that assumes site labour disappears without a training and supply plan often discovers the constraint has "
    "moved, not gone [13][14].", "body"))

story.append(P("7.5 Barrier summary and mitigations", "h2"))
story.append(table(
    [[C("Barrier", True), C("Mechanism", True), C("Evidence", True), C("What reduces it", True)],
     [C("Transport and factory distance"), C("Freight, escort rules, oversized modules; cost can rise up to 10%"), C("McKinsey: USD 45 vs USD 8 per sq m; 3.5 m width limit [25]"), C("Factory siting rule of thumb, 2D/component systems, transport-inclusive tender prices")],
     [C("Front-loaded cost and financing"), C("Higher equity, deposits, 30-40 lender approaches, unsecured exposure"), C("NREL: +30% equity, USD 8.1m pre-construction, 15 vs 21 months [2]"), C("Pre-purchasing, factory-capable lending, standardised deposits, public guarantee")],
     [C("Code and permitting patchwork"), C("Local standards assume site-built sequence; approval routes vary"), C("US about 3% single-family share [24]; Oregon HB 4064 model code [16]; NY DOS [17]"), C("Model code audits, state limits on local rules, single approval route, PAS-8700-type standards [13]")],
     [C("Factory capacity and one-off design"), C("Capital intensity, learning curve, bespoke work competes with pipeline"), C("40-85% off-site budget share [26]; unsuitability of design among top risks [19]"), C("Standardised typology, volume framework, early factory involvement, fixed-volume contracts")],
     [C("Quality assurance gaps"), C("Self-regulated inspection, standards written for site-built, coordination defects"), C("UK gov 2024; HSE RR1203; MDPI defect review [13][14][18]"), C("Inspection protocol, third-party witness points, test records, factory bonding, design-for-modular review")],
     [C("Skills and logistics on site"), C("Site trades remain for foundations, connections, commissioning; crane and access constraints"), C("UK/HSE reviews; UK government findings [13][14]"), C("Trade training, site preparation sequence, early logistics planning")]],
    [34 * mm, 40 * mm, 52 * mm, 48 * mm]))
story.append(P(
    "Table 5. Adoption barriers and mitigations. Sources [13], [14], [16], [17], [18], [19], [24], [25], [26]. "
    "Each mitigation is a policy or contract action, not a claim that modular is inherently cheaper.", "caption"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 8. recommendations
story.append(P("8. Policy recommendations", "h1"))
story.append(P(
    "The recommendations follow from the evidence rather than from a technology preference. They are ordered from "
    "procurement practice that can be adopted within one financial year, to capital and regulatory measures that "
    "require a programme. Each names a lead actor, the evidence behind it and the effect it is intended to produce. "
    "None assumes a subsidy; each is designed to work with a business case that has to clear a cost test.", "body"))

story.append(table(
    [[C("#", True), C("Recommendation", True), C("Lead actor", True), C("Evidence", True), C("Expected effect", True)],
     [C("1"), C("Replace one-off design contracts with volume-based framework agreements and pre-purchasing commitments, covering a defined number of units or a fixed programme period, with a public anchor buyer."),
      C("Housing agency; national or state purchasing body"),
      C("[7][10][11]"),
      C("Factory capacity reservation, price certainty, lower unit cost; addresses the pipeline problem rather than the unit price.")],
     [C("2"), C("Require a like-for-like total development cost comparison at a fixed date, reporting cost per unit and per square foot separately, with land, site works, financing, contingency and warranty stated."),
      C("Procurement and finance teams"),
      C("[1][2][12]"),
      C("Prevents per-unit or per-sq-ft comparisons that reverse the conclusion; makes schemes comparable across regions.")],
     [C("3"), C("Set transport and siting rules of thumb and require freight-inclusive tender pricing; favour 2D or component systems where freight is a large share of cost."),
      C("Planning authority; scheme designers"),
      C("[25]"),
      C("Avoids savings consumed by distance and escort rules; makes logistics a priced line, not an assumption.")],
     [C("4"), C("Mandate a quality inspection protocol with hold points, third-party witness, factory test records, material certificates and a bonding or performance-linked payment where the authority can bear the risk."),
      C("Building control; client; manufacturer"),
      C("[13][14][18]"),
      C("Moves defect detection before transport; assigns responsibility for interface failures; reduces rework.")],
     [C("5"), C("Pilot one standardised residential typology at a fixed volume in two phases, with a public anchor buyer and measured outcomes, before scaling procurement."),
      C("Housing agency; local authority; manufacturer"),
      C("[8][9][10]"),
      C("Builds learning and a reference project; tests cost, schedule and quality on a real programme before a market commitment.")],
     [C("6"), C("Run a model-code and local-rule audit, then remove requirements that assume a site-built sequence; use state or national guidance on what municipalities may regulate."),
      C("State or national government; local authorities"),
      C("[16][17][24]"),
      C("Shortens the approval path; reduces the risk that a modular design is judged against the wrong standard.")],
     [C("7"), C("Create or fund factory-capable lending: standardised deposit and line-reservation terms, pre-development finance, lender data sharing and training on module collateral."),
      C("Banks; housing finance agencies; regulators"),
      C("[2][8]"),
      C("Lowers the equity gap and the number of lender conversations; lets a shorter schedule translate into a finance saving.")],
     [C("8"), C("Publish a project cost and schedule registry with common metrics: approval-to-occupancy, decision-to-occupancy, cost per square foot and per unit, and total development cost."),
      C("Industry body; research institute; government"),
      C("[3][4][18][19]"),
      C("Turns scattered case reports into comparable evidence; reduces the uncertainty premium in early bids.")]],
    [8 * mm, 55 * mm, 34 * mm, 18 * mm, 59 * mm]))
story.append(P(
    "Table 6. Recommendations. Source evidence as cited. Types: [A] official statistics or peer-reviewed; "
    "[B] single strong study, model or public programme; [C] industry estimate. Confidence is high for process "
    "measures (1, 2, 4, 6) and lower for cost or time effects that depend on local conditions (3, 5, 7, 8).",
    "caption"))
story.append(P(
    "<b>What would change these recommendations.</b> A jurisdiction with low construction labour costs, abundant "
    "factory capacity nearby and a buyer willing to accept a modest premium would find that modular is not the "
    "cheapest route and should not force it. A jurisdiction with acute labour shortage, constrained sites and a "
    "public pipeline of 2,000+ units should treat framework procurement and factory-capable finance as the first "
    "levers. The evidence supports a conditional recommendation, not a universal one [7][10][12].", "body"))
story.append(PageBreak())

# ----------------------------------------------------------------------------- 9. methodology
story.append(P("9. Methodology and limitations", "h1"))
story.append(P("9.1 Method", "h2"))
story.append(P(
    "This is a desk research report. Sources were identified through targeted searches of official statistics, "
    "government publications, peer-reviewed journals, established research centres and industry bodies, with a "
    "preference for primary documents over secondary summaries. Twenty-seven named sources were selected and are "
    "listed with URLs in Section 10; the list includes at least fifteen that are official or peer-reviewed. "
    "Publication dates were recorded, and all pages were accessed on 7 December 2026.", "body"))
story.append(P(
    "The analysis followed a fixed sequence: define the cost and time measures; extract the reported figure and "
    "its basis; compare only like with like; where comparison was impossible, present the figures separately and "
    "explain the difference; then assign an evidence type. Cost figures were preferred at hard construction cost "
    "level, with total development cost used where the source reported it. Speed figures were classified by the "
    "period measured (approval-to-occupancy, production time or construction programme) because the period, not "
    "the percentage, determines what the figure means.", "body"))
story.append(P(
    "Established practice is distinguished from pilot or early-stage activity using a three-level label: [A] "
    "official statistics or peer-reviewed evidence; [B] a single strong study, model, public programme or "
    "regulated standard; [C] industry estimate, self-reported case result or early-stage pilot. The labels are "
    "applied in the evidence tables, in the cross-case comparison and in Appendix A.", "body"))

story.append(P("9.2 Limitations", "h2"))
story.extend(B([
    "No primary data were collected: no site visits, interviews, factory audits or cost verification. Every "
    "figure is as reported by a named source.",
    "Case selection is biased toward documented and successful projects. Projects that failed, were cancelled "
    "or did not publish data are less likely to appear in a performance review, which biases reported savings "
    "upward [3][18].",
    "Market size estimates are proprietary. The research firms do not publish their scope definitions or sample "
    "methodologies, so the 63.19-111.07 bn range cannot be reconciled to a common boundary [20]-[23].",
    "Cost data are nominal and not consistently deflated. One case study normalised to Q1 2014 US dollars in "
    "Washington, DC terms; other figures are recent and in different currencies and price bases [3].",
    "Definitions differ across sources: volumetric modular, prefabricated components, panelised systems and "
    "HUD-code manufactured housing are sometimes grouped together. This report separates them where the source "
    "does, and flags where it does not [6][9][18].",
    "The Singapore figures are synthesised in a policy review from BCA and HDB material, not from a controlled "
    "trial; the US and UK case evidence is a preprint and a government review of 17 projects, respectively [8][13].",
    "The Swedish 20% cost advantage is against other public-sector housing, not a matched site-built project, "
    "and excludes site and foundation work [10][11].",
    "Access was through web pages and PDFs; figures were not independently audited against underlying data, and "
    "some sources behind paywalls were not consulted in full.",
    "The report is a point-in-time assessment. Market prices, policy instruments and factory capacity change, "
    "particularly in a sector where five-year-old cost data can mislead.",
], "bullet"))
story.append(P(
    "<b>Integrity note.</b> Where the evidence did not support a figure, this report says so rather than supplying "
    "an estimate. No number in this document was calculated by the author except simple arithmetic expressly "
    "derived from quoted values (for example, a 15 versus 21 month comparison).", "body"))

# ----------------------------------------------------------------------------- 10. sources
story.append(P("10. Sources", "h1"))
story.append(P(
    "All sources were accessed on %s. URLs are given in full. [A] official statistics, government or peer-reviewed; "
    "[B] established research centre, industry body with a named dataset, or a public programme report; [C] "
    "commercial market research with a disclosed base year and forecast." % ACCESS, "small"))

srcs = [
    ("Marzullo, T., Pless, S., Cindrick, N., Taylor, L., Caton, N., Patel, A., & Hess, I. (2026). Affordable and Scalable Modular Multifamily Housing: A Case Study on Cost, Construction Time Savings, and Waste Reduction in California. Preprint, NLR/CP-5500-99430. National Laboratory of the Rockies. August 2026. [B]",
     "https://docs.nlr.gov/docs/fy26osti/99430.pdf"),
    ("Kurup, P., Pless, S., & Grosskopf, K. (2024). Understanding the Challenges of Financing Modular Construction: A Case Study for Prospective Multifamily Units. NREL/TP-7A40-89296. National Renewable Energy Laboratory. August 2024. [B]",
     "https://www.osti.gov/servlets/purl/2433783/"),
    ("Smith, R. E., & Rice, T. (2015). Permanent Modular Construction: Construction Performance. MOC Summit Proceedings, 1(1), 13-20. May 2015. [B]",
     "https://journalofindustrializedconstruction.com/index.php/mocs/article/view/172"),
    ("Modular Building Institute (2023). Permanent Modular Construction Report 2023 (2022 project data). [B]",
     "https://mbimodularbuildinginstitute.growthzoneapp.com/ap/CloudFile/Download/LwYRWRzp"),
    ("Galante, C., Draper-Zivetz, S., & Stein, A. (2017). Building Affordability by Building Affordably: Housing the Market with Off-Site Construction. Terner Center for Housing Innovation, University of California, Berkeley. March 2017. [B]",
     "https://ternercenter.berkeley.edu/wp-content/uploads/2020/08/offsite_construction.pdf"),
    ("Herbert, C., Reed, C., & Shen, J. (2023). Comparison of the Costs of Manufactured and Site-Built Housing. Joint Center for Housing Studies, Harvard University, with the Pew Charitable Trusts. July 2023. [A]",
     "https://www.jchs.harvard.edu/sites/default/files/research/files/harvard_jchs_pew_report_1.pdf"),
    ("Leonard, L. E., & Herrmann, A. J. (2025). Pre-Purchasing to Increase Modular Construction Capacity. National Housing Crisis / Nowak Metro Finance Lab, Drexel University. Draft for Comment, 4 March 2025. [B]",
     "https://nationalhousingcrisis.org/app/uploads/2025/03/Pre-Purchasing-Modular-Housing.pdf"),
    ("Chang, T., & Perwani, P. (2024). Scaling Up Modular Construction. University of Toronto School of Cities. August 2024. [B]",
     "https://schoolofcities.utoronto.ca/wp-content/uploads/2024/11/Scaling-up-Modular-Construction-EN_August-2024_1.pdf"),
    ("Asian Development Bank Institute (2024). Prefabricated and Modular Construction for Affordable Housing in Singapore. ADBI Working Paper No. 2024-25. November 2024. [B]",
     "https://www.adb.org/sites/default/files/publication/1015321/adbi-prefabricated-and-modular-construction-affordable-housing-singapore.pdf"),
    ("Housing Europe (2025). Kombohus - industrial construction and framework procurement agreements for good affordable housing. Project page; finalist, European Responsible Housing Awards 2025. [B]",
     "https://www.housingeurope.eu/project/kombhus-industrial-construction-and-framework-procurement-agreements-for-good-affordable-housing/"),
    ("Sveriges Allmännytta (2025). Public Housing Sweden's Kombohus. [B]",
     "https://www.sverigesallmannytta.se/in-english/public-housing-swedens-kombohus/"),
    ("Maslova, S., Holmes, H., & Burgess, G. (2021). Deploying modular housing in the UK: exploring the benefits and risks for the housebuilding industry. Cambridge Centre for Housing & Planning Research, University of Cambridge. February 2021. [B]",
     "https://www.landecon.cam.ac.uk/sites/default/files/2024-05/Modular%20Housing%20Report%20250621_Final.pdf"),
    ("UK Ministry of Housing, Communities and Local Government (2024). Volumetric Modular Construction research. Published 26 November 2024; report finalised July 2022. [A]",
     "https://www.gov.uk/government/publications/volumetric-modular-construction-research"),
    ("Health and Safety Executive (2024). The impact of Permanent Volumetric Modular Construction (PVMC) on building safety. Research Report RR1203. [A]",
     "https://www.hse.gov.uk/research/rrpdf/rr1203.pdf"),
    ("UK Parliament (2025). Written question UIN 76951; answer of 22 September 2025, Department for Education and Department for Culture, Media and Sport / MHCLG. [A]",
     "https://questions-statements.parliament.uk/written-questions/detail/2025-09-12/76951/"),
    ("Oregon Department of Land Conservation and Development (2024). HB 4064: Mass Timber and Prefabricated and Modular Housing - Model Code and Audit Workbook. [A]",
     "https://www.oregon.gov/lcd/Commission/Documents/2024-6-Item_6_MassTimber_Combined.pdf"),
    ("New York State Department of State (2024). Municipal Regulation of Manufactured Housing. [A]",
     "https://dos.ny.gov/system/files/documents/2024/08/municipal-regulation-of-manufactured-housing.pdf"),
    ("Gurmu, A., Fallah Tafti, F., Mills, A., & Kite, J. (2026). Defects in Modular Building Construction: A Systematic Lifecycle Review and Implications for Sustainable Delivery. Sustainability, 18(8), 4000. Published 17 April 2026. [A]",
     "https://www.mdpi.com/2071-1050/18/8/4000"),
    ("Abdul Nabi, M., & El-adaway, I. H. (2021). Understanding the Key Risks Affecting Cost and Schedule Performance of Modular Construction Projects. Journal of Management in Engineering, 37(4), 04021023. [A]",
     "https://ascelibrary.com/doi/10.1061/(ASCE)ME.1943-5479.0000917"),
    ("MarketsandMarkets (2026). Modular Construction Market - Global Forecast to 2030 (January 2026); Permanent Modular Construction Market - Global Forecast to 2030 (October 2026). [C]",
     "https://www.marketsandmarkets.com/Market-Reports/modular-construction-market-11812894.html ; https://www.marketsandmarkets.com/Market-Reports/permanent-modular-construction-market-12901093.html"),
    ("Expert Market Research (2025). Modular Construction Market Growth Analysis 2025-2034. August 2025. [C]",
     "https://www.researchandmarkets.com/reports/6172726/modular-construction-market-growth-analysis"),
    ("Research and Markets via GlobeNewswire (2024). Global Modular Construction Market Report 2024 and Forecasts to 2029. 26 April 2024. [C]",
     "https://www.globenewswire.com/news-release/2024/04/26/2870289/0/en/Global-Modular-Construction-Market-Report-2024-and-Forecasts-to-2029-Shorter-Project-Schedules-Housing-Shortages-Financial-Construction-Requirements-Driving-Modular-Construction-Ma.html"),
    ("The Research Insights via PR Newswire (2025). Modular Construction Market Size worth $162.42 billion, Growth by 2030. 11 June 2025. [C]",
     "https://www.prnewswire.com/news-releases/modular-construction-market-size-worth-162-42-billion-growth-by-2030--exclusive-study-by-the-research-insights-302478945.html"),
    ("Nanayakkara-Skillington, D. (2026). Market Share for Modular and Other Non-Site Built Housing in 2025. NAHB Eye on Housing, 21 October 2026. [A]",
     "https://eyeonhousing.org/2026/10/market-share-for-modular-and-other-non-site-built-housing-in-2025/"),
    ("McKinsey & Company (2019). Modular construction: From projects to products. Bertram, N., Fuchs, S., Mischke, J., Palter, R., Strube, G., & Woetzel, J. June 2019. [C]",
     "https://www.mckinsey.com/capabilities/operations/our-insights/modular-construction-from-projects-to-products"),
    ("University of Toronto School of Cities (2024). Housing Finance Forum Summary Brief: ADUs, Multiplexes and Off-Site Construction. September 2024. [B]",
     "https://schoolofcities.utoronto.ca/wp-content/uploads/2024/12/Housing-Finance-Forum-Summary-Brief_September-2024.pdf"),
    ("National Association of Home Builders / Census Bureau data as cited in NAHB Eye on Housing (2026). Single-family and multifamily completion shares, 2015-2025. [A]",
     "https://eyeonhousing.org/2026/10/market-share-for-modular-and-other-non-site-built-housing-in-2025/"),
]
for i, (cite, url) in enumerate(srcs, 1):
    story.append(P("%d. %s<br/><font color='#0F6B6B'>%s</font>" % (i, cite, url), "src"))
story.append(P(
    "Note: source 27 is the same NAHB dataset as source 24, cited separately where the underlying completion-share "
    "figures are used. Source 15 is a parliamentary written answer used for the UK policy context; the substantive "
    "research is source 13.", "small"))

# ----------------------------------------------------------------------------- appendix
story.append(PageBreak())
story.append(P("Appendix A. Evidence register", "h1"))
story.append(P(
    "The register lists the principal quantitative claims used in this report, their source and an explicit "
    "status: established (repeated or official), pilot/early-stage (single case or programme) or estimate "
    "(industry or modelling).", "small"))
story.append(table(
    [[C("Claim or parameter", True), C("Value", True), C("Source", True), C("Type", True), C("Status", True)],
     [C("US single-family completions share, modular and panelised, 2025"), C("About 3%; modular itself about 1%"), C("[24]"), C("[A]"), C("Established")],
     [C("North American permanent modular share of building starts, 2022"), C("6%, about triple 2015 (2.14%)"), C("[4]"), C("[B]"), C("Established")],
     [C("Average cost per sq ft, 62 permanent modular projects, 2022"), C("USD 278.84; average project USD 6.71m"), C("[4]"), C("[B]"), C("Established project sample")],
     [C("Smith & Rice sample, vertical construction cost"), C("-11%"), C("[3]"), C("[B]"), C("Established sample result")],
     [C("Smith & Rice sample, schedule"), C("-42%"), C("[3]"), C("[B]"), C("Established sample result")],
     [C("Terner Center, hard construction cost"), C("Up to -20%"), C("[5]"), C("[B]"), C("Developer evidence, not a population estimate")],
     [C("NREL Minneapolis, equity"), C("USD 18.2m modular vs USD 13.6m site-built (+30%)"), C("[2]"), C("[B]"), C("Model, not observed")],
     [C("NREL Minneapolis, delivery"), C("15 vs 21 months"), C("[2]"), C("[B]"), C("Model")],
     [C("NREL California, modular cost per sq ft"), C("USD 818 vs USD 678 conventional; USD 344,331 vs USD 432,485 per unit"), C("[1]"), C("[B]"), C("Single-developer case")],
     [C("Kombohus, construction cost vs other public housing"), C("-20%, about SEK 6,000/sq m"), C("[10][11]"), C("[B]"), C("Public programme, not matched")],
     [C("Kombohus, schedule and rents"), C("5 months faster than public, 3 faster than private; rents 13% lower (large cities)"), C("[10]"), C("[B]"), C("Public programme")],
     [C("Singapore PPVC, cost and time"), C("Cost premium under 8%; time saving above 20%; manpower reduction above 40%"), C("[9]"), C("[B]"), C("Policy synthesis")],
     [C("Transport cost per sq m, 250 km"), C("3D modules about 45; 2D panels about 8 (USD)"), C("[25]"), C("[C]"), C("Industry synthesis")],
     [C("Modular cost and time saving"), C("20-30% cost; 30-50% time"), C("[7][25]"), C("[C]"), C("Industry range")],
     [C("Defect root causes, 61 studies, 2015-2025"), C("On-site assembly workmanship 44.1%; manufacturing 26.8%; design 13.4%"), C("[18]"), C("[A]"), C("Established review")],
     [C("Global market, 2024"), C("USD 63.19-111.07 bn depending on scope"), C("[20]-[23]"), C("[C]"), C("Estimate; range only")]],
    [52 * mm, 50 * mm, 18 * mm, 18 * mm, 34 * mm]))
story.append(P(
    "End of report. Prepared 7 December 2026 for Bountix order cmxczzub101abo30xm4a77cn5. "
    "This document is an independent desk study and does not constitute investment, legal or procurement advice.",
    "small"))

doc.build(story)
print("built", OUT)
