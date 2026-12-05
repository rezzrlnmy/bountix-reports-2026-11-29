#!/usr/bin/env python3
"""Build the Bountix research deliverable PDF for bounty cmx1oaxnd00nikc2ppocf7jmv
(Digital Twin Integration in Mid-Scale Manufacturing Facilities — Market Trends
and ROI Benchmarks, 2024-2027). Uses /usr/bin/python3 with reportlab 5.1.0 + pypdf.
"""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bountix_cmx1oaxnd00nikc2ppocf7jmv.pdf")
CSV_MATRIX = os.path.join(HERE, "bountix_cmx1oaxnd00nikc2ppocf7jmv_matrix.csv")
CSV_SPEND = os.path.join(HERE, "bountix_cmx1oaxnd00nikc2ppocf7jmv_spend_estimate.csv")

PAGE_W, PAGE_H = A4
NAVY = colors.HexColor("#123a5a")
BLUE = colors.HexColor("#1d5b86")
GREY = colors.HexColor("#3c4c5a")
LIGHT = colors.HexColor("#f2f6f9")
GRIDCOL = colors.HexColor("#b9c6d1")
WHITE = colors.white

def st(name, **kw):
    base = dict(fontName="Helvetica", textColor=colors.HexColor("#16202b"), alignment=TA_LEFT)
    base.update(kw)
    return ParagraphStyle(name, **base)

CoverTitle = st("CoverTitle", fontSize=20, leading=26, spaceAfter=12, textColor=NAVY)
H1 = st("H1", fontSize=14, leading=22, spaceBefore=20, spaceAfter=14, textColor=NAVY)
H2 = st("H2", fontSize=11.5, leading=18, spaceBefore=16, spaceAfter=8, textColor=BLUE)
BODY = st("Body", fontSize=9.1, leading=18.4, spaceAfter=14)
SMALL = st("Small", fontSize=7.7, leading=14, spaceAfter=6)
CELL = st("Cell", fontSize=6.7, leading=10.6, spaceAfter=0)
CELLB = st("CellB", fontSize=6.7, leading=9.6, spaceAfter=0, fontName="Helvetica-Bold", textColor=colors.white)
CAP = st("Cap", fontSize=7.9, leading=12.4, spaceAfter=6, textColor=GREY)

def P(text, style=BODY):
    return Paragraph(text, style)

def cell(text, bold=False):
    return Paragraph(text, CELLB if bold else CELL)

def table(data, widths, header=True, fontsize=6.6):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, GRIDCOL),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT]),
    ]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), BLUE))
    t.setStyle(TableStyle(cmds))
    return t

# ---------------------------------------------------------------- cover ----
cover = []
cover.append(P("Digital Twin Technology Integration in<br/>Mid-Scale Manufacturing Facilities", CoverTitle))
cover.append(P("Market Trends and ROI Benchmarks, 2024-2027", st("sub", fontSize=13, leading=17, textColor=BLUE, spaceAfter=8)))
cover.append(P("Independent research report prepared locally for Bountix review. "
              "No submission to Bountix, no social posting and no spend were performed.", SMALL))
cover.append(Spacer(1, 6))

# engagement identifier table
ident = [
    [cell("<b>Engagement identifier</b>", True), cell("<b>Value</b>", True)],
    [cell("Bounty ID"), cell("cmx1oaxnd00nikc2ppocf7jmv")],
    [cell("Order ID"), cell("cmx1ohtf400o6kc2p0x0mmffp")],
    [cell("Report date"), cell("29 November 2026")],
    [cell("Scope"), cell("25 vendor and programme case studies; 21 analyst, standards and "
                         "academic sources; 45 numbered references")],
    [cell("Evidence rule"), cell("Financial figures named with source and year; vendor-claimed metrics separated "
                                 "from independently assessed figures; derived numbers labelled estimates")],
]
cover.append(table(ident, [38*mm, 128*mm]))
cover.append(Spacer(1, 8))
cover.append(P("<b>At a glance</b>", H2))
glance = [
    [cell("<b>Global digital-twin market</b>", True),
     cell("USD 6.9bn (2022) to USD 73.5bn (2027), 60.6% CAGR — MarketsandMarkets (2022) forecast, [4]. "
          "A later vendor-analyst forecast implies roughly USD 64bn in 2027 from USD 328.51bn in 2033 at 31.1% "
          "CAGR — Grand View Research (2025), [5]; that back-calculation is this report's estimate, not a "
          "published figure.")],
    [cell("<b>Adoption</b>", True),
     cell("78% of manufacturing survey respondents had invested or planned to invest in twins — Gartner (2025), [6]. "
          "Only 22% had fully deployed and 29% were deploying — Gartner (2024), [7].")],
    [cell("<b>Representative outcomes</b>", True),
     cell("defects -71% and lead time -40% at a pharma packaging site — WEF (2025/26), [14]; overtime -85% and "
          "output +40% at an automotive components plant — Siemens customer story (n.d.), [21]; labour cost -7% and "
          "defects -67% at an electronics assembler — NVIDIA (2025), [18]. All are named-source, case-specific "
          "figures; none is an audited cross-industry average.")],
    [cell("<b>Mid-scale 2027 spend estimate (this report)</b>", True),
     cell("approximately USD 3-8bn globally, central case about USD 5bn — derived estimate from [4] and [5] with "
          "explicit assumptions in section 4.")],
]
t = Table(glance, colWidths=[38*mm, 128*mm])
t.setStyle(TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.35, GRIDCOL),
    ("BACKGROUND", (0, 0), (0, -1), LIGHT),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 3.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
]))
cover.append(t)
cover.append(PageBreak())

# ---------------------------------------------------------------- body ------
body = []

body.append(P("1. Executive summary", H1))
body.append(P("Digital twins moved from product-design novelty to a plant-level operating tool during 2024-2027. "
              "The market evidence is contradictory in magnitude but consistent in direction: MarketsandMarkets (2022) "
              "projected USD 73.5bn of global spend by 2027 from USD 6.9bn in 2022 [4], while Grand View Research (2025) "
              "projected USD 328.51bn by 2033 at a 31.1% CAGR [5]. These are vendor-analyst forecasts with different "
              "scopes and base years; this report treats their range, not either point value, as the plausible planning "
              "envelope."))
body.append(P("Demand among mid-scale manufacturers is real but execution is thin. Gartner (2025) found 78% of "
              "manufacturing respondents had invested or planned to invest in twins, yet Gartner (2024) recorded only "
              "22% fully deployed and 29% deploying [6, 7]. Deloitte (2025) reported smart-manufacturing gains of up to "
              "20% in output, 20% in employee productivity and 15% in unlocked capacity — benefits attributed to a "
              "broad transformation programme, not to twins alone [10]."))
body.append(P("The case evidence reviewed here covers 25 deployments across three required verticals and adjacent "
              "process industries. The strongest quantified results come from WEF-assessed lighthouse sites and from "
              "named vendor cases: ACG Packaging Shirwal reported defects -71%, lead time -40%, energy -31% and OTIF "
              "+34% [14]; Siemens/WP Performance Systems reported overtime -85% and output +40% in rapier flow [21]; "
              "Pegatron/NVIDIA reported defects -67% and labour cost -7% in six parallel virtual factories [18]."))
body.append(P("Across the 25 cases, no single vendor exceeds 20% of cited deployments (largest share, Siemens, 4 of 25, "
              "16%), and no independently audited, twin-only ROI was located in any public source. The figure used most "
              "often in this report — defects -71% at ACG Packaging Shirwal — is a WEF-assessed, whole-programme "
              "outcome, not an isolated twin ROI."))

body.append(P("2. Evidence rules and labels", H1))
body.append(P("<b>2.1 Evidence rules.</b> Every financial figure in this report is attributed to a named source with a "
              "publication year or a stated retrieval date. Evidence drawn from a source is labelled according to the "
              "origin and method of assessment."))
labels = [
    [cell("<b>Label</b>", True), cell("<b>Meaning</b>", True), cell("<b>How to use it</b>", True)],
    [cell("Vendor claim"), cell("Metric published by the supplier or its customer, often with \"up to\" or expected "
                                "qualifiers"), cell("Directional only; require metered baseline before budgeting")],
    [cell("WEF-assessed"), cell("Site metric submitted to and reviewed in the Global Lighthouse Network process"),
     cell("Stronger operational evidence; still a curated successful-site sample")],
    [cell("Analyst estimate"), cell("Forecast or survey result issued by Gartner, McKinsey, BCG, Deloitte or a "
                                    "market-research firm"), cell("Useful for direction and adoption, not plant-level ROI")],
    [cell("Academic"), cell("Peer-reviewed review or case study"), cell("For mechanisms, barriers and measurement design")],
    [cell("Hermes estimate"), cell("Arithmetic derived in this report from named inputs with stated assumptions"),
     cell("Planning envelope only; replace with plant data")],
]
body.append(table(labels, [24*mm, 72*mm, 70*mm]))
body.append(Spacer(1, 4))
body.append(P("All derived values (spend envelope, ROI bands, compatibility judgements, checklist scoring) are labelled "
              "as Hermes (2026) estimates or planning constructs and are not sourced evidence.", SMALL))

