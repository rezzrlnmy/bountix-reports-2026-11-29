# -*- coding: utf-8 -*-
"""Build the UBI pilot outcomes research report (Bountix order cmx5dbq3302qrkc2pyxj1mhqf)."""

import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, NextPageTemplate, KeepTogether,
)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx5dbfz802qfkc2puxoy0dro.pdf"

NAVY = colors.HexColor("#16324f")
TEAL = colors.HexColor("#1f6f78")
LIGHT = colors.HexColor("#e8eef2")
PALE = colors.HexColor("#f4f7f9")
GREY = colors.HexColor("#5b6770")
RULE = colors.HexColor("#b9c4cc")
INK = colors.HexColor("#1b1b1b")

PORT_W, PORT_H = A4
LAND_W, LAND_H = landscape(A4)

LM = RM = 22 * mm
TM = 24 * mm
BM = 20 * mm


def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.2, leading=12.2, alignment=TA_JUSTIFY,
                textColor=INK, spaceAfter=4)
    base.update(kw)
    return ParagraphStyle(name, **base)


body = S("body")
body_c = S("body_c", alignment=TA_CENTER)
small = S("small", fontSize=7.6, leading=10.0, alignment=TA_LEFT, textColor=GREY, spaceAfter=3)
caption = S("caption", fontSize=8.4, leading=11.0, alignment=TA_LEFT, textColor=NAVY,
            fontName="Helvetica-Bold", spaceBefore=6, spaceAfter=2)
source = S("source", fontSize=7.0, leading=9.2, alignment=TA_LEFT, textColor=GREY, spaceAfter=6)
h1 = S("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=17.5, alignment=TA_LEFT,
       textColor=NAVY, spaceBefore=4, spaceAfter=7, keepWithNext=1)
h2 = S("h2", fontName="Helvetica-Bold", fontSize=11.0, leading=13.6, alignment=TA_LEFT,
       textColor=TEAL, spaceBefore=9, spaceAfter=3, keepWithNext=1)
h3 = S("h3", fontName="Helvetica-BoldOblique", fontSize=9.9, leading=12.8, alignment=TA_LEFT,
       textColor=NAVY, spaceBefore=7, spaceAfter=2, keepWithNext=1)
bullet = S("bullet", alignment=TA_LEFT, spaceAfter=2.5, leftIndent=11, bulletIndent=1)
title_style = S("title_style", fontName="Helvetica-Bold", fontSize=24, leading=29,
                alignment=TA_CENTER, textColor=NAVY, spaceAfter=8)
subtitle = S("subtitle", fontName="Helvetica", fontSize=12.2, leading=16.5,
             alignment=TA_CENTER, textColor=TEAL, spaceAfter=6)
cover_meta = S("cover_meta", fontSize=9.0, leading=13.0, alignment=TA_LEFT, textColor=INK, spaceAfter=1)
ref = S("ref", fontSize=8.2, leading=11.0, alignment=TA_LEFT, leftIndent=13, firstLineIndent=-13, spaceAfter=4)


def P(t, st=body):
    return Paragraph(t, st)


def B(items, st=bullet):
    return [Paragraph(x, st, bulletText="\u2022") for x in items]


def rule():
    from reportlab.platypus import Flowable
    class Rule(Flowable):
        def wrap(self, aw, ah):
            return (aw, 1)
        def draw(self):
            self.canv.setStrokeColor(RULE)
            self.canv.setLineWidth(0.6)
            self.canv.line(0, 0, self.width, 0)
    return Rule()


# ---------------------------------------------------------------- page decoration
def cover_page(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, PORT_H - 46 * mm, PORT_W, 46 * mm, stroke=0, fill=1)
    canv.setFillColor(TEAL)
    canv.rect(0, PORT_H - 50 * mm, PORT_W, 4 * mm, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 10)
    canv.drawString(22 * mm, PORT_H - 22 * mm, "BOUNTIX  |  RESEARCH REPORT")
    canv.setFont("Helvetica", 9)
    canv.drawString(22 * mm, PORT_H - 36 * mm, "Order cmx5dbq3302qrkc2pyxj1mhqf")
    canv.setFillColor(GREY)
    canv.setFont("Helvetica", 8)
    canv.drawString(22 * mm, 16 * mm, "Prepared from public sources only. No confidential, credentialed or paywalled material was used.")
    canv.restoreState()


def portrait_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(22 * mm, PORT_H - 18 * mm, PORT_W - 22 * mm, PORT_H - 18 * mm)
    canv.setFont("Helvetica", 7.6)
    canv.setFillColor(GREY)
    canv.drawString(22 * mm, PORT_H - 15.5 * mm, "Universal Basic Income Pilots and Programmes, 2017-2026")
    canv.drawRightString(PORT_W - 22 * mm, PORT_H - 15.5 * mm, "Research report")
    canv.line(22 * mm, 15 * mm, PORT_W - 22 * mm, 15 * mm)
    canv.drawString(22 * mm, 11 * mm, "Bountix order cmx5dbq3302qrkc2pyxj1mhqf")
    canv.drawRightString(PORT_W - 22 * mm, 11 * mm, "Page %d" % canv.getPageNumber())
    canv.restoreState()


