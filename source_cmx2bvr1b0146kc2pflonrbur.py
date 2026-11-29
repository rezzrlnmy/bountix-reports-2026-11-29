#!/usr/bin/python3
"""Generate the Bountix policy-brief deliverables (reportlab 5.1.0).

Outputs:
  bountix_cmx2bvr1b0146kc2pflonrbur.pdf          (12 pages)
  bountix_cmx2bvr1b0146kc2pflonrbur_table.pdf    (1 page)
  bountix_cmx2bvr1b0146kc2pflonrbur_checklist.pdf(1 page)

Verified afterwards with pypdf.
"""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, KeepTogether)
from pypdf import PdfReader

OUT = "/root/.hermes/cache/scratch/bountix-reports"
STEM = "bountix_cmx2bvr1b0146kc2pflonrbur"
BOUNTY = "cmx2bvr1b0146kc2pflonrbur"
ORDER = "cmx2bxyri014gkc2putafm790"
TITLE = "Policy Brief: Municipal Heat-Island Mitigation Strategies in Mid-Sized Cities Worldwide"

INK = colors.HexColor("#1B2A36")
TEAL = colors.HexColor("#0F6E73")
LIGHT = colors.HexColor("#EAF3F2")
GREY = colors.HexColor("#5B6B75")
RULE = colors.HexColor("#CBD8D8")
WARM = colors.HexColor("#FBF3E6")

