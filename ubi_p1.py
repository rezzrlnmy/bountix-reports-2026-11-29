# -*- coding: utf-8 -*-
"""Part 1: front matter, executive summary, introduction and early pilot evidence."""

from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, PageBreak, KeepTogether, Table, TableStyle

from rpt_base import S, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2, PALE_AMBER, WHITE, FONT, FONT_B
from ubi_helpers import h1, h2, h3, para, bullets, callout, kpi_strip, table, spacer


def front_matter():
    story = []
    story.append(Paragraph("Contents", S["h1"]))
    story.append(HRule())
    story.append(Spacer(1, 8))
    from reportlab.platypus.tableofcontents import TableOfContents
    toc = TableOfContents()
    toc.levelStyles = [S["toc0"], S["toc1"]]
    story.append(toc)
    story.append(Spacer(1, 14))
    story.append(Paragraph(
        "This report is an evidence synthesis, not a forecast or a legal or fiscal opinion. "
        "All quantitative findings are attributed to a named public source in Annex A. "
        "Modelled figures are labelled as estimates and are not empirical results from any pilot. "
        "The report uses public sources only and contains no confidential, personal or commercial data.",
        S["caption"]))
    story.append(PageBreak())
    return story


def executive_summary():
    story = []
    story += h1("0. Executive summary",
                "What the pilot evidence does and does not show",
                "A six-year review of localized universal basic income and guaranteed income programs, "
                "with a transparent sensitivity analysis of labor supply and local price effects")
    story.append(Spacer(1, 4))
    story.append(kpi_strip([
        ("122", "U.S. guaranteed income pilots, 2017-2025"),
        ("$481m", "GBI payments to more than 40,000 recipients"),
        ("+0.8 pp", "Mean employment effect, 30 randomized pilots"),
        ("-3.2 pp", "Mean effect in the four pilots with 500 or more participants"),
    ], width=370))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Headline findings", S["h2"]))
    story.extend(bullets([
        "The evidence does not support a simple story of mass labor-force withdrawal. Across 30 randomized U.S. pilots with published employment outcomes, the mean effect is a small increase of 0.8 percentage points on the share employed, but the distribution is wide, from a fall of 18.9 points to a rise of 20.0 points, with a median of a 0.5-point fall [23]. The four largest pilots, which together account for 55 percent of treatment participants, show a mean fall of 3.2 points, equivalent to an income elasticity of -0.18. Scale and benefit level matter more than the label “universal” [23].",
        "The strongest local labor evidence is mixed in sign and modest in size. Stockton’s $500 monthly pilot raised full-time employment from 28 percent to 40 percent among recipients, against a smaller rise from about 25 percent to 37 percent in the control group; the five-point difference was statistically significant and replicated at 24 months [2]. Minneapolis found no detectable effect on labor supply over 24 months, alongside gains in food, housing and financial security [5]. Denver’s active-control trial found no statistically significant differences in financial well-being at 24 months, even though all three payment groups improved during payments [3]. The largest U.S. study, with 1,000 recipients of $1,000 per month and 2,000 controls receiving $50, found a 4.2-point fall in labor market participation and 1-2 fewer hours worked per week, partly offset by partners’ similar reductions [6].",
        "Alaska shows that a permanent, universal, publicly funded dividend need not reduce aggregate employment. The Permanent Fund Dividend had no detectable effect on employment and increased part-time work by 1.8 percentage points, or 17 percent; calibration results are consistent with a general-equilibrium stimulus that is stronger in nontradable sectors [7]. The same literature finds suggestive but imprecise positive inflation effects, and a separate synthetic-control study finds no meaningful difference in Anchorage consumer prices relative to other U.S. metropolitan areas [8][9].",
        "Local price effects are small when transfers are a small share of local income and supply is elastic, and larger when transfers are large relative to local output and supply is constrained. In 653 Kenyan villages, a one-time transfer worth about 15 percent of local GDP produced a local fiscal multiplier of 2.53 and minimal average price inflation; a later study covering 280,000 people and 11,000 businesses found average inflation of 0.1 percent, with price effects below 1 percent even during the largest transfer periods [10][12]. By contrast, Iran’s 2010 reform combined a large cash transfer with a deficit of about 25 percent of expenditure financed by money printing, and inflation reached 35 percent in 2013; the evidence therefore points to financing, not the transfer instrument alone, as the dominant price variable [13].",
        "Administrative costs are low for universal payments routed through existing tax and payment systems, but they are not zero and they are concentrated at enrollment, identity verification and data maintenance. Published ranges for targeting-related costs are 0.6-9.0 percent of total program costs and 3-8 percent of transfer value; a Social Security-like administration cost of 0.7 percent of budget is a common planning assumption [19][21]. Mobile money and existing benefit rails materially reduce marginal delivery costs, while low-capacity states face much higher registration costs.",
        "Fiscal cost depends on whether the gross transfer or the net redistributive burden is counted. A UBI of $12,000 per adult and $6,000 per child with a 50 percent marginal tax rate has a gross cost of about $3.415 trillion but a net cost of about $539 billion, or 2.95 percent of GDP, in the 2015 data used by Widerquist [19]. Updating the same design to 2024 data, with $16,000 per adult and $8,000 per child, gives a net cost of about $783.7 billion, or 2.67 percent of GDP [20]. A UBI set at 25 percent of median per capita income is estimated at 6-7 percent of GDP in high-income countries and 3-4 percent in developing countries, before financing [24].",
        "The most important policy conclusion is about scale, not purity. A pilot is a test of a transfer at a given level, geography and duration; it is not a test of a national basic income. Local transfers are small relative to local GDP, so their measured price effects are mechanically small. National or universal schemes change relative prices, tax incidence, labor supply and general-equilibrium demand, and must be evaluated with the same discipline at the scale at which they would operate [22][23].",
    ]))

    story.append(Paragraph("What a decision-maker should take away", S["h2"]))
    story.append(para(
        "The evidence supports three claims with reasonable confidence and one claim that remains genuinely uncertain. "
        "With reasonable confidence: unconditional cash improves recipients’ financial stability and perceived well-being in the short run; "
        "it does not produce the large aggregate employment losses predicted by simple labor-supply models at pilot scale; "
        "and well-designed delivery can keep administrative costs a small fraction of transfer value. "
        "Genuinely uncertain: whether a large, permanent, nationally financed UBI would reduce aggregate employment by 1 percent, 3 percent or nothing; "
        "and how much local inflation would occur in housing, rents and local services, where supply is inelastic. "
        "Those are empirical questions about scale and financing, and they should be answered by policy design and evaluation, not assumed in advance."))
    story.append(para(
        "The report therefore recommends a staged approach: fund a demonstration at the intended population scale, randomize at the level of labor markets or local economies where feasible, "
        "measure prices in a broad basket with special attention to inelastic categories, publish null and negative results, and use the findings to set the benefit level and financing package rather than to vindicate a predetermined design."))

    story.append(Paragraph("Report structure", S["h2"]))
    story.append(para(
        "Section 1 defines the policy question, the evidence hierarchy and the normalization rules. Section 2 reviews eleven pilot or program studies, "
        "including completed, cancelled and ongoing designs. Section 3 analyzes labor market, price, administrative and fiscal impacts. "
        "Section 4 presents the comparative dataset and the impact summary table. Section 5 sets out the econometric framework and the sensitivity analysis of inflation correlations. "
        "Section 6 addresses scalability and policy design. Section 7 sets out limitations, Section 8 gives recommendations, and Section 9 concludes. "
        "Annex A is the source appendix; Annex B documents the normalization and sensitivity calculations."))
    story.append(PageBreak())
    return story


