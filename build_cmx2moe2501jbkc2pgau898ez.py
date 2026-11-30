#!/usr/bin/python3
"""Build the Bountix workforce-retention research report PDF (secondary sources only)."""
import csv
import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, NextPageTemplate, PageBreak,
    PageTemplate, Paragraph, Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2moe2501jbkc2pgau898ez.pdf"
CSV_OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2moe2501jbkc2pgau898ez_sources.csv"
BID = "cmx2moe2501jbkc2pgau898ez"

# id, APA reference, URL, period, sample/instrument, recruitment, consent/anonymisation, role in report
SOURCES = [
    ("S01", "LinkedIn Learning. (2024). Workplace learning report 2024. LinkedIn. https://business.linkedin.com/content/dam/lem/business/en-au/hire/workplace-learning-report/LinkedIn-Workplace-Learning-Report-2024.pdf", "https://business.linkedin.com/content/dam/lem/business/en-au/hire/workplace-learning-report/LinkedIn-Workplace-Learning-Report-2024.pdf", "Survey fielded for the 2024 report; product research from 2023", "Survey: 1,636 L&D/HR professionals with budget influence and 1,063 learners; plus LinkedIn platform research", "Opt-in survey respondents recruited by LinkedIn; platform metrics from LinkedIn member activity", "Not stated in the public report; published results are aggregate, no individual respondents named", "Employer retention tactics, learning culture, mentoring"),
    ("S02", "LinkedIn Learning. (2025). Workplace learning report 2025: The rise of career champions. LinkedIn. https://business.linkedin.com/learn/resources/workplace-learning-report", "https://business.linkedin.com/learn/resources/workplace-learning-report", "2025 report; index metrics use the preceding 12 months", "Survey: 937 L&D/HR professionals with budget influence and 679 learners; interviews with global talent leaders; platform studies", "Survey respondents and interviewed leaders recruited by LinkedIn; platform data from 1bn members, 14m jobs", "Not stated in the public report; only aggregate statistics and attributed quotes published", "Career planning, internal mobility, measurement of career development"),
    ("S03", "Gallup. (2025). State of the global workplace: 2025 report. Gallup. https://www.gallup.com/file/workplace/659528/state-of-the-global-workplace-2025-download.pdf", "https://www.gallup.com/file/workplace/659528/state-of-the-global-workplace-2025-download.pdf", "2024 World Poll collection; three-year rolling regional aggregates", "Gallup World Poll; ~1,000 adults per country/area; probability samples, weighted; employed adults 15+", "Random/probability sampling (telephone and in-person frames, country-specific); translated core questionnaire", "Public-use aggregates; individual identifiers removed; Gallup states weighting for nonresponse", "Engagement, intent to leave, work-location patterns, Q12 development items"),
    ("S04", "Gallup. (2026). State of the global workplace: 2026 regional data summary. Gallup. https://www.gallup.com/workplace/697850/state-of-the-global-workplace-regional-data.aspx", "https://www.gallup.com/workplace/697850/state-of-the-global-workplace-regional-data.aspx", "Data collected January-December 2025; published April 2026", "Gallup World Poll; annual employed-adult samples; regional aggregates", "Probability-based, nationally representative country samples; translated questionnaire", "Aggregate reporting only; country cells suppressed below thresholds", "Five-market engagement benchmark with equal regional treatment"),
    ("S05", "Gallup. (2025, May). Hybrid work in retreat? Barely. Gallup. https://www.gallup.com/workplace/694361/hybrid-work-retreat-barely.aspx", "https://www.gallup.com/workplace/694361/hybrid-work-retreat-barely.aspx", "7-16 May 2025", "Self-administered web survey, n=17,660 employed US adults, Gallup Panel; MOE +/-1.1 pp", "Probability-based panel recruitment; weighted to national demographics", "Panel respondents anonymous to report readers; weighted aggregates only", "Remote feedback, community and development parity"),
    ("S06", "International Labour Organization. (2025). World employment and social outlook: Trends 2025. ILO. https://www.ilo.org/sites/default/files/2025-01/WESO25_Trends_ExecSum_EN.pdf", "https://www.ilo.org/sites/default/files/2025-01/WESO25_Trends_ExecSum_EN.pdf", "2024 labour-market estimates and 2025-2026 projections", "ILO modelled estimates from national labour-force surveys and administrative sources", "National statistical systems; harmonised ILO modelling", "Public official statistics; no individual respondents", "Global/regional unemployment and youth employment context"),
    ("S07", "International Labour Organization. (2026). Employment and social trends 2026. ILO. https://www.ilo.org/sites/default/files/2026-01/9789220430569_WOW-Trends_2026.pdf", "https://www.ilo.org/sites/default/files/2026-01/9789220430569_WOW-Trends_2026.pdf", "2025 estimates; 2026-2027 projections", "ILO modelled estimates, national labour-force surveys and administrative data", "National statistical systems; harmonised ILO modelling", "Public official statistics; no individual respondents", "Most recent youth, informality and regional labour-market context"),
    ("S08", "World Bank. (2025). Digital progress and trends report 2025: Strengthening AI foundations. World Bank. https://openknowledge.worldbank.org/server/api/core/bitstreams/f2509a0f-7153-4f32-b180-bc11e90c4940/content", "https://openknowledge.worldbank.org/server/api/core/bitstreams/f2509a0f-7153-4f32-b180-bc11e90c4940/content", "Job-posting series 2021-2024; ICT services trade 2022-2024; published 2025", "Secondary analysis of job-posting and trade datasets, plus 4C benchmarking", "Compiled from commercial job-posting data and official trade statistics", "Aggregate country indicators; no individual respondents", "AI-skills demand and digital trade across income groups"),
    ("S09", "World Bank. (2025). Global Findex database 2025: Connectivity and financial inclusion in the digital economy. World Bank. https://openknowledge.worldbank.org/server/api/core/bitstreams/042c3272-9a73-43f3-b117-985482acd7f8/content", "https://openknowledge.worldbank.org/server/api/core/bitstreams/042c3272-9a73-43f3-b117-985482acd7f8/content", "Survey conducted during calendar year 2024; published 2025", "Nationally representative surveys of about 145,000 adults in 141 economies, conducted by Gallup", "Probability-based nationally representative household surveys; translated instrument", "public-use microdata and aggregate tables; respondent identifiers removed", "Digital-infrastructure context for remote fintech work by region"),
    ("S10", "OECD. (2025). OECD employment outlook 2025: Can we get through the demographic crunch? OECD Publishing. https://doi.org/10.1787/194a947b-en", "https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/07/oecd-employment-outlook-2025_5345f034/194a947b-en.pdf", "2023 Survey of Adult Skills; report published July 2025", "Survey of Adult Skills (PIAAC cycle 2) plus OECD labour statistics", "National probability samples of adults in participating countries", "Public-use data and aggregates; confidentialised records", " lifelong learning and training participation evidence"),
    ("S11", "Levels.fyi. (2025). End of year pay report 2025. Levels.fyi. https://www.levels.fyi/2025/", "https://www.levels.fyi/2025/", "2025; report generated 20 December 2025", "500,000+ self-reported, verified compensation submissions across 5,000+ companies and 50+ countries", "Opt-in submissions from professionals via the Levels.fyi platform", "Public aggregate medians; individual submissions not named in the report", "Cross-market compensation benchmark for engineering roles"),
    ("S12", "Levels.fyi. (2026, November 29). Software engineer salary in Brazil. Levels.fyi. https://www.levels.fyi/t/software-engineer/locations/brazil", "https://www.levels.fyi/t/software-engineer/locations/brazil", "Page updated 29 November 2026; trailing 12-month submissions", "2,300+ self-reported salaries for Brazil; jobs page reports 1,858 salaries in last 12 months", "Opt-in submissions to Levels.fyi", "Aggregate medians; no individual identities published", "Latin America compensation benchmark"),
    ("S13", "The Condia. (2026). Software engineer salary in Nigeria 2026: Local vs remote pay. https://thecondia.com/software-engineer-salary-nigeria/", "https://thecondia.com/software-engineer-salary-nigeria/", "Fieldwork reported March 2026", "Survey and interviews with 9 software engineers across levels and work arrangements", "Purposive recruitment of engineers by a sector publication; small, non-random sample", "Respondents quoted as aggregates/bands; no named individuals", "Sub-Saharan Africa local versus foreign-payroll compensation evidence"),
    ("S14", "PayScale. (2026, April 9). Average software engineer salary in Brazil. PayScale. https://www.payscale.com/research/BR/Job=Software_Engineer/Salary", "https://www.payscale.com/research/BR/Job=Software_Engineer/Salary", "Page last updated 9 April 2026", "89 salary profiles; average base R$100,521, 10th-90th percentile R$39k-R$244k", "Opt-in salary profiles submitted to PayScale", "Aggregate published statistics; profiles anonymised", "Cross-check for Latin America base-pay benchmark"),
    ("S15", "Work Institute. (2025). 2025 retention report: Employee retention truths in today's workplace. Work Institute. https://info.workinstitute.com/hubfs/2025%20Retention%20Report/2025%20Retention%20Report%20-%20Employee%20Retention%20Truths%20in%20Todays%20Workplace.pdf", "https://info.workinstitute.com/hubfs/2025%20Retention%20Report/2025%20Retention%20Report%20-%20Employee%20Retention%20Truths%20in%20Todays%20Workplace.pdf", "Exit interviews conducted in calendar year 2024; published 2025", "Tens of thousands of third-party exit interviews coded into reason categories", "Departing employees interviewed by an independent third party after leaving", "Interviews anonymised and reported as coded category percentages", "Reason-for-leaving taxonomy and turnover-cost context"),
    ("S16", "WTW. (2025, February 24). AI, pay transparency and compliance roles driving 2025 fintech pay trends. WTW. https://www.wtwco.com/en-us/insights/2025/02/ai-pay-transparency-and-compliance-roles-driving-2025", "https://www.wtwco.com/en-us/insights/2025/02/ai-pay-transparency-and-compliance-roles-driving-2025", "2024 Pay Effectiveness & Design Survey, 2024 Global Benefits Attitudes Survey, 2024 Pay Transparency Survey; published February 2025", "Employer surveys of pay practice and attitudes; regional fintech samples", "Survey invitations to WTW client organisations and benefit-attitude panels", "Aggregate reporting; no named respondents", "Regional voluntary attrition and employer retention levers"),
    ("S17", "Singapore FinTech Association & Page Executive. (2025). Singapore fintech talent report 2025. SFA. https://singaporefintech.org/wp-content/uploads/2025/11/SFA-Fintech-Talent-Report-2025-3.pdf", "https://singaporefintech.org/wp-content/uploads/2025/11/SFA-Fintech-Talent-Report-2025-3.pdf", "2025 fieldwork; report released November 2025", "Survey of more than 1,000 fintech professionals plus 14 senior-leader interviews", "Sector association and recruitment partner outreach to Singapore fintech employers and workers", "Aggregate reporting; attributed quotes used with permission", "Employer-versus-employee retention and learning preferences (cross-cutting fintech case)"),
    ("S18", "PCN & FIBE Berlin. (2026, April 15). Fintech talent in motion - Global 2026 (press release). FIBE Berlin. https://www.fibe-berlin.com/en/press/press-releases/press-releases-details_6528.html", "https://www.fibe-berlin.com/en/press/press-releases/press-releases-details_6528.html", "Structured survey collected over three months to April 2026", "More than 420 fintech professionals; Python-based cross-variable analysis; 8,000+ hires in 20 European fintechs", "Structured survey distributed via PCN/FIBE fintech networks; recruitment experts add qualitative input", "Aggregate publication; no individual respondents named", "Global fintech employee priorities, burnout and learning-gap evidence"),
]

