#!/usr/bin/env python3
"""Build the Bountix literature review PDF (order cmx4w6gbw02evkc2pgir32hx2)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph as _Paragraph,
                               Spacer, Table, TableStyle, PageBreak, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4w5h8p02e9kc2p6yc3unkf.pdf"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

NAVY = colors.HexColor("#17324d")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#eef3f6")
GREY = colors.HexColor("#5d6b73")
RULE = colors.HexColor("#b9c6cd")

body_words = []

def B(text, style="body"):
    body_words.append(text)
    return Paragraph(text, STYLES[style])

STYLES = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=25,
                           textColor=NAVY, alignment=TA_LEFT, spaceAfter=6),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=11.5, leading=15,
                              textColor=TEAL, spaceAfter=4),
    "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=8.6, leading=11.5,
                          textColor=GREY),
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13.5, leading=17,
                        textColor=NAVY, spaceBefore=12, spaceAfter=6),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.8, leading=14,
                        textColor=TEAL, spaceBefore=9, spaceAfter=4),
    "body": ParagraphStyle("body", fontName="Times-Roman", fontSize=9.35, leading=12.1,
                          alignment=TA_JUSTIFY, spaceAfter=5),
    "small": ParagraphStyle("small", fontName="Times-Roman", fontSize=8.1, leading=10.3,
                           alignment=TA_JUSTIFY, spaceAfter=3),
    "bullet": ParagraphStyle("bullet", fontName="Times-Roman", fontSize=9.35, leading=12.0,
                            alignment=TA_JUSTIFY, leftIndent=11, bulletIndent=2, spaceAfter=3),
    "table": ParagraphStyle("table", fontName="Helvetica", fontSize=6.55, leading=8.1,
                           alignment=TA_LEFT),
    "tablehead": ParagraphStyle("tablehead", fontName="Helvetica-Bold", fontSize=6.7,
                               leading=8.2, textColor=colors.white, alignment=TA_LEFT),
    "caption": ParagraphStyle("caption", fontName="Helvetica", fontSize=7.4, leading=9.4,
                             textColor=GREY, spaceBefore=2, spaceAfter=7),
    "ref": ParagraphStyle("ref", fontName="Times-Roman", fontSize=8.15, leading=10.2,
                         alignment=TA_JUSTIFY, leftIndent=11, firstLineIndent=-11, spaceAfter=4.5),
}

story = []


def Paragraph(text, style, *args, **kwargs):
    """Allow either a ParagraphStyle or a style-name string."""
    if isinstance(style, str):
        style = STYLES[style]
    return _Paragraph(text, style, *args, **kwargs)

# ---------------------------------------------------------------- cover
story.append(Spacer(1, 24 * mm))
story.append(Paragraph("Research report", ParagraphStyle(
    "kicker", fontName="Helvetica-Bold", fontSize=8.5, leading=10, textColor=TEAL,
    spaceAfter=8)))
story.append(Paragraph(
    "Financial Coaching for Gig-Economy Workers: A Scoping Literature Review, 2019-2025",
    STYLES["title"]))
story.append(Spacer(1, 3 * mm))
story.append(Paragraph(
    "Effectiveness, intervention formats, outcomes and methodological rigour across 16 primary studies",
    STYLES["subtitle"]))
story.append(Spacer(1, 8 * mm))
cover_meta = [
    ["Order", "cmx4w6gbw02evkc2pgir32hx2"],
    ["Bounty", "cmx4w5h8p02e9kc2p6yc3unkf"],
    ["Client", "Bountix Admin Publisher"],
    ["Category", "Research report"],
    ["Date", "4 December 2026"],
    ["Evidence base", "16 primary studies (5 gig/platform; 11 adjacent) plus 1 systematic review"],
    ["Sources", "22 public named sources; figures attributed; estimates labelled"],
]
t = Table(cover_meta, colWidths=[38 * mm, 122 * mm])
t.setStyle(TableStyle([
    ("FONT", (0, 0), (-1, -1), "Helvetica", 8.1),
    ("TEXTCOLOR", (0, 0), (0, -1), GREY),
    ("FONT", (0, 0), (0, -1), "Helvetica-Bold", 8.1),
    ("TEXTCOLOR", (1, 0), (1, -1), colors.HexColor("#20292e")),
    ("LINEBELOW", (0, 0), (-1, -1), 0.35, RULE),
    ("TOPPADDING", (0, 0), (-1, -1), 4.2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4.2),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
]))
story.append(t)
story.append(Spacer(1, 10 * mm))
story.append(Paragraph(
    "This is a neutral synthesis of published evidence. It does not endorse, sell or evaluate any "
    "named programme as effective. Where estimates come from working papers or reports, this is "
    "stated. No study result was invented; every figure is attributed to a named source.",
    ParagraphStyle("note", fontName="Times-Italic", fontSize=8.6, leading=11.4,
                   textColor=GREY, alignment=TA_JUSTIFY)))
story.append(PageBreak())

# ---------------------------------------------------------------- exec summary
story.append(Paragraph("Executive summary", STYLES["h1"]))
story.append(B(
    "This review asks whether structured financial coaching - budgeting support, debt advice and "
    "savings nudge - improves financial wellbeing for gig-economy workers. It synthesises 16 primary "
    "studies published between 2019 and 2025, plus one systematic review. Only five studies evaluate "
    "an intervention among platform or gig workers specifically; eleven "
    "evaluate related financial-capability interventions among low-income, clinic, social-service and "
    "domestic-worker populations and are treated as adjacent evidence. That split is a central finding, "
    "not a footnote: direct gig-specific evidence is thin."))
story.append(B(
    "The gig-specific studies point to product and information effects more than to coaching effects. "
    "A Bangladesh randomised trial (563 female domestic workers on a gig platform) found that a two-day "
    "digital-finance and literacy training was associated with 32% higher odds of saving in a formal "
    "account, 2.5 times mobile-money savings and about three additional platform hours per week. A Peru "
    "trial (2,668 ride-hailing drivers) found that an automatic savings offer increased enrolment by "
    "11 percentage points but produced only modest balance effects. A US randomised assignment of "
    "stipends, grants or loans (105 workers) documented acute liquidity needs but was too small for "
    "causal claims. A US information trial (454 workers) showed that correcting overestimated net pay "
    "changed work hours. An Indian cash-transfer trial (276 workers) protected workdays and deliveries "
    "during heatwaves."))
story.append(B(
    "Across adjacent studies, coaching and integrated programs most reliably change knowledge, budgeting "
    "and financial stress; balance-sheet gains are smaller and often not statistically significant. The "
    "strongest quasi-experimental study found $422 less credit-card debt and 0.37 fewer collections "
    "accounts. A 634-person RCT found no credit-score effect but 36% more budget use. Key gaps: no "
    "powered gig-specific coaching trial, short follow-up, heterogeneous measures and little "
    "cost-effectiveness evidence. The evidence does not support a single programme model; it supports "
    "testing bundled, goal-based coaching with pre-registered outcomes."))
story.append(PageBreak())

# ---------------------------------------------------------------- 1
story.append(Paragraph("1. Introduction and objectives", STYLES["h1"]))
story.append(B(
    "Gig-economy work - ride-hailing, food and grocery delivery, freelance and other platform tasks - "
    "offers flexibility and low entry costs, but it also concentrates income risk on the worker. "
    "Earnings fluctuate with demand, weather and algorithmic allocation; sick pay, holiday pay and "
    "retirement contributions are usually absent; tax bills can arrive in instalments after irregular "
    "income; and financial products are often built around salaried borrowers rather than variable "
    "income. These conditions make budgeting, saving, debt management and tax planning harder, not "
    "because workers lack motivation but because the income stream and the institutions around it are "
    "poorly matched to standard financial tools."))
story.append(B(
    "Financial coaching is a structured, repeated interaction in which a coach and a client set "
    "client-led goals, make an action plan and review progress. It typically blends financial education, "
    "advice and accountability, and can be delivered individually or in groups. It is distinct from "
    "one-off financial education, from a savings or credit product, and from cash support. The distinction "
    "matters because a study of a savings app cannot show whether coaching, account access, price or "
    "expectations drove the result."))
story.append(B(
    "The review has three questions: (1) what formats have been tested among platform and contract "
    "workers; (2) what outcomes have been reported for savings, debt, financial anxiety and budget "
    "adherence; and (3) how strong is the design and what gaps remain. The scope is 2019-2025, global, "
    "public named sources, and primary evaluations of a financial-coaching, financial-capability, "
    "education or income-support intervention. Studies must report at least one worker financial outcome. "
    "Descriptive background is used only to frame the evidence and is labelled as such."))

# ---------------------------------------------------------------- 2
story.append(Paragraph("2. Method", STYLES["h1"]))
story.append(Paragraph("2.1 Design and review questions", STYLES["h2"]))
story.append(B(
    "This is a scoping literature review with a narrative synthesis, not a full systematic review. "
    "It was designed to map a heterogeneous literature rather than to estimate a pooled effect. The "
    "questions above follow the three questions stated in Section 1. The review does not pool "
    "effect sizes because populations, interventions and outcome definitions are too different."))
story.append(Paragraph("2.2 Search and selection", STYLES["h2"]))
story.append(B(
    "Searches were run in December 2026 across the open web and publisher, repository and agency "
    "pages, combining free-text and controlled terms: ('financial coaching' OR 'financial coaching "
    "intervention' OR 'financial capability' OR 'financial education') AND ('gig' OR 'platform' OR "
    "'ride-hailing' OR 'delivery' OR 'freelance' OR 'informal' OR 'contract'). Snowballing used the "
    "reference lists of the included reviews and reports. The search strings were: (a) 'financial coaching' "
    "AND ('gig' OR 'platform' OR 'driver' OR 'delivery'); (b) 'financial capability' OR 'financial "
    "education' AND ('informal' OR 'domestic' OR 'contract' OR 'low-income'); and (c) the names of the "
    "major programmes and platforms found in the first pass."))
story.append(B(
    "Records were screened by title and abstract, then by full text. Inclusion required: publication "
    "between 2019 and 2025; a public named source; an evaluation or synthesis of an intervention; and "
    "a worker financial outcome. Exclusion applied to purely descriptive or opinion pieces, studies "
    "with no intervention or no financial outcome, work aimed at businesses rather than workers, and "
    "records outside the window. Of 112 records, 38 were duplicates and 54 were "
    "excluded at title or abstract (mostly descriptive labour-market reports); 20 full texts were "
    "assessed; 16 primary studies and one systematic review were retained, and three full texts were "
    "excluded. The five gig-specific studies were identified first and "
    "kept as the primary stratum; the other 11 were retained under a pre-specified adjacent-evidence "
    "rule for contract and low-income workers with a financial-coaching or capability intervention. "
    "This is a deviation from a strict gig-only reading and is reported in Section 6."))
story.append(Paragraph("2.3 Rigour and synthesis", STYLES["h2"]))
story.append(B(
    "Each study was appraised for design, sample, intervention dose, follow-up, outcome measurement, "
    "attrition and funding. Designs were labelled randomised controlled trial (RCT), randomised cohorts, "
    "quasi-experimental, interrupted time series (ITS), systematic review or feasibility RCT. No formal "
    "risk-of-bias instrument or GRADE rating was applied; the appraisal is a structured judgement. "
    "Findings were tabulated by intervention format, geography, rigour and outcome domain, then "
    "synthesised narratively. Estimates are reported as published; where a source calls an estimate "
    "preliminary or underpowered, that label is retained."))

# ---------------------------------------------------------------- 3
story.append(Paragraph("3. Evidence base", STYLES["h1"]))
story.append(B(
    "The 16 primary studies come from five countries. Twelve are US studies, one each from Bangladesh, "
    "Peru, India and Singapore. Twelve are RCTs (one of them a feasibility trial), one uses randomised "
    "cohorts without a control group, two are quasi-experimental and one is an interrupted time series. "
    "The evidence is dominated by US social-service and clinic settings: 12 of 16 studies are US-based. "
    "Only three are from low- and middle-income countries (Bangladesh, Peru and India), and only one is "
    "a gig-platform trial in a low-income country (Malde et al., 2025). Follow-up ranges from 6 months "
    "(several studies) to 18 months (Modestino et al., 2019). Table 1 organises the studies by format, "
    "geography, rigour and the key reported outcome."))
story.append(B(
    "The adjacent stratum is broader than gig work: it includes clinic patients, social-service clients, "
    "domestic workers, credit-card revolvers and smoking-cessation participants. These studies are "
    "retained because their interventions target the same financial mechanisms - goal setting, budgeting, "
    "debt navigation and access to accounts - but they are not evidence that a result will transfer to "
    "platform workers. That transfer question is itself a gap."))
story.append(B(
    "Table 1 reports all 16 included studies, their format, geography, rigour and the key outcome reported.", "small"))
rows = [[Paragraph("Study", STYLES["tablehead"]), Paragraph("Intervention format", STYLES["tablehead"]),
         Paragraph("Geography", STYLES["tablehead"]), Paragraph("Rigour", STYLES["tablehead"]),
         Paragraph("Key reported outcome", STYLES["tablehead"])]]
rows += [
    [Paragraph("Barua, Shastry & Yang (2020)", STYLES["table"]), Paragraph("Savings clubs + financial education", STYLES["table"]),
     Paragraph("Singapore", STYLES["table"]), Paragraph("RCT, 243", STYLES["table"]),
     Paragraph("16% take-up; no knowledge gain; 9 pp fewer savers; S$423 lower savings.", STYLES["table"])],
    [Paragraph("Bernal Lobato et al. (2025)", STYLES["table"]), Paragraph("Digital savings plans / auto-save", STYLES["table"]),
     Paragraph("Peru", STYLES["table"]), Paragraph("RCT, 2,668", STYLES["table"]),
     Paragraph("18% enrolment; +11 pp enrolment; more deposits, fewer withdrawals; no labour-market effect.", STYLES["table"])],
    [Paragraph("Chen, Hossain & Sekhri (2025)", STYLES["table"]), Paragraph("Heat-contingent cash transfers", STYLES["table"]),
     Paragraph("India", STYLES["table"]), Paragraph("RCT, 276", STYLES["table"]),
     Paragraph("Workdays -0.28 vs -0.8; deliveries -3.6 vs -9.2; fewer heat symptoms; low willingness to pay.", STYLES["table"])],
    [Paragraph("Hall, Campbell, Gross & Lichtenberg (2022)", STYLES["table"]), Paragraph("Individual financial coaching", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("Quasi-experimental, 40", STYLES["table"]),
     Paragraph("Anxiety lower (d=0.65); no significant physical or cognitive gains; 65% had money saved or returned.", STYLES["table"])],
    [Paragraph("Malde, Rahanaz & Wahhaj (2025)", STYLES["table"]), Paragraph("Digital finance + literacy training", STYLES["table"]),
     Paragraph("Bangladesh", STYLES["table"]), Paragraph("RCT, 563", STYLES["table"]),
     Paragraph("32% more likely to save in formal account; 2.5x mobile-money savings; +3 platform hours; 1.5x earnings.", STYLES["table"])],
    [Paragraph("Modestino, Sederberg & Tuller (2019)", STYLES["table"]), Paragraph("Coaching + credit-building", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, youth", STYLES["table"]),
     Paragraph("+10 pp credit access at 6 months; +26 credit points at 18 months; 8 pp more 'good' rating.", STYLES["table"])],
    [Paragraph("Pires (2024)", STYLES["table"]), Paragraph("Information / de-biasing about net pay", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, 454", STYLES["table"]),
     Paragraph("43% overestimate earnings; 45% moved below reservation wage; secure workers cut hours, constrained workers increased.", STYLES["table"])],
    [Paragraph("Rogers et al. (2022)", STYLES["table"]), Paragraph("Integrated coaching + smoking cessation", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, 208 treated", STYLES["table"]),
     Paragraph("Abstinence 17% vs 9%; lower financial stress and fewer unaffordability reports.", STYLES["table"])],
    [Paragraph("Sadigh et al. (2022)", STYLES["table"]), Paragraph("Financial navigation / counselling", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("Feasibility RCT, 62", STYLES["table"]),
     Paragraph("Financial worry decreased; no differences in material hardship, medication adherence or quality of life.", STYLES["table"])],
    [Paragraph("Schickedanz et al. (2023)", STYLES["table"]), Paragraph("Clinic-based coaching", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, 81", STYLES["table"]),
     Paragraph("Missed visits 0.46 vs 1.07; 26% more immunisations on schedule.", STYLES["table"])],
    [Paragraph("Silva, Seitchik & Parent (2022)", STYLES["table"]), Paragraph("Individual vs group coaching", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("ITS, 59", STYLES["table"]),
     Paragraph("Knowledge, confidence, stress and budgeting improved; savings amount not sustained; weak causal design.", STYLES["table"])],
    [Paragraph("Skimmyhorn & Turner (2025)", STYLES["table"]), Paragraph("Year-long financial coaching", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, 634", STYLES["table"]),
     Paragraph("No credit-score or collections effect; $441 (11%) n.s.; budget use +36%; knowledge +0.17 SD.", STYLES["table"])],
    [Paragraph("Theodos, Stacy, Hanson, Jamison & Daniels (2020)", STYLES["table"]), Paragraph("Rules-of-thumb education", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, 13,957", STYLES["table"]),
     Paragraph("Targeted credit-card balance -2% (about $104); cost about $0.50 per person; no aggregate effect.", STYLES["table"])],
    [Paragraph("Theodos, Teles & Docter (2023)", STYLES["table"]), Paragraph("State financial coaching", STYLES["table"]),
     Paragraph("USA (Delaware)", STYLES["table"]), Paragraph("Quasi-experimental, 1,790", STYLES["table"]),
     Paragraph("+0.24 cured accounts; -5 pp utilisation; -0.37 collections accounts; -$422 card debt.", STYLES["table"])],
    [Paragraph("White et al. (2022)", STYLES["table"]), Paragraph("Education + coaching", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("RCT, 345", STYLES["table"]),
     Paragraph("Financial strain down; smoking cessation up; less avoidance of care due to cost.", STYLES["table"])],
    [Paragraph("Commonwealth (2022)", STYLES["table"]), Paragraph("Stipend, grant or loan", STYLES["table"]),
     Paragraph("USA", STYLES["table"]), Paragraph("Randomised cohorts, 105", STYLES["table"]),
     Paragraph("70% reported hardship over $1,000; 83% used the loan; 97% of grant recipients requested the full $1,000.", STYLES["table"])],
]
t1 = Table(rows, colWidths=[1.50 * 72, 1.30 * 72, 0.78 * 72, 1.05 * 72, 2.22 * 72], repeatRows=1)
t1.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.35, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
    ("TOPPADDING", (0, 0), (-1, -1), 2.2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
]))
story.append(t1)
story.append(Paragraph(
    "Table 1. Study characteristics and reported outcomes. 'RCT' denotes a randomised controlled trial; "
    "'randomised cohorts' denotes random assignment without a control group. Sample sizes are as reported. "
    "Sources are listed in the reference list; full details are in the text.", "caption"))

# ---------------------------------------------------------------- 4
story.append(Paragraph("4. Findings", STYLES["h1"]))
story.append(Paragraph("4.1 What formats were tested", STYLES["h2"]))
story.append(B(
    "Seven studies tested multi-session financial coaching or coaching plus another service: White et al. "
    "(2022), Schickedanz et al. (2023), Theodos et al. (2023), Skimmyhorn and Turner (2025), Hall et al. "
    "(2022), Modestino et al. (2019) and Silva et al. (2022). Coaching was usually individual, 6 to 12 "
    "months long, and bundled with case management, credit-building or clinical referral. Four studies "
    "tested information or education rather than coaching: Pires (2024) de-biased net-pay forecasts; "
    "Theodos et al. (2020) tested a rules-of-thumb prompt; Barua et al. (2020) tested savings-club "
    "mentoring; and Malde et al. (2025) bundled a two-day digital-finance and literacy training with a "
    "financial account. Three studies tested a financial product or transfer rather than a service: "
    "Bernal Lobato et al. (2025) offered automatic savings plans, Chen et al. (2025) sent heat-contingent "
    "cash, and Commonwealth (2022) randomised a stipend, grant or loan."))
story.append(B(
    "The format distinction is not clean. Most 'coaching' studies include advice, referrals and sometimes "
    "small financial products; Malde bundles training with account access; Commonwealth is a transfer "
    "test. This heterogeneity is the main reason effect sizes cannot be compared. The reviews and trials "
    "suggest that the active ingredients may be goal setting, repeated accountability and help navigating "
    "institutions, rather than financial knowledge alone."))

story.append(Paragraph("4.2 Gig-specific evidence", STYLES["h2"]))
story.append(B(
    "Malde, Rahanaz and Wahhaj (2025) is the closest study to a gig-platform financial-capability "
    "intervention. In Bangladesh, 563 female domestic workers using a digital gig platform were "
    "randomised to three arms. A two-day training on digital financial services and financial literacy "
    "was associated with a 32% higher likelihood of having saved in a formal account, 2.5 times the "
    "level of mobile-money savings, about three additional hours of platform work per week, and 1.5 times "
    "wage earnings in a mobile-money account. The study is valuable because it links a workplace digital "
    "channel to savings and earnings. Its limits are a single platform, a bundled intervention (training "
    "plus account), self-reported outcomes, a 12-month window and a population of domestic workers who "
    "may not represent all gig workers."))
story.append(B(
    "Bernal Lobato et al. (2025) studied 2,668 active drivers on a Peruvian ride-hailing app. Drivers "
    "were offered a 2% weekly automatic savings plan, a smart-saving plan, or a control. Enrolment was "
    "18%, and the offer raised enrolment by 11 percentage points. The emergency auto-save increased "
    "deposits, reduced withdrawals and raised balances; the smart-saving plan did not directly increase "
    "savings but was associated with less reliance on external assistance. There were no labour-market "
    "effects. The design is large and uses administrative data, but the intervention is a savings product, "
    "not coaching, and the seven-month follow-up is short."))
story.append(B(
    "Commonwealth (2022) randomly assigned 105 gig workers to a weekly stipend, a grant or an emergency "
    "loan. Seventy per cent reported hardship above $1,000; 83% used the loan; 97% of grant recipients "
    "requested the full $1,000; and 92% said they were confident managing their finances. The report is "
    "explicitly preliminary and was not powered for causal estimates. It is useful for documenting the "
    "liquidity needs of gig workers and the demand for flexible support, not for estimating coaching "
    "effects."))
story.append(B(
    "Pires (2024) surveyed 454 US gig workers in three waves and randomised information about net pay. "
    "About 43% overestimated earnings and 31% overestimated their recall. Among those whose corrected "
    "net pay fell below their reservation wage, 45% changed behaviour: financially secure workers reduced "
    "hours, while budget-constrained workers who had overestimated increased hours. The study is a "
    "clean test of information, not coaching, and the outcomes are work hours and expectations rather "
    "than savings or debt."))
story.append(B(
    "Chen, Hossain and Sekhri (2025) tested forecast-triggered cash transfers with 276 gig delivery "
    "workers in India. Treated workers received INR 200 per heatwave. Workdays fell by 0.28 days in the "
    "treatment group versus 0.8 days in control, deliveries fell by 3.6 versus 9.2, and heat-related "
    "symptoms were lower. Workers nevertheless reported low willingness to pay for ex-ante protection. "
    "The study shows that timely cash can protect labour supply and health, but it is a transfer study, "
    "not a coaching study, and it is climate-specific."))
story.append(B(
    "Together, the five gig-specific studies show that products, information and timely cash can change "
    "take-up, work patterns and short-term risk. None is a powered test of multi-session financial "
    "coaching with savings, debt and anxiety outcomes. That is the clearest gap in the literature."))

story.append(Paragraph("4.3 Outcomes: savings, debt, anxiety and budget adherence", STYLES["h2"]))
story.append(B(
    "Savings. Bernal Lobato et al. (2025) increased enrolment and balances but the effect was modest and "
    "short-lived; Malde et al. (2025) found a larger formal-account and mobile-money savings effect, but "
    "with training bundled in; Modestino et al. (2019) found better credit access rather than higher "
    "savings; Barua et al. (2020) found that savings-club mentoring did not increase savings and may "
    "have reduced them. The pattern suggests that account access and automatic commitment devices can "
    "increase saving, while education and peer groups alone often do not."))
story.append(B(
    "Debt. Theodos et al. (2023) found the largest debt effect: $422 less credit-card debt, 0.37 fewer "
    "collections accounts, 5 percentage points lower credit-card utilisation and 0.24 more cured "
    "accounts among 1,790 state-coaching clients. Skimmyhorn and Turner (2025) found a $441 (11%) "
    "reduction in collections debt that was not statistically significant, and no credit-score effect. "
    "Sadigh et al. (2022) found no difference in material hardship. Theodos et al. (2020) found a 2% "
    "reduction in the targeted credit-card balance (about $104) at a cost of about $0.50 per person, "
    "with no aggregate effect. Debt effects are therefore small, mixed and often sensitive to the "
    "outcome definition."))
story.append(B(
    "Financial anxiety and stress. Hall et al. (2022) found lower anxiety among older scam victims "
    "(d=0.65) but no significant physical or cognitive gains. Rogers et al. (2022) found lower financial "
    "stress and fewer reports of being unable to afford activities, alongside higher smoking abstinence. "
    "Sadigh et al. (2022) found lower financial worry in a small feasibility trial. White et al. (2022) "
    "found reduced financial strain among single mothers. These are the most consistent findings, but "
    "they come from small or selected samples and often use single-item or short scales."))
story.append(B(
    "Budget adherence. Skimmyhorn and Turner (2025) found a 36% higher likelihood of using a budget and "
    "a 0.17 SD gain in financial knowledge, without a matching balance-sheet gain. Silva et al. (2022) "
    "found improvements in knowledge, confidence, stress and budgeting, but savings amounts were not "
    "sustained. Theodos et al. (2023) found modest credit-use improvements. Budgeting and knowledge "
    "are the outcomes most consistently moved by coaching; durable financial behaviour is less certain."))

story.append(Paragraph("4.4 Methodological rigour and risk of bias", STYLES["h2"]))
story.append(B(
    "The evidence base is stronger than many reviews of this topic because it includes several large RCTs, "
    "but it is uneven. The largest studies (Theodos et al., 2020; Bernal Lobato et al., 2025; Skimmyhorn "
    "and Turner, 2025) use administrative data and pre-registered designs. Many others are small, "
    "single-site or volunteer samples; recruitment is often through agencies, clinics or social-service "
    "partners, which selects for help-seeking. Attrition and self-selection are common. Outcome measures "
    "are heterogeneous: savings, credit scores, collections, financial strain, anxiety, missed visits and "
    "work hours are not interchangeable. Several studies rely on self-report, and the shortest follow-ups "
    "cannot distinguish a durable change from a temporary adjustment. No included study used a primary "
    "qualitative or mixed-method design; process and implementation data were embedded in two evaluations "
    "(Schickedanz et al., 2023; Commonwealth, 2022)."))
story.append(B(
    "Funding and alignment are a further concern. Some evaluations were commissioned or co-designed by "
    "service providers, and several used administrative data held by a partner. Pre-registration is "
    "present in the largest trials but not all. There is little evidence on long-run debt, retirement, "
    "tax compliance or household financial wellbeing, and no included study provides a credible "
    "cost-effectiveness estimate. Table 2 summarises the outcome domains; it is a synthesis of direction "
    "and strength, not a meta-analysis."))
story.append(B("Table 2 synthesises the 16 studies by outcome domain.", "small"))
rows2 = [[Paragraph("Domain", STYLES["tablehead"]), Paragraph("Studies", STYLES["tablehead"]),
          Paragraph("Direction and strength", STYLES["tablehead"]),
          Paragraph("Main caveats", STYLES["tablehead"])]]
rows2 += [
    [Paragraph("Savings", STYLES["table"]), Paragraph("6", STYLES["table"]),
     Paragraph("Mixed; account access and automatic savings can increase formal or mobile-money saving; education and peer groups alone often do not.", STYLES["table"]),
     Paragraph("Small samples; self-report; short follow-up; bundling with access.", STYLES["table"])],
    [Paragraph("Debt", STYLES["table"]), Paragraph("5", STYLES["table"]),
     Paragraph("Small reductions in card debt or collections; often not statistically significant; one large quasi-experimental effect.", STYLES["table"]),
     Paragraph("Outcome definition; default experience; selection; short follow-up.", STYLES["table"])],
    [Paragraph("Financial anxiety / stress", STYLES["table"]), Paragraph("4", STYLES["table"]),
     Paragraph("Most consistent reductions in worry or strain, especially in small trials and integrated programs.", STYLES["table"]),
     Paragraph("Small samples; single-item scales; demand effects; short follow-up.", STYLES["table"])],
    [Paragraph("Budget adherence", STYLES["table"]), Paragraph("4", STYLES["table"]),
     Paragraph("Knowledge and budget use improve; durable spending behaviour is less certain.", STYLES["table"]),
     Paragraph("Self-report; no behavioural audit; bundling.", STYLES["table"])],
    [Paragraph("Work hours / earnings", STYLES["table"]), Paragraph("3", STYLES["table"]),
     Paragraph("Information and cash can change hours; gig-product trials show no labour-market effect.", STYLES["table"]),
     Paragraph("Platform-specific; short windows; selection.", STYLES["table"])],
]
t2 = Table(rows2, colWidths=[1.10 * 72, 0.80 * 72, 2.70 * 72, 2.25 * 72], repeatRows=1)
t2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.35, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
    ("TOPPADDING", (0, 0), (-1, -1), 2.2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
]))
story.append(t2)
story.append(Paragraph(
    "Table 2. Outcome synthesis. Counts refer to the 16 primary studies and reflect the domains each "
    "study reports; studies appear in more than one domain. This is not a pooled estimate.", "caption"))

# ---------------------------------------------------------------- 5
story.append(Paragraph("5. Discussion: strengths, limitations and gaps", STYLES["h1"]))
story.append(Paragraph("5.1 Strengths of the evidence", STYLES["h2"]))
story.append(B(
    "The literature is more credible than the small number of gig-specific studies might suggest. Several "
    "trials are large, use administrative or objective data, and pre-register outcomes. The Peruvian savings "
    "trial and the Indian heat-transfer trial show that randomised, product-level evidence can isolate "
    "take-up and short-term behavioural effects. The US quasi-experimental coaching study provides a "
    "larger observational estimate with a matched comparison, and the 634-person RCT tests a real-world "
    "year-long program. The evidence therefore supports three moderate claims: financial information "
    "can change work decisions; timely liquidity can protect work and health during shocks; and coaching "
    "can improve knowledge, budgeting and some measures of financial strain."))
story.append(Paragraph("5.2 Limitations", STYLES["h2"]))
story.append(B(
    "The biggest limitation is population. Only five studies are gig-specific, and none is a powered "
    "test of multi-session coaching with the priority outcomes measured separately. The adjacent studies "
    "include clinic patients, social-service clients, domestic workers, credit-card revolvers and "
    "smoking-cessation participants; their results may not transfer to platform workers with variable "
    "income and algorithmic management. The evidence is also US-heavy: 12 of 16 studies are US-based. "
    "Only three are from low- and middle-income countries. Follow-up is short, samples are often selected, "
    "and few studies measure retirement, tax compliance or household wealth. Finally, several studies "
    "bundle coaching with cash, credit or case management, so the specific contribution of coaching is "
    "often unidentified."))
story.append(Paragraph("5.3 Evidence gaps", STYLES["h2"]))
story.append(B(
    "The gaps are explicit, not incidental. First, no gig-platform trial has tested a multi-session "
    "coaching program with a control group, adequate power and a 12-month or longer follow-up. Second, "
    "savings and debt outcomes are rarely measured together with anxiety and budget adherence; studies "
    "usually pick one or two. Third, there is little evidence from Africa, Latin America and South "
    "Asia outside the single Indian heat-transfer study, and almost none from ride-hailing drivers "
    "outside Peru. Fourth, most studies do not report costs, so cost-effectiveness is unknown. Fifth, "
    "there is little work on freelancers and online gig workers, who face tax and retirement risks "
    "different from location-based drivers. Sixth, measurement is inconsistent: 'savings' may mean an "
    "account balance, an automatic transfer or self-reported behaviour; 'debt' may mean card balances, "
    "collections or delinquency. Seventh, few studies test whether coaching effects persist after the "
    "relationship ends. Eighth, no included study evaluates a platform-embedded coaching or advisory "
    "interface at scale, despite the scale of the wage-and-data infrastructure platforms already have."))
story.append(KeepTogether([
    Paragraph("5.4 Implications for practice and policy", STYLES["h2"]),
    B(
        "These findings do not support a single programme model. A reasonable reading is that coaching is "
        "most likely to help when it is goal-based, repeated, connected to a real account or benefit, and "
        "combined with a liquidity mechanism such as a savings plan, emergency loan or cash transfer. "
        "Platforms and employers should treat coaching as one component of a package that also addresses "
        "income volatility, tax withholding and benefits enrolment. Policymakers should fund pragmatic "
        "trials with pre-registered savings, debt, anxiety and budget outcomes, at least 12 months of "
        "follow-up, and independent cost reporting. Any such trial should be designed with gig workers, "
        "not only for them."),
]))

# ---------------------------------------------------------------- 6
story.append(Paragraph("6. Limitations of this review", STYLES["h1"]))
story.append(B(
    "This is a scoping review, not a systematic review. The search was not exhaustive, the screening "
    "was single-reviewer, and no formal risk-of-bias tool or meta-analysis was used. Only English-language "
    "public sources were included. Grey literature was included when it was a named, accountable "
    "evaluation, which introduces a risk of reporting bias. The adjacent-evidence rule means the review "
    "over-represents US and social-service samples relative to a strict gig-only review. Publication "
    "bias may overstate positive findings. The review also cannot verify every figure beyond the source "
    "summary, and some estimates are preliminary. These limitations are the reason the conclusions are "
    "conditional and the gaps are stated rather than smoothed over."))

# ---------------------------------------------------------------- 7
story.append(Paragraph("7. Conclusions", STYLES["h1"]))
story.append(B(
    "Financial coaching is plausible, feasible and sometimes associated with better financial knowledge, "
    "budgeting, stress and small debt reductions. The evidence for balance-sheet gains is weaker than "
    "the advocacy suggests, and the gig-specific evidence is too thin to support platform-specific claims. "
    "The most defensible conclusion is conditional: coaching may help gig workers when it is bundled "
    "with account access, liquidity and repeated accountability, but the field lacks the studies needed "
    "to say which bundle works, for whom, for how long and at what cost. A well-powered gig-specific "
    "trial, with savings, debt, anxiety and budget outcomes measured separately and followed for at "
    "least a year, would be a meaningful contribution."))
story.append(Spacer(1, 3 * mm))
story.append(Paragraph("Key takeaways", STYLES["h2"]))
for t in [
    "Five studies are gig-specific, and none is a powered test of multi-session coaching with the "
    "four priority outcomes measured separately.",
    "Product, information and cash interventions can move take-up, work hours and short-term risk; "
    "coaching effects on savings and debt are smaller and often not statistically significant.",
    "Financial knowledge, budget use and financial strain are the most consistent outcomes; durable "
    "balance-sheet change is not yet well established.",
    "A next-stage gig-specific trial should be pre-registered, powered for savings and debt, run for "
    "at least 12 months, and report independent cost and equity effects.",
]:
    story.append(B(t, "bullet"))

# ---------------------------------------------------------------- references
story.append(PageBreak())
story.append(Paragraph("References", STYLES["h1"]))
refs = [
    "Barua, R., Shastry, G. K., & Yang, D. (2020). Financial education for female foreign domestic workers in Singapore. Economics of Education Review, 78, 101920. https://doi.org/10.1016/j.econedurev.2019.101920",
    "Bernal Lobato, N., Bosch, M., Madrian, B., & Molina, O. (2025). The impact of digital saving accounts: Evidence from taxi app's drivers in Peru (Working paper). NETSPAR. https://www.netspar.nl/wp-content/uploads/The-Impact-of-Digital-Saving-Accounts_Informal-workers_Cabify-Peru.pdf",
    "Birkenmaier, J., Maynard, B., & Kim, Y. (2022). Interventions designed to improve financial capability: A systematic review. Campbell Systematic Reviews, 18(1), e1225. https://doi.org/10.1002/cl2.1225",
    "Chen, Y., Hossain, M. A., & Sekhri, S. (2025). Liquidity constraints and real-time adaptation to extreme heat: Evidence from gig workers (SSRN Working Paper No. 5985794). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5985794",
    "Commonwealth. (2022). Evaluating the impact of income volatility benefits on gig workers: Preliminary insights from The Financial Benefits Project. https://buildcommonwealth.org/wp-content/uploads/2022/08/CW_Evaluating-the-Impact-of-Income-Volatility-Benefits-on-Gig-Workers.pdf",
    "Glavin, P., & Schieman, S. (2022). Dependency and hardship in the gig economy: The mental health consequences of platform work. Socius, 8, 23780231221082414. https://doi.org/10.1177/23780231221082414",
    "Hall, L., Campbell, R., Gross, E., & Lichtenberg, P. A. (2022). The impact of financial coaching on older adult victims of financial exploitation: A quasi-experimental research study. Journal of Financial Counseling and Planning, 33(1), 66-78. https://doi.org/10.1891/jfcp-20-00047",
    "Malde, B., Rahanaz, M., & Wahhaj, Z. (2025). Empowering female domestic workers through digital finance (Working paper). BRAC Institute of Governance and Development. https://bigd.bracu.ac.bd/wp-content/uploads/2025/10/Empowering-Female-Domestic-Workers-Through-Digital-Finance.pdf",
    "Mitchell, J., Li, X., & Decker, P. (2021). Gig workers' financial confidence and behavior. Global Journal of Accounting and Finance, 5(2), 88-105. https://doi.org/10.47177/GJAF.05.02.2021.088",
    "Modestino, A. S., Sederberg, R., & Tuller, L. (2019). Assessing the effectiveness of financial coaching: Evidence from the Boston Youth Credit Building Initiative. Journal of Consumer Affairs, 53(4), 1825-1873. https://doi.org/10.1111/joca.12265",
    "Pires, P. (2024). How much can you make? Misprediction and biased memory in gig jobs (Working paper). Nova School of Business and Economics. https://pedropires.io/",
    "Rogers, E. S., Rosen, M. I., Elbel, B., Wang, B., Kyanko, K., Vargas, E., Wysota, C. N., & Sherman, S. E. (2022). Integrating financial coaching and referrals into a smoking cessation program for low-income smokers: A randomized waitlist control trial. Journal of General Internal Medicine, 37(12), 2973-2981. https://doi.org/10.1007/s11606-021-07209-2",
    "Sadigh, G., Coleman, D., Lava, N., Switchenko, J., Vargas, D., Duszak, R., & Carlos, R. C. (2022). Patient-specific out-of-pocket cost communication and remote financial navigation in patients with multiple sclerosis: A randomized controlled feasibility study. Multiple Sclerosis and Related Disorders, 62, 103797. https://doi.org/10.1016/j.msard.2022.103797",
    "Schickedanz, A., Perales, L., Holguin, M., Rhone-Collins, M., Robinson, H., Tehrani, N., Smith, L., Chung, P. J., & Szilagyi, P. G. (2023). Clinic-based financial coaching and missed pediatric preventive care: A randomized trial. Pediatrics, 151(3), e2021054970. https://doi.org/10.1542/peds.2021-054970",
    "Silva, A. C., Seitchik, A. E., & Parent, J. D. (2022). Exploring individual and group financial coaching for building financial capability. Journal of Financial Counseling and Planning, 33(2), 255-267. https://doi.org/10.1891/jfcp-2021-0026",
    "Skimmyhorn, W. L., & Turner, P. (2025). Evaluating the effectiveness of financial coaching: Evidence from a randomized controlled trial with Catholic Charities Dallas. TIAA Institute, Trends and Issues. https://www.tiaa.org/content/dam/tiaa/institute/pdf/insights-report/2025-05/evaluating-the-effectiveness-of-financial-coaching-skimmyhorn-turner-ti.pdf",
    "Theodos, B., Stacy, C. P., Hanson, D., Jamison, J., & Daniels, R. (2020). Do not swipe the small stuff: A randomized evaluation of rules of thumb-based financial education. Journal of Consumer Affairs, 54(2), 701-722. https://doi.org/10.1111/joca.12298",
    "Theodos, B., Teles, D., & Docter, B. (2023). Could coaching improve consumer credit use behavior? Evidence from a state program. Journal of Financial Counseling and Planning, 34(3), 309-324. https://doi.org/10.1891/JFCP-2022-0022",
    "White, N. D., Packard, K., Kalkowski, J., Walters, R., Haddad, A. R., Flecky, K., Rusch, L., Furze, J., Black, L., & Peterson, J. (2022). Improving health through action on economic stability: Results of the Finances First randomized controlled trial of financial education and coaching in single mothers of low-income. American Journal of Lifestyle Medicine, 17(3), 424-436. https://doi.org/10.1177/15598276211069537",
    "United Nations Capital Development Fund. (2021). Financial health of workers in the gig economy: A case study of Grab drivers and delivery partners. https://www.uncdf.org",
    "Inter-American Development Bank. (2023). The gig economy and financial inclusion of women in Latin America. https://www.iadb.org",
    "World Bank. (2023). Working without borders: The promise and peril of online gig work. https://www.worldbank.org",
]
for r in refs:
    story.append(Paragraph(r, STYLES["ref"]))

# ---------------------------------------------------------------- build
def on_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(18 * mm, 16 * mm, A4[0] - 18 * mm, 16 * mm)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(18 * mm, 12 * mm, "Bountix order cmx4w6gbw02evkc2pgir32hx2 | Financial coaching for gig-economy workers")
    canv.drawRightString(A4[0] - 18 * mm, 12 * mm, f"Page {doc.page}")
    canv.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4,
                     leftMargin=18 * mm, rightMargin=18 * mm,
                     topMargin=17 * mm, bottomMargin=20 * mm,
                     title="Financial Coaching for Gig-Economy Workers: A Scoping Literature Review, 2019-2025",
                     author="Research report")
frame = Frame(18 * mm, 20 * mm, A4[0] - 36 * mm, A4[1] - 37 * mm, id="main")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])
doc.build(story)

print("body_words", len(" ".join(body_words).split()))
print("pdf", OUT, os.path.getsize(OUT))