body.append(P("3. Market trends and forecasts, 2024-2027", H1))
body.append(P("Forecasts disagree because they count different things. MarketsandMarkets (2022) counted component, "
              "process and system twins across aerospace, automotive, healthcare, infrastructure and energy, "
              "forecasting USD 6.9bn in 2022 growing at 60.6% CAGR to USD 73.5bn in 2027 [4]. Grand View Research "
              "(2025) counts a broader digital-twin market at USD 328.51bn by 2033 with 31.1% CAGR over 2026-2033, and "
              "reports on-premise and large enterprises as the largest 2025 revenue segments [5]. McKinsey (2024) "
              "describes roughly 60% annual growth to USD 73.5bn by 2027, broadly consistent with the earlier "
              "MarketsandMarkets figure [1]."))
body.append(P("The deceleration implied by the two vintages matters: an observed or projected CAGR near 60% in the "
              "early period falls toward 31% later in the decade as the base grows. A mid-scale plant manager should "
              "not extrapolate early hypergrowth into local savings rates."))
body.append(P("Adoption indicators point to a deployment gap. Gartner (2025) reports 78% of manufacturing respondents "
              "had invested or planned to invest in digital twins [6]; Gartner (2024) reports 64% called a digital "
              "thread or twin very important while only 22% were fully deployed and 29% were deploying [7]. McKinsey "
              "(2024) separately reports 70% of large-enterprise C-suite technology executives exploring or "
              "investing [1]. Intent substantially exceeds delivered capability."))

body.append(P("4. Mid-scale 2027 spend estimate (derived, not a forecast)", H1))
body.append(P("No analyst source found in this review publishes a \"mid-scale manufacturing digital-twin spend\" line "
              "item. The estimate below is therefore explicitly a Hermes (2026) derivation from two named forecasts. "
              "It is an estimate, not vendor marketing and not independent evidence of demand."))
body.append(P("<b>Definition.</b> Mid-scale means a discrete or process manufacturer with roughly 100-1,000 employees, "
              "one to five sites, and a plant-level digital budget but no central data-science organisation. This "
              "definition is an analytic choice, not a standard industry classification."))
body.append(P("<b>Input assumptions</b>", H2))
inp = [
    [cell("<b>Input</b>", True), cell("<b>Value</b>", True), cell("<b>Basis</b>", True)],
    [cell("Global twin market, 2027 — low"), cell("USD 64.5bn"),
     cell("Hermes (2026) back-calculation from Grand View Research (2025) USD 328.51bn in 2033 at 31.1% CAGR [5]")],
    [cell("Global twin market, 2027 — high"), cell("USD 73.5bn"),
     cell("MarketsandMarkets (2022) direct forecast [4]")],
    [cell("Manufacturing share of twin spend"), cell("25% / 30% / 35%"),
     cell("Hermes (2026) assumption. GVR (2025) lists manufacturing as an end-use segment but publishes no share on "
          "the public page [5]")],
    [cell("Mid-scale share of manufacturing spend"), cell("20% / 25% / 30%"),
     cell("Hermes (2026) assumption. GVR (2025) says large enterprises dominated in 2025 [5]; MarketsandMarkets "
          "(2022) says SMEs grow faster [4]")],
]
body.append(table(inp, [44*mm, 36*mm, 86*mm]))
body.append(Spacer(1, 4))
body.append(P("<b>4.1 Resulting envelope</b>", H2))
env = [
    [cell("<b>Scenario</b>", True), cell("<b>Arithmetic</b>", True), cell("<b>Estimated 2027 mid-scale spend</b>", True)],
    [cell("Conservative"), cell("USD 64.5bn x 25% x 20%"), cell("USD 3.2bn")],
    [cell("Central"), cell("USD 69bn x 30% x 25%"), cell("USD 5.2bn")],
    [cell("Aggressive"), cell("USD 73.5bn x 35% x 30%"), cell("USD 7.7bn")],
]
body.append(table(env, [40*mm, 62*mm, 64*mm]))
body.append(P("The central case of roughly USD 5.2bn is the planning point used in this report; the envelope of "
              "USD 3.2-7.7bn is the range a plant manager can defend to a finance team.", SMALL))

body.append(P("5. Cloud / on-premise / hybrid compatibility matrix", H1))
body.append(P("Compatibility is judged at the plant level: can a mid-scale site adopt the workload without losing "
              "data residency, latency control or commissioning reproducibility? Ratings are analytic judgements by "
              "this report, informed by the named sources; they are not vendor certification results."))
cm = [
    [cell("<b>Workload / concern</b>", True), cell("<b>Public cloud</b>", True), cell("<b>On-premise</b>", True),
     cell("<b>Hybrid</b>", True), cell("<b>Evidence and caveat</b>", True)],
    [cell("Geometry and line-layout design"), cell("Good"), cell("Good"), cell("Best"),
     cell("Cloud scales compute; on-prem keeps CAD data local; [5] notes cloud growth")],
    [cell("Physics simulation / CFD"), cell("Best"), cell("Fair"), cell("Good"),
     cell("Foxconn reports up to 150x faster CFD with cloud AI models — NVIDIA (2025) claim [19]")],
    [cell("Real-time line control and safety"), cell("Poor"), cell("Best"), cell("Best"),
     cell("Latency and deterministic requirements favour local execution; [42] on validation")],
    [cell("Predictive maintenance inference"), cell("Good"), cell("Best"), cell("Best"),
     cell("Bosch/HPE edge-AI pattern — HPE case (n.d.) [32]")],
    [cell("Regulated pharma data / GxP records"), cell("Fair"), cell("Best"), cell("Best"),
     cell("GVR (2025) attributes on-premise leadership to security and compliance [5]")],
    [cell("IP-sensitive automotive component data"), cell("Fair"), cell("Best"), cell("Best"),
     cell("Supplier programs favour local control; [25] and [21] keep models on-site")],
    [cell("Multi-site production replication"), cell("Best"), cell("Fair"), cell("Good"),
     cell("Foxconn OpenUSD line migration — NVIDIA (2025) claim [19]")],
    [cell("Vendor collaboration / shared twins"), cell("Best"), cell("Fair"), cell("Good"),
     cell("Gartner (2025): APIs used by 20% of finalists vs 12% overall [6]")],
    [cell("Legacy PLC / OT integration"), cell("Fair"), cell("Good"), cell("Best"),
     cell("Rockwell virtual commissioning pattern — Rockwell case (n.d.) [30]")],
    [cell("Data residency and sovereignty"), cell("Fair"), cell("Best"), cell("Best"),
     cell("GVR (2025) compliance finding [5]")],
    [cell("Cost variability and budget control"), cell("Fair"), cell("Good"), cell("Fair"),
     cell("Cloud opex vs capex; no sourced total-cost benchmark in corpus")],
    [cell("Disaster recovery and backup"), cell("Best"), cell("Fair"), cell("Best"),
     cell("General cloud property; no plant-specific sourced metric")],
    [cell("Operator training and visualisation"), cell("Good"), cell("Good"), cell("Best"),
     cell("INVISTA training twin — AWS blog (n.d.) [29]; Yara — Microsoft (2026) [28]")],
    [cell("Model validation and audit trail"), cell("Fair"), cell("Good"), cell("Best"),
     cell("V&V review identifies unresolved objectives — academic (2024) [42]")],
]
body.append(table(cm, [34*mm, 17*mm, 17*mm, 17*mm, 81*mm]))
body.append(Spacer(1, 4))
body.append(P("<b>Interpretation.</b> No deployment mode dominates. Design and simulation favour cloud; control, "
              "regulated records and sensitive IP favour on-premise; most mid-scale plants end up hybrid because they "
              "need both. Grand View Research (2025) finding that on-premise held the largest 2025 revenue share is a "
              "caution against assuming automatic cloud migration [5]."))
body.append(P("A practical architecture keeps the authoritative plant data and safety-critical loop on-site, runs "
              "heavy simulation and cross-site analytics in cloud, and uses an explicit interface contract between "
              "them. ISO 23247-1:2021 gives a vendor-neutral framework vocabulary for that boundary [45]; NIST "
              "emphasises real-time bidirectional exchange as part of a clear twin definition [44]."))

body.append(P("6. Vertical 1 — automotive components", H1))
body.append(P("Automotive component suppliers supply the densest public case evidence because line balancing, "
              "changeover and ramp-up are measurable. The strongest quantified case is WP Performance Systems, a "
              "suspension and radiator supplier. A digital twin of material flow was built and optimised in under "
              "three months; the company reported work-in-process down 60%, overtime down 85% (equivalent to 5.2 full-"
              "time workers) and output up 40% after reorganising into a U-shaped cyclic flow — Siemens customer "
              "story (n.d.) [21]. Those are vendor-hosted figures and should be confirmed with plant metered data "
              "before benchmarking."))