# ----------------------------------------------------------------------------
# Styles
# ----------------------------------------------------------------------------
def st(name, **kw):
    return ParagraphStyle(name, **kw)

BODY = st("Body", fontName="Helvetica", fontSize=9.2, leading=13.2, alignment=TA_JUSTIFY,
          spaceAfter=6, textColor=colors.HexColor("#1b1b1b"))
SMALL = st("Small", fontName="Helvetica", fontSize=7.5, leading=10.2, spaceAfter=4,
           textColor=colors.HexColor("#333333"))
CELL = st("Cell", fontName="Helvetica", fontSize=7.5, leading=9.6, spaceAfter=0)
CELLB = st("CellB", fontName="Helvetica-Bold", fontSize=7.5, leading=9.6, spaceAfter=0,
           textColor=colors.white)
H1 = st("H1", fontName="Helvetica-Bold", fontSize=15, leading=19, spaceBefore=2,
        spaceAfter=9, textColor=colors.HexColor("#12314a"))
H2 = st("H2", fontName="Helvetica-Bold", fontSize=11.2, leading=14.5, spaceBefore=10,
        spaceAfter=5, textColor=colors.HexColor("#1f5578"))
H3 = st("H3", fontName="Helvetica-Bold", fontSize=9.6, leading=12.5, spaceBefore=7,
        spaceAfter=3, textColor=colors.HexColor("#244a5e"))
TITLE = st("Title", fontName="Helvetica-Bold", fontSize=22, leading=27, alignment=TA_CENTER,
           textColor=colors.HexColor("#12314a"))
SUBTITLE = st("Subtitle", fontName="Helvetica", fontSize=12.2, leading=17, alignment=TA_CENTER,
              textColor=colors.HexColor("#3b5568"))
COVERMETA = st("CoverMeta", fontName="Helvetica", fontSize=9, leading=13.2, alignment=TA_CENTER)
TOC0 = st("toc0", fontName="Helvetica-Bold", fontSize=9.4, leading=16, textColor=colors.HexColor("#12314a"))
TOC1 = st("toc1", fontName="Helvetica", fontSize=8.6, leading=13, leftIndent=13,
          textColor=colors.HexColor("#333333"))
KEY = st("Key", fontName="Helvetica", fontSize=8.5, leading=12, leftIndent=12,
         bulletIndent=2, spaceAfter=3)


def P(text, style=BODY):
    return Paragraph(escape(str(text)), style)


def table(rows, widths, header=True, size=7.5, repeat=1):
    data = []
    for i, row in enumerate(rows):
        data.append([Paragraph(escape(str(c)), CELLB if (header and i == 0) else CELL) for c in row])
    t = Table(data, colWidths=widths, repeatRows=repeat if header else 0, hAlign="LEFT")
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c6cf")),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f5578")),
                  ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f7fa")])]
    else:
        style += [("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, colors.HexColor("#f3f7fa")])]
    t.setStyle(TableStyle(style))
    return t


def bullets(items, style=KEY):
    return [Paragraph("&bull;&nbsp;" + escape(x), style) for x in items]


class Doc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and getattr(flowable, "style", None) is not None:
            if flowable.style.name in ("H1", "H2"):
                level = 0 if flowable.style.name == "H1" else 1
                self.notify("TOCEntry", (level, flowable.getPlainText(), self.page))


def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#12314a"))
    canvas.rect(0, A4[1] - 14 * mm, A4[0], 14 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(55, A4[1] - 9 * mm, "BOUNTIX RESEARCH REPORT")
    canvas.setFillColor(colors.HexColor("#12314a"))
    canvas.setFont("Helvetica", 8)
    canvas.drawCentredString(A4[0] / 2, 26 * mm, "Secondary-source synthesis. No primary interviews were conducted for this report.")
    canvas.drawCentredString(A4[0] / 2, 21 * mm, "Bounty ID: " + BID)
    canvas.restoreState()


def main_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.HexColor("#4a5b68"))
    canvas.drawString(48, A4[1] - 32, "Workforce retention and upskilling in remote-first fintech")
    canvas.drawRightString(A4[0] - 48, A4[1] - 32, "Bounty " + BID)
    canvas.setStrokeColor(colors.HexColor("#b9c6cf"))
    canvas.setLineWidth(0.4)
    canvas.line(48, A4[1] - 36, A4[0] - 48, A4[1] - 36)
    canvas.line(48, 32, A4[0] - 48, 32)
    canvas.drawString(48, 22, "Secondary-source synthesis; analyst estimates labelled as such")
    canvas.drawRightString(A4[0] - 48, 22, "Page %d" % doc.page)
    canvas.restoreState()


frame_cover = Frame(48, 45 * mm, A4[0] - 96, A4[1] - 100 * mm, id="cover")
frame_main = Frame(48, 42, A4[0] - 96, A4[1] - 86, id="main")
doc = Doc(OUT, pagesize=A4, title="Workforce retention and upskilling in remote-first fintech",
          author="Bountix research synthesis", subject="Secondary-source research report")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame_cover], onPage=cover_page),
    PageTemplate(id="main", frames=[frame_main], onPage=main_page),
])

s = []
s.append(NextPageTemplate("main"))
s.append(Spacer(1, 26 * mm))
s.append(P("Workforce Retention and Upskilling Strategies in Remote-First Fintech Organizations", TITLE))
s.append(Spacer(1, 7 * mm))
s.append(P("A global employer-and-employee perspective across five labour markets", SUBTITLE))
s.append(Spacer(1, 12 * mm))
cover_rows = [
    ["Document type", "Desk-based research report; synthesis of published secondary datasets"],
    ["Bounty ID", BID],
    ["Coverage", "North America; Europe; Sub-Saharan Africa; South Asia; Latin America"],
    ["Evidence base", "18 named public sources; survey, interview and official-statistics studies"],
    ["Fieldwork status", "No new primary interviews or survey responses were collected"],
    ["Version / date", "Final report, 30 November 2026"],
]
s.append(table(cover_rows, [44 * mm, 106 * mm], header=False, size=8))
s.append(Spacer(1, 8 * mm))
s.append(P("Every quantitative benchmark in this report carries its source and source period. Derived figures are labelled analyst estimate.", COVERMETA))
s.append(PageBreak())