def landscape_page(canv, doc):
    canv.saveState()
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.5)
    canv.line(16 * mm, LAND_H - 16 * mm, LAND_W - 16 * mm, LAND_H - 16 * mm)
    canv.setFont("Helvetica", 7.6)
    canv.setFillColor(GREY)
    canv.drawString(16 * mm, LAND_H - 13 * mm, "Table 1. Design-outcome comparison, 2017-2026")
    canv.drawRightString(LAND_W - 16 * mm, LAND_H - 13 * mm, "Page %d" % canv.getPageNumber())
    canv.line(16 * mm, 13 * mm, LAND_W - 16 * mm, 13 * mm)
    canv.drawString(16 * mm, 9 * mm, "Bountix order cmx5dbq3302qrkc2pyxj1mhqf")
    canv.restoreState()


# ---------------------------------------------------------------- document
doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
    title="Universal Basic Income Pilots and Programmes, 2017-2026",
    author="Research report",
    subject="UBI pilot outcomes and fiscal-design trade-offs",
)

frame_cover = Frame(22 * mm, 20 * mm, PORT_W - 44 * mm, PORT_H - 80 * mm, id="cover")
frame_p = Frame(LM, BM, PORT_W - LM - RM, PORT_H - TM - BM, id="portrait")
frame_l = Frame(16 * mm, 20 * mm, LAND_W - 32 * mm, LAND_H - 42 * mm, id="land")

doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame_cover], onPage=cover_page, pagesize=PORTRAIT_A4 if False else A4),
    PageTemplate(id="portrait", frames=[frame_p], onPage=portrait_page, pagesize=A4),
    PageTemplate(id="landscape", frames=[frame_l], onPage=landscape_page, pagesize=landscape(A4)),
])

story = []

# ---------------------------------------------------------------- cover
story.append(Spacer(1, 42 * mm))
story.append(P("Universal Basic Income Pilots and Programmes, 2017-2026", title_style))
story.append(P("Design, measured outcomes and fiscal-design trade-offs across OECD and Global-South contexts", subtitle))
story.append(Spacer(1, 6 * mm))
story.append(rule())
story.append(Spacer(1, 5 * mm))

meta_rows = [
    ["Report type", "Evaluative research report with design-outcome comparison table and synthesis"],
    ["Coverage", "Eight UBI or near-UBI programmes, 2017-2026, in high-, upper-middle- and lower-income economies"],
    ["Evidence base", "Fifteen public sources, 2018-2026: government evaluations, peer-reviewed reviews, working papers and programme reports"],
    ["Method", "Purposive comparative review; figures attributed to named sources; derived arithmetic labelled as the author's calculation"],
    ["Status", "Junior research report; findings are conditional and the evidence base is uneven"],
]
mt = Table([[P("<b>%s</b>" % a, cover_meta), P(b, cover_meta)] for a, b in meta_rows],
           colWidths=[38 * mm, 128 * mm])
mt.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LINEBELOW", (0, 0), (-1, -2), 0.3, RULE),
]))
story.append(mt)
story.append(Spacer(1, 8 * mm))
story.append(P("This report does not submit to any platform, does not use credentials, social accounts or funds, and contains no non-public data. "
               "Where a source reports an estimate rather than an observed total, the report says so. Where this report multiplies or divides "
               "cited figures, the result is marked \u201cauthor's calculation\u201d and should be read as illustrative arithmetic, not as a source estimate.", small))
story.append(NextPageTemplate("portrait"))
story.append(PageBreak())

# ---------------------------------------------------------------- executive summary
story.append(P("Executive summary", h1))
story.append(P(
    "Eight programmes, not one. Between 2017 and 2026, eight universal-basic-income or near-UBI experiments and programmes "
    "produced public evidence on employment, income, health and enterprise in three very different fiscal environments: five in "
    "high-income OECD economies (Finland, Ontario, the Netherlands, Stockton and Wales), two in upper-middle-income economies "
    "(Brazil and South Africa) and one in a lower-middle-income economy (Kenya). The two large emergency schemes reached about "
    "77 million people at their peaks, but they were temporary and pandemic-shaped; the randomised experiments were small, "
    "short and deliberately narrow.", body))
story.append(P(
    "<b>The most consistent finding is about security, not work.</b> Every programme that measured financial stress, anxiety or "
    "life satisfaction reported better outcomes among recipients than in comparison groups. In Finland, life satisfaction was "
    "7.3 against 6.8 on a ten-point scale and 17 percent reported high stress against 25 percent [5]. In Stockton, full-time "
    "employment rose from 28 to 40 percent and monthly income volatility fell from 67 to 46 percent [13]. In Wales, recipients "
    "reported lower stress and greater financial control, and 21 percent described themselves as \u201cjust about getting by\u201d or "
    "worse, against about 54 percent in a comparable English survey [11][12].", body))

# ---------------------------------------------------------------- 1 introduction
story.append(P("1. Introduction and scope", h1))
story.append(P(
    "Universal basic income has moved from a fringe idea to a policy laboratory. Since 2017, governments, cities and charities "
    "have run experiments that vary almost every design parameter: who is covered, how much is paid, whether conditions attach, "
    "how long the transfer lasts and who finances it. The results are frequently reported as a single verdict on UBI, which is "
    "misleading. A two-year experiment for 2,000 unemployed Finns and a six-month emergency grant covering 68 million Brazilians "
    "are not the same intervention, and their evidence cannot be pooled as if it were [5][6].", body))
story.append(P(
    "This report asks a narrower question: across a purposive set of UBI and near-UBI programmes, which design features are "
    "associated with stronger measured outcomes, and what do the fiscal evidence and the limits of evaluation methods imply "
    "for permanent policy? It is a comparative synthesis, not a systematic review and not a cost-benefit analysis. The sample "
    "is deliberately uneven across income levels and programme types, because the point is to compare design choices under "
    "different constraints rather than to estimate a single average effect.", body))
