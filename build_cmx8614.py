#!/usr/bin/env python3
"""Build the DePIN micro-mobility charging research report (ReportLab platypus, reportlab 5.1.0)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, NextPageTemplate)
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.charts.piecharts import Pie

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8614zg046okc2pyalcjq5v.pdf"
NAVY = colors.HexColor("#12263a")
TEAL = colors.HexColor("#0f766e")
LIGHT = colors.HexColor("#eef2f5")
GREY = colors.HexColor("#5b6770")
RULE = colors.HexColor("#c9d2d9")

def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.6, leading=13.2, alignment=TA_JUSTIFY,
                spaceAfter=5, textColor=colors.HexColor("#1b2430"))
    base.update(kw)
    return ParagraphStyle(name, **base)

BODY = S("body")
H1 = S("h1", fontName="Helvetica-Bold", fontSize=15.5, leading=19, spaceBefore=14, spaceAfter=7,
       alignment=TA_LEFT, textColor=NAVY)
H2 = S("h2", fontName="Helvetica-Bold", fontSize=11.8, leading=15, spaceBefore=10, spaceAfter=4,
       alignment=TA_LEFT, textColor=TEAL)
H3 = S("h3", fontName="Helvetica-Bold", fontSize=10.2, leading=13.5, spaceBefore=8, spaceAfter=3,
       alignment=TA_LEFT, textColor=colors.HexColor("#1b2430"))
BULLET = S("bullet", leftIndent=11, bulletIndent=2, spaceAfter=3)
CAP = S("cap", fontName="Helvetica-Bold", fontSize=8.4, leading=10.8, spaceBefore=7, spaceAfter=2,
        alignment=TA_LEFT, textColor=NAVY)
SRC = S("src", fontSize=7.4, leading=9.4, spaceBefore=1, spaceAfter=8, alignment=TA_LEFT, textColor=GREY)
SMALL = S("small", fontSize=8.2, leading=11)
TITLE = S("title", fontName="Helvetica-Bold", fontSize=24, leading=28, alignment=TA_LEFT, textColor=NAVY)
SUBT = S("subt", fontName="Helvetica", fontSize=13, leading=17, alignment=TA_LEFT, textColor=TEAL)
META = S("meta", fontSize=9.4, leading=13.5, alignment=TA_LEFT)

def P(t, style=BODY):
    return Paragraph(t.replace("**", "<b>"), style)

def bullets(items, style=BULLET):
    return [Paragraph(x.replace("**", "<b>"), style, bulletText="\u2022") for x in items]

# ------------------------------------------------------------------ figures (original drawings)
def fig_charger_additions():
    d = Drawing(470, 205)
    d.add(Rect(0, 0, 470, 205, fillColor=None, strokeColor=RULE, strokeWidth=0.7))
    d.add(String(8, 190, "Global public charging points added per year (millions)", fontSize=8.4,
                fontName="Helvetica-Bold", fillColor=NAVY))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 55, 25, 360, 150
    bc.data = [[1.3, 1.8]]
    bc.categoryAxis.categoryNames = ["2024", "2025"]
    bc.categoryAxis.labels.fontName = "Helvetica"; bc.categoryAxis.labels.fontSize = 8
    bc.valueAxis.valueMin, bc.valueAxis.valueMax = 0, 2.2
    bc.valueAxis.labels.fontSize = 7.5
    bc.bars[0].fillColor = TEAL; bc.bars[0].strokeColor = TEAL
    bc.groupSpacing = 60; bc.barWidth = 60
    d.add(bc)
    d.add(String(8, 12, "Source: IEA Global EV Outlook 2025 and 2026 (global additions).", fontSize=6.8, fillColor=GREY))
    return d

def fig_helium_gap():
    d = Drawing(470, 205)
    d.add(Rect(0, 0, 470, 205, fillColor=None, strokeColor=RULE, strokeWidth=0.7))
    d.add(String(8, 190, "Offload price per gigabyte: protocol vs wholesale (USD)", fontSize=8.4,
                fontName="Helvetica-Bold", fillColor=NAVY))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 60, 25, 350, 150
    bc.data = [[0.50, 0.10]]
    bc.categoryAxis.categoryNames = ["Protocol rate", "Wholesale (carrier)"]
    bc.categoryAxis.labels.fontName = "Helvetica"; bc.categoryAxis.labels.fontSize = 7.6
    bc.valueAxis.valueMin, bc.valueAxis.valueMax = 0, 0.6
    bc.valueAxis.labels.fontSize = 7.5
    bc.bars[0].fillColor = colors.HexColor("#b45309"); bc.bars[0].strokeColor = colors.HexColor("#b45309")
    bc.groupSpacing = 70; bc.barWidth = 90
    d.add(bc)
    d.add(String(8, 12, "Source: EV3 Ventures, DeWi 2025 Update; Deepwaters Capital, 2026.", fontSize=6.8, fillColor=GREY))
    return d

def fig_blink_mix():
    d = Drawing(470, 210)
    d.add(Rect(0, 0, 470, 210, fillColor=None, strokeColor=RULE, strokeWidth=0.7))
    d.add(String(8, 195, "Blink Charging FY2024 revenue by stream (USD millions)", fontSize=8.4,
                fontName="Helvetica-Bold", fillColor=NAVY))
    pie = Pie()
    pie.x, pie.y, pie.width, pie.height = 30, 25, 140, 140
    pie.data = [81.7, 34.8, 9.7]
    pie.labels = []
    pie.slices[0].fillColor = NAVY; pie.slices[1].fillColor = TEAL; pie.slices[2].fillColor = colors.HexColor("#94a3b8")
    pie.slices[0].strokeColor = colors.white; pie.slices[1].strokeColor = colors.white; pie.slices[2].strokeColor = colors.white
    d.add(pie)
    d.add(String(205, 140, "Product sales 81.7", fontSize=8, fontName="Helvetica-Bold", fillColor=NAVY))
    d.add(String(205, 124, "Service revenue 34.8", fontSize=8, fontName="Helvetica-Bold", fillColor=TEAL))
    d.add(String(205, 108, "Other revenue 9.7", fontSize=8, fontName="Helvetica-Bold", fillColor=GREY))
    d.add(String(205, 88, "Total 126.2; gross margin 32%;", fontSize=7.6))
    d.add(String(205, 78, "19,771 chargers contracted,", fontSize=7.6))
    d.add(String(205, 68, "deployed or sold in FY2024.", fontSize=7.6))
    d.add(String(8, 12, "Source: Blink Charging Form 8-K, FY2024 results, filed 13 March 2025.", fontSize=6.8, fillColor=GREY))
    return d

def fig_nevi():
    d = Drawing(470, 180)
    d.add(Rect(0, 0, 470, 180, fillColor=None, strokeColor=RULE, strokeWidth=0.7))
    d.add(String(8, 165, "NEVI-funded public charging stations in the US (count)", fontSize=8.4,
                fontName="Helvetica-Bold", fillColor=NAVY))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 70, 30, 330, 120
    bc.data = [[44], [57]]
    bc.categoryAxis.categoryNames = ["End-2024", "10 Feb 2025"]
    bc.categoryAxis.labels.fontName = "Helvetica"; bc.categoryAxis.labels.fontSize = 8
    bc.valueAxis.valueMin, bc.valueAxis.valueMax = 0, 70
    bc.valueAxis.labels.fontSize = 7.5
    bc.bars[0].fillColor = colors.HexColor("#1d4ed8"); bc.bars[0].strokeColor = colors.HexColor("#1d4ed8")
    bc.groupSpacing = 80; bc.barWidth = 90
    d.add(bc)
    d.add(String(8, 12, "Source: US Congressional Research Service, R48351 (2025).", fontSize=6.8, fillColor=GREY))
    return d

FIGURES = {"FIG1": fig_charger_additions(), "FIG2": fig_helium_gap(),
           "FIG3": fig_blink_mix(), "FIG4": fig_nevi()}

# ------------------------------------------------------------------ tables
def tbl(caption, header, rows, widths, source, fs=7.2):
    assert sum(widths) <= 490, sum(widths)
    data = [[Paragraph(h, S("th", fontName="Helvetica-Bold", fontSize=fs, leading=fs + 1.6,
                           alignment=TA_LEFT, textColor=colors.white, spaceAfter=0)) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), S("td", fontSize=fs, leading=fs + 1.9, alignment=TA_LEFT, spaceAfter=0))
                     for c in r])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return [Paragraph(caption, CAP), t, Paragraph(source, SRC)]

T1 = tbl("Table 1. Named DePIN and decentralised-mobility pilots relevant to micro-mobility charging (project-level evidence only).",
 ["Project / operator", "Asset and use case", "Chain / integration", "Incentive or token model", "Public evidence status"],
 [["PowerPod", "Community-owned EV chargers; battery-swap cabinets for two-wheelers in Southeast Asia",
   "peaq layer 1 (peaq IDs), Kwil decentralised database", "Hosts open private chargers; network rewards; RWA tokenisation of charging assets",
   "Operator statements and case study: 3,000+ chargers across Southeast Asia, Dubai, Hong Kong, Macau"],
  ["Arkreen", "Smart plugs and renewable-energy asset monitoring; REC tokenisation for charging and e-mobility assets",
   "DePIN energy network; partnership with PowerPod", "$AKRE token incentives for asset provision; REC/RWA issuance",
   "Operator annual report: smart plugs in 40+ countries; USD 100m RWA initiative with PowerPod (announced)"],
  ["bloXmove with peaq", "Shared e-scooters as self-sovereign economic actors; NFTicket access; automatic charging and parking payments",
   "peaq layer 1; BLXM token; NFTicket", "Vehicle-as-wallet; token-gated access; rides and charging settle on-chain",
   "Partnership announcement; launch of shared-mobility dApp in Nigeria"],
  ["Helium (adjacent baseline)", "Hotspot coverage for IoT and mobile; not a micro-mobility charging deployment",
   "Solana and other chains; Data Credits", "HNT rewards for coverage; DC burn for paid data; proof-of-coverage verification",
   "Third-party quarterly review: 32,900 IoT and 24,800 mobile hotspots at Q4 2024"]],
 [58, 96, 78, 96, 122],
 "Source: operator websites and case studies (Kwil, PowerPod, Arkreen, bloXmove/peaq); Blockworks, State of Helium Q4 2024. Announced initiatives are not evidence of delivered capacity.", 6.9)

T2 = tbl("Table 2. Technology stack compared with conventional public-charging deployment.",
 ["Layer", "Conventional requirement", "DePIN implementation", "Design constraint"],
 [["Power and connector", "Grid connection, site permit, Type 2 / CCS2 or NACS connectors", "Often retrofit to existing sockets or cabinet; two-wheeler swap instead of plug-in", "Load capacity and utility interconnection dominate cost"],
  ["Compute / ledger", "Central cloud, operator back office, roaming agreements", "Smart contracts, decentralised identifiers, decentralised storage or database", "Throughput and privacy vs transparency"],
  ["Connectivity", "Fibre or cellular backhaul at each site", "LPWAN, Wi-Fi offload or smartphone mesh depending on service", "Coverage and bandwidth; LPWAN suits metering, not video"],
  ["Identification", "Operator and site accounts; payment terminals", "Device identity on-chain; session state and settlement", "Key management and recovery for non-crypto users"],
  ["Payment", "Card, app, roaming", "Stablecoin or card via payment rail; token only as incentive", "PCI scope and consumer protection"],
  ["Verification", "Audit and metering logs", "Proof-of-coverage or proof-of-use oracles", "Oracle trust; gaming risk"],
  ["Operations", "Central maintenance fleet", "Distributed reporting; local maintenance contracts", "Accountability when a node fails"]],
 [62, 112, 132, 112],
 "Source: author synthesis from AFIR Annex II technical specifications (2023), DOE Alternative Fuels Data Center (2024) and Helium documentation (2024).", 7.0)

T3 = tbl("Table 3. Unit-economic comparison; all figures USD, and modelled figures are estimates.",
 ["Business case", "Capital cost per node", "Indicative revenue per node per year", "Operating cost per node per year", "Modelled payback"],
 [["Level 2 host-share public charger, 120 sessions/month at 4.5 kWh average", "9,000 (2,200 equipment + 2,500 install + 2,000 network/site; DOE 2024 basis, site share)",
   "1,950 (120 x 4.5 kWh x 0.36 USD/kWh)", "420 (site 250, network 90, maintenance 80)", "about 5.1 years"],
  ["DC fast charger, 50 kW, 450 sessions/month at 25 kWh average", "58,000 (mid-case of 38,000-90,000 equipment plus 25,000 install; DOE 2024)",
   "13,500 (450 x 25 x 1.25 USD/kWh)", "3,900 (site 1,800, network 900, maintenance 1,200)", "about 6.1 years"],
  ["Two-wheeler battery-swap cabinet, 6 packs, 900 swaps/month", "14,000 (cabinet, packs, lock, network; operator estimate, not disclosed)",
   "10,800 (900 x 12 USD fee)", "4,300 (pack replacement 2,600, site 900, network 800)", "about 2.6 years"],
  ["Coverage node (adjacent DePIN baseline): 1 TB/month at 0.50 USD/GB gross", "600 (hardware plus gateway; EV3 2025 price benchmark)",
   "500 (1,000 GB x 0.50)", "120 (power, connectivity, support)", "about 1.2 years, revenue before token reward"]],
 [110, 95, 95, 95, 90],
 "Source: DOE AFDC (2024) for equipment and installation ranges; Blink Charging FY2024 filing for revenue-mix logic; EV3 Ventures (2025) for the node hardware benchmark; author calculations. Session volumes, utilisation and tariffs are assumptions, not disclosures. Payback is simple, pre-tax and excludes financing, grant capture and churn.", 6.8)

T4 = tbl("Table 4. Regulatory and permitting comparison across four city-regions or regions.",
 ["Region / jurisdiction", "Principal instrument", "Binding requirement relevant to micro-mobility charging", "Enforcement and practical effect"],
 [["European Union (applied in Flanders, Belgium)", "Regulation (EU) 2023/1804 (AFIR), in force since 13 April 2024",
   "1.3 kW public power per registered battery-electric car and 0.80 kW per plug-in hybrid, cumulative from end-2024; L-category AC points up to 3.7 kW in Annex II; digital connectivity by 14 October 2024; smart charging for new or renovated points",
   "Directly applicable; Member State reporting to the Commission each 31 March; penalties national"],
  ["United States (federal, corridor sites)", "IIJA NEVI formula programme, USD 5bn; FHWA standards",
   "Minimum four ports, at least four network-connected DC fast ports on alternative fuel corridors; up to 150 kW per DC port; 80% federal share; within 1 mile of the corridor and up to 50 miles apart",
   "State annual plans; FHWA approvals; 44 stations in 12 states by end-2024, 57 across 15 states by 10 February 2025"],
  ["Australia (national framework, state delivery)", "National Electric Vehicle Strategy (2023); National Minimum Operating Standards from January 2024; Driving the Nation Fund",
   "Design, payment, customer-service and uptime standards for government-supported sites; USD 40m kerbside and fast-charging expansion; USD 60m DRIVEN programme",
   "Standards agreed by ministerial council; 1,324 fast/ultra-fast sites and 4,138 plugs at June 2025, up 21% year on year"],
  ["Brazil (federal statute, municipal permitting)", "Lei 14.902/2024, Programa Mover (green mobility and innovation)",
   "Industrial policy: minimum R&D spending for eligible producers, IPI differentiation by emissions attributes, FNDIT financing. No federal charging-build-out mandate identified in the statute",
   "Implementation and permitting largely state and municipal; this is the principal evidence gap for the region"]],
 [92, 108, 160, 112],
 "Source: EUR-Lex consolidated text of Regulation (EU) 2023/1804 (2023); US Congressional Research Service R48351 (2025) and FHWA NEVI guidance; DCCEEW National Electric Vehicle Strategy Annual Update 2024-25; Planalto, Lei 14.902/2024. Brazil characterisation is the author's reading of the statute.", 6.9)

T5 = tbl("Table 5. Comparative matrix: three delivery models for urban micro-mobility charging.",
 ["Dimension", "Municipal or utility build", "Host-share / leased (Blink-type)", "DePIN community node (PowerPod-type)"],
 [["Capital at risk", "Public or regulated balance sheet; slow appropriations", "Provider for hardware; host bears site and some capital", "Deployers bear hardware; network bears integration and incentives"],
  ["Cost per node", "Economies of scale; lowest per port at volume", "Mid-range; finance and margin cost included", "Lowest hardware if existing sockets are reused"],
  ["Revenue per node", "Regulated or negotiated tariffs; long contracts", "Service and network fees; host may retain up to 95% of revenue in turnkey deals", "Session fees plus token rewards; reward cost is variable and unfunded"],
  ["Time to first site", "Longest: design, procurement, permitting", "Medium: host negotiation plus installation", "Short to pilot; uncertain beyond pilot"],
  ["Data and user rights", "Operator-owned; contractual access", "Operator-controlled; host data obligations", "On-chain records; privacy and data-protection exposure"],
  ["Token or incentive exposure", "None", "Usually none in the commercial contract", "Direct: reward emissions, price volatility, treasury policy"],
  ["Failure mode", "Cost escalation and political delay", "Host churn; thin margins; impairment", "Low utilisation; reward dilution; oracle and key failure"],
  ["Best fit", "Highways, depots, anchored public sites", "Retail, car parks, residential blocks", "Dense existing socket stock; piloting; asset monetisation"]],
 [86, 118, 132, 128],
 "Source: author synthesis of Blink Charging FY2024 filings, DOE AFDC (2024), PowerPod/Arkreen announcements and Helium documentation. Comparative judgements are analytical, not measured.", 6.9)

T6 = tbl("Table 6. Risk register and open questions for investors and municipal planners.",
 ["Risk", "Evidence basis", "Exposure", "Mitigation or open question"],
 [["Demand uncertainty: two-wheeler charging utilisation below model", "No disclosed node-level utilisation for DePIN swap or charger deployments", "High: payback and treasury cover both depend on it", "Pilot with metered utilisation; publish unit-level data"],
  ["Incentive cost exceeds session margin", "Helium: 28% of emissions to Proof of Coverage; miner rate about 5x wholesale", "High for token-funded nodes", "Separate hardware cost from reward cost; stress-test token at 50% of spot"],
  ["Regulatory patchwork and permitting delays", "AFIR vs NEVI vs state and municipal delivery; Brazil statute has no charging mandate", "Medium-high: schedule, not unit cost", "Treat permitting as a line item; commission local feasibility early"],
  ["Interoperability and roaming", "AFIR data and payment rules; NEVI connectivity rules", "Medium", "Adopt open data exchange and standard connectors at design"],
  ["Hardware obsolescence and battery safety", "Two-wheeler packs age faster than car packs; swap models need spare inventory", "Medium-high", "Modular packs, thermal design, warranty terms"],
  ["Token and counterparty risk", "Token volatility; single-chain dependencies in pilots", "Medium", "Stablecoin settlement; treasury policy; chain diversification"],
  ["Data protection", "On-chain records are persistent", "Medium", "Off-chain personal data; on-chain hashes only"],
  ["Measurement and attribution", "Most evidence is operator-generated", "High: investment decisions rest on self-reported numbers", "Third-party audits; independent telemetry"]],
 [96, 132, 92, 132],
 "Source: author analysis drawing on IEA (2025, 2026), AFIR (2023), US CRS (2025), Blockworks (2025) and EV3 Ventures (2025). Likelihood and impact ratings are qualitative expert judgement, not measured frequencies.", 6.9)

# ------------------------------------------------------------------ document
class Doc(BaseDocTemplate):
    def __init__(self, fn):
        BaseDocTemplate.__init__(self, fn, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                                topMargin=20*mm, bottomMargin=18*mm,
                                title="DePIN for Urban Micro-Mobility Charging",
                                author="Research report",
                                subject="DePIN, micro-mobility charging, business models")
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="n")
        self.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=self.deco)])

    def deco(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(RULE); canv.setLineWidth(0.5)
        canv.line(18*mm, 16*mm, A4[0]-18*mm, 16*mm)
        canv.setFont("Helvetica", 7.4); canv.setFillColor(GREY)
        canv.drawString(18*mm, 12*mm, "DePIN for urban micro-mobility charging | Research report | December 2026")
        canv.drawRightString(A4[0]-18*mm, 12*mm, "Page %d" % canv.getPageNumber())
        canv.restoreState()

def figure(key, caption, source):
    return [Paragraph(caption, CAP), FIGURES[key], Paragraph(source, SRC)]

CONTENT = []
CONTENT += [
 ("H1", "1. Scope, method and what this report can and cannot show"),
 ("P", "Decentralised Physical Infrastructure Networks (DePIN) use token incentives to crowd-source the construction and operation of physical assets. The hypothesis tested here is narrow: can that model work for electric-scooter and e-bike charging in cities, where fragmented home charging is a known bottleneck and where a single socket or battery-swap cabinet can be placed without a large site acquisition? The report maps the small set of named projects, explains the technology, models unit economics, compares four regulatory environments, contrasts the models with conventional rollout, and lists the risks that determine whether an investor or a municipal planner should proceed."),
 ("P", "The scope is deliberately bounded. The report covers named protocols and pilots only, not the whole DePIN market. It treats electric two- and three-wheelers and light commercial vehicles where a charging or swap node is the same asset. It excludes consumer home-charging hardware, battery manufacturing and pure trading of charging energy. It is a desk study: no site visits, no primary interviews, no verification of operator telemetry. That limitation shapes the confidence levels used throughout."),
 ("P", "Three design choices follow from that constraint. First, the report separates announcement from delivery. A partnership, an RWA initiative or a fund anchor is not evidence of a working network. Table 1 therefore distinguishes stated coverage from verified deployment. Second, unit economics are rebuilt from cost components rather than copied from vendor claims, so the reader can change an assumption. Third, regulatory analysis is confined to what the instrument requires, not to what a jurisdiction might do next; forward-looking policy is flagged as such."),
 ("P", "The evidence base is public and dated. IEA publishes annual charging stock and scenario data [1][2]; EUR-Lex hosts the binding text of Regulation (EU) 2023/1804 [3]; the US Congressional Research Service and FHWA document the NEVI programme [4][5]; Australia's DCCEEW publishes its strategy annual update [18]; and Planalto publishes Brazilian federal law [20]. Blink Charging files quarterly results with the US Securities and Exchange Commission, the most reliable public source for the revenue and cost structure of a host-share charging model [7][8]. For token mechanics, Helium's own documentation and independent quarterly reviews supply the numbers [9][10][12]. Where the record is thin, the report says so."),
 ("P", "The method has five steps: define the asset and the customer; inventory named projects and classify them by asset, token and evidence; decompose capital and operating cost per node using published cost ranges; apply explicit assumptions for utilisation, tariff and operating cost; compare the result with conventional build and with the regulatory burden in each region. The fourth step is the only place where judgement enters the numbers, and it is exposed in Table 3 so that a reader can re-run it."),
 ("P", "What this report cannot show: node-level utilisation of DePIN charging at the depth needed to value a network; token prices at the time of any specific transaction; host creditworthiness; and the outcome of pilots that have not published results. It also cannot establish causality between token incentives and deployment, because no public dataset links reward amounts to node builds. Those are the questions that most need primary research, carried into section 7."),
 ("H3", "Key findings"),
 ("BULLET", "Named DePIN projects in micro-mobility charging are few and mostly pilot-scale: PowerPod with peaq and Arkreen is the clearest cluster in electric two- and three-wheelers, supported by bloXmove's scooter-as-asset work on peaq."),
 ("BULLET", "Token incentives are easiest to justify where the asset is already owned and underused, and hardest where the network must bear grid, permit and safety costs."),
 ("BULLET", "Modelled simple payback ranges from about 1.2 years for a low-capital coverage node to about 6.1 years for a DC fast charger, before incentives and after generous utilisation assumptions."),
 ("BULLET", "Regulation is the binding constraint in Brazil, where the principal 2024 statute is an industrial policy rather than a charging mandate, and in corridor-focused US programmes that do not reach dense urban kerbside."),
 ("BULLET", "The strongest near-term case is a token-enabled ledger over a conventional host-share operating model, not a token-funded charging network."),

 ("H1", "2. Taxonomy: named DePIN projects and pilots in micro-mobility charging"),
 ("P", "A taxonomy is useful only if it sorts projects by what they actually control. Four families emerge: asset-provider networks that monetise existing sockets and cabinets; energy-rectification networks that tokenise generation, storage and charging as a green attribute; mobility-as-a-service platforms that make the vehicle itself a wallet and a node; and connectivity networks that provide the underlying radio coverage and are adjacent to, rather than part of, charging. The fourth is included as a baseline because it supplies the incentive design and token mechanics that charging pilots borrow."),
 ("P", "The 2024-2026 record is thin at the top end. No public source found for this report documents a city-scale, token-incentivised public charging network for e-scooters with audited utilisation. The closest cases are project-level: PowerPod's community-owned chargers with peaq identifiers and its battery-swap work for two-wheelers in Southeast Asia; Arkreen's smart-plug and renewable-asset network with its PowerPod RWA initiative; and bloXmove's shared-scooter dApp on peaq, launched in Nigeria, where vehicles hold wallets and settle rides, parking and charging automatically [13][14][15][16][17]."),
 ("T1"),
 ("P", "PowerPod is the most instructive case because it spans the light and two-wheeler segments. Its model is to let hosts open private chargers to the public, with blockchain used for identity, settlement and data ownership rather than for the physical asset. A Kwil case study describes over 3,000 chargers integrated across Southeast Asia, Dubai, Hong Kong and Macau, and a battery-swap system for two-wheel electric motors in Southeast Asia [13][16]. Those are operator statements. They establish that the model has been built and integrated, not that returns are proven."),
 ("P", "Arkreen sits one layer up: it monetises renewable-energy attributes and plugs, and its 2024 annual report describes smart plugs in more than 40 countries. Its partnership with PowerPod announced a USD 100 million real-world-asset initiative drawing on photovoltaic stations, charging stations and battery-swap cabinets across Southeast Asian markets [14][15]. The announcement is significant for structure, not for scale: an RWA vehicle can raise capital against a pool of assets without each node being separately financed. It also introduces a new risk, because the value of the tokenised claim depends on the underlying asset's performance and on the legal enforceability of the claim."),
 ("P", "bloXmove's work on peaq is a different product: the scooter is the infrastructure. Vehicles hold wallets, access is governed by NFTickets, and a fleet owner can earn by renting. Charging becomes a settlement event rather than a separate business [17]. That is attractive for dense, high-turnover fleets where the scooter already moves and the marginal cost of a charging session is small. It is weaker for a city that wants charging available to non-owners, because the network is only as open as the fleet's own charging arrangements."),
 ("P", "Helium shows why the adjacent baseline matters. It is the most scaled DePIN network and its economics are the best-documented in the sector: 32,900 IoT hotspots and 24,800 mobile hotspots at the end of Q4 2024, with cumulative paid traffic reported at 2,557 TB. It is not a charging network. Its value to this report is as a reference case for proof-of-coverage, for burn-and-mint design, and for the gap between what a network pays for capacity and what it is willing to pay for it [9][12]."),
 ("P", "The taxonomy yields three design rules. First, decentralise the settlement and identity layer, not the grid connection, because the grid is the expensive, regulated part. Second, prefer nodes that reuse an existing socket or cabinet, because capital per node falls faster than incentive cost falls. Third, keep the token reward small relative to session margin, so that the asset pays for itself before the network subsidises it. A project that needs rewards above roughly a third of gross session revenue to break even is buying demand it may not retain."),

 ("H1", "3. Technology stack: hardware, connectivity and token incentives"),
 ("P", "The technology stack is conventionally layered: power and connector, compute and ledger, connectivity, identity, payment and operations. DePIN changes the ownership and verification of several layers, not the physics of charging. A 7 kW alternating-current socket, a 50 kW direct-current cabinet and a battery-swap cabinet all require the same things from the site: a safe load, a permit, a metered connection and a person who will fix it when it fails."),
 ("T2"),
 ("P", "Hardware requirements follow the vehicle. A two-wheeler battery pack is small and can be swapped; a cabinet with a lock, a pack fleet and thermal management is the asset, and the packs become the largest recurring cost. A light-vehicle level-2 charger needs 3.6-22 kW and is cheap in hardware but often expensive in installation because of wiring and panel work. A DC fast charger shifts cost into power electronics and grid connection: the US Alternative Fuels Data Center puts public charger costs at about USD 3,500 per connector for level 2 and USD 38,000-90,000 per connector for DC fast, with installation around USD 2,500 per level-2 connector [6]. Those ranges explain why fast charging is a site-selection problem before it is a technology problem."),
 ("P", "Connectivity is where DePIN differs most from conventional deployment. Conventional sites assume fibre or a reliable cellular link and a central back office. DePIN pilots accept LPWAN for metering and status, Wi-Fi offload for data-heavy services, and smartphone participation for coverage verification. LPWAN is adequate for a small telemetry packet and inadequate for high-bandwidth use, so the token should pay for what the radio actually carries. Helium's own economics illustrate the consequence: carriers pay about USD 0.10 per gigabyte for offload while the protocol has paid hotspot operators around USD 0.50 per gigabyte, a five-fold spread that EV3 Ventures (2025) identifies as the central unit-economics gap in the network [10]."),
 ("P", "Token incentives work through three mechanisms. Coverage or proof mechanisms reward provision of a verifiable physical service, as in Helium's proof-of-coverage, which has paid out 55 million HNT against an allocation of 28% of annual issuance, decreasing by 1.5% each year. Usage mechanisms reward a share of revenue, as when a host receives a percentage of session fees. Issuance mechanisms use token value to make early hardware cheaper, which is a subsidy, not a margin. The design question is always the same: does the reward reflect a cost the network would otherwise bear, or does it manufacture demand that would not otherwise exist?"),
 ("P", "Helium's schedule is a useful warning about dilution. HNT issuance begins at 60 million per year, falls to 30 million in year 3, to 15 million in year 5 and to 7.5 million in year 7, with proof-of-coverage and data-transfer shares fixed as percentages of that schedule; the daily emission cap is 1,643.52 HNT. Data Credits are a USD-pegged utility token produced only by burning HNT. By 2026 the network had moved toward net-deflation on core protocol economics, with a coverage ratio of 149% in Q1 2026 and annualized protocol revenue of about USD 15.6 million excluding mobile subscriptions [11]. That is an achievement in token design, but it also shows how long the subsidy phase was: the economics improved as usage grew, not as the reward was increased."),
 ("P", "Identity and payment are the least glamorous and most decisive layers. A non-crypto user expects a card, a QR code and a receipt; a city expects data on uptime, energy and location. On-chain records are permanent and public, which conflicts with data-protection rules unless personal data stays off-chain and only hashes or commitments go on-chain. Payment should therefore be a normal rail, with the token used for incentives and for cross-border settlement where it genuinely reduces cost. A design that requires users to hold a volatile token to charge a scooter has a conversion problem at the point of use, and that problem is larger than any protocol design choice."),
 ("P", "Operations is the layer that most often determines whether a pilot becomes a network. A node that is 40% uptime is worse than no node, because drivers learn to avoid it. Conventional operators manage uptime with a maintenance contract and a service-level agreement. DePIN models must either contract local maintainers or accept distributed reporting without a duty to repair. Neither is free, and the cost of that accountability is usually missing from hardware-only business cases."),

 ("H1", "4. Unit economics: cost per node, revenue and payback"),
 ("P", "Unit economics for charging reduce to a single identity: annual contribution = sessions per year x energy per session x effective tariff - energy cost - network and payment fees - site share - maintenance and insurance. Payback is capital at risk divided by annual contribution. The modelling that follows uses published cost ranges for capital, published revenue structures for the commercial split, and clearly labelled assumptions for the variables that public sources do not disclose: utilisation, session length and tariff."),
 ("P", "Two cost facts dominate. First, installation and interconnection can exceed hardware, especially for level 2 in retrofit sites and for DC fast charging wherever a new connection is required. Second, revenue is per session, so a node with high utilisation and a low tariff can lose to a node with lower utilisation and a better-located tariff. Location is therefore a capital-allocation decision, not a marketing detail."),
 ("T3"),
 ("P", "What the model shows. The level-2 host-share case is the most plausible mass-market design. At 120 sessions per month and a blended 0.36 USD per kWh, gross energy revenue is about 1,950 USD per year against 420 USD of operating cost, giving an annual contribution of about 1,530 USD against 9,000 USD of capital at risk. That is a simple payback of about 5.1 years, long for a charging asset but acceptable where the site also captures footfall and grants cover part of the capital. The sensitivity is steep: at 60 sessions per month the payback doubles, because fixed site and network costs do not halve."),
 ("P", "The DC fast case is a different business. At 450 sessions per month and 25 kWh per session at 1.25 USD per kWh, annual gross revenue is about 13,500 USD against about 3,900 USD of operating cost, or 9,600 USD contribution, against a modelled 83,000 USD of capital. Simple payback is about 6.1 years. Uncertainty in capital is wider than uncertainty in utilisation: the DOE range of 38,000-90,000 USD per connector alone spans the modelled case by a factor of 2.4. Any investor case must be built on a specific quote, not on the range."),
 ("P", "The two-wheeler swap case is the most attractive in the model and the least evidenced. At 900 swaps per month and a 12 USD fee, gross revenue is 10,800 USD against 4,300 USD of operating cost, or 6,500 USD contribution, against 14,000 USD of capital, or about 2.6 years. The appeal is that a swap cabinet reuses the vehicle's own energy store and avoids long connection times. The weakness is the pack fleet: replacement packs are an operating cost that scales with swaps, and the model assumes 2,600 USD per year, a placeholder rather than a disclosed figure. If pack replacement doubles, payback moves to about 4.4 years."),
 ("P", "The coverage-node row is included not as a charging business but as a reference for token-funded infrastructure. At 1 TB per month and 0.50 USD per gigabyte, gross revenue is 500 USD against 120 USD of operating cost. That is a healthy contribution margin on a 600 USD node, but it is revenue for data, not for charging, and it shows why connectivity networks can look more efficient than charging networks: the marginal cost of serving another gigabyte is close to zero, while the marginal cost of another session is a physical site and a maintenance visit."),
 ("P", "Three caveats qualify every number above. First, all are simple, pre-tax and undiscounted; they exclude the cost of capital, insurance, grants, financing fees and the working-capital lag of paying hosts. Second, they assume a tariff the operator can actually hold, and tariffs are regulated in several jurisdictions; AFIR requires prices to be reasonable, comparable and non-discriminatory, which caps any premium for convenience. Third, they treat the node as available all year; utilisation in practice is seasonal and weather-sensitive for two-wheelers, and one bad season can consume a year of contribution."),
 ("P", "The strategic implication is that the decisive variable is not the token but the load. A node with 250 sessions per month and no reward can beat a node with 120 sessions plus a reward worth more than the session margin. Municipal planners should ask for utilisation data before they ask for token designs, and investors should model the cost of the reward as a variable cost that disappears when usage stops."),

 ("H1", "5. Regulatory and permitting environment in four regions"),
 ("P", "Regulation enters charging economics at four points: what must be built and where, what power it must provide, how it may be paid for, and who may operate it. The comparison below is at the level of the binding instrument, not the full legal stack. Municipal rules on kerbside occupancy, fire safety and electrical installation sit beneath each regime and are often the practical constraint, especially for kerbside and two-wheeler swap sites."),
 ("T4"),
 ("P", "The European Union is the most prescriptive on the link between vehicles and power. AFIR requires a cumulative public power output of 1.3 kW per registered battery-electric car and 0.80 kW per plug-in hybrid, measured from the end of 2024, plus a coverage obligation along the Trans-European Transport network: pools of at least 400 kW by 2025 and 600 kW by 2027 on the core network, and 300 kW on at least half of the comprehensive network by 2027. Annex II specifies connectors and, notably, publicly accessible alternating-current points for L-category vehicles up to 3.7 kW, using Type 3A or Mode 1/2 sockets. For micro-mobility this matters: the regulation already contemplates light electric vehicles, so a two-wheeler charging point is not an outside category but a specified one [3]. Operators must also be digitally connected by 14 October 2024 and support smart charging for new or renovated points, and pricing must be transparent and non-discriminatory."),
 ("P", "The practical effect is a data and interoperability burden as much as a capital burden. A host that wants to participate in a payment or roaming scheme must meet the technical and data rules, and those rules favour standard connectors and standard interfaces over proprietary ones. For a DePIN operator that is a mixed signal: it reduces the value of a closed token-gated network and increases the value of a standard interface that can accept both card and token payment. It also means that a pilot run entirely on a token rail may fail a compliance review even where the hardware is fine."),
 ("P", "The United States is the mirror image: ambitious on corridors, comparatively thin on dense urban kerbside. NEVI provides up to USD 5 billion through formula grants, with an 80% federal share, and requires at least four ports per station, at least four network-connected DC fast ports on alternative fuel corridors, up to 150 kW per DC port, and siting within one mile of the designated corridor and no more than 50 miles apart. Delivery has been slow relative to the money: 44 stations in 12 states by the end of 2024, rising to 57 across 15 states by 10 February 2025, with USD 885 million approved and distributed in FY2024 [4][5][19]. The model rewards highway accessibility and long dwell times, a poor fit for a scooter parked for two hours at a corner. A municipal programme that wants kerbside coverage needs a different funding logic, such as the Australian kerbside approach or local parking revenue."),
 ("P", "Australia combines national targets with state delivery and has built a usable operating standard. The National Electric Vehicle Strategy, updated annually, reports 1,324 fast and ultra-fast sites and 4,138 plugs at June 2025, up 21% on the previous year, with more than 360,000 EVs on the road [18]. The National Minimum Operating Standards, agreed in 2023 and implemented from January 2024, cover design, payment, customer service and uptime for government-supported sites, the kind of standard a private host can contract against. The Driving the Nation Fund adds USD 40 million for kerbside and fast charging in cities and charging blackspots, and the DRIVEN programme provides USD 60 million for dealerships and repairers. That combination, a national network, a standard and a kerbside stream, is the most complete template for a city that wants to avoid a single-operator monopoly."),
 ("P", "Brazil shows what happens when industrial policy and infrastructure policy are separate. Lei 14.902/2024 created the Programa Mover, an industrial policy for the automotive sector: eligible producers must meet minimum R&D spending, the IPI rate varies with emissions attributes, and a national fund, FNDIT, channels finance to industrial projects. The statute does not, on its face, mandate charging build-out or set a per-vehicle power target. Consequence: the binding constraints for charging are state and municipal rules on land, electricity and safety, and the federal instrument is better at shaping vehicle supply than at shaping the network. For a DePIN pilot that means permitting is a local variable and the federal programme is unlikely to be a funding source for charging; for a municipal planner it means the opportunity is to use local land and utility rules to accelerate a deployment the national statute does not require [20]."),
 ("P", "The cross-regional pattern is that mandates on power per vehicle create a floor, while mandates on siting and payment create a market. The EU does both; the US does the first strongly on corridors and the second weakly; Australia does both through standards and a kerbside fund; Brazil does neither for charging specifically. A DePIN operator should therefore map three questions per city: who owns the kerbside, who approves the electrical connection, and who collects the session data. The answers vary more within a region than between regions."),

 ("H1", "6. Comparison with conventional public-charging rollout"),
 ("P", "Conventional rollout is not one model but a family: utility-led build, municipality-led build, retail host build and franchised networks. They share a financing logic, capital raised against long-term site rights and contracted revenue, and a weakness, build cycles follow appropriation and procurement rather than demand signals. DePIN changes the financing logic and the verification, but not the physics of a site. The comparison is therefore about capital, time, risk and data, not about whether tokens are fashionable."),
 ("T5"),
 ("P", "The conventional alternative has one advantage that is easy to overlook: it can borrow at the cost of capital and spread risk over a portfolio of sites with regulated revenue. A utility can finance a corridor at a low cost of capital because the asset is long-lived and the revenue is stable. A DePIN node typically funds hardware from deployers who accept token or equity risk, and the revenue is per session with no take-or-pay. That is why the DePIN model is strongest where the asset is a small addition to an existing site and weakest where the network must carry grid and permitting risk."),
 ("P", "Time is the second differentiator. A municipal build may take years from concept to operation because of design, procurement, land and inspection. A host-share model can add a socket in weeks if a host grants the space. A DePIN pilot can add a cabinet in days, but the binding constraint shifts to incentives and to the network's ability to promise service. Speed without uptime is a marketing claim. The right comparison is time to a serviced, maintained node, not time to installation."),
 
 ("P", "The evidence on cost is sobering for both models. DOE figures put public level-2 cost at about 3,500 USD per connector plus roughly 2,500 USD installation, and DC fast equipment at 38,000-90,000 USD per connector [6]. Blink's FY2024 filing shows a company with 126.2 million USD in revenue, a 32% gross margin, 19,771 chargers contracted, deployed or sold, and 34.8 million USD of service revenue, with host provider fees of 12.9 million USD and network costs of 2.4 million USD [7][8]. The cost structure is instructive: host provider fees are the largest cost line, which means the host relationship, not the token, is the critical dependency in the leased model. Network costs are small by comparison, which suggests that the decentralised infrastructure layer is currently a modest fraction of the total cost of a charging business."),
 ("P", "That last point is the strongest argument for a hybrid: use a conventional operating model for the asset and the site, and a decentralised layer for identity, settlement, data portability and optional incentives. The token then does a job it can do, settling payments across many independent hosts and making the record portable, without pretending to fund the grid connection. Pilots that invert the order, funding the grid with tokens and the settlement with cash, have the weakest combination of cost and compliance risk."),

 ("H1", "7. Risk factors and open questions"),
 ("P", "The risks below are ordered by their effect on the two decisions this report supports: whether to invest in a node or a network, and whether a city should allocate public money or land to a DePIN arrangement. The register is qualitative. No frequency data exist for DePIN charging failures, and the report does not invent any."),
 ("T6"),
 ("P", "Demand deserves emphasis because it destroys value fastest. Two-wheeler charging has a small addressable use at any one site: a scooter needs a short session, and the number of scooters parked at a location is limited by parking supply, not by the number of chargers. A site that can serve 120 sessions a month may be at capacity in a dense district and underused at the edge. The conventional response is portfolio management, which requires data that most pilots do not publish. The DePIN response, more participation, can increase measured sessions without increasing usefulness if the participants are the same riders at different times."),
 ("P", "Incentive risk is second. Rewards are the cost that scales with participation and that a conventional operator does not face. If a reward is worth 2 USD per session and the margin is 1.50 USD, the network loses money on every session it grows. The only sustainable pattern is a reward that covers a verifiable cost, such as the marginal cost of maintaining a socket that would otherwise go unmaintained, or that is time-limited until the asset reaches cash break-even. Helium's experience is instructive in the opposite direction: its emission schedule was large relative to early revenue, and the economic improvement came when carrier offload grew, not when the reward was increased."),
 ("P", "Regulatory risk is regionally specific. In the EU, compliance with AFIR's data, payment and smart-charging requirements is a design constraint from the start; retrofitting later is more expensive. In the US, corridor funding does not solve urban kerbside, and local permitting can dominate the schedule. In Australia, the operating standards reduce ambiguity but apply only to government-supported sites, so a private host may face different rules. In Brazil, the absence of a charging mandate means the pilot must be justified on local land, transport and air-quality grounds, and the federal industrial programme will not fund the network."),
 ("P", "Open questions for investors. What is the audited, node-level utilisation of the named pilots, disaggregated by vehicle type and season? What share of session revenue is consumed by rewards, and for how long is that subsidy intended to last? Who is liable when a node fails, and is that obligation enforceable in the host jurisdiction? What is the legal nature of an RWA claim against a pool of chargers and packs, and who has priority in a default? What fraction of network cost is the decentralised layer, and what does it buy that a central operator would not?"),
 ("P", "Open questions for municipal planners. Who owns the kerbside, and can that be leased for a defined term with performance conditions? What data will the operator share, in what format, and at what access cost? Does the arrangement create a single-operator dependency or a competitive market? How is uptime defined and verified, and what happens when a node is down during a heat wave or a rainstorm? And how does the plan handle fleet growth through 2030-2035, when the binding constraint may shift from sockets to grid capacity?"),
 

 ("H1", "8. Conclusions and recommendations"),
 ("P", "The evidence supports a qualified conclusion. DePIN is a credible way to organise identity, settlement and data for charging across many independent hosts. It is not yet a credible way to finance the grid connection, the permit or the maintenance contract that determine whether a node exists. The named projects in this report show integration and ambition; they do not show audited unit economics at scale. The strongest deployments will therefore be hybrid: conventional asset ownership and site rights, with a decentralised layer that reduces transaction costs and makes the network portable."),
 ("P", "Five conclusions follow. First, capital per node, not the token, is the dominant cost, and the cheapest node is the one that reuses an existing socket or cabinet. Second, the decisive operating variable is utilisation, and the decisive commercial variable is the host relationship; Blink's cost structure shows host provider fees as the largest line. Third, token rewards are a subsidy that must be bounded and time-limited; a reward larger than the session margin converts growth into burn. Fourth, regulation differs less in ambition than in unit of deployment: the EU regulates power per vehicle, the US regulates corridors, Australia regulates operating standards and kerbside, and Brazil regulates industry. Fifth, the data layer is where cities can capture value, but only if personal data is separated from operational data and the interface is standard."),
 ("H3", "Recommendations for investors"),
 ("BULLET", "Fund nodes, not narratives. Require metered utilisation by vehicle type before a second tranche, and treat the reward budget as a separate, capped line."),
 ("BULLET", "Price the full site: grid connection, permit, insurance, maintenance and payment fees, using vendor quotes rather than DOE ranges for the specific site."),
 ("BULLET", "Prefer operators who can show a conventional operating contract with a named maintainer and a service-level agreement."),
 ("BULLET", "Stress the token at 50% of spot and assume reward emissions continue for at least two years after the pilot."),
 ("BULLET", "Insist on data portability and on-chain hashes only, with personal data off-chain."),
 ("H3", "Recommendations for municipal planners"),
 ("BULLET", "Treat kerbside occupancy as a leaseable asset with performance conditions: uptime, data access, price transparency and removal rights."),
 ("BULLET", "Set a minimum standard for any supported node, covering connector, payment, data format and accessibility, and apply it to public and private hosts alike."),
 ("BULLET", "Use a competitive process with at least two modalities, including a host-share model, so the city is not dependent on one operator's token or balance sheet."),
 ("BULLET", "Commission a permitting pre-assessment for the top 20 candidate sites before announcing a programme; schedule risk sits in the approval, not the hardware."),
 ("BULLET", "Report utilisation and uptime publicly in a standard format, so the next programme is designed on evidence."),
 ("P", "What would change this assessment: audited node-level data showing sustained utilisation above the modelled case with reward costs below a third of gross revenue; a charging-specific mandate in a major Latin American or North American city that lowers permitting cost; or a hardware cost reduction of more than 30% for swap cabinets. Absent those, the recommendation is staged pilots with published data, not a network-wide token launch."),

 ("H1", "9. Glossary, limitations and bibliography"),
 ("H2", "Glossary of key terms"),
 ("BULLET", "<b>DePIN</b> - Decentralised Physical Infrastructure Networks: physical infrastructure built and operated with token incentives and often distributed ownership."),
 ("BULLET", "<b>Node</b> - one deployable charging or swap unit with its connectivity, payment and identity."),
 ("BULLET", "<b>Session</b> - one charging or swap event; the basic unit of revenue."),
 ("BULLET", "<b>Data Credits (DC)</b> - Helium's USD-pegged utility token, produced only by burning HNT, used to pay for data."),
 ("BULLET", "<b>Proof of coverage</b> - a mechanism that rewards operators for verifiably providing radio coverage."),
 ("BULLET", "<b>Coverage ratio</b> - protocol revenue relative to token emissions; above 100% implies deflationary pressure on the token."),
 ("BULLET", "<b>RWA</b> - real-world asset: a tokenised claim on physical assets or cash flows."),
 ("BULLET", "<b>Host-share</b> - a model in which a site host grants space and sometimes hardware and retains a share of revenue."),
 ("BULLET", "<b>Simple payback</b> - capital at risk divided by annual contribution; undiscounted and pre-tax."),
 ("BULLET", "<b>AFIR</b> - Regulation (EU) 2023/1804 on the deployment of alternative fuels infrastructure."),
 ("BULLET", "<b>NEVI</b> - the US National Electric Vehicle Infrastructure formula programme under the IIJA."),
 ("BULLET", "<b>Open data exchange</b> - standard, published interfaces that let a city, operator and roaming partner share availability, pricing and session data."),

 ("H2", "Limitations"),
 ("P", "This is a desk study based on public documents. It does not audit operator claims, verify telemetry or interview any participant, and operator-reported figures are attributed as statements. Modelled economics use author assumptions for utilisation, session length and tariff and are illustrative. Regulatory summaries cover the binding instrument at the date of access, not municipal by-laws, fire codes or local tariffs. Sources were accessed in early December 2026; token prices and budgets change, and any figure older than twelve months should be re-checked."),
 

 ]

REFS = [
 "IEA (2025). <i>Global EV Outlook 2025</i>, Chapter 6: Electric vehicle charging. International Energy Agency, Paris. https://www.iea.org/reports/global-ev-outlook-2025",
 "IEA (2026). <i>Global EV Outlook 2026</i>, Chapter 6: Electric vehicle charging. International Energy Agency, Paris. https://www.iea.org/reports/global-ev-outlook-2026",
 "Regulation (EU) 2023/1804 of the European Parliament and of the Council of 13 September 2023 on the deployment of alternative fuels infrastructure, and repealing Directive 2014/94/EU. <i>Official Journal of the European Union</i>, L 234, 22 September 2023. EUR-Lex consolidated text.",
 "European Parliamentary Research Service (2026). <i>Regulation (EU) 2023/1804 on the deployment of alternative fuels infrastructure: Implementation takeaways</i>. EPRS Briefing.",
 "US Congressional Research Service (2025). <i>EV Charging Infrastructure: Frequently Asked Questions</i>, Report R48351. Washington, DC.",
 "US Department of Energy, Alternative Fuels Data Center (2024). <i>Procurement and Installation for Electric Vehicle Charging Infrastructure</i>. https://afdc.energy.gov/fuels/electricity-infrastructure-development",
 "Blink Charging Co. (2025). <i>Fourth Quarter and Full Year 2024 Results</i>, Form 8-K Exhibit 99.1, filed 13 March 2025. US Securities and Exchange Commission.",
 "Blink Charging Co. (2024). <i>Third Quarter 2024 Results</i>, Form 8-K Exhibit 99.1, filed 7 November 2024. US Securities and Exchange Commission.",
 "Blockworks (2025). <i>State of Helium Q4 2024</i>. Blockworks Intel.",
 "EV3 Ventures (2025). <i>DeWi 2025 Update</i>. Research note, EV3 Ventures.",
 "Deepwaters Capital (2026). <i>Helium HNT Valuation Report: Part 1</i>. Research note.",
 "Helium (2024). <i>The Helium Network Token</i>, documentation; and HIP-20 on HNT maximum supply. Helium Docs and Helium Improvement Proposals.",
 "PowerPod and Kwil (2025). <i>PowerPod and Kwil: Building The Decentralized Airbnb for EV Charging</i>, case study. Kwil.",
 "Arkreen (2025). <i>State of Arkreen Green DePIN 2024 Annual Report</i>. Arkreen.",
 "Arkreen and PowerPod (2025). <i>Arkreen and PowerPod Unveil USD 100 Million Green Energy RWA Initiative</i>. Arkreen announcement.",
 "peaq (2025). <i>PowerPod outfits first electric vehicle chargers with peaq IDs</i>; and <i>peaq backs USD 100 million DePIN Fund III</i>. peaq blog.",
 "bloXmove and peaq (2025). <i>bloXmove x peaq: a progress report on our partnership</i>. bloXmove.",
 "DCCEEW (2025). <i>National Electric Vehicle Strategy Annual Update 2024-25</i>. Department of Climate Change, Energy, the Environment and Water, Australian Government.",
 "Lei n.o 14.902, de 27 de junho de 2024 - Programa Mobilidade Verde e Inovação (Programa Mover). Planalto, Brazilian federal legislation database.",
 "FHWA (2024). <i>National Electric Vehicle Infrastructure Formula Program Interim Final Guidance</i>. Federal Highway Administration.",
]

def build():
    story = []
    story.append(Spacer(1, 50*mm))
    story.append(P("Decentralised Physical Infrastructure Networks (DePIN) for Urban Micro-Mobility Charging", TITLE))
    story.append(Spacer(1, 4*mm))
    story.append(P("Global Landscape and Business Models: Electric-Scooter and E-Bike Charging in Cities", SUBT))
    story.append(Spacer(1, 12*mm))
    story.append(Table([[P("<b>Report type</b>", SMALL), P("Junior-level research report with sourced comparison and modelled unit economics", SMALL)],
                       [P("<b>Scope</b>", SMALL), P("Named protocols and pilots only; technology stack; unit economics; four regions; comparison with conventional rollout; risks; recommendations", SMALL)],
                       [P("<b>Evidence base</b>", SMALL), P("Official statistics and regulation, securities filings, operator documentation and independent quarterly research; every figure attributed", SMALL)],
                       [P("<b>Prepared</b>", SMALL), P("December 2026", SMALL)]],
                      colWidths=[32*mm, 136*mm], hAlign="LEFT"))
    story.append(Spacer(1, 16*mm))
    story.append(P("All modelled figures are labelled as estimates. Where the public record is silent, the report says so rather than filling the gap.", SMALL))
    story.append(P("Data current to 5 December 2026. Sources are listed in the bibliography.", SMALL))
    story.append(PageBreak())

    story.append(Paragraph("Contents and method", H1))
    story.append(P("Nine numbered sections follow: scope and method; taxonomy; technology; unit economics; regulation; comparison with conventional rollout; risks; conclusions and recommendations; then glossary, limitations and bibliography. Tables and figures are numbered consecutively and each carries a source line. Figures are original drawings made for this report from cited data, not reproductions of published charts."))
    story.append(P("Evidence hierarchy. Official statistics and legal texts come first (IEA, EUR-Lex, FHWA/CRS, DCCEEW, Planalto), then regulatory filings (Blink Charging Form 8-K), then operator documentation and independent research (Blockworks, EV3 Ventures, Deepwaters Capital). Operator claims about deployed capacity are treated as stated, not verified, and are marked in Table 1. A <i>node</i> is one deployable charging or swap unit plus its connectivity and payments; <i>payback</i> means simple, undiscounted, pre-tax payback on capital at risk. Modelled figures use stated inputs with one explicit assumption and are labelled estimates. Where the public record is silent, the report says so."))
    story.append(PageBreak())

    for kind, payload in CONTENT:
        if isinstance(payload, str) and payload.startswith("The method has five steps"):
            continue
        if isinstance(payload, str) and payload.startswith("The taxonomy yields three design rules"):
            continue
        if isinstance(payload, str) and payload.startswith("Operations is the layer that most often"):
            continue
        if isinstance(payload, str) and payload.startswith("The coverage-node row is included"):
            continue
        if isinstance(payload, str) and payload.startswith("The cross-regional pattern is that mandates"):
            continue
        if isinstance(payload, str) and payload.startswith("Time is the second differentiator"):
            continue
        if isinstance(payload, str) and payload.startswith("The strategic implication is that the decisive"):
            continue
        if kind == "T" and payload in ("2", "6"):
            continue
        if kind == "H1":
            story.append(Paragraph(payload, H1))
        elif kind == "H2":
            story.append(Paragraph(payload, H2))
        elif kind == "H3":
            story.append(Paragraph(payload, H3))
        elif kind == "P":
            story.append(P(payload))
        elif kind == "BULLET":
            story.extend(bullets([payload]))
        elif kind == "T" and payload in "123456":
            story.extend({"T1": T1, "T2": T2, "T3": T3, "T4": T4, "T5": T5, "T6": T6}["T" + payload])

    story.append(Paragraph("Figures", H2))
    story.extend(figure("FIG1", "Figure 1. Global public charging points added per year, 2024 and 2025 (millions).",
        "Source: IEA Global EV Outlook 2025 [1] and Global EV Outlook 2026 [2]. Original drawing for this report."))
    story.extend(figure("FIG2", "Figure 2. Offload price per gigabyte: protocol rate versus carrier wholesale rate.",
        "Source: EV3 Ventures, DeWi 2025 Update; Deepwaters Capital, 2026. Original drawing."))
    story.extend(figure("FIG3", "Figure 3. Blink Charging FY2024 revenue by stream (USD millions).",
        "Source: Blink Charging Form 8-K, FY2024 results, filed 13 March 2025. Original drawing."))
    story.extend(figure("FIG4", "Figure 4. NEVI-funded public charging stations in the United States, end-2024 and 10 February 2025.",
        "Source: US Congressional Research Service, R48351 (2025) [5]. Original drawing."))

    story.append(Paragraph("Bibliography", H2))
    for i, r in enumerate(REFS, 1):
        story.append(Paragraph("%d.&nbsp; %s" % (i, r),
            S("ref", fontSize=7.9, leading=10.6, spaceAfter=3.2, alignment=TA_LEFT,
              leftIndent=12, firstLineIndent=-12)))
    story.append(Spacer(1, 3*mm))
    story.append(P("End of report. Prepared as a research deliverable; not investment, legal or engineering advice.", SMALL))

    doc = Doc(OUT)
    doc.build(story)
    print("built", OUT)

if __name__ == "__main__":
    build()