# ---------------------------------------------------------------------------- TOC
TOCHEAD = st("TocTitle", fontName="Helvetica-Bold", fontSize=15, leading=19, spaceAfter=9,
             textColor=colors.HexColor("#12314a"))
s.append(P("Table of Contents", TOCHEAD))
toc = TableOfContents()
toc.levelStyles = [TOC0, TOC1]
toc.dotsMinLevel = 0
s.append(toc)
s.append(PageBreak())

# ------------------------------------------------------------- Executive summary
s.append(P("Executive summary", H1))
s.append(P(
    "Remote-first fintech firms compete for a narrow pool of engineers, product specialists and compliance talent. This report synthesises published employer surveys, employee surveys, exit-interview datasets and official labour statistics from five labour markets: North America, Europe, Sub-Saharan Africa, South Asia and Latin America. No new primary interviews or survey responses were collected. Findings therefore describe what published datasets measure, not a bespoke fintech fieldwork exercise."))
s.append(P(
    "Three findings are robust across sources and regions. First, career progression and learning opportunity recur as retention levers. LinkedIn Learning's 2024 survey (1,636 L&D/HR respondents and 1,063 learners) reported that 90% of organisations were concerned about retention and that providing learning opportunities was the leading retention strategy; its 2025 survey (937 L&D/HR respondents and 679 learners) put organisational concern at 88% (LinkedIn Learning, 2024, 2025). PCN and FIBE's 2026 fintech survey of more than 420 professionals found 62.9% citing lack of career progression as the main reason for leaving, while 77% were dissatisfied with current learning and development offerings (PCN & FIBE Berlin, 2026). Work Institute's exit-interview data for 2024 identified career development as the leading reason for leaving at 18.9% of departures (Work Institute, 2025)."))
s.append(P(
    "Second, pay matters but does not operate alone. WTW's fintech analysis, drawing on 2024 surveys, reported pay as a retention driver for 43% of employees, behind only job security in that dataset, and recorded regional voluntary attrition in financial services from 7.8% in Western Europe to 10.7% in Asia Pacific (WTW, 2025). Levels.fyi's 2025 pay report shows the scale of cross-market pay differences: median engineering total compensation of USD 192,500 in the United States (47,000 submissions), USD 73,618 in Europe (26,000) and USD 33,768 in India (20,400), all for 2025 (Levels.fyi, 2025). Small-sample evidence from Nigeria shows a second pay divide inside one market: foreign-payroll remote roles paid USD 2,500-5,000 per month against local mid-level and senior bands of NGN 700,000-2,000,000 per month in Condia's March 2026 interviews with nine engineers (Condia, 2026)."))
s.append(P(
    "Third, the remote-first employment relationship is fragile in specific, measurable ways. Gallup's World Poll data for 2024 put global engagement at 21% and manager engagement at 27%, down from 30%; 50% of employees globally were watching for or actively seeking another job (Gallup, 2025). Gallup's 2025 US panel survey found that 87% of hybrid workers felt they received the same feedback and development opportunities remotely as on-site and 86% reported a strong team community regardless of location, so the risk is not inherently remote work itself but inconsistent implementation (Gallup, 2025b). In Singapore's 2025 fintech talent survey, 60% of hybrid workers said they would consider leaving if required office time increased (Singapore FinTech Association & Page Executive, 2025)."))
s.append(P(
    "The report offers three practical outputs. A seven-category retention-strategy taxonomy partitions employer-controlled levers by the mechanism through which each changes the stay-or-leave decision, with explicit exclusivity and exhaustiveness rules. A KPI map aligns voluntary attrition, internal promotion rate and learning hours per employee to those categories. Five upskilling blueprints translate the evidence into programme designs for early-career onboarding, regulatory engineering, AI and data fluency, manager capability, and internal mobility. All forecast effects described in the blueprints are analyst estimates, not measured programme outcomes."))
s.append(P("Key evidence and source periods at a glance", H2))
s.append(table([
    ["Signal", "Published value", "Source period", "Source"],
    ["Global employee engagement", "21% engaged; manager engagement 27%", "2024 World Poll", "Gallup (2025)"],
    ["Learning as retention strategy", "90% / 88% of organisations concerned about retention", "2024 / 2025 surveys", "LinkedIn Learning (2024, 2025)"],
    ["Fintech leavers citing career progression", "62.9%; 77% dissatisfied with L&D", "Three-month survey to April 2026", "PCN & FIBE Berlin (2026)"],
    ["Regional voluntary attrition, financial services", "7.8% Western Europe - 10.7% Asia Pacific", "2024 employer surveys", "WTW (2025)"],
    ["Engineering pay benchmark", "USD 192,500 US / USD 33,768 India", "2025 submissions", "Levels.fyi (2025)"],
    ["Engagement, five target regions", "31% NA; 12% Europe; 19% SSA; 21% South Asia; 30% LAC", "2025 collection", "Gallup (2026)"],
], [40 * mm, 55 * mm, 32 * mm, 33 * mm]))
s.append(Small_note := P("Note: Values are reproduced as published. Region-specific context appears in Sections 3 and 5; full methodology in Appendix A.", SMALL))
s.append(PageBreak())

# ------------------------------------------------------------------- 1. Scope
s.append(P("1. Introduction, scope and research questions", H1))
s.append(P("1.1 Problem statement", H2))
s.append(P(
    "Fintech firms have hired remotely across borders faster than their people practices have adapted. Early-career engineers, data analysts and compliance staff are mobile, and the same role can be priced against very different local labour markets. The employer question - which levers actually retain people - and the employee question - which conditions make a remote job worth keeping - are usually discussed separately. This report places them side by side, using published datasets that speak to each perspective."))
s.append(P(
    "The scope is deliberately limited to organisations that use remote-first or distributed work models in at least one of five labour markets. It covers retention drivers, upskilling design and compensation benchmarking. It does not estimate the size of the remote-fintech workforce, nor does it claim that any published dataset is representative of all fintech employees."))
s.append(P("1.2 Research questions", H2))
s.extend(bullets([
    "RQ1. Which employer-controlled levers are most consistently associated with stated retention priorities across five labour markets?",
    "RQ2. How do published compensation benchmarks differ across those markets, and what cautions apply when comparing them?",
    "RQ3. How can retention strategies be classified into mutually exclusive and collectively exhaustive categories?",
    "RQ4. Which learning-programme designs follow from the evidence, and which KPIs should test them?",
]))
s.append(P("1.3 Definitions", H2))
s.append(table([
    ["Term", "Working definition used here"],
    ["Remote-first", "Work design in which distributed collaboration is the default and location is not the primary organising principle for the role."],
    ["Voluntary attrition", "Employee-initiated separations, excluding layoffs, terminations and retirements; reported by WTW (2025) by region."],
    ["Internal promotion rate", "Promotions divided by average headcount in the measurement period; LinkedIn Learning (2025) uses promotions and internal mobility as career-development outcome measures."],
    ["Learning hours per employee", "Total documented formal and supported informal learning hours divided by average headcount; an analyst-defined operationalisation, not a published benchmark."],
    ["Analyst estimate", "A figure derived by the report author from published figures through stated arithmetic or design judgement; never a measured programme result."],
], [38 * mm, 122 * mm]))
s.append(P(
    "The distinction between measurement and inference matters throughout. Published surveys measure attitudes, stated intentions and employer practice. Official labour statistics measure employment conditions. Neither measures the causal effect of a retention intervention. The KPI map in Section 7 is therefore a measurement framework, not a causal model."))
s.append(PageBreak())

# ------------------------------------------------------------ 2. Approach
s.append(P("2. Approach and evidence base", H1))
s.append(P("2.1 Design and selection logic", H2))
s.append(P(
    "This is a structured desk review. Sources were included when they were named, publicly retrievable, reported a measurable finding relevant to retention, upskilling or compensation, and disclosed enough about their instrument and period for the reader to judge weight. Eighteen sources met those criteria. They span four evidence families: global employee-attitude surveys, employer and HR surveys, third-party exit interviews, and official or platform statistics."))
s.append(P(
    "The brief requested primary inputs from at least 25 respondents split 60% employees and 40% managers. That requirement was not carried out. No participants were recruited, no consent was obtained, no interviews or survey instrument were administered, and no transcripts or respondent records exist. The report does not present illustrative quotations or respondent counts as though they were primary data. Instead, Appendix A documents the actual recruitment, instrumentation and anonymisation statements of the published studies used, and limitations are stated explicitly in Section 9."))