# ----------------------------------------------------------------------------
# Evidence base. Every case has a municipal / peer-reviewed local source.
# Temperature figures are quoted as published, with their published uncertainty.
# Cost/ha is either a direct municipal unit price, a transparent conversion of
# a municipal budget/area, or a planning proxy explicitly labelled as such.
# ----------------------------------------------------------------------------
CASES = [
    dict(
        key="Tucson", city="Tucson, Arizona, USA", region="North America",
        pop="~548,000 residents (US Census 2020)",
        strategy="Cool pavement: TiO2 asphalt rejuvenator fog seal",
        cost="US$17,000-$102,000 / ha",
        cost_basis="City planning range US$10k-$60k per lane-mile for pavement preservation, converted at 0.589 ha per 12 ft lane-mile. Actual pilot price was not disclosed to the Bond Oversight Commission.",
        outcome="Air temperature +0.11 °C after treatment (i.e. no cooling); wet-bulb globe temperature showed no significant change.",
        uncertainty="Before adjusting for one-minute temporal autocorrelation the estimate was +0.16 °C; the +0.11 °C result is statistically significant but in the wrong direction. Surface-temperature samples were too small for inference.",
        governance="City Department of Transportation and Mobility procured and installed the treatment under voter-approved Proposition 407 (Parks and Connections Bond); progress reported to the Bond Oversight Commission.",
        source="City of Tucson pilot (DTM); NITC Report 1483, Jan 2024; Tucson Bond Oversight Commission minutes",
        url="rosap.ntl.bts.gov/view/dot/73298/dot_73298_DS1.pdf",
    ),
    dict(
        key="Sacramento", city="Sacramento, California, USA", region="North America",
        pop="524,943 (2020 census); 536,449 (2025 estimate)",
        strategy="Cool roofs and reflective pavement on municipal assets",
        cost="US$65,000-$135,000 / ha",
        cost_basis="City SacAdapt unit prices: reflective coatings US$0.60-$1.10/ft2 (GuardTop CoolSeal, 2021) and US$0.85-$1.25/ft2 (DuraShield-SR, 2022); 1 ha = 107,639 ft2. Coating cost is additional to the existing pavement.",
        outcome="Local air-district material: cool pavements can lower Sacramento afternoon road-surface temperature by nearly 24 °F (about 13 °C). City planning uses a 1.8 °F (1 °C) air-temperature assumption.",
        uncertainty="The city explicitly flags high variability in cost-effectiveness, notes that most products had lifecycle costs above benefits, and states maintenance and lifespan assumptions are still under research. The 1 °C air figure is a literature assumption, not a local measurement.",
        governance="City Council Resolution 2024-0067 adopted the Climate Action and Adaptation Plan (policies ERC-8-1, ERC-8-4); SacAdapt guidance directs a small monitored pilot before wider rollout.",
        source="City of Sacramento SacAdapt Implementation Guidance, Jan 2026; City Resolution 2024-0067",
        url="cityofsacramento.gov/content/dam/portal/pw/mas/climate-action/sacadapt/SacAdapt_Implementation%20Guidance.pdf",
    ),
    dict(
        key="Marseille", city="Marseille, France", region="Southern Europe",
        pop="~870,000 residents (INSEE municipality)",
        strategy="Shade pergolas, planting and de-waterproofing along 'cool paths'",
        cost="EUR 4.0 million / ha",
        cost_basis="Cool Noons factsheet: EUR 106,700 total for 144 m2 new shade plus 120 m2 de-waterproofed (0.0264 ha). Includes furniture, engagement and monitoring; per-ha figure is a small-pilot scale proxy, not a bid price for a full hectare.",
        outcome="Average minus 18 °C under pergolas versus exposed area, midday 12:00-13:00, July 2025; temperatures under pergolas measured at 21-27 °C.",
        uncertainty="One summer, peak-hour point comparisons; a municipal press-event measurement found a smaller 12 °C difference. Results are shade-at-point, not city-wide air temperature.",
        governance="Ville de Marseille led the pilot with citizen workshops; EU Interreg Euro-MED COOL NOONS co-funded; city project team handled monitoring.",
        source="Cool Noons Deliverable 2.3.2, City of Marseille factsheet; Ville de Marseille Cool Noons page",
        url="coolnoons.interreg-euro-med.eu/wp-content/uploads/sites/31/d2.3.2_factsheets_coolnoons.pdf",
    ),
    dict(
        key="Seville", city="Seville, Spain", region="Southern Europe",
        pop="~690,000 residents",
        strategy="Bioclimatic shade: tree-based green structure over public square",
        cost="EUR 1.0 million / ha (green-roof option)",
        cost_basis="Spanish public construction price database: EUR 100.97/m2 for extensive green roof QVE030, i.e. EUR 1.01m/ha. A separate Seville council plaza greening (183 m2 planting + 100 m2 pergola, EUR 346,785 including full rebuild) is an upper-bound EUR 12.3m/ha.",
        outcome="Vegetation lowered surface temperature by up to 12 °C on asphalt in the dry period; about 9 °C on 15 July 2021; an artificial cover gave 6 °C. A separate city district model found mean air cooling of 0.63 °C with peaks near 2 °C.",
        uncertainty="Thermographic spot readings from an April-June 2021 campaign; quoted values are maxima, not means, and no confidence interval is published. Air-temperature figures are modelled, not directly measured.",
        governance="University of Seville monitoring of a centrally located public square; municipal greening delivered through the Ayuntamiento de Sevilla plaza programme.",
        source="Palomo Amores et al., Science Talks 2023 (University of Seville); Ayuntamiento de Sevilla plaza Bajondillo budget notice",
        url="pmc.ncbi.nlm.nih.gov/articles/PMC10281036/pdf/main.pdf",
    ),
    dict(
        key="Cuiaba", city="Cuiaba, Mato Grosso, Brazil", region="South America",
        pop="~650,000 residents",
        strategy="Urban street-tree shade and native-species planting",
        cost="about R$3,200 / ha (seedlings only)",
        cost_basis="State purchase of 62,500 seedlings for R$1 million = R$16/seedling; at 200 seedlings/ha = R$3,200/ha. Municipal planting labour (Limpurb) and aftercare were not priced in the source.",
        outcome="Mean air temperature under tree canopy 0.45 °C lower than open square, maximum 0.70 °C at 11:00, dry season; UFMT infrared readings found up to 15 °C lower surface temperature on shaded asphalt in the afternoon.",
        uncertainty="Two public squares monitored in 2009; single dry/wet seasonal cycle; species-specific; no confidence interval published. Surface result is a maximum, not an average.",
        governance="Cuiaba City Hall arborisation programme with the state judiciary's Verde Novo programme, municipal nursery (Horto Tote Garcia) and Limpurb planting crews; municipal target of 20,000 seedlings in one season.",
        source="Revista Brasileira de Meteorologia, UFMT local study; Prefeitura de Cuiaba arborisation releases",
        url="scielo.br/j/rbmet/a/gs8pJXTH7hHq6ZWBZpXgNpq/",
    ),
    dict(
        key="Neuquen", city="Neuquen, Argentina", region="South America",
        pop="~250,000 residents (city proper)",
        strategy="Riparian forest corridor and green-blue infrastructure",
        cost="ARS 2,003,337 / ha",
        cost_basis="Official 2025 forestation cost schedule for Neuquen and Rio Negro: irrigated Populus at 270 plants/ha, ARS 2,003,337/ha, including site preparation, plants and maintenance to year three.",
        outcome="Riverside station 1.8 °C lower mean daily maximum temperature than the valley station (2.3 °C in summer); minimum temperature 0.8 °C higher at the riverside site.",
        uncertainty="Interannual maximum-temperature differences ranged 1.3-2.6 °C (minimum 0.6-1.1 °C); 2013-2020 station comparison, not a controlled before/after intervention; wind direction affected results.",
        governance="Municipal Subsecretaria de Espacios Verdes runs a municipal nursery producing 10,000-12,000 trees a year; river-bank monitoring by the interjurisdictional basin authority AIC; local university/CONICET study informs planning.",
        source="Lopez and Gentili, Revista Geografica America Central n.72 (CONICET/UN Comahue), 2024; Municipalidad de Neuquen forestry reporting",
        url="scielo.sa.cr/scielo.php?script=sci_arttext&pid=S2215-25632024000100425",
    ),
    dict(
        key="Canberra", city="Canberra, ACT, Australia", region="Australia / NZ",
        pop="~470,000 residents",
        strategy="Living infrastructure: green roofs, wetlands, street trees",
        cost="A$58,000 / ha (planning proxy)",
        cost_basis="ACT Legislative Assembly answer: A$3.7m total for planting 12,650 trees in 2022-23 (about A$292 per tree including coordination and watering); at 200 trees/ha = A$58,400/ha.",
        outcome="Air above a black roof measured about 2.5 °C hotter than above an adjacent green roof; water features gave at least 2 °C reduction on hotter days; street trees 1.3 °C cooler than bushland for the top-20 hottest readings.",
        uncertainty="95 sensors across ACT-managed sites over two summers; the 2023-24 summer lacked the hot days needed to show full cooling potential, so results are indicative rather than design values. Canopy estimate 21.8% +/- 0.7%.",
        governance="ACT Government Living Infrastructure Plan (30% canopy by 2045), Urban Forest Act 2023, five-yearly LiDAR reporting to the Legislative Assembly, and a public open-data sensor portal.",
        source="CSIRO and Cool By Nature, report to ACT Government, 2024; ACT Urban Tree Canopy Coverage Report 2025; ACT open data portal",
        url="climatechoices.act.gov.au/__data/assets/pdf_file/0008/2562884/csiro-measuring-the-cooling-benefits-of-living-infrastructure-in-urban-canberra.pdf",
    ),
    dict(
        key="Christchurch", city="Christchurch, New Zealand", region="Australia / NZ",
        pop="~400,000 residents (city council area)",
        strategy="Urban forest expansion and street-tree shade",
        cost="NZ$165,000 / ha",
        cost_basis="Christchurch City Council 2022 candidate response: restoration/forest planting about NZ$165,000/ha including 12 months establishment, or NZ$16.50/tree; specimen street trees NZ$235-$380 each.",
        outcome="On a 30 °C day hard surfaces exceed 50 °C while surfaces under trees are more than 20 °C cooler; council-commissioned review reports air 0.8-7 °C and ground surface 0.6-22.8 °C cooler under trees.",
        uncertainty="The 20 °C figure is a local spot observation; the 0.8-7 °C air range is a published review range, not a local confidence interval. Canopy fell from 15.59% to 13.56% between surveys.",
        governance="Christchurch City Council Urban Forest Plan 2023; Plan Change 14 requires 20% projected canopy on new development or a NZ$2,037 per-tree financial contribution; annual plan budget lines for street-tree planting.",
        source="Christchurch City Council Urban Forest Plan 2023; Morgenroth 2022 review commissioned by the Council; Council Section 32 evaluation",
        url="ccc.govt.nz/assets/Documents/Environment/Trees/Urban-Forests/CUS5882-Urban-Forest-Plan-WEBJune2023.pdf",
    ),
]