def decision_brief():
    story = []
    story.append(Paragraph("Decision briefing: six questions for a local UBI pilot", S["h1"]))
    story.append(HRule())
    story.append(Spacer(1, 6))
    story.append(para(
        "This page is designed to be read in ninety seconds. It is not a substitute for the evidence review that follows. "
        "Each answer is a judgment about the state of the public evidence, with the supporting study named."))

    rows = [
        ["What is the strongest evidence on labor supply?",
         "Effects are centered near zero at small scale. The mean across 30 randomized U.S. pilots is +0.8 percentage points, but the four pilots with 500 or more participants average -3.2 points, with an income elasticity of -0.18 [23]. Stockton found a significant positive employment difference; Minneapolis found no detectable effect; Denver found no significant 24-month difference in financial well-being [2][3][5]. Treat large-pilot results as more informative for scale."],
        ["Do unconditional payments cause inflation?",
         "Usually little, if the transfer is a small share of local income and supply is elastic. Kenya’s 653-village experiment, with transfers equal to about 15 percent of local GDP, produced a 2.53 multiplier and minimal average inflation [10]. The 2025 update found 0.1 percent average inflation across 61 markets and 70 goods [12]. Iran is the counterexample: a large transfer plus a 25 percent deficit financed by money printing was followed by 35 percent inflation in 2013 [13]. Financing is the key variable."],
        ["What do pilots cost to administer?",
         "Low for universal payments through existing systems, but not negligible. Targeting-related costs are estimated at 0.6-9.0 percent of program costs and 3-8 percent of transfer value; a 0.7 percent budget assumption is common for Social Security-like administration [19][21]. Denver required phones, data plans and intensive enrollment support for a homeless population; its program reported $589,214 in public service savings in the first year, but that is a program estimate, not an independent cost offset [4]."],
        ["How large is the fiscal bill?",
         "It depends on gross versus net cost. A $12,000-per-adult and $6,000-per-child UBI with a 50 percent marginal tax rate has a gross cost of $3.415 trillion but a net cost of $539 billion, or 2.95 percent of GDP, in 2015 data [19]. The 2024 update for $16,000 and $8,000 is $783.7 billion, or 2.67 percent of GDP [20]. A 25-percent-of-median benefit is estimated at 6-7 percent of GDP in high-income countries before financing [24]."],
        ["What should be measured?",
         "At minimum: employment and hours by demographic group; participation and job quality; self-employment and enterprise formation; a broad price basket with separate treatment of traded goods, local services and rents; administrative cost per participant; take-up and error rates; and long-term follow-up after payments end. Most pilots measure the first two and skip the rest [21][22]."],
        ["What would change the conclusion?",
         "A large, multi-year, nationally scaled pilot with local market-level price data and a credible financing plan. The current literature cannot distinguish a small negative labor effect from zero at the national level, and it cannot estimate rent and local-service inflation with precision. A phased national rollout with randomized timing would be more informative than another small city pilot [22][23]."],
    ]
    t = Table([[Paragraph(a, S["tcell"]), Paragraph(b, S["tcell"])] for a, b in rows],
              colWidths=[2.05 * inch, 3.40 * inch], repeatRows=0)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT2),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, RULE),
    ]))
    story.append(t)
    story.append(Spacer(1, 10))
    story.append(callout(
        "Bottom line: the pilot literature is good enough to rule out extreme claims in both directions. "
        "It is not good enough to settle the national policy question. The most defensible position is that localized unconditional cash "
        "mostly stabilizes household finances and has modest labor supply effects, while price and fiscal consequences depend "
        "critically on scale, financing and the supply elasticity of the goods and services people buy."))
    story.append(PageBreak())
    return story


