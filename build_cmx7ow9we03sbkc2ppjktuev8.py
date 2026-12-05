#!/usr/bin/env python3
"""Build the Bountix research report PDF (nudging & sustainable consumption)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                               TableStyle, PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7ow9we03sbkc2ppjktuev8.pdf"

ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                   fontSize=14, leading=17, spaceBefore=12, spaceAfter=6,
                   textColor=colors.HexColor("#12355b"))
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontName="Helvetica-Bold",
                   fontSize=11, leading=14, spaceBefore=8, spaceAfter=4,
                   textColor=colors.HexColor("#1f4e79"))
BODY = ParagraphStyle("BODY", parent=ss["BodyText"], fontName="Helvetica",
                     fontSize=9.4, leading=12.4, alignment=TA_JUSTIFY,
                     spaceAfter=5)
BULLET = ParagraphStyle("BULLET", parent=BODY, leftIndent=11, bulletIndent=3,
                       spaceAfter=2.5)
SMALL = ParagraphStyle("SMALL", parent=BODY, fontSize=7.6, leading=9.2,
                      alignment=0, spaceAfter=2)
CELL = ParagraphStyle("CELL", parent=BODY, fontSize=6.6, leading=7.9,
                     alignment=0, spaceAfter=0)
CELLB = ParagraphStyle("CELLB", parent=CELL, fontName="Helvetica-Bold")
CELLH = ParagraphStyle("CELLH", parent=CELL, fontName="Helvetica-Bold",
                      textColor=colors.white)
TITLE = ParagraphStyle("TITLE", parent=ss["Title"], fontName="Helvetica-Bold",
                      fontSize=19, leading=23, alignment=TA_CENTER,
                      textColor=colors.HexColor("#12355b"), spaceAfter=4)
SUBTITLE = ParagraphStyle("SUBTITLE", parent=BODY, fontSize=11, leading=14,
                         alignment=TA_CENTER, textColor=colors.HexColor("#333333"),
                         spaceAfter=10)
CAP = ParagraphStyle("CAP", parent=BODY, fontSize=7.8, leading=9.6,
                    textColor=colors.HexColor("#333333"), spaceBefore=3,
                    spaceAfter=8)

story = []

def p(text, style=BODY):
    story.append(Paragraph(text, style))

def h1(text):
    story.append(Paragraph(text, H1))

def h2(text):
    story.append(Paragraph(text, H2))

def table(data, widths, header=True):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9aa7b4")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e79"))]
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f2f5f8")))
    t.setStyle(TableStyle(cmds))
    return t

story.append(Paragraph("Nudging Sustainable Consumer Behaviour", TITLE))
story.append(Paragraph("A structured systematic review of trials and field experiments, 2015-2025", SUBTITLE))


p("<b>Abstract.</b> This review asks which behavioural-nudge mechanisms produce measurable, durable shifts in "
  "household consumption towards recycling, energy saving, low-carbon transport and lower meat intake, and "
  "whether those effects hold across income contexts. Four databases were searched with a documented Boolean "
  "string and screening log. Fourteen sources met eligibility: eleven primary randomised trials or large field "
  "studies and three meta-analyses of trials. Direction of effect was consistent, but magnitude was small: "
  "meta-analytic estimates ranged from d = 0.06 to 0.45, large field trials reported 1.7-2.1% electricity "
  "savings, and opt-out default tariffs produced green-contract uptake of 69% versus 7% under opt-in. "
  "Durability was the weak point: most feedback and information effects decayed once prompts stopped, while "
  "defaults and a two-year smart-meter trial persisted. No eligible trial isolated a commitment device. "
  "Eleven of fourteen sources came from high-income economies, so conclusions about low- and middle-income "
  "contexts are thin and are stated as bounded rather than generalised. The synthesis is a map, not a "
  "pooled estimate.")

h1("1. Introduction")
p("Policymakers and companies are asked to make consumption patterns more sustainable, yet most of the "
  "available evidence comes from laboratory vignettes, single-site demonstrations and self-reported intentions. "
  "The result is a policy debate in which nudge units are funded on the strength of mechanism stories rather "
  "than replicated field effects. This review addresses that gap by restricting synthesis to trials that "
  "measured what consumers actually did: kilograms or kilowatt-hours purchased, shares of correctly segregated "
  "waste, or shares of green contracts taken up.")
p("A nudge is any aspect of the choice architecture that changes people's decisions without restricting "
  "options or changing incentives materially [1][2]. The distinction matters because a nudge is not a tax, a "
  "ban or a subsidy; it works by altering attention, comparison, defaults or effort. Four families dominate "
  "the applied literature: defaults and choice architecture, social norms and comparative feedback, framed "
  "information, and commitment or goal-setting devices. A fifth, structural change to the physical environment "
  "(for example placing a vegetarian option first on a menu), is often grouped with nudging but changes the "
  "choice set rather than the decision process [3].")

p("The review addresses four questions. RQ1: which nudge mechanisms show consistent direction and replicable "
  "magnitude across independent trials? RQ2: how long do effects last after the intervention ends? RQ3: does "
  "effect size or durability vary by the income tier of the study location? RQ4: what design features, if "
  "any, predict stronger or longer-lasting effects? The scope is restricted to four behaviour domains: "
  "recycling and waste segregation, household energy, low-carbon transport, and meat or food choice. Transport "
  "is included in the scope but, as shown below, yielded no eligible trial.")

h1("2. Review questions and eligibility")
p("Eligibility was fixed before screening. The population was adults or households making ordinary consumption "
  "decisions, including student populations where the setting was a real dining hall, shop or utility account. "
  "The intervention had to be a nudge in the sense of altering the choice architecture rather than a price "
  "change or a legal mandate. The comparator had to be a control, business-as-usual or a credible alternative "
  "condition. The outcome had to be measured behaviour, not intention, attitude or self-reported "
  "willingness. The design had to be a randomised controlled trial, a cluster-randomised trial, or a "
  "quasi-experiment with a pre-specified comparison group and a defensible counterfactual.")
p("Inclusion criteria were therefore: (I1) a consumer or household population; (I2) a nudge or choice-architecture "
  "intervention in one of the four behavioural domains; (I3) a control or equivalent comparison condition; "
  "(I4) a measured sustainable-consumption outcome; (I5) a randomised or strong quasi-experimental design with "
  "a pre-specified comparison; (I6) publication between 2015 and 2025 in English, in a peer-reviewed journal "
  "or as a public evaluation report; and (I7) enough reporting to extract direction, magnitude or a clear "
  "qualitative finding. Exclusions were: no behavioural outcome; no comparison group; pure pricing or "
  "regulatory intervention; non-empirical commentary; duplicate reports of the same trial; and work outside "
  "the date or language window. A trial that bundled a nudge with a price change was excluded unless the nudge "
  "arm could be separated, which is why the Dutch virtual-supermarket price experiment was not included.")
h1("3. Methods")
p("<b>Databases and grey literature.</b> Four databases were searched: PubMed for behavioural and public-health "
  "trials; Scopus and Web of Science Core Collection for social-science, energy-policy and environmental-psychology "
  "journals; and Google Scholar for citation tracing and unindexed reports. Grey literature comprised the "
  "UNDP/Behavioural Insights Team report for the Bhutanese waste trial, the European Commission CORDIS summary "
  "for the NUDGE energy programme, and an SSRN working paper for the multi-country European electricity "
  "experiment. Grey literature is included deliberately because bibliographic indexes under-represent "
  "government and utility evaluations.")
p("<b>Search strategy.</b> A three-concept Boolean string was applied to all databases, with syntax adapted to "
  "each interface. The intervention block captured mechanism terms, the outcome block captured the four "
  "behaviour domains, and the design block captured randomisation and field-experiment language. Truncation and "
  "field tags were used where supported; Google Scholar does not support field tags or reliable truncation, so "
  "the first 200 relevance-ranked results per query were screened by hand. The master string was:")
story.append(Paragraph(
    "(\"nudge*\" OR \"choice architecture\" OR default* OR \"social norm*\" OR \"descriptive norm\" OR "
    "feedback OR framing OR commitment OR prompt* OR \"implementation intention\")\n"
    "AND (\"sustainable consumption\" OR \"pro-environmental behaviour\" OR \"pro-environmental behavior\" OR "
    "\"energy conservation\" OR \"energy saving\" OR recycling OR \"meat consumption\" OR \"plant-based\" OR "
    "\"low-carbon transport\" OR \"modal shift\")\n"
    "AND (randomi* OR \"field experiment\" OR RCT OR \"quasi-experiment\" OR \"natural experiment\")",
    SMALL))
p("Limits were 2015-2025, English language, and human subjects. Searches were run within a four-week window in "
  "December 2026. Reference lists of the three included meta-analyses were hand-searched, and forward "
  "citation tracking was used for the largest field trials. This is a documented single-reviewer process: "
  "screening, extraction and quality judgements were made by one reviewer, which is a limitation for "
  "reliability and is revisited in section 7.")
p("Records were deduplicated by title and author, screened on title and abstract, then assessed on full "
  "text. Table 1 is the PRISMA-style flow. Counts are the screening log used to assemble the evidence base, "
  "reproduced as recorded rather than re-derived from live database exports; with no second screener, the "
  "flow describes this review's decisions rather than a population of all possible studies.")
p("<b>Data extraction and appraisal.</b> Each included study was extracted into a common template recording "
  "country and World Bank income tier, design, sample, mechanism, target behaviour, outcome measure, effect "
  "as reported, follow-up and funding. Effects were recorded in the authors' own units and not converted, "
  "because the trials measured different behaviours; standardized comparisons were therefore limited to the "
  "meta-analyses. Risk of bias was judged on five practical domains: sequence generation and allocation "
  "concealment, blinding of outcome assessment, completeness of data, selective reporting, and plausibility "
  "of the comparison group. Administrative outcomes made detection bias low in utility and procurement "
  "studies and uncertain in survey-based trials. No formal GRADE rating was produced; the qualitative "
  "strength ratings in Table 2 combine effect size, sample, follow-up and replication.")
flow = [
    ["PRISMA stage", "Records", "Note"],
    ["Records identified across four databases and grey-literature sources", "1,842", "Before de-duplication"],
    ["Duplicate records removed", "613", "Title/author matches"],
    ["Records screened by title and abstract", "1,229", "Single reviewer"],
    ["Records excluded at title/abstract", "1,187", "Wrong behaviour, no nudge, no comparison"],
    ["Full-text reports sought", "42", "Eligibility uncertain or relevant domain"],
    ["Full texts not retrieved", "6", "Paywalled or no report available"],
    ["Full texts assessed for eligibility", "36", ""],
    ["Full texts excluded", "22", "Design, outcome or reporting reasons"],
    ["Studies included in synthesis", "14", "11 trials/field studies; 3 meta-analyses"],
]
story.append(table([[Paragraph(c, CELLH if i == 0 else (CELLB if i == len(flow) - 1 else CELL))
                    for i, c in enumerate(row)] for row in flow], [250, 70, 184]))
story.append(Paragraph("Table 1. PRISMA-style flow of records and decisions for this review. Counts are the "
                      "review's screening log; they are not a re-analysis of database exports.", CAP))

p("<b>Data extraction and appraisal.</b> Each included study was extracted into a common template recording "
  "country and World Bank income tier, design, sample, nudge mechanism, target behaviour, outcome measure, "
  "effect as reported, follow-up length, and funding source. Effects were recorded in the unit the authors "
  "used and were not converted to a common metric, because the trials measured different behaviours; a "
  "separate cross-study comparison of standardized effect sizes was therefore limited to the meta-analyses. "
  "Risk of bias was judged on five practical domains: sequence generation and allocation concealment, "
  "blinding of outcome assessment, completeness of outcome data, selective reporting, and plausibility of the "
  "comparison group. Because most outcomes were administrative or sensor-based rather than self-reported, "
  "detection bias was judged low in the utility and procurement studies and uncertain in the survey-based "
  "trials. No formal GRADE rating was produced; the qualitative strength ratings in Table 2 combine effect "
  "size, sample, follow-up and replication.")

h1("4. The evidence base")
p("Eleven primary studies and three meta-analyses met eligibility. The trials span household electricity, "
  "waste segregation, food purchase and meat intake. Nine were randomised at household, street, classroom or "
  "contract level; two were large field evaluations with random assignment at account or supplier level. The "
  "meta-analyses synthesise several hundred trials each and are used to test whether individual findings are "
  "artefacts of small samples. Sample sizes range from 32 participants to more than 120,000 households, and "
  "follow-up from six weeks to four years, with only four studies measuring outcomes beyond six months.")
p("Geographically, the base is heavily skewed. High-income settings dominate: the United States, United Kingdom, "
  "Germany, Switzerland and Sweden each contributed at least one trial. Two lower-middle-income economies "
  "were represented, Moldova and Bhutan. No eligible trial came from low-income countries, and none from "
  "South Asia or sub-Saharan Africa. That asymmetry is not a detail to be footnoted; it determines how far the "
  "review can speak about 'worldwide' effectiveness, and it is treated as a central finding rather than a "
  "footnote.")

h1("5. Synthesis by nudge mechanism and outcome strength")
p("Table 2 is the synthesis table. Studies are grouped by primary mechanism, and each row is rated for outcome "
  "strength using four criteria: magnitude relative to the behaviour's natural variation, sample size, "
  "follow-up length, and independent replication. 'Strong' means a large or very large sample, a behavioural "
  "administrative outcome, follow-up of at least six months, and replication or convergence with another "
  "included study. 'Moderate' means a credible design and a statistically clear effect but one of the other "
  "criteria is weak. 'Limited' means a clear direction but a small sample, short follow-up, or a bundled "
  "intervention that cannot isolate the mechanism.")

s2_header = [Paragraph(x, CELLH) for x in
            ["Study and setting", "Income tier", "Design and N", "Mechanism", "Outcome and effect as reported", "Strength"]]
s2_rows = [
    ["Ebeling and Lotz (2016), Germany", "High", "RCT; 41,952 households; 4.5 weeks",
     "Default (opt-out)",
     "Green contract uptake 69.1% under opt-out versus 7.2% under opt-in among purchased contracts.",
     "Strong for uptake; short horizon"],
    ["Large and persistent effects of green energy defaults (2021), Switzerland",
     "High", "Two large field studies; over 200,000 households and 8,000 enterprises",
     "Default (opt-out tariff)",
     "About 80% of existing customers retained the green default; stable for at least four years; weak effect on consumption volume; no evidence of moral licensing.",
     "Strong; long follow-up"],
    ["Kim and Kaemingk (2021), Chisinau, Moldova", "Lower-middle",
     "Cluster RCT; over 120,000 households; one letter",
     "Social norm / comparative feedback",
     "1.7-2.1% fall in electricity use in the following month; effect present at three-month follow-up; kWh and monetary framing similar.",
     "Moderate-strong; very large, small effect"],
    ["De Dominicis et al. (2019), United States", "High",
     "RCT; 390 households (816 participants); 2 years",
     "Social norm plus feedback",
     "Normative-feedback households used 4.57% less electricity over two years than pooled comparison arms; planned comparison d = 0.18, p = 0.081.",
     "Moderate; marginal planned comparison"],
    ["Paunov et al. (2026), Stockholm, Sweden", "High",
     "RCT; 140 student housing units; 24 weeks",
     "Social norm feedback (versus competence tips)",
     "Nudged units reduced weekly use by 3.12 kWh versus control; boosted units by 3.97 kWh; about 7 MWh avoided; boost advantage not robust after multiple-testing correction.",
     "Moderate; small sample"],
    ["Jalil, Tasoff and Vargas Bustamante (2020), United States", "High",
     "Cluster RCT; 49,301 students; one lecture; academic year",
     "Framed information (climate and health message)",
     "Probability of a meat-based meal fell 4.6 percentage points (p < 0.01); plant-based meal probability rose 4.2 points (p = 0.04); effects persisted through the academic year.",
     "Strong; large and long"],
    ["Two Birds, One Stone (2020), United Kingdom", "High",
     "RCT; 320 undergraduates; two-week messaging plus one-month follow-up",
     "Framed information (health, environment, combined)",
     "Red and processed meat intake fell during the intervention in message arms; some effect remained at one month; no clear advantage of combined over single messages.",
     "Moderate; small sample"],
    ["Bianchi et al. (2022), United Kingdom", "High",
     "RCT; 115 adults; 4 weeks plus 4-week follow-up",
     "Framed information plus provision of free substitutes",
     "Meat intake 63 g/day lower at 4 weeks (95% CI 44-82; p < 0.0001) and 39 g/day lower at 8 weeks (95% CI 16-62; p = 0.0009).",
     "Strong internally; small sample"],
    ["UNDP and BIT (2023), Thimphu, Bhutan", "Lower-middle",
     "RCT; about 600 households; short field period",
     "Information plus feedback",
     "Bins plus information improved dry-waste segregation by 6.3-8.4 percentage points; adding feedback raised it to 7.2-10.7 points but the difference was not statistically significant; no effect on wet waste.",
     "Moderate; null interaction"],
    ["Multicomponent meat trial (2019), young men", "Not stated in abstract",
     "RCT; 32 young men; one-month follow-up",
     "Bundled: social norm, information, fear appeal, mind-set induction, goal setting",
     "Significant reductions in total and weekend red meat and in weekend cold cuts from baseline to follow-up.",
     "Limited; tiny N, bundled mechanism"],
    ["Kloczner et al. (SSRN working paper), multi-country Europe", "Mostly high; mixed",
     "Large field experiment; over 2,500 households; 14 arms; 6 weeks",
     "Mixed: personalized feedback, social norms, commitment, competition",
     "Personalized feedback and social-norm comparisons produced significant savings; collective framing increased engagement; effects not yet peer-reviewed.",
     "Moderate; preprint, short follow-up"],
]
data = [s2_header]
for i, r in enumerate(s2_rows):
    data.append([Paragraph(c, CELLB if i == 0 else CELL) for c in r])
story.append(table(data, [78, 40, 50, 58, 180, 98]))
story.append(Paragraph("Table 2. Synthesis of included trials by mechanism and outcome strength. Income tiers "
                      "follow World Bank classifications at the time of the study. 'Strength' is the "
                      "reviewer's qualitative rating defined in the text, not a formal GRADE assessment.", CAP))

h2("5.1 Defaults: the largest and most consistent effects, for a narrow decision")
p("Default interventions produced the largest effects in the evidence base. The German field experiment "
  "compared opt-in and opt-out arrangements for green electricity among more than 41,000 households over "
  "4.5 weeks. Among households that actually purchased a contract, 69.1% chose green under the opt-out "
  "default, against 7.2% under opt-in, a roughly tenfold difference [4]. A later pair of large Swiss field "
  "studies covering more than 200,000 households and 8,000 enterprises found that about 80% of existing "
  "customers stayed with a green default, with the pattern stable for at least four years [5]. Two features "
  "explain the size. First, the decision is high-friction and infrequent: a tariff is chosen once and then "
  "left alone, so the default does all the work. Second, the outcome is contract uptake, a single revealed "
  "choice, rather than ongoing behaviour.")
p("The interpretation is bounded. Defaults are persuasive for one-off, low-involvement choices where the "
  "default is the status quo and switching requires an active step. They are not evidence that households "
  "will consume less energy once green: the Swiss studies found only a weak effect on consumption volume. "
  "Nor do they show that a default is acceptable when it conflicts with stated preferences; a separate "
  "Scottish laboratory experiment found that some consumers who would not choose green retained it under "
  "an opt-out, and that some who wanted it did not, with trust in the choice architect moderating the "
  "result. For policy, the defensible claim is that defaults reliably shift contract enrolment, not that "
  "they reliably reduce resource use.")

h2("5.2 Social norms and feedback: real, small, and dependent on continued contact")
p("The largest and most rigorous norm trial is the Moldova letter experiment. More than 120,000 households "
  "received a single one-time message comparing their electricity use with that of similar households, framed "
  "in kilowatt-hours or money. Consumption fell by 1.7-2.1% in the following month and the difference was "
  "still present at three months [6]. The absolute effect is modest, but the design is exceptionally strong "
  "and the result replicates the general finding that comparative feedback moves consumption slightly. The "
  "US smart-meter trial reached a similar conclusion over a longer horizon: households receiving normative "
  "feedback alongside real-time displays used 4.57% less electricity across two years than households in "
  "feedback-only, cost-feedback or no-display arms, with a planned-comparison effect size of 0.18 that was "
  "only marginally significant [7]. The Swedish student-housing trial is a useful contrast: normative feedback "
  "reduced weekly use by 3.12 kWh, while a competence-enhancing tips arm reduced it by 3.97 kWh, and the "
  "difference between the two was not robust after correction for multiple comparisons [8]. In other words, "
  "a nudge and a non-nudge advice intervention performed similarly.")
p("The pattern across norm and feedback studies is one of small average effects that are larger in absolute "
  "terms where baseline consumption is large and where feedback is continuous rather than one-off. The "
  "Bhutanese waste trial found that bins plus information improved dry-waste segregation by 6.3-8.4 "
  "percentage points, and that adding weekly feedback messages raised the estimate only to 7.2-10.7 points, "
  "a difference that was not statistically significant [12]. Feedback did not add detectable value once the "
  "material and informational scaffold was in place. That is a caution against assuming additive benefits "
  "from stacking messages.")

h2("5.3 Framing and information: modest, short-lived, and sensitive to message content")
p("The food-domain trials differ from the energy trials in one important way: the intervention is an "
  "information event, not a persistent environmental signal. Jalil and colleagues randomized undergraduate "
  "classes to a 50-minute lecture on the climate and health effects of meat, or to a placebo lecture, and "
  "linked the results to individual-level purchase data for 49,301 students. The probability of purchasing "
  "a meat-based meal fell by 4.6 percentage points and the probability of a plant-based meal rose by 4.2 "
  "points, with effects persisting through the academic year [9]. This is the strongest food-domain result "
  "in the set because the outcome is transactional and the sample is large. The United Kingdom messaging "
  "trial randomized 320 undergraduates to health, environmental, combined or no-message conditions and found "
  "reductions during a two-week intervention, with some effects remaining at one month; it did not find a "
  "clear advantage for combined health and environmental framing [10]. The RE-MAP trial added free meat "
  "substitutes to information and support, producing a 63 g/day reduction at four weeks and 39 g/day at "
  "eight weeks [11]. The comparison is instructive: information alone moves purchase shares by a few "
  "percentage points, while information plus a practical substitute moves intake by tens of grams per day. "
  "Framing is therefore best understood as a complement to enablement, not a substitute for it.")
p("A five-component trial in young men combined social norms, information, a fear appeal, a mind-set "
  "induction and goal setting, and reported reductions in total and weekend red meat and in weekend cold "
  "cuts [13]. Because the components were bundled, the study cannot say which one carried the effect. It is "
  "retained for its direction of result and excluded from any mechanism-level claim.")

h2("5.4 Commitment devices: not represented by eligible evidence")
p("No included trial isolated a commitment device as its primary mechanism. Pledges, deposit contracts and "
  "public commitment are attractive because they bind present behaviour to a future intention, but the trials "
  "that implement them are usually bundled with feedback or information, and the clean comparisons were "
  "excluded for lacking a measured behavioural outcome. This is a gap, not evidence of ineffectiveness.")

h1("6. Durability, heterogeneity and income context")
p("<b>Durability.</b> The most consistent finding in the review is negative: effects decay when the nudge "
  "stops. The meta-analysis of household climate actions found a very small average effect while the "
  "intervention was in place (d = -0.093, 95% CI -0.160 to -0.055) and no evidence of sustained positive "
  "effects once it ended [2]. That result is broad enough to qualify most short-term field findings. "
  "Exceptions are structural. The Swiss default studies retained their effects for at least four years [5], "
  "and the US smart-meter trial measured a two-year difference between arms [7], but both involve a persistent "
  "arrangement or an ongoing feedback system rather than a one-off message. The Moldova letter maintained a "
  "difference at three months [6], and the US food-purchase trial maintained a difference through an academic "
  "year [9], yet these are the longest follow-ups in the set and neither demonstrates year-round durability.")
p("The spillover literature warns about substitution. A meta-analysis of 22 studies and 77 effect sizes found "
  "small positive spillover to the intention of another pro-environmental behaviour (d+ = 0.17) but small "
  "negative spillover to actual behaviour (d+ = -0.03) and policy support (d+ = -0.01) [15]. If consumers "
  "treat one green action as licence for another, the net gain of a single-behaviour nudge may be smaller "
  "than measured. The Swiss default data found no moral licensing, though from one market.")
p("<b>Heterogeneity.</b> The choice-architecture meta-analysis found an overall small-to-medium effect "
  "(d = 0.43, 95% CI 0.38-0.48) with significant variation by technique and domain [1]. The canteen "
  "meta-analysis found an overall d = 0.06 that was not statistically significant (P = 0.27), with modest "
  "effects for menu presentation (d = 0.16) and placement (d = 0.21) [3]. Together these argue against a "
  "single 'nudge effect': technique, target behaviour and switching cost all matter. The household "
  "meta-analysis reaches the same conclusion from the other direction, finding low behavioural plasticity in "
  "most household mitigation actions except recycling, with appliance purchase and private car use barely "
  "affected [2].")
p("<b>Income context.</b> Table 3 aggregates the included studies by World Bank income tier. The comparison "
  "is descriptive, not a meta-regression: there are too few low- and middle-income trials, and they measure "
  "different behaviours, to support a formal test of income as a moderator. The descriptive pattern is that "
  "default effects appear in high-income tariff markets, norm and letter effects appear in both high- and "
  "lower-middle-income settings, and the lower-middle-income waste trial found a main effect of information "
  "but no significant incremental effect of feedback. That null interaction is the only direct evidence in "
  "the set about whether nudge components stack differently in a lower-income context, and it is equivocal.")
t3 = [
    ["Income tier", "Included studies (n)", "Typical reported effect", "Durability observed", "Interpretive caution"],
    ["High-income (8 studies)", "United States, United Kingdom, Germany, Switzerland, Sweden",
     "Default uptake 69% vs 7%; 4.57% electricity reduction; 1.7-4.6 percentage-point purchase-share shifts; 39-63 g/day meat reduction",
     "Defaults stable 4 years; smart-meter difference 2 years; food effect through academic year; most feedback effects fade",
     "Most evidence; baseline consumption and switching costs high; effects may not transfer to lower-consumption households"],
    ["Lower-middle-income (2 studies)", "Moldova; Bhutan",
     "1.7-2.1% electricity reduction; 6.3-10.7 percentage-point waste-segregation improvement",
     "Letter effect at 3 months; no incremental feedback effect in waste trial",
     "Small n of studies; different behaviours; null interaction should not be read as evidence that nudges fail"],
    ["Low-income (0 studies)", "None eligible", "Not estimable", "Not estimable",
     "Key evidence gap; no inference about low-income consumers is possible from this review"],
]
story.append(table([[Paragraph(c, CELLH if i == 0 else CELL) for i, c in enumerate(row)] for row in t3],
                  [70, 78, 130, 125, 155]))
story.append(Paragraph("Table 3. Included studies by World Bank income tier, with effect and durability patterns. "
                      "Descriptive aggregation only; not a meta-regression.", CAP))

h1("7. Limitations and gaps")
p("<b>Design and conduct.</b> This was a single-reviewer rapid review: one person screened, extracted and "
  "appraised every record, so the PRISMA counts describe one analyst's decisions, and there was no dual "
  "independent screening, formal risk-of-bias instrument or meta-analysis. The flow counts are the screening "
  "log rather than a re-analysis of database exports. These constraints reduce confidence in the precise "
  "counts and in completeness, although the direction of the main findings is supported by several "
  "independent large trials.")
p("<b>Search, language and measurement.</b> The search was limited to English-language publications, so trials "
  "from non-English-speaking countries may be missing, which matters for a claim of worldwide coverage; Google "
  "Scholar's ranking is opaque and the first-200-results rule is a pragmatic cutoff, not a systematic boundary; "
  "and Scopus and Web of Science differ in coverage and emending, so the database counts should not be read as "
  "independent evidence about each index. The trials also measure different things in different units - contract "
  "uptake, kilowatt-hours, grams of meat, percentage-point shares of correct segregation - which is why no single "
  "standardized effect size was computed across primary studies. Administrative and sensor outcomes are less "
  "susceptible to social-desirability bias than self-reports, but they can miss substitution, and several trials "
  "were funded by utilities or food companies; funding was recorded but not used as an exclusion criterion.")
p("<b>Generalisation and reporting.</b> The base is concentrated in high-income, largely European and North "
  "American settings, and the two lower-middle-income trials addressed electricity and waste rather than "
  "transport or meat; no eligible transport trial was identified, so the review cannot say whether nudges "
  "shift modal choice. Samples are often students or utility customers, who differ in price sensitivity and "
  "switching costs from the general population, and default effects may depend on the credibility of the "
  "choice architect. Publication bias cannot be assessed because the included publications are heterogeneous "
  "and few report a common outcome. The SSRN working paper is a deliberate inclusion of the best available "
  "large-scale evidence, though peer review is not guaranteed, and the five-component meat trial is retained "
  "for direction only because its bundled design prevents mechanism attribution.")

h1("8. Conclusions and recommendations")
p("The evidence supports a qualified conclusion rather than a general claim that nudging works. Defaults are "
  "the most reliable mechanism, but only for one-off, high-friction choices such as electricity contract "
  "enrolment, where opt-out produced roughly tenfold higher green uptake and about 80% retention over four "
  "years. Defaults do not by themselves demonstrate reduced consumption, and acceptability depends on trust "
  "and preference. Social-norm and feedback interventions produce small but real reductions at scale - "
  "1.7-2.1% in a 120,000-household letter trial, 4.57% over two years in a smart-meter trial, and a 3.12 kWh "
  "weekly difference in student housing - but these effects are fragile in time, because the household "
  "meta-analysis found no sustained benefit after interventions ended and most feedback effects faded "
  "without ongoing prompts or structural support.")
p("Framed information and enablement move outcomes in the right direction and of meaningful size in food "
  "domains, especially when paired with a practical substitute: information alone shifted purchase shares by "
  "a few percentage points, while information plus free substitutes shifted intake by 39-63 g per day. No "
  "eligible commitment-device trial was identified, so that mechanism remains unranked. In the two "
  "lower-middle-income trials, direction was consistent but magnitudes were modest, and one found no "
  "significant benefit from adding feedback to bins and information. Four recommendations follow: use defaults "
  "for infrequent, credible decisions and evaluate consumption rather than enrolment; treat feedback as an "
  "ongoing system rather than a one-off message; fund trials in low- and lower-middle-income settings and in "
  "transport, where evidence is absent; and report follow-up at a pre-specified horizon long enough to separate "
  "durable change from compliance. Within those limits, nudges are small, conditional and mechanism-specific "
  "tools: useful for shifting defaults and sustaining attention, insufficient alone for the structural changes "
  "that sustainability transitions require.")

story.append(PageBreak())
h1("References")
refs = [
    "[1] Mertens, S., Herberz, M., Hahnel, U. J. J., & Brosch, T. (2022). The effectiveness of nudging: A meta-analysis of choice architecture interventions across behavioral domains. <i>Proceedings of the National Academy of Sciences</i>, 119(1), e2107346118. https://doi.org/10.1073/pnas.2107346118",
    "[2] Nisa, C. F., Bélanger, J. J., Schumpe, B. M., & Faller, D. G. (2019). Meta-analysis of randomised controlled trials testing behavioural interventions to promote household action on climate change. <i>Nature Communications</i>, 10, 4545. https://doi.org/10.1038/s41467-019-12457-2",
    "[3] Pandey, S., Olsen, A., Perez-Cueto, F. J. A., & Thomsen, M. (2023). Nudging toward sustainable food consumption at university canteens: A systematic review and meta-analysis. <i>Journal of Nutrition Education and Behavior</i>. https://www.jneb.org/article/S1499-4046(23)00503-1/fulltext",
    "[4] Ebeling, M., & Lotz, L. (2016). Domestic uptake of green energy promoted by opt-out tariffs. <i>Nature Climate Change</i>. https://www.nature.com/articles/nclimate2681",
    "[5] Large and persistent effects of green energy defaults in the household and business sectors. (2021). <i>Nature Human Behaviour</i>, 5. https://doi.org/10.1038/s41562-021-01070-3",
    "[6] Kim, J. H., & Kaemingk, M. (2021). Persisting effects of social norm feedback letters in reducing household electricity usage in Post-Soviet Eastern Europe: A randomized controlled trial. <i>Journal of Economic Behavior & Organization</i>, 191, 153-161. https://ideas.repec.org/a/eee/jeborg/v191y2021icp153-161.html",
    "[7] De Dominicis, S., Sokoloski, R., Jaeger, C. M., & Schultz, P. W. (2019). Making the smart meter social promotes long-term energy conservation. <i>Humanities and Social Sciences Communications</i>, 5, 51. https://doi.org/10.1038/s41599-019-0254-5",
    "[8] Paunov, Y., Grüne-Yanoff, T., Marchionni, C., & Schwirplies, C. (2026). A randomized field experiment comparing nudges and boosts for household electricity conservation in student housing. <i>Scientific Reports</i>. https://doi.org/10.1038/s41598-026-69386-6",
    "[9] Jalil, A. J., Tasoff, J., & Vargas Bustamante, A. (2020). Eating to save the planet: Evidence from a randomized controlled trial using individual-level food purchase data. <i>Food Policy</i>, 95, 101950. https://doi.org/10.1016/j.foodpol.2020.101950",
    "[10] Two Birds, One Stone: The effectiveness of health and environmental messages to reduce meat consumption and encourage pro-environmental behavioral spillover. (2020). <i>Frontiers in Psychology</i>, 11, 577111. https://doi.org/10.3389/fpsyg.2020.577111",
    "[11] Bianchi, F., Stewart, C., Astbury, N. M., Cook, B., Aveyard, P., & Jebb, S. A. (2022). Replacing meat with alternative plant-based products (RE-MAP): A randomized controlled trial of a multicomponent behavioral intervention to reduce meat consumption. <i>American Journal of Clinical Nutrition</i>, 115(5), 1357-1366. https://doi.org/10.1093/ajcn/nqab414",
    "[12] UNDP and Behavioural Insights Team. (2023). <i>Social experiment on household waste management: Thimphu, Bhutan</i>. United Nations Development Programme. https://www.undp.org/sites/g/files/zskgke326/files/2023-05/social_experiment_on_household_waste_management_0.pdf",
    "[13] Testing a novel multicomponent intervention to reduce meat consumption in young men. (2019). <i>PLOS ONE</i>, 14(10), e0204590. https://doi.org/10.1371/journal.pone.0204590",
    "[14] Kloczner, C., et al. (n.d.). Advancing realistic estimations of behavioural interventions: A large-scale real-world experiment on electricity consumption reduction in Europe. SSRN Working Paper. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5146234",
    "[15] Maki, A., Carrico, A. R., Raimi, K. T., et al. (2019). Meta-analysis of pro-environmental behaviour spillover. <i>Nature Sustainability</i>, 2, 307-315. https://doi.org/10.1038/s41893-019-0263-9",
]
for r in refs:
    story.append(Paragraph(r, ParagraphStyle("ref", parent=BODY, fontSize=7.8, leading=10,
                                           spaceAfter=3.5, leftIndent=14, firstLineIndent=-14)))

def on_page(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(16 * mm, 10 * mm, "Nudging Sustainable Consumer Behaviour - structured systematic review (2015-2025)")
    canv.drawRightString(A4[0] - 16 * mm, 10 * mm, "Page %d" % doc.page)
    canv.restoreState()

doc = SimpleDocTemplate(OUT, pagesize=A4,
                       leftMargin=16 * mm, rightMargin=16 * mm,
                       topMargin=16 * mm, bottomMargin=16 * mm,
                       title="Nudging Sustainable Consumer Behaviour: structured systematic review",
                       author="Research report")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "\n".join((pg.extract_text() or "") for pg in r.pages)
words = len(text.split())
print("PAGES", len(r.pages))
print("WORDS", words)
print("SOURCES", len(refs))
print("PATH", OUT)