# Weighted ranking: 50% cost-effectiveness, 50% political feasibility (1-5 scales).
CHECKLIST = [
    dict(action="Publish a heat and canopy map using free satellite and council tree data",
         why="Shows council and public exactly which blocks are hottest and least shaded.",
         owner="Planning office", when="Months 1-4", band="Low", ce=5.0, pf=5.0),
    dict(action="Name one accountable heat lead and pass a council Heat Resolution",
         why="Gives one person the job of coordinating transport, parks and buildings.",
         owner="Mayor / CEO", when="Months 1-3", band="None", ce=4.0, pf=5.0),
    dict(action="Give away native seedlings and fund community planting days",
         why="Cheapest way to add shade; Cuiaba and Canberra show strong volunteer uptake.",
         owner="Parks and community team", when="Months 3-12", band="Low", ce=5.0, pf=4.5),
    dict(action="Plant street trees in the hottest, most vulnerable blocks first",
         why="Direct shade where people walk and wait; largest measured local benefit.",
         owner="Parks / transport", when="Months 6-18", band="Medium", ce=5.0, pf=4.0),
    dict(action="Add cheap shade at bus stops, school gates and plazas",
         why="Marseille measured large point-level gains; visible and popular with residents.",
         owner="Transport and facilities", when="Months 6-15", band="Low-Medium", ce=4.0, pf=4.0),
    dict(action="Put a heat action trigger and a cool-refuge map in the emergency plan",
         why="Saves lives during the next heatwave without new capital works.",
         owner="Emergency management", when="Months 1-9", band="Low", ce=4.0, pf=4.5),
    dict(action="Install a small before-and-after sensor network and publish the data",
         why="Lets council prove what worked and avoid paying for treatments that do not cool.",
         owner="Sustainability team", when="Months 2-18", band="Low", ce=4.0, pf=4.0),
    dict(action="Retrofit council roofs with cool coating at the next scheduled reroofing",
         why="Avoids a separate construction job; cuts building cooling bills.",
         owner="Facilities", when="Months 9-18", band="Medium", ce=4.5, pf=3.5),
    dict(action="Require 20% canopy on new developments or a tree contribution payment",
         why="Makes growth pay for its own shade; Christchurch uses this rule.",
         owner="Planning and consenting", when="Months 9-18", band="Low", ce=4.5, pf=3.0),
    dict(action="Run one small cool-pavement pilot with a maintenance exit clause",
         why="Evidence is mixed and lifecycle costs uncertain; test before buying city-wide.",
         owner="Transport", when="Months 12-18", band="Medium", ce=2.5, pf=3.5),
]
for item in CHECKLIST:
    item["score"] = round(0.5 * item["ce"] + 0.5 * item["pf"], 2)