def introduction():
    story = []
    story += h1("1. Introduction and scope",
                "Macroeconomic effects of localized universal basic income pilots",
                "What is known, what is inferred, and what should be measured next")
    story.append(Paragraph("1.1 The policy question", S["h2"]))
    story.append(para(
        "Universal basic income (UBI) is a periodic cash payment to individuals, usually unconditional and individual rather than household-based, "
        "with no work requirement or means test. Localized pilots test a version of that idea in a defined city, region or country, often for a limited period and often with a comparison group. "
        "The policy question is not whether cash can help households. The evidence on that question is extensive and generally positive for financial stability, food security and perceived well-being. "
        "The harder question is macroeconomic: when a payment is added to a local economy, what happens to labor supply, prices, public finances and the distribution of gains and losses?"))
    story.append(para(
        "Three common expectations frame the debate. The first is that unconditional cash will reduce labor supply because people can afford to work less. "
        "The second is that it will generate local inflation because recipients spend the additional income and sellers respond by raising prices. "
        "The third is that the fiscal cost is so large that the scheme is unaffordable. Each expectation contains a true mechanism, but each also depends on scale, financing, the supply response and the time horizon. "
        "This review treats the three as empirical questions and asks what the pilot evidence can and cannot identify."))

    story.append(Paragraph("1.2 Definitions and the pilot evidence base", S["h2"]))
    story.append(para(
        "The report uses “universal basic income” for a periodic, individual, unconditional cash payment. "
        "It uses “guaranteed income” or “basic income pilot” for programs that may be targeted, time-limited or delivered through a lottery, and that may include a control or active comparison group. "
        "It uses “localized” to mean that the payment is confined to a defined geography, such as a city, county, region or set of villages, rather than the whole jurisdiction. "
        "The distinction matters because localization is itself an economic variable: a transfer that is 0.004 percent of a city’s GDP is not the same shock as one that is 15 percent of a rural district’s output."))
    story.append(para(
        "The evidence base has three layers. The first layer is randomized controlled trials, which provide the strongest causal evidence for a specific population and duration. "
        "The second is permanent or quasi-permanent universal programs, such as the Alaska Permanent Fund Dividend, which provide long-run evidence but cannot be randomized. "
        "The third is general-equilibrium studies that use randomized geographic variation to estimate local multipliers and price effects. "
        "Each layer answers a different question. A trial estimates the effect of a transfer on the people who receive it, holding the surrounding economy fixed. "
        "A general-equilibrium study estimates what happens when the transfer changes local demand, incomes and prices. "
        "A permanent program estimates long-run outcomes under real fiscal and political constraints, but with confounding trends."))

    story.append(Paragraph("1.3 Scope, period and selection rules", S["h2"]))
    story.append(para(
        "The review covers evidence published or made available between 2019 and 2026, with a small number of older foundational studies included when they remain the best available source "
        "(for example, the Finnish experiment of 2017-2018 and the Alaska dividend since 1982). "
        "The cutoff is not arbitrary: the brief asks for pilots over the past six years, and the most relevant U.S. municipal and state pilots were launched after 2019. "
        "Older evidence is retained for context, and its vintage is stated in the source appendix."))
    story.append(para(
        "Inclusion required a named public source, a defined payment amount and duration, a comparison group or a credible natural experiment, and at least one outcome in labor supply, prices, administrative cost or fiscal cost. "
        "Opinion pieces, anonymous figures, commercial marketing material and programs without any comparison were excluded. "
        "Where a source is a working paper or a program report rather than a peer-reviewed study, the report says so and labels the evidence accordingly. "
        "Where two credible sources disagree, both are reported rather than averaged."))

    story.append(Paragraph("1.4 Methods and normalization rules", S["h2"]))
    story.append(para(
        "The analysis is a structured evidence review with a transparent quantitative component. It does not re-estimate the original experiments. "
        "It extracts the reported treatment and control means or effects, normalizes them for the relevant baseline, and then uses them in three ways: "
        "a comparative dataset, a domain-level impact table, and a sensitivity analysis of the relationship between transfer intensity and local inflation. "
        "The method is deliberately simple so that a reader can reproduce the arithmetic from the reported inputs."))
    story.extend(bullets([
        "Benefit normalization: the monthly payment is expressed as a share of the local median full-time wage and as a share of recipients’ pre-transfer household income. This distinguishes a $500 payment in a high-cost city from a $500 payment in a low-income rural district.",
        "Transfer intensity: annual transfer value divided by local GDP or local output. This is the key variable for general-equilibrium price effects. A transfer that is 0.004 percent of local GDP cannot move local prices in the same way as a transfer that is 15 percent of local GDP.",
        "Labor normalization: employment effects are reported in percentage points and, where possible, as an income elasticity. Hours effects are reported in hours per week. A 4.2-point fall in participation is not the same as a 4.2 percent fall in hours.",
        "Price normalization: price changes are reported as percentage changes relative to a control area, a national index, or the pre-period trend. The report distinguishes headline consumer prices from prices of traded goods, local services and rents, because the supply elasticities differ.",
        "Fiscal normalization: gross cost, net cost and administrative cost are reported separately. Gross cost is the total transfer; net cost is the redistributive burden after clawbacks through taxes or reduced benefits; administrative cost is the cost of delivery and verification.",
    ]))
    story.append(para(
        "The sensitivity analysis in Section 5 is an author’s model, not an estimate from any pilot. "
        "It takes the transfer-intensity values reported in the studies and applies a range of price-pass-through assumptions. "
        "The purpose is to show how the implied price effect changes with the two uncertain parameters, not to produce a single point forecast. "
        "All modelled results are labelled “estimate” or “illustrative”."))

    story.append(Paragraph("1.5 What this report does not do", S["h2"]))
    story.append(para(
        "It does not conduct a new meta-analysis, re-run the original experiments, or access confidential administrative data. "
        "It does not claim that a pilot conducted in one country, labor market or welfare state is representative of another. "
        "It does not provide legal, tax or investment advice. It does not recommend a specific benefit level or financing mix; it sets out the trade-offs and the evidence that would inform them."))
    story.append(PageBreak())
    return story


