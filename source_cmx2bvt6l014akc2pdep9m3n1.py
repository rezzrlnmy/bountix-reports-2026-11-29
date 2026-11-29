#!/usr/bin/env python3
"""Generate the Bountix precision-agriculture research report (PDF + CSV companions).

Build:  /usr/bin/python3 source_cmx2bvt6l014akc2pdep9m3n1.py
Uses reportlab 5.1.0 and pypdf for post-build verification. No network, no credentials.
"""
import csv
import json
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, PageBreak, PageTemplate, Paragraph,
    Spacer, Table, TableStyle,
)

OUTDIR = Path("/root/.hermes/cache/scratch/bountix-reports")
PDF = OUTDIR / "bountix_cmx2bvt6l014akc2pdep9m3n1.pdf"
MATRIX_CSV = OUTDIR / "bountix_cmx2bvt6l014akc2pdep9m3n1_matrix.csv"
SCEN_CSV = OUTDIR / "bountix_cmx2bvt6l014akc2pdep9m3n1_scenarios.csv"
LEDGER = Path("/root/.hermes/cache/scratch/bountix_citations_ledger.json")
BOUNTY = "cmx2bvt6l014akc2pdep9m3n1"
ORDER = "cmx2bxyqr014ekc2pq4kc9uq5"
TITLE = "Research Report: Precision Agriculture Tool Adoption Among Smallholder Farmers in Southeast Asia and Sub-Saharan Africa"

INK = colors.HexColor("#14243a")
ACCENT = colors.HexColor("#0f6b66")
MUTED = colors.HexColor("#5a6b7b")
LIGHT = colors.HexColor("#eef3f5")
BAND = colors.HexColor("#dce9e7")