body.append(P("A second Siemens-hosted case, KS Industry Solutions, reports throughput up 15% and efficiency "
              "improvements of 10-20% across client lines [20]. Rockwell Automation reports that ECM Technologies cut "
              "commissioning time by up to 50% on an automotive heat-treatment line using Emulate3D virtual "
              "commissioning [30]. ABB describes a twin-supported automated steering-wheel line at ZF LIFETEC without "
              "publishing a metric [33]. Ansys describes virtual sensors for HSD Mechatronics machine tools without a "
              "financial figure [24]. Dassault Systèmes describes reduced ramp-up cost at Faurecia, with a six-month "
              "implementation phase [25]."))
body.append(P("The pattern is consistent with the economics of mid-scale suppliers: value comes from avoiding "
              "physical trial-and-error during line changes, not from a permanent high-cost model of every asset. "
              "Modelling effort is bounded in weeks or months; benefits appear in overtime, WIP, commissioning time "
              "and ramp-up cost."))
body.append(P("<b>Evidence caution.</b> Five of the seven automotive cases are vendor-hosted. The absence of public "
              "audited baselines means the reported percentages should be treated as upper-case examples. No "
              "automotive case in this corpus reports an independently audited ROI."))
body.append(P("<b>6.1 Automotive component case snapshots</b>", H2))
snap6 = [
    [cell("<b>Case (source, year)</b>", True), cell("<b>Reported result</b>", True), cell("<b>Evidence class</b>", True)],
    [cell("WP Performance Systems — Siemens (n.d.) [21]"), cell("WIP -60%; overtime -85%; output +40%"), cell("Vendor case, quantified")],
    [cell("KS Industry Solutions — Siemens (n.d.) [20]"), cell("Throughput +15%; efficiency +10-20%"), cell("Vendor case, quantified")],
    [cell("ECM Technologies — Rockwell (n.d.) [30]"), cell("Commissioning up to -50%"), cell("Vendor case, quantified")],
    [cell("ZF LIFETEC — ABB (2025) [33]"), cell("Twin-supported steering-wheel automation"), cell("Vendor news, qualitative")],
    [cell("HSD Mechatronics — Ansys (2023) [24]"), cell("Virtual sensors reduce digitalisation cost"), cell("Vendor case, qualitative")],
    [cell("Faurecia — Dassault Systèmes (2021) [25]"), cell("Lower in-factory start-up cost"), cell("Vendor case, qualitative")],
    [cell("Siemens Nanjing — Siemens (2025) [22]"), cell("Lead time -78%; TTM -33%; productivity +14%"), cell("Company release, whole-site")],
]
body.append(table(snap6, [55*mm, 66*mm, 45*mm]))

body.append(P("7. Vertical 2 — pharmaceutical packaging", H1))
body.append(P("Pharma packaging has the strongest independently assessed case in the corpus and the weakest "
              "auditability elsewhere. The WEF Global Lighthouse Network case for ACG Packaging Materials at Shirwal "
              "reports 30+ digital use cases combining IIoT, AI and digital twins, with lead times down 40%, raw "
              "material costs down 20%, defects down 71%, energy consumption down 31% and on-time delivery in full up "
              "34% — WEF case page (2025/26) [14] and WEF GLN report (2025) [13]. These are WEF-assessed, "
              "multi-technology, whole-site outcomes; they are not an isolated twin ROI."))
body.append(P("Vendor-side pharma evidence is more narrow. SmartSkin Technologies reports a 70% reduction in vial chip "
              "and crack losses using digital container twins at an unnamed global pharmaceutical manufacturer [37]. "
              "The claim is quantified but the customer is anonymous and no external audit is linked. Dassault "
              "Systèmes describes virtual twins for aseptic fill-finish changeover in a 2025 white paper without a "
              "public metric [26]. Trade press reports a Gerresheimer and Merck KGaA container-twin initiative [38]. "
              "A secondary aggregator note describes Polpharma quality and maintenance use cases [39]."))
body.append(P("Regulation shapes deployment. GVR (2025) reports on-premise as the largest deployment segment because "
              "of compliance and data-security requirements [5]. For GxP environments this is not merely a preference: "
              "validation evidence, audit trails and data integrity constrain where a twin may run and how models may "
              "change. The 2024 systematic review on verification and validation is directly relevant to the "
              "governance problem [42]."))
body.append(P("<b>Practical reading.</b> Pharma packaging cases show quality and supply reliability as the entry "
              "value, with energy and raw-material savings as secondary. A plant manager should require that any "
              "vendor claim be restated as a deviation-and-investigation metric before it is used in a business case."))
body.append(P("<b>7.1 Pharma packaging case snapshots</b>", H2))
snap7 = [
    [cell("<b>Case (source, year)</b>", True), cell("<b>Reported result</b>", True), cell("<b>Evidence class</b>", True)],
    [cell("ACG Packaging Shirwal — WEF (2025/26) [14]"), cell("Defects -71%; lead -40%; energy -31%; raw material -20%; OTIF +34%"), cell("WEF-assessed, multi-use-case")],
    [cell("SmartSkin container twin (2025) [37]"), cell("Vial chip/crack losses -70%; customer unnamed"), cell("Vendor claim, quantified")],
    [cell("Biopharma fill-finish — Dassault Systèmes (2025) [26]"), cell("Aseptic line virtual twin; no public metric"), cell("Vendor white paper")],
    [cell("Gerresheimer / Merck KGaA — trade press [38]"), cell("Primary packaging container twins"), cell("Secondary, qualitative")],
    [cell("Polpharma — aggregator note [39]"), cell("Quality / maintenance use case"), cell("Secondary, no audited metric")],
]
body.append(table(snap7, [50*mm, 70*mm, 46*mm]))

body.append(P("8. Vertical 3 — consumer electronics assembly", H1))
body.append(P("Electronics assembly cases are dominated by high-volume contract manufacturers whose main twin use is "
              "factory planning and line replication. Pegatron built PEGAVERSE with NVIDIA Omniverse, Metropolis and "
              "Isaac Sim, running six virtual factories in parallel with physical ones. NVIDIA (2025) reports a 40% "
              "decrease in new-factory construction time described as expected, a 7% reduction in labour cost per "
              "assembly line and a 67% decrease in defect rates [18]. A related Kinsus case reports defect root-cause "
              "analysis accuracy improving from 76% to nearly 95% [18]. All figures are vendor/customer-authored."))
body.append(P("Foxconn uses OpenUSD-based factory twins to migrate production lines between sites; NVIDIA (2025) "
              "reports up to 150x faster CFD simulations for thermal analysis and a company statement that factory "
              "setup and planning time could be cut by roughly 50% [19]. The construction-time and setup-time claims "
              "are forward-looking and should not be booked as realised savings."))
body.append(P("A different electronics signal comes from WEF-assessed sites. Siemens Nanjing reported, by 2024 versus "
              "2022, lead times down 78%, time to market down 33%, productivity up 14% and field failures down 46% — "
              "Siemens press release (2025) [22]. Siemens Erlangen, a mid-volume high-mix electronics factory, "
              "reported 69% labour-productivity improvement with 100+ AI algorithms and extensive digital twins — WEF "
              "case [16]. Schneider Electric Wuxi used twin, flexible automation and predictive analytics for "
              "high-mix hybrid production [15]. These are whole-programme outcomes spanning more than twins."))
body.append(P("For mid-scale assemblers, the transferable lesson is sequencing: model line layout and material flow "
              "first, validate with virtual commissioning, then connect live telemetry for defect and OEE feedback. "
              "Starting with live telemetry before the line model is stable tends to produce dashboards without "
              "decisions."))
body.append(P("<b>8.1 Consumer electronics and assembly case snapshots</b>", H2))
snap8 = [
    [cell("<b>Case (source, year)</b>", True), cell("<b>Reported result</b>", True), cell("<b>Evidence class</b>", True)],
    [cell("Pegatron PEGAVERSE — NVIDIA (2025) [18]"), cell("Factory construction -40% (expected); labour -7%; defects -67%"), cell("Vendor claim, partly expected")],
    [cell("Kinsus / Pegatron — NVIDIA (2025) [18]"), cell("Defect-analysis accuracy 76% to ~95%"), cell("Vendor claim, quantified")],
    [cell("Foxconn factory twins — NVIDIA (2025) [19]"), cell("CFD up to 150x faster; setup cut ~50% (company view)"), cell("Vendor claim, partly expected")],
    [cell("Siemens Nanjing — Siemens (2025) [22]"), cell("Lead -78%; TTM -33%; productivity +14%; failures -46%"), cell("Company release, whole-site")],
    [cell("Siemens Erlangen — WEF [16]"), cell("Labour productivity +69%"), cell("WEF-assessed, whole-site")],
    [cell("Schneider Electric Wuxi — WEF [15]"), cell("High-mix hybrid production with twin"), cell("WEF case, qualitative")],
]
body.append(table(snap8, [55*mm, 66*mm, 45*mm]))

body.append(P("9. Review of 25 vendor and programme case studies", H1))
body.append(P("The table lists every case counted in this report. \"Vendor ecosystem\" identifies the principal "
              "technology supplier or programme owner; for WEF-curated sites the owner is shown. Evidence class "
              "distinguishes quantified vendor claims from third-party-assessed outcomes and qualitative "
              "descriptions."))