def pilot_stockton():
    story = []
    story += h1("2. Pilot evidence review",
                "What completed and ongoing programs found",
                "Eleven studies, three design families and the limits of each")
    story.append(para(
        "This section reviews the evidence in chronological order of design logic rather than publication date. "
        "It begins with the best-known U.S. localized pilots, moves to the permanent Alaska dividend, then to the Finnish national experiment, "
        "the Kenyan general-equilibrium studies, Iran’s subsidy reform, the cancelled Ontario pilot and the recent Welsh care-leaver pilot. "
        "Each entry covers the design, the main labor result, the main price or fiscal result where available, and the main limitation. "
        "A comparative dataset follows in Section 4."))

    story.append(Paragraph("2.1 Stockton, California: the SEED randomized trial", S["h2"]))
    story.append(para(
        "The Stockton Economic Empowerment Demonstration (SEED) launched in February 2019 and ran for 24 months. "
        "It gave $500 per month, with no work requirement and no conditions, to 125 randomly selected residents of low-income census tracts, with 200 controls. "
        "The program was city-funded and was the first large, city-led guaranteed income experiment in the United States [1][2]."))
    story.append(para(
        "The employment result was the most widely discussed. Full-time employment among recipients rose from 28 percent at baseline to 40 percent after 12 months, "
        "while the control group rose from about 25 percent to 37 percent. The five-percentage-point difference was statistically significant and replicated at the 24-month follow-up [2]. "
        "This is a striking result because the standard theory predicts that unconditional income would reduce work. "
        "One interpretation is that the payment reduced the cost of job search and of taking risks, allowing recipients to move from precarious part-time work into more stable full-time jobs. "
        "Another is that the control group was also improving for secular reasons, and that the difference, while statistically significant, is modest in practical terms. "
        "The trial was not powered to detect small effects on all outcomes, and the pandemic began during the second year."))
    story.append(para(
        "The 2023 peer-reviewed evaluation focused on health, finances and agency. "
        "Treatment participants reported lower income volatility (19 percent versus 26 percent in the control group in the first year), lower mental distress, "
        "better energy and physical functioning, greater agency to explore new opportunities, and a stronger ability to weather pandemic-related financial shocks [1]. "
        "The study found a causal link between guaranteed income and reduced income volatility and improved psychological and physical health, and it found no evidence of reduced employment. "
        "It also documented that some effects emerged only after several months of consistent receipts, which matters for interpreting short pilot evaluations."))
    story.append(para(
        "The main limitations are the small sample, the 24-month duration, the local context and the pandemic. "
        "The treatment group was 125 people, the control group 200, and the program was confined to low-income neighborhoods. "
        "The city’s labor market, housing market and social services were not representative of a national economy. "
        "The pandemic produced an unusual demand shock and an unusual policy backdrop, which may have magnified the value of stable income. "
        "The employment finding should therefore be read as evidence that a $500 monthly transfer did not reduce work in this setting, and may have increased it by helping people make longer-horizon job decisions."))
    return story