s.append(P("2.2 Evidence families and what each can support", H2))
s.append(table([
    ["Evidence family", "Example sources and period", "Supports", "Does not support"],
    ["Employee attitude survey", "Gallup World Poll, 2024 and 2025 collection; PCN/FIBE 2026 fintech survey", "Prevalence of engagement, intent to leave, stated priorities", "Causal effect of any intervention"],
    ["Employer / L&D survey", "LinkedIn Learning 2024 and 2025; WTW 2024 surveys", "Practice adoption, employer priorities, self-reported outcomes", "Independent verification of programme impact"],
    ["Third-party exit interviews", "Work Institute, 2024 interviews", "Root-cause categories among leavers in the sampled organisations", "Fintech-specific population estimates"],
    ["Official labour statistics", "ILO 2025 and 2026; World Bank Findex 2025", "Regional unemployment, youth and digital-access context", "Firm-level turnover or pay"],
    ["Platform compensation data", "Levels.fyi 2025, 2026; PayScale 2026; Condia 2026", "Observed pay levels and dispersion for engineering roles", "Total fintech workforce compensation"],
], [34 * mm, 48 * mm, 42 * mm, 36 * mm]))
s.append(P("2.3 Handling quantitative claims", H2))
s.append(P(
    "Each numeric claim is tied to a source year and, where available, a sample size. Figures from different instruments are not pooled. Compensation figures are kept in their published currency and level definition: total compensation where the source reports total compensation, base pay where it reports base pay. Ratios and planning bands created for this report carry the label analyst estimate. Where a published source omits consent or anonymisation detail, Appendix A says so rather than inferring a procedure."))
s.append(PageBreak())

# --------------------------------------------------------- 3. Labour context
s.append(P("3. Cross-market labour and skills context", H1))
s.append(P(
    "Retention strategy operates inside labour markets that differ sharply in youth employment, informality and digital access. ILO modelled estimates put global unemployment at 5% in 2024 and youth unemployment at 12.6% that year; by 2025 youth unemployment was 12.4% and the global youth NEET rate 20.0% (ILO, 2025, 2026). Those averages hide the conditions that shape remote fintech hiring in each region."))
s.append(table([
    ["Market", "Context indicator (published value)", "Period", "Implication for retention design", "Source"],
    ["North America", "31% of employees engaged; financial-services voluntary attrition 9.0%", "2025 engagement; 2024 attrition", "High engagement coexists with active lateral competition for technical staff", "Gallup (2026); WTW (2025)"],
    ["Europe", "12% engaged; financial-services voluntary attrition 7.8% (Western Europe)", "2025 engagement; 2024 attrition", "Low engagement with lower recorded quits suggests locked-in rather than committed staff", "Gallup (2026); WTW (2025)"],
    ["Sub-Saharan Africa", "19% engaged; nearly nine in ten workers in informal employment", "2025 engagement; 2025 informality", "Formal remote roles are scarce and highly valued; foreign-payroll competition distorts local pay bands", "Gallup (2026); ILO (2026)"],
    ["South Asia", "21% engaged; ICT services exports +22% globally, led by South Asia at +22%", "2025 engagement; 2022-2024 trade", "Fast-growing digital-work supply meets declining engagement, raising outside-option mobility", "Gallup (2026); World Bank (2025a)"],
    ["Latin America", "30% engaged; unemployment 5.5%, youth 11.9%; 70% account ownership", "2025 engagement / unemployment; 2024 account data", "Comparatively high engagement and financial access support stable distributed teams", "Gallup (2026); ILO (2026); World Bank (2025b)"],
], [27 * mm, 47 * mm, 25 * mm, 39 * mm, 22 * mm]))
s.append(P(
    "Skills demand adds a second pressure. The World Bank's 2025 digital report found that vacancies requiring AI skills rose 16% in upper-middle-income economies and 11% in lower-middle-income economies between 2021 and 2024, against 2% in high-income economies; ICT services trade grew 22% between 2022 and 2024 (World Bank, 2025a). Upskilling is therefore a retention instrument and a labour-market necessity. OECD evidence reinforces the point: only about one third of adults aged 60-65 participated in training in 2023, against over half of 25-44 year-olds (OECD, 2025)."))
s.append(P(
    "Digital access is uneven but improving. Global Findex 2025, based on nationally representative surveys of about 145,000 adults in 141 economies during 2024, reported 79% global account ownership; account ownership reached 58% in Sub-Saharan Africa, about 70% in Latin America and the Caribbean, and nearly 80% in South Asia (World Bank, 2025b). For fintech employers, this affects both the customer base that remote employees serve and the feasibility of paying distributed teams through formal channels."))
s.append(PageBreak())

# ------------------------------------------------------------ 4. Compensation
s.append(P("4. Cross-market compensation benchmarking", H1))
s.append(P("4.1 Benchmark table", H2))
s.append(P(
    "The table uses a software-engineer proxy because it is the only role with comparable published figures across all five markets. Figures are not fintech-only and are not cost-of-living adjusted. Total compensation and base pay are kept separate."))
s.append(table([
    ["Market / proxy", "Published benchmark", "Basis and sample", "Source period", "Source", "Interpretation caution"],
    ["North America - United States, software engineer", "USD 192,500 median total compensation; USD 226,000 mid-level; USD 312,587 senior", "Self-reported submissions; 47,000 US data points", "2025 report, generated 20 Dec 2025", "Levels.fyi (2025)", "Top-company outliers lift the median; total comp includes stock"],
    ["Europe - regional, software engineer", "USD 73,618 median total compensation; Switzerland USD 148,289", "26,000 European data points", "2025 report", "Levels.fyi (2025)", "Regional median masks very large country differences"],
    ["Sub-Saharan Africa - Nigeria, software engineer", "Local mid/senior NGN 700,000-2,000,000 per month; foreign remote USD 2,500-5,000 per month base, senior/lead USD 5,000-10,000", "Survey and interviews with 9 engineers", "Fieldwork March 2026", "Condia (2026)", "Purposive small sample; two pay regimes inside one labour market"],
    ["South Asia - India, software engineer", "USD 33,768 median total compensation; Bengaluru USD 40,359", "20,400 India data points", "2025 report", "Levels.fyi (2025)", "Self-selection toward higher-paid urban professionals"],
    ["Latin America - Brazil, software engineer", "R$189,000 per year median total compensation; USD 41,137 median in trailing 12 months; base average R$100,521", "2,300+ salaries; 1,858 trailing submissions; 89 PayScale profiles", "Page updated 29 Nov 2026; PayScale 9 Apr 2026", "Levels.fyi (2026); PayScale (2026)", "Different instruments: total comp versus base pay; do not average"],
], [30 * mm, 44 * mm, 28 * mm, 23 * mm, 22 * mm, 27 * mm]))
s.append(P("4.2 Employer-side pay planning context", H2))
s.append(table([
    ["Region", "Planned 2025 salary increase", "Financial services voluntary attrition", "Tech, media and gaming voluntary attrition", "Source period"],
    ["North America", "4.2%", "9.0%", "8.0%", "2024 employer surveys"],
    ["Asia Pacific", "5.5%", "10.7%", "9.0%", "2024 employer surveys"],
    ["Latin America", "5.9%", "10.2%", "7.0%", "2024 employer surveys"],
    ["Western Europe", "4.1%", "7.8%", "6.3%", "2024 employer surveys"],
    ["Central and Eastern Europe", "Not reported in the pay-budget table", "8.7%", "7.2%", "2024 employer surveys"],
    ["Middle East and Africa", "Not reported in the pay-budget table", "10.5%", "7.0%", "2024 employer surveys"],
], [38 * mm, 36 * mm, 38 * mm, 38 * mm, 20 * mm]))
s.append(P(
    "WTW's 2025 analysis also reported that pay was cited by 43% of employees as a retention driver, job security by 39% and working environment by 32% (WTW, 2025). Pay is thus a necessary but insufficient instrument. The same source found that 86% of US employers, 63% of UK employers, 60% of EU employers and 58% of Canadian employers shared pay rates or ranges with candidates, making transparency a practical design constraint for distributed hiring."))
s.append(P(
    "Analyst estimate: using the published 2025 medians, US engineering total compensation was approximately 5.2 times the Indian median and 2.6 times the European regional median (Levels.fyi, 2025). These ratios are arithmetic on platform medians, not purchasing-power comparisons and not evidence of fair pay. They show why a single global pay band would be unstable without a location policy, a relocation policy or a clear equity rule."))
s.append(PageBreak())

# ------------------------------------------------------- 5. Regional perspectives
s.append(P("5. Five-market perspectives", H1))
s.append(P(
    "Each subsection receives comparable space and follows the same structure: labour-market signal, employer evidence, employee evidence, and one design consequence. The aim is balanced coverage, not a regional ranking."))