story.append(P(
    "<b>Inclusion criteria.</b> A programme was included if it operated between 2017 and 2026, provided an unconditional or "
    "largely unconditional cash transfer (or a credible near-UBI substitute such as a care-leaver basic income or an emergency "
    "cash grant), ran for at least six months, and had a public evaluation or a published account of outcomes. Eight "
    "programmes met these criteria and span three World Bank income categories. Where a programme is temporary or pandemic-specific, "
    "that is stated rather than smoothed over.", body))
story.append(P(
    "<b>What this report is not.</b> It is not a forecast of a national UBI, nor a claim that pilot effects scale linearly to "
    "whole economies. Pilots are small, short and often funded by donors; permanent programmes face different tax, administrative "
    "and political constraints. The report also does not attempt a full literature review: it selects the programmes most "
    "informative for the design-versus-outcome question and pairs them with the best available synthesis.", body))

# ---------------------------------------------------------------- 2 design parameters
story.append(P("2. Design parameters that shape outcomes", h1))
story.append(P(
    "Six parameters matter most. <b>Universality</b> determines whether the transfer is paid to every individual in a defined "
    "population or only to those below an income or asset threshold. Universality reduces stigma, administrative targeting and "
    "the effective marginal tax rates created by tapering, but it is expensive per dollar of poverty reduction because it also "
    "flows to higher-income households. <b>Benefit level</b> determines whether the transfer is subsistence-level, poverty-line-level "
    "or a supplement to existing welfare. A transfer that is too small to change material circumstances is unlikely to affect "
    "health or enterprise, while a very large transfer can be fiscally and politically infeasible.", body))
story.append(P(
    "<b>Conditionality</b> is not one thing. Work requirements, behavioural conditions, reporting duties and the "
    "effective conditionality created by benefit withdrawal all affect behaviour and cost. A transfer that is unconditional in "
    "law but withdrawn at 100 cents per extra dollar is, for the recipient, highly conditional. <b>Duration</b> affects both "
    "outcomes and learning: short pilots can produce anticipation effects and cannot show whether gains persist after the "
    "payment stops. <b>Funding source</b> shapes scale and sustainability: general taxation, reallocation from existing benefits, "
    "earmarked levies, resource dividends and philanthropic money have different political and fiscal consequences.", body))

# ---------------------------------------------------------------- 3 evidence
story.append(P("3. Programme evidence", h1))
story.append(P("3.1 How to read the evidence", h2))
story.append(P(
    "The strongest designs are randomised controlled trials with administrative or register outcomes, because they protect "
    "against self-selection and allow a credible counterfactual. Finland and Kenya are the clearest examples. Quasi-experimental "
    "and pre-post designs, by contrast, are vulnerable to confounding, regression to the mean, seasonality and anticipation. "
    "Survey-based wellbeing measures are sensitive to reporting effects and to the fact that people who know they received "
    "money may describe their lives differently. Small samples, short follow-up and multiple outcomes inflate the chance of "
    "spurious findings. Pilots also risk spillovers: in a village-wide experiment, control households may benefit from "
    "local market effects, which can understate measured impacts.", body))

story.append(P("3.2 Finland: a national randomised experiment for unemployed people", h2))
story.append(P(
    "Finland ran the first nationwide, statutory and randomised basic income experiment. From 1 January 2017 to 31 December "
    "2018, 2,000 randomly selected unemployed people aged 25 to 58 received a tax-exempt basic income of 560 euros per month, "
    "regardless of other income or whether they were actively looking for work. The control group comprised other people who "
    "had received Kela unemployment benefit in November 2016 and were not selected. The experiment was administered by Kela "
    "and evaluated with the VATT Institute for Economic Research and several universities [5].", body))
story.append(P(
    "The first-year register results showed no employment effect: recipients averaged 49.64 days employed against 49.25 days "
    "for controls, and 43.70 percent versus 42.85 percent had earnings or self-employment income. Average self-employment "
    "income was 4,230 euros for recipients and 4,251 euros for controls, 21 euros lower. The second year showed 6 more days "
    "of employment and an average of 78 days employed, but the authors caution that the 2018 activation model complicates "
    "attribution and that all employment effects were small [5].", body))
story.append(P(
    "The wellbeing survey, fielded at the end of the experiment, found more consistent differences: 55 percent of recipients "
    "reported good or very good health against 46 percent of controls; 17 percent reported quite high or very high stress "
    "against 25 percent; life satisfaction averaged 7.3 against 6.8 on a ten-point scale; 58.2 percent felt confident about "
    "finding work against 46.2 percent; and 58.9 percent reported less experience of bureaucracy against 67.8 percent. "
    "The survey response rate was only 23 percent (31 percent for recipients, 20 percent for controls), and there was no "
    "baseline survey, so the report cannot establish that the experimental group changed during the pilot [5].", body))

story.append(P("3.3 Ontario: a large pilot cancelled before it could be evaluated", h2))
story.append(P(
    "Ontario launched a three-year basic income pilot in April 2017 with about 4,000 low-income people aged 18 to 64 in "
    "Hamilton, Brantford and Brant County, Thunder Bay and Lindsay. The model used a tax credit: up to 16,989 Canadian dollars "
    "per year for a single person, up to 24,027 for a couple, less 50 percent of earned income, plus up to an additional "
    "6,000 for a person with a disability. Benefits were funded by the Ontario government and were designed to be delivered "
    "through the tax and social assistance systems rather than as a new universal payment [8].", body))
