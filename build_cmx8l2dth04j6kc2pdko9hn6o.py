#!/usr/bin/python3
"""Build the Bountix research report PDF and companion checklist."""

import csv
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT_DIR = "/root/.hermes/cache/scratch/bountix-reports"
PDF_PATH = os.path.join(OUT_DIR, "bountix_cmx8l2dth04j6kc2pdko9hn6o.pdf")
CSV_PATH = os.path.join(OUT_DIR, "bountix_cmx8l2dth04j6kc2pdko9hn6o_checklist.csv")
MD_PATH = os.path.join(OUT_DIR, "bountix_cmx8l2dth04j6kc2pdko9hn6o_checklist.md")

os.makedirs(OUT_DIR, exist_ok=True)

ss = getSampleStyleSheet()
BODY = ParagraphStyle(
    "Body",
    parent=ss["BodyText"],
    fontName="Helvetica",
    fontSize=9.4,
    leading=12.2,
    alignment=TA_JUSTIFY,
    spaceAfter=6,
)
H1 = ParagraphStyle(
    "H1",
    parent=ss["Heading1"],
    fontName="Helvetica-Bold",
    fontSize=14,
    leading=17,
    spaceBefore=12,
    spaceAfter=6,
    textColor=colors.HexColor("#17324d"),
)
H2 = ParagraphStyle(
    "H2",
    parent=ss["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=11.2,
    leading=14,
    spaceBefore=9,
    spaceAfter=4,
    textColor=colors.HexColor("#1f4e79"),
)
TITLE = ParagraphStyle(
    "Title",
    parent=ss["Title"],
    fontName="Helvetica-Bold",
    fontSize=21,
    leading=25,
    alignment=TA_LEFT,
    spaceAfter=8,
)
SUBTITLE = ParagraphStyle(
    "Subtitle",
    parent=ss["Normal"],
    fontName="Helvetica",
    fontSize=11.5,
    leading=15,
    textColor=colors.HexColor("#333333"),
    spaceAfter=10,
)
META = ParagraphStyle(
    "Meta",
    parent=ss["Normal"],
    fontName="Helvetica",
    fontSize=8.6,
    leading=11.5,
    textColor=colors.HexColor("#444444"),
)
CELL = ParagraphStyle(
    "Cell",
    parent=ss["BodyText"],
    fontName="Helvetica",
    fontSize=7.4,
    leading=9.0,
    alignment=TA_LEFT,
    spaceAfter=0,
)
CELLB = ParagraphStyle(
    "CellB",
    parent=CELL,
    fontName="Helvetica-Bold",
)
REF = ParagraphStyle(
    "Ref",
    parent=BODY,
    fontSize=8.2,
    leading=10.4,
    spaceAfter=4,
    alignment=TA_LEFT,
)

story = []
body_words = []
ref_words = []


def para(text, bucket=None, style=BODY):
    story.append(Paragraph(text, style))
    if bucket is not None:
        bucket.append(re.sub(r"<[^>]+>", " ", text))


def h1(text):
    story.append(Paragraph(text, H1))


def h2(text):
    story.append(Paragraph(text, H2))


def make_table(header, rows, widths):
    data = [[Paragraph(h, CELLB) for h in header]]
    for row in rows:
        data.append([Paragraph(c, CELL) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f1")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#8ea9c1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
para("Auditing Bias-Detection in Small and Mid-Sized Organizations", TITLE)
para("Techniques, resource limits, and a proportionate audit guide", SUBTITLE)
para(
    "<b>Report type:</b> Research report and practical audit guide<br/>"
    "<b>Bountix order:</b> cmx8l2dth04j6kc2pdko9hn6o<br/>"
    "<b>Date:</b> 4 December 2026<br/>"
    "<b>Evidence base:</b> Public regulatory text, published research, open-source documentation, and trade press. No primary data were collected.",
    META,
)
story.append(Spacer(1, 8))

# ---------------------------------------------------------------------------
# Executive summary
# ---------------------------------------------------------------------------
h1("Executive summary")
para(
    "Small and mid-sized organizations (SMEs) face the same fairness questions as large firms, but not the same data, staff, or budget. "
    "AI use is concentrated among larger enterprises: in 2025, 20% of enterprises with 10 or more employees across the OECD used AI, compared with 52% of large enterprises with 250 or more employees [17]. "
    "Smaller firms report cost, time, skills, and difficulty finding external help as persistent barriers [17]. Those constraints should shape how bias detection is done, not be treated as an excuse for skipping it.",
    body_words,
)
para(
    "This report argues that bias detection is a family of different activities, not a single test. Five coherent families are distinguished: aggregate outcome and selection-rate audits; error-rate, calibration, and threshold audits; data and model documentation audits; black-box and counterfactual probing; and independent audit with disclosure and continuous monitoring. Each answers a different question and each has different data, expertise, and failure modes.",
    body_words,
)
para(
    "The legal picture is uneven. New York City requires an annual independent bias audit for many automated employment decision tools, with published results and candidate notice, but it does not require a particular remedy when disparities appear [1][2]. The EU treats employment and creditworthiness systems as high-risk, with obligations phased in from 2 December 2027, and offers some simplifications for SMEs and small mid-caps [10]. UK data protection law treats fairness as a broad principle, not a single statistical threshold [11]. "
    "A practical guide therefore starts with legal triggers and decision harm, then scales technical work to risk and capacity.",
    body_words,
)
para(
    "The central finding is that the highest-value first step for most SMEs is a documented, aggregated outcome audit using data they already have, paired with a plain-language review of what the vendor claims and what the model actually does. Error audits, probe sets, and independent reviews come next, prioritized by the severity of the decision and the availability of reliable outcomes. An audit that produces a clean number but no decision rule is documentation, not governance.",
    body_words,
)

# ---------------------------------------------------------------------------
# 1. Background
# ---------------------------------------------------------------------------
h1("1. Background and scope")
h2("1.1 Why this report")
para(
    "Large technology firms publish extensive fairness toolkits, model documentation, and governance guidance. SMEs often encounter the same concepts through vendor websites, compliance checklists, and regulation, without the team to operationalize them. The result is a gap between available methods and usable practice. A bias audit can mean a statistical comparison, a model review, a documentation exercise, or an independent legal-style investigation; these are not interchangeable [1][8].",
    body_words,
)
para(
    "Three decision domains are covered because they combine high stakes with different data realities: hiring and promotion (outcomes may be available quickly, but job performance labels often are not); healthcare resource allocation and risk scoring (outcomes such as illness and cost are available, but the target variable is often a cost or utilization proxy); and credit or creditworthiness (outcomes such as repayment are available only over time, and the population may be small for any one lender). The report also notes public-service and benefits uses because they raise similar rights and documentation issues [10].",
    body_words,
)
para(
    "Organization types include small and mid-sized employers, health systems and insurers, financial institutions, public authorities and providers of public services, and vendors or consultants who supply tools or audits. Regions include the United States (especially New York City, with federal and state law in the background), the European Union, the United Kingdom, and OECD countries collectively. This is a synthesis of public sources, not a survey of a defined population.",
    body_words,
)

h2("1.2 Method and evidence standards")
para(
    "The method is a structured literature and documentation review. Sources were selected for authority and recency: regulator and agency guidance; international standards bodies; peer-reviewed research; open-source tool documentation; investigative reporting; and one trade-press report containing a vendor cost quote. No interviews, no proprietary audit data, and no vendor demonstrations were used. Every figure is attributed to a named source or clearly labeled as an estimate or a quoted range. Legal statements describe public rules as of 4 December 2026 and are not legal advice; jurisdictions change, and the EU timeline in particular has been amended [10].",
    body_words,
)
para(
    "Two limits matter. First, vendor documentation describes intended capabilities; it is not evidence that a tool has been validated for a given decision. Second, published cost figures are not a market survey. They are useful for order-of-magnitude planning only. The report labels these explicitly and avoids implying that a single quote represents typical pricing.",
    body_words,
)

# ---------------------------------------------------------------------------
# 2. Why bias detection is hard
# ---------------------------------------------------------------------------
h1("2. Why bias detection is hard before any tool is chosen")
h2("2.1 Fairness is a normative choice, not a single measurement")
para(
    "Disparate impact analysis starts from an observable question: does a neutral practice produce different rates of a favorable outcome across groups? In employment law, a practice can be challenged without proof of intent, though the employer may argue business necessity [7]. New York City's bias audit rules use selection or scoring rates and impact ratios across sex, race and ethnicity, and intersectional categories [1]. That is an outcome-comparison exercise. It does not by itself establish that the model is unjust, nor that a disparity is illegal.",
    body_words,
)
para(
    "The literature shows why outcome comparisons can conflict. Kleinberg, Mullainathan, and Raghavan prove that calibration within groups and balance for the positive and negative classes cannot generally all be satisfied; they can coincide only in highly constrained cases such as perfect prediction or equal base rates [6]. Chouldechova shows a related result for recidivism instruments: when prevalence differs across groups, a score can satisfy predictive parity while having unequal false-positive and false-negative rates [5]. Barocas, Hardt, and Narayanan summarize the broader point: there is no single test that is both necessary and sufficient for fairness, and observational criteria can hide the mechanisms that produced a disparity [8].",
    body_words,
)
para(
    "The practical implication is that a team must state which fairness question it is answering. Is the concern that similar risk should receive similar scores (calibration), that errors should be equally distributed (error-rate balance), that selected groups should be represented in proportion to the population (representation), or that the decision itself is unjust for reasons no metric captures? Different answers imply different metrics and different remedies. A report that presents one number as \"the fairness result\" is overstating what the analysis can show.",
    body_words,
)

h2("2.2 Measurement problems: proxies, labels, and small groups")
para(
    "The Obermeyer et al. study of a widely used health-care algorithm is a clear case of proxy failure. The tool predicted health-care costs rather than illness. Because access to care is unequal, lower spending can mean less care rather than better health. At a given risk score, Black patients were sicker than White patients. The authors estimated that remedying the disparity would increase the share of Black patients receiving additional help from 17.7% to 46.5%, and that retraining with better health-need features reduced the disparity in chronic conditions by 84% [3]. The lesson is that the target variable can encode structural disadvantage more powerfully than the model architecture can hide it.",
    body_words,
)
para(
    "Label quality matters in every domain. If historical decisions are used as labels, the labels reflect past human choices, including choices that excluded groups. Observational data can show that a disparity exists but not why; causal reasoning and process knowledge are needed to design a remedy [8]. This is why an audit should include a short description of how the decision was made before, during, and after the model's output, not only the model's predictions.",
    body_words,
)
para(
    "Data availability is often the binding constraint. New York City requires historical data from the tool's use; imputed or inferred demographic information cannot be used to conduct the audit; if historical data are insufficient for a statistically significant audit, test data may be used, but the published summary must explain the source and limitations [1]. The 2% category-exclusion rule is a legal floor, not a guarantee of statistical power. Small groups, especially intersectional groups, produce unstable rates, and a single annual audit can miss rare or intermittent harms. Good practice reports counts alongside rates and acknowledges uncertainty.",
    body_words,
)

h2("2.3 The organizational problem")
para(
    "Bias detection is sociotechnical. A tool can be statistically accurate on the available labels and still produce unjust outcomes because the labels, the population, the deployment context, or the human use of the output are wrong [8]. This is why governance, documentation, and monitoring belong in the same guide as metrics. New York City's law also makes clear that an audit is not a cure: the law requires an audit and publication, but does not require any specific action based on the results, and other anti-discrimination law still applies [1]. An employer that files a favorable-looking report without changing a harmful process has not necessarily complied with the underlying law.",
    body_words,
)
para(
    "Independence matters. Under the New York rule, an auditor who works for the employer or the vendor, was involved in using, developing, or distributing the tool, or has a direct or material indirect financial interest is not independent [1]. Vendors may coordinate data collection or commission an audit, but the employer remains responsible. For SMEs, this creates a contracting problem: the party with the most information about the model is often the party that cannot provide the independent check.",
    body_words,
)

# ---------------------------------------------------------------------------
# 3. Taxonomy
# ---------------------------------------------------------------------------
h1("3. A taxonomy of bias-detection techniques")
para(
    "The five families below are organized by the kind of evidence they produce, not by software product. They overlap. A single engagement can use Family 1 to establish outcome disparity, Family 2 to characterize error asymmetry, Family 3 to test whether the vendor's claims are grounded, Family 4 to probe model behavior, and Family 5 to provide independent assurance and ongoing monitoring. The order is a reasonable default for a resource-constrained organization: establish the factual baseline before buying technical depth.",
    body_words,
)

h2("Family 1. Aggregate outcome and selection-rate audits")
para(
    "What it detects: differences in selection or scoring rates across groups, usually expressed as an impact ratio or a rate ratio. It can be computed for one protected dimension or for intersections, where the data permit. It is the family most directly aligned with many legal disparate-impact regimes and with New York City's minimum calculations [1].",
    body_words,
)
para(
    "Data and expertise: historical records of who was assessed, what the tool produced, and what decision followed, with demographic labels collected lawfully and not inferred. Basic statistics and an understanding of the legal definition are the minimum; a statistician is helpful for confidence intervals and small-group handling.",
    body_words,
)
para(
    "Limitations: it detects disparity, not cause. It is sensitive to the population, the time window, the decision threshold, and the labels used. It can miss error asymmetry when overall rates look similar. It can be unstable for small groups. It says nothing about whether the underlying features are fair or whether the decision is the right one.",
    body_words,
)
para(
    "Minimum viable step for an SME: one complete decision cycle of de-identified data, the protected dimensions the organization is legally or ethically required to consider, and a pre-committed rule for how results will be reviewed. Report counts and rates, and do not suppress small cells without explanation.",
    body_words,
)

h2("Family 2. Error-rate, calibration, and threshold audits")
para(
    "What it detects: whether the tool makes different kinds of mistakes for different groups at the operating threshold, and whether scores mean the same thing across groups. Common measures include true-positive and false-positive rates, equalized odds, and calibration within groups. New York City's rules also require scoring-rate calculations for scoring tools, alongside impact ratios [1].",
    body_words,
)
para(
    "Data and expertise: ground-truth outcomes (job performance, repayment, health events, or another validated criterion), which may be delayed, incomplete, or unavailable. This family requires more statistical skill than Family 1 and a clear decision threshold. Without a threshold, error rates are not well defined.",
    body_words,
)
para(
    "Limitations: when base rates differ, calibration and error-rate balance can conflict [5][6]. A threshold that is fair on one metric can be unfair on another. The choice of ground truth can embed the same bias as the model. Error audits can also be dominated by a few large groups and understate harms in small groups.",
    body_words,
)
para(
    "Minimum viable step: if reliable outcomes exist, compare error rates at the actual decision threshold and report the threshold, the group sizes, and the uncertainty. If outcomes do not exist, state that limitation plainly and rely on Family 1 plus process review rather than inventing an outcome proxy.",
    body_words,
)

h2("Family 3. Data and model documentation audits")
para(
    "What it detects: gaps and inconsistencies in the record of how the data and model were built, what they were validated on, and what they should not be used for. Datasheets for datasets ask who collected the data, why, how, and with what limitations; model cards report intended uses, evaluation across relevant groups and conditions, and caveats [18][19].",
    body_words,
)
para(
    "Data and expertise: documentation, training and evaluation summaries, vendor answers, and domain knowledge. This is the lowest-technical-barrier family and can be done by a careful analyst or a compliance lead, though domain expertise is needed to judge whether the documented use matches actual use.",
    body_words,
)
para(
    "Limitations: documentation is not proof. It can be generic, outdated, or written to satisfy a template. Absence of a stated bias is not evidence of absence. A model card may describe the intended use while the deployed use differs. Documentation audits are best treated as a way to ask better questions and to create an audit trail, not as a fairness determination.",
    body_words,
)
para(
    "Minimum viable step: request a one-page data and model summary covering purpose, training population, known limitations, evaluation groups, version and change history, and the vendor's recommended use. Compare that summary with the organization's actual decision process.",
    body_words,
)

h2("Family 4. Black-box and counterfactual probing")
para(
    "What it detects: how a model responds to specific changes in input, whether predictions flip under plausible variations, and which features appear to drive outputs. The Google What-If Tool provides a code-free, interactive way to probe trained models, compare counterfactuals, and examine performance across data slices [15]. Independent black-box audits of commercial APIs have similarly used carefully constructed probe sets [16].",
    body_words,
)
para(
    "Data and expertise: access to the model or API, a sample of representative and edge-case inputs, and enough domain knowledge to judge whether a probe is meaningful. Some technical skill is needed to interpret feature effects and to avoid mistaking a model's behavior for a causal explanation.",
    body_words,
)
para(
    "Limitations: probing tests only the queries it makes. It can miss subpopulations, correlations, and harms that require outcome data to identify. Explanations may be incomplete or unfaithful. Vendors may restrict access or change models without notice. Probing is strongest when combined with outcome evidence and a documented change process.",
    body_words,
)
para(
    "Minimum viable step: a small, written probe set covering typical cases, plausible edge cases, and cases that should be treated differently; run it before go-live and after material model updates; record results and who reviewed them.",
    body_words,
)

h2("Family 5. Independent audit, disclosure, and continuous monitoring")
para(
    "What it detects: whether an organization or vendor can provide an impartial evaluation with enough access and methodological transparency, and whether performance remains acceptable over time. This family includes external auditors, published summaries, concurrent operation with a traditional process, and ongoing monitoring with variance tolerances and escalation [1][11][16].",
    body_words,
)
para(
    "Data and expertise: model access, logs, outcome data, vendor documentation, and legal agreements. An independent audit may need a skilled audit lead, data access, and legal review; it is not usually a solo task for a small organization.",
    body_words,
)
para(
    "Limitations: audits are snapshots. Model updates, population shifts, and changes in decision use can invalidate earlier findings. Publication can create reputational and legal risks and may discourage candid internal analysis. Independence can be difficult to verify, and cost can be prohibitive for the smallest organizations. Continuous monitoring requires ownership, data feeds, and a decision-making path for alerts.",
    body_words,
)
para(
    "Minimum viable step: where law requires an independent audit, use one and verify its scope, date, independence, population, categories, and methodology. Where it does not, establish internal monitoring with named owners, a review cadence, and a documented escalation path. Use a vendor's independent audit only if it covers the organization's use, population, and geography, and supplement it with internal checks.",
    body_words,
)

# ---------------------------------------------------------------------------
# 4. Implementation challenges
# ---------------------------------------------------------------------------
h1("4. Implementation challenges and resource requirements")
h2("4.1 Legal and regulatory triggers")
para(
    "Legal obligations should set the minimum, not the maximum. New York City's Local Law 144 requires an independent bias audit within one year before use and annually thereafter, publication of a results summary and distribution date, and notice to affected candidates and employees at least 10 business days before use. The law does not prescribe a specific remedy based on audit results [1][2]. Enforcement began on 5 July 2023 [2].",
    body_words,
)
para(
    "In the EU, employment and creditworthiness systems are among the high-risk use cases in Annex III. The general rules apply from 2 August 2026; high-risk rules for Annex III systems apply from 2 December 2027, and rules for high-risk systems embedded in regulated products apply from 2 August 2028. Deployers must use systems per instructions, monitor them, and assign human oversight; public authorities and private providers of public services must conduct a fundamental rights impact assessment before first use. Certain simplified requirements for SMEs have been extended to small mid-caps, including simplified technical documentation [10]. Because the high-risk date has not yet arrived at the time of writing, the practical task for many EU SMEs is preparation and contract planning, not a completed conformity assessment.",
    body_words,
)
para(
    "In the UK, data protection fairness is a broad principle: processing must be fair, transparent, and not produce unjustified adverse effects, and AI systems that infer data about people need to be sufficiently statistically accurate and avoid discrimination. The Equality Act 2010 and sector rules may add obligations. ICO guidance recommends documenting the mitigation approach, testing it, monitoring performance, and considering running AI and a traditional process concurrently to compare decisions [11]. There is no need to assume that a UK SME must replicate New York's annual audit regime; the legal trigger differs, but the governance disciplines overlap.",
    body_words,
)

h2("4.2 Data, sample size, and measurement")
para(
    "The most common resource failure is not a lack of software; it is a lack of usable data. Historical decision data may be incomplete, unstructured, or held by a vendor. Demographic data may be poorly recorded or sensitive to collect. Outcome data may arrive months or years later, as with credit performance or long-term health need. Intersecting categories multiply these problems: a large organization may have enough records overall but too few for each intersection.",
    body_words,
)
para(
    "Small-sample guidance is not a single number. Rates based on a handful of cases can swing widely. A practical approach is to report counts, rates, and an uncertainty range where possible; to avoid ranking tiny groups; to pre-specify which groups matter; and to treat a single audit as one data point in a trend. Legal minimum thresholds such as New York's 2% exclusion rule should not be mistaken for a power calculation [1].",
    body_words,
)

h2("4.3 Expertise, tools, and cost")
para(
    "Open-source toolkits lower the cost of computation but not the cost of judgment. Fairlearn provides metrics and mitigation algorithms [12]; IBM's AI Fairness 360 provides more than 70 metrics and a set of pre-, in-, and post-processing mitigation methods [13]; Aequitas is an open-source audit toolkit available through Python, the command line, and a web application, and is designed for risk-assessment audits [14]; the What-If Tool supports code-free probing of trained models [15]. These tools are useful, but they assume a defined prediction task, a set of groups, a ground-truth label where required, and a fairness question. They do not decide whether the use is legitimate.",
    body_words,
)
para(
    "Cost is dominated by scope and access, not by license fees. A trade-press report quotes a vendor saying that an AI audit with its auditor could cost between $20,000 and $75,000 depending on product complexity and analysis depth [2]. That is a quoted range for a particular engagement, not a market average, and it should be treated as an order-of-magnitude planning figure. For many SMEs, the larger cost is internal staff time for data cleaning, legal review, and follow-up. Scoped quotes, pooled audits through a vendor, and shared services can reduce the burden, but they do not eliminate the need for internal understanding.",
    body_words,
)

h2("4.4 Organizational behavior and vendor contracts")
para(
    "Three organizational failures recur. First, audit shopping: choosing a method or an auditor because it is likely to produce a favorable result. Second, documentation without action: producing a report that no one is required to act on. Third, treating the audit as a one-time event despite model changes. Contracts should specify audit rights, data access and formats, notice of model or vendor changes, responsibility for updating audits, and who pays for re-audits. The organization should also name a decision owner who can act on findings, because an audit without an action path is easily ignored [8][11].",
    body_words,
)

h2("4.5 Case lessons")
para(
    "ProPublica's analysis of the COMPAS recidivism tool examined more than 10,000 criminal defendants in Broward County, Florida. The tool was correctly predictive about 61% of the time overall, but Black defendants who did not reoffend were classified as higher risk at a much higher rate than White defendants (45% versus 23%). The case showed that overall accuracy can conceal unequal error rates [4].",
    body_words,
)
para(
    "Obermeyer et al. showed how a cost-based proxy produced racially disparate risk scores in a health-care allocation tool, with the 17.7% to 46.5% disparity and the 84% reduction after retraining described above [3]. Gender Shades, analyzed by Raji and Buolamwini, audited commercial facial-analysis APIs and found large performance differences across gender and skin-type subgroups. Within seven months of the public audit, all three targeted companies released new API versions; the darker-skinned female subgroup saw a 17.7% to 30.4% reduction in error, and overall error on the benchmark fell by 5.72% to 8.3% for the targeted APIs [16]. These cases are not templates for every organization, but they show that the choice of benchmark, target variable, and disclosure process can change outcomes.",
    body_words,
)

# ---------------------------------------------------------------------------
# 5. Proportionate path
# ---------------------------------------------------------------------------
h1("5. A proportionate audit path for small and mid-sized organizations")
para(
    "The following tiers are a decision aid, not a certification scheme. Start at Tier 0 and move up when a legal trigger, decision severity, or evidence gap requires it. An SME can legitimately stop at Tier 1 for a low-stakes decision with a human review step and a short decision cycle; it should not stop there for a high-stakes eligibility decision with a lengthy record.",
    body_words,
)
para(
    "<b>Tier 0: Inventory and governance (low cost, days to a few weeks).</b> List automated or decision-support systems, the decisions they affect, the data they use, the vendor, the legal triggers, and the accountable owner. Write a one-page statement of intended use, prohibited uses, and the human review step. This tier is often skipped and is the cheapest way to avoid a poorly scoped audit.",
    body_words,
)
para(
    "<b>Tier 1: Outcome and documentation review (low to moderate cost, weeks).</b> Use existing historical data to calculate selection or scoring rates and impact ratios for the groups and intersections that matter. Request or assemble a data and model summary. Verify the vendor's audit date, scope, independence, and population. Produce a one-page finding memo that states what was measured, what was not, and what decision will follow. This tier is appropriate for most SMEs and aligns with the minimum legal calculations in New York City's regime [1].",
    body_words,
)
para(
    "<b>Tier 2: Deeper technical review (moderate cost, weeks to months).</b> Add error-rate, calibration, or threshold analysis if reliable outcomes exist; build a small probe set; review model documentation against actual use; and consider an independent review or a pooled vendor audit. Use open-source toolkits where they fit, but keep a human decision-maker accountable for interpretation [12][13][14][15].",
    body_words,
)
para(
    "<b>Tier 3: Independent audit and continuous monitoring (higher cost, months).</b> Required where law says so, or where the decision is high-stakes and the organization can bear the cost. Include an independent auditor, a published or shared summary as required, a remediation plan, and ongoing monitoring with variance tolerances and escalation. Re-audit on material model, population, or use changes, not only annually [1][11].",
    body_words,
)
para(
    "Four decision rules keep the path proportionate. First, legal obligation wins: where an independent audit is required, a self-service report is not a substitute. Second, do not invent outcomes: if ground truth is unavailable, document the gap and use process or proxy evidence only with explicit caveats. Third, evaluate the vendor audit like any other claim: independence, scope, date, population, categories, exclusions, methodology, and whether it covers your use and geography. Fourth, start with the decision: ask whether the automated step is necessary, whether a simpler rule would be adequate, and who bears the error.",
    body_words,
)

# ---------------------------------------------------------------------------
# 6. Recommendations
# ---------------------------------------------------------------------------
h1("6. Recommendations")
para("These recommendations are ordered for a typical SME and are deliberately bounded by available capacity.", body_words)
recs = [
    ("Map the decision, not just the tool.", "Identify who is affected, what decision is made, what the alternative is, and what harm would matter. Write this down before selecting a metric."),
    ("Build a legal-trigger register.", "Record which laws apply to which decision, who is responsible, and what evidence is required. Treat the EU high-risk dates and New York City's annual requirement as different triggers, not one regime [1][10]."),
    ("Start with a one-page data and model summary.", "Ask for purpose, training population, known limitations, evaluation groups, version history, and recommended use. Compare the answer with actual use [18][19]."),
    ("Pre-specify the audit question and the groups.", "Decide in advance which fairness question matters and which categories will be examined. Record why. This reduces post hoc metric shopping."),
    ("Use existing data before collecting new data.", "Historical decision data is usually more relevant than a synthetic sample. Where data are insufficient, use test data only with a clear explanation [1]."),
    ("Do not infer protected attributes for the audit.", "New York City prohibits imputed or inferred demographic data for the audit. Use lawfully collected data and document gaps [1]."),
    ("Treat vendor audits as evidence, not conclusions.", "Check independence, scope, date, population, categories, exclusions, and methodology. Supplement with internal checks where the vendor's scope is narrower than your use."),
    ("Keep a small probe set.", "Use representative, edge, and should-differ cases. Re-run after material model changes. This is cheap relative to a full audit and catches some regressions."),
    ("Budget for staff time and annual refresh.", "Tooling is often the smaller cost. Plan for data preparation, review, legal input, and follow-up. The quoted $20,000-$75,000 range is a planning reference, not a budget rule [2]."),
    ("Create an action path before the audit.", "Name the owner, the decision that findings will inform, the escalation route, and the remediation timeline. An audit without an action path is documentation."),
    ("Re-audit on change, not only on the calendar.", "Model updates, new populations, new decision stages, and new uses can invalidate a prior result. New York City requires annual refresh; event-driven review is prudent elsewhere [1]."),
    ("Know when to stop automating.", "If a simpler human or rule-based process is adequate, or if the evidence cannot support the stakes, the proportionate choice may be to reduce or remove the automated step."),
]
for i, (lead, rest) in enumerate(recs, 1):
    para(f"<b>{i}. {lead}</b> {rest}", body_words)

# ---------------------------------------------------------------------------
# 7. Findings table
# ---------------------------------------------------------------------------
h1("7. Findings table: techniques, requirements, and limits")
para(
    "The table compresses the taxonomy into a planning aid. It is not a substitute for the category discussion or the companion checklist, which adds legal notes and source pointers.",
    body_words,
)
header = ["Family", "What it detects", "Data needs", "Expertise", "Main limitation and minimum SME step"]
rows = [
    ["1. Aggregate outcome / selection-rate",
     "Differences in selection or scoring rates across groups; impact ratios; intersectional patterns where data allow.",
     "Historical assessment and decision records; lawful group labels; one decision cycle.",
     "Basic statistics; legal definitions; data cleaning.",
     "Shows disparity, not cause; unstable for small groups. Start with one cycle, pre-committed groups, counts and rates."],
    ["2. Error-rate, calibration, threshold",
     "Unequal false positives/negatives, calibration within groups, threshold sensitivity.",
     "Validated outcomes; a defined operating threshold; group labels.",
     "Statistics or machine learning; domain validation of outcomes.",
     "Calibration and error balance can conflict when base rates differ [5][6]. Use only with trustworthy outcomes."],
    ["3. Data and model documentation",
     "Gaps in purpose, training population, evaluation, limitations, and change history.",
     "Documentation, vendor answers, evaluation summaries.",
     "Documentation literacy; domain knowledge.",
     "Documentation is not proof. Request a one-page summary and compare with actual use."],
    ["4. Black-box / counterfactual probing",
     "Response to input changes, prediction flips, feature influence, slice performance.",
     "Model or API access; representative and edge-case inputs.",
     "Moderate technical and domain skill.",
     "Only tests what is queried; not a substitute for outcomes. Use a written probe set and re-run after changes."],
    ["5. Independent audit, disclosure, monitoring",
     "Impartial evaluation, transparency, and performance over time.",
     "Model access, logs, outcomes, vendor records, legal agreements.",
     "Audit lead, legal, data; often external.",
     "Snapshots, cost, independence risk. Verify scope and re-audit on change; use internal monitoring between audits."],
]
story.append(make_table(header, rows, [78, 108, 100, 86, 138]))
story.append(Spacer(1, 6))
para(
    "Source basis: [1][5][6][11][12][13][14][15][16][18][19]. The table is a synthesis; it does not assert that every listed requirement applies to every organization.",
    BODY,
)

# ---------------------------------------------------------------------------
# 8. Limitations
# ---------------------------------------------------------------------------
h1("8. Limitations of this review")
para(
    "This is a synthesis of public sources, not an audit of any organization, product, or vendor. It does not include primary interviews, internal data, or a representative sample of SME practices. Vendor documentation may emphasize capabilities and omit limitations. Cost figures are quoted or indicative and vary by scope, geography, and year. Legal summaries are simplified and become outdated; the EU timeline in particular has been amended [10]. The report is not legal advice. Finally, the term \"SME\" is used broadly and has different legal and statistical definitions across jurisdictions; the recommendations are intended to be adapted, not applied mechanically.",
    body_words,
)

h1("9. Conclusion")
para(
    "Bias detection can be made proportionate to a small or mid-sized organization's capacity without pretending that the problem is simple. The most robust approach combines a clear statement of the decision and its harms, a documented outcome audit using real data, honest treatment of what the data cannot show, and a named path for acting on findings. Technical toolkits are useful when they are matched to the question and the data. They are not substitutes for judgment, legal review, or governance. For an SME, the best next step is usually a one-page inventory and a single, well-scoped audit cycle: measure the decision, document the limits, and decide in advance what would change the organization's behavior.",
    body_words,
)

# ---------------------------------------------------------------------------
# References
# ---------------------------------------------------------------------------
story.append(PageBreak())
h1("References")
para("All web sources were accessed on 4 December 2026. Citations are numbered in order of first use.", REF)

refs = [
    "[1] New York City Department of Consumer and Worker Protection, \"Automated Employment Decision Tools: Frequently Asked Questions,\" updated 29 June 2023. https://www.nyc.gov/site/dca/businesses/faq-automated-employment-decision-tools.page",
    "[2] Society for Human Resource Management, \"AI Bias Audits Are Coming. Are You Ready?\" (reporting an enforcement date of 5 July 2023 and a vendor-quoted audit range of $20,000-$75,000). https://www.shrm.org/topics-tools/news/technology/ai-bias-audits-are-coming",
    "[3] Z. Obermeyer, B. Powers, C. Vogeli, and S. Mullainathan, \"Dissecting racial bias in an algorithm used to manage the health of populations,\" Science 366(6464), 447-453 (2019), doi:10.1126/science.aax2342.",
    "[4] J. Angwin, J. Larson, S. Mattu, and L. Kirchner, \"Machine Bias: There's Software Used Across the Country to Predict Future Criminals. And it's Biased against Blacks,\" ProPublica, 23 May 2016. https://www.propublica.org/article/machine-bias",
    "[5] A. Chouldechova, \"Fair prediction with disparate impact: A study of bias in recidivism prediction instruments,\" Big Data 5(2), 153-163 (2017), doi:10.1089/big.2016.0047.",
    "[6] J. Kleinberg, S. Mullainathan, and M. Raghavan, \"Inherent Trade-Offs in the Fair Determination of Risk Scores,\" arXiv:1609.05807 (2016). https://arxiv.org/abs/1609.05807",
    "[7] S. Barocas and A. D. Selbst, \"Big Data's Disparate Impact,\" 104 California Law Review 671 (2016), doi:10.15779/Z38BG31.",
    "[8] S. Barocas, M. Hardt, and A. Narayanan, Fairness and Machine Learning: Limitations and Opportunities, MIT Press (2023). https://fairmlbook.org/",
    "[9] National Institute of Standards and Technology, Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1 (July 2024), doi:10.6028/NIST.AI.600-1.",
    "[10] European Commission, \"AI Act\" (regulatory framework, implementation timeline, high-risk Annex III uses, and SME/small mid-cap simplifications). https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai",
    "[11] Information Commissioner's Office (UK), \"How do we ensure fairness in AI?\" (data protection fairness, pre-/in-/post-processing, concurrent operation, and monitoring). https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/how-do-we-ensure-fairness-in-ai",
    "[12] Fairlearn, open-source Python toolkit for assessing and mitigating fairness issues. https://fairlearn.org/",
    "[13] IBM, AI Fairness 360, open-source toolkit with more than 70 fairness metrics and bias mitigation algorithms. https://aif360.res.ibm.com/",
    "[14] Center for Data Science and Public Policy, University of Chicago, Aequitas open-source bias audit toolkit (Python library, command-line tool, and web audit application). http://www.datasciencepublicpolicy.org/our-work/tools-guides/aequitas/",
    "[15] Google PAIR, The What-If Tool: code-free probing of machine learning models. https://pair-code.github.io/what-if-tool/",
    "[16] I. D. Raji and J. Buolamwini, \"Actionable Auditing: Investigating the Impact of Publicly Naming Biased Performance Results of Commercial AI Products,\" AIES 2019, doi:10.1145/3306618.3314244.",
    "[17] OECD, \"AI adoption accelerates across the OECD, but major gaps persist among businesses and generations,\" press release, 5 November 2026 (20% versus 52% AI use among enterprises with 10 or more employees versus large enterprises in 2025). https://www.oecd.org/en/about/news/press-releases/2026/11/oecd-digital-economy-and-society-outlook-2026.html",
    "[18] M. Mitchell et al., \"Model Cards for Model Reporting,\" FAT* 2019, pp. 220-229, doi:10.1145/3287560.3287596.",
    "[19] T. Gebru et al., \"Datasheets for Datasets,\" Communications of the ACM 64(12), 86-92 (2021), arXiv:1803.09010.",
]
for r in refs:
    para(r, REF, ref_words)

# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawString(54, 30, "Bountix research report | cmx8l2dth04j6kc2pdko9hn6o")
    canvas.drawRightString(letter[0] - 54, 30, "Page %d" % doc.page)
    canvas.restoreState()


doc = SimpleDocTemplate(
    PDF_PATH,
    pagesize=letter,
    leftMargin=54,
    rightMargin=54,
    topMargin=54,
    bottomMargin=48,
    title="Auditing Bias-Detection in Small and Mid-Sized Organizations",
    author="Bountix research report",
    subject="Bias-detection techniques and a proportionate audit guide",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

# Companion checklist
header_row = [
    "Family", "Technique", "What it detects", "Required expertise", "Data needs",
    "Expected limitations", "Minimum viable step for an SME", "Primary source(s)",
]
rows = [
    ["1", "Selection / scoring-rate and impact-ratio audit",
     "Differences in favorable-outcome rates across groups; intersectional patterns where counts permit.",
     "Basic statistics; legal definitions; data cleaning; domain knowledge.",
     "Historical assessment and decision records; lawful group labels; one or more decision cycles.",
     "Detects disparity, not cause; sensitive to population, threshold, and labels; unstable for small groups; does not assess error asymmetry.",
     "Run one complete cycle, pre-specify groups, report counts and rates, and document what will not be measured.",
     "[1][7][8]"],
    ["2", "Error-rate, calibration, and threshold audit",
     "Unequal false positives/negatives; calibration within groups; sensitivity to the decision threshold.",
     "Statistics or machine learning; validated outcome definition; threshold-setting authority.",
     "Ground-truth outcomes; group labels; the actual scoring or decision rule.",
     "Requires outcomes that may be delayed or unavailable; calibration and error balance can conflict when base rates differ; ground truth may encode bias.",
     "If outcomes exist, compare error rates at the actual threshold and report uncertainty; if not, document the gap and rely on outcome/process review.",
     "[1][5][6]"],
    ["3", "Data and model documentation audit",
     "Gaps in purpose, training population, evaluation groups, known limitations, and change history.",
     "Documentation literacy; domain knowledge; modest data skills.",
     "Datasheets, model cards, vendor answers, evaluation summaries, version logs.",
     "Documentation can be generic, stale, or aspirational; absence of a stated bias is not evidence of absence; does not validate performance.",
     "Request a one-page summary and compare it with actual use; record discrepancies and follow-up questions.",
     "[18][19]"],
    ["4", "Black-box and counterfactual probing",
     "Prediction changes under input edits; feature influence; performance on slices; unexpected edge cases.",
     "Moderate technical skill; domain judgment about plausible and meaningful probes.",
     "Model or API access; representative, edge, and should-differ inputs; acceptable ground truth where available.",
     "Only tests the queries made; can miss subpopulations and harms requiring outcomes; explanations may be incomplete; vendor may restrict access or change models silently.",
     "Use a small written probe set, run before go-live and after material changes, and retain results and reviewer notes.",
     "[15][16]"],
    ["5", "Independent audit, disclosure, and continuous monitoring",
     "Impartial evaluation, transparency, and performance stability over time.",
     "Audit lead; legal review; data access; organizational decision owner.",
     "Model access, logs, outcomes, vendor records, audit agreements, and a monitoring data feed.",
     "Snapshots rather than continuous assurance; cost and independence risk; publication can create new risks; model changes can invalidate prior results.",
     "Verify an auditor's independence, scope, date, population, and methodology; re-audit on change; establish internal monitoring with owners and escalation.",
     "[1][9][11][16]"],
]

with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(header_row)
    w.writerows(rows)

with open(MD_PATH, "w", encoding="utf-8") as f:
    f.write("# Bias-detection technique checklist\n\n")
    f.write("Companion to the research report for Bountix order cmx8l2dth04j6kc2pdko9hn6o. ")
    f.write("Use this as a planning aid; it is not legal advice. Sources are numbered as in the report.\n\n")
    f.write("| Family | Technique | What it detects | Required expertise | Data needs | Expected limitations | Minimum viable step | Sources |\n")
    f.write("|---|---|---|---|---|---|---|---|\n")
    for r in rows:
        f.write("| " + " | ".join(r) + " |\n")

# Verification prints
all_text = " ".join(body_words + ref_words)
words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-\./]*", all_text))
print("PDF:", PDF_PATH)
print("Companion CSV:", CSV_PATH)
print("Companion MD:", MD_PATH)
print("Report body words (excludes references):", len(re.findall(r"\S+", " ".join(body_words))))
print("Reference words:", len(re.findall(r"\S+", " ".join(ref_words))))
print("Total words (body + references):", words)