def pilot_denver():
    story = []
    story.append(Paragraph("2.2 Denver, Colorado: the Denver Basic Income Project", S["h2"]))
    story.append(para(
        "The Denver Basic Income Project (DBIP) is the largest and longest-running U.S. guaranteed income study of people experiencing homelessness. "
        "It enrolled 807 adults and ran from 2022 to 2025, distributing more than $10.8 million. "
        "Participants were randomly assigned to three groups: Group A received $1,000 per month for 12 months; "
        "Group B received a $6,500 lump sum at enrollment plus $500 per month for 11 months; "
        "Group C was an active comparison group that received $50 per month for 12 months [3][4]."))
    story.append(para(
        "The first-year results were striking on housing and bill-paying. At the 10-month check-in, 45 percent of participants had secured housing, "
        "up from none at enrollment. Groups A and B reported that they had roughly doubled their ability to pay all bills during the 10 months. "
        "Full-time employment rose from about 5 percent to almost a quarter in Group A and from about 24 percent to 37 percent in Group B; "
        "Group C, the $50 comparison group, fell from 26 percent to 21 percent [4]. "
        "The program also reported $589,214 in savings to public services in the first year, including reduced use of emergency shelters, hospitals and jails [4]. "
        "That figure is a program estimate and should be treated as an offset claim rather than a fully audited fiscal return."))
    story.append(para(
        "The 24-month results are more mixed. At 24 months, after payments had ended, there were no statistically significant differences between the payment groups in financial well-being. "
        "More than 60 percent of Groups A and B reported being able to pay bills at the program’s peak, but that share fell to 35 percent post-project. "
        "Group B’s full-time employment peaked at 36 percent at 10 months; Groups A and C showed no sustained change. "
        "Panhandling as a source of income fell from 15 percent at enrollment to 5 percent by 24 months across all groups [3]. "
        "The authors describe the findings as mixed, note that gains appeared even in the active control group, and caution that the absence of a true no-contact comparison limits causal inference."))
    story.append(para(
        "The design lesson is important. An active comparison group receiving $50 per month is ethically and practically attractive for a homeless population, "
        "but it means the comparison is not a pure no-cash counterfactual. "
        "The program also required phones, data plans and intensive enrollment support, which raises the administrative cost per participant relative to a simple bank transfer. "
        "The population is exceptionally high-need, with high rates of disability, housing instability and behavioral health needs. "
        "The results are therefore strong evidence that cash can help a very vulnerable group stabilize housing and bill-paying during the transfer, "
        "but weak evidence about the effect of a universal payment on the general workforce or on long-term fiscal outcomes."))
    return story