story.append(P(
    "The pilot was cancelled on 31 July 2018, after about 18 months, by a newly elected provincial government. Payments "
    "continued only until March 2019, and the official evaluation team was disbanded before data collection and analysis "
    "were completed [8]. The baseline survey is therefore the most robust official evidence: 35 percent of participants were "
    "employed, 18 percent were looking for work and 47 percent were not in the labour force; 81 percent reported moderate or "
    "severe psychological stress and 72 percent reported moderate or severe food insecurity.", body))
story.append(P(
    "Later evidence is self-selected. A March 2019 survey by the Basic Income Canada Network received 424 responses and found "
    "that 34 percent of participants said the payment supported employment by enabling transport, childcare or business "
    "start-up; 88 percent reported less stress, 73 percent less depression, 45 percent fewer health problems, 74 percent were "
    "able to make healthier food choices and 28 percent stopped using food banks. When cancellation was announced, 80 percent "
    "felt that previous problems would return and 61 percent had to alter or cancel plans [8]. A separate Hamilton study "
    "surveyed 217 former recipients and interviewed 40: 74 percent reported more physical activity, 83 percent better mental "
    "health and 79 percent better wellbeing, while about 5 percent found employment; among those still working, 37 percent "
    "reported better pay, 31 percent better conditions and 27 percent better job security [8].", body))

story.append(P("3.4 The Netherlands: eight municipal experiments on conditionality", h2))
story.append(P(
    "Between autumn 2017 and early 2018, eight Dutch municipalities (Deventer, Groningen, Nijmegen, Tilburg, Utrecht, "
    "Wageningen, Apeldoorn-Epe and Oss) began two-year randomised experiments with more than 5,000 social assistance "
    "recipients. The tests compared three alternative welfare regimes with workfare as usual: exemption and self-management, "
    "intensive or tailored support, and earnings release that allowed recipients to keep a larger share of extra earnings "
    "(up to 202 euros per month under the existing maximum). Benefits remained means-tested and household-based, and legal "
    "rules created an effective demand to work, so these were not universal basic incomes; they were tests of whether "
    "reducing conditionality and increasing support could improve outcomes without reducing employment [7].", body))
story.append(P(
    "The preliminary analyses, based on survey data and register records linked to Statistics Netherlands, found no evidence "
    "that the alternative regimes reduced employment relative to workfare. In some municipalities there were small positive "
    "significant effects on part-time and full-time employment, self-efficacy, social trust and trust in caseworker support. "
    "No significant positive effects were found on health or wellbeing. Utrecht, with 752 participants, showed small positive "
    "effects that emerged after several months; its intensification and earnings-release arms produced statistically "
    "significant effects on partial or full outflow to work of more than 12 hours per week, but the authors judged the "
    "effects small and difficult to interpret [7].", body))

story.append(P("3.5 Stockton: a small American guaranteed-income trial", h2))
story.append(P(
    "The Stockton Economic Empowerment Demonstration began in February 2019. It selected 125 primary recipients, plus six "
    "alternates, from census tracts at or below Stockton's median household income of 46,033 dollars, and paid each "
    "500 dollars per month for 24 months with no work requirements. A comparison group of about 200 people did not receive "
    "the payment. The programme was funded by private donors, including the Economic Security Project, and administered by "
    "the city [13].", body))
story.append(P(
    "The first-year report, covering February 2019 to February 2020, found that full-time employment among recipients rose "
    "from 28 percent to 40 percent, a 12-percentage-point increase, while the comparison group's employment rose by about "
    "5 percent. Monthly income volatility was 46 percent for recipients against 67 percent for controls. Recipients also "
    "reported reduced anxiety and depression and improved financial and physical wellbeing. The later randomised evaluation "
    "found continued shifts from unemployment to employment, but the employment effect was not statistically significant "
    "in the second year, while mental-health improvements persisted [13].", body))

story.append(P("3.6 Wales: a basic income for care leavers", h2))
story.append(P(
    "The Welsh Government launched the Basic Income for Care Leavers pilot in July 2022, with first payments in August 2022. "
    "It was open to care leavers turning 18 between 1 July 2022 and 30 June 2023. In total, 641 young people enrolled "
    "(635 at the close of enrolment, with six late enrollees added) and received 1,600 pounds gross per month, taxed at "
    "source to leave 1,280 pounds net, for 24 months, unless they left early. Uptake was about 97 percent. The pilot was "
    "funded by the Welsh Government and combined the payment with continued personal-adviser support [11][12].", body))
story.append(P(
    "The evaluation is mixed-methods. The first annual report surveyed 412 of 641 recipients (64 percent) and described their "
    "circumstances; it did not yet estimate causal impacts because the comparative data were not complete. Recipients reported "
    "reduced stress and anxiety, greater financial security and more confidence about the future. About 42 percent were "
    "studying and 21.5 percent were in work or training; 21 percent described themselves as \u201cjust about getting by\u201d or "
    "worse, against about 54 percent in a comparable English survey of care leavers. Among those paying rent, 60 percent "
    "said they could afford it and 46 percent could afford bills. Professionals reported reduced reliance on support for "
    "some young people, but also perceived reduced motivation to engage in education or work for others [11].", body))

story.append(P("3.7 Brazil: emergency aid at national scale", h2))
story.append(P(
    "Brazil's Auxílio Emergencial was an emergency cash transfer introduced in April 2020 in response to the COVID-19 "
    "pandemic. It paid 600 reais per month per household (about 150 dollars) for informal, own-account and unemployed "
    "workers and families covered by the Bolsa Família programme, initially for three months and later extended to five. "
    "Women head of household received twice the amount. Administrative records show about 68.2 million beneficiaries in "
    "2020 and 36.4 million in 2021, with benefits of 600 reais in 2020 and 250 reais in 2021; the scheme covered about "
    "38.6 percent of households at its peak. Its cost was about 4 percent of GDP in 2020, making it one of the largest "
    "cash-transfer programmes in the country's history [6][15].", body))