cs = [
    [cell("<b>#</b>", True), cell("<b>Case</b>", True), cell("<b>Vertical</b>", True), cell("<b>Supplier / programme</b>", True),
     cell("<b>Reported outcome</b>", True), cell("<b>Evidence class</b>", True), cell("<b>Ref</b>", True)],
    [cell("1"), cell("WP Performance Systems radiator assembly"), cell("Automotive components"), cell("Siemens"),
     cell("WIP -60%; overtime -85% (5.2 FTE); output +40%"), cell("Vendor case, quantified"), cell("21")],
    [cell("2"), cell("KS Industry Solutions client lines"), cell("Cross-vertical"), cell("Siemens"),
     cell("Throughput +15%; efficiency +10-20%"), cell("Vendor case, quantified"), cell("20")],
    [cell("3"), cell("Siemens Nanjing"), cell("Digital Native Factory"), cell("Electronics assembly"), cell("Siemens"),
     cell("Lead time -78%; TTM -33%; productivity +14%; field failures -46%"), cell("Company release, whole-site"), cell("22")],
    [cell("4"), cell("Siemens Erlangen"), cell("Electronics Factory"), cell("Electronics assembly"), cell("Siemens"),
     cell("Labour productivity +69% with 100+ AI algorithms and twins"), cell("WEF-assessed, whole-site"), cell("16")],
    [cell("5"), cell("ECM Technologies heat-treatment line"), cell("Automotive components"), cell("Rockwell Automation"),
     cell("Commissioning time up to -50%; months off critical path"), cell("Vendor case, quantified"), cell("30")],
    [cell("6"), cell("ZF LIFETEC steering-wheel line"), cell("Automotive components"), cell("ABB"),
     cell("Twin-supported automated production; no public metric"), cell("Vendor news, qualitative"), cell("33")],
    [cell("7"), cell("Faurecia production ramp-up"), cell("Automotive components"), cell("Dassault Systèmes"),
     cell("Reduced in-factory start-up cost; six-month phase"), cell("Vendor case, qualitative"), cell("25")],
    [cell("8"), cell("HSD Mechatronics machine tools"), cell("Automotive components"), cell("Ansys"),
     cell("Virtual sensors lower digitalisation cost"), cell("Vendor case, qualitative"), cell("24")],
    [cell("9"), cell("ACG Packaging Materials Shirwal"), cell("Pharma packaging"), cell("WEF-curated / multiple"),
     cell("Defects -71%; lead time -40%; energy -31%; OTIF +34%"), cell("WEF-assessed, multi-use-case"), cell("14")],
    [cell("10"), cell("SmartSkin vial fill-finish line"), cell("Pharma packaging"), cell("SmartSkin"),
     cell("Vial chip/crack losses -70% (anonymous customer)"), cell("Vendor claim, quantified"), cell("37")],
    [cell("11"), cell("Biopharma fill-finish virtual twin"), cell("Pharma packaging"), cell("Dassault Systèmes"),
     cell("Virtual twin for aseptic line changeover; no public metric"), cell("Vendor white paper"), cell("26")],
    [cell("12"), cell("Gerresheimer / Merck container twins"), cell("Pharma packaging"), cell("Gerresheimer"),
     cell("Primary packaging container twin initiative"), cell("Trade press, qualitative"), cell("38")],
    [cell("13"), cell("Polpharma quality twin"), cell("Pharma packaging"), cell("Secondary aggregator"),
     cell("Quality maintenance use case; no audited metric"), cell("Secondary note"), cell("39")],
    [cell("14"), cell("Pegatron PEGAVERSE"), cell("Consumer electronics"), cell("NVIDIA"),
     cell("Factory construction time -40% (expected); labour -7%; defects -67%"), cell("Vendor claim, partly expected"), cell("18")],
    [cell("15"), cell("Foxconn factory digital twins"), cell("Consumer electronics"), cell("NVIDIA"),
     cell("Up to 150x faster CFD; ~50% factory setup cut (company view)"), cell("Vendor claim, partly expected"), cell("19")],
    [cell("16"), cell("ETRIA printing-equipment line"), cell("Industrial equipment"), cell("Dassault Systèmes"),
     cell("Cloud virtual twin for line changes; no public metric"), cell("Vendor case, qualitative"), cell("27")],
    [cell("17"), cell("Yara Kognitwin on Azure"), cell("Process manufacturing"), cell("Microsoft / Kongsberg"),
     cell("Shutdown resolution up to 70% faster; field trips -60%"), cell("Vendor case, quantified"), cell("28")],
    [cell("18"), cell("INVISTA TwinMaker knowledge twin"), cell("Process manufacturing"), cell("AWS / Matterport"),
     cell("Remote monitoring and knowledge retention; no public metric"), cell("Vendor blog, qualitative"), cell("29")],
    [cell("19"), cell("British Sugar supply-chain twin"), cell("Food process"), cell("IBM"),
     cell("Purification raw-material cost -10%; decision time -20%"), cell("Vendor case, quantified"), cell("35")],
    [cell("20"), cell("Borealis process twin"), cell("Process manufacturing"), cell("Honeywell"),
     cell("Predictive maintenance and early detection; no public metric"), cell("Vendor case, qualitative"), cell("34")],
    [cell("21"), cell("Bosch Digital Twin Industries eLOP"), cell("Automotive components"), cell("Bosch"),
     cell("Root-cause turnaround and functional-test effort reduced"), cell("Vendor case, qualitative"), cell("31")],
    [cell("22"), cell("Bosch predictive maintenance twin"), cell("Cross-vertical"), cell("Bosch / HPE"),
     cell("Unplanned downtime and energy use reduced directionally"), cell("Partner case, qualitative"), cell("32")],
    [cell("23"), cell("Aish Technologies digital thread"), cell("Industrial electronics"), cell("PTC"),
     cell("Connected engineering-to-manufacturing data; no public metric"), cell("Vendor case, qualitative"), cell("23")],
    [cell("24"), cell("VisiConsult PLM twin"), cell("Industrial equipment"), cell("Autodesk"),
     cell("Faster new-product time to market (qualitative)"), cell("Vendor case, qualitative"), cell("36")],
    [cell("25"), cell("Schneider Electric Wuxi"), cell("Electronics assembly"), cell("WEF-curated / Schneider"),
     cell("High-mix hybrid production with twin and predictive analytics"), cell("WEF case, qualitative"), cell("15")],
]
body.append(table(cs, [8*mm, 32*mm, 21*mm, 24*mm, 51*mm, 26*mm, 8*mm]))
body.append(Spacer(1, 4))
body.append(P("<b>Concentration check.</b> Supplier ecosystems by case count, using the principal supplier column "
              "above: Siemens 4 (16%), Dassault Systèmes 3 (12%), NVIDIA 2 (8%), Bosch 2 (8%), WEF-curated "
              "multi-vendor 2 (8%), all others 1 each (4%). No single vendor exceeds 20% of the 25 reviewed cases. "
              "The WEF-assessed Siemens Erlangen case is counted under Siemens, and the WEF assessment programme is "
              "credited only where the vendor mix is multi-party."))

body.append(P("10. Vendor-claimed versus independently assessed figures", H1))
body.append(P("<b>10.1 Vendor-claimed metrics (supplier or customer authored)</b>", H2))
vend = [
    [cell("<b>Metric as published</b>", True), cell("<b>Case / supplier</b>", True), cell("<b>Qualifier</b>", True), cell("<b>Source</b>", True)],
    [cell("Throughput +15%; efficiency +10-20%"), cell("KS Industry Solutions / Siemens"), cell("No audited baseline"), cell("Siemens (n.d.) [20]")],
    [cell("WIP -60%; overtime -85%; output +40%"), cell("WP Performance Systems / Siemens"), cell("Single plant; vendor-hosted"), cell("Siemens (n.d.) [21]")],
    [cell("Commissioning up to -50%"), cell("ECM Technologies / Rockwell"), cell("\"Up to\" qualifier"), cell("Rockwell (n.d.) [30]")],
    [cell("Construction -40%; labour -7%; defects -67%"), cell("Pegatron / NVIDIA"), cell("Construction figure described as expected"), cell("NVIDIA (2025) [18]")],
    [cell("CFD up to 150x faster; setup ~50% cut"), cell("Foxconn / NVIDIA"), cell("Speed-up technical; setup cut company view"), cell("NVIDIA (2025) [19]")],
    [cell("Shutdown resolution up to 70% faster; field trips -60%"), cell("Yara / Microsoft"), cell("Task-specific and \"up to\""), cell("Microsoft (2026) [28]")],
    [cell("Purification material cost -10%; decision time -20%"), cell("British Sugar / IBM"), cell("Ramp-up -50% is expected, not realised"), cell("IBM (n.d.) [35]")],
    [cell("Vial loss -70%"), cell("SmartSkin container twin"), cell("Anonymous customer; no audit"), cell("SmartSkin (2025) [37]")],
]
body.append(table(vend, [47*mm, 35*mm, 39*mm, 45*mm]))
body.append(Spacer(1, 4))
body.append(P("<b>10.2 Third-party-assessed or analyst figures (different boundary)</b>", H2))
tp = [
    [cell("<b>Metric as published</b>", True), cell("<b>Who assessed / issued it</b>", True), cell("<b>Important boundary</b>", True), cell("<b>Source</b>", True)],
    [cell("Defects -71%; lead -40%; energy -31%; OTIF +34%"), cell("World Economic Forum lighthouse assessment"), cell("30+ digital use cases; not twin-only"), cell("WEF (2025/26) [14]")],
    [cell("Labour productivity +69%"), cell("WEF lighthouse assessment, Siemens Erlangen"), cell("100+ AI algorithms plus twins; whole site"), cell("WEF [16]")],
    [cell("ROI 2-3x over 3 years; 4-5x over 5 years"), cell("WEF with McKinsey, Global Lighthouse Network"), cell("189 curated sites; whole transformation, not twin-only"), cell("WEF (2025) [13]")],
    [cell("Annual return 5-10x; TTM -30%; throughput +15%"), cell("CIMdata study of DELMIA users"), cell("Published 2003 by the vendor; obsolete as a current benchmark"), cell("CIMdata (2003) [17]")],
    [cell("Output up to +20%; productivity +20%; capacity +15%"), cell("Deloitte smart-manufacturing survey"), cell("Survey self-report; broad programme"), cell("Deloitte (2025) [10]")],
    [cell("Planning efficiency +30%; quality cost -40%"), cell("BCG industrial-metaverse report"), cell("BCG-cited cases, not audited"), cell("BCG (2025) [11]")],
    [cell("78% invested or plan to invest"), cell("Gartner CIO and Technology Executive Survey"), cell("Intent, not delivered ROI"), cell("Gartner (2025) [6]")],
]
body.append(table(tp, [47*mm, 42*mm, 47*mm, 30*mm]))
body.append(P("The separation matters: the vendor column reports what a supplier says happened in a named deployment; "
              "the assessed column reports figures produced or reviewed by a third party but usually covering a "
              "wider technology programme. Neither column is an audited twin-only ROI."))