def pilot_minneapolis():
    story = []
    story.append(Paragraph("2.3 Minneapolis, Minnesota: the guaranteed basic income pilot", S["h2"]))
    story.append(para(
        "The City of Minneapolis launched a guaranteed basic income pilot in 2021 using $3 million in federal American Rescue Plan Act funds. "
        "It gave $500 per month for 24 months to 200 low-income residents, from June 2022 through May 2024, with a comparison group. "
        "The median participant’s payments represented a 34 percent increase over annual baseline income [5]."))
    story.append(para(
        "The Minneapolis Fed evaluation found improvements in food security, housing stability and financial security, "
        "and improvements in clinically validated measures of mental health and self-reported well-being while payments were received. "
        "It found no evidence that payments reduced labor supply; the labor supply index was not significantly lower for treatment participants, "
        "and some specifications that use baseline employment information found smaller or indistinguishable results. "
        "The authors report that they can sometimes reject zero in the positive direction, but the central finding is absence of a detectable reduction [5]."))
    story.append(para(
        "The 24-month results show attenuation. Early gains in housing stability and some well-being measures were smaller at 24 months than at earlier waves, "
        "although many remained statistically distinguishable from zero. "
        "The program was short relative to a life-course intervention, and the comparison group was not a pure no-cash control in all designs. "
        "The pilot was also funded with pandemic relief money, which introduces fiscal and political context that a permanent tax-financed program would not have."))
    story.append(para(
        "Minneapolis is important because it is a clean, well-instrumented local test of a modest unconditional payment in a middle-income city. "
        "It supports the view that $500 per month for two years can stabilize household finances without detectable work disincentive. "
        "It does not support the conclusion that a national UBI would have no labor supply effect, because the payment was about a third of baseline income for the median participant, "
        "the sample was small, and the evaluation was not designed to estimate general-equilibrium price effects."))
    return story