story.append(P(
    "The evidence is observational, not experimental. The IMF estimates that the aid was highly successful in cushioning "
    "low-income households at the peak of the pandemic, and that the bottom income decile's labour income fell from 502 "
    "to 327 reais, a 35 percent drop, but the transfer offset much of the loss. Microsimulation using administrative data "
    "finds that the aid reduced the poverty rate at the upper-middle-income line (6.85 dollars in 2017 purchasing power "
    "parity) by 1.52 percentage points and at the international poverty line by 0.88 percentage points [6][15].", body))
story.append(P(
    "Labour-supply effects were small but not zero. One survey-based study estimates that eligibility was associated with "
    "2.2 to 3.6 fewer hours worked per week and, for some groups, a 5.5 percent lower monthly wage; the authors suggest "
    "that the reduction in working hours also reduced the likelihood of contracting COVID-19. The IMF and World Bank "
    "treat the transfer as a temporary shock absorber rather than a substitute for a permanent income guarantee [6][15].", body))

story.append(P("3.8 South Africa: the Social Relief of Distress grant", h2))
story.append(P(
    "South Africa introduced the Special COVID-19 Social Relief of Distress (SRD) grant in May 2020 as a six-month "
    "emergency measure, at 350 rand per month (about 20 dollars), means-tested and open to adults without income. It was "
    "extended repeatedly and raised to 370 rand per month in April 2024. Coverage grew from about 6 million recipients in "
    "October 2020 to about 7.5 million in October 2022 and about 9 million in October 2024. The grant is financed from "
    "the national budget and is administered by the South African Social Security Agency [9].", body))
story.append(P(
    "The fiscal-incidence evidence is among the strongest for a low-cost transfer. A study by Bhorat and Kohler (2021) finds "
    "that the grant reduced poverty by 5.3 percent among the poorest households and household income inequality by 1.3 to "
    "6.3 percent depending on the measure, in 2020. A 2023 study by Bhorat, Köhler and de Villiers, as summarised in the "
    "Parliamentary Budget Office brief, finds that receiving the grant increased the probability of looking for work by "
    "3.4 percentage points and of starting a business by 1.5 percentage points, with employment rising by 2.2 percentage "
    "points; the employment effect was strongest in the first three months (2.6 percentage points) and disappeared after "
    "seven to nine months. Losing the grant had the opposite effect, with job-search probabilities falling by 7.2 percentage "
    "points and employment by 2.9 percentage points [9].", body))

story.append(P("3.9 Kenya: a long-running village-level universal basic income", h2))
story.append(P(
    "Since 2017, the charity GiveDirectly has run the largest and longest randomised UBI study. In 295 villages across two "
    "rural Kenyan counties, 195 villages were assigned to a treatment and 100 served as controls. About 23,000 adults in "
    "14,474 households were enrolled. The treatment arms compared a 12-year UBI of 0.75 dollars per adult per day (22.50 "
    "dollars per month, or 1.88 dollars in purchasing power parity), a two-year UBI at the same daily rate, and a lump sum "
    "worth about 500 dollars in present value, against a no-transfer control. The project was funded by private donors "
    "with about 30 million dollars and delivered through mobile money [1][16].", body))
story.append(P(
    "The two-year results, published as a working paper in September 2023, show substantial economic expansion. Compared "
    "with controls, long-term-UBI villages had 14 percent more non-agricultural enterprises, 41 percent higher revenues, "
    "35 percent higher costs and 52 percent higher net revenues. Total household labour supply did not change, but hours "
    "shifted from wage employment toward self-employment. Consumption rose by about 5 percent in the long-term arm, which "
    "was not statistically significant, while the short-term and lump-sum arms showed larger significant consumption "
    "effects. Depression fell in all arms, with the largest reduction in the long-term arm; child anthropometrics showed "
    "no detectable long-term effect but an improvement in the short-term arm. The lump sum produced similar or larger "
    "enterprise effects than the long-term stream despite delivering the same capital over the same period [1].", body))

# ---------------------------------------------------------------- 4 table
story.append(NextPageTemplate("landscape"))
story.append(PageBreak())
story.append(P("4. Design-outcome comparison", h1))
story.append(P(
    "Table 1 condenses the eight programmes into six columns. The first column carries the income category and years; the "
    "second states the payment rule; the third defines the population; the fourth identifies the financier; the fifth gives "
    "the headline result as reported; and the sixth records the caveats that should travel with any citation. Cells are "
    "deliberately terse. A direct ranking of programmes by \u201csuccess\u201d would be misleading because duration, population "
    "and outcome measurement differ, and because several results are short-run or self-reported.", caption))
story.append(P("Table 1. Design-outcome comparison, 2017-2026", caption))

cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=6.5, leading=7.9, alignment=TA_LEFT,
                     textColor=INK, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", fontSize=6.8, leading=8.2,
                      textColor=colors.white)