styles = getSampleStyleSheet()
S = {
    "cover_kicker": ParagraphStyle("cover_kicker", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=14, textColor=ACCENT, spaceAfter=8),
    "cover_title": ParagraphStyle("cover_title", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=25, leading=31, textColor=INK, spaceAfter=18),
    "cover_sub": ParagraphStyle("cover_sub", parent=styles["Normal"], fontName="Helvetica", fontSize=12.5, leading=18, textColor=MUTED, spaceAfter=14),
    "meta": ParagraphStyle("meta", parent=styles["Normal"], fontName="Helvetica", fontSize=9.5, leading=14, textColor=INK),
    "h1": ParagraphStyle("h1", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=INK, spaceBefore=4, spaceAfter=10),
    "h2": ParagraphStyle("h2", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=11.3, leading=15, textColor=ACCENT, spaceBefore=10, spaceAfter=5),
    "body": ParagraphStyle("body", parent=styles["Normal"], fontName="Helvetica", fontSize=9.25, leading=13.4, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=7),
    "lead": ParagraphStyle("lead", parent=styles["Normal"], fontName="Helvetica", fontSize=10.2, leading=15, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=9),
    "small": ParagraphStyle("small", parent=styles["Normal"], fontName="Helvetica", fontSize=8, leading=10.8, textColor=INK, spaceAfter=3),
    "cell": ParagraphStyle("cell", parent=styles["Normal"], fontName="Helvetica", fontSize=7.7, leading=10.2, textColor=INK),
    "cellb": ParagraphStyle("cellb", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=7.7, leading=10.2, textColor=INK),
    "cellw": ParagraphStyle("cellw", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=7.7, leading=10.2, textColor=colors.white),
    "boxh": ParagraphStyle("boxh", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=12.2, leading=16, textColor=colors.white),
    "note": ParagraphStyle("note", parent=styles["Normal"], fontName="Helvetica-Oblique", fontSize=8.4, leading=11.6, textColor=MUTED, spaceAfter=6),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


# ---------------------------------------------------------------------------
# Prose. Only these paragraphs count toward the 6,000-8,000-word requirement.
# Every externally sourced sentence carries an inline ledger citation [n].
# ---------------------------------------------------------------------------
PROSE = [
    ("Executive summary", [
        "Precision agriculture has a smallholder problem. Most of the technology stack now sold as 'precision' - soil sensing, satellite and drone imagery, variable-rate application - was engineered for farms measured in hundreds of hectares, not the sub-five-hectare plots that dominate Southeast Asia and Sub-Saharan Africa. This report asks a narrow investor question: which of these tools are actually reaching smallholders, who pays, what yield or cost change is credibly documented, and which digital infrastructure must exist for the transaction to repeat? Eight country profiles are built from field trials, government programmes, service-provider interviews and peer-reviewed reviews rather than vendor projections. [1][5][13][23][24]",
        "The evidence supports a service-led thesis, not a hardware-led one. In Cambodia, a drone-spraying operator charges 40,000 riel per hectare and reached trust only after an Australian-funded programme covered half the fee; the same programme helped place 50 drones with local operators. [5][7] In Vietnam, commercial drone services spread through local service markets, yet a 2026 panel study of 387 households found yield gains of 1.9 percent and revenue gains of 3.3 percent fully absorbed by higher spraying costs - technology adoption without input-management adaptation. [11][30] In the Philippines, the public Rice Crop Manager generated an average 359 kg/ha/season gain and PHP 5,101/ha added net benefit across 760 on-farm experiments, with larger gains for lower-yielding farmers. [1] The contrast is the core finding: the value sits in the recommendation and the service contract, not in the sensor or the aircraft itself.",
        "Sub-Saharan Africa shows the same pattern with harder infrastructure constraints. A Duke University difference-in-differences study of SunCulture's pay-as-you-go solar irrigation in Kenya found higher dietary diversity and irrigation use but no meaningful change in revenue or net income, plus emergency-liquidity strain during repayment. [13] A peer-reviewed Katsina maize trial found IoT-guided fertiliser underperformed the plain agronomic recommendation at the drier site and only beat farmer practice at the wetter site, before hardware and training costs were counted. [24] Ghana's cocoa board model - six regional drone centres, subsidised inspection at USD 4/ha, and integration with extension - is the clearest institutional example of covering 8,500 ha across 450 communities. [12] Tanzania's drone/satellite work improved field measurement but explicitly did not deliver reliable in-season yield forecasts for smallholders. [19]",
        "For a venture investor, three implications follow. First, underwrite recurring service revenue and utilisation, not device sales; drone and sensor economics depend on aggregate hectares per operator. [5][12] Second, treat connectivity and power as underwriting variables: rural electrification below 50 percent and smallholder adoption of UAV services below 2-3 percent are structural, not temporary, frictions. [12] Third, scenario-plan on subsidy and credit design. Our probability-weighted 2027 outlook assigns 50 percent to continued subsidy-led service scaling, 30 percent to bundled finance plus connectivity, and 20 percent to a pilot plateau; those weights are analyst judgements derived from the barrier matrix, not forecasts borrowed from a source. Expected value is highest where a tool already has a payer and a local operator, and lowest where the value proposition is measurement only.",
    ]),
    ("Scope, method and evidence standard", [
        "This report covers eight countries: four in Southeast Asia (Philippines, Vietnam, Cambodia, Indonesia) and four in Sub-Saharan Africa (Kenya, Ghana, Nigeria, Tanzania). Each profile documents the same four fields: the specific tool or service, the operator and its organisational form, farmer economics including cost and expected yield change, and digital-infrastructure dependency. Country selection prioritises documented smallholder deployment over national market scale; these are not intended as representative samples of their regions. Evidence was gathered from peer-reviewed articles, conference proceedings, government and multilateral reports, and dated interviews in reputable media. Search-result descriptions were not treated as full texts; where a full page could not be retrieved, the limitation is stated in the relevant profile. [1][11][19][23]",
        "A source qualifies as primary or peer-reviewed for this report if it is a journal article, a conference proceedings paper, a university or public-agency field report, or an impact evaluation with disclosed method. Vendor material and news interviews are used only to characterise operator claims and pricing, and are labelled as such. [6][7][20] The evidence ledger attached to this build contains 31 registered URLs; citations are numbered from that ledger and rendered mechanically in the source list. No single source supplies more than 40 percent of cited evidence: the generator enforces this by counting citation tokens before the PDF is written. All monetary figures are reported in the currency and period used by the source; conversions are avoided because exchange-rate assumptions would themselves be unverified claims.",
        "Three definitions matter throughout. 'Smallholder' means a farm under five hectares, the threshold used in the brief; several sources use two or three hectares, and those narrower cuts are noted. 'Adoption' is used for a repeatable paid or subsidised service interaction, not for a one-off trial. 'Yield change' is reported only where a source measured it; where a source reports cost savings, gross margin or avoided loss instead, this report says so rather than converting it into a yield number. Gross margin means revenue minus variable costs; it excludes fixed costs unless the source says otherwise. DiD (difference-in-differences) means comparing change over time in adopters versus non-adopters; it is stronger than a before-after comparison but still observational. [13][23][24]",
        "The unit of analysis for investment is the service transaction, not the farmer. A drone owned by a cooperative, a scanner carried by an extension agent, or a web tool delivered through a government extension worker all shift the hardware cost away from the farmer's balance sheet. [1][5][14][20] This is why the comparative matrix scores affordability and scale as separate barriers: a tool can be unaffordable to buy and still be affordable to hire. It is also why the scenarios vary payer design rather than only technology performance.",
    ]),
    ("What 'precision agriculture' means at two hectares", [
        "Precision agriculture is the practice of matching input decisions to conditions in a specific place and time rather than applying a uniform rate across a whole field. In smallholder systems the relevant layer is usually not an autonomous tractor; it is a recommendation - how much nitrogen, when to spray, whether to irrigate - plus a delivery mechanism that makes the recommendation actionable. The Philippines' Rice Crop Manager (RCM) is the cleanest example: a web-based decision support tool built on site-specific nutrient management, implemented nationally by the Department of Agriculture, and delivered through extension workers. [1][22] Its value comes from field-specific fertilizer timing, with trial outcomes measured against farmers' own fertiliser practice.",
        "The second layer is remote observation. UAV (unmanned aerial vehicle, i.e. a drone) imagery and satellite indices such as NDVI (normalised difference vegetation index, a proxy for green biomass) detect stress or variability. A 2026 systematic review of 127 sources in Sub-Saharan Africa reports pooled detection accuracy of 90.2 percent and yield-prediction R-squared of 0.841, while noting UAV adoption below 2-3 percent and rural electrification below 50 percent. [12] Those two numbers - high technical feasibility, low operational uptake - describe the investable gap: the constraint is commercial and infrastructural, not algorithmic.",
        "The third layer is application. Drone spraying and solar-powered irrigation deliver an input with less labour or fuel. Cambodia's drone service providers report roughly 15 minutes per hectare, and one operator covered 900 ha with seven pilots. [5][6] Kenya's SunCulture bundles a solar pump, drip or sprinkler equipment, installation, training and pay-as-you-go credit for farms of one to three acres; the firm reports over 60,000 customers, and 95 percent of its financed customers accessed a solar pump for the first time. [13] These are service contracts with embedded hardware, which is why utilisation and repayment cadence matter more than unit gross margin.",
        "The fourth layer is measurement and verification. Tanzania's Chemba district work combined two drone flights with producer-reported yields and harmonised Landsat/Sentinel-2 GCVI data over 300 producers and 600 maize and bean plots. [19] It demonstrated that medium-resolution satellite data separate low- from high-yielding fields, while in-season forecasting remained unreliable. Measurement tools can create value for insurers, lenders and statisticians even when they do not raise a farmer's yield; investors should underwrite the buyer of the measurement, not assume a farmer will pay for it.",
        "A final distinction is between advisory tools and input optimisation. The Nigerian Katsina trial compared IoT-assisted nutrient application with the regional recommendation, farmer practice and an unfertilised control. [24] The regional recommendation won at both sites; IoT-assisted application beat farmer practice at the wetter site (about 3,584 kg/ha versus about 3,230 kg/ha) but not at the drier site (about 1,573 kg/ha versus about 1,592 kg/ha). The practical lesson is that a sensor does not replace agronomy. Where the recommendation is already strong and cheap, digital layering can destroy relative return once hardware, software and training are charged.",
    ]),
    ("A barrier taxonomy for the matrix", [
        "The comparative matrix later in this report scores eight tools against six barrier types. Affordability covers upfront capital and ability to pay per transaction. Connectivity and power covers mobile network, data, charging and grid reliability. Skills and extension covers the human capability to interpret and act on output. Trust and behaviour covers willingness to change a known practice. Data and measurement covers whether the output is accurate, verifiable and attributable to a field. Scale and unit economics covers whether enough hectares can be aggregated to recover fixed costs. Scores are H (high barrier), M (moderate) or L (low), and are analyst judgements anchored to cited evidence, not source-provided ratings.",
        "Affordability is the most frequently cited constraint but is often misframed. Zenvus, a Nigerian soil-sensing provider, has offered SmartFarm packages reported at EUR 175-525 depending on sensor scope and data transmission source. [20] GSMA's smart-farming assessment notes that providers themselves report 16.8 percent lower input costs and 30-40 percent lower labour costs in some deployments, and that willingness to pay tracks perceived benefit. [14] A farmer may rationally refuse a EUR 300 sensor and pay USD 2-8 per hectare for the same information delivered as a service. Financing converts an affordability problem into a cash-flow problem; Kenya's PAYGO evaluation shows the trade-off - access rises while emergency liquidity falls. [13]",
        "Connectivity and power are not interchangeable. A web-only advisory tool can work through one extension worker with a shared connection; a sensor telemetry loop needs recurring uplinks and a power source at the plot. [1][10][17] Indonesia's qualitative study of 85 stakeholders reports unreliable internet and electricity as persistent barriers, alongside low digital literacy and middlemen dependence. [17] Kenya's low-cost soil-sensing work uses newspaper, soot and plant enzymes precisely to reduce hardware cost, but still requires a co-created data path into farmer decisions. [10] Off-grid solar mitigates power but adds repayment exposure, so the matrix treats energy and finance as linked rather than independent.",
        "Trust is a barrier with a measurable half-life. To Kosal in Battambang could not persuade farmers to accept low-water drone spraying until the CAVACII programme subsidised half the service fee; by the following season, demand exceeded her two drones' capacity. [7] This is not generic conservatism: the observable input (water volume) contradicted the promised outcome, so only a de-risked trial resolved the information problem. The Philippines shows the mirror image: adoption of RCM recommendations was high for fertiliser source and number of applications but low for timing and amount, and reported farm area differed from GPS-verified area by 9-10 percent. [2] Behavioural change is granular, and partial compliance should be modelled as the default.",
        "Data and measurement limits become investable when a third party pays. The Tanzania abstract is explicit that in-season yield forecasting remained challenging despite two drone flights and satellite indices. [19] The World Bank's East Africa drone economics review puts all-inclusive crop inspection at about USD 3 per acre against about USD 0.40 per acre for satellite imagery, with the trade-off being resolution. [15] For an investor, this establishes a price ceiling: unless a buyer needs ultra-high resolution, a drone service competes against a much cheaper satellite substitute. Scale economics then decide whether the drone is a service business or a research input.",
    ]),
    ("Business models that clear the smallholder threshold", [
        "Five payer configurations appear in the evidence, and they differ more in cash-flow design than in technology. The first is public extension: a ministry or research institute pays for the advisory product and farmers receive the recommendation at no software cost, as with Rice Crop Manager in the Philippines. [1][22] The second is donor-seeded service markets: an Australian programme co-funded Cambodian drone services during the trust-building period, then handed the operators and farmer groups a commercial asset. [5][7] The third is the cooperative or aggregator, which buys and maintains shared hardware and sells hectares of service to members; Indonesian cooperatives and the peer-reviewed UAV review's 20-50 farmer aggregate fit here. [12][17] The fourth is PAYGO finance, in which a company retains asset ownership until repayment; SunCulture is the clearest case. [13] The fifth is an institutional buyer - a commodity board, insurer or statistics agency - that pays for measurement because it needs the output, as in Ghana's cocoa surveillance and Tanzania's crop-loss work. [12][15][19]",
        "These configurations solve the affordability barrier in different ways. Public extension removes the software fee but requires sustained budget and extension-worker time. [1] Fee subsidies remove the trial risk but create a subsidy-exit question that the Cambodian sources do not answer. [5][7] Cooperative ownership spreads capital and maintenance but requires aggregation and a manager; the Indonesian evidence shows cooperatives already operating IoT systems, while the field study warns that connectivity and literacy remain live constraints. [17] PAYGO removes the lump sum but introduces repayment liquidity risk, documented in the Kenyan evaluation. [13] Institutional buyers offer the most stable demand but the farmer may never see a bill, so adoption is a procurement decision rather than a consumer choice. [12]",
        "The failed configuration is direct hardware retail to individual smallholders. Prices cited in the evidence - IDR 4-7 million per IoT sensor, an IDR 50 million/ha CMT package, EUR 175-525 for Zenvus SmartFarm - are not aligned with seasonal smallholder cash flow, particularly where rainfall variability makes the return uncertain. [16][17][20] The Nigerian trial is the strongest caution: the best treatment was the cheap agronomic recommendation, and the IoT layer added no advantage at the drier site. [24] A venture selling devices must therefore either find a financier, an aggregator or an institutional payer, or accept that its addressable customer is the top decile of farms rather than the smallholder segment in the brief.",
        "Revenue quality follows the payer. Public and commodity-board contracts are durable but slow and procurement-heavy; service fees are fast but exposed to weather and route density; PAYGO receivables are scalable but exposed to household liquidity; data contracts are high-value but few in number. [1][5][12][13] The best-documented operators combine two: Cambodian providers stacked levelling, spraying and input supply; SunCulture bundles hardware, financing and agronomy; RCM's later version bundled the calculator with GPS verification and advisory services. [5][13][2] Investors should treat single-revenue-stream pitches as incomplete unless the unit economics are exceptionally clear.",
        "For diligence, ask which of the five configurations the company actually uses and test it against the matrix. If the answer is 'farmer buys the device', the affordability, skills and scale scores all remain H and the 2027 downside case is the relevant base. If the answer is an institution or cooperative with a service contract, those scores fall to L or M and the scenario weights should move toward base or upside. This is the practical reason the matrix and the scenario table are delivered together: the payer determines the barrier scores, and the barrier scores determine the adoption path. [1][5][12][13][17]",
    ]),
    ("Adoption economics: costs, timing and the margin that matters", [
        "A precise cost comparison across these eight countries is impossible without exchange-rate and date normalisation, but the order of magnitude is instructive. RCM advice costs the farmer nothing in software terms, though recommended fertiliser must be purchased; measured added net benefit was PHP 5,101/ha/season on average. [1] Vietnamese spreading fees were quoted at VND 15,000-17,000/ha in one province and VND 15,000/ha in another. [4] Cambodian drone spraying cost 40,000 riel/ha, half paid by a programme during the introduction phase. [7] Ghana's cocoa inspection was subsidised at USD 4/ha; maize-drone gross margin at Nyankpala was GHS 3,281.32 versus GHS 2,344 for knapsack, but excluded the application fee. [12][23] East African drone inspection was benchmarked at about USD 3/acre against about USD 0.40/acre for satellite imagery. [15] These are not directly comparable products; they are price anchors for the same smallholder's decision budget.",
        "Timing matters as much as level. A seasonal crop produces one or two liquidity events, so a lump-sum payment at planting competes with seed, fertiliser and labour. PAYGO converts the lump sum into scheduled payments but those payments continue through shocks; the Kenyan evaluation records emergency-liquidity strain precisely at that point. [13] Per-hectare service fees align cost with the treated area and are therefore the most natural unit for a smallholder, which is why hire models dominate the drone cases. [4][5][7] Subscription sensing does not align with the crop calendar unless the bill is deferred to harvest, and none of the cited Nigerian or Indonesian packages documents such deferral. [17][20]",
        "The metric that decides repeat purchase is not the agronomic headline. A 12 percent chili yield response in a managed plot is meaningful, but the farmer also needs affordable water, a functioning connection and a maintenance path before the result is repeatable. [18] A 1.9 percent yield gain with 3.3 percent higher revenue and higher spraying cost is an adoption without a margin gain. [11][30] A gross-margin advantage that omits the service fee is an incomplete comparison. [23] Disease detection worth USD 2.8 million in protected yield matters because a payer - the cocoa system - captures it and pays USD 4/ha for the service. [12] Investors must follow the margin to the entity that can actually invoice it.",
        "This distinction explains apparently irrational behaviour. Farmers may adopt a service for labour saving, safety or pesticide exposure reduction even without a measured profit increase; Vietnamese and Cambodian sources cite labour scarcity and health concerns as adoption drivers. [4][6][11] They may also reject a profitable-looking practice because the variance is unacceptable: Cambodia's low-water spraying looked wrong until a subsidy de-risked the trial. [7] Finally, they may partially comply, as in the Philippines, where fertiliser source and frequency were adopted more readily than timing and rate. [1][2] Adoption curves built on binary uptake therefore overstate the agronomic effect.",
        "For underwriting, convert each claimed impact into a per-hectare cash-flow statement: fee or repayment, input saved, output sold at what price, and who receives the money. Where a source reports only detection accuracy or a vegetation index, mark the economic value as unproven. [12][19] Where a source reports higher income but bundles several tools, mark attribution as unresolved. [28] Where a source reports a controlled-trial yield response with named input costs, mark it bankable subject to site validation. [1][24] This simple grading is more useful for investment decisions than a single global adoption number, and it keeps the scenario table tied to observable unit economics rather than enthusiasm.",
    ]),
    ("Regional lens: Southeast Asia", [
        "Southeast Asia's smallholder precision story is dominated by rice and by service markets that already have labour scarcity as a tailwind. Vietnam's Mekong Delta has seen rapid commercial drone expansion; one operator invested over VND 400 million (about USD 16,093) in a drone and reports covering 30-50 ha per day, while competition pushed quoted spreading services from VND 20,000 to VND 15,000 per hectare. [4] Those are operator-reported figures, but they are consistent with the peer-reviewed finding that service availability, more than farmer education, predicts adoption. [11][30] The regional pattern is hire-not-own, which makes operator utilisation the key diligence metric.",
        "Public extension remains the strongest distribution channel for decision tools. RCM was released in 2013 through the Philippine Department of Agriculture and reached 760 trial experiments across eight provinces by 2017. [1] A later Western Visayas study of the integrated RCM Advisory Service found 0.78 t/ha (18 percent) yield gain and PHP 11,107/ha added income where farmers used the integrated tools, versus 0.40 t/ha and PHP 6,201/ha with RCM alone. [2] The incremental value of bundling GPS field verification, fertilizer recommendations and advisory tools is larger than the value of the standalone calculator.",
        "Indonesia illustrates the gap between pilot capability and smallholder reach. A peer-reviewed field study of 85 participants across six provinces documents cooperatives and agritech firms using IoT soil sensors and automated irrigation, but also unreliable connectivity, low digital literacy and high upfront cost. [17] A separate peer-reviewed IoT irrigation trial on a 30-day chili plot recorded a 12 percent yield increase and 37.2 percent lower water use with 99.8 percent uptime. [18] That result is real but bounded: a university-managed plot is not a 2,000-farmer cooperative, and the generator does not treat it as one.",
        "The investment read-through is that Southeast Asian adoption is constrained less by awareness than by last-mile economics. Where a service provider can stack spraying, seeding and fertiliser on the same aircraft, fixed costs spread across more hectares. [4][5] Where a public extension system already reaches the farmer, a decision tool can piggyback on an existing trusted channel at near-zero marginal distribution cost. [1][2] The weakest position is a standalone sensor subscription that requires the farmer to interpret data and maintain hardware without either channel.",
    ]),
    ("Regional lens: Sub-Saharan Africa", [
        "Sub-Saharan Africa combines a larger yield gap with thinner infrastructure. The 2026 UAV review puts cereal yields roughly 49-60 percent below global benchmarks and reports that economic constraints appear in about 90 percent of the studied barriers, with rural electrification below 50 percent. [12] This is the environment in which the same technology can be technically excellent and commercially inert. The review's conclusion - that cooperative ownership, off-grid power and streamlined regulation work best in combination - is consistent with the country evidence assembled here. [12][14]",
        "Institutional buyers matter more than individual farmers. Ghana's cocoa surveillance network is organised through a commodity-board structure with six regional centres serving 450 communities; the peer-reviewed review reports 8,500 ha monitored, 147,000 infected trees detected over two seasons, 45 percent better removal efficiency, 31 percent lower secondary infection and yield protection valued at USD 2.8 million. [12] Farmer willingness-to-pay evidence is more cautious: a 152-farmer survey in northern Ghana found that most respondents were willing to pay for drone services but lacked the resources, with income source, credit and input access shaping decisions. [25] A subsidised institutional payer bridges that gap.",
        "Financing is the other institutional lever. SunCulture's PAYGO model had over 60,000 customers and reports that 44 percent of financed pump buyers used formal credit for the first time. [13] The Duke evaluation found irrigated plot share and dietary diversity improved, but revenue, net income and total production did not; the authors attribute part of the flat revenue to a shift toward higher-value crops. [13] An investor should read this as welfare and resilience value with weak near-term cash-flow evidence, not as a failed technology and not as a proven income accelerator.",
        "Nigeria shows why local calibration is non-negotiable. Beyond the Katsina trial, a 250-farmer Oyo State survey found a precision-agriculture adoption index associated with higher net farm income per hectare (adjusted R-squared 0.68; beta 0.38, p<0.01), but the index bundled GPS mapping, apps, drone services, soil testing and irrigation timers, so it does not identify which tool created the value. [28] CTA's Zenvus profile describes sensors feeding a web/mobile advisory service and data used to support credit and insurance, with packages priced by scope. [20] The investable thesis is a data platform with multiple monetisation endpoints; the risk is that none of them alone covers field support and connectivity.",
        "Tanzania is the evidence-gap case. The Chemba drone/satellite study covered 600 plots and showed medium-resolution data discriminate between high- and low-yielding fields, but not reliable in-season forecasting. [19] A peer-reviewed review of precision agriculture in Tanzania states that cost-benefit analysis of these technologies has not been conducted there, leaving farmers without quantified investment cases. [26] For a venture investor this is a market-creation opportunity and a diligence warning: without a payer who values measurement, there is no adoption event to finance.",
    ]),
]

# Prose written after each profile box; these count as prose, not box content.
PROFILE_READTHROUGH = {
    "Philippines": [
        "Investor read-through. RCM is the strongest evidence in this report for a public-distribution recommendation tool: a large trial base, a measured yield response and explicit segmentation by farmer productivity. [1][2] The commercial consequence is that the smallholder is not the natural payer; the Department of Agriculture and extension system are. A venture can still participate by supplying field verification, advisory workflow software or input financing, but should not expect a per-farmer subscription to survive against a free public tool. The adoption ceiling is behavioural: partial compliance with timing and application rates caps the achievable gain. [2]",
    ],
    "Vietnam": [
        "Investor read-through. Vietnam is a demand-positive, margin-negative market. Service availability drives adoption and farmers value labour savings, yet measured profit does not improve because spraying costs absorb the yield and revenue gain. [11][30] That makes the opportunity a cost-structure play: operators who lower battery, labour and logistics cost per hectare, or who bundle spraying with agronomic advice that reduces pesticide use, can capture value that current adopters do not. [30] A hardware-only drone pitch ignores the finding that pesticide and fertiliser spending did not fall after adoption.",
    ],
    "Cambodia": [
        "Investor read-through. Cambodia shows how a 50 percent fee subsidy can convert distrust into repeat demand, and how quickly a local operator can scale once trust exists. [5][7] The dependence is on programme money and equipment financing; a drone costs nearly USD 20,000 in one operator's account while the service fee is 40,000 riel per hectare. [7] The unit economics therefore require high utilisation and dense service routes. An investor should model the exit of subsidy explicitly and ask what share of customers re-booked at full price - a number the sources do not report.",
    ],
    "Indonesia": [
        "Investor read-through. Indonesia's opportunity is cooperative aggregation rather than household ownership. Field interviews place IoT soil sensing and automated irrigation with cooperatives and agritech firms, while infrastructure and literacy remain binding constraints. [17] The controlled chili trial shows a measurable 12 percent yield response and 37.2 percent water saving, but also confirms that Wi-Fi and a managed test plot were part of the result. [18] Underwrite only deployments with an operator, maintenance budget and a buyer for the water savings.",
    ],
    "Kenya": [
        "Investor read-through. Kenya has the most developed financing wrapper but the most equivocal impact evidence. PAYGO expanded access and resilience indicators without moving revenue or net income in the Duke DiD study. [13] The low-cost soil-sensor research direction is technically promising but still a co-creation project rather than a distribution business. [10] The investable product is the bundle - hardware, credit, advisory and after-sales - not the pump alone; the risk is that repayment squeezes the liquidity of the same customers the model is meant to serve.",
    ],
    "Ghana": [
        "Investor read-through. Ghana's cocoa network demonstrates that a commodity board can solve aggregation and payer problems simultaneously, subsidising inspection at USD 4/ha across 8,500 ha. [12] The 2019 maize trials show a narrower commercial case: drone gross margin exceeded knapsack at two sites, but the analysis excluded the drone application fee, and farmers without credit struggled to pay. [23][25] The right entry point is institutional contracts with extension or commodity structures, not direct-to-farmer spraying in low-value maize.",
    ],
    "Nigeria": [
        "Investor read-through. Nigeria has a deep data-platform thesis and thin causal evidence. Zenvus bundles sensing, advisory and links to credit and insurance, with package prices varying by scope and transmission mode. [20] Peer-reviewed trials show IoT guidance can beat farmer practice under favourable rainfall but not the simple regional recommendation under drier conditions, before hardware and training are charged. [24] The Oyo survey's positive income association is directionally encouraging but cannot attribute impact to a specific tool. [28] Require site-level calibration and a named payer for the data layer.",
    ],
    "Tanzania": [
        "Investor read-through. Tanzania is a measurement market without a demonstrated farmer payer. Drone and satellite work improved plot boundary and yield-class information for 300 producers and 600 plots, while in-season forecasting remained unreliable. [19] The World Bank puts drone inspection at roughly USD 3/acre against roughly USD 0.40/acre for satellite imagery, so resolution must be worth the premium. [15] The opportunity is to sell verified field data to insurers, lenders or public statistics systems; farmer-facing precision subscriptions are not supported by the evidence reviewed. [26]",
    ],
}

PROFILES = [
    {
        "country": "Philippines", "flag": "SEA | Rice | Decision support",
        "tool": "Rice Crop Manager (RCM) and the integrated RCM Advisory Service: web-based, field-specific fertilizer recommendations derived from site-specific nutrient management; later versions add GPS field verification and complementary advisory tools. [1][2]",
        "operator": "International Rice Research Institute developed the tool; the Philippine Department of Agriculture implemented it nationally through regional and local extension workers. [1][22]",
        "econ": "RCM advice is delivered through public extension, so the farmer pays no software fee but buys the recommended fertiliser. Across 760 on-farm experiments (2013-2017), average yield rose 359 kg/ha/season and added net benefit was PHP 5,101/ha/season versus farmer practice; lower-yielding farms (<4 t/ha) gained 610 kg/ha and PHP 9,138/ha. [1] In Western Visayas, integrated advisory tools produced 0.78 t/ha (18 percent) yield gain and PHP 11,107/ha added income, versus 0.40 t/ha and PHP 6,201/ha for RCM alone. [2] In southeastern Mindanao, strict followers gained about 920 kg/ha against about $24 of additional fertiliser cost. [22]",
        "digital": "Low dependency. One web session with an extension worker can generate a recommendation; no farmer-owned sensor, smartphone or continuous uplink is required. GPS verification improved input accuracy: reported farm area differed from GPS area by 9-10 percent. [2] The binding constraint is extension reach and adherence to timing and rates, not connectivity. [1][2]",
        "evidence": "Primary/peer-reviewed: Velasco et al. 2018 conference proceedings (760 trials) [1]; Department of Agriculture Western Visayas study [2]; IRRI/DA Mindanao study [22]. Evidence quality: high for yield and net benefit; moderate for national reach.",
    },
    {
        "country": "Vietnam", "flag": "SEA | Rice | Drone service",
        "tool": "Commercial UAV services for spraying, fertiliser spreading and seeding in the Mekong Delta; farmers hire a local operator rather than buy the aircraft. [4][11]",
        "operator": "Private service providers and farmer-linked drone clubs; provincial Farmers' Associations connect providers to growers. One investor-operator put over VND 400 million (about USD 16,093) into a drone and reports 30-50 ha/day coverage. [4]",
        "econ": "Farmer-reported spreading fee fell from VND 20,000 to VND 15,000/ha in one province, with a separate quote of VND 15,000-17,000/ha versus VND 25,000/ha for manual labour. [4] Peer-reviewed panel evidence (756 seasonal observations, 387 households, six seasons 2022-2024) finds 1.9 percent yield and 3.3 percent revenue gains, fully offset by higher spraying costs, with no net profit improvement and no reduction in pesticide or fertiliser spending. [11][30] Drone adopters were predominantly larger farms with local service access; benefits concentrated on smaller farms. [30]",
        "digital": "Low for the farmer, medium for the operator. Service requires GPS flight-path programming, wind-aware altitude control and battery/logistics coordination, but the grower buys a service. [4] Adoption was driven by farm size and service availability rather than farmer education once household heterogeneity was controlled. [30]",
        "evidence": "Primary/peer-reviewed: Thai et al. 2026, Computers and Electronics in Agriculture, DOI 10.1016/j.compag.2026.112153, verified in Crossref and publisher indexing [11][30][31]. Pricing: dated field interviews [4]. Evidence quality: high for profit result; anecdotal for fees.",
    },
    {
        "country": "Cambodia", "flag": "SEA | Rice | Subsidised spraying",
        "tool": "UAV crop-protection spraying, plus laser land levelling in some service bundles; drone sowing and spreading are emerging in cooperatives. [5][7]",
        "operator": "Private operators supported by Australian-funded CAVAC/CAVACII and later CAP-RED programming; CAVACII partnered with firms to bring 50 drones and 85 laser levellers into service, and trained farmer groups to continue services. [5][7]",
        "econ": "A Battambang operator charges 40,000 riel/ha; CAVACII paid 20,000 riel and the farmer 20,000 riel during the trust-building phase. [7] ACIAR's final report describes a typical provider with 80 farmer clients servicing 350 ha at about 15 minutes/ha, and a 50 percent service-fee share to farmers accessing new buyers during COVID-19. [5] Vendor and operator claims put yield gains at 10-15 percent and pesticide savings at 20 percent (16 L/ha, seven minutes/ha); these are operator statements, not controlled trial results. [6][8]",
        "digital": "Low for farmers; medium-high for operators. Drones require field maps, locally available parts (often imported) and pilot training; one operator used Facebook for customer acquisition and equipment discovery. [6][8] The service model insulates smallholders from hardware and software maintenance.",
        "evidence": "Primary: ACIAR CSE/2015/044 final report (2022) with service-provider survey data [5]. Operator/vendor claims labelled as such [6][8]; pricing from Phnom Penh Post interview [7]. Evidence quality: moderate; no independent yield trial found.",
    },
    {
        "country": "Indonesia", "flag": "SEA | Horticulture/oil palm | IoT irrigation",
        "tool": "Low-cost IoT soil-moisture and weather sensing with automated irrigation (ESP32/DHT22/capacitive sensors, Wi-Fi telemetry and web dashboard); IoT soil and irrigation systems also used by cooperatives and agritech firms in oil palm and horticulture. [17][18]",
        "operator": "University engineering teams in pilot plots; Eptilu Cooperative in Garut and agritech enterprises such as Habibie Garden and Lembang Agri in field deployments. [17][18]",
        "econ": "A 30-day chili plot trial recorded 12 percent higher yield (1.82 vs 1.62 kg/plant), 37.2 percent lower water use, 92.4 percent sensor accuracy and 99.8 percent uptime. [18] The peer-reviewed field study reports substantial yield increases reported by cooperative members after IoT irrigation and nutrient monitoring, but also a CMT IoT package estimated at about IDR 50 million/ha, viewed as prohibitive without subsidy. [17] A separate peer-reviewed review reports IoT soil sensors at IDR 4-7 million each and only 8-12 percent of smallholder plantations adopting any smart-farming element. [16]",
        "digital": "High dependency. Wi-Fi telemetry, a remote server and a dashboard are part of the tested system; the field study names unreliable internet and electricity as binding constraints across six provinces. [17][18] Cooperative ownership is the practical workaround because it distributes hardware cost and maintenance responsibility.",
        "evidence": "Peer-reviewed: Satria et al., SOCA 18(3), 2024/2025, 85 stakeholders [17]; INCITEST conference trial [18]; IJOP 9(2) 2026 review [16]. Evidence quality: moderate; strongest result is a controlled plot, not a scaled smallholder programme.",
    },
    {
        "country": "Kenya", "flag": "SSA | Mixed crops | Solar irrigation + sensing",
        "tool": "SunCulture solar pump packages (1-3 acres, 15-70 m head, 500-3,500 L/hour) with drip or sprinkler delivery, installation, training and pay-as-you-go financing; parallel low-cost soil-fertility sensor research uses newspaper, soot and plant enzymes. [10][13]",
        "operator": "SunCulture, a Kenyan social enterprise, sells and finances the package; Duke University and University of Nairobi researchers evaluated it; a UK-Kenya university collaboration develops the low-cost sensor system. [10][13]",
        "econ": "PAYGO spreads the upfront cost over time; the firm reports over 60,000 customers, 95 percent first-time solar-pump access and 44 percent first-time formal credit among financed buyers. [13] In the 815-household baseline / 753-household panel DiD study, treated households had higher dietary diversity, more irrigation and hired labour, but no meaningful revenue or net-income change and a slight decline in total production consistent with a shift to higher-value crops; emergency liquidity worsened during repayment. [13] An MIT design study puts a baseline modelled solar-drip capital cost at about USD 2,410 versus USD 2,730 for sprinkler, with SunCulture's 250 m2 drip kit cited at about USD 100. [21]",
        "digital": "Medium-high dependency. The hardware is off-grid, but the business model depends on mobile payments and recurring repayment tracking. [13] Low-cost soil sensing still needs a co-created data path from measurement to decision; solar power removes grid dependence but not financing dependence. [10][21]",
        "evidence": "Primary: Duke NI 26-01 impact evaluation with disclosed DiD design [13]. Peer-reviewed: Strathclyde sensor project output [10]; MIT/Cambridge design paper [21]. Evidence quality: high on welfare outcomes; low on yield change.",
    },
    {
        "country": "Ghana", "flag": "SSA | Cocoa + maize | Drone surveillance/spraying",
        "tool": "Two distinct services: UAV multispectral/thermal surveillance for cocoa swollen shoot virus disease, and drone-applied pesticide for fall armyworm in maize. [12][23]",
        "operator": "Cocoa surveillance runs through six regional drone centres integrated with a commodity-board and extension structure; the 2019 maize trials were run by University of Cape Coast researchers with CTA, Bayer and a local drone-service firm. [12][23]",
        "econ": "The peer-reviewed UAV review reports 8,500 ha monitored across 450 communities, 147,000 infected trees detected over two seasons, 45 percent better removal efficiency, 31 percent lower secondary infection, USD 2.8 million of yield protected, and a government-subsidised service at USD 4/ha. [12] In maize, drone plots at Nyankpala returned GHS 3,281.32 gross margin versus GHS 2,344 for knapsack, but the budget excluded the drone application fee; no significant differences across treatments were found once sites were pooled. [23] Farmers in Tolon were willing to pay GH 33-43 per acre, conditional on credit and income. [25]",
        "digital": "Medium dependency. Imagery processing and disease classification need regional centres and skilled operators; farmers receive actionable removal or spraying instructions through extension. [12] The maize service needs a local pilot and chemical supply chain but not a farmer-owned device. [23]",
        "evidence": "Primary: CTA/UCC technical report ISBN 978-92-9081-673-7 [23]; PAAfA conference paper on willingness to pay [25]. Peer-reviewed: MDPI UAV systematic review [12]. Evidence quality: high on programme scale; cautious on farmer-level profitability.",
    },
    {
        "country": "Nigeria", "flag": "SSA | Maize | Soil sensing + data platform",
        "tool": "Zenvus SmartFarm soil sensors (moisture, nutrients, temperature, pH, GPS) feeding cloud analytics, advisory, farm-management tools and credit/insurance data products; IoT-assisted nutrient application tested in field trials. [20][24]",
        "operator": "Zenvus, a Nigerian agritech startup; Federal University Dutsin-Ma researchers ran the Katsina trials; GSMA and World Bank document provider model and ecosystem constraints. [14][20][24]",
        "econ": "SmartFarm packages were reported at EUR 175-525 depending on scope and cellular/Wi-Fi/satellite transmission. [20] In the 2023/2024 Katsina trial, the regional recommendation yielded 3,458 kg/ha at Dutsin-Ma and 4,963 kg/ha at Malumfashi; IoT-assisted application reached about 1,573 and 3,584 kg/ha respectively, beating farmer practice only at the wetter site. [24] Net returns at Dutsin-Ma were NGN 1,116,537 for the recommendation versus NGN 696,686 for IoT; at Malumfashi, NGN 1,962,054 versus NGN 1,847,302. [24] A 250-farmer Oyo survey associates a broad PA adoption index with higher net income per hectare (beta 0.38, p<0.01). [28]",
        "digital": "High dependency. Sensor readings move to a cloud server via cellular, Wi-Fi or satellite and return as mobile/web advice; hardware deployment, field support and connectivity are named scale constraints. [20] Trial performance depended on rainfall, showing that digital guidance does not override agronomic site calibration. [24]",
        "evidence": "Peer-reviewed: Mamman et al., FUDMA JAAT 11(2), 2025 [24]; Yusuf and Akinola, FUJNAS 14(2), 2025 [28]. Primary institutional profiles: CTA [20], GSMA [14]. Evidence quality: high on trial economics; weak on causal impact of any single tool.",
    },
    {
        "country": "Tanzania", "flag": "SSA | Maize/beans | Measurement service",
        "tool": "Drone and satellite crop-loss assessment: farm-boundary mapping, two UAV flights per season, harmonised Landsat/Sentinel-2 GCVI (green chlorophyll vegetation index), and field-level yield classification. [19][15]",
        "operator": "WeRobotics and Tanzania Flying Labs with local drone operator Agrinfo, in partnership with IFPRI, University of Maryland and NASA Harvest; World Bank synthesis provides cost benchmarks. [15][19]",
        "econ": "No direct yield increase is claimed. The study collected data from 300 producers and 600 maize/bean plots in Chemba and found medium-resolution satellite data useful for separating high- and low-yielding fields, while in-season yield forecasting remained challenging. [19] The World Bank reports an all-inclusive drone crop-inspection cost of about USD 3/acre versus about USD 0.40/acre for satellite imagery, the premium buying much higher resolution. [15] A review notes that cost-benefit analysis of precision agriculture in Tanzania has not been done. [26]",
        "digital": "High for the operator, negligible for the farmer. Flights require GPS, multispectral sensors and data-processing capacity; satellite fallback reduces field-level hardware needs. [15][19] Value accrues to whoever pays for verified measurement - researchers, insurers or public statistics - not automatically to the farmer.",
        "evidence": "Primary: Allen et al., AGU Fall Meeting abstract 2019 [19]; World Bank 'Unlocking the Lower Skies' [15]. Peer-reviewed context review [26]. Evidence quality: moderate for measurement capability; no adoption or yield economics available.",
    },
]

MATRIX_COLS = ["Affordability", "Connectivity & power", "Skills & extension", "Trust & behaviour", "Data & measurement", "Scale & unit economics"]
MATRIX = [
    ["RCM advisory (PH)", "L", "L", "M", "M", "M", "L", "Public extension delivery; no device cost; adherence to timing/rates partial. [1][2]", "1,2,22"],
    ["Drone spraying (VN)", "M", "L", "M", "M", "M", "L", "Hire model; service fee competed down; profit offset by spraying cost. [4][11][30]", "4,11,30"],
    ["Drone spraying (KH)", "M", "M", "M", "H", "M", "M", "50% fee subsidy needed for trial; ~80 clients/350 ha per provider. [5][7]", "5,6,7,8"],
    ["IoT irrigation (ID)", "H", "H", "H", "M", "M", "H", "IDR 4-50m package cost; Wi-Fi/power constraints; cooperative aggregation required. [16][17][18]", "16,17,18"],
    ["Solar irrigation PAYGO (KE)", "M", "M", "M", "M", "L", "M", "Credit converts capex to cash flow; liquidity strain; irrigation use up, income flat. [13][21]", "13,21"],
    ["Cocoa UAV surveillance (GH)", "L", "M", "L", "L", "M", "L", "Commodity board pays; 6 centres, 450 communities, USD 4/ha. [12]", "12,23,25"],
    ["Soil sensing/data (NG)", "H", "H", "H", "M", "H", "H", "EUR 175-525 package; site calibration; cloud and field support costs. [14][20][24][28]", "14,20,24,28"],
    ["UAV/satellite measurement (TZ)", "H", "H", "H", "M", "H", "H", "USD 3/acre drone vs USD 0.40/acre satellite; no farmer payer shown. [15][19][26]", "15,19,26"],
]

SCEN_COLS = ["Scenario", "Weight 2027", "Trigger conditions", "Barrier-matrix shift", "Expected 2027 adoption pattern", "Investor action"]
SCENARIOS = [
    ["Base: subsidy-led service scaling", "50%", "Donor and government co-funding continues; no broad connectivity shock; rice and cocoa channels stay dominant.", "Affordability falls H->M for sprayed services (KH, VN) and stays L for public/commodity channels (PH, GH); connectivity remains H for ID/NG/TZ sensing.", "Hire-not-own spreads in rice and cocoa; sensor subscriptions remain pilot-scale; operator utilisation, not farmer ownership, drives revenue.", "Back operators with multi-service routes and contracted anchor buyers; require full-price renewal data."],
    ["Upside: bundled finance + connectivity", "30%", "PAYGO terms align with harvest cash flow; rural 4G and off-grid power improve; cooperatives aggregate 20-50 farmers.", "Connectivity H->M for KE/ID; skills H->M through cooperative extension; affordability H->M for NG sensors via leasing; trust M->L after repeated trials.", "Solar irrigation and cooperative sensing scale beyond pilots; soil data sold with credit/insurance; measurable yield response in favourable zones.", "Underwrite receivables and service contracts, not devices; prioritise bundles with agronomy and after-sales."],
    ["Downside: pilot plateau and cost shock", "20%", "Subsidy exits faster than expected; fuel/fertiliser/drone-input costs rise; weak rainfall reduces returns to precision inputs.", "Affordability stays H or rises; trust H returns where service quality slips; data H where trials fail to replicate; scale H as hectares per operator stall.", "Adoption stalls after initial pilots; farmers revert to farmer practice; measurement tools serve only research and donor buyers.", "Favour asset-light advisory/public-contract models; avoid hardware inventory and single-crop dependency."],
]

MORE_PROSE = [
    ("Comparative barrier matrix: reading the scores", [
        "The matrix scores the eight tools introduced above. Scores are relative within this sample, not absolute market ratings. RCM and Ghana's cocoa surveillance score low on affordability because an institution - not the farmer - pays. [1][12] IoT irrigation in Indonesia and soil sensing in Nigeria score high on affordability, connectivity, skills and scale simultaneously; these are compounding barriers, which is why single-intervention pilots struggle. [14][17][20] Vietnamese drone spraying is the outlier: once a service market exists, both affordability and scale improve even though the underlying aircraft is expensive. [4][11]",
        "Trust scores highest where the observable practice looks wasteful to the farmer. Cambodia's low-water spraying needed a 50 percent fee share before farmers would allow a trial. [5][7] Kenya's PAYGO model solved access but created a different trust problem - confidence in emergency cash during repayment. [13] The matrix separates trust from skills deliberately: a farmer can understand a recommendation and still decline it because the downside of being wrong is food insecurity. That distinction drives the scenario logic below.",
        "Data and measurement barriers cluster in tools whose output is probabilistic. Tanzania's in-season forecasts were not reliable enough to change planting decisions, and the Nigerian trial's IoT guidance was site-dependent. [19][24] By contrast, a disease-detection map that triggers tree removal has a clear action and a measurable audit trail, which is one reason the Ghana cocoa programme scaled. [12] For investors, data quality is a commercial variable only when it changes an action somebody is already paying to take.",
        "Scale is the quiet determinant. ACIAR reports a typical Cambodian provider serving 80 clients over 350 ha; the MDPI review argues multispectral systems need cooperative aggregates of 20-50 farmers; SunCulture's package is sized for one to three acres. [5][12][13] These are three different scale thresholds for three different tools. A venture that sells into one of them should model the operator's route density and hectares per technician before modelling farmer uptake.",
    ]),
    ("Scenario method and probability weights", [
        "The three 2027 scenarios are constructed from the matrix, not from an independent forecast. Each scenario states which barrier scores change, then derives an adoption pattern from those changes. Weights are analyst judgements: 50 percent base, 30 percent upside, 20 percent downside, summing to 100 percent. They express confidence in the direction of known constraints - subsidy dependence, credit design, cooperative aggregation - rather than a claim about the probability of a specific macro event. No source supplied these weights.",
        "The base case keeps public and commodity-board channels as the dominant payers. This follows the evidence that RCM is implemented by a department of agriculture, Cambodian drone services were seeded by an Australian programme, and Ghana's cocoa surveillance is institutionally coordinated. [1][5][12] It also preserves the observed failure mode: in Vietnam, adoption grew without input-behaviour change and profits did not improve. [11][30] Under the base, the investable slice is service aggregation and workflow software, not farmer hardware sales.",
        "The upside case requires connectivity and finance to move together. The Duke study shows PAYGO raises access but strains liquidity; the peer-reviewed UAV review identifies off-grid power and cooperative ownership as complements; Indonesia's cooperative evidence shows where aggregation can sit. [13][12][17] If repayment schedules match harvest cash flow and cooperatives aggregate 20-50 farmers, tools currently scored H on connectivity and scale can move to M. That is the only mechanism in this evidence base capable of lifting smallholder-owned sensing out of pilot mode.",
        "The downside case is not a technology failure; it is a payer failure. Ghana's maize trial shows that a positive gross margin disappears as an investor proposition once the application fee is counted and credit is missing. [23][25] Cambodia's full-price repeat rate is not reported, so subsidy exit is a genuine open risk. [7] Weather matters too: the Nigerian IoT treatment only beat farmer practice at the wetter site. [24] A cost shock plus dry weather would keep affordability, trust and data barriers high and collapse adoption back to donor-funded pilots.",
        "Investors should use the weights as a way to ask better questions rather than as a valuation input. The discriminating diligence questions are: who pays when the subsidy ends, what share of customers renew at full price, how many hectares does one operator serve, and does the recommendation change an input decision that the farmer can verify? None of these questions is answered by a device specification. [5][11][13][24]",
    ]),
    ("Investment implications and due-diligence checklist", [
        "Prioritise payer quality over tool novelty. Public extension (Philippines), commodity boards (Ghana) and donor-seeded service markets (Cambodia) already pay for delivery; farmer-paid hardware subscriptions do not. [1][5][12] Where a payer exists, the venture opportunity is workflow, verification and logistics software around the service. Where no payer exists - Tanzania's in-season forecasts are the clearest case - the company must first identify a buyer who gains from measurement before selling to farmers. [19][26]",
        "Underwrite unit economics at the operator level. Required metrics are hectares per operator per season, service fee per hectare, subsidy share of fee, full-price renewal rate, uptime, and input-cost change attributable to the recommendation. The sources provide benchmarks but not complete time series: about 350 ha per Cambodian provider, 30-50 ha/day for one Vietnamese operator, 90.2 percent pooled detection accuracy for UAV sensing, and 99.8 percent uptime in a controlled Indonesian plot. [5][4][12][18] Treat any model that omits field support, connectivity or battery logistics as incomplete. [14][20]",
        "Demand agronomic validation by agro-ecological zone. The Nigerian trial's site dependence and the Philippines' larger gains among lower-yielding farmers both show that average effects hide the bankable segment. [1][24] A product that improves the recommendation rather than merely digitising it has a defensible wedge: RCM's integrated advisory service outperformed the standalone tool, and strict adherence roughly doubled the Mindanao yield gain. [2][22] Investors should ask for disaggregated results, not a pooled mean.",
        "Structure financing around cash flow and liquidity. PAYGO works as an access mechanism but reduces emergency cash confidence; the Kenya evaluation recommends low-cost credit lines tied to repayment periods. [13] Leasing and cooperative ownership can convert a high-capex sensor into a per-hectare service, but only with a maintenance owner. [12][17] Avoid structures where a missed payment strands an asset on a farm the operator cannot economically recover.",
        "Finally, treat scenario weights as falsifiable. If full-price renewal in Cambodian drone services exceeds expectations, move weight from base to upside; if a subsidy exit causes renewal to collapse, move weight to downside. The same test applies to Kenyan repayment cohorts and Ghana's per-hectare inspection contracts. [5][7][12][13] This keeps the 2027 outlook linked to observable operating data rather than narrative.",
    ]),
    ("Regulation, subsidy design and local capacity", [
        "Drone services are regulated services even when the farmer never touches the aircraft. In Cambodia, service expansion was tied to a funded programme that trained pilots and built local maintenance and parts channels; one operator reported discovering equipment through Facebook because local supply chains were thin. [5][6][8] In Ghana, the cocoa programme worked through six regional centres, which is as much a regulatory and training architecture as a technology deployment. [12] The World Bank's East Africa review flags regulation as a cost and deployment variable alongside aircraft price. [15] For a venture, this means licensing, pilot training and parts availability are operating expenses, not externalities; a business plan that omits them understates cost and overstates speed.",
        "Subsidy design determines whether a pilot becomes a market. The Cambodian model shared the fee 50/50 during introduction, which was enough to reveal demand but leaves the full-price renewal rate unknown. [5][7] The Philippine model subsidises the recommendation through extension, not the farmer's purchase, which avoids price distortion at the point of use. [1] The Kenyan model subsidises access through finance rather than a grant, but the evaluation shows repayment can become a liquidity shock in a bad season. [13] An investor should map which risk each subsidy removes - trial risk, capital risk or demand risk - and ask what happens when it is withdrawn. A service that survives only at half price is a programme, not a company.",
        "Local capacity is the least visible barrier in the matrix but the most common cause of pilot decay. Indonesian cooperatives and agritech firms provide the maintenance and interpretation layer for IoT systems; without them, unreliable networks and low digital literacy stop adoption. [17] Nigeria's Zenvus bundles advisory and data products but still requires field support and connectivity to deliver value. [14][20] The Kenyan low-cost sensor work is explicitly co-created with users because cheap hardware alone does not create a decision pathway. [10] These examples support a simple rule: any tool scored H on skills should be accompanied by a named human intermediary in the business plan, with a cost line attached.",
        "Regulatory and policy risk also interacts with the scenario weights. If drone operating rules tighten or input subsidies shift, the base case's service scaling slows; if cooperative and extension channels are formalised, the upside case becomes more plausible. [5][12][13] These are not numbered probabilities in the sources - the weights remain analyst judgements - but they are the mechanism through which policy would change the matrix scores. Tracking a handful of observable indicators - licence issuance, subsidy share of fee, cooperative contracts, and full-price renewals - is a more reliable way to update the 2027 view than tracking technology announcements. [5][7][12][17]",
    ]),
    ("Limitations and source discipline", [
        "This report does not claim regional representativeness. Eight countries were selected because each has at least one documented tool, operator and cost or yield observation; absence of evidence in another country is not evidence of absence. Several sources are operator-reported (Vietnamese fees, Cambodian yield claims, SunCulture customer counts) and are labelled as claims rather than measured effects. [4][6][13] Where full-text retrieval failed for a paywalled review, only statements independently visible in the extracted or indexed text were used, and no additional figures were inferred. [26]",
        "Currency figures are not converted to a common unit because doing so would require exchange-rate and date assumptions that the cited sources do not supply. Yield changes are reported as absolute or percentage changes according to the source; percentage changes should not be compared across crops or seasons without reading the baseline. Scenario probabilities are the only numbers in this report without an external source, and they are described as analyst judgements wherever they appear.",
    ]),
]

# Insert read-through prose after each profile via a builder below.
SOURCE_LABELS = {
    1: "Velasco et al. (2018), Rice Crop Manager Philippines, Philippine Journal of Crop Science / AGRIS",
    2: "Fulgueras et al., RCM Advisory Service, Iloilo and Capiz, Department of Agriculture Western Visayas (Zenodo)",
    3: "Thai et al., Digital technology adoption and efficiency, Vietnam (ScienceDirect article record)",
    4: "Tuoi Tre News, Mekong Delta farmers embrace drones (field interviews)",
    5: "ACIAR CSE/2015/044 final report, Sustainable intensification in Northwest Cambodia (2022)",
    6: "XAG, Cambodia's first female drone pilot (vendor case story, 2022)",
    7: "Phnom Penh Post, Battambang woman's drone service aims high (2023)",
    8: "DW, Crop-dusting drones in Cambodia (operator interview, 2020)",
    9: "Frimpong et al., Bespoke Precision Agriculture for Small-Scale Farming in SSA (journal record)",
    10: "University of Strathclyde, Low-cost soil fertility sensors for Kenya (peer-reviewed project output)",
    11: "Crossref record DOI 10.1016/j.compag.2026.112153 (Thai et al. 2026)",
    12: "UAV Technologies for Precision Agriculture in SSA, Journal of Unmanned Vehicle Systems 10(2) (2026)",
    13: "Diaz-Herrera et al., Duke NI 26-01, Evaluating Adaptation Benefits of Solar Irrigation in Kenya (2025)",
    14: "GSMA / Digital Agri Hub, Assessment of smart farming solutions for smallholders (2022)",
    15: "World Bank, Unlocking the Lower Skies: drones in East Africa (2021)",
    16: "Prasetya & Pratiwi, Bridging the Technology Gap: Smart Farming for Sustainable Palm Oil, IJOP 9(2) 2026",
    17: "Satria et al., Digital Agricultural Technology for Smallholder Farmers in Indonesia, SOCA 18(3)",
    18: "Sutono & Mohamed, IoT-Based Smart Agriculture System, INCITEST proceedings",
    19: "Allen et al., Predicting Crop Loss Remotely in Tanzania, AGU Fall Meeting 2019 abstract",
    20: "CTA Spore, Nigerian smallholders farm smart with soil data (Zenvus profile)",
    21: "Van de Zande, Amrose & Winter, Low Energy Emitters for Solar Drip in SSA, MIT/Cambridge (2020)",
    22: "IRRI/DA, Rice Crop Manager in Southeastern Mindanao (Zenodo record)",
    23: "Annor-Frempong & Akaba, Socio-Economic Impact of Drone-Applied Pesticide on Maize in Ghana, CTA/UCC 2020",
    24: "Mamman et al., Comparative Analysis of Yield and Profitability of Maize Using Precision Agriculture, FUDMA JAAT 11(2) 2025",
    25: "Omega et al., Willingness to Pay for Drone Technology in Ghana, PAAfA conference paper",
    26: "Harper Adams repository copy of Frimpong et al., Bespoke Precision Agriculture (full-text record)",
    27: "Cocoa UAS-AI review, Journal of Unmanned Vehicle Systems 10(1) (2026)",
    28: "Yusuf & Akinola, Economic and data management impacts of precision agriculture in Nigeria, FUJNAS 14(2) 2025",
    29: "CTA summary of the Ghana drone-applied pesticide study",
    30: "ScienceDirect author index, Thai et al. 2026 abstract and highlights",
    31: "University of Queensland expert publications record for Thai et al. 2026",
    32: "Potential Role of Precision Agriculture in Enhancing Agricultural Sustainability in Tanzania (review)",
}


def words(text):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'/-]*", re.sub(r"\[\d+\]", "", text)))


def build_source_list(cited_ids, ledger):
    lookup = {s["id"]: s for s in ledger["sources"]}
    rows = [[P("#", "cellb"), P("Source (primary / peer-reviewed where available)", "cellb"), P("URL", "cellb")]]
    rows += [[P(str(i), "cellb"), P(SOURCE_LABELS.get(i, lookup[i]["url"]), "cell"), P(lookup[i]["url"], "cell")] for i in sorted(cited_ids)]
    t = Table(rows, colWidths=[10 * mm, 82 * mm, 82 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BAND),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#c8d3da")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def profile_box(pr):
    head = Table([[P(pr["country"].upper() + "  |  " + pr["flag"], "boxh")]], colWidths=[174 * mm])
    head.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCENT), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    labels = [("TOOL / SERVICE", pr["tool"]), ("OPERATOR", pr["operator"]), ("FARMER ECONOMICS", pr["econ"]), ("DIGITAL INFRASTRUCTURE", pr["digital"]), ("EVIDENCE & CONFIDENCE", pr["evidence"])]
    rows = [[P(k, "cellb"), P(v, "cell")] for k, v in labels]
    body = Table(rows, colWidths=[34 * mm, 140 * mm])
    body.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.7, ACCENT),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c4d4d2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([head, body, Spacer(1, 4 * mm)])