def pilot_openresearch():
    story = []
    story.append(Paragraph("2.4 The OpenResearch Unconditional Cash Study: the largest U.S. test", S["h2"]))
    story.append(para(
        "The OpenResearch Unconditional Cash Study is the largest U.S. guaranteed income experiment. "
        "It randomized 1,000 low-income adults to receive $1,000 per month for three years, with 2,000 controls receiving $50 per month. "
        "The study covered two U.S. states and used survey data, administrative records and a mobile-phone app [6]."))
    story.append(para(
        "The headline labor result is a moderate reduction in work. Total individual income excluding the transfer fell by about $1,900 per year relative to control. "
        "Labor market participation fell by 4.2 percentage points. Participants reduced their work hours by 1-2 hours per week, "
        "and participants’ partners reduced their hours by a comparable amount. "
        "The authors describe a moderate labor supply effect that does not appear to be offset by other productive activities [6]."))
    story.append(para(
        "The public summary reports slightly different magnitudes: a 2.0 percentage point decrease in labor market participation and a 1.3-1.4 hour per week reduction, "
        "with partners reducing hours by a comparable amount. The difference reflects specification, sample and outcome definition. "
        "The robust conclusion is that a $1,000 monthly payment, equal to a large share of low-income recipients’ pre-transfer income, "
        "produced a real but modest reduction in market work, not a collapse in employment. "
        "The study also found higher subjective well-being in the first year, with effects reverting toward control levels later, "
        "and no evidence that recipients used the money to increase drinking or reduce effort in the ways predicted by the simplest criticism."))
    story.append(para(
        "The study’s scale and benefit level make it more relevant to a national UBI than the smaller city pilots. "
        "A $1,000 monthly payment is roughly $12,000 per year, close to the poverty-line benefit used in many UBI proposals. "
        "The three-year duration is long enough to capture some behavioral adjustment but short relative to permanent programs. "
        "The 4.2-point participation fall implies that a national program would reduce measured labor supply, although the aggregate effect would depend on the number of recipients, "
        "the baseline participation rate and whether the reduction is concentrated among secondary earners, retirees or people with caregiving responsibilities."))
    return story