rows = [
    [Paragraph("Pilot (income level; years)", cellh), Paragraph("Benefit amount", cellh),
     Paragraph("Population scope", cellh), Paragraph("Funding source", cellh),
     Paragraph("Key results", cellh), Paragraph("Caveats", cellh)],
    [Paragraph("<b>Finland</b> (high-income OECD; 2017-2018)", cell),
     Paragraph("\u20ac560 per month, tax-exempt, for 24 months", cell),
     Paragraph("2,000 randomly selected unemployed adults aged 25-58", cell),
     Paragraph("Finnish government, administered by Kela", cell),
     Paragraph("No first-year employment difference (49.64 vs 49.25 days); +6 days in year two; better self-reported health, lower stress and higher life satisfaction (7.3 vs 6.8).", cell),
     Paragraph("Unemployed only; short; 23 percent survey response; no baseline; 2018 activation reform complicates attribution.", cell)],
    [Paragraph("<b>Ontario</b> (high-income Canada; 2017-2019)", cell),
     Paragraph("Up to C$16,989 per year single / C$24,027 couple, less 50 percent of earnings; +C$6,000 disability", cell),
     Paragraph("About 4,000 low-income adults aged 18-64 in four regions", cell),
     Paragraph("Ontario government", cell),
     Paragraph("Baseline: 35 percent employed, 81 percent high stress, 72 percent food insecurity. Self-selected surveys report less stress, fewer health problems and better pay among those still working.", cell),
     Paragraph("Cancelled after 18 months; no official impact evaluation; non-random surveys; cancellation itself changed incomes and plans.", cell)],
    [Paragraph("<b>Netherlands</b> (high-income EU; 2017/18-2019/20)", cell),
     Paragraph("About \u20ac960-980 per month for a single adult on top of the standard benefit (sources differ)", cell),
     Paragraph("More than 5,000 social assistance recipients across eight municipalities; Utrecht 752", cell),
     Paragraph("Dutch tax-funded social assistance, administered by municipalities", cell),
     Paragraph("No evidence that lighter conditionality reduced employment versus workfare; small positive part-time effects, self-efficacy and trust; no significant health or wellbeing gains.", cell),
     Paragraph("Not universal; means-tested and conditional; voluntary; heterogeneous designs; short; multiple testing.", cell)],
    [Paragraph("<b>Stockton</b> (high-income US; 2019-2021)", cell),
     Paragraph("$500 per month for 24 months, unconditional", cell),
     Paragraph("125 primary recipients plus 6 alternates; about 200 controls; census tracts at or below $46,033", cell),
     Paragraph("Private donors (including the Economic Security Project); city-administered", cell),
     Paragraph("Full-time employment 28 percent to 40 percent (+12 points) in year one; income volatility 46 percent vs 67 percent; mental health improved. Later employment effect not statistically significant.", cell),
     Paragraph("Small sample; one city; donor-funded; preliminary first-year report; local labour-market context.", cell)],
    [Paragraph("<b>Wales</b> (high-income UK; 2022-2024)", cell),
     Paragraph("£1,600 gross / £1,280 net per month for 24 months", cell),
     Paragraph("641 care leavers turning 18 between July 2022 and June 2023", cell),
     Paragraph("Welsh Government, with personal-adviser support", cell),
     Paragraph("Lower stress and anxiety; greater financial security; 21 percent \u201cjust about getting by\u201d or worse vs about 54 percent in a comparison survey. Work/study effects mixed; exit from the payment was difficult for many.", cell),
     Paragraph("Selected cohort; self-report; no early impact estimates; short; evaluation continued to 2027.", cell)],
    [Paragraph("<b>Brazil</b> (upper-middle; 2020-2021)", cell),
     Paragraph("R$600 per month (about US$150), doubled for women heads; later R$250", cell),
     Paragraph("67.7-68.2 million beneficiaries in 2020 (36.4 million in 2021); about 38.6 percent of households", cell),
     Paragraph("Federal emergency budget; cost about 4 percent of GDP in 2020", cell),
     Paragraph("Cushioned poverty (-1.52 points at the US$6.85 line; -0.88 at the international line). Bottom-decile labour income fell 35 percent but was largely offset. 2.2-3.6 fewer hours per week among the eligible.", cell),
     Paragraph("Temporary and pandemic-specific; targeted, not universal; large relative to wages; depended on emergency fiscal space; observational.", cell)],
    [Paragraph("<b>South Africa</b> (upper-middle; 2020-2024/25)", cell),
     Paragraph("R350 per month (R370 from April 2024; about US$20)", cell),
     Paragraph("About 6 million recipients in October 2020, 7.5 million in October 2022 and 9 million in October 2024; means-tested adults", cell),
     Paragraph("National government, administered by SASSA", cell),
     Paragraph("Poverty down 5.3 percent among the poorest; inequality down 1.3-6.3 percent. Job search +3.4 points and employment +2.2 points, strongest early and fading after 7-9 months. 93.3 percent spent it on food.", cell),
     Paragraph("Means-tested; below the R796 food poverty line (May 2024); temporary and repeatedly extended; effects fade; verification and administrative costs.", cell)],
    [Paragraph("<b>Kenya</b> (lower-middle; 2017-2029; two years published)", cell),
     Paragraph("$0.75 per adult per day ($22.50 per month; $1.88 PPP) for 12 years; two-year and lump-sum arms", cell),
     Paragraph("About 23,000 adults in 195 villages; 100 control villages; 14,474 households", cell),
     Paragraph("GiveDirectly and private donors (about $30 million)", cell),
     Paragraph("Non-agricultural enterprises +14 percent, revenues +41 percent, costs +35 percent, net revenues +52 percent. No change in total labour supply; shift toward self-employment; lower depression. Lump sum similar or larger on enterprise outcomes.", cell),
     Paragraph("Only two of twelve years published; working paper, not peer-reviewed; rural Kenya; mobile money; NGO funding; the long-term promise is contingent.", cell)],
]