CHECKLIST.sort(key=lambda x: (-x["score"], -x["pf"], -x["ce"]))

# ----------------------------------------------------------------------------
# Styles
# ----------------------------------------------------------------------------
S = {}
S["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=23, leading=28,
                            textColor=INK, spaceAfter=8)
S["sub"] = ParagraphStyle("sub", fontName="Helvetica", fontSize=12.2, leading=17,
                          textColor=TEAL, spaceAfter=10)
S["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15, leading=19,
                         textColor=INK, spaceBefore=2, spaceAfter=8)
S["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.2, leading=15,
                         textColor=TEAL, spaceBefore=7, spaceAfter=4)
S["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.4, leading=13.4,
                           textColor=INK, spaceAfter=6, alignment=TA_LEFT)
S["bullet"] = ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.2, leading=13.2,
                             textColor=INK, leftIndent=12, bulletIndent=2, spaceAfter=3)
S["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=7.7, leading=10.2,
                            textColor=GREY)
S["cell"] = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.1, leading=9.0, textColor=INK)
S["cellb"] = ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=7.1, leading=9.0, textColor=INK)
S["cellhead"] = ParagraphStyle("cellhead", fontName="Helvetica-Bold", fontSize=7.4, leading=9.2,
                              textColor=colors.white)
S["tcell"] = ParagraphStyle("tcell", fontName="Helvetica", fontSize=6.0, leading=7.7, textColor=INK)
S["thead"] = ParagraphStyle("thead", fontName="Helvetica-Bold", fontSize=6.4, leading=8.0,
                            textColor=colors.white)
S["quote"] = ParagraphStyle("quote", fontName="Helvetica-Oblique", fontSize=9.2, leading=13.5,
                            textColor=INK, leftIndent=10, rightIndent=10, spaceAfter=6)


def P(t, st="body"):
    return Paragraph(t, S[st])


def bullets(items, st="bullet"):
    return [Paragraph(t, S[st], bulletText="•") for t in items]


def hr():
    t = Table([[""]], colWidths=[505], rowHeights=[2])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), RULE)]))
    return t


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(GREY)
    canvas.drawString(44, 26, "Bountix " + BOUNTY + "  |  Municipal Heat-Island Policy Brief")
    canvas.drawRightString(A4[0] - 44, 26, "Page %d" % doc.page)
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(44, 36, A4[0] - 44, 36)
    canvas.restoreState()


def case_block(c):
    flow = [P(c["city"] + " - " + c["region"], "h2"),
            P("<b>Population:</b> " + c["pop"] + "  |  <b>Strategy:</b> " + c["strategy"], "small")]
    data = [
        [P("Cost per hectare", "cellb"), P(c["cost"] + "  (" + c["cost_basis"] + ")", "cell")],
        [P("Measured cooling", "cellb"), P(c["outcome"], "cell")],
        [P("Uncertainty", "cellb"), P(c["uncertainty"], "cell")],
        [P("Who runs it", "cellb"), P(c["governance"], "cell")],
        [P("Municipal source", "cellb"), P(c["source"] + "  |  " + c["url"], "cell")],
    ]
    t = Table(data, colWidths=[86, 419])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    flow.append(t)
    flow.append(Spacer(1, 9))
    return flow


