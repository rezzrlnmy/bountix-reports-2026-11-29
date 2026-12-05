#!/usr/bin/env python3
"""Build the Bountix research report for bounty cmxahvx7g00coo30xkkbp6na0.

Predictive maintenance IoT in mid-sized manufacturing: adoption drivers and ROI
challenges. A4, 7 pages, 12 numbered references.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxahvx7g00coo30xkkbp6na0.pdf"

NAVY = HexColor("#12314f")
TEAL = HexColor("#0f6b6b")
SAND = HexColor("#f2ede4")
LIGHT = HexColor("#eef3f7")
GREY = HexColor("#4a5560")
LINE = HexColor("#b9c4cc")

ss = getSampleStyleSheet()
body = ParagraphStyle(
    "body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.0, leading=11.9,
    alignment=4, spaceAfter=5.0, textColor=HexColor("#1b2430"),
)
small = ParagraphStyle("small", parent=body, fontSize=7.8, leading=10.2, textColor=GREY,
                      alignment=4, spaceAfter=4)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14.5,
                   leading=17.5, textColor=NAVY, spaceBefore=11, spaceAfter=5, keepWithNext=1)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.8,
                   leading=13.5, textColor=TEAL, spaceBefore=8, spaceAfter=3.5, keepWithNext=1)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3.0)
ref = ParagraphStyle("ref", parent=body, fontSize=7.9, leading=10.3, alignment=4,
                    leftIndent=14, firstLineIndent=-14, spaceAfter=3.4)
cap = ParagraphStyle("cap", parent=small, fontSize=7.5, leading=9.8, spaceBefore=2, spaceAfter=7)
title = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=20.5,
                      leading=24.5, textColor=white, alignment=0, spaceAfter=0)
subtitle = ParagraphStyle("subtitle", parent=body, fontSize=11.2, leading=14.4,
                         textColor=HexColor("#dfe8ee"), alignment=0, spaceAfter=0)
meta = ParagraphStyle("meta", parent=body, fontSize=8.4, leading=11.6, alignment=0,
                     textColor=HexColor("#26313c"), spaceAfter=2.4)
callout_t = ParagraphStyle("ct", parent=body, fontName="Helvetica-Bold", fontSize=9.6,
                          leading=12.4, textColor=NAVY, alignment=0, spaceAfter=2)
callout_b = ParagraphStyle("cb", parent=body, fontSize=9.0, leading=11.9, alignment=0,
                          spaceAfter=0, textColor=HexColor("#1b2430"))
th = ParagraphStyle("th", parent=body, fontSize=7.6, leading=9.6, textColor=white,
                   alignment=0, spaceAfter=0)
td = ParagraphStyle("td", parent=body, fontSize=7.6, leading=9.6, alignment=0, spaceAfter=0)


def p(t, s=body):
    return Paragraph(t, s)


def b(t):
    return Paragraph(t, bullet, bulletText="\u2022")


def table(header, rows, widths, zebra=True):
    data = [[Paragraph(h, th) for h in header]]
    for r in rows:
        data.append([Paragraph(str(c), td) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(st))
    return [Spacer(1, 4), t, Spacer(1, 6)]


def callout(title_text, text):
    inner = [Paragraph(title_text, callout_t), Paragraph(text, callout_b)]
    t = Table([[inner]], colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.9, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([Spacer(1, 4), t, Spacer(1, 8)])


def on_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(LINE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 15 * mm, 192 * mm, 15 * mm)
    canv.setFont("Helvetica", 7.0)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 11 * mm,
                   "Predictive maintenance IoT in mid-sized manufacturing | Bountix report | 5 December 2026")
    canv.drawRightString(192 * mm, 11 * mm, "Page %d" % doc.page)
    canv.restoreState()


story = []

# ---------------------------------------------------------------- cover block
story.append(Table(
    [[[
        Paragraph("Research Report", ParagraphStyle(
            "kick", parent=meta, fontName="Helvetica-Bold", fontSize=8.2, leading=10,
            textColor=HexColor("#9fc7c4"), alignment=0, spaceAfter=3)),
        Paragraph("Adoption Drivers and ROI Challenges of Predictive Maintenance IoT "
                  "in Mid-Sized Manufacturing Enterprises", title),
        Paragraph("What the evidence supports, where the business case breaks, and how to "
                  "stage a deployment that survives scrutiny", subtitle),
    ]]],
    colWidths=[174 * mm],
))
story[-1].setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), NAVY),
    ("LEFTPADDING", (0, 0), (-1, -1), 11),
    ("RIGHTPADDING", (0, 0), (-1, -1), 11),
    ("TOPPADDING", (0, 0), (-1, -1), 12),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
]))
story.append(Spacer(1, 7))

story.append(p(
    "<b>Prepared for:</b> Bountix research report (bounty cmxahvx7g00coo30xkkbp6na0). "
    "<b>Date:</b> 5 December 2026. <b>Scope:</b> predictive maintenance Internet of Things "
    "(PdM-IoT) in mid-sized manufacturing firms, defined here as plants without a dedicated "
    "central reliability or data science function. <b>Review window:</b> 2015-2025, weighted to "
    "2023-2025. <b>Method:</b> rapid, purposive review of peer-reviewed systematic reviews, a "
    "published SME expert survey, two industry adoption datasets and vendor case material. "
    "<b>Citation style:</b> bracketed numbers keyed to Section 9. Figures are attributed to a "
    "named source; ranges from multiple sources are presented as ranges, not as a consensus "
    "point. Illustrative cost figures are labelled <i>author-constructed estimate</i> and are "
    "not survey findings.", meta))

# ---------------------------------------------------------------- 1 exec summary
story.append(p("1. Executive summary", h1))
story.append(p(
    "Predictive maintenance IoT is a mature technology with a stubborn adoption problem. "
    "Market and industry datasets put deployment in the minority even though the underlying "
    "sensors, connectivity and analytics are commodity items. IoT Analytics reports that 38% of "
    "manufacturers had deployed predictive AI in at least one facility by 2025, up from 22% in "
    "2022, with another 31% in active pilots; Deloitte's 2025 survey of 600 US manufacturing "
    "executives found 46% using industrial IoT, yet also rated maintenance among the weakest "
    "areas of organisational maturity [2][3]. A survey of process plants found that only one in "
    "five uses AI to predict failures [5], and a European survey of 103 invited SMEs received "
    "26 responses in which high implementation cost, missing in-house expertise and limited "
    "knowledge of predictive technologies were the stated barriers [6]. The result is a sector "
    "where the capability is available and the business case is often asserted rather than "
    "demonstrated."))

story.append(p(
    "The benefit evidence is real but conditional. The most frequently cited claim is that "
    "condition-based and predictive monitoring can cut unplanned downtime by up to 50%, with "
    "the same work estimating more than $360 billion a year in improved equipment maintenance "
    "by 2025 [1]. Industry benchmarks commonly used in business cases report 18-25% lower "
    "maintenance costs against a preventive baseline and 30-50% less unplanned downtime; a "
    "systematic review reports savings of up to 27.05% versus preventive maintenance and "
    "63.43% versus corrective (run-to-failure) maintenance, while explicitly noting that "
    "methodologies for measuring PdM return on investment remain fragmented [7][8]. These are "
    "ranges produced under different baselines, asset mixes and maturity levels. They justify "
    "a pilot, not a multi-year central investment."))

story.append(p(
    "The ROI challenge is structural rather than technical. Four mechanisms account for most "
    "disappointments. First, attribution: the benefit is an avoided failure, so the counterfactual "
    "is unobserved and the plant can only estimate it, often with a conservative assumption that "
    "overstates or understates the true saving [9][10]. Second, total cost of ownership: sensors, "
    "edge gateways, connectivity, platform licensing, integration with existing SCADA/MES/CMMS "
    "and the internal time to retro-fit legacy machines are usually modelled separately and then "
    "added late, which pushes payback beyond the horizon used in the approval case. Third, data "
    "readiness: a European SME study found that 67% of companies did not analyse data in real "
    "time and 40% typically analysed data only after an incident [11]. Fourth, benefit horizon: "
    "avoided failures accrue over months, while sensor and integration costs are incurred up "
    "front, so a two-year appraisal window can conclude that a working system did not pay."))

story.append(p(
    "The practical implication is a staged, evidence-gated approach. Start with a bounded asset "
    "class and a baseline, instrument to a defined data-quality standard, prove one or two "
    "failure modes, and only then extend. Require vendors to state baseline, scope, false-alert "
    "handling and exit terms. Fund the integration and the reliability engineer, not only the "
    "dashboard. Measure availability, unplanned downtime hours, maintenance cost per asset and "
    "work-order mix, and report them against a pre-agreed baseline. Section 4 sets out an "
    "illustrative cost stack; Section 6 sets out stage gates."))

story.append(callout(
    "Bottom line",
    "PdM-IoT is worth adopting for well-instrumented, high-consequence assets in mid-sized "
    "manufacturing, but not on the strength of vendor ROI claims. The defensible case is a "
    "narrow pilot with a measured baseline, a total-cost model that includes integration and "
    "internal labour, and a decision rule agreed before data collection starts."))

# ---------------------------------------------------------------- 2 adoption
story.append(p("2. Why adoption is slower than the technology", h1))
story.append(p(
    "Three drivers pull adoption forward. The first is the cost of unplanned downtime: where a "
    "line stoppage is expensive relative to the cost of monitoring, the business case is "
    "obvious even before any model is trained. McKinsey Global Institute estimated that using "
    "real-time data to predict and prevent breakdowns can reduce downtime by 50% and that "
    "improved equipment maintenance represented more than $360 billion a year in 2025 [1]. "
    "The second is the falling cost of sensing and edge computing, which has moved PdM from "
    "a bespoke engineering project to a configurable one. The third is the availability of "
    "production data: most plants already log process variables, so the marginal sensor cost "
    "is often the smallest part of the project."))

story.append(p(
    "The barriers are equally clear and mostly organisational rather than algorithmic. Data "
    "quality and coverage dominate: a study of 15 SMEs in the automotive supply chain found "
    "that although many firms captured real-time data, 67% did not analyse it in real time, "
    "40% typically analysed data only after an incident, and only 20% had comprehensive "
    "real-time data across production [11]. A second barrier is legacy equipment: machines "
    "without native IoT interfaces need retro-fit sensing, gateway and network work that is "
    "often underestimated, and older assets may have no historical data at all, which removes "
    "the baseline needed to train or validate a model. A third is skills: the same expert survey "
    "identified training gaps in digital technologies as the tightest consensus barrier, with "
    "77.8% of respondents assigning high severity, while unclear return on investment and high "
    "initial cost were each selected by 61.5% as decisive barriers [12]. A fourth is the "
    "managerial one: without a reliability owner, PdM data becomes another dashboard that "
    "nobody acts on."))

story.append(p(
    "Table 1 summarises the adoption picture and separates evidence of intent from evidence of "
    "use. The distinction matters for procurement: pilot approval is the most common form of "
    "adoption, and a pilot that is not resourced to production is not a deployment.", small))

story.append(p("Table 1. Adoption evidence, separated by stage of maturity.", cap))
story.extend(table(
    ["Evidence", "Figure", "What it does and does not show"],
    [
        ["IoT Analytics, manufacturers deploying predictive AI in at least one facility, 2022-2025",
         "22% (2022) to 38% (2025); 31% in active pilots",
         "Shows widening deployment and a large pilot population. Does not show production-scale value or asset coverage."],
        ["Deloitte 2025 Smart Manufacturing and Operations Survey, 600 US manufacturing executives (Aug-Sep 2024)",
         "46% using industrial IoT; maintenance rated among the lowest-maturity functions",
         "Shows IIoT is common but that maintenance capability lags. Executive perceptions, not audited operations."],
        ["IoT Analytics process-plant survey, reported in industry coverage",
         "About one in five process plants uses AI to predict failures",
         "Suggests a lower adoption base in process industries. Secondary reporting of a survey not inspected directly."],
        ["DETECTA 2.0, 15 automotive SMEs",
         "67% do not analyse data in real time; 40% analyse only after an incident; 20% have comprehensive real-time data",
         "Shows the data-analysis gap behind the deployment gap. Small, single-supply-chain sample."],
        ["EU Digital Technologies 4.0 project, 103 SMEs invited across five countries, 26 responses",
         "Main barriers: high implementation cost, lack of in-house expertise, limited knowledge of predictive technologies",
         "Shows the stated barrier set. Self-selected respondents; 25% response rate."],
        ["MaintainX 2025 State of Industrial Maintenance, 1,320 maintenance leaders, US and Canada",
         "27% actively employed predictive maintenance, against 30% the previous year",
         "Shows flat, not rising, adoption. Self-reported facility practices."],
    ],
    [52 * mm, 44 * mm, 78 * mm],
))
story.append(p("Table 1 draws on sources [2][3][5][6][11][12].", cap))

# ---------------------------------------------------------------- 3 ROI
story.append(p("3. What the ROI case actually claims", h1))
story.append(p(
    "Business cases for PdM-IoT tend to bundle four benefit streams: avoided unplanned "
    "downtime, lower maintenance cost, extended asset life and improved quality or throughput. "
    "They differ in how directly each is measured. Downtime and maintenance cost are observable "
    "in work-order and production records. Asset-life extension is inferred from failure and "
    "replacement intervals. Quality and throughput gains are usually the largest in total but "
    "the hardest to attribute to monitoring rather than to concurrent operational improvements."))

story.append(p(
    "The commonly quoted ranges should be read as conditional. McKinsey's 2015 analysis is a "
    "modelling exercise about potential value, not a measured average across firms [1]. "
    "Systematic-review evidence reports savings of up to 27.05% against preventive maintenance "
    "and 63.43% against corrective maintenance, with the authors noting that ROI measurement "
    "methodologies remain inconsistent [7]. A 2026 synthesis of ROI guidance repeats the "
    "18-25% maintenance-cost and 30-50% downtime ranges and adds 10:1 to 30:1 returns within "
    "12-18 months, but the wider return figure is an industry synthesis rather than a controlled "
    "comparison [8]. A vendor case study reports a $515,000 first-year investment, a 14-month "
    "payback and 308% five-year return on a 750,000 sq ft automotive parts facility [13]; that "
    "is useful for cost structure and not for estimating a peer group."))

story.append(p(
    "Two further cautions are necessary. First, the baseline determines the answer: savings "
    "against a well-run preventive programme are much smaller than against run-to-failure. The "
    "63.43% figure is therefore not transferable to a plant that already maintains to schedule. "
    "Second, benefit timing is asymmetric. Capital and integration costs land in year one; "
    "avoided failures accumulate as failures occur, which for reliable equipment may be rare "
    "in any given year. An appraisal that assumes a failure every 18 months will produce a "
    "much stronger case than one that uses the plant's actual failure frequency."))

story.append(p("Table 2. Benefit ranges, definitions and limits.", cap))
story.extend(table(
    ["Benefit stream", "Common reported range", "Typical baseline", "Main limitation"],
    [
        ["Unplanned downtime reduction",
         "30-50%; up to 50% in potential-value modelling",
         "Reactive or poorly governed preventive maintenance",
         "Depends on failure frequency and downtime cost per hour; rare-failure assets show little measurable effect in a short window"],
        ["Maintenance cost reduction",
         "18-25% versus preventive; up to 40% versus reactive; up to 27.05% in one systematic review",
         "Existing scheduled maintenance programme",
         "Excludes spare-parts and labour effects not captured in the maintenance budget; varies with asset mix"],
        ["Corrective versus preventive savings",
         "Up to 63.43% versus run-to-failure",
         "No condition-based activity",
         "Mostly a re-baselining effect: it measures the move away from failure-driven repair, not the value of prediction per se"],
        ["Asset-life extension",
         "20-40% in industry claims; 20% average in one literature synthesis",
         "Original design life or observed replacement cycle",
         "Hard to observe; often confounded by operating conditions and backlog clearing"],
        ["Quality, throughput and energy",
         "Widely claimed; frequently the largest unquantified stream",
         "Concurrent process or shift changes",
         "Attribution risk is highest; needs a controlled comparison or a defensible counterfactual"],
    ],
    [38 * mm, 45 * mm, 42 * mm, 49 * mm],
))
story.append(p("Sources: [1][7][8][13].", cap))

# ---------------------------------------------------------------- 4 cost
story.append(p("4. Why the calculated ROI often fails", h1))
story.append(p(
    "The second failure is not the benefit model but the cost model. PdM-IoT is a data-system "
    "project with a maintenance objective, and its cost base includes items that are usually "
    "excluded from a sensor-and-software business case. Those items are not exotic: they are "
    "the cost of making legacy data usable. A Chalmers University study of a manufacturer "
    "reporting an 8% maintenance-cost saving and an 11% reduction in lost production illustrates "
    "the pattern: the project proposed a two-year appraisal, but the available data were "
    "insufficient for accurate prediction, and the organisation concluded that a year or more "
    "of data collection and analysis would be needed before the cost-effectiveness question "
    "could be answered [9]."))

story.append(p(
    "An illustrative cost stack makes the omission concrete. Table 3 is an author-constructed "
    "estimate for a mid-sized plant with roughly 120 monitored assets, used to show structure "
    "and relative magnitude, not to price any real deployment. It assumes existing network "
    "coverage, no major MES replacement and a phased three-year rollout."))

story.append(p("Table 3. Illustrative first-year cost stack (author-constructed estimate).", cap))
story.extend(table(
    ["Cost element", "Indicative range", "Why it is routinely understated"],
    [
        ["Condition sensors and edge gateways", "$150,000-$250,000",
         "Only critical assets are usually specified first; spare units, mounting, calibration and enclosures are omitted"],
        ["Retro-fit interfaces for legacy equipment", "$80,000-$200,000",
         "Proprietary or unavailable interfaces require custom hardware and engineering; scope grows with asset age"],
        ["Connectivity and network work", "$30,000-$90,000",
         "Wireless coverage, security segmentation and OT/IT firewall changes are discovered during installation"],
        ["Platform, licences and cloud/edge hosting", "$80,000-$180,000 year one",
         "Per-asset or per-feature licensing scales with coverage; storage and retraining are ongoing"],
        ["Integration with CMMS, ERP or MES", "$100,000-$300,000",
         "Without integration, alerts are not converted into work orders and the benefit stream never starts"],
        ["Internal labour, training and change management", "$60,000-$150,000",
         "Treated as staff time rather than cost; often the largest hidden item and the one most often cut"],
        ["Data remediation and historical back-fill", "$40,000-$120,000",
         "Required when the baseline is missing; can exceed the value of a first-year pilot"],
        ["Indicative first-year total", "Approx. $540,000-$1,290,000",
         "Wide spread reflects asset count, legacy condition and integration scope; midpoint about $900,000"],
    ],
    [50 * mm, 42 * mm, 82 * mm],
))
story.append(p(
    "The table is an estimate, not a survey. Its purpose is to show that a 20-25% maintenance "
    "saving on a plausible base can be smaller than the year-one cost, so payback often lands "
    "beyond 24 months even when the programme works.", small))

story.append(p(
    "Attribution is the third mechanism. To claim a saving, the plant must compare actual "
    "outcomes with a credible counterfactual: what would have happened to that asset without "
    "the intervention. In practice the counterfactual is built from historical failure records, "
    "vendor estimates or a stated assumption. Each introduces error, and the direction is not "
    "obvious. A plant that already fixes failures quickly will show a small avoided-downtime "
    "benefit; a plant with long unplanned outages will show a large one. Neither number is "
    "wrong, but they are not comparable across sites. The fourth mechanism is horizon: "
    "appraisals that stop at 12-24 months systematically understate benefits that accrue after "
    "the pilot ends and overstate the cost of learning."))

# ---------------------------------------------------------------- 5 barriers
story.append(p("5. Integration, data and organisational barriers", h1))
story.append(p(
    "Integration difficulty is the most frequently cited technical barrier. Many plants run a "
    "mix of Modbus, OPC-DA and proprietary SCADA protocols that do not speak modern IP-based "
    "condition-monitoring formats, so middleware or protocol translation is required and "
    "becomes a recurring cost rather than a one-off project. The MDPI review of smart-maintenance "
    "modelling notes that calculating ROI requires quantitative improvement in throughput or "
    "reduction in variability, and that its own SME example produced a 26:1 ROI alongside a "
    "modest 0-3% throughput improvement, illustrating that large financial multiples can "
    "coexist with small operational gains and depend heavily on cost assumptions [10]. The "
    "same review emphasises that such modelling requires extensive data collection, which is "
    "itself a cost and a delay."))

story.append(p(
    "Data quality is the binding constraint in practice. Even where sensors are installed, "
    "the data may be incomplete, inconsistently timestamped, or unattributed to a specific "
    "machine and operating condition. A model trained on one shift, one product family or one "
    "load profile may not transfer. The SME evidence shows the downstream effect: firms that "
    "analyse data only after incidents are already reactive, and adding a predictive layer "
    "without changing the analysis routine changes little [11]. This is why the literature "
    "treats data governance and a named data owner as preconditions rather than as later "
    "optimisation work."))

story.append(p(
    "Organisational barriers are at least as important. Mid-sized plants often lack a dedicated "
    "reliability engineer, so maintenance, operations and IT each hold part of the picture and "
    "no one owns the decision to act on an alert. Vendor dependence compounds this: if the "
    "platform vendor also defines the models and the support, the plant has limited ability to "
    "challenge a result or to switch. Change management matters because predictive maintenance "
    "reduces the visibility of some traditional maintenance work while increasing it in others, "
    "and technicians who are not involved in the design may treat alerts as noise."))

story.append(p(
    "The mitigating pattern in the literature is progressive deployment with human oversight: "
    "start with a small, high-consequence asset class, retain expert review of alerts, publish "
    "alert-performance data internally, and expand only after the operating routine has changed. "
    "Modular or service-based offerings can reduce the upfront capital burden, but they shift "
    "cost into recurring fees and require the same data and integration work."))

# ---------------------------------------------------------------- 6 decision
story.append(p("6. A decision framework for mid-sized adopters", h1))
story.append(p(
    "Six decisions determine whether a PdM-IoT programme produces a usable business case. They "
    "are set out as stage gates because each one can stop the programme cheaply if its evidence "
    "is missing. The gates are deliberately conservative: the point is to avoid committing to "
    "enterprise-wide coverage before the plant can demonstrate that alerts change outcomes."))

story.append(KeepTogether([
    p("Table 4. Stage gates, evidence required and common failure mode.", cap),
] + table(
    ["Gate", "Decision", "Evidence required", "Common failure mode"],
    [
        ["0. Baseline",
         "Is there a measured cost of unplanned downtime and a failure history?",
         "12-24 months of work-order, downtime and production data; cost per downtime hour; asset criticality ranking",
         "No baseline, so every later saving is argued rather than measured"],
        ["1. Scope",
         "Which asset class and failure modes justify monitoring?",
         "Failure-mode review, criticality and cost, data availability per asset, sensor coverage gap",
         "Monitoring everything because it is available, with no link to a failure mode"],
        ["2. Pilot",
         "Do alerts lead to action?",
         "Alert precision and false-alert rate, time to detection, work orders generated and closed, technician time per alert",
         "High alert volume with no process change; the system is ignored"],
        ["3. Validate",
         "Did outcomes change against the baseline?",
         "Same metrics as Gate 0 for the same assets and period; counterfactual and assumptions documented",
         "Attributing general operational improvement to the sensor platform"],
        ["4. Scale",
         "Should the model, the scope or the vendor change?",
         "Unit economics per asset class, TCO including integration and internal labour, exit and data-portability terms",
         "Scaling a pilot that was only workable because of manual intervention"],
        ["5. Operate",
         "Is the programme self-sustaining?",
         "Named owner, data-quality metrics, review cycle, retraining plan, spare and calibration budget",
         "Platform owned by IT, maintenance decisions left unchanged"],
    ],
    [24 * mm, 40 * mm, 66 * mm, 44 * mm],
)))

story.append(p(
    "Three rules support the gates. Define the decision the data will inform before collecting "
    "it. Count the cost of acting, not only the cost of monitoring: an alert with no response "
    "process is a cost. Report the model's error rates internally, including false alerts, "
    "because over-alerting is a common and under-reported cause of abandonment.", body))

# ---------------------------------------------------------------- 7 limitations
story.append(p("7. Limitations of this review and of the evidence", h1))
story.append(p(
    "<b>Evidence base.</b> This is a rapid, purposive review, not a systematic review with dual "
    "screening or a registered protocol. It draws on a small number of systematic and narrative "
    "sources, two industry adoption datasets, one SME expert survey, one SME data study and "
    "vendor and secondary material. Publication bias is likely: positive vendor and consultancy "
    "results are more visible than null or failed pilots. The evidence is weighted to North "
    "America, Europe and a single automotive supply chain, so it says little about other "
    "industrial cultures, energy structures or cost bases.", body))
story.append(p(
    "<b>Measurement.</b> Reported savings depend on baseline, asset mix, failure frequency and "
    "how downtime cost is calculated. Ranges in Table 2 are not directly comparable. No source "
    "in this review reports a controlled, multi-site, pre-registered evaluation of PdM-IoT in "
    "mid-sized firms, which is precisely the population the report addresses. The illustrative "
    "cost stack is an author-constructed estimate and must be replaced with local quotes.", body))
story.append(p(
    "<b>Technical and temporal drift.</b> Sensor, connectivity and analytics costs change "
    "quickly, and vendor model behaviour is not stable across releases. Figures from 2015 "
    "describe potential value under then-current technology; figures from 2025 describe a "
    "different market. Any institutional use should refresh the cost model and re-test the "
    "benefit assumptions.", body))
story.append(p(
    "<b>What this review does not claim.</b> It does not claim that PdM-IoT fails, nor that it "
    "delivers the headline returns. It claims that the evidence supports a conditional, staged "
    "adoption decision and that the weakest part of most business cases is not the sensor or "
    "the algorithm but the absence of a baseline, a total-cost model and an owner for acting "
    "on alerts.", body))

# ---------------------------------------------------------------- 8 conclusion
story.append(p("8. Conclusion", h1))
story.append(p(
    "Predictive maintenance IoT has crossed the threshold from experimental to available, but "
    "not from available to routine. Adoption data show meaningful growth in a minority of "
    "manufacturers, persistent pilot populations, and plants where data are collected but not "
    "analysed until after failure. The benefit ranges are credible under specified conditions: "
    "meaningful against reactive or poorly governed maintenance, smaller against mature "
    "programmes, and largest for high-consequence assets with frequent, high-cost failures.", body))
story.append(p(
    "The ROI challenge is therefore best understood as a measurement and integration challenge. "
    "Firms that succeed are likely to be those that start with a baseline, choose assets where "
    "failure is costly and observable, fund the data and integration work, keep a human in the "
    "loop, and review the decision at each gate rather than at the end of a multi-year contract. "
    "For mid-sized manufacturers without a central reliability function, that discipline matters "
    "more than platform selection.", body))

# ---------------------------------------------------------------- 9 refs
story.append(p("9. References", h1))
refs = [
    "[1] McKinsey Global Institute (2015). <i>The Internet of Things: Mapping the value beyond "
    "the hype</i>. McKinsey & Company. "
    "https://www.mckinsey.org/~/media/mckinsey/industries/technology%20media%20and%20telecommunications/"
    "high%20tech/our%20insights/the%20internet%20of%20things%20the%20value%20of%20digitizing%20the%20physical%20world/"
    "the-internet-of-things-mapping-the-value-beyond-the-hype.pdf (accessed 5 December 2026).",

    "[2] Deloitte (2025). <i>2025 Smart Manufacturing and Operations Survey: Navigating challenges "
    "to implementation</i>. Deloitte Insights. "
    "https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/2025-smart-manufacturing-survey.html "
    "(accessed 5 December 2026).",

    "[3] IoT Analytics (2025). <i>Industrial AI Report 2025</i>, as reported in industry adoption "
    "summaries. Figures for manufacturers deploying predictive AI (38% in 2025, 22% in 2022) and "
    "pilots (31%). "
    "https://iot-analytics.com/ (accessed 5 December 2026); underlying figures retrieved from "
    "https://stealthagents.com/research/ai-predictive-maintenance-statistics-2026 "
    "(accessed 5 December 2026).",

    "[4] IoT Analytics (2024). <i>IoT Use Case Adoption Report 2024</i>: 91.7% of organisations "
    "surveyed have seen ROI from adopted IoT use cases, up 13 percentage points on 2021. "
    "https://iot-analytics.com/top-10-iot-use-cases/ (accessed 5 December 2026).",

    "[5] IoT Analytics, smart maintenance survey, as reported in industry coverage (one in five "
    "process plants uses AI to predict failures; smart maintenance market to reach USD 20.4 "
    "billion by 2032 from USD 8.1 billion in 2025). "
    "https://cfotech.news/story/smart-maintenance-market-set-to-hit-usd-20-4-billion "
    "(accessed 5 December 2026).",

    "[6] European Union, Digital Technologies 4.0 and Green Transition Impacts on Predictive "
    "Maintenance (2025), D3.2-M36 deliverable. Survey of 103 SMEs across five European "
    "countries, 26 responses. "
    "https://lcamp.eu/wp-content/uploads/sites/53/2025/09/D3.2-M36-Digital-Technologies-4.0-and-Green-Transition-Impacts-on-Predictive-Maintenance.pdf "
    "(accessed 5 December 2026).",

    "[7] Systematic review of predictive maintenance practices in the manufacturing sector (2025). "
    "<i>Journal of Manufacturing Systems</i>-indexed systematic review (PRISMA 2020), reporting "
    "savings of up to 27.05% versus preventive and 63.43% versus corrective maintenance and "
    "gaps in ROI methodology. "
    "https://www.sciencedirect.com/science/article/pii/S2667305325000274 (accessed 5 December 2026).",

    "[8] Teeptrak (2026). <i>Predictive Maintenance ROI for North American Manufacturers (2026): "
    "How to Build the Business Case</i>. Secondary synthesis of 18-25% maintenance-cost and "
    "30-50% downtime reductions and 10:1-30:1 returns. "
    "https://teeptrak.com/en/predictive-maintenance-roi-for-north-american-manufacturers-2026-how-to-build-the-business-case/ "
    "(accessed 5 December 2026).",

    "[9] Chalmers University of Technology, <i>Predictive maintenance through data-driven decision "
    "making</i> (case study of Parker, including the two-year appraisal and data-insufficiency "
    "finding). "
    "https://odr.chalmers.se/server/api/core/bitstreams/b028936a-bcf1-4a19-b269-e99eda6059de/content "
    "(accessed 5 December 2026).",

    "[10] MDPI Processes (2026), <i>Pathway to Smart Maintenance: Integrating Engineering and "
    "Economics Modeling</i>, 14(1), 16. SME example of 26:1 ROI with 0-3% throughput improvement. "
    "https://www.mdpi.com/2224-2708/14/1/16 (accessed 5 December 2026).",

    "[11] DETECTA 2.0 research project (2024), <i>Non-intrusive monitoring for SMEs</i>, arXiv:2405.15832. "
    "Survey of 15 SMEs; 67% do not analyse data in real time, 40% after an incident, 20% with "
    "comprehensive real-time data. "
    "https://arxiv.org/abs/2405.15832 (accessed 5 December 2026).",

    "[12] Benhanifia, A., Valente, A. & Lima, J. (2025). <i>Predictive Maintenance Architecture "
    "Blueprint: Adoption Barriers for Manufacturing SMEs</i>, as reported in <i>Digital Engineering</i> "
    "coverage. Expert survey of 33 respondents; 77.8% rated training gaps high severity; 61.5% "
    "selected unclear ROI and high initial cost as decisive barriers. "
    "https://bioengineer.org/predictive-maintenance-architecture-blueprint-addresses-adoption-barriers-for-manufacturing-smes/ "
    "(accessed 5 December 2026).",

    "[13] MaintainX (2025). <i>The State of Industrial Maintenance 2025</i>. Survey of 1,320 "
    "maintenance leaders in the US and Canada; 27% actively employed predictive maintenance "
    "against 30% the previous year. "
    "https://www.scribd.com/document/940551773/MaintainX-The-State-of-Industrial-Maintenance-2025 "
    "(accessed 5 December 2026).",

    "[14] OxMaint (2025). <i>Improving Equipment Uptime by 40% with Predictive Maintenance "
    "Solutions</i>. Vendor case study: USD 515,000 first-year investment, 14-month payback, "
    "308% five-year return. "
    "https://oxmaint.com/case-study/post/predictive-maintenance-uptime "
    "(accessed 5 December 2026).",
]
for r in refs:
    story.append(p(r, ref))

story.append(Spacer(1, 6))
story.append(p(
    "<b>Sourcing note.</b> Bibliographic details and figures were checked against the publisher, "
    "DOI or institutional record on 5 December 2026 where the source permitted. Industry, "
    "consultancy and vendor material is identified as such and is used for cost structure and "
    "adoption context, not as independent validation. Figures not directly published by a source "
    "are labelled <i>estimate</i>. The review is neutral and does not endorse any product.", small))

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
    title="Adoption Drivers and ROI Challenges of Predictive Maintenance IoT in Mid-Sized Manufacturing",
    author="Bountix research report",
    subject="PdM-IoT adoption, business case and staged deployment, 2015-2025",
)
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("built", OUT)