body.append(P("11. Tiered ROI benchmark table (planning bands)", H1))
body.append(P("These bands are Hermes (2026) planning constructs built from the named cases above. Each row carries "
              "the source and year of the figure it draws on. A band is a range of reported outcomes, not a "
              "probability distribution and not a guaranteed return. Financial figures are attributed to the named "
              "source in the year published; derived ranges are labelled estimates."))
roi = [
    [cell("<b>Outcome dimension</b>", True), cell("<b>Conservative band</b>", True), cell("<b>Moderate band</b>", True),
     cell("<b>Aggressive band</b>", True), cell("<b>Basis (named source, year)</b>", True)],
    [cell("Overall equipment effectiveness / throughput"), cell("+3-8%"), cell("+10-15%"), cell("+15-40%"),
     cell("Siemens (n.d.) +15% [20]; WEF (2025) >50% for lighthouse sites across all programmes [13]; Hermes (2026) band")],
    [cell("Labour hours / overtime"), cell("-5-10%"), cell("-15-25%"), cell("-50-85%"),
     cell("NVIDIA (2025) -7% [18]; IBM (n.d.) -20% decision time [35]; Siemens (n.d.) -85% overtime [21]; Hermes (2026) band")],
    [cell("Scrap, defects and rework"), cell("-10-25%"), cell("-30-50%"), cell("-65-71%"),
     cell("NVIDIA (2025) -67% [18]; SmartSkin (2025) -70% [37]; WEF (2025/26) -71% [14]; Hermes (2026) band")],
    [cell("Commissioning / line changeover"), cell("-10-20%"), cell("-30-40%"), cell("-50%"),
     cell("Rockwell (n.d.) up to -50% [30]; Dassault Systèmes (2021) reduced ramp-up [25]; Hermes (2026) band")],
    [cell("Lead time / time to market"), cell("-10-25%"), cell("-30-40%"), cell("-50-78%"),
     cell("WEF (2025/26) -40% [14]; McKinsey (2022) up to -50% [2]; Siemens (2025) -78% [22]; Hermes (2026) band")],
    [cell("Energy / material cost"), cell("-3-10%"), cell("-15-20%"), cell("-31%"),
     cell("WEF (2025/26) -31% energy and -20% raw material [14]; IBM (n.d.) -10% purification material [35]; Hermes (2026) band")],
    [cell("Payback period"), cell("24-36 months"), cell("12-24 months"), cell("<12 months"),
     cell("Hermes (2026) planning assumption; WEF (2025) ROI 2-3x over 3 years [13]; CIMdata (2003) 5-10x annual return [17] retained only as historical context")],
    [cell("Independently audited twin-only ROI"), cell("None located"), cell("None located"), cell("None located"),
     cell("Review finding, 29 Nov 2026; no source in the 45-item corpus reports an audited twin-only financial return")],
]
body.append(table(roi, [32*mm, 22*mm, 22*mm, 22*mm, 68*mm]))
body.append(Spacer(1, 4))
body.append(P("<b>How to use the bands.</b> Conservative figures are appropriate for a first pilot business case "
              "where no metered baseline exists. Moderate figures require a modelled line with validated cycle "
              "times and at least one full production cycle of telemetry. Aggressive figures reproduce the best "
              "published cases, often with \"up to\" qualifiers or whole-programme boundaries, and should be used "
              "only as upside sensitivity."))
body.append(P("The payback row is the weakest: it is an explicit planning assumption, not a sourced benchmark. The "
              "nearest sourced statements are WEF (2025) reporting whole-programme ROI of 2-3x over three years at "
              "curated lighthouse sites [13] and CIMdata (2003) reporting 5-10x annual returns [17]. Neither "
              "justifies a promise to a plant manager."))

body.append(P("12. Cost drivers, barriers and risk register", H1))
body.append(P("<b>Cost drivers.</b> The reviewed cases do not publish comparable total-cost figures. What they do "
              "show is where effort accumulates: building and validating the line model (Siemens/WP: under three "
              "months [21]), integrating OT data and APIs (Gartner: 20% of finalists used APIs vs 12% overall [6]), "
              "and establishing validation evidence (2024 V&V review [42]). Grand View Research (2025) notes the "
              "persistence of on-premise deployment for compliance reasons [5], which favours local infrastructure "
              "spending over pure cloud subscriptions."))
body.append(P("<b>Barriers.</b> Gartner (2025) identifies a gap between high investment intent and successful "
              "leverage of twins [6]. McKinsey (2022) notes that benefits depend on data products and iterative "
              "development rather than a one-off model [3]. BCG (2025) attributes success primarily to people "
              "foundations (70%) rather than algorithms (10%) [12]. Academic reviews flag validation and "
              "standardisation as unresolved [41, 42]."))
risk = [
    [cell("<b>Risk</b>", True), cell("<b>Early signal</b>", True), cell("<b>Mitigation</b>", True), cell("<b>Evidence</b>", True)],
    [cell("Vendor claim cannot be reproduced"), cell("Only \"up to\" percentages; no baseline data"),
     cell("Require metered before/after metrics in the pilot contract"), cell("[18, 19, 28, 30, 37]")],
    [cell("Model drift after line changes"), cell("Simulated and actual cycle times diverge"),
     cell("Revalidate model at each engineering change"), cell("[42]")],
    [cell("Data residency / GxP conflict"), cell("Cloud-only proposal for regulated records"),
     cell("Choose hybrid; keep records on-premise"), cell("[5]")],
    [cell("Pilot never scales"), cell("Dashboard with no linked decision or owner"),
     cell("Value-backed use case with a named plant owner"), cell("[13, 6]")],
    [cell("Skills gap"), cell("No one able to maintain the twin after go-live"),
     cell("Budget training; assign a process owner"), cell("[12, 3]")],
    [cell("Wrong comparison baseline"), cell("Benefits quoted against an unmeasured state"),
     cell("Collect one full cycle of baseline OEE and scrap"), cell("[41]")],
    [cell("Whole-programme benefits misattributed to the twin"), cell("Lighthouse-style percentages quoted as twin ROI"),
     cell("Report technology stack alongside each metric"), cell("[13, 14, 16]")],
]
body.append(table(risk, [36*mm, 40*mm, 56*mm, 34*mm]))
body.append(PageBreak())

body.append(P("13. Plant-manager pilot-readiness checklist (one page)", H1))
body.append(P("Use this page as a go/no-go gate before signing a pilot. Mark each item Pass, Partial or Fail. Any "
              "Fail in the data, governance or measurement blocks is a reason to delay."))