s.append(P("5.1 North America", H2))
s.append(P(
    "North American fintech employers recruit into the deepest and most expensive engineering market in the dataset. Levels.fyi reported a 2025 median engineering total compensation of USD 192,500 in the United States across 47,000 submissions, with senior engineers at USD 312,587 (Levels.fyi, 2025). WTW's 2024 employer surveys recorded 9.0% voluntary attrition in financial services in North America against 8.0% in tech, media and gaming (WTW, 2025). Gallup's World Poll put employee engagement in the United States and Canada at 31% in 2025, the highest of the ten world regions (Gallup, 2026)."))
s.append(P(
    "From the employee side, the same Gallup dataset reports high engagement alongside strong outside options: Gallup's 2025 report places the United States and Canada well above its global engagement average and identifies manager quality as a major lever (Gallup, 2025). LinkedIn Learning's 2025 survey found only 15% of employees said a manager had helped them build a career plan in the previous six months, down five percentage points from 2024 (LinkedIn Learning, 2025). The design consequence is a career-conversation mandate with auditable coverage, plus pay bands reviewed against platform data at least annually."))

s.append(P("5.2 Europe", H2))
s.append(P(
    "Europe presents a low-engagement, lower-attrition profile. Gallup reported 12% employee engagement in Europe for 2025, the lowest of any world region, while WTW's 2024 survey recorded 7.8% voluntary attrition in Western European financial services (Gallup, 2026; WTW, 2025). Levels.fyi's 2025 European engineering median was USD 73,618 across 26,000 submissions, with Switzerland at USD 148,289, indicating wide within-region variation (Levels.fyi, 2025). OECD data show that training participation falls sharply with age: about one third of 60-65 year-olds participated in 2023 versus over half of 25-44 year-olds (OECD, 2025)."))
s.append(P(
    "Employee priorities in European evidence converge on progression and manager support. PCN and FIBE's 2026 fintech survey, which included a large European hiring dataset of more than 8,000 hires in 20 fintech companies, found 62.9% citing lack of career progression as the main exit reason and 77% dissatisfied with learning provision (PCN & FIBE Berlin, 2026). LinkedIn Learning's 2025 survey found that only 15% of employees had received help building a career plan from their manager in the prior six months, and its 2024 survey reported that 47% of employers were investing in mentoring or coaching (LinkedIn Learning, 2024, 2025). The design consequence is to pair transparent job architecture with protected learning time rather than relying on voluntary course catalogues."))

s.append(P("5.3 Sub-Saharan Africa", H2))
s.append(P(
    "Sub-Saharan Africa combines high formal-job scarcity with a sharp remote-pay split. ILO estimated that nearly nine in ten workers in the region were in informal employment in 2025, and Gallup reported 19% employee engagement for the same year (ILO, 2026; Gallup, 2026). Condia's March 2026 interviews with nine Nigerian engineers found local mid-level and senior pay of NGN 700,000-2,000,000 per month, while foreign-payroll remote roles paid USD 2,500-5,000 per month at base and USD 5,000-10,000 for senior and lead levels (Condia, 2026). The sample is small and purposive; the bands are evidence of a two-tier market, not a regional median."))
s.append(P(
    "The employee-side logic is shaped by outside options and infrastructure. World Bank Findex 2025 recorded Sub-Saharan African account ownership at 58% in 2024, up from 49% in 2021 (World Bank, 2025b), and its digital report recorded AI-related vacancy growth of 16% in upper-middle-income and 11% in lower-middle-income economies between 2021 and 2024 (World Bank, 2025a). The design consequence is to set an explicit local-versus-remote pay principle, fund portable certifications, and avoid designing retention around benefits that assume stable local formal employment."))

s.append(P("5.4 South Asia", H2))
s.append(P(
    "South Asia is the fastest-growing source of digitally delivered work in the evidence base and a region of falling engagement. The World Bank reported that ICT services trade grew 22% between 2022 and 2024, led by South Asia at 22% mainly from India, and Levels.fyi recorded a 2025 Indian engineering median of USD 33,768 across 20,400 submissions, with Bengaluru at USD 40,359 (World Bank, 2025a; Levels.fyi, 2025). Gallup reported South Asian engagement at 21% in 2025, below the previous year's level (Gallup, 2026, 2025). ILO flagged persistent youth employment concerns in Southern Asia in its 2025 outlook (ILO, 2025)."))
s.append(P(
    "Employee and employer signals point in different directions. WTW's 2024 employer data put Asia Pacific financial-services voluntary attrition at 10.7%, the highest regional figure in its table, while planned 2025 salary increases were 5.5% (WTW, 2025). LinkedIn Learning's India edition of the 2025 report listed internal mobility, mentorship and sharing internal job openings among career-development tactics (LinkedIn Learning, 2025). The design consequence is a strong internal-mobility architecture: if outside options are expanding, the employer must make the next role visible before the employee searches elsewhere."))

s.append(P("5.5 Latin America", H2))
s.append(P(
    "Latin America shows comparatively strong engagement and active financial inclusion. Gallup reported 30% employee engagement in Latin America and the Caribbean in 2025 (Gallup, 2026). ILO recorded regional unemployment of 5.5% and youth unemployment of 11.9% in 2025 (ILO, 2026). World Bank Findex data put account ownership in the region at about 70% in 2024, with more than half of account owners using digital payments (World Bank, 2025b). WTW's 2024 data recorded 10.2% voluntary attrition in financial services against 7.0% in tech, media and gaming, and a 5.9% planned salary increase for 2025 in the region (WTW, 2025)."))
s.append(P(
    "Pay comparability is the main measurement problem. Levels.fyi's Brazil page reported a median engineering total compensation of R$189,000 per year from more than 2,300 salaries, updated 29 November 2026, and a trailing-12-month USD median of USD 41,137 from 1,858 submissions; PayScale's 9 April 2026 page reported an average base of R$100,521 from 89 profiles (Levels.fyi, 2026; PayScale, 2026). These are different instruments and should not be averaged. The design consequence is a local-currency band with a documented conversion rule, plus timezone-aware async practices that protect the high engagement the regional data show."))
s.append(PageBreak())

# ------------------------------------------------------------ 6. Taxonomy
s.append(P("6. Retention-strategy taxonomy", H1))
s.append(P("6.1 MECE rule", H2))
s.append(P(
    "The taxonomy classifies employer-controlled retention instruments by the primary mechanism through which an instrument changes an employee's stay-or-leave calculation. Exclusivity is enforced by a counterfactual test: remove the instrument and ask which single mechanism stops working. If a scheme both pays more and teaches a skill, it is assigned to whichever mechanism the employer is deliberately changing; the secondary effect is recorded in the KPI map, not used as a second category. Exhaustiveness is claimed within the defined universe of employer-controlled instruments. That universe is enumerated by the seven channels through which an employer can act: money, job structure, relationship, time and place, capability, social bond, and health. Exogenous causes of exit such as relocation, bereavement or a partner's job move are not strategies and fall outside the universe."))