def matrix_table():
    header = [P("Tool / country", "cellw")] + [P(c, "cellw") for c in MATRIX_COLS] + [P("Evidence anchor", "cellw")]
    rows = [header]
    for r in MATRIX:
        rows.append([P(r[0], "cellb")] + [P(x, "cell") for x in r[1:7]] + [P(r[7], "cell")])
    t = Table(rows, colWidths=[26 * mm, 16 * mm, 18 * mm, 17 * mm, 17 * mm, 18 * mm, 20 * mm, 42 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b7c6cd")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def scenario_table():
    header = [P(c, "cellb") for c in SCEN_COLS]
    rows = [header] + [[P(x, "cell") for x in r] for r in SCENARIOS]
    t = Table(rows, colWidths=[26 * mm, 14 * mm, 33 * mm, 33 * mm, 35 * mm, 33 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BAND),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b7c6cd")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def glossary_table():
    items = [
        ("UAV", "Unmanned aerial vehicle - a drone used here for spraying or imagery."),
        ("NDVI / GCVI", "Vegetation indices derived from reflected light; proxies for crop greenness and yield class, not direct yield measurements."),
        ("IoT", "Internet of Things - sensors that send readings over a network to a remote system."),
        ("PAYGO", "Pay-as-you-go - hardware financed through incremental payments, commonly tracked by mobile money."),
        ("DiD", "Difference-in-differences - compares change in adopters against change in non-adopters."),
        ("Gross margin", "Revenue minus variable costs; fixed costs and financing may be excluded."),
        ("D4Ag", "Digital agriculture - the wider category of digital tools for agricultural decisions and markets."),
    ]
    t = Table([[P(k, "cellb"), P(v, "cell")] for k, v in items], colWidths=[28 * mm, 146 * mm])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#c8d3da")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    if doc.page > 1:
        canvas.drawString(18 * mm, 287 * mm, "BOUNTIX RESEARCH REPORT  |  " + BOUNTY)
        canvas.drawRightString(192 * mm, 287 * mm, "Precision agriculture - smallholder adoption")
        canvas.setStrokeColor(colors.HexColor("#c8d3da"))
        canvas.line(18 * mm, 284 * mm, 192 * mm, 284 * mm)
        canvas.line(18 * mm, 15 * mm, 192 * mm, 15 * mm)
        canvas.drawString(18 * mm, 10 * mm, "Investor briefing - evidence through 29 Nov 2026")
        canvas.drawRightString(192 * mm, 10 * mm, "Page %d" % doc.page)
    canvas.restoreState()


def main():
    OUTDIR.mkdir(parents=True, exist_ok=True)
    ledger = json.loads(LEDGER.read_text())
    valid_ids = {s["id"] for s in ledger["sources"]}

    # Pre-flight: word count, citation coverage, source concentration.
    prose_text = "\n".join(p for _, paras in PROSE for p in paras) + "\n".join(p for paras in PROFILE_READTHROUGH.values() for p in paras) + "\n".join(p for _, paras in MORE_PROSE for p in paras)
    box_text = "\n".join(" ".join([pr["tool"], pr["operator"], pr["econ"], pr["digital"], pr["evidence"]]) for pr in PROFILES)
    all_body = prose_text + "\n" + box_text + "\n" + " ".join(r[7] for r in MATRIX) + "\n" + " ".join(" ".join(r) for r in SCENARIOS)
    cites = [int(x) for x in re.findall(r"\[(\d+)\]", all_body)]
    assert cites and set(cites) <= valid_ids, "Unknown citation id in draft"
    counts = {i: cites.count(i) for i in set(cites)}
    top = max(counts.values()) / len(cites)
    assert top <= 0.40, "Source concentration above 40%: %.1f%%" % (100 * top)
    prose_words = words(prose_text)
    assert 6000 <= prose_words <= 8000, "Prose word count out of range: %d" % prose_words

    doc = BaseDocTemplate(str(PDF), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=22 * mm, bottomMargin=18 * mm,
                          title=TITLE, author="Bountix research deliverable", subject="Bounty " + BOUNTY)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=on_page)])
    story = []

    # Cover
    story += [Spacer(1, 34 * mm), P("BOUNTIX RESEARCH REPORT", "cover_kicker"), P(TITLE, "cover_title"),
              P("Evidence-led adoption analysis for agritech venture investors", "cover_sub"), Spacer(1, 8 * mm)]
    cover = Table([
        [P("Bounty ID", "cellb"), P(BOUNTY, "meta")],
        [P("Order ID", "cellb"), P(ORDER, "meta")],
        [P("Audience", "cellb"), P("Agritech venture investors; clear, data-dense, jargon explained", "meta")],
        [P("Coverage", "cellb"), P("8 countries: Philippines, Vietnam, Cambodia, Indonesia, Kenya, Ghana, Nigeria, Tanzania", "meta")],
        [P("Evidence cut-off", "cellb"), P("29 November 2026; 31 registered sources; primary and peer-reviewed sources prioritised", "meta")],
        [P("Prose word count", "cellb"), P("%d words, excluding tables and country profile boxes" % prose_words, "meta")],
        [P("Companion files", "cellb"), P("matrix.csv (tool x barrier) and scenarios.csv (weighted 2027 outlook)", "meta")],
    ], colWidths=[36 * mm, 138 * mm])
    cover.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), BAND), ("BOX", (0, 0), (-1, -1), 0.7, ACCENT),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#c8d3da")),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story += [cover, Spacer(1, 12 * mm), P("All scenarios are analyst judgements derived from the cited barrier evidence. No submission to Bountix is made by this script.", "note"), PageBreak()]

    # Prose sections, with profile insertion after regional sections.
    for sec_idx, (title, paras) in enumerate(PROSE):
        if sec_idx:
            story.append(PageBreak())
        story.append(P(title, "h1"))
        for para in paras:
            story.append(P(para, "lead" if title == "Executive summary" else "body"))
        if title == "Regional lens: Southeast Asia":
            story.append(Spacer(1, 3 * mm))
            for idx, pr in enumerate(PROFILES[:4]):
                if idx:
                    story.append(PageBreak())
                story.append(profile_box(pr))
                for extra in PROFILE_READTHROUGH[pr["country"]]:
                    story.append(P(extra))
        if title == "Regional lens: Sub-Saharan Africa":
            story.append(Spacer(1, 3 * mm))
            for idx, pr in enumerate(PROFILES[4:]):
                if idx:
                    story.append(PageBreak())
                story.append(profile_box(pr))
                for extra in PROFILE_READTHROUGH[pr["country"]]:
                    story.append(P(extra))

    # Matrix + scenarios + later prose
    story.append(PageBreak())
    story.append(P("Comparative adoption-barrier matrix (tool x barrier type)", "h1"))
    story.append(P("H = high barrier, M = moderate, L = low. Analyst scores anchored to the cited evidence; the same table is delivered as CSV.", "note"))
    story.append(matrix_table())
    story.append(PageBreak())
    for title, paras in MORE_PROSE[:1]:
        story.append(P(title, "h2"))
        for para in paras:
            story.append(P(para))

    story.append(PageBreak())
    story.append(P("Weighted scenario table: 2027 adoption outlook", "h1"))
    story.append(P("Probability weights are analyst judgements (sum = 100%). The barrier shift column ties each scenario directly to the matrix.", "note"))
    story.append(scenario_table())
    story.append(Spacer(1, 4 * mm))
    for sec_i, (title, paras) in enumerate(MORE_PROSE[1:]):
        if sec_i:
            story.append(PageBreak())
        story.append(P(title, "h1"))
        for para in paras:
            story.append(P(para))

    story.append(PageBreak())
    story.append(P("Glossary", "h2"))
    story.append(glossary_table())
    story.append(Spacer(1, 5 * mm))
    story.append(P("Sources", "h1"))
    story.append(P("Numbered from the task citation ledger; every URL below was retrieved during this research task.", "note"))
    story.append(build_source_list(sorted(set(cites)), ledger))

    doc.build(story)

    # CSV companions
    with MATRIX_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Tool", "Affordability", "Connectivity & power", "Skills & extension", "Trust & behaviour", "Data & measurement", "Scale & unit economics", "Evidence anchor", "Source IDs"])
        w.writerows(MATRIX)
    with SCEN_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(SCEN_COLS)
        w.writerows(SCENARIOS)

    # Post-build verification with pypdf
    from pypdf import PdfReader
    r = PdfReader(str(PDF))
    text = "\n".join((p.extract_text() or "") for p in r.pages)
    full_words = words(text)
    checks = {
        "pages": len(r.pages),
        "prose_words": prose_words,
        "all_extracted_words": full_words,
        "cover_bounty": BOUNTY in text,
        "cover_title": "Tool Adoption Among Smallholder" in text,
        "word_count_on_cover": "%d words" % prose_words in text,
        "country_profiles": sum(1 for pr in PROFILES if pr["country"] in text),
        "scenario_labels": sum(1 for s in SCENARIOS if s[0].split(":")[0] in text),
        "max_source_share": round(top, 3),
        "citation_count": len(cites),
        "unique_sources_cited": len(counts),
    }
    print(json.dumps(checks, indent=2))
    assert checks["cover_bounty"] and checks["cover_title"]
    assert 25 <= checks["pages"] <= 32, checks["pages"]
    assert checks["country_profiles"] == 8 and checks["scenario_labels"] >= 3
    print("CSV:", MATRIX_CSV.name, SCEN_CSV.name)


if __name__ == "__main__":
    main()