def build_main():
    doc = SimpleDocTemplate(OUT + "/" + STEM + ".pdf", pagesize=A4,
                            leftMargin=44, rightMargin=44, topMargin=42, bottomMargin=44,
                            title=TITLE, author="Bountix research deliverable",
                            subject=BOUNTY)
    f = []

    # 1 cover
    f.append(Spacer(1, 74))
    f.append(P("POLICY BRIEF", "sub"))
    f.append(P(TITLE, "title"))
    f.append(Spacer(1, 8))
    f.append(P("Evidence from eight mid-sized cities, with a ranked 10-item action list for one municipal budget cycle (about 18 months)", "sub"))
    f.append(Spacer(1, 18))
    cover = [
        [P("Bounty ID", "cellb"), P(BOUNTY, "cell")],
        [P("Order ID", "cellb"), P(ORDER, "cell")],
        [P("Prepared for", "cellb"), P("City council and municipal planning office; non-technical reading level", "cell")],
        [P("Scope", "cellb"), P("8 municipal case studies: North America, Southern Europe, South America, Australia/New Zealand. No East Asian city is used as a primary case.", "cell")],
        [P("Evidence rule", "cellb"), P("Municipal open data, council minutes or peer-reviewed local studies. Every temperature figure is reported with its published measurement uncertainty.", "cell")],
    ]
    t = Table(cover, colWidths=[110, 395])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, TEAL), ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    f.append(t)
    f.append(Spacer(1, 20))
    f.append(P("Bottom line: shade trees, green space and simple shade structures deliver the clearest local benefit. Reflective pavements can lower the surface temperature but often do little for the air people breathe, and their maintenance costs are uncertain.", "quote"))
    f.append(PageBreak())

    # 2 executive summary
    f.append(P("1. What council needs to know", "h1"))
    f.append(hr()); f.append(Spacer(1, 8))
    f.append(P("Heat is now a routine municipal problem, but nearly all guidance is written for megacities. This brief looks at cities of roughly 200,000 to one million people - close in size to yours - and asks a practical question: with one budget cycle, what can council actually deliver?"))
    f.append(P("<b>Four findings</b>", "h2"))
    f.extend(bullets([
        "<b>Shade beats reflectivity for people.</b> Tree shade and simple pergolas produced the largest felt-temperature improvements in the local studies (Cuiaba, Seville, Marseille, Christchurch). Measurements under shade are point readings, not city-wide averages.",
        "<b>Air temperature moves less than surface temperature.</b> A road can be 10-20 °C cooler at the surface after treatment while nearby air changes by a fraction of a degree. Councils should buy shade and cooling for people, not just lower surface numbers.",
        "<b>Cool pavement needs a test, not a rollout.</b> Tucson found no air-temperature benefit after correction for measurement timing; Sacramento's own guidance says most products cost more over their life than they save. Small pilots with an exit clause are the responsible choice.",
        "<b>Governance is cheap and decisive.</b> Canberra's single living-infrastructure plan and five-yearly LiDAR check, and Christchurch's rule that new development must provide canopy or pay, cost little and make delivery routine.",
    ]))
    f.append(P("<b>What this brief is not</b>", "h2"))
    f.append(P("It is not an engineering design manual and it does not quote a single universal price. Costs are local unit prices converted to a common hectare basis, with the conversion shown. Where a city published no price, the estimate is labelled a planning proxy. Temperatures are quoted exactly as the local source reported them, including cases where the result was neutral or negative."))
    f.append(PageBreak())

    # 3 method
    f.append(P("2. How the evidence was selected", "h1"))
    f.append(hr()); f.append(Spacer(1, 8))
    f.append(P("<b>City filter.</b> Municipalities of roughly 200,000-1,000,000 residents. At least two cases from each of four regions: North America, Southern Europe, South America and Australia/New Zealand. No East Asian city appears as a primary case."))
    f.append(P("<b>Source filter.</b> Every case cites a municipal open-data portal, council minutes or a peer-reviewed study of that specific city. National guidance and global reviews are used only as background, never as the case evidence."))
    f.append(P("<b>Four fields extracted per case.</b> Strategy type; estimated cost per hectare; measured temperature change with its published uncertainty; and the governance mechanism that pays for and runs the work."))
    f.append(P("<b>Cost conversion.</b> Costs per hectare come from (a) a municipal unit price multiplied out, (b) a municipal budget divided by the treated area, or (c) a clearly flagged planning proxy using a local unit price. No exchange-rate conversion is applied: figures stay in the currency of the case so the local price signal is preserved."))
    f.append(P("<b>Uncertainty rule.</b> A number without a stated error range is reported as a maximum, a single-season result or an assumption, using the source's own wording. Tucson is included precisely because its result was null after statistical correction - selective reporting would mislead council."))
    f.append(P("<b>Known limits.</b> Pilot areas are small, so cost per hectare at pilot scale is much higher than at full-network scale. Surface temperature and air temperature are different measures and are never mixed here. Shade readings are point comparisons of shade versus sun, not a city-wide average."))
    f.append(PageBreak())

    # 4 strategy families
    f.append(P("3. The four strategy families, in plain language", "h1"))
    f.append(hr()); f.append(Spacer(1, 8))
    fam = [
        ["Urban canopy and green space", "Trees, shrubs and wetlands cool by shading surfaces and releasing water vapour. Strongest local evidence; benefits grow as trees mature.", "Cuiaba, Neuquen, Canberra, Christchurch"],
        ["Shade structures", "Pergolas, shelters and green frames block sun where people stand or wait. Cheap, visible, quick to install.", "Marseille, Seville"],
        ["Cool roofs", "Light-coloured or vegetated roofs reflect sunlight and lower indoor heat. Best value when timed with a roof already due for replacement.", "Canberra, Sacramento"],
        ["Cool pavements", "Lighter or reflective road surfaces lower the road surface temperature. Air-temperature benefit is small and inconsistent; maintenance is the main risk.", "Tucson, Sacramento"],
    ]
    data = [[P("Family", "thead"), P("What it does", "thead"), P("Cases in this brief", "thead")]]
    data += [[P(a, "cellb"), P(b, "cell"), P(c, "cell")] for a, b, c in fam]
    t = Table(data, colWidths=[132, 286, 87])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    f.append(t)
    f.append(Spacer(1, 12))
    f.append(P("<b>Reading the temperature numbers</b>", "h2"))
    f.append(P("A surface reading is taken by pointing a sensor at the ground or roof. An air reading is taken in a shaded screen at human height. A 'felt' or comfort reading combines heat, wind and humidity. These are not interchangeable. Several headline numbers in the case studies are surface maxima; they tell council where shade is needed, not how much the whole city will cool."))
    f.append(P("<b>Reading the cost numbers</b>", "h2"))
    f.append(P("Per-hectare costs are a comparison tool, not a budget. A 144 m2 pergola pilot will always look expensive per hectare because design and monitoring costs are fixed. For a real programme, use the unit price (per tree, per square metre of coating) and add the same fixed costs once."))
    f.append(PageBreak())

    # 5-8 cases
    for pair in [[0, 1], [2, 3], [4, 5], [6, 7]]:
        f.append(P("4. Case studies - " + CASES[pair[0]]["region"], "h1"))
        f.append(hr()); f.append(Spacer(1, 7))
        f.extend(case_block(CASES[pair[0]]))
        f.extend(case_block(CASES[pair[1]]))
        f.append(PageBreak())

    # 9 synthesis
    f.append(P("5. What the eight cases say together", "h1"))
    f.append(hr()); f.append(Spacer(1, 8))
    f.append(P("<b>Cost is not the same as value.</b> The cheapest interventions in this sample are tree-based: seedling supply in Cuiaba, volunteer planting in Canberra and restoration planting in Christchurch. The most expensive per hectare are small shade pilots in Marseille and Seville, where the quoted figure includes design, furniture and monitoring as well as the shade itself. Neither figure should be copied into your budget without adjusting for local labour prices and site conditions."))
    f.append(P("<b>Governance predicts delivery more than technology does.</b> Canberra reports canopy cover every five years with a published error margin. Christchurch ties canopy to the development consent process. Sacramento adopted its plan by council resolution and then wrote implementation guidance. Tucson reported its null result through a bond oversight process. In each case an existing routine carried the heat work; none needed a new department."))
    f.append(P("<b>Measure what residents feel.</b> Programs that only report surface temperature can overstate success. Pair each surface reading with a simple air-temperature logger in a shaded screen and note the instrument error, as San Antonio's cool-pavement tests did with infrared thermometers accurate to plus or minus 2 °F."))
    f.append(P("<b>Three rules for a mid-sized city</b>", "h2"))
    f.extend(bullets([
        "Spend first on shade where people walk, wait and sit; treat tree survival as the performance measure.",
        "Pilot reflective surfaces on one street block, publish the result, and stop if there is no air-temperature or comfort gain.",
        "Write the monitoring rule into the capital programme so every heat project reports its own uncertainty.",
    ]))
    f.append(PageBreak())

    # 10 ranked checklist
    f.append(P("6. Ranked implementation checklist (10 items)", "h1"))
    f.append(hr()); f.append(Spacer(1, 6))
    f.append(P("Score = 50% cost-effectiveness + 50% political feasibility, each rated 1-5 from the case evidence. Higher score means do it first. All items fit inside an 18-month budget cycle.", "small"))
    f.append(Spacer(1, 5))
    data = [[P("#", "thead"), P("Action", "thead"), P("Cost", "thead"),
             P("CE", "thead"), P("PF", "thead"), P("Score", "thead"), P("When", "thead")]]
    for i, it in enumerate(CHECKLIST, 1):
        data.append([P(str(i), "cellb"), P(it["action"], "cell"), P(it["band"], "cell"),
                     P("%.1f" % it["ce"], "cell"), P("%.1f" % it["pf"], "cell"),
                     P("%.2f" % it["score"], "cellb"), P(it["when"], "cell")])
    t = Table(data, colWidths=[18, 268, 62, 26, 26, 34, 71], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    f.append(t)
    f.append(Spacer(1, 8))
    f.append(P("CE = cost-effectiveness (cooling and co-benefits per dollar). PF = political feasibility (ease of approval and delivery in one cycle). Scores are judgement calls grounded in the cited local evidence, not measured city outputs.", "small"))
    f.append(PageBreak())

    # 11 delivery plan
    f.append(P("7. An 18-month delivery plan", "h1"))
    f.append(hr()); f.append(Spacer(1, 8))
    phases = [
        ["Months 1-3", "Set up", "Pass the heat resolution, name the heat lead, adopt the measurement rule, and publish the cool-refuge map.",
         "CEO / planning"],
        ["Months 4-6", "See the problem", "Publish the heat and canopy map; choose the first two vulnerable blocks; order low-cost loggers and seedlings.",
         "Planning / sustainability"],
        ["Months 7-12", "Deliver visible shade", "Community planting days, bus-stop shade, street trees in the priority blocks; begin baseline readings.",
         "Parks / transport"],
        ["Months 13-18", "Lock it in", "Cool-roof retrofit at scheduled reroofing, canopy rule for new development, one cool-pavement pilot, first public results report.",
         "Facilities / planning"],
    ]
    data = [[P("Window", "thead"), P("Stage", "thead"), P("Deliverable", "thead"), P("Lead", "thead")]]
    data += [[P(a, "cellb"), P(b, "cell"), P(c, "cell"), P(d, "cell")] for a, b, c, d in phases]
    t = Table(data, colWidths=[68, 88, 274, 75])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    f.append(t)
    f.append(Spacer(1, 12))
    f.append(P("<b>Budget bands, not a budget</b>", "h2"))
    f.append(P("Low: under about US$50,000 equivalent, mainly staff time and seedlings. Low-Medium: up to about US$150,000. Medium: up to about US$500,000 depending on local prices. Use the unit prices in the case table to build your own numbers; do not convert the foreign-currency figures without checking current exchange rates."))
    f.append(P("<b>Reporting</b>", "h2"))
    f.append(P("One page, twice a year: trees planted and surviving, square metres shaded, surface and shaded-air readings with instrument error, and money spent. Publish it next to the canopy map so council and residents can see whether the programme is working."))
    f.append(P("<b>Decision gate at month 18</b>", "h2"))
    f.append(P("Keep, change or stop each treatment. Stop any intervention whose measured air-temperature or comfort effect is inside its own measurement error after a full summer."))
    f.append(PageBreak())

    # 12 sources
    f.append(P("8. Sources, caveats and how to reuse this brief", "h1"))
    f.append(hr()); f.append(Spacer(1, 8))
    f.append(P("All case sources are municipal open data, council records or peer-reviewed local studies. Full titles and links are given in the case table on pages 5-8; short forms are repeated here for reference.", "small"))
    f.append(Spacer(1, 4))
    for i, c in enumerate(CASES, 1):
        f.append(P("<b>%d. %s</b> - %s (%s)" % (i, c["city"], c["source"], c["url"]), "small"))
    f.append(Spacer(1, 8))
    f.append(P("<b>Caveats that matter for a council decision</b>", "h2"))
    f.extend(bullets([
        "Small pilots have high per-hectare costs; use unit prices for scaling.",
        "Surface cooling is not air cooling. Check which one a supplier is promising.",
        "Tree cooling depends on survival and maturity; budget watering and aftercare.",
        "Cool-pavement results range from strongly positive surface effects to no air-temperature benefit; require a local test.",
    ], "small"))
    f.append(Spacer(1, 6))
    f.append(P("This document was produced for bounty " + BOUNTY + " under order " + ORDER + ". It was not submitted to any external system. Companion files: a one-page eight-case comparison table and a one-page ranked checklist handout.", "small"))

    doc.build(f, onFirstPage=on_page, onLaterPages=on_page)


# ----------------------------------------------------------------------------
def build_table():
    doc = SimpleDocTemplate(OUT + "/" + STEM + "_table.pdf", pagesize=landscape(A4),
                            leftMargin=26, rightMargin=26, topMargin=24, bottomMargin=24,
                            title="Eight municipal heat-island case studies - comparison table")
    head = [P("City / region", "thead"), P("Strategy", "thead"), P("Cost / ha", "thead"),
            P("Measured outcome with uncertainty", "thead"), P("Governance", "thead"),
            P("Municipal source", "thead")]
    rows = [head]
    for c in CASES:
        rows.append([
            P("<b>%s</b><br/>%s" % (c["city"], c["region"]), "tcell"),
            P(c["strategy"], "tcell"),
            P(c["cost"] + "<br/>(" + c["cost_basis"].split(".")[0] + ")", "tcell"),
            P(c["outcome"] + " <b>Uncertainty:</b> " + c["uncertainty"], "tcell"),
            P(c["governance"], "tcell"),
            P(c["source"] + "<br/>" + c["url"], "tcell"),
        ])
    t = Table(rows, colWidths=[96, 94, 100, 226, 135, 139], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    f = [P("Eight municipal heat-island case studies - one-page comparison", "h2"),
         P("Bounty " + BOUNTY + "  |  Cost and temperature figures quoted with the uncertainty reported by each municipal or peer-reviewed local source.", "small"),
         Spacer(1, 5), t]
    doc.build(f)


def build_checklist():
    doc = SimpleDocTemplate(OUT + "/" + STEM + "_checklist.pdf", pagesize=A4,
                            leftMargin=34, rightMargin=34, topMargin=30, bottomMargin=28,
                            title="Ranked 10-item heat-island checklist - one-page handout")
    hc = ParagraphStyle("hc", fontName="Helvetica", fontSize=8.6, leading=12.2, textColor=INK)
    hcb = ParagraphStyle("hcb", fontName="Helvetica-Bold", fontSize=8.6, leading=12.2, textColor=INK)
    hh = ParagraphStyle("hh", fontName="Helvetica-Bold", fontSize=8.8, leading=12.4, textColor=colors.white)
    lead = ParagraphStyle("lead", fontName="Helvetica", fontSize=9.2, leading=13.2, textColor=GREY)
    head = [Paragraph(x, hh) for x in ["Rank", "Action for the next 18 months", "Cost",
                                       "CE", "PF", "Score", "When", "Lead"]]
    rows = [head]
    for i, it in enumerate(CHECKLIST, 1):
        rows.append([Paragraph(str(i), hcb), Paragraph(it["action"], hc),
                     Paragraph(it["band"], hc), Paragraph("%.1f" % it["ce"], hc),
                     Paragraph("%.1f" % it["pf"], hc), Paragraph("%.2f" % it["score"], hcb),
                     Paragraph(it["when"], hc), Paragraph(it["owner"], hc)])
    t = Table(rows, colWidths=[30, 230, 55, 24, 24, 32, 64, 53], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    f = [P("Ranked checklist - municipal heat-island action", "h2"),
         P("Bounty " + BOUNTY + ". Score = 50% cost-effectiveness (CE) + 50% political feasibility (PF), 1-5 each. Do highest score first. All items fit an 18-month cycle.", "small"),
         Spacer(1, 5), t, Spacer(1, 8),
         Paragraph("Rule at month 18: keep, change or stop. Stop any treatment whose measured air-temperature or comfort effect falls inside its own measurement error.", lead)]
    doc.build(f)


def verify():
    paths = [OUT + "/" + STEM + ".pdf", OUT + "/" + STEM + "_table.pdf",
             OUT + "/" + STEM + "_checklist.pdf"]
    expected = [12, 1, 1]
    for p, n in zip(paths, expected):
        r = PdfReader(p)
        text = "\n".join((pg.extract_text() or "") for pg in r.pages)
        print("%s | pages=%d (expected %d) | chars=%d" % (p.split("/")[-1], len(r.pages), n, len(text)))
        assert len(r.pages) == n, "page count mismatch"
        if p == paths[0]:
            assert BOUNTY in text, "bounty id missing from report"
            assert TITLE in text.replace("\n", " "), "title missing from report"
            for c in CASES:
                assert c["key"] in text, "case missing: " + c["key"]
            for it in CHECKLIST:
                assert it["action"][:28] in text, "checklist item missing: " + it["action"][:28]
        if p == paths[1]:
            for c in CASES:
                assert c["key"] in text, "table case missing: " + c["key"]
        if p == paths[2]:
            for it in CHECKLIST:
                assert it["action"][:28] in text, "handout item missing: " + it["action"][:28]
    print("VERIFY OK: 12-page report, 8 cases, 10 ranked checklist items, 2 one-page companions.")


if __name__ == "__main__":
    build_main()
    build_table()
    build_checklist()
    verify()