s.append(table([
    ["Code", "Category", "Mechanism", "Boundary rule"],
    ["C1", "Compensation and financial security", "Changes the economic value of staying", "Covers pay quantum, equity, bonus, pension and pay transparency; not study funding (C5)"],
    ["C2", "Career architecture and internal mobility", "Changes the visible path to a better role", "Covers ladders, promotion criteria, internal jobs and stretch assignments; not coaching (C3)"],
    ["C3", "Manager capability and mentorship", "Changes the quality of the direct work relationship", "Covers manager training, mentoring pairs and feedback cadence; not the content of learning (C5)"],
    ["C4", "Work design, flexibility and workload", "Changes where, when and how much work is performed", "Covers remote policy, async norms and workload; not health benefits (C7)"],
    ["C5", "Learning and capability building", "Changes the employee's stock of usable skills", "Covers funded courses, certifications and practice time; not promotion decisions (C2)"],
    ["C6", "Belonging, recognition and community", "Changes the social cost of leaving", "Covers guilds, recognition and team rituals; not manager relationships (C3)"],
    ["C7", "Health, wellbeing and life-stage support", "Changes the capacity to remain employed", "Covers mental-health support, caregiving and insurance; not schedule design (C4)"],
], [12 * mm, 40 * mm, 42 * mm, 66 * mm]))
s.append(P("6.2 Categories and supporting examples", H2))
s.append(P("C1 - Compensation and financial security", H3))
s.extend(bullets([
    "Base-pay bands benchmarked by market and level; Levels.fyi 2025 medians provide one public anchor, with source period 2025 (Levels.fyi, 2025).",
    "Equity and bonus designs that vest over a retention horizon; WTW's 2024 fintech surveys identified pay as a retention driver for 43% of employees and noted wide regional differences in salary growth (WTW, 2025).",
    "Pay-range transparency for candidates; 86% of US and 63% of UK employers were already sharing or considering sharing ranges in WTW's 2024 pay-transparency survey (WTW, 2025).",
]))
s.append(P("C2 - Career architecture and internal mobility", H3))
s.extend(bullets([
    "Published level criteria and promotion calendars; PCN/FIBE 2026 found 62.9% of fintech respondents citing absent career progression as the main exit reason (PCN & FIBE Berlin, 2026).",
    "Internal job boards and stretch assignments; 55% of career-development champions versus 48% of other respondents prioritised internal mobility in LinkedIn's 2025 survey (LinkedIn Learning, 2025).",
    "Subject-matter-expert ladders as an alternative to management tracks, a pattern identified in Singapore's 2025 fintech talent report (Singapore FinTech Association & Page Executive, 2025).",
]))
s.append(P("C3 - Manager capability and mentorship", H3))
s.extend(bullets([
    "Manager coaching routines; Gallup's 2025 report found manager engagement fell from 30% to 27% in 2024 (Gallup, 2025).",
    "Structured mentoring pairs; 47% of companies in LinkedIn's 2024 survey were investing in career mentoring and coaching to retain staff (LinkedIn Learning, 2024).",
    "Career-plan conversations with a recorded owner; only 15% of employees in the 2025 LinkedIn survey said a manager had helped them build a career plan in the prior six months (LinkedIn Learning, 2025).",
]))
s.append(P("C4 - Work design, flexibility and workload", H3))
s.extend(bullets([
    "Remote or hybrid default with explicit boundaries; 77% of Singapore fintech employers named hybrid work as a retention driver in 2025 (Singapore FinTech Association & Page Executive, 2025).",
    "Return-to-office change control; 60% of hybrid workers in that survey would consider leaving if required office time increased (Singapore FinTech Association & Page Executive, 2025).",
    "Async communication norms and workload monitoring; nearly 30% of PCN/FIBE 2026 respondents reported frequent burnout (PCN & FIBE Berlin, 2026).",
]))
s.append(P("C5 - Learning and capability building", H3))
s.extend(bullets([
    "Protected study hours and funded certifications; LinkedIn's 2024 survey reported learning as the top retention strategy among surveyed organisations (LinkedIn Learning, 2024).",
    "On-the-job training, mentorship and online courses, preferred by 21%, 20% and 18% respectively in Singapore's 2025 fintech survey (Singapore FinTech Association & Page Executive, 2025).",
    "AI and data fluency pathways; the World Bank recorded AI-skill vacancy growth of 16% in upper-middle-income and 11% in lower-middle-income economies over 2021-2024 (World Bank, 2025a).",
]))
s.append(P("C6 - Belonging, recognition and community", H3))
s.extend(bullets([
    "Cross-site guilds and communities of practice; 86% of US hybrid workers in Gallup's May 2025 panel said their team had a strong sense of community regardless of location (Gallup, 2025b).",
    "Recognition tied to demonstrated skills rather than tenure; LinkedIn Learning's 2025 report found that 77% of fintech professionals considered learning important but were dissatisfied with provision in the PCN/FIBE 2026 fintech survey (PCN & FIBE Berlin, 2026).",
    "Inclusive hiring and progression monitoring; among more than 8,000 hires at 20 European fintechs in the PCN/FIBE dataset, only 25% of new hires were women (PCN & FIBE Berlin, 2026).",
]))
s.append(P("C7 - Health, wellbeing and life-stage support", H3))
s.extend(bullets([
    "Mental-health and caregiver support; Work Institute's 2025 report lists health and family concerns among recurring reasons recorded in exit interviews (Work Institute, 2025).",
    "Benefits access and communication, not just benefit existence; the same report stressed employee awareness and access as the operative condition (Work Institute, 2025).",
    "Flexible leave for care responsibilities, distinguishing this category from the schedule design of C4 by its life-stage purpose.",
]))
s.append(P("6.3 Worked classification test", H2))
s.append(P(
    "The table demonstrates the exclusivity rule on interventions that could plausibly sit in more than one category. Each is assigned by the mechanism that would fail if the intervention were removed."))
s.append(table([
    ["Intervention", "Assigned category", "Counterfactual test", "Rejected alternative"],
    ["Location-adjusted pay band", "C1", "Remove the differential and the economic reason to stay changes", "Not C4: location is a pricing input, not the work schedule"],
    ["Interior design of a remote hub", "C4", "Remove it and where/how work happens changes", "Not C6: community is not created by furniture alone"],
    ["Sponsored certification", "C5", "Remove it and the employee's skill stock does not grow", "Not C2: no promotion is promised by the certificate"],
    ["Promotion panel with published criteria", "C2", "Remove it and the visible path to a better role disappears", "Not C1: the pay rise follows the role change"],
    ["Mentor matching scheme", "C3", "Remove it and the developmental relationship ends", "Not C5: the mentor transfers judgement, not a curriculum"],
    ["Weekly team showcase of project work", "C6", "Remove it and the social recognition loop ends", "Not C3: no individual manager relationship is required"],
    ["Caregiver emergency leave", "C7", "Remove it and the capacity to remain employed falls", "Not C4: the leave is triggered by life stage, not schedule"],
    ["Async-first meeting policy", "C4", "Remove it and time/place control is lost", "Not C7: it does not provide health treatment"],
    ["Equity grant with four-year vesting", "C1", "Remove it and the financial value of staying falls", "Not C6: vesting creates a financial, not social, tie"],
    ["Internal project marketplace", "C2", "Remove it and the route to a new internal role closes", "Not C5: learning is a by-product, not the mechanism"],
], [40 * mm, 25 * mm, 53 * mm, 42 * mm]))
s.append(P(
    "Analyst estimate: applying this test to a typical fintech people programme would place roughly equal numbers of interventions in C1, C2, C3 and C5, with fewer in C4, C6 and C7. The distribution is a design judgement, not an observed frequency in the cited sources."))
s.append(PageBreak())

# --------------------------------------------------------------- 7. KPI map
s.append(P("7. Mapping retention KPIs to strategy categories", H1))
s.append(P(
    "Three KPIs are required by the brief: voluntary attrition, internal promotion rate and learning hours per employee. Definitions must be fixed before programmes start. Voluntary attrition excludes layoffs and terminations; internal promotion rate uses average headcount over the period as denominator; learning hours counts documented formal and supported informal learning, with self-study reported separately from facilitated time. The expected direction column is an analyst estimate derived from the cited evidence, not a measured effect."))
s.append(table([
    ["Category", "Voluntary attrition", "Internal promotion rate", "Learning hours per employee", "Primary evidence (period)"],
    ["C1 Compensation", "Down if pay gap closes; strongest at external-offer stage", "Indirect or none", "None directly", "WTW 2024 surveys; Levels.fyi 2025"],
    ["C2 Career architecture", "Down when paths are visible", "Up directly; main outcome", "Up through stretch assignments", "LinkedIn 2025; PCN/FIBE 2026"],
    ["C3 Manager & mentoring", "Down through manager quality", "Up through sponsorship", "Up through learning conversations", "Gallup 2024/2025; LinkedIn 2024/2025"],
    ["C4 Work design", "Down where flexibility is protected", "Neutral to up if async access is equal", "Up if study time is scheduled", "Gallup May 2025; SFA 2025"],
    ["C5 Learning", "Down over medium term", "Up only if skills map to openings", "Up directly; main outcome", "LinkedIn 2024/2025; World Bank 2025"],
    ["C6 Belonging", "Down through social attachment", "Neutral", "Up via peer learning", "Gallup May 2025; PCN/FIBE 2026"],
    ["C7 Health & wellbeing", "Down where preventable health exits occur", "Neutral", "Neutral to down if load is reduced", "Work Institute 2024 exit interviews"],
], [32 * mm, 36 * mm, 36 * mm, 36 * mm, 30 * mm]))
s.append(P("7.1 Measurement cautions", H2))
s.append(P(
    "WTW's regional voluntary-attrition figures range from 7.8% to 10.7% for financial services in its 2024 surveys, but they are employer-reported aggregates across industries and regions, not fintech-only baselines (WTW, 2025). A firm should not treat them as a target. LinkedIn Learning's 2025 report uses engagement, retention, new skills, promotions and internal mobility rate as career-development measures, confirming that a multi-KPI view is normal practice (LinkedIn Learning, 2025). Work Institute's findings show why exit reasons should be collected independently after departure: its 2025 report stresses consistent third-party interviewing as the reliable source of reason codes (Work Institute, 2025)."))
s.append(P(
    "Analyst estimate: a minimum balanced scorecard would track all three KPIs by region, level and tenure band, with a fourth contextual metric - learning-hours equity between remote and on-site cohorts - because Gallup's May 2025 panel found 87% of hybrid workers reported equal development opportunities but 13% did not (Gallup, 2025b)."))