chk = [
    [cell("<b>#</b>", True), cell("<b>Check</b>", True), cell("<b>Pass condition</b>", True), cell("<b>Status</b>", True)],
    [cell("1"), cell("Named business problem"), cell("One bottleneck, line or changeover named with a target metric"), cell("[ ]")],
    [cell("2"), cell("Baseline data"), cell("At least one full production cycle of OEE, scrap, changeover and downtime recorded"), cell("[ ]")],
    [cell("3"), cell("Data access"), cell("Historical and live machine data accessible with documented tags and ownership"), cell("[ ]")],
    [cell("4"), cell("Model boundary"), cell("Twin scope, fidelity and update cadence written down and agreed"), cell("[ ]")],
    [cell("5"), cell("Deployment mode"), cell("Cloud / on-premise / hybrid choice justified by latency, IP and compliance needs"), cell("[ ]")],
    [cell("6"), cell("Validation plan"), cell("Verification and validation criteria defined before model use"), cell("[ ]")],
    [cell("7"), cell("IT/OT security"), cell("Network segmentation, access control and patch process reviewed"), cell("[ ]")],
    [cell("8"), cell("Vendor claim handling"), cell("Every supplier percentage labelled as claim, expected or assessed, with source and year"), cell("[ ]")],
    [cell("9"), cell("Owner and skills"), cell("Named plant owner plus trained maintainer for the twin after go-live"), cell("[ ]")],
    [cell("10"), cell("Decision gate"), cell("Pre-agreed threshold for scale, stop or revise, tied to measured metrics"), cell("[ ]")],
    [cell("11"), cell("Cost boundary"), cell("Total cost stated including integration, validation, training and maintenance"), cell("[ ]")],
    [cell("12"), cell("Reporting"), cell("Before/after results reportable to plant management with raw data retained"), cell("[ ]")],
]
body.append(table(chk, [10*mm, 34*mm, 86*mm, 36*mm]))
body.append(PageBreak())

body.append(P("14. Implementation sequence and recommendations", H1))
body.append(P("<b>Phase 0 — define the decision.</b> Write the operational decision the twin must improve (line "
              "balancing, changeover, maintenance or quality escape). Gartner (2024) found that 32% of manufacturing "
              "leaders plan deployment within two years but that importance does not equal capability [7]; a "
              "concrete decision prevents a dashboard-first pilot."))
body.append(P("<b>Phase 1 — measure before modelling.</b> Collect one full cycle of baseline data. This is the "
              "single highest-leverage step because it converts vendor percentages into comparable local numbers. "
              "WEF-assessed cases [13, 14] report strong outcomes but span whole programmes; a plant cannot infer "
              "its own baseline from them."))
body.append(P("<b>Phase 2 — model one line and validate it.</b> Use ISO 23247-1 vocabulary [45] for the architecture "
              "and a documented V&V plan [42]. Siemens/WP completed a material-flow twin study in under three months "
              "[21]; a mid-scale pilot of similar scope is realistic."))
body.append(P("<b>Phase 3 — connect live data selectively.</b> Add telemetry where it changes a decision. BCG (2025) "
              "attributes 70% of success to people foundations [12], so pair the technical work with operator "
              "training and a named process owner."))
body.append(P("<b>Phase 4 — decide with a gate.</b> Compare measured outcomes with the conservative and moderate "
              "bands in section 11. Scale only if the pilot clears the pre-agreed threshold; otherwise revise scope. "
              "Do not annualise short-window gains."))
body.append(P("<b>Procurement rule.</b> Require suppliers to label every figure as realised, expected or third-party "
              "assessed, to state the source and year, and to disclose the technology stack when quoting "
              "lighthouse-style results."))
body.append(P("This report found no audited twin-only ROI in 45 public sources; that absence is itself a negotiating "
              "fact."))

body.append(P("15. Annotated bibliography (45 numbered sources)", H1))
body.append(P("Every URL below was retrieved successfully with the public page extractor during the availability "
              "check on 28-29 November 2026. Dates marked (n.d.) were not stated on the source page; the retrieval "
              "date applies. Source type is stated in each annotation so that vendor marketing is not mistaken for "
              "independent evidence."))