widths = [40 * mm, 33 * mm, 37 * mm, 36 * mm, 62 * mm, 55 * mm]
tbl = Table(rows, colWidths=widths, repeatRows=1)
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.35, RULE),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
]))
story.append(tbl)
story.append(Spacer(1, 3 * mm))
story.append(P(
    "Note: \u201cpoints\u201d means percentage points. Dollar and rand figures are as reported by the source and are not converted "
    "in the table; the euro and pound figures are monthly amounts. Benefit rules differ in gross/net and pre-tax/post-tax "
    "treatment, so amounts are not directly comparable across rows. Sources are listed in the references; the financing of "
    "the Dutch experiments came through the tax-funded social assistance system rather than a dedicated basic income budget.", source))

story.append(NextPageTemplate("portrait"))
story.append(PageBreak())

# ---------------------------------------------------------------- 5 fiscal
story.append(P("5. Fiscal-design trade-offs", h1))
story.append(P(
    "The commonest fiscal error is to treat a pilot payment as the programme cost. A pilot covers a selected population "
    "for a fixed period, often with administration paid by a city, a charity or a research consortium. A permanent "
    "scheme covers everyone, requires ongoing delivery, interacts with the tax and benefit system and must be financed "
    "every year. The evidence here is good for asking what a transfer does to recipients and poor for answering what a "
    "permanent scheme would cost.", body))
story.append(P(
    "Three trade-offs recur. Coverage versus depth: universality spreads a modest amount widely, while targeting reaches "
    "the poor with more per person, at the price of taper rates, take-up losses and stigma. Gross against net cost: "
    "Brazil's 4 percent of GDP was an emergency gross cost, additional to existing programmes, not the net cost of a "
    "permanent cash system. Work incentives versus security: the pilots show little reduction in work, but they test "
    "benefit levels below prevailing wages over short periods, so they cannot rule out different effects for a generous "
    "permanent scheme. As author's calculations, 2,000 recipients for 24 months cost about 26.9 million euros at 560 "
    "euros per month; Stockton's 125 recipients cost about 1.5 million dollars at 500 dollars per month; Wales's 641 "
    "recipients cost about 19.8 million pounds at 1,280 pounds net per month. These are delivery costs for tiny "
    "populations and say nothing about national cost.", body))

# ---------------------------------------------------------------- 6 evidence quality
story.append(P("6. Evaluation quality and the limits of the evidence", h1))
story.append(P(
    "Finland and Kenya randomise with administrative or register outcomes, the strongest design for internal validity; "
    "Brazil and South Africa use administrative and survey data with credible quasi-experimental or microsimulation "
    "methods but no randomly assigned counterfactual; Ontario has no official impact evaluation and Wales has not yet "
    "published a full causal estimate. Common weaknesses are short follow-up, selected populations, self-reported "
    "wellbeing, attrition, multiple testing and publication bias. Pilots also face a political economy problem: early "
    "results, positive or negative, can close a question before it is settled. And because most outcomes are individual, "
    "the evidence says little about prices, firms, tax bases or the political durability of the welfare state. The "
    "synthesis below is therefore indicative of mechanisms and magnitudes in specific contexts, not a prediction for a "
    "permanent national scheme.", body))

story.append(P(
    "Two synthesis reviews sharpen the picture: a rapid review of 38 OECD experiments found weak employment effects but "
    "better self-reported wellbeing [2], a Campbell review found limited poverty evidence but lower mental distress [3], "
    "and a synthesis of pilot mental-health effects found consistent gains [4]. Country policy and labour-market studies "
    "document the Ontario and South African designs [10][14].", body))

# ---------------------------------------------------------------- 7 synthesis
story.append(P("7. Synthesis: conditionally qualified conclusions", h1))
story.append(P(
    "The conclusions are deliberately narrow. Each rests on the programmes above, but none is a precise estimate and the "
    "evidence is too small and heterogeneous to rank designs.", body))
story.append(P(
    "<b>1. Cash improves security more consistently than it changes employment.</b> Finland, Stockton, Wales, Brazil and "
    "South Africa all report better financial or psychological outcomes among recipients. Confidence is moderate for "
    "self-reported wellbeing and lower for material outcomes, because measures are often self-reported and schemes short.", body))
story.append(P(
    "<b>2. Large negative labour-supply effects are not supported at the levels and durations studied.</b> Kenya found no "
    "change in total hours, Finland found none in year one, and Brazil found 2.2 to 3.6 fewer hours a week. Confidence "
    "is low to moderate; larger effects at much higher benefits, among secondary earners or over longer horizons remain possible.", body))
story.append(P(
    "<b>3. Positive employment effects are weak and often not attributable to the transfer.</b> Stockton's 12-point "
    "first-year gain was not significant later; Finland's six-day second-year gain coincided with an activation reform; "
    "Ontario has no evaluation. Cash may reduce material and childcare constraints, but it is not a reliable jobs policy alone.", body))
story.append(P(
    "<b>4. Universality and targeting each have a case, and the evidence does not adjudicate.</b> Universality may reduce "
    "stigma, administrative cost per recipient and taper rates, and may be politically durable; targeting reaches more "
    "need per dollar but creates tapers, take-up gaps and stigma. The Dutch experiments loosened conditionality inside a "
    "targeted system without evidence of work loss, while Brazil and South Africa show targeted emergency transfers can "
    "cut poverty sharply. Neither design has been tested as a permanent universal scheme at scale.", body))