s.append(P("7.2 KPI definitions and worked calculations", H2))
s.append(table([
    ["KPI", "Formula adopted", "Numerator rules", "Denominator rules", "Reporting cut"],
    ["Voluntary attrition", "Voluntary leavers in period / average headcount in period", "Employee-initiated exits only; exclude layoffs, terminations and retirements", "Average of opening and closing headcount, or mean of monthly headcounts", "Region x level x tenure band"],
    ["Internal promotion rate", "Promoted employees / average headcount in period", "Level change recorded in HRIS; lateral moves counted separately", "Same headcount basis as attrition", "Region x level x cohort"],
    ["Learning hours per employee", "Documented learning hours / average headcount in period", "Facilitated and supported informal hours; self-study reported separately", "Same headcount basis as attrition", "Region x work arrangement"],
], [30 * mm, 45 * mm, 36 * mm, 34 * mm, 25 * mm]))
s.append(P(
    "Analyst estimate example: a 500-person distributed cohort with 45 voluntary leavers in a year has voluntary attrition of 9.0%, using average headcount of 500. The same cohort recording 18 promotions has an internal promotion rate of 3.6%, and 12,000 documented learning hours yields 24 learning hours per employee. These numbers are arithmetic illustrations only; they are not drawn from any source and are not findings."))
s.append(P(
    "Benchmarks cannot be substituted for these internal calculations. WTW's 2024 survey figures of 7.8% to 10.7% financial-services voluntary attrition are cross-company aggregates (WTW, 2025), and Gallup's regional engagement rates describe all employees, not fintech staff (Gallup, 2026). Use them as context for whether an internal figure is plausible, not as a target."))
s.append(PageBreak())

# ------------------------------------------------------- 8. Blueprints
s.append(P("8. Five recommended upskilling programme blueprints", H1))
s.append(P(
    "Each blueprint specifies audience, duration, delivery, assessment, KPI link and evidence basis. Durations and cohort sizes are analyst estimates for design purposes. No outcome figure in this section is presented as measured."))

s.append(P("Blueprint 1 - Fintech Foundations Academy", H2))
s.append(table([
    ["Field", "Design"],
    ["Audience", "Early-career engineers, analysts and compliance assistants in their first 12 months; all five markets"],
    ["Duration", "Analyst estimate: 6 weeks, 3 facilitated hours plus 2 self-study hours per week"],
    ["Content", "Payments rails, ledger basics, KYC/AML concepts, data privacy, product economics and remote-working norms"],
    ["Delivery", "Cohort-based, timezone-rotating live sessions; recordings and low-bandwidth downloads for SSA and South Asia"],
    ["Assessment", "Applied case review and a compliance scenario check; no high-stakes proctored exam"],
    ["KPI link", "Learning hours per employee (C5); voluntary attrition in first-year cohort (C1-C4 combined)"],
    ["Evidence basis", "LinkedIn Learning 2024 report on onboarding and learning as retention strategy; World Bank 2025 AI-skill demand; SFA 2025 skills-gap findings"],
], [30 * mm, 130 * mm]))

s.append(P("Blueprint 2 - Regulatory Engineering Track", H2))
s.append(table([
    ["Field", "Design"],
    ["Audience", "Software engineers moving into compliance tooling and risk engineering"],
    ["Duration", "Analyst estimate: 10 weeks, 4 hours per week"],
    ["Content", "Control mapping, audit trails, sanctions screening logic, model-risk documentation and incident reporting"],
    ["Delivery", "Paired work with a compliance mentor; fortnightly review of a real control change"],
    ["Assessment", "Portfolio artefact reviewed by engineering and compliance leads"],
    ["KPI link", "Internal promotion rate (C2); learning hours (C5); manager and mentoring quality (C3)"],
    ["Evidence basis", "WTW 2025 finding that compliance roles lead compensation growth; SFA 2025 report on regulatory know-how gaps; World Bank 2025 AI vacancy growth"],
], [30 * mm, 130 * mm]))

s.append(P("Blueprint 3 - AI and Data Fluency for Product and Risk", H2))
s.append(table([
    ["Field", "Design"],
    ["Audience", "Product managers, risk analysts and operations leads without a data-engineering background"],
    ["Duration", "Analyst estimate: 8 weeks, 3 hours per week"],
    ["Content", "Data lineage, model evaluation basics, prompt and tool governance, explainability and customer-harm scenarios"],
    ["Delivery", "Short modules plus a capstone using anonymised internal data; async discussion board"],
    ["Assessment", "Capstone presentation with a documented limitation section"],
    ["KPI link", "Learning hours (C5); internal promotion or role change (C2)"],
    ["Evidence basis", "World Bank 2025 report: AI-related vacancies up 16% in upper-middle-income and 11% in lower-middle-income economies, 2021-2024; PCN/FIBE 2026 AI-strategy concern"],
], [30 * mm, 130 * mm]))

s.append(P("Blueprint 4 - Remote Manager and Mentorship Corps", H2))
s.append(table([
    ["Field", "Design"],
    ["Audience", "New and established people managers, plus formally appointed mentors across sites"],
    ["Duration", "Analyst estimate: 12 weeks, 2 hours per week plus one coaching circle"],
    ["Content", "Career-plan conversations, feedback cadence, burnout signals, inclusive meeting design and cross-timezone rituals"],
    ["Delivery", "Blended: live practice, recorded micro-lessons and a manager peer circle"],
    ["Assessment", "Completion of three observed career conversations and a team development plan"],
    ["KPI link", "Voluntary attrition (C3/C4); internal promotion rate (C2); learning hours (C5)"],
    ["Evidence basis", "Gallup 2025 manager engagement decline; Gallup May 2025 panel on remote feedback parity; LinkedIn 2025 finding that only 15% received career-plan help"],
], [30 * mm, 130 * mm]))

s.append(P("Blueprint 5 - Internal Mobility Studio", H2))
s.append(table([
    ["Field", "Design"],
    ["Audience", "High-potential individual contributors with 12-36 months tenure, prioritising underrepresented groups"],
    ["Duration", "Analyst estimate: 6 months, one day per month protected time"],
    ["Content", "Skill-gap mapping, internal project marketplace, sponsorship, interview practice and compensation literacy"],
    ["Delivery", "Regional cohorts with a shared global showcase; project hosts drawn from at least three markets"],
    ["Assessment", "Evidence of a completed internal project and a documented next-role plan"],
    ["KPI link", "Internal promotion rate (C2, primary); learning hours (C5); belonging measure (C6)"],
    ["Evidence basis", "LinkedIn 2025 internal-mobility priority data; PCN/FIBE 2026 career-progression exit reason; ILO 2026 youth employment context"],
], [30 * mm, 130 * mm]))
s.append(PageBreak())

# --------------------------------------------------------- 9. Limitations
s.append(P("9. Limitations", H1))
s.append(P(
    "No new primary interviews, no survey respondents and no focus groups were recruited for this report. The brief's requested primary input of at least 25 participants, split approximately 60% employees and 40% managers, was not carried out. No consent process, interview guide, transcript set, recording or respondent-level dataset exists for this study. Every finding is a synthesis of published secondary datasets, and all quotations are either short factual excerpts from those sources or paraphrases with attribution."))
s.append(table([
    ["Limitation", "Consequence", "Mitigation applied"],
    ["No primary fintech-specific sample", "Findings cannot estimate prevalence within remote-first fintech firms", "Claims are attributed to the exact population each source studied"],
    ["Platform pay data are self-selected", "Levels.fyi, PayScale and Condia figures may overrepresent higher-paid or urban professionals", "Sample sizes and periods shown; no pooling across instruments"],
    ["Different source periods", "2024, 2025 and 2026 figures are not a single time series", "Source period stated for every quantitative claim"],
    ["Regional aggregates hide country variation", "A European or African regional median may not describe a specific hiring location", "Country examples shown where published; caution notes in tables"],
    ["Stated preferences are not behaviour", "Survey priorities do not prove what causes a resignation", "Exit-interview and engagement data presented separately from preference surveys"],
    ["Taxonomy is analytic, not externally validated", "MECE claim applies only to employer-controlled instruments", "Universe, assignment rule and boundary rules stated explicitly"],
    ["Blueprint effects are untested", "No programme in this report has been implemented or evaluated here", "All proposed durations and effects labelled analyst estimate"],
], [42 * mm, 55 * mm, 63 * mm]))
s.append(P(
    "A further boundary concerns language and coverage. The English-language source set may underrepresent local-language research from Sub-Saharan Africa and Latin America. Compensation data for the two regions with the thinnest coverage rely on small or opt-in samples. Readers should treat those figures as directional and re-run a local benchmark before setting pay bands."))
s.append(PageBreak())

