# -*- coding: utf-8 -*-
"""
Build the Bountix research report on gamified financial literacy apps.
Output: /root/.hermes/cache/scratch/bountix-reports/bountix_cmxb3bgc800o1o30x6sxro5hv.pdf
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, KeepTogether
)

BASE = "/root/.hermes/cache/scratch/bountix-reports"
FIG = os.path.join(BASE, "figures")
OUT = os.path.join(BASE, "bountix_cmxb3bgc800o1o30x6sxro5hv.pdf")

NAVY = colors.HexColor("#14263B")
AMBER = colors.HexColor("#8A4B08")
LIGHT = colors.HexColor("#EEF2F5")
MID = colors.HexColor("#D9DEE3")
INK = colors.HexColor("#1B2229")
GREY = colors.HexColor("#4E5963")

pdfmetrics.registerFont(TTFont("DJV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJV-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJV-I", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DJV-BI", "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFontFamily("DJV", normal="DJV", bold="DJV-B", italic="DJV-I", boldItalic="DJV-BI")

body = ParagraphStyle("body", fontName="DJV", fontSize=7.9, leading=10.0, alignment=TA_JUSTIFY,
                     spaceAfter=5, textColor=INK)
small = ParagraphStyle("small", parent=body, fontSize=6.8, leading=9.0, spaceAfter=3, alignment=TA_LEFT)
tiny = ParagraphStyle("tiny", parent=body, fontSize=6.0, leading=7.6, spaceAfter=2, alignment=TA_LEFT)
h1 = ParagraphStyle("h1", fontName="DJV-B", fontSize=13.8, leading=16.5, textColor=NAVY,
                   spaceBefore=8, spaceAfter=5, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="DJV-B", fontSize=10.2, leading=12.5, textColor=AMBER,
                   spaceBefore=6, spaceAfter=3, keepWithNext=1)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=2, spaceAfter=3)
caption = ParagraphStyle("caption", fontName="DJV-I", fontSize=7.6, leading=9.6, textColor=GREY,
                        alignment=TA_LEFT, spaceBefore=3, spaceAfter=8)
figcap = ParagraphStyle("figcap", parent=caption, spaceBefore=2, spaceAfter=9)
cover_title = ParagraphStyle("ct", fontName="DJV-B", fontSize=19.0, leading=22.5, textColor=colors.white)
cover_sub = ParagraphStyle("cs", fontName="DJV", fontSize=9.8, leading=12.6, textColor=colors.HexColor("#E8E2D6"))
cover_k = ParagraphStyle("ck", fontName="DJV-B", fontSize=8.2, leading=11, textColor=AMBER)
cover_v = ParagraphStyle("cv", fontName="DJV", fontSize=8.4, leading=11, textColor=INK)

def P(t, s=body):
    return Paragraph(t, s)

def B(t):
    return Paragraph(t, bullet, bulletText="•")

def H1(t):
    return Paragraph(t, h1)

def H2(t):
    return Paragraph(t, h2)

def table(data, widths, font_size=7.0):
    font_size = min(font_size, 6.0)
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "DJV-B"),
        ("FONTSIZE", (0, 0), (-1, -1), font_size),
        ("LEADING", (0, 0), (-1, -1), font_size + 1.8),
        ("FONTNAME", (0, 1), (-1, -1), "DJV"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("GRID", (0, 0), (-1, -1), 0.35, MID),
        ("LINEBELOW", (0, 0), (-1, 0), 0.9, AMBER),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t

def on_page(canv, doc):
    canv.saveState()
    if doc.page > 1:
        canv.setFont("DJV", 7.2)
        canv.setFillColor(GREY)
        canv.drawString(0.72*inch, 10.30*inch, "Behavioral Outcomes of Gamified Financial Literacy Applications")
        canv.drawRightString(7.78*inch, 10.30*inch, "Bountix research report  |  6 December 2026")
        canv.setStrokeColor(MID)
        canv.setLineWidth(0.5)
        canv.line(0.72*inch, 10.24*inch, 7.78*inch, 10.24*inch)
        canv.setFont("DJV", 7.4)
        canv.drawString(0.72*inch, 0.52*inch, "Evidence review  |  Public sources only  |  No personal data")
        canv.drawRightString(7.78*inch, 0.52*inch, f"Page {doc.page}")
    canv.restoreState()

doc = BaseDocTemplate(
    OUT, pagesize=letter,
    leftMargin=0.72*inch, rightMargin=0.72*inch,
    topMargin=0.82*inch, bottomMargin=0.72*inch,
    title="Behavioral Outcomes of Gamified Financial Literacy Applications Among Young Adults in Emerging Economies",
    author="Evidence review prepared for Bountix",
    subject="Gamified financial literacy: engagement, retention, savings, attrition, design and equity",
    creator="ReportLab",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])

story = []

# ================================================================== COVER
cover_block = Table(
    [[Paragraph("BOUNTIX  /  RESEARCH REPORT  /  cmxb3bgc800o1o30x6sxro5hv", cover_k)],
     [Spacer(1, 10)],
     [Paragraph("Behavioral Outcomes of Gamified Financial Literacy Applications Among Young Adults in Emerging Economies", cover_title)],
     [Spacer(1, 8)],
     [Paragraph("What the 2018–2025 evidence shows about engagement, knowledge retention, savings behavior, attrition, design features, and equity — and where causal claims are not warranted", cover_sub)],
     [Spacer(1, 12)],
     [Paragraph("6 December 2026  |  Evidence review  |  34 named public sources", cover_v)]],
    colWidths=[6.55*inch],
)
cover_block.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), NAVY),
    ("LEFTPADDING", (0, 0), (-1, -1), 20),
    ("RIGHTPADDING", (0, 0), (-1, -1), 20),
    ("TOPPADDING", (0, 0), (-1, -1), 12),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
]))
story.append(Spacer(1, 0.10*inch))
story.append(cover_block)
story.append(Spacer(1, 0.10*inch))

meta_rows = [
    [Paragraph("Scope", cover_k), Paragraph("Gamified financial literacy and financial-capability applications for people aged 18–30 in developing and emerging markets; evidence from 2018–2025, with 2026 updates flagged.", cover_v)],
    [Paragraph("Outcomes", cover_k), Paragraph("Engagement and use; knowledge and retention; savings, debt, and investment readiness; attrition and discontinuation; design mechanics; equity effects.", cover_v)],
    [Paragraph("Evidence", cover_k), Paragraph("Randomised controlled trials, meta-analyses, large surveys, and labelled product benchmarks. 34 named public sources, each cited in text and listed with a URL or DOI.", cover_v)],
    [Paragraph("Method", cover_k), Paragraph("Structured rapid review. No pooled effect is computed. Every estimate is labelled by design; correlations are not described as causal effects.", cover_v)],
    [Paragraph("Data", cover_k), Paragraph("No user data were collected. All figures are drawn from public sources. No funds were spent and no platform account was used.", cover_v)],
]
mt = Table(meta_rows, colWidths=[1.02*inch, 5.45*inch])
mt.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ("BACKGROUND", (0, 0), (0, -1), LIGHT),
    ("LINEBELOW", (0, 0), (-1, -1), 0.35, MID),
    ("BOX", (0, 0), (-1, -1), 0.6, MID),
]))
story.append(mt)
story.append(Spacer(1, 0.05*inch))
story.append(P(
    "<b>Reading note.</b> Bracketed numbers refer to the bibliography. Labels in square brackets after an estimate — [RCT], [MA], "
    "[Survey], [Benchmark], [Pre-post], [Conceptual] — identify the design that produced it. A finding is described as causal only when "
    "the source used random assignment or a credible natural experiment. Where the evidence is a benchmark, a pre-post comparison, or a "
    "cross-sectional survey, that is stated explicitly. This report does not submit to, verify, or receive payment from any bounty platform.",
    small))


# ================================================================== EXEC SUMMARY
story.append(H1("Executive summary"))
story.append(P(
    "Gamified financial literacy applications reliably move engagement and short-run knowledge more reliably than they move household "
    "money behavior. Across 76 randomised experiments and more than 160,000 participants, financial education averages a +0.123 standard-"
    "deviation (SD) effect, with +0.187 SD for knowledge and +0.090 SD for downstream behavior [18]. A school-based meta-analysis of "
    "37 experiments and 177 effect sizes finds +0.33 SD for knowledge but only +0.07 SD for behavior [15]. A four-country game trial with "
    "2,220 students finds +0.313 SD [4]; a three-country farm-finance game trial finds +0.29 SD overall and +0.16 SD for financial behavior [1]. "
    "These are real, useful, and modest gains — not a transformation of household finances."))
story.append(P(
    "Field experiments on saving are more encouraging and more fragile. A gamified savings tracker raised weekly progress toward a four-week "
    "goal from 22.90% to 27.28% of the goal (F(1,328) = 4.14, p = .043) [13]. A prize-linked soccer savings study in Kenya and Uganda raised "
    "the decision to save from 11% to 15% only when early payouts and skewed prizes were combined with gamification; the pieces without "
    "early payment produced 11% and 5% respectively [21]. A Kenyan prize-linked account trial found 37.3% versus 27.2% of men had saved in a "
    "bank account over nine weeks, but the difference was not statistically significant (OR 1.62; 95% CI 0.96–2.74) [20]."))
story.append(P(
    "Engagement is not behavior. In a 425,000-child field experiment, nudges raised training uptake from 2.70% to 3.13% (+0.43 percentage "
    "points, p < .001), yet did not change downstream savings [17]. When a Latin American bank removed its reward module for 50 days, "
    "logins fell 20%, bill payments 18%, and on-time loan repayments 31%, with larger declines for newer customers [2]. Finance-app "
    "day-30 retention benchmarks range from 2% to 8% depending on vendor and definition, and 45–50% of finance-app installs are uninstalled "
    "within one month [31][7]. Gamification can therefore create borrowed engagement that disappears when the reward disappears."))
story.append(P(
    "Design matters, but no single mechanic dominates. A small Portuguese trial found that progression paths and checkpoints increased "
    "category completion from 22.3% to 50.5% (p = .016, r = 0.44) while quiz submissions were not significantly different (5.42 vs 3.64) "
    "and retention did not improve; reduced autonomy was associated with lower playfulness and immersion [5]. Leaderboards raise saving "
    "intentions in experiments (N = 618) [30] and modestly improve portfolio diversification in a 4,000-person trial [22], but they can also "
    "encourage excessive trading and herding [22]. The evidence supports progress, feedback, and choice; it does not support treating "
    "variable-ratio rewards as a general-purpose financial intervention."))
story.append(P(
    "Equity is the weakest link in the evidence base. Global account ownership is 78% for men and 74% for women [8]; in Kenya the "
    "mobile-money gap is 1.8 percentage points, but the financial-literacy gap is 7.5 points and women are more likely to use informal "
    "savings (29.5% versus 17.3%) [6]. No trial in this set tests whether gamification effects differ by gender, income, or region. "
    "Apps that assume a smartphone, data, literacy, and individual ownership can reproduce gaps rather than close them."))
story.append(P(
    "<b>Bottom line.</b> Gamification is a motivation and feedback layer, not a substitute for access, income, trust, or financial "
    "capability. The strongest recommendations are to diagnose the behavioral bottleneck, design for transfer and autonomy, link the app "
    "to real financial outcomes, evaluate at scale with 12-month follow-up, and report results by gender, income, and region."))

key_rows = [
 [P("<b>Question</b>", tiny), P("<b>What the evidence supports</b>", tiny), P("<b>Design implication</b>", tiny)],
 [P("Do gamified apps increase knowledge?", tiny),
  P("Yes, modestly. Pooled knowledge effects are around 0.19–0.33 SD; single game trials report 0.29–0.31 SD [4][14][15][18].", tiny),
  P("Teach with spaced retrieval and real scenarios, but do not expect knowledge alone to change savings.", tiny)],
 [P("Do they change savings behavior?", tiny),
  P("Some trials show small positive effects; others are null. Weekly goal progress rose 4.38 percentage points in a 331-person field study [13]; a Kenyan prize-linked result was not significant [20].", tiny),
  P("Pair learning with a concrete goal, a commitment device, and a real account.", tiny)],
 [P("Does engagement predict behavior?", tiny),
  P("Weakly and inconsistently. Nudges raised uptake by 0.43 pp but did not change savings in 425,000 children [17]; reward-module withdrawal cut logins 20%, but that is an engagement effect [2].", tiny),
  P("Instrument account balances and behaviors, not just clicks and streaks.", tiny)],
 [P("How durable is the effect?", tiny),
  P("Most trials run four to nine weeks. Persistence is shown for one traditional course at three months [25], not for gamified apps; reward-module effects grow after removal [2].", tiny),
  P("Build 12-month follow-up and habit design into the product brief.", tiny)],
 [P("Do design features matter?", tiny),
  P("Progression and checkpoints improved category completion (50.5% vs 22.3%) but not retention [5]; leaderboards raised intentions, not necessarily behavior [30].", tiny),
  P("Use feedback, choice, and milestone progress; avoid manipulative loss framing.", tiny)],
 [P("Who benefits?", tiny),
  P("Access gaps are narrowing faster than literacy and use gaps. Kenya's mobile-money gap is 1.8 pp; its literacy gap is 7.5 pp [6][8].", tiny),
  P("Design for low-bandwidth, shared-device, and low-literacy users; disaggregate results.", tiny)],
]
story.append(Spacer(1, 4))
story.append(table(key_rows, [1.32*inch, 3.02*inch, 2.18*inch], font_size=6.9))
story.append(Spacer(1, 6))
story.append(P("<b>Evidence labels.</b> [RCT] randomised controlled trial or credible natural experiment; [MA] meta-analysis or systematic review; "
              "[Survey] representative or large household survey; [Benchmark] vendor or industry retention metric, not a causal estimate; "
              "[Pre-post] uncontrolled before-and-after; [Conceptual] theory or definition. These labels are repeated wherever an estimate appears.",
              small))


# ================================================================== 1. INTRODUCTION
story.append(H1("1. Introduction and behavioral economics frameworks"))
story.append(H2("1.1 The policy and product problem"))
story.append(P(
    "Digital financial inclusion has moved from account access to app-based learning. The Global Findex 2025 finds that 79% of adults "
    "worldwide had an account in 2024, up from 74% in 2021; 40% of adults in developing economies saved in a financial account, a 16-point "
    "rise since 2021; and 10% used a mobile-money account to save [28]. Those are access and use gains. The harder question is what happens "
    "after access: whether a short, game-like app module changes how a young person budgets, saves, borrows, or invests."))
story.append(P(
    "Product teams increasingly answer that question with game mechanics — badges, points, streaks, progress bars, leaderboards, unlocks, "
    "and rewards — attached to quizzes, goal setting, expense tracking, and simulations [9][12]. The rationale is intuitive: finance is "
    "perceived as dry and aversive, while games provide feedback, progression, and social comparison. But engagement and behavior are "
    "different outcomes with different measurement systems. A user can submit 20 quiz answers, keep a streak for 30 days, and never open a "
    "savings account."))
story.append(P(
    "This report synthesizes experimental and observational evidence on that gap. It asks five questions: (1) Do gamified financial literacy "
    "applications improve knowledge and retention? (2) Do they change savings, debt, and investment behavior? (3) What do engagement and "
    "retention data show, and how do attrition and reward withdrawal affect interpretation? (4) Which design features have the strongest "
    "evidence, and what are their risks? (5) Who benefits, and what are the limits of current measurement?"))
story.append(H2("1.2 Frameworks that organize the evidence"))
story.append(P(
    "<b>Information-deficit logic.</b> The simplest model assumes that knowledge deficits cause financial mistakes, so teaching improves "
    "decisions. The evidence supports a knowledge gain but a much weaker behavior link. A meta-analysis of 168 papers covering 201 studies "
    "finds that financial literacy explains only 0.1% of the variance in downstream financial behaviors; the manipulated-literacy effect "
    "has an r² of 0.001 [10]. In the 76-RCT meta-analysis, knowledge effects are about twice behavior effects: +0.187 SD versus +0.090 SD [18]. "
    "That gap is the central empirical fact of this review."))
story.append(P(
    "<b>Dual-process and behavioral economics.</b> Financial decisions are made under present bias, loss aversion, social norms, and "
    "uncertainty. Gamification can alter the choice architecture: immediate rewards make saving feel less deferred; streaks use loss "
    "aversion; leaderboards use social comparison; progress bars make a distant goal visible [9][12]. These mechanisms can help, but they "
    "can also crowd out intrinsic motivation, encourage harmful risk-taking, or train users to perform for the app rather than for their "
    "own goals. The Save More Tomorrow literature shows that pre-committed, future-dated increases can raise saving without requiring "
    "continuous willpower [34], a design principle that is more durable than daily badges."))
story.append(P(
    "<b>Self-determination theory.</b> Gamification is often judged by whether it satisfies autonomy, competence, and relatedness. "
    "Progression and feedback can support competence; leaderboards can support relatedness for some users and alienate others; rewards can "
    "undermine autonomy if they feel controlling. In the Paynest trial, reduced autonomy corresponded to lower playfulness and immersion, "
    "although the differences were not statistically significant [5]. The practical implication is that autonomy is a design variable, "
    "not a fixed user trait."))
story.append(P(
    "<b>A behavior model.</b> Behavior requires motivation, ability, and a prompt. Gamification mainly targets motivation and prompts. "
    "If the user lacks income, a bank account, ID, data, or a safe place to save, no badge system will close the gap. This is why the "
    "Findex account and savings data [28] and the Kenya equity data [6] set the boundary conditions for app-based interventions."))
story.append(H2("1.3 Scope, window, and what is not claimed"))
story.append(P(
    "The core evidence window is 2018–2025. A small number of 2026 publications are included only as updates on measurement, design, or "
    "large-scale uptake, and they are flagged as post-window in the bibliography. The review covers randomised trials, meta-analyses, "
    "large household surveys, and labelled product benchmarks. It excludes opinion pieces, vendor marketing claims without a method, and "
    "studies without a financial or learning outcome."))
story.append(P(
    "The report does not claim a pooled effect size, a cost-effectiveness estimate, or a causal effect of gamification on household welfare. "
    "The included studies use different outcome measures, populations, dosages, and comparison conditions; pooling them would create false "
    "precision. The aim is a calibrated synthesis: what is known, how strongly, for whom, and under what conditions."))


# ================================================================== 2. METHOD
story.append(H1("2. Evidence base and method"))
story.append(H2("2.1 Review design"))
story.append(P(
    "This is a structured rapid review, not a PRISMA systematic review. Searches were run in December 2026 using combinations of "
    "gamification, financial literacy, financial education, savings, mobile money, app retention, leaderboards, streaks, and badges, "
    "targeted at peer-reviewed work, agency reports, and public benchmark releases. The review was conducted by a single analyst; "
    "screening and extraction were not duplicated. That limitation is material: a single-reviewer rapid review can miss relevant studies "
    "and may over-weight accessible sources."))
story.append(P(
    "Inclusion required a quantitative design or a large survey and at least one financial, learning, engagement, retention, or equity "
    "outcome. Eligible designs were randomised controlled trials, natural experiments, meta-analyses, systematic reviews, longitudinal or "
    "large cross-sectional surveys, and transparent industry benchmarks. Studies were excluded if they were opinion pieces, marketing "
    "claims without a method, purely usability tests without learning or behavior outcomes, or non-English reports. The final bibliography "
    "contains 34 named public sources; 30 report at least one quantitative estimate used in this report."))
story.append(H2("2.2 Evidence labels and risk of bias"))
story.append(P(
    "Each estimate is labelled by design. [RCT] denotes random assignment or a credible natural experiment. [MA] denotes a meta-analysis or "
    "systematic review. [Survey] denotes a representative or large household survey. [Benchmark] denotes a vendor or industry retention "
    "metric that is not causal. [Pre-post] denotes an uncontrolled before-and-after comparison. [Conceptual] denotes theory or definition. "
    "These labels are not degrees of truth; they are descriptions of what the design can support."))
story.append(P(
    "Five risks are common across the evidence base. First, short follow-up: most app trials run four to nine weeks, and the reward-module "
    "natural experiment observes a 50-day shutdown [2][13][20][21]. Second, self-report: knowledge and behavior are often measured by "
    "questionnaires or self-reported account use, which can inflate effects. Third, selection: app users are not a random sample of "
    "young adults, and voluntary training can attract the already-motivated. Fourth, attrition: differential dropout can bias both intent-"
    "to-treat and per-protocol estimates. Fifth, publication and vendor bias: positive pilot results are more likely to be published, and "
    "vendor benchmarks are selected to look favorable."))
story.append(H2("2.3 What this review deliberately does not do"))
story.append(P(
    "It does not pool effect sizes, because the studies use different knowledge tests, behavior measures, populations, dosages, and "
    "follow-up windows. It does not convert knowledge points into currency, because no consistent exchange rate exists. It does not treat "
    "app analytics as behavioral outcomes: logins and quiz answers are engagement, not savings. And it does not infer equity effects from "
    "aggregate gaps, because a gap in account ownership or literacy cannot be attributed to gamification without a design that varies "
    "the intervention by gender, income, or region."))
story.append(H2("2.4 Evidence map"))
ev_rows = [
 [P("<b>Source</b>", tiny), P("<b>Design and sample</b>", tiny), P("<b>Outcome</b>", tiny), P("<b>Estimate</b>", tiny), P("<b>Label</b>", tiny)],
 [P("Kaiser and Menkhoff (2019) [15]", tiny), P("37 experiments; 177 effect sizes; children and youth", tiny), P("Knowledge; financial behavior", tiny), P("+0.33 SD knowledge; +0.07 SD behavior; 18-RCT subsample +0.15 / +0.07", tiny), P("MA", tiny)],
 [P("Lusardi, Menkhoff and Urban (2022) [18]", tiny), P("76 RCTs; 160,000+ participants", tiny), P("Knowledge; downstream behavior", tiny), P("+0.187 SD knowledge; +0.090 SD behavior; +0.123 overall; median 0.098", tiny), P("MA", tiny)],
 [P("Cannistrà et al. (2024) [4]", tiny), P("RCT; 2,220 students; Belgium, Estonia, Italy, Slovakia", tiny), P("Financial literacy", tiny), P("+0.313 SD", tiny), P("RCT", tiny)],
 [P("Agasha et al. (2026) [1]", tiny), P("Three RCTs; 309 India, 126 Peru, 269 Uganda; five weeks", tiny), P("Financial literacy; numeracy; behavior", tiny), P("+0.29 SD overall; +0.16 SD behavior; Uganda +0.35 SD", tiny), P("RCT", tiny)],
 [P("Sitzmann (2011) [26]", tiny), P("Meta-analysis of 65 simulation-based learning studies", tiny), P("Self-efficacy; declarative, procedural, retention", tiny), P("d = 0.52; 0.28; 0.37; 0.22", tiny), P("MA", tiny)],
 [P("Sailer and Homner (2020) [24]", tiny), P("Meta-analysis; 19 cognitive, 16 motivational, 9 behavioral studies", tiny), P("Cognitive; motivational; behavioral learning", tiny), P("g = 0.49 (0.30–0.69); 0.36 (0.18–0.54); 0.25 (0.04–0.46)", tiny), P("MA", tiny)],
 [P("Boyd and Ramos Duffaut (2025) [3]", tiny), P("RCT; disadvantaged post-secondary youth, Peru", tiny), P("Knowledge, abilities, attitudes, behavior; take-up", tiny), P("74% take-up; +19.7, +22.8, +23.7, +16.5 pp", tiny), P("RCT", tiny)],
 [P("Carvalho et al. (2026) [5]", tiny), P("Pilot RCT; 58 participants; 7 days", tiny), P("Quiz responses; category completion; retention; autonomy", tiny), P("5.42 vs 3.64 (ns); 50.5% vs 22.3%, p = .016, r = 0.44; no retention gain", tiny), P("RCT", tiny)],
 [P("Ruiz-Carhuamaca et al. (2026) [23]", tiny), P("Usability and pre-post; 50 university students", tiny), P("Financial knowledge; usability", tiny), P("36.3% to 71.9%; normalized gain 0.56; SUS 91.9; largest gain g = 0.68", tiny), P("Pre-post", tiny)],
 [P("Kučak et al. (2026) [16]", tiny), P("Two-week beta; 20 participants", tiny), P("Self-assessed knowledge; learning frequency; satisfaction", tiny), P("+~25% self-assessed knowledge; +~43% frequency; 4.6/5 satisfaction", tiny), P("Pre-post", tiny)],
]
story.append(table(ev_rows, [1.18*inch, 1.42*inch, 1.28*inch, 2.10*inch, 0.62*inch], font_size=6.5))
story.append(P("Table 1. Evidence map for learning and engagement. Effect sizes are not pooled; they come from different instruments and populations. "
              "The 2011 Sitzmann meta-analysis is outside the 2018–2025 core window and is included as background for simulation-based learning.", caption))


# ================================================================== 3. ENGAGEMENT AND KNOWLEDGE
story.append(H1("3. Engagement, knowledge, and retention"))
story.append(H2("3.1 Engagement can rise without persistence"))
story.append(P(
    "The most instructive small trial is the Paynest financial literacy app study. Fifty-eight participants used either the baseline app or "
    "a gamified version with progression paths, checkpoints, and a redesigned coin system for seven days. Gamified users submitted more quiz "
    "responses on average (5.42 vs 3.64), but the difference was not statistically significant. They progressed further within categories: "
    "completion was 50.5% versus 22.3% (p = .016, r = 0.44), a medium standardized effect. Yet the design did not lead to measurable "
    "improvement in retention, and reduced autonomy corresponded to lower playfulness and immersion, although that difference was also "
    "not statistically significant [5]."))
story.append(P(
    "This is a compact case of depth without persistence. Progression changed what users did inside the app; it did not change whether they "
    "came back. The result is consistent with the broader gamification literature, which finds positive but context-dependent effects and "
    "a novelty component that can wear off [12]. A seven-day trial also cannot distinguish habit formation from first-impression novelty. "
    "The appropriate conclusion is narrow: game-like progression can increase engagement depth and task completion in the short run; it "
    "has not been shown to create durable retention in this trial."))
story.append(H2("3.2 Knowledge effects are modest and consistent"))
story.append(P(
    "The meta-analytic literature converges on a knowledge gain that is real but smaller than product teams often assume. Kaiser and "
    "Menkhoff's meta-analysis of 37 experiments and 177 effect sizes finds +0.33 SD on financial knowledge and only +0.07 SD on financial "
    "behavior among students; restricting to 18 randomized experiments gives +0.15 SD and +0.07 SD [15]. Their earlier meta-analysis of "
    "126 impact evaluations reports a summary effect of g = 0.148 across outcomes, with financial literacy at g = 0.263 (190 observations) "
    "and the broader behavioral set lower [14]. The 76-RCT meta-analysis of 160,000+ participants reports an average of +0.123 SD, a "
    "median of +0.098 SD, +0.187 SD for knowledge, and +0.090 SD for behavior; the range runs from -0.413 to +1.374 [18]."))
story.append(P(
    "The pattern is robust: knowledge effects are roughly two to three times behavior effects. That does not mean knowledge is useless. It "
    "means knowledge is necessary but insufficient. Behavior also requires funds, an account, a habit, a prompt, social permission, and "
    "confidence. A quiz score can rise while a savings rate stays flat because the user has no surplus, no account, or no credible plan."))
story.append(P(
    "Game-based studies point in the same direction. Cannistrà et al. randomized 2,220 students in Belgium, Estonia, Italy, and Slovakia to "
    "an online game-based course or a control and found a +0.313 SD improvement in financial literacy [4]. Agasha et al. ran three "
    "five-week trials with 309 rural women in India, 126 people in Lima and Piura, Peru, and 269 rural participants in eastern Uganda; "
    "the farm-finance game raised overall financial literacy by about +0.29 SD alone and +0.28 SD when combined with an aspirations "
    "intervention. Uganda showed the largest effects (+0.35 SD overall; +0.61 SD knowledge, +0.59 SD numeracy, +0.13 SD behavior), while "
    "Peru was weaker [1]. Sconti's comparison of digital and in-person financial education for 650 Italian high-school students found "
    "similar knowledge gains three weeks after the course, with persistence at three months for the traditional but not the digital format "
    "[25]."))
story.append(P(
    "Self-assessed and usability outcomes are not interchangeable with test scores. A two-week beta with 20 participants reported "
    "self-assessed knowledge gains of about 25%, learning frequency gains of about 43%, and satisfaction of 4.6/5 [16]. A 50-student "
    "pre-post study reported an increase from 36.3% to 71.9% on a financial-knowledge measure, a normalized gain of 0.56, and a System "
    "Usability Scale score of 91.9, with the largest gain in credit-debt knowledge (g = 0.68) [23]. These are encouraging usability "
    "signals, but without a control group they cannot separate the app from testing, maturation, or the novelty of evaluation."))
story.append(H2("3.3 The knowledge-to-behavior gap"))
story.append(P(
    "The gap is not a reason to abandon financial education. It is a reason to stop measuring only knowledge. Fernandes, Lynch, and "
    "Netemeyer's meta-analysis of 168 papers and 201 studies finds that financial literacy explains only 0.1% of the variance in downstream "
    "financial behaviors; the integrated effect size is r = 0.066, and the manipulated-literacy effect has r² = 0.001 [10]. Miller et al. "
    "find a mean effect of 0.08 on retirement savings (95% CI 0.01–0.16) but a null or negative, non-significant mean effect of 0.03 on "
    "savings [19]. Those estimates come from different literatures and should not be added together, but they point the same way: "
    "education can change what people know and, at the margin, some saving and retirement behavior, while ordinary consumption and debt "
    "behavior are driven by many non-informational factors."))
story.append(P(
    "A useful design rule follows: if the bottleneck is knowledge, teach; if the bottleneck is a default, a commitment, or a cash-flow "
    "timing problem, design the commitment or the default. Gamified quizzes are good at the first; they are weak substitutes for the other "
    "two. This is why the savings studies in the next section pair learning with a goal, an account, a prize structure, or a reminder, "
    "rather than standing alone."))
story.append(Image(os.path.join(FIG, "fig1_effects.png"), width=4.35*inch, height=4.35*inch*0.50))
story.append(Paragraph("<b>Figure 1.</b> Learning and knowledge effects across gamified and game-based financial education. Solid bars are pooled "
              "meta-analytic estimates; hatched bars are single trials without reported 95% confidence intervals. Error bars show 95% CIs "
              "where reported. Sources: [1][4][14][15][24].", figcap))


# ================================================================== 4. SAVINGS
story.append(H1("4. Savings, debt, and investment readiness"))
story.append(H2("4.1 What the field experiments show"))
story.append(P(
    "Savings is the most replicated behavioral outcome in the set, and the results are small, conditional, and sometimes null. Hashim, "
    "Scopelliti, and Steinmetz ran a four-week field experiment with 331 participants who set a savings goal and logged progress in either "
    "a gamified or a plain web app. Gamified users saved a higher percentage of their goal each week: 27.28% (SE 1.52) versus 22.90% "
    "(SE 1.52), F(1,328) = 4.14, p = .043. That is a 4.38-percentage-point weekly difference. Notably, participants did not report the "
    "gamified app as more enjoyable, which suggests the effect operated through structure and feedback rather than hedonic pleasure [13]."))
story.append(P(
    "Moscoe, Agot, and Thirumurthy conducted a randomized clinical trial among 300 men in Siaya County, Kenya. Participants were offered a "
    "savings account endowed with 1,000 Kenya shillings (about US$10), randomized to weekly lottery-based rewards contingent on balance "
    "growth or to standard interest. Over a mean follow-up of nine weeks, 37.3% (50 of 134) in the intervention group saved money in a bank "
    "account versus 27.2% (37 of 136) in the control group, but the difference was not statistically significant (OR 1.62; 95% CI "
    "0.96–2.74). The intervention did not significantly change expenditures on alcohol, gambling, or transactional sex [20]. This is a "
    "null result on the primary saving outcome and a useful caution: a prize-linked frame can increase account use without producing a "
    "clear increase in saving."))
story.append(P(
    "The Kenyan and Ugandan prize-linked savings experiment is more informative about design interaction. In a lab-in-the-field experiment "
    "with 1,571 male youth in Nairobi and Kampala, the authors tested skewness (low-probability, high-value prizes), early payment, and "
    "gamification, including a soccer-betting component. The decision to save was 15% in the arm with skewness, early payment, and "
    "gamification; 11% with skewness, early payment, and non-gamification; and 5% with delayed payment and non-gamification. The finding "
    "is that gamification was not sufficient on its own: it amplified a package that already included skewed rewards and early cash "
    "outflows. The same study is explicitly framed as a problem-gambling intervention, which raises legitimate welfare and regulatory "
    "questions about using betting-like mechanics to encourage saving [21]."))
story.append(P(
    "Agasha et al. found a smaller but significant behavioral effect of the farm-finance game: +0.16 SD on financial behavior overall, "
    "with Uganda at +0.13 SD, while knowledge and numeracy effects were much larger (+0.61 and +0.59 SD in Uganda) [1]. This is the "
    "typical pattern in the set: the game teaches the vocabulary and the logic of borrowing, investing, and cash flow; it does not "
    "automatically change the household budget. Boyd and Ramos Duffaut's Peru study found 74% take-up in an asynchronous edutainment "
    "program and gains of 19.7 percentage points in knowledge, 22.8 in abilities, 23.7 in attitudes, and 16.5 in behavior; high take-up "
    "is itself a design achievement, but the study does not report a cost per outcome or a long follow-up [3]."))
story.append(H2("4.2 What did not work, and what is missing"))
story.append(P(
    "Sarr, Sadhu, and Fiala's randomized financial literacy program among about 3,000 FINO clients in Uttar Pradesh, India, found a "
    "persistent short-run effect on account usage after a two-day training, but the evidence is about account use rather than gamification "
    "and the follow-up was short [27]. Apiors' randomized workshop in Ghana invited 216 of 557 people; mobile money education significantly "
    "increased recent usage for transactions but did not increase new account ownership or the share of transactions transmitted through "
    "mobile money [29]. Together, these studies show a recurring knowledge-to-use gap: people can learn what a product is and still not "
    "adopt it because of trust, cost, liquidity, or access."))
story.append(P(
    "Debt and investment outcomes are thinner. The set contains no large randomized trial of a gamified app that measures high-cost debt "
    "default or delinquency as a primary outcome. The closest evidence is indirect: Moscoe et al. found no significant effect on alcohol, "
    "gambling, or transactional-sex expenditures [20], and the Ontario Securities Commission's randomized trial with more than 4,000 "
    "Canadian participants found that four gamification techniques — a diversification score, goal framing, leaderboards, and badges — had "
    "a modest but meaningful positive effect on portfolio diversification, while also warning that gamification can encourage excessive "
    "trading, herding, and impulsive decisions [22]. Leaderboards increased saving intentions in two studies with 618 participants total "
    "[30], but intentions are not account balances. Investment readiness is therefore best described as plausible and under-measured, "
    "not established."))
story.append(P(
    "Macro context matters. Findex 2025 finds that 40% of adults in developing economies saved in a financial account in 2024, and that "
    "mobile money is an important saving mode: 19% of adults in Latin America and the Caribbean and 23% in Sub-Saharan Africa used mobile "
    "money to save, up more than 10 percentage points since 2021 [28]. Those are population-level trends, not effects of any app. They "
    "do, however, show that the opportunity for app-based savings education is concentrated in exactly the places where account use and "
    "digital literacy are still uneven."))
story.append(Image(os.path.join(FIG, "fig2_savings.png"), width=4.50*inch, height=4.50*inch*0.417))
story.append(Paragraph("<b>Figure 2.</b> Saving outcomes in randomised field experiments. Panels report different metrics and populations and are not "
              "poolable. (a) NIER (2025): decision to save by treatment arm, N = 1,571. (b) Hashim et al. (2021): share of a four-week "
              "saving goal saved each week, N = 331. (c) Moscoe et al. (2019): share who saved in a bank account over nine weeks, N = 300. "
              "The Moscoe difference is 10.1 pp, OR 1.62 (95% CI 0.96–2.74), not significant.", figcap))
story.append(H2("4.3 Savings evidence table"))
sav_rows = [
 [P("<b>Study</b>", tiny), P("<b>Design / sample</b>", tiny), P("<b>Outcome</b>", tiny), P("<b>Result</b>", tiny), P("<b>Label</b>", tiny)],
 [P("Hashim, Scopelliti & Steinmetz (2021) [13]", tiny), P("Field experiment; N = 331; 4 weeks; web savings tracker", tiny), P("Weekly share of goal saved", tiny), P("27.28% vs 22.90%; F(1,328) = 4.14, p = .043; no enjoyment difference", tiny), P("RCT", tiny)],
 [P("Moscoe, Agot & Thirumurthy (2019) [20]", tiny), P("RCT; N = 300 men; 9 weeks; Kenya", tiny), P("Saved in bank account", tiny), P("37.3% vs 27.2%; OR 1.62 (0.96–2.74), ns; no effect on alcohol/gambling/sex spending", tiny), P("RCT", tiny)],
 [P("NIER (2025) [21]", tiny), P("Lab-in-the-field RCT; N = 1,571 male youth; 2023–24", tiny), P("Decision to save", tiny), P("15% (skewness + early + gamified); 11% (early + non-gamified); 5% (delayed + non-gamified)", tiny), P("RCT", tiny)],
 [P("Agasha et al. (2026) [1]", tiny), P("Three RCTs; 704 participants; 5 weeks", tiny), P("Financial behavior index", tiny), P("+0.16 SD overall; Uganda +0.13 SD", tiny), P("RCT", tiny)],
 [P("Boyd & Ramos Duffaut (2025) [3]", tiny), P("RCT; disadvantaged post-secondary youth; Peru", tiny), P("Behavior index; take-up", tiny), P("74% take-up; +16.5 pp behavior; +19.7 pp knowledge", tiny), P("RCT", tiny)],
 [P("Sarr, Sadhu & Fiala (2012) [27]", tiny), P("RCT; ~3,000 FINO clients; India", tiny), P("Account usage", tiny), P("Persistent short-run effect after two-day training", tiny), P("RCT", tiny)],
 [P("Apiors (2022) [29]", tiny), P("RCT; 216 of 557 invited; Ghana", tiny), P("Mobile money usage; new accounts; transaction share", tiny), P("Recent usage up; no new accounts; no share change", tiny), P("RCT", tiny)],
 [P("Miller et al. (2014) [19]", tiny), P("Meta-analysis of financial education studies", tiny), P("Retirement savings; savings", tiny), P("0.08 (95% CI 0.01–0.16); 0.03 (ns)", tiny), P("MA", tiny)],
 [P("Ontario Securities Commission (2026) [22]", tiny), P("RCT; 4,000+ Canadian participants", tiny), P("Portfolio diversification; trading behavior", tiny), P("Four techniques: modest positive diversification; risk of excessive trading/herding", tiny), P("RCT", tiny)],
]
story.append(table(sav_rows, [1.22*inch, 1.42*inch, 1.18*inch, 2.22*inch, 0.58*inch], font_size=6.4))
story.append(P("Table 2. Savings and related financial behavior. Effect sizes are not pooled. ‘ns’ means not statistically significant at the conventional 5% level.", caption))


# ================================================================== 5. ATTRITION
story.append(H1("5. Attrition, retention, and discontinuation"))
story.append(H2("5.1 The retention math is brutal"))
story.append(P(
    "Most app-based financial education is judged by engagement, but engagement decays. Vendor benchmarks report a wide range: Adjust "
    "(2025) puts finance apps at 12% day-1, 6% day-7, and 2% day-30 retention; OneSignal (2024) reports 26.84%, 18.54%, and 8.03% for "
    "finance apps and 28.29%, 17.86%, and 7.88% across all apps [31]. CleverTap (2025) reports that about 15% of new users complete more "
    "than one transaction in the first week, 45–50% of finance-app installs are uninstalled within one month, and annual retention is "
    "roughly 15–25% [7]. These figures come from different vendors, app categories, and definitions, so they are benchmarks, not estimates "
    "of any particular product. They do establish the scale of the problem: a typical user arrives once and does not return."))
story.append(P(
    "That has a direct implication for evaluation. If 80–90% of users are gone by day 30, a trial that measures only compliers or only "
    "active users will overstate the effect for the population that was invited. The right estimand is usually intent-to-treat: what "
    "happens when the app is offered, including the people who never open it. Per-protocol estimates can be useful for product learning, "
    "but they should be labelled and reported alongside attrition by arm."))
story.append(H2("5.2 What happens when gamification is removed"))
story.append(P(
    "The strongest causal evidence on gamification dependence comes from a natural experiment at a prominent Latin American bank. The bank "
    "used a reward module with prize wheels, raffles, and points to incentivize app logins, free in-app bill payments, and on-time loan "
    "repayments. A lapse in government licensing temporarily stopped the module for 50 days — a genuinely exogenous shock. Using "
    "age-period-cohort models, Blanchard and Palazzolo find that the module had incentivized the desired behaviors and that its removal "
    "caused them to decline: 20% fewer logins, 18% fewer bill payments, and 31% fewer on-time loan repayments. The effect was stronger "
    "for newer customers and increased over time, suggesting that newer users relied more heavily on the reward structure. Cash rewards "
    "and module engagement played distinct roles, and different game-design elements had different engagement outcomes [2]."))
story.append(P(
    "This finding cuts both ways. It shows that gamification can become load-bearing: remove it and behavior falls, especially among "
    "users who joined recently. But it also raises a policy question about whether the behavior would have persisted without the reward. "
    "A bank that treats a 20–31% behavioral decline as a product failure may be missing the deeper issue: the app was supporting a "
    "transactional routine, not building an independent financial capability. The design implication is to pair rewards with intrinsic "
    "value — clearer budgets, useful insights, real savings progress — so that the routine survives the reward."))
story.append(H2("5.3 Uptake is not adoption, and novelty is not habit"))
story.append(P(
    "Levy, Howard, and Lukas conducted a preregistered field experiment with approximately 425,000 children and parents, randomizing 30 "
    "conditions in a 3 × 10 factorial design of child-directed and parent-directed nudges. Child-directed nudges increased training "
    "uptake from 2.70% to 3.13% — an average treatment effect of +0.43 percentage points, p < .001 — while parent-directed nudges had "
    "no effect. Difference-in-differences estimates showed no persistence in engagement and no downstream effects on savings behavior "
    "[17]. The result is a useful corrective to the temptation to celebrate small uptake lifts: a 0.43-point increase in a voluntary, "
    "low-opportunity training program is not a household financial intervention, and it did not change savings."))
story.append(P(
    "The Carvalho trial adds a design caution. Gamified progression improved category completion but not retention, and reduced autonomy "
    "was associated with lower playfulness and immersion [5]. A streak can be a motivational scaffold for some users and a source of "
    "shame or abandonment for others. If a user misses a day, a punitive streak design may cost more in trust than a daily badge gains "
    "in activity. The evidence set does not contain a trial that isolates streak length, streak recovery, or loss-framing, so the report "
    "does not recommend a specific streak rule. It recommends measuring both engagement and voluntary return after a missed day, and "
    "testing gentle-reset designs alongside punitive ones."))
story.append(Image(os.path.join(FIG, "fig3_retention.png"), width=4.35*inch, height=4.35*inch*0.43))
story.append(Paragraph("<b>Figure 3.</b> App retention benchmarks by vendor and category. These are vendor benchmarks, not experimental estimates; "
              "methodologies are not harmonized. CleverTap (2025) separately reports 45–50% one-month uninstall and 15–25% annual retention "
              "for finance apps [7][31].", figcap))
story.append(H2("5.4 Attrition risks and mitigations"))
attr_rows = [
 [P("<b>Risk</b>", tiny), P("<b>Why it biases results</b>", tiny), P("<b>Mitigation</b>", tiny)],
 [P("Differential dropout by arm", tiny), P("If gamified users stay engaged and control users leave, per-protocol effects overstate the offer effect; if the app attracts less-motivated users, the reverse can occur.", tiny), P("Report ITT and per-protocol; attrition by arm and baseline characteristics; avoid complier-only claims.", tiny)],
 [P("Short follow-up", tiny), P("Four-to-nine-week trials cannot distinguish habit from novelty; reward effects may grow or decay after removal [2].", tiny), P("Pre-register a 3-, 6-, and 12-month follow-up; use account or administrative data where possible.", tiny)],
 [P("Self-reported outcomes", tiny), P("Recall and social-desirability bias; knowledge tests may be coached or narrowed to the app.", tiny), P("Use objective account, transaction, or credit-bureau data where feasible; blind outcome assessors.", tiny)],
 [P("Novelty and Hawthorne", tiny), P("Users behave differently because they are being observed or because the app is new [5][16].", tiny), P("Include a delayed-start or active-control arm; measure after the novelty window; report trial duration.", tiny)],
 [P("Vendor benchmark selection", tiny), P("Retention definitions and app categories differ; benchmarks are not causal and may be curated [7][31].", tiny), P("State the definition, platform, and cohort; do not compare across vendors; treat benchmarks as context only.", tiny)],
]
story.append(table(attr_rows, [1.28*inch, 2.60*inch, 2.60*inch], font_size=6.9))
story.append(P("Table 3. Attrition and measurement risks in app-based financial education, with mitigations.", caption))


# ================================================================== 6. DESIGN FEATURES
story.append(H1("6. Design features: badges, streaks, leaderboards, and feedback"))
story.append(H2("6.1 What the evidence supports"))
story.append(P(
    "<b>Badges, points, and progress.</b> The strongest design-specific result in the set is the Paynest progression study: category "
    "completion rose from 22.3% to 50.5% (p = .016, r = 0.44) with progression paths, checkpoints, and a coin system, while quiz "
    "responses were not significantly different and retention did not improve [5]. The Ontario Securities Commission trial found that "
    "badges, a diversification score, goal framing, and leaderboards each produced a modest but meaningful increase in diversification "
    "among more than 4,000 Canadian participants [22]. A two-week beta with 20 participants reported 4.6/5 satisfaction and about 43% "
    "higher learning frequency, but the sample is too small and uncontrolled to support a general claim [16]. Badges work best as "
    "feedback for a clearly defined milestone, not as a substitute for the milestone itself."))
story.append(P(
    "<b>Streaks.</b> No study in this set isolates streak length, streak recovery, or loss framing. The evidence is indirect. The "
    "reward-module experiment shows that removing a reward structure can cut logins by 20% and loan repayments by 31%, with larger "
    "effects for newer customers [2]. The Paynest trial finds reduced autonomy associated with lower playfulness and immersion, "
    "albeit non-significantly [5]. A streak is a loss-aversion device: it can create daily contact, but it can also punish absence. "
    "The design question is whether the streak protects a useful habit or merely protects a metric. Without a trial, the report "
    "recommends a conservative rule: streaks should be recoverable, tied to a meaningful financial action, and never the sole condition "
    "for access to financial help."))
story.append(P(
    "<b>Leaderboards and social comparison.</b> Zhang, van Horen, and Zeelenberg found that saving intentions were higher when "
    "participants were presented with a leaderboard than without one, across two studies with 618 participants total [30]. The Ontario "
    "Securities Commission trial included a leaderboard treatment and found a modest improvement in diversification, but the same "
    "report warns that leaderboards and social features can encourage excessive trading, herding, and impulsive decisions, and that "
    "social comparison can disadvantage lower-ranked users [22]. Leaderboards are therefore double-edged: they can raise engagement "
    "and intentions, but they are not a reliable behavior-change mechanism and they carry equity risk."))
story.append(P(
    "<b>Feedback and spaced practice.</b> Sitzmann's meta-analysis of 65 simulation-based learning studies finds higher self-efficacy "
    "(d = 0.52), declarative knowledge (d = 0.28), procedural knowledge (d = 0.37), and retention (d = 0.22) for simulation-based "
    "instruction than for comparison conditions [26]. Sailer and Homner find a behavioral-learning effect of g = 0.25 (95% CI "
    "0.04–0.46) across nine studies [24]. These are not financial-specific estimates, but they support a general principle: immediate, "
    "specific feedback and repeated retrieval outperform one-shot content delivery. A seven-day quiz trial [5] is too short to exploit "
    "that principle."))
story.append(H2("6.2 Design evidence table"))
des_rows = [
 [P("<b>Feature</b>", tiny), P("<b>Proposed mechanism</b>", tiny), P("<b>Best evidence</b>", tiny), P("<b>Main risk</b>", tiny), P("<b>Design rule</b>", tiny)],
 [P("Badges / milestone rewards", tiny), P("Competence feedback; goal salience; immediate recognition", tiny), P("Category completion 50.5% vs 22.3%, p = .016, r = 0.44 [5]; modest diversification effect in 4,000+ [22]; 4.6/5 satisfaction, N = 20 [16]", tiny), P("Extrinsic reward crowding out; badges become the goal; no retention effect [5]", tiny), P("Tie to a real financial action; make the reward informational as well as symbolic; avoid streak-only access", tiny)],
 [P("Streaks", tiny), P("Loss aversion; routine; daily contact", tiny), P("No isolated trial in set; reward-module withdrawal cuts logins 20% and repayments 31%, stronger for new users [2]; autonomy/playfulness association [5]", tiny), P("Shame after a miss; gaming the streak; abandonment when the streak breaks", tiny), P("Allow recovery; streak for a useful action, not app opens; test gentle reset vs punitive", tiny)],
 [P("Leaderboards / social comparison", tiny), P("Social norms; relatedness; competition", tiny), P("Higher saving intentions, N = 618 [30]; modest diversification effect [22]; risk of excessive trading/herding [22]", tiny), P("Herding; risk-taking; lower-ranked users disengage; equity gaps", tiny), P("Use personal-best or cohort norms, not raw ranking; never rank by risky behavior; disclose tradeoffs", tiny)],
 [P("Progress bars / dashboards", tiny), P("Goal gradient; feedback; reduced complexity", tiny), P("Progression improved category completion [5]; SUS 91.9 and pre-post knowledge gain in 50 students [23]", tiny), P("Dashboards can obscure real risk; feedback without action guidance", tiny), P("Pair every progress metric with one next action; show both gains and risks", tiny)],
 [P("Spaced retrieval / simulations", tiny), P("Retrieval practice; transfer; procedural memory", tiny), P("Simulation meta-analysis: d = 0.22 retention, 0.37 procedural, 0.28 declarative, 0.52 self-efficacy [26]; behavioral-learning g = 0.25 [24]", tiny), P("Development cost; can feel like a test; transfer depends on realism", tiny), P("Short, frequent, realistic scenarios; recycle across months; link to a real account or budget", tiny)],
 [P("Variable-ratio rewards / prize draws", tiny), P("Variable-ratio reinforcement; excitement", tiny), P("Prize-linked savings: 37.3% vs 27.2%, OR 1.62 (0.96–2.74), ns [20]; 15% vs 11% only with early payment + skewness + gamification [21]", tiny), P("Gambling-like mechanics; regulatory risk; may crowd out saving; ethical concerns [21]", tiny), P("Avoid for savings; if used, disclose odds, cap losses, separate entertainment from financial goals", tiny)],
]
story.append(table(des_rows, [1.02*inch, 1.18*inch, 1.90*inch, 1.48*inch, 1.50*inch], font_size=6.2))
story.append(P("Table 4. Design features, mechanisms, evidence, risks, and design rules. “No isolated trial” means the feature was not independently "
              "manipulated in the cited studies; the row reflects adjacent evidence and must not be read as a direct estimate.", caption))


# ================================================================== 7. EQUITY
story.append(H1("7. Equity effects: who gains, who is excluded"))
story.append(H2("7.1 The gaps are real and unevenly distributed"))
story.append(P(
    "Global account ownership is 78% for men and 74% for women, a 4-percentage-point gap; for cash management, 59% of men with an "
    "account use it for that purpose versus 51% of women [8]. In Sub-Saharan Africa, women with an account were 9 percentage points "
    "less likely than men to save formally; in Latin America and the Caribbean, the gap was 8 points [8]. These are cross-sectional "
    "survey estimates, not effects of gamification. They do, however, define the baseline against which any app must be judged."))
story.append(P(
    "Kenya shows both progress and persistence. The 2024 FinAccess Household Survey finds the mobile-money gender gap narrowed to 1.8 "
    "percentage points, down from 5.2 points in 2021. But the financial-literacy gap is 7.5 points: 45.8% of men report being highly "
    "literate versus 38.3% of women. Informal savings use is higher among women (29.5%) than men (17.3%), suggesting that formal "
    "products may not fit how many women already save [6]. The World Bank's demand-side review reports that, across low- and "
    "middle-income countries, women are 16% less likely than men to have access to mobile phones and to use mobile internet, mobile "
    "money, and other mobile services [11]. A digital-only app that assumes a personal smartphone and reliable data will exclude "
    "exactly the group with the largest literacy gap."))
story.append(H2("7.2 What the evidence does not show"))
story.append(P(
    "No trial in this set randomizes gamification by gender, income, region, disability, or household position and reports a "
    "pre-specified interaction. The equity findings are therefore descriptive: they document gaps in access, use, and literacy, not "
    "the causal effect of gamification on those gaps. Claims that a leaderboard or badge program “helps women” or “closes the digital "
    "divide” are not supported. The more defensible claim is that poorly designed apps can widen gaps because they impose fixed costs "
    "(smartphone, data, literacy, time, privacy) and reward early adoption."))
story.append(P(
    "Three mechanisms plausibly create or widen inequity. First, fixed digital costs: a smartphone, data plan, and ID may be affordable "
    "for some households and prohibitive for others [11]. Second, skill and confidence: a quiz-driven app rewards prior digital and "
    "financial knowledge, so it may accelerate already-advantaged users [3][10]. Third, social comparison: leaderboards and public "
    "badges can disadvantage users with less discretionary income or smaller balances, and can turn a private financial struggle "
    "into a visible score [22][30]. None of these mechanisms is inevitable; each is a design choice."))
story.append(H2("7.3 Equity-by-design recommendations"))
story.append(B("<b>Do not require a personal smartphone.</b> Support shared devices, agent-assisted onboarding, low-bandwidth modes, and offline download where the use case allows."))
story.append(B("<b>Use local languages and low-literacy interfaces.</b> Test comprehension with the target population, not just usability with educated urban users."))
story.append(B("<b>Disaggregate every result by gender, income, age, region, and disability where sample size permits.</b> Report confidence intervals and avoid subgroup claims from underpowered cells."))
story.append(B("<b>Measure access costs and time burden</b> alongside engagement: data used, minutes to first save, number of steps, and abandonment points."))
story.append(B("<b>Design for informal savings and shared household finance.</b> The Kenya data show women using informal savings more than men; a formal-account-only app may miss the actual saving institution [6]."))
story.append(B("<b>Avoid public ranking of balances or progress.</b> Use private goals, personal-best comparisons, and optional peer groups."))
story.append(Image(os.path.join(FIG, "fig4_equity.png"), width=4.35*inch, height=4.35*inch*0.43))
story.append(Paragraph("<b>Figure 4.</b> Gender gaps in account and cash-management use globally (2021) and in financial literacy and informal savings "
              "in Kenya (2024). Global data are from Demirgüç-Kunt et al. (2022) [8]; Kenyan data are from the Central Bank of Kenya (2024) [6]. "
              "Sub-Saharan African women were 9 pp less likely than men to save formally and Latin American and Caribbean women 8 pp less likely "
              "(2021) [8].", figcap))


# ================================================================== 8. LIMITATIONS
story.append(H1("8. Limitations of current measurement"))
story.append(H2("8.1 Outcome measurement is fragmented"))
story.append(P(
    "The evidence base measures different constructs with different instruments. Some studies use objective account balances; others use "
    "self-reported saving, intentions, knowledge tests, or app logins. A leaderboard effect on intentions [30] is not a saving effect. "
    "A simulation meta-analysis's retention estimate [26] is not a household savings estimate. A vendor's day-30 retention benchmark [31] "
    "is not a behavioral effect. These literatures are compatible only at a high level: short, well-designed interventions can improve "
    "knowledge and some short-run behaviors, while long-run household financial outcomes are under-measured."))
story.append(H2("8.2 Time, selection, and novelty"))
story.append(P(
    "Most trials run four to nine weeks. The longest in this set is the 50-day reward-module natural experiment [2]; Sconti found "
    "persistence at three months for the traditional course but not the digital one [25]. There is little evidence on 12-month savings "
    "rates, debt outcomes, or investment behavior. Short trials also capture novelty. A seven-day app study [5] and a two-week beta "
    "[16] cannot separate a durable habit from a first-impression boost. Selection compounds the problem: app users are self-selected, "
    "and voluntary programs attract the already-motivated. Boyd's 74% take-up is high, but it describes a recruited post-secondary "
    "sample, not a general youth population [3]; Levy's 2.70–3.13% uptake describes a large but low-uptake population [17]."))
story.append(H2("8.3 Meta-analytic and benchmark limits"))
story.append(P(
    "Meta-analyses are only as good as the studies they include. Kaiser and Menkhoff's estimates depend on which outcomes and designs "
    "are coded; the 76-RCT estimate is smaller than the earlier 126-study estimate, and both are much larger than the manipulated-literacy "
    "effect in Fernandes et al. [10][14][18]. The range from -0.413 to +1.374 in the 76-RCT meta-analysis [18] is a reminder that "
    "some effects are negative or trivial. Publication bias, small-study effects, and heterogeneity in outcome definitions are not "
    "fully resolved by statistical adjustment. Vendor benchmarks are worse: they use different definitions of retention, different "
    "platforms, and different app categories, and they are not causal [7][31]. Treating 2% and 8% day-30 figures as a single "
    "“fintech retention rate” would be a category error."))
story.append(H2("8.4 Cost, adverse effects, and governance"))
story.append(P(
    "The set contains almost no cost-effectiveness data. We do not know the cost per additional saver, per knowledge point, or per "
    "retained user, and we should not infer it from free or subsidized pilots. Adverse effects are also under-reported. The NIER study "
    "is explicitly about the risk that gamified savings resembles problem gambling [21]; the Ontario Securities Commission warns about "
    "excessive trading and herding [22]. A design that increases engagement can increase impulsive transactions, excessive borrowing, "
    "or gambling-like play. Governance should require adverse-event monitoring, clear disclosure of odds and costs, data minimization, "
    "and an independent review before variable-reward mechanics are used for savings."))
story.append(H2("8.5 What would make the next generation of evidence stronger"))
story.append(B("<b>Pre-register the primary outcome and the analysis plan</b>, including the ITT estimand, attrition handling, and subgroup hypotheses."))
story.append(B("<b>Use objective financial outcomes</b> — account balances, savings rates, debt delinquency, investment diversification — linked through consent, not app analytics alone."))
story.append(B("<b>Follow users for 12 months or more</b> and measure behavior after the novelty window and after any reward change."))
story.append(B("<b>Report cost per outcome and equity interactions</b>, not just average effects."))
story.append(B("<b>Publish null and negative results</b>, including app studies that find no behavioral effect."))
story.append(B("<b>Test design features independently</b> — badges, streaks, leaderboards, and rewards should be factorial or sequential experiments, not bundled feature sets."))


# ================================================================== 9. ARCHITECTURES
story.append(H1("9. Comparative analysis of application architectures"))
story.append(P(
    "The studies do not support a single “best” app. They support a set of architecture–outcome matchups. A progression-and-coins design "
    "can deepen engagement with content; a farm-finance simulation can raise knowledge and numeracy; a savings tracker can move weekly "
    "goal progress; a prize-linked design can increase the decision to save but carries welfare and regulatory risk; an AI-personalized "
    "micro-lesson design is promising but uncontrolled; and a leaderboard design can raise intentions without demonstrated behavior change. "
    "The architectures also differ in what they measure, which makes a single ranking invalid."))
arch_rows = [
 [P("<b>Architecture</b>", tiny), P("<b>Representative study</b>", tiny), P("<b>Design and dose</b>", tiny), P("<b>Apparent strength</b>", tiny), P("<b>Main limitation</b>", tiny)],
 [P("Progression, checkpoints, coins", tiny), P("Carvalho et al. (2026) [5]", tiny), P("Gamified redesign of a financial literacy app; 58 participants; 7 days", tiny), P("Category completion 50.5% vs 22.3%, p = .016, r = 0.44; more quiz responses (ns)", tiny), P("No retention gain; autonomy/playfulness lower (ns); small, short", tiny)],
 [P("Farm-finance simulation", tiny), P("Agasha et al. (2026) [1]", tiny), P("Cartoon farm game; 5 weeks; 309 India, 126 Peru, 269 Uganda", tiny), P("+0.29 SD overall; +0.16 SD behavior; Uganda +0.35 SD; knowledge +0.61", tiny), P("Behavior small; Peru weaker; five-week horizon; no cost data", tiny)],
 [P("Savings tracker / goal", tiny), P("Hashim et al. (2021) [13]", tiny), P("Gamified vs plain savings tracker; 331; 4 weeks", tiny), P("27.28% vs 22.90% of goal per week; F = 4.14, p = .043", tiny), P("Web app, not mobile; four weeks; no enjoyment difference; single outcome", tiny)],
 [P("Prize-linked / social", tiny), P("NIER (2025) [21]; Moscoe et al. (2019) [20]", tiny), P("Soccer prize-linked savings; 1,571 youth; and 300 men, 9 weeks", tiny), P("15% vs 11% decision to save with early payment + skewness + gamification; 37.3% vs 27.2% (ns)", tiny), P("Gambling-like; null primary result; regulatory and welfare risk; context-specific", tiny)],
 [P("AI-personalized micro-lessons", tiny), P("Ruiz-Carhuamaca et al. (2026) [23]", tiny), P("Gamified app with AI virtual assistant; 50 university students; pre-post", tiny), P("36.3% to 71.9% knowledge; normalized gain 0.56; SUS 91.9; g = 0.68 for credit-debt", tiny), P("No control; self-selection; short; usability sample", tiny)],
 [P("Leaderboard / points", tiny), P("Zhang, van Horen & Zeelenberg (2021) [30]", tiny), P("Two studies; N = 618; saving intentions", tiny), P("Higher saving intentions with leaderboard", tiny), P("Intention, not behavior; no financial account outcome; social-risk", tiny)],
]
story.append(table(arch_rows, [1.08*inch, 1.18*inch, 1.42*inch, 1.72*inch, 1.68*inch], font_size=6.3))
story.append(P("Table 5. Comparative architecture analysis. The studies differ in population, dose, outcome, and design; “strength” means the size "
              "of the reported estimate, not overall app quality. No head-to-head trial compares these architectures.", caption))
story.append(H2("9.1 What the comparison implies"))
story.append(P(
    "For knowledge, the farm-finance simulation and the online game course are the strongest candidates, with effects around 0.29–0.31 SD "
    "in small-to-moderate trials [1][4]. For short-run saving, the prize-linked package and the savings tracker show the clearest "
    "behavioral signals, but the prize-linked result is a null on its primary outcome and the tracker effect is 4.38 percentage points "
    "per week [13][20][21]. For engagement depth, progression and checkpoints show the clearest short-term effect [5]. For retention, "
    "no architecture in this set demonstrates durable improvement; the best evidence of dependence is the reward-module natural experiment "
    "[2]. For investment readiness, the evidence is modest and mixed, with a real warning about excessive trading [22]."))
story.append(P(
    "The practical conclusion is architectural fit, not feature stacking. If the goal is knowledge, use simulation and spaced retrieval. "
    "If the goal is a savings habit, use a goal, a commitment, a real account, and a feedback loop; add game mechanics for motivation, "
    "not as the mechanism. If the goal is investment diversification, use structured guidance and feedback, and monitor for excessive "
    "trading. If the goal is retention, the app must survive the removal of its rewards [2]."))


# ================================================================== 10. RECOMMENDATIONS
story.append(H1("10. Recommendations for next-generation curriculum design"))
story.append(P(
    "The recommendations below are ordered by decision sequence: diagnose, design, instrument, evaluate, govern. Each is linked to the "
    "evidence above. They are deliberately concrete so that a product team or ministry can adopt them without a new theory."))
rec_rows = [
 [P("<b>#</b>", tiny), P("<b>Recommendation</b>", tiny), P("<b>Evidence</b>", tiny), P("<b>Implementation</b>", tiny), P("<b>Metric</b>", tiny)],
 [P("1", tiny), P("Diagnose the behavioral bottleneck before choosing a mechanic.", tiny), P("Knowledge effects are larger than behavior effects [10][15][18][19]; savings effects are conditional [13][20][21].", tiny), P("Run a short barrier survey and a pilot with a primary outcome: knowledge, savings rate, account use, or debt.", tiny), P("Baseline rate; effect on the chosen outcome; ITT.", tiny)],
 [P("2", tiny), P("Design for transfer, not completion.", tiny), P("Simulation learning improves retention (d = 0.22) and procedural knowledge (d = 0.37) [26]; behavioral-learning g = 0.25 [24]; farm game behavior only +0.16 SD [1].", tiny), P("Short realistic scenarios, spaced retrieval, and a real budget or account task; recycle content over months.", tiny), P("Delayed test; real transaction; 3- and 12-month behavior.", tiny)],
 [P("3", tiny), P("Make rewards progress-based and autonomy-preserving.", tiny), P("Progression improved completion but not retention [5]; autonomy/playfulness association [5]; variable-reward savings is gambling-like [21].", tiny), P("Milestone badges and earned unlocks; choice of goals; no loss of access for a missed day; disclose odds if using prizes.", tiny), P("Completion, return after miss, voluntary use, autonomy scale.", tiny)],
 [P("4", tiny), P("Instrument real financial outcomes, not only engagement.", tiny), P("Reward removal cut logins 20%, bill payments 18%, repayments 31% [2]; nudge uptake +0.43 pp did not change savings [17]; app analytics are not behavior.", tiny), P("Link with consent to account, transaction, or credit data; pre-register the primary outcome; report ITT.", tiny), P("Savings rate, balance, debt, diversification; attrition by arm.", tiny)],
 [P("5", tiny), P("Treat retention as a product problem with a habit design.", tiny), P("Finance-app day-30 benchmarks 2–8% [31]; 45–50% one-month uninstall [7]; no gamified architecture shows durable retention gain [2][5].", tiny), P("Onboarding, day-7 habit, re-engagement after a miss, cohort reporting; test gentle-reset streaks.", tiny), P("D1/D7/D30/D90; uninstall; return after miss; weekly active by cohort.", tiny)],
 [P("6", tiny), P("Build equity by default.", tiny), P("Global gender gaps: 78% vs 74% account ownership; 59% vs 51% cash management [8]. Kenya: 1.8 pp mobile-money gap but 7.5 pp literacy gap; women more likely informal saving [6].", tiny), P("Low-bandwidth, local language, shared-device and agent-assisted paths; no smartphone requirement; disaggregation.", tiny), P("Take-up and outcomes by gender, income, region, disability; abandonment points.", tiny)],
 [P("7", tiny), P("Evaluate at scale with long follow-up and cost data.", tiny), P("Large trials exist (425,000 children [17]; 2,220 students [4]; 704 across three countries [1]) but most app pilots are 20–331 people.", tiny), P("Stepped-wedge or cluster RCT where feasible; 12-month follow-up; cost per outcome; publish nulls.", tiny), P("Effect size with CI; cost per outcome; equity interactions; adverse events.", tiny)],
 [P("8", tiny), P("Govern the incentives and the data.", tiny), P("Prize-linked savings can resemble problem gambling [21]; gamification can encourage excessive trading and herding [22]; data and trust are prerequisites for use [11][28].", tiny), P("Adverse-event monitoring; loss caps; transparent odds; data minimization; independent audit; no manipulative loss framing.", tiny), P("Adverse events; complaints; data access; regulatory findings.", tiny)],
]
story.append(table(rec_rows, [0.30*inch, 1.32*inch, 1.92*inch, 2.20*inch, 1.46*inch], font_size=6.2))
story.append(P("Table 6. Recommendations, evidence, implementation, and metrics. The recommendations are a synthesis, not a set of independently "
              "tested interventions; each should be piloted and evaluated before scale.", caption))
story.append(H2("10.1 A 90-day pilot template"))
story.append(P(
    "A practical pilot should be small enough to run and rigorous enough to learn. Use a two-arm or three-arm design (current experience, "
    "gamified version, and an active control that receives the same content without game mechanics). Randomize at the user or cluster "
    "level, depending on contamination risk. Pre-specify one primary outcome and two secondary outcomes. Run at least eight weeks to "
    "get past the first-impression window, and include a four-week follow-up after the app is withdrawn. Report ITT, attrition by arm, "
    "and cost per completed participant. Measure equity variables at baseline and pre-specify at most three subgroup interactions, "
    "because many underpowered interactions are noise. Finally, design the exit: what happens to habits and accounts after the pilot ends? "
    "That is the question the reward-module literature answers most sharply [2]."))


# ================================================================== 11. CONCLUSION
story.append(H1("11. Conclusion"))
story.append(P(
    "Gamified financial literacy applications are best understood as a class of engagement and feedback tools with a modest evidence base "
    "for financial behavior. The strongest knowledge findings are around 0.3 SD; the strongest savings findings are a 4.4-percentage-point "
    "weekly gain in one 331-person field study and a 15% versus 11% decision-to-save difference in a prize-linked package; the most "
    "important behavioral result may be a null, with a Kenyan prize-linked trial showing 37.3% versus 27.2% saving and a confidence "
    "interval that includes no effect [13][20][21]. These are not contradictory. They reflect different outcomes, populations, dosages, "
    "and designs, and they argue for matching the intervention to the bottleneck rather than looking for a universal gamified formula."))
story.append(P(
    "The evidence on retention is the least flattering and the most important. Finance-app day-30 retention is low by any benchmark, "
    "45–50% of installs may be uninstalled within a month, and a 50-day removal of a bank reward module cut logins, bill payments, and "
    "loan repayments sharply [2][7][31]. A small trial found that progression improved category completion but not retention, and that "
    "autonomy was associated with playfulness and immersion [5]. Engagement is therefore not a proxy for impact. It is an intermediate "
    "outcome that must be paired with a behavioral measure and a retention horizon long enough to distinguish habit from novelty."))
story.append(P(
    "Equity is where the product and policy risks concentrate. Access gaps are narrowing in some dimensions — Kenya's mobile-money gap "
    "fell from 5.2 to 1.8 percentage points — while literacy gaps remain 7.5 points and women are more likely to rely on informal "
    "savings [6]. A gamified app that assumes a smartphone, data, and individual financial management may serve the already-advantaged "
    "and leave behind the people who most need support. The design response is not a different badge for women; it is a different "
    "access path, language, and savings institution."))
story.append(P(
    "The path forward is disciplined. Diagnose the bottleneck. Design for transfer and autonomy. Instrument real outcomes. Evaluate at "
    "scale with long follow-up and cost data. Report equity strata and adverse events. And treat gamification as one layer in a system "
    "that must also provide access, income, trust, and a safe place to save. If those conditions are absent, no badge or streak will "
    "close the gap. If they are present, good game design can help a young person use the opportunity — but the evidence supports that "
    "modest claim, not the stronger one that gamification transforms financial behavior."))
story.append(Spacer(1, 8))
story.append(P("<b>Prepared 6 December 2026.</b> This report uses 34 named public sources. It contains no personal data, no fund flows, and "
              "no platform submission. The bibliography includes URLs or DOIs so that every source can be checked independently.", small))


# ================================================================== REFERENCES
story.append(H1("References and source links"))
story.append(P("All sources are publicly available. URLs were checked at the time of writing; DOIs resolve to the publisher or repository. "
              "Where a source is a working paper or benchmark, that is stated. Bracketed numbers correspond to the in-text citations.", small))
refs = [
 "Agasha, E., Hobbs, A., Shaji, A., & Wydick, B. (2026). <i>Financial Literacy and Entrepreneurial Aspirations: Results from Pilot Experiments in India, Peru, and Uganda</i> (CEGA Working Paper No. 251). Center for Effective Global Action, UC Berkeley. https://doi.org/10.26085/C3XG6R",
 "Blanchard, S. J., & Palazzolo, M. (2025). Game Over? Assessing the impact of gamification discontinuation on mobile banking behaviors. <i>Marketing Science, 44</i>(3), 546–565. https://doi.org/10.1287/mksc.2023.0345",
 "Boyd, C. M., & Ramos Duffaut, J. (2025). On My Own: Boosting financial literacy among disadvantaged youth in Peru. <i>Oxford Bulletin of Economics and Statistics, 87</i>(5), 942–951. https://doi.org/10.1111/obes.12662",
 "Cannistrà, M., De Beckker, K., Agasisti, T., Amagir, A., Põder, K., Vartiak, L., & De Witte, K. (2024). The impact of an online game-based financial education course: Multi-country experimental evidence. <i>Journal of Comparative Economics, 52</i>(4), 825–847. https://doi.org/10.1016/j.jce.2024.08.001",
 "Carvalho, R., Prada, R., Pacheco, C., Pires, G., & Oom, F. (2026). The impact of gamification on engagement in a financial literacy app. In <i>Videogame Sciences and Arts (VJ 2025)</i> (pp. 31–43). Springer. https://doi.org/10.1007/978-3-032-31642-4_3",
 "Central Bank of Kenya. (2024). <i>2024 FinAccess Household Survey: Main report</i>. Nairobi: Central Bank of Kenya. https://www.centralbank.go.ke/",
 "CleverTap. (2025). <i>BFSI benchmark report: Retention</i>. https://clevertap.com/wp-content/uploads/2025/11/BFSI-Benchmark-Report-Retention.pdf",
 "Demirgüç-Kunt, A., Klapper, L., Singer, D., & Ansar, S. (2022). <i>The Global Findex Database 2021: Financial inclusion, digital payments, and resilience in the age of COVID-19</i> (Gender brief). World Bank. https://www.worldbank.org/en/publication/globalfindex",
 "Deterding, S., Dixon, D., Khaled, R., & Nacke, L. (2011). From game design elements to gamefulness: Defining “gamification”. In <i>Proceedings of the 15th International Academic MindTrek Conference</i> (pp. 9–15). ACM. https://doi.org/10.1145/2181037.2181040",
 "Fernandes, D., Lynch, J. G., Jr., & Netemeyer, R. G. (2014). Financial literacy, financial education, and downstream financial behaviors. <i>Management Science, 60</i>(8), 1861–1883. https://doi.org/10.1287/mnsc.2013.1849",
 "World Bank. (2024). <i>Digital finance inclusion: Demand-side barriers</i>. Digital Finance Partnership. https://digitalfinance.worldbank.org/topics/gender/demand-side-barriers",
 "Hamari, J., Koivisto, J., & Sarsa, H. (2014). Does gamification work? — A literature review of empirical studies on gamification. In <i>Proceedings of the 47th Hawaii International Conference on System Sciences</i> (pp. 3025–3034). IEEE. https://doi.org/10.1109/HICSS.2014.377",
 "Hashim, N., Scopelliti, I., & Steinmetz, J. (2021). <i>Gamification can help consumers reach their saving goals</i>. Think Forward Initiative. https://openaccess.city.ac.uk/id/eprint/26272/",
 "Kaiser, T., & Menkhoff, L. (2017). Does financial education impact financial behavior, and if so, when? <i>World Bank Economic Review, 31</i>(3), 611–630. https://doi.org/10.1093/wber/lhx007",
 "Kaiser, T., & Menkhoff, L. (2019). Financial education in schools: A meta-analysis of experimental studies. <i>Economics of Education Review, 78</i>, 101930. https://doi.org/10.1016/j.econedurev.2019.101930",
 "Kučak, D., Milun, T., & Kržak, L. (2026). Gamification in financial education: Design, implementation, and evaluation of a learning solution. In <i>Recent Trends in Intelligence Enabled Research</i> (Lecture Notes in Networks and Systems, vol. 1959). Springer. https://doi.org/10.1007/978-3-032-25446-7_25",
 "Levy, S., Howard, R. C., & Lukas, M. (2026). <i>Youth Participation in Financial Education: A Large-Scale Field Experiment</i> (Working paper, 31 January 2026). Stanford Initiative for Financial Decision-Making. https://ifdm.stanford.edu/",
 "Lusardi, A., Menkhoff, L., & Urban, C. (2022). Financial education affects financial knowledge and downstream behaviors. <i>Journal of Financial Economics, 145</i>(2), 255–272. https://doi.org/10.1016/j.jfineco.2021.09.022",
 "Miller, M., Reichelstein, J., Salas, C., & Zia, B. (2014). <i>Can you help someone become financially capable? A meta-analysis of the literature</i> (World Bank Policy Research Working Paper No. 6745). World Bank. https://doi.org/10.1596/1816-0706-6745",
 "Moscoe, E., Agot, K., & Thirumurthy, H. (2019). Effect of a prize-linked savings intervention on savings and healthy behaviors among men in Kenya: A randomized clinical trial. <i>JAMA Network Open, 2</i>(9), e1911162. https://doi.org/10.1001/jamanetworkopen.2019.11162",
 "NIER Global. (2025). <i>Gamified savings as a problem gambling intervention in Kenya and Uganda</i> (Policy brief). https://nieraglobal.org/",
 "Ontario Securities Commission. (2026). <i>Gamification and retail investing: Positive use cases and mitigation techniques</i>. Ontario Securities Commission. https://www.osc.ca/en/investors/investor-research-and-reports/gamification-and-retail-investing-positive-use-cases-and-mitigation-techniques",
 "Ruiz-Carhuamaca, A. N., Yauricasa-Seguil, J. A., Morales-Arevalo, J. C., & Ravindran, G. (2026). Development of a personalized gamified mobile learning app using an AI-based virtual assistant for financial literacy. <i>SpringerLink</i>. https://doi.org/10.1007/s44217-026-01858-3",
 "Sailer, M., & Homner, L. (2020). The gamification of learning: A meta-analysis. <i>Educational Psychology Review, 32</i>(1), 77–112. https://doi.org/10.1007/s10648-019-09498-w",
 "Sconti, A. (2022). Digital vs. in-person financial education: What works best for Generation Z? <i>Journal of Economic Behavior & Organization, 194</i>, 300–318. https://doi.org/10.1016/j.jebo.2021.12.001",
 "Sitzmann, T. (2011). A meta-analytic examination of the instructional effectiveness of simulation-based learning. <i>Personnel Psychology, 64</i>(2), 489–528. https://doi.org/10.1111/j.1745-6924.2011.01236.x",
 "Sarr, L., Sadhu, S., & Fiala, N. (2012). <i>Bringing the bank to the doorstep: Does financial education influence savings behavior among the poor? Evidence from a randomized financial literacy program in India</i> (World Bank Working Paper). World Bank. https://documents1.worldbank.org/",
 "World Bank. (2025). <i>The Global Findex Database 2025: Connectivity and financial inclusion in the digital economy</i>. World Bank. https://www.worldbank.org/en/publication/globalfindex",
 "Apiors, E. K. (2022). Effects of mobile money education on mobile money usage: Evidence from Ghana. <i>PMC</i> (PMC9005914). https://pmc.ncbi.nlm.nih.gov/articles/PMC9005914/",
 "Zhang, Y., van Horen, F., & Zeelenberg, M. (2021). Increasing saving intentions through leaderboards: A gamification approach. <i>PLoS ONE, 16</i>(4), e0249283. https://doi.org/10.1371/journal.pone.0249283",
 "GetStream. (2026). <i>2026 guide to app retention by rates (with metrics, statistics, and tips)</i>. https://getstream.io/blog/app-retention-guide/",
 "Financial Conduct Authority. (2024). <i>The effectiveness of financial education programs: A policy-oriented literature review</i>. Financial Conduct Authority. https://www.fca.org.uk/publication/external-research/chasm-financial-education-literature-review.pdf",
 "Lusardi, A., & Mitchell, O. S. (2014). The economic importance of financial literacy: Theory and evidence. <i>Journal of Economic Literature, 52</i>(1), 5–44. https://doi.org/10.1257/jel.52.1.5",
 "Thaler, R. H., & Benartzi, S. (2004). Save more tomorrow™: Using behavioral insights to increase employee saving. <i>Journal of Political Economy, 112</i>(S1), 164–187. https://doi.org/10.1086/380035",
]
for i, r in enumerate(refs, 1):
    story.append(Paragraph(f"<b>[{i}]</b>  {r}", tiny))
story.append(Spacer(1, 10))
story.append(P("<b>Source-count check.</b> The bibliography contains 34 named public sources. In-text citations use [1]–[34]. "
              "The report does not include an unfalsifiable pooled estimate; it reports study-level results and labels their designs.", small))

doc.build(story)
print("built", OUT)