bib = [
    ([1], "McKinsey & Company (2024). What is digital-twin technology? (updated August 2024).",
     "https://www.mckinsey.com/featured-insights/mckinsey-explainers/what-is-digital-twin-technology",
     "Defines product, data, system and infrastructure twins; states McKinsey analysis of ~60% annual growth to USD 73.5bn by 2027 and that 70% of large-enterprise C-suite technology executives are exploring or investing. Analyst estimate, not audited market data."),
    ([2], "McKinsey & Company (2022). Digital twins: The art of the possible in product development and beyond (28 April 2022).",
     "https://www.mckinsey.com/capabilities/operations/our-insights/digital-twins-the-art-of-the-possible-in-product-development-and-beyond",
     "Source of the widely quoted upper-bound benefits: revenue up to +10%, time to market up to -50%, product quality up to +25%; also a European market estimate of about EUR 7bn by 2025 with 30-45% annual growth. Figures are McKinsey estimates from adopter experience, not a controlled study."),
    ([3], "McKinsey & Company (2022). Digital twins: From one twin to the enterprise metaverse (10 October 2022).",
     "https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/digital-twins-from-one-twin-to-the-enterprise-metaverse",
     "Anonymised cases: a chemical plant raised output in one year by an amount equivalent to adding a new line; an automotive OEM reported 5-10% higher contribution margins on parts using parts twins. Client examples, not independently audited."),
    ([4], "MarketsandMarkets (2022). Digital Twin Market worth USD 73.5 billion by 2027 (press release, 18 July 2022, via GlobeNewswire).",
     "https://www.globenewswire.com/news-release/2022/07/18/2480967/0/en/Digital-Twin-Market-worth-73-5-billi-on-by-2027-Exclusive-Report-by-MarketsandMarkets.html",
     "Forecast of USD 6.9bn in 2022 to USD 73.5bn in 2027 at 60.6% CAGR; predictive maintenance largest application; SME segment fastest CAGR. Vendor-analyst forecast; methodology behind paywall."),
    ([5], "Grand View Research (2025). Digital Twin Market Size To Reach USD 328.51 Billion By 2033 (press release, December 2025).",
     "https://www.grandviewresearch.com/press-release/global-digital-twin-market",
     "Forecast of USD 328.51bn by 2033 at 31.1% CAGR over 2026-2033; on-premise and large enterprises held the largest 2025 revenue shares; North America 31.3% in 2025. Vendor-analyst forecast."),
    ([6], "Gartner (2025). Eye on Innovation Award Insights: Advanced Manufacturing (G00820745).",
     "https://emt.gartnerweb.com/ngw/globalassets/en/information-technology/documents/insights/2024-eoi-manufacturing-insights.pdf",
     "Reports that 78% of manufacturing respondents to the 2025 Gartner CIO and Technology Executive Survey had invested or planned to invest in digital twins, while 43% of innovation finalists/winners used them versus 23% of all submissions. Analyst survey plus award-submission sample."),
    ([7], "Gartner (2024). Manufacturing: Emerging Technology Priorities and Progress by Use Case (G00805565, 6 February 2024).",
     "https://emt.gartnerweb.com/ngw/globalassets/en/doc/documents/805565-manufacturing-emerging-technology-priorities-and-progress-by-use-case.pdf",
     "Among manufacturing leaders, 64% rated digital thread or digital twin for product and service innovation very important; 22% fully deployed, 29% deploying, 32% within two years, 12% after two years, 5% no interest. Survey based on the 2023 Gartner business-outcomes study."),
    ([8], "Gartner (2024). Top Strategic Technology Trends in Industrial Manufacturing for 2024.",
     "https://emt.gartnerweb.com/ngw/globalassets/en/doc/documents/804907-top-strategic-technology-trends-in-industrial-manufacturing-for-2024.pdf",
     "Places industrial metaverse, digital thread and application-lifecycle management in the industrial technology context; includes a prediction that 70% of makers of complex regulated products will move to integrated ALM platforms by 2026, up from under 40% in 2023. Analyst prediction, adjacent to digital twins."),
    ([9], "Deloitte (2024). Industry 4.0 and the digital twin (white paper).",
     "https://www.deloitte.com/content/dam/insights/articles/2024/3/833_industry4-0_digital-twin-technology/dup-industry-4.0-digital-twin-technology.pdf.coredownload.pdf",
     "Explains the twin as a live, data-linked representation supporting speed to market, quality and cost outcomes; qualitative rather than a numeric benchmark. Analyst white paper."),
    ([10], "Deloitte (2025). Smart manufacturing survey results: Navigating Challenges to Implementation (press release).",
     "https://www.deloitte.com/us/en/about/press-room/deloitte-2025-smart-manufacturing-survey.html",
     "Respondents reported up to +20% production output, +20% employee productivity and +15% unlocked capacity; 78% investing in automation and 65% ranked operational risk first or second. Smart-manufacturing survey, not digital-twin-specific."),
    ([11], "Boston Consulting Group (2025). The Transformative Impact of the Industrial Metaverse.",
     "https://media-publications.bcg.com/The-Transformative-Impact-of-the-Industrial-Metaverse.pdf",
     "Reports BCG-cited outcomes of +30% planning efficiency, -40% quality costs using synthetic data, -25% conversion costs via cognitive robotics and +21% productivity from GenAI; cites BMW at 30% process efficiency. Analyst compilation; not independently audited."),
    ([12], "Boston Consulting Group (2025). Unlocking the Value Potential of AI in Manufacturing (30 June 2025).",
     "https://www.bcg.com/assets/2025/executive-perspectives-unlocking-the-value-of-ai-in-manufacturing-30june.pdf",
     "Argues that success depends on algorithms (10%), IT/OT infrastructure (20%) and people foundations (70%); useful for sequencing twin investment. Analyst perspective, no audited ROI figures."),
    ([13], "World Economic Forum (2025). Global Lighthouse Network: Mindset Shifts Driving Impact.",
     "https://reports.weforum.org/docs/WEF_Global_Lighthouse_Network_2025.pdf",
     "189 sites, 1,000+ use cases, 2,000+ metrics; sites following the playbook achieved 2-3x ROI over three years and 4-5x over five; newest cohorts transformed in 10-20 months, 25-50% faster than earlier cohorts; average improvements above 50% in conversion cost, cycle time and defects. Curated self-reported site metrics assessed with McKinsey, not a random sample and not twin-only."),
    ([14], "World Economic Forum (2025/26). Global Lighthouse Network case: ACG Packaging Materials, Shirwal, India.",
     "https://initiatives.weforum.org/global-lighthouse-network/case-study-details/acg-packaging-materials---shirwal---productivity/aJYTG000000181x4AA",
     "Pharma packaging site deployed 30+ digital use cases; lead times -40%, raw material costs -20%, defects -71%, energy -31%, on-time delivery in full +34%. WEF-assessed site metrics spanning IIoT, AI and twins, not an isolated twin-only effect."),
    ([15], "World Economic Forum. Global Lighthouse Network case: Schneider Electric, Wuxi, China.",
     "https://initiatives.weforum.org/global-lighthouse-network/case-study-details/schneider-electric---wuxi/aJY68000000Kz2nGAC",
     "High-mix low-volume site rebuilt its value chain with flexible automation, predictive analytics and a digital twin for hybrid production. Qualitative WEF case page; numeric outcomes are in the GLN report [13]."),
    ([16], "World Economic Forum. Global Lighthouse Network case: Siemens, Erlangen, Germany.",
     "https://initiatives.weforum.org/global-lighthouse-network/case-study-details/siemens---erlangen/aJYTG0000000Lin4AE",
     "Mid-volume high-mix electronics site used 100+ AI algorithms and extensive digital twins on a modular IT architecture; reported labour-productivity improvement of 69%. WEF-assessed but site-reported; whole-programme effect, not twin-only."),
    ([17], "CIMdata (2003). The Benefits of Digital Manufacturing (results released by DELMIA/Dassault Systèmes, 31 March 2003).",
     "https://www.3ds.com/newsroom/press-releases/cimdata-roi-study-delmia-solutions-reinforces-digital-manufacturing-benefits",
     "Third-party study of DELMIA users reported annual returns of five to ten times annual investment, time to market -30%, design changes -65%, planning time -40%, throughput +15% and production cost -13%. Historically important but 2003 data and released by the vendor; do not use as a 2024-2027 benchmark."),
    ([18], "NVIDIA (2025). Pegatron scales factory operations with visual AI agents and digital twins (customer story).",
     "https://www.nvidia.com/en-us/case-studies/pegatron-scales-factory-operations-with-visual-ai-digital-twins.md",
     "PEGAVERSE virtual factories; reported 40% decrease in new-factory construction time (described as expected), 7% lower labour cost per assembly line and 67% lower defect rate; Kinsus root-cause accuracy 76% to near 95%. Vendor/customer-authored claims."),
    ([19], "NVIDIA (2025). Foxconn develops physical-AI-enabled smart factories with digital twins (customer story).",
     "https://www.nvidia.com/en-sg/case-studies/foxconn-develops-physical-ai-enabled-smart-factories-with-digital-twins/",
     "OpenUSD factory twins; up to 150x faster CFD simulations and a company statement that factory setup and planning time could be cut by about 50%. Vendor/customer-authored claims, partly forward-looking."),
    ([20], "Siemens Digital Industries Software. KS Industry Solutions: increase throughput 15 percent and improve efficiency 10 to 20 percent (customer story).",
     "https://resources.sw.siemens.com/en-US/case-study-ks-industry-solutions/",
     "Simulation partner reports +15% throughput and +10-20% efficiency for clients using full-factory twins. Vendor-hosted case; no audited baseline disclosed."),
    ([21], "Siemens Digital Industries Software. WP Performance Systems: leading automotive parts manufacturer redesigns assembly facility (customer story).",
     "https://resources.sw.siemens.com/en-US/case-study-wp-performance-systems/",
     "Automotive suspension and radiator supplier: work-in-process -60%, overtime -85% (equivalent to 5.2 full-time workers), output +40% in a U-shaped flow after a twin-based material-flow study completed in under three months. Vendor-hosted case with unusually concrete operational figures."),
    ([22], "Siemens (2025). AI-powered Nanjing facility named WEF Global Lighthouse Factory (press release).",
     "https://press.siemens.com/global/en/pressrelease/siemens-ai-powered-nanjing-facility-named-world-economic-forum-global-lighthouse",
     "Compared with 2022, by 2024 lead times were -78%, time to market -33%, productivity +14%, field failures -46% and direct plus energy-related carbon -28%. Company press release referencing WEF recognition; whole-factory programme."),
    ([23], "PTC (n.d.). Aish Technologies uses Windchill PLM to improve efficiency (customer story).",
     "https://www.ptc.com/en/case-studies/aish-technology-uses-windchill-plm-improving-efficiency",
     "Defence-electronics supplier improved connectivity and change management through a digital thread. Qualitative vendor-hosted case; no numeric outcome in the public page."),
    ([24], "Ansys (2023). HSD Mechatronics case study: virtual sensors with Ansys Twin Builder.",
     "https://ansys.synopsys.com/content/dam/amp/2023/august/blog-article-requests/hsd-mechatronics-case-study/hsd-mechatronics-case-study.pdf",
     "Machine-tool builder uses a physics-based twin with virtual sensors to extend physical sensing and reduce digitalisation cost. Qualitative vendor case; no audited financial result."),
    ([25], "Dassault Systèmes (2021). DELMIA Faurecia case study.",
     "https://www.3ds.com/sites/default/files/2021-04/delmia-faurecia-case-study.pdf",
     "Automotive components supplier used virtual production engineering to reduce in-factory ramp-up cost and improve cross-site communication; a six-month phase was described. Qualitative vendor-hosted case."),
    ([26], "Dassault Systèmes (2025). Transforming fill and finish in biopharma with virtual twins (white paper).",
     "https://www.3ds.com/assets/invest/2025-10/cs-transforming-fill-and-finish-in-biopharma-with-virtual-twins-whitepaper-en.pdf",
     "Describes virtual twins for aseptic fill-finish commissioning and changeover in pharma packaging. Vendor white paper; claims not independently audited."),
    ([27], "Dassault Systèmes. ETRIA: virtual twin manufacturing customer story.",
     "https://www.3ds.com/insights/customer-stories/etria-printing-equipment",
     "Printing-equipment maker simulates altered production lines in a cloud virtual twin and plans closed-loop feedback from operations. Qualitative vendor case; no numeric ROI disclosed."),
    ([28], "Microsoft (2026). Yara increases productivity, plant uptime and safety with a digital twin on Azure (customer story, 14 April 2026).",
     "https://www.microsoft.com/en/customers/story/26373-yara-international-azure",
     "Kongsberg Kognitwin on Azure: up to 70% faster shutdown resolution, 60% fewer field trips and 50% higher efficiency in specific engineering tasks. Vendor/customer-authored; \"up to\" and task-specific qualifiers apply."),
    ([29], "AWS (n.d.). INVISTA operational transformation with Matterport and AWS IoT TwinMaker.",
     "https://aws.amazon.com/blogs/industries/invistas-operational-transformation-with-matterport-and-aws-iot-twinmaker/",
     "Knowledge retention, remote monitoring and 3D training use case for a chemical intermediates and fibres producer. Qualitative vendor blog; benefits stated without measured percentages."),
    ([30], "Rockwell Automation (n.d.). ECM Technologies cuts install and commissioning time by up to 50% with Emulate3D.",
     "https://www.rockwellautomation.com/en-us/company/news/case-studies/emulate3d-software-cuts-install-commission-time-up-to-50-percent.html",
     "Automotive heat-treatment line: virtual commissioning cut commissioning time by up to 50% and removed months from the critical path. Vendor-hosted case with \"up to\" qualifier."),
    ([31], "Bosch Digital Twin Industries (n.d.). Revolutionizing electric oil pump manufacturing (case study).",
     "https://www.bosch-digital-twin-industries.com/case-studies/electric-oil-pump/",
     "Twin used for root-cause analysis, functional-test reduction and early warranty-risk detection in EV component supply. Qualitative vendor case; no numeric result stated in the public page."),
    ([32], "Hewlett Packard Enterprise (n.d.). Bosch Digital Twin Industries: achieving peak industrial efficiency (customer case).",
     "https://www.hpe.com/us/en/customer-case-studies/documents/bosch-digital-twin-industries.html",
     "Edge-AI asset performance management combined with twins for predictive maintenance and energy optimisation. Vendor/vendor partner case; directional claims only."),
    ([33], "ABB (2025). Digital twin accelerates automated steering wheel manufacturing at ZF LIFETEC.",
     "https://www.abb.com/global/en/news/140525/cstmr-digital-twin-accelerates-automated-steering-wheel-manufacturing-at-zf-lifetec",
     "Twin-supported automation for steering-wheel production in the automotive components vertical. Vendor news item; no audited performance figure in the public page."),
    ([34], "Honeywell (n.d.). Borealis process digital twin customer story.",
     "https://www.honeywell.com/us/en/insights/customer-stories/borealis",
     "Process twin used to predict maintenance needs and detect issues early in polymers production. Vendor/customer-authored; no quantified benefit in the public page."),
    ([35], "IBM (n.d.). British Sugar customer story.",
     "https://www.ibm.com/case-studies/british-sugar",
     "Food-process twin on Azure: 10% lower raw-material purification cost, 20% faster decision making and an expected 50% reduction in new-operator ramp-up time. Vendor/customer-authored; expected figure explicitly forward-looking."),
    ([36], "Autodesk (n.d.). VisiConsult: digital twins in manufacturing (customer story).",
     "https://www.autodesk.com/customer-stories/visiconsult-digital-twins-in-manufacturing-story",
     "PLM and 3D-model-led digital transformation for an industrial X-ray equipment maker; reduction in time to market described qualitatively. Vendor-hosted case."),
    ([37], "SmartSkin Technologies (2025). Vial crack and chip damage reduced by 70% (customer case).",
     "https://smartskintech.com/case-studies/vial-crack-chip-damage-reduced",
     "Unnamed global pharma manufacturer reduced vial chip and crack losses by 70% using digital container twins. Vendor claim with anonymous customer; no audit report linked."),
    ([38], "Drug Development Technology. Gerresheimer and Merck KGaA transform primary packaging into digital twins.",
     "https://drug-dev.com/gerresheimer-merck-kgaa-transform-primary-packaging-into-digital-twins/",
     "Trade-press report on container twins for pharma primary packaging. Secondary reporting of a supplier initiative; no independently verified metrics."),
    ([39], "AI for Manufacturing. Digital twins help Polpharma maintain quality (case note).",
     "https://aiformanufacturing.org/case-studies/digital-twins-help-polpharma-maintain-quality",
     "Secondary aggregator case note on pharma quality and maintenance time. Not a primary vendor or audited source; used only as a watchlist item."),
    ([40], "Wynn, M. G., & Irizar, J. (2023). Digital Twin Applications in Manufacturing Industry: A Case Study from a German Multi-National. Future Internet, 15(9), art. 282.",
     "https://www.mdpi.com/1999-5903/15/9/282/pdf",
     "Peer-reviewed case study of twin deployment in a multinational manufacturer; reports tangible improvements but emphasises that benefits depend on process fit and data quality. Academic, open access."),
    ([41], "D'Amico, R. D., Addepalli, S., & Erkoyuncu, J. A. (2023). Industrial Insights on Digital Twins in Manufacturing: Application Landscape, Current Practices, and Future Needs. Big Data and Cognitive Computing, 7(3), 126.",
     "https://www.mdpi.com/2504-2289/7/3/126/pdf",
     "Peer-reviewed survey of application landscape and practice; documents that most published evidence is descriptive and that standardised benefit measurement is weak. Academic, open access."),
    ([42], "Verification and validation of digital twins: a systematic literature review for manufacturing applications (2024). International Journal of Production Research.",
     "https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2357741",
     "Peer-reviewed systematic review identifying absent agreement on verification and validation objectives as a barrier to trusted twins in manufacturing. Academic; method-focused, no ROI figures."),
    ([43], "Mon, B. F., Hayajneh, M., Abu Ali, N., Ullah, F., Ullah, H., & Alkobaisi, S. (2025). Digital Twins in the IIoT: Current Practices and Future Directions Toward Industry 5.0. Computers, Materials & Continua, 83(3), 3675-3712.",
     "https://www.sciopen.com/local/article_pdf/10.32604/cmc.2025.061411.pdf",
     "Peer-reviewed review citing (via secondary sources) that more than 40% of large companies will adopt twins by 2027 and that the industry was valued at USD 8bn in 2022 with ~25% CAGR over 2023-2032; such figures are inherited from other forecasters, not this study's own estimates."),
    ([44], "NIST (n.d.). Digital twins: definitions and state of the art.",
     "https://www.nist.gov/digital-twins/definitions-and-state-art",
     "Public standardisation context; notes that a clear definition and real-time bidirectional exchange are prerequisites for comparable implementations. Government technical source."),
    ([45], "ISO (2021). ISO 23247-1:2021 Automation systems and integration — Digital twin framework for manufacturing — Part 1: Overview and general principles.",
     "https://www.iso.org/standard/75066.html",
     "International standard giving manufacturing twin framework requirements and principles; useful as a vendor-neutral architecture reference. Standards body source; full text paywalled."),
]
for num, title, url, ann in bib:
    body.append(P("[" + str(num[0]) + "] " + title, SMALL))
    body.append(P(url, st("url", fontSize=6.8, leading=9.2, textColor=BLUE, spaceAfter=1)))
    body.append(P("Annotation: " + ann, SMALL))
    body.append(Spacer(1, 2))