# -------------------------------------------------------- 10. Conclusion
s.append(P("10. Conclusion and implementation sequence", H1))
s.append(P(
    "The evidence supports a simple ordering. Set a defensible pay position with a documented market rule (C1). Make the next role visible through levels, internal openings and promotion criteria (C2). Equip managers to hold career conversations and protect development time in distributed teams (C3 and C4). Fund capability building that maps to real openings (C5), and sustain belonging and health support as independent levers (C6 and C7). No single category substitutes for the others: the fintech evidence reviewed here shows pay attracting candidates while progression and learning determine whether they stay."))
s.append(P("Analyst estimate: a 12-month implementation sequence", H2))
s.append(table([
    ["Quarter", "Actions", "KPI checkpoint"],
    ["Q1", "Define taxonomy codes, baseline three KPIs by region and level, publish pay-band methodology", "Baseline attrition, promotion rate, learning hours"],
    ["Q2", "Launch manager career-conversation mandate and Blueprint 4; audit learning access by work location", "Conversation coverage; learning-hours equity"],
    ["Q3", "Run Blueprints 1-3 in regional cohorts; publish internal openings and promotion criteria", "Learning completion; internal applications"],
    ["Q4", "Run Blueprint 5; review third-party exit reasons and adjust pay bands", "Promotion rate; voluntary attrition; exit-reason mix"],
], [18 * mm, 92 * mm, 50 * mm]))
s.append(P(
    "The sequence is deliberately modest. It uses existing HR systems, relies on published benchmarks rather than new fieldwork, and can be stopped after any quarter if the KPI checkpoints do not move. This is consistent with the evidence: the strongest cross-source signal is not a novel intervention but consistent execution of career, manager and learning basics."))
s.append(PageBreak())

# ------------------------------------------------------- Appendix A
s.append(P("Appendix A. Evidence base and methodology of the cited studies", H1))
s.append(P(
    "This appendix describes the actual recruitment, instrument, sample, consent and anonymisation information published by each source. Where the public report does not state a procedure, that absence is recorded. This appendix is not a methodology section for primary fieldwork: none was conducted."))
for sid, ref, url, period, sample, recruit, consent, role in SOURCES:
    s.append(P(sid + " - " + ref.split(". ", 1)[0] + " (" + period + ")", H2))
    s.append(table([
        ["Field", "Published detail"],
        ["Reference", ref],
        ["Instrument and sample", sample],
        ["Recruitment", recruit],
        ["Consent / anonymisation", consent],
        ["Source period", period],
        ["Use in this report", role],
        ["URL", url],
    ], [35 * mm, 125 * mm], header=False))
s.append(PageBreak())

# ------------------------------------------------------- Appendix B/C
s.append(P("Appendix B. Source register", H1))
s.append(P("Source periods are repeated here so that every benchmark can be traced to a dated instrument.", SMALL))
s.append(table([
    ["ID", "Source and year", "Source period", "Instrument / n", "Region relevance"],
    ["S01", "LinkedIn Learning 2024", "2024 report; product research from 2023", "1,636 L&D/HR + 1,063 learners", "Global"],
    ["S02", "LinkedIn Learning 2025", "2025 report; 12-month index window", "937 L&D/HR + 679 learners + leader interviews", "Global; India and UK editions"],
    ["S03", "Gallup 2025 global report", "2024 World Poll", "~1,000 adults per country; probability samples", "Global"],
    ["S04", "Gallup 2026 regional data", "Jan-Dec 2025", "Employed-adult World Poll samples", "All five target regions"],
    ["S05", "Gallup 2025b hybrid panel", "7-16 May 2025", "17,660 US employed adults; web survey", "North America"],
    ["S06", "ILO WESO Trends 2025", "2024 estimates; 2025-26 projection", "Modelled official statistics", "Global / LAC"],
    ["S07", "ILO Employment and Social Trends 2026", "2025 estimates; 2026-27 projection", "Modelled official statistics", "SSA / South Asia / LAC"],
    ["S08", "World Bank Digital Progress and Trends 2025", "2021-24 vacancies; 2022-24 trade", "Job-posting and trade datasets", "Income groups; South Asia / SSA"],
    ["S09", "World Bank Global Findex 2025", "2024 survey", "~145,000 adults in 141 economies", "SSA / South Asia / LAC"],
    ["S10", "OECD Employment Outlook 2025", "2023 Survey of Adult Skills", "PIAAC cycle 2 adult samples", "Europe / North America"],
    ["S11", "Levels.fyi End of Year Pay 2025", "2025 submissions", "500,000+ profiles; 5,000+ companies", "US / Europe / India"],
    ["S12", "Levels.fyi Brazil 2026", "Page updated 29 Nov 2026", "2,300+ salaries; 1,858 trailing submissions", "Latin America"],
    ["S13", "Condia Nigeria pay 2026", "March 2026", "9 engineer interviews / survey", "Sub-Saharan Africa"],
    ["S14", "PayScale Brazil 2026", "9 Apr 2026", "89 salary profiles", "Latin America"],
    ["S15", "Work Institute Retention 2025", "2024 exit interviews", "Tens of thousands of third-party interviews", "Cross-region; US-weighted"],
    ["S16", "WTW fintech pay 2025", "2024 employer surveys", "Pay, benefits and transparency surveys", "All five target regions"],
    ["S17", "SFA / Page Executive 2025", "2025 fieldwork", "1,000+ professionals + 14 leaders", "Cross-cutting fintech case, Singapore"],
    ["S18", "PCN / FIBE 2026", "Three months to April 2026", "420+ fintech professionals; 8,000+ hires", "Cross-cutting; European hiring data"],
], [12 * mm, 41 * mm, 36 * mm, 43 * mm, 28 * mm]))
s.append(PageBreak())

s.append(P("Appendix C. Quantitative claim register", H1))
s.append(P(
    "This register lists the principal published figures used in the report together with their source periods. It is a traceability aid, not an additional dataset."))
s.append(table([
    ["Claim", "Value", "Source period", "Source"],
    ["Global employee engagement", "21%; manager engagement 27%", "2024", "Gallup (2025)"],
    ["Global intent to leave", "50% watching or seeking", "2024", "Gallup (2025)"],
    ["Engagement, five regions", "31 / 12 / 19 / 21 / 30%", "2025", "Gallup (2026)"],
    ["Remote feedback parity", "87% report equal development opportunities", "May 2025", "Gallup (2025b)"],
    ["Retention concern among employers", "90% in 2024; 88% in 2025", "2024 and 2025", "LinkedIn Learning (2024, 2025)"],
    ["Career-plan help from manager", "15%; down 5 percentage points", "2025", "LinkedIn Learning (2025)"],
    ["Fintech career-progression exits", "62.9%; 77% dissatisfied with L&D", "To April 2026", "PCN & FIBE Berlin (2026)"],
    ["Career development as exit reason", "18.9% of 2024 departures", "2024", "Work Institute (2025)"],
    ["Financial-services attrition range", "7.8% to 10.7%", "2024", "WTW (2025)"],
    ["Pay as retention driver", "43%; job security 39%", "2024", "WTW (2025)"],
    ["Engineering pay, US / Europe / India", "USD 192,500 / 73,618 / 33,768", "2025", "Levels.fyi (2025)"],
    ["Engineering pay, Brazil", "R$189,000 median total compensation", "29 Nov 2026", "Levels.fyi (2026)"],
    ["Nigeria pay bands", "NGN 0.7m-2m/month local; USD 2.5k-5k remote", "March 2026", "Condia (2026)"],
    ["AI vacancy growth", "16% UMIC; 11% LMIC; 2% HIC", "2021-2024", "World Bank (2025a)"],
    ["Account ownership", "79% global; 58% SSA; ~70% LAC; ~80% South Asia", "2024", "World Bank (2025b)"],
    ["Youth unemployment", "12.6% in 2024; 12.4% in 2025", "2024 and 2025", "ILO (2025, 2026)"],
    ["Hybrid-work retention risk", "60% would consider leaving over office mandate", "2025", "SFA / Page Executive (2025)"],
], [55 * mm, 50 * mm, 28 * mm, 27 * mm]))
s.append(PageBreak())

# ------------------------------------------------------- References
s.append(P("References", H1))
s.append(P("Bibliography in APA 7th edition. All URLs were publicly retrievable at the time of synthesis.", SMALL))
for sid, ref, url, period, sample, recruit, consent, role in SOURCES:
    s.append(P(ref, st("Ref", fontName="Helvetica", fontSize=8.3, leading=11.2,
                       leftIndent=10, firstLineIndent=-10, spaceAfter=5)))

# ------------------------------------------------------------------ build
with open(CSV_OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["id", "apa_reference", "url", "source_period", "instrument_sample",
                "recruitment", "consent_anonymisation", "use_in_report"])
    w.writerows(SOURCES)

doc.multiBuild(s)
print("Built:", OUT)
print("Bytes:", os.path.getsize(OUT))