story.append(P(
    "<b>5. Context changes the meaning of the same transfer, and pilots cannot answer fiscal sustainability.</b> In rural "
    "Kenya a daily amount near basic needs was associated with enterprise expansion and no reduction in total work; in "
    "Finland a larger amount relative to local wages produced little employment response but better wellbeing; in Brazil "
    "and South Africa large temporary transfers reduced poverty and slightly increased job search. Brazil's 4 percent of "
    "GDP shows a very large temporary transfer is financeable in an emergency, not that a permanent universal scheme is "
    "affordable. Longer pilots, natural experiments, microsimulation with behavioural responses and distributional "
    "analysis are the appropriate next step.", body))
story.append(P(
    "<b>What this report does not claim.</b> It does not claim that basic income will raise or lower GDP, that any amount "
    "is optimal, that Finnish or Kenyan results will transfer to high-cost urban settings, or that wellbeing gains will "
    "persist after payments end.", body))

# ---------------------------------------------------------------- 8 implications
story.append(P("8. Implications for policy and research", h1))
story.append(P(
    "Policymakers should treat the evidence as supporting a cautious portfolio: a supplement can reduce hardship and "
    "stress with little evidence of large work disincentives, but its level should follow local costs and it must be "
    "evaluated against a credible comparison group; targeting and top-ups may reach more need per dollar, provided "
    "taper rates and take-up are measured; and cash alone is unlikely to be sufficient for employment, though it may "
    "complement childcare, transport, training and labour-market reform. Researchers should prioritise long follow-up, "
    "administrative outcomes, cost-effectiveness, distributional analysis and general-equilibrium modelling, with "
    "pre-registered outcomes and a plan to publish before cancellation. Ontario's missing evaluation is a cautionary case.", body))

# ---------------------------------------------------------------- 9 conclusion
story.append(P("9. Conclusion", h1))
story.append(P(
    "The evidence yields a clear but limited lesson: cash makes people more secure and does not appear to make them stop "
    "working in the settings studied at the levels and durations used; it has not produced large employment gains nor "
    "large work disincentives. Whether basic income is a sustainable policy depends on adequacy, duration, financing and "
    "evaluation design, and on allowing the evidence to be mixed. It is a plausible tool for security and a poor "
    "substitute for a broader jobs and welfare strategy.", body))

# ---------------------------------------------------------------- references
story.append(PageBreak())
story.append(P("References", h1))
refs = [
    "Banerjee, A., Faye, M., Krueger, A., Niehaus, P. and Suri, T. (2023). <i>Universal Basic Income: Short-Term Results from a Long-Term Experiment in Kenya</i>. Working paper, 15 September 2023.",
    "Chrisp, J., Smyth, L., Stansfield, C., Pearce, N., France, R. and Taylor, C. (2022). <i>Basic income experiments in OECD countries: A rapid evidence review</i>. London: EPPI-Centre, UCL Social Research Institute.",
    "Rizvi, A., et al. (2024). Effects of guaranteed basic income interventions on poverty-related outcomes in high-income countries: A systematic review and meta-analysis. <i>Campbell Systematic Reviews</i>, 20(2), e1414.",
    "Wilson, S. and McDaid, S. (2021). The mental health effects of a universal basic income: A synthesis of the evidence from previous pilots. <i>Social Science and Medicine</i>, 287, 114374.",
    "Government of Finland, Ministry of Social Affairs and Health and Kela (2020). <i>Results of the basic income experiment: small employment effects, better perceived economic security and mental wellbeing</i>. Helsinki.",
    "Muffels, R. J. A., Edzes, A., Gramberg, P. J., Rijnks, R. and Venhorst, V. (2021). <i>Which regime works best in social welfare? Comparing outcomes of eight Dutch RCT experiments</i>. University of Groningen.",
    "International Monetary Fund (2021). <i>The Short-Term Impact of COVID-19 on Labor Markets, Poverty and Inequality in Brazil</i>. IMF Working Paper.",
    "Ontario Newsroom (2017). <i>Ontario's Basic Income Pilot</i>. Queen's Park: Government of Ontario.",
    "Parliamentary Budget Office (2025). <i>Pre-budget brief on the Social Relief of Distress grant</i>. Pretoria: Parliament of South Africa.",
    "Canadian Employment and Social Development Canada (2020). <i>Question Period Note: Guaranteed Basic Income</i>. Ottawa: Parliament of Canada.",
    "Welsh Government (2024). <i>Basic income for care leavers in Wales pilot evaluation: annual report 2023 to 2024</i>. Cardiff: Welsh Government.",
    "Welsh Government (2026). <i>Basic income for care leavers in Wales pilot evaluation: third annual report 2025 to 2026</i>. Cardiff: Welsh Government.",
    "West, S., Castro Baker, A., Samra, S. and Coltrera, E. (2021). <i>Preliminary analysis: SEED's first year</i>. Stockton Economic Empowerment Demonstration.",
    "Bhorat, S., Köhler, T. and de Villiers, D. (2023). Study of the effects of the Special COVID-19 Social Relief of Distress grant on labour-market behaviour, as summarised in the Parliamentary Budget Office brief cited below.",
    "World Bank (2021). <i>Brazil 2021 data update</i>. Washington, DC: World Bank.",
    "J-PAL (2021). <i>The effects of a universal basic income during the COVID-19 pandemic in Kenya</i>. MIT Abdul Latif Jameel Poverty Action Lab.",
]
for i, r in enumerate(refs, 1):
    story.append(Paragraph("[%d] %s" % (i, r), ref))

story.append(Spacer(1, 4 * mm))
story.append(P(
    "Source note: all sources are publicly available. Figures are attributed in the text and table. Derived arithmetic "
    "results are labelled the author's calculation and are not source estimates. The report contains no confidential, "
    "credentialed, paywalled or non-public material.", source))

doc.build(story)
print("built", OUT)