body.append(PageBreak())

# ---- appendices ----
body.append(P("Appendix A — Source availability and verification note", H1))
body.append(P("<b>Availability method.</b> Each reference URL was retrieved through a public page extractor; content "
              "was read where retrieval succeeded. A separate curl status check recorded HTTP 200 for most "
              "government, analyst-PDF, WEF, vendor-case and academic PDF sources. Some publishers returned 403 to "
              "curl while the same URL was retrievable through the page extractor; those were retained and are not "
              "claimed to have returned 200 to the raw check. One candidate source (SAP Smart Press Shop) returned "
              "HTTP 404 from origin and was removed from the bibliography."))
body.append(P("<b>Verification limits.</b> Paywalled analyst reports were not opened; only their public press "
              "releases or publicly hosted Gartner documents were used. Figures quoted from those public pages are "
              "attributed to the issuing organisation and year. Where a case metric is vendor-authored, the "
              "annotation says so. No figure in this report is presented as independently audited unless the source "
              "itself makes that claim and the method is described."))
body.append(P("<b>Financial attribution.</b> Every monetary or percentage figure in the body is tied to a numbered "
              "reference and a named source with year. Derived values (mid-scale spend envelope, ROI bands, "
              "compatibility judgements, checklist scoring) are explicitly labelled Hermes (2026) estimates or "
              "planning constructs."))
body.append(P("Appendix B — Deliverable mapping and compliance statement", H1))
appx = [
    [cell("<b>Requirement</b>", True), cell("<b>Where addressed</b>", True)],
    [cell("18-22 page research PDF"), cell("Page count verified after generation; see final report metadata")],
    [cell("20+ vendor case studies"), cell("Section 9: 25 cases, 25 rows")],
    [cell("Analyst forecasts 2023-2025"), cell("Section 3 and refs [1]-[12]: Gartner, McKinsey, BCG, Deloitte")],
    [cell("Academic publications"), cell("Refs [40]-[43]; discussion in sections 3, 5 and 12")],
    [cell("Three verticals"), cell("Sections 6 (automotive components), 7 (pharma packaging), 8 (consumer electronics assembly)")],
    [cell("Mid-scale 2027 spend estimate"), cell("Section 4: USD 3-8bn envelope, central ~USD 5bn, derived and labelled estimate")],
    [cell("Cloud / on-premise / hybrid matrix"), cell("Section 5: 14-row compatibility matrix")],
    [cell("Tiered ROI benchmark table"), cell("Section 11: conservative / moderate / aggressive with source-year attribution")],
    [cell("One-page pilot-readiness checklist"), cell("Section 13, single page")],
    [cell("30+ annotated references"), cell("Section 15: 45 numbered sources with full URLs and annotations")],
    [cell("Vendor vs audited separation"), cell("Sections 10 and 11; evidence labels in section 2")],
    [cell("No vendor above 20% of cases"), cell("Section 9 concentration note: largest share 16%")],
    [cell("IDs on cover"), cell("Cover page: bounty cmx1oaxnd00nikc2ppocf7jmv; order cmx1ohtf400o6kc2p0x0mmffp")],
    [cell("Statement"), cell("This deliverable was generated locally. No submission to Bountix, no social posting and no spend were performed.")],
]
body.append(table(appx, [58*mm, 108*mm]))

# ---------------------------------------------------------------- build -----
class OutlinedDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, **kw)
        self._bm = 0

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in ("H1",):
            self._bm += 1

    def handle_pageBegin(self):
        super().handle_pageBegin()
        self._pageNb = self.page

def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 6.8)
    canvas.setFillColor(GREY)
    canvas.drawString(18*mm, 12*mm,
                      "Digital Twin Integration in Mid-Scale Manufacturing — Bountix research deliverable — 29 Nov 2026")
    canvas.drawRightString(PAGE_W-18*mm, 12*mm, "Page %d" % doc.page)
    canvas.restoreState()

doc = OutlinedDoc(OUT, pagesize=A4,
                  leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm,
                  title="Digital Twin Integration in Mid-Scale Manufacturing Facilities",
                  author="Bountix research delivery")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=on_page)])
doc.build(cover + body)
print("built", OUT)
