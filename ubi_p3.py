# -*- coding: utf-8 -*-
"""Part 3: impact analysis and comparative dataset."""

from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle

from rpt_base import S, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2, PALE_AMBER, WHITE, FONT, FONT_B, HRule
from ubi_helpers import h1, h2, h3, para, bullets, callout, kpi_strip, table, spacer


def impact_analysis():
    story = []
    story += h1("3. Impact analysis",
                "Labor markets, prices, administrative costs and fiscal financing",
                "What the evidence supports, what it leaves uncertain, and why scale matters")
    story.append(para(
        "This section turns the pilot descriptions into an impact analysis. It separates four channels that are often conflated: "
        "the direct labor supply response of recipients, the general-equilibrium response of local prices and employment, "
        "the cost of administering the program, and the fiscal cost of financing it. "
        "The distinction matters because a policy can have a small direct effect and a large general-equilibrium effect, "
        "or a small administrative cost and a large fiscal cost. "
        "The evidence is strongest for the first channel in high-income pilots and for the price channel in low-income general-equilibrium studies."))

    story.append(Paragraph("3.1 Labor market effects", S["h2"]))
    story.append(Paragraph("3.1.1 The theoretical channels", S["h3"]))
    story.append(para(
        "A cash transfer affects labor supply through several margins. The extensive margin is whether a person works at all or is in the labor force. "
        "The intensive margin is hours worked or earnings conditional on work. The composition margin is the shift between wage work, self-employment, care work and education. "
        "A general-equilibrium effect can run through local demand, prices, wages and employment in other sectors. "
        "The sign of the net effect depends on the income effect (people may choose more leisure or more non-market time), "
        "the substitution effect (a lower effective tax rate or a guaranteed floor can raise the reward to work), "
        "and the value of non-market time (caregiving, education, health, job search)."))
    story.append(para(
        "The standard critique assumes a large negative income effect. The pilot evidence suggests a more nuanced picture: "
        "at modest benefit levels and short durations, the negative income effect is often offset by reduced search costs, lower financial stress, "
        "and the ability to quit a bad job or invest in training. "
        "At higher benefit levels relative to recipients’ income, the negative effect becomes more detectable. "
        "The OpenResearch study’s $1,000 monthly transfer was large relative to many recipients’ income and produced a 4.2-point participation fall; "
        "the $500 Minneapolis payment produced no detectable effect; the $500 Stockton payment was associated with a positive employment difference."))

    story.append(Paragraph("3.1.2 What the U.S. pilots show", S["h3"]))
    story.append(para(
        "The American Enterprise Institute review of 122 U.S. guaranteed income pilots conducted between 2017 and 2025 is the best available synthesis of the range. "
        "The pilots allocated $481 million to more than 40,000 recipients across 33 states and the District of Columbia. "
        "Among the 30 pilots that are randomized controlled trials with published employment outcomes, the mean effect is an increase of 0.8 percentage points on the share employed. "
        "Among the four pilots with a treatment group of at least 500 participants, which together comprise 55 percent of all treatment group participants, "
        "the mean effect is a decrease of 3.2 percentage points, equivalent to a mean income elasticity of -0.18. "
        "The full range runs from -18.9 to +20.0 percentage points, with a median of a 0.5-point decrease [23]."))
    story.append(para(
        "This distribution is the key to interpreting the literature. The mean is near zero, but the median is slightly negative, "
        "and the large pilots are more negative than the small ones. "
        "That pattern is consistent with a true negative income effect that is hard to detect in small samples and more visible when programs are larger and longer. "
        "It is also consistent with differences in design: larger programs may target larger benefits, last longer, or serve populations with different labor market attachment."))
    story.extend(bullets([
        "Stockton: full-time employment rose from 28 percent to 40 percent among recipients, versus about 25 percent to 37 percent in the control group; the five-point difference was significant and replicated at 24 months [2].",
        "Minneapolis: no detectable effect on labor supply over 24 months, with improvements in food, housing and financial security and in mental health while payments were received [5].",
        "Denver: no statistically significant differences in financial well-being between payment groups at 24 months; Group B’s full-time employment peaked at 36 percent at 10 months, but gains faded after payments ended [3].",
        "OpenResearch: a 4.2-point decrease in labor market participation and 1-2 fewer hours per week, with partners reducing hours by a comparable amount; non-transfer income fell by about $1,900 per year [6].",
        "Finland: no significant first-year employment effect; recipients worked 49.64 days versus 49.25 for controls, with a one-percentage-point higher share earning any income and 21 euros lower average earnings [15].",
        "Alaska: no effect on employment; part-time work rose by 1.8 percentage points, or 17 percent; the effect is concentrated on the intensive margin [7].",
        "Kenya: no change in total household labor supply, but a shift from agricultural wage work to non-agricultural self-employment; long-term UBI encouraged saving and investment [11].",
        "Iran: no evidence of reduced hours or participation; positive effects for women and self-employed men; a negative hours effect for workers aged 20-29 [14].",
    ]))

    story.append(Paragraph("3.1.3 Scale, benefit level and heterogeneity", S["h3"]))
    story.append(para(
        "The relationship between benefit size and labor supply is not linear in any simple way, but the evidence supports a few regularities. "
        "First, the effect is larger when the transfer is large relative to recipients’ pre-transfer income. "
        "A $500 payment to a household with $2,000 in monthly income is a 25 percent increase; a $1,000 payment to a household with $1,000 is a 100 percent increase. "
        "Second, the effect is larger for people with weak labor market attachment, such as students, caregivers, people with disabilities and the recently unemployed. "
        "Third, the effect can be offset by increased job search, training, education or self-employment, especially when the payment is reliable and long-term. "
        "Fourth, partner and household responses matter: the OpenResearch study finds that partners reduced hours, which means household-level labor supply effects can be larger than individual-level estimates suggest."))
    story.append(para(
        "Age and marital status are recurring moderators. The AEI review finds somewhat stronger negative effects among married individuals. "
        "The Iran study finds a negative hours effect for young workers aged 20-29, who have weak labor market ties, and positive effects for women and self-employed men. "
        "The Kenya study finds a shift from wage to self-employment rather than a fall in total work. "
        "These patterns suggest that the relevant policy question is not “how much less work will society do?” but “who changes what they do, and does the new activity produce greater social value?”"))

    story.append(Paragraph("3.1.4 Aggregate versus local effects", S["h3"]))
    story.append(para(
        "Pilot results are local and often short-run. A national UBI would change labor supply, prices and public finances simultaneously. "
        "The general-equilibrium effects could be larger than pilot estimates because the transfer would be a much larger share of aggregate income, "
        "because the tax financing would affect labor supply and investment, and because local supply constraints would bind. "
        "The Alaska evidence is the closest thing to a permanent, large-scale test, but Alaska is a small, resource-rich economy with a unique population and fiscal structure. "
        "The Kenyan evidence shows that a 15 percent of local GDP shock can be strongly expansionary, but it also shows that such a shock is far larger than any high-income city pilot. "
        "The honest conclusion is that the sign of the aggregate labor effect is theoretically ambiguous and empirically uncertain at national scale."))
    story.append(PageBreak())

    story.append(Paragraph("3.2 Price and inflation effects", S["h2"]))
    story.append(Paragraph("3.2.1 Transmission channels", S["h3"]))
    story.append(para(
        "Cash transfers can affect prices through demand. When recipients spend more, demand for goods and services rises. "
        "If supply is elastic — importers can increase shipments, farms can produce more, firms can expand — the quantity adjustment absorbs most of the demand increase and prices rise little. "
        "If supply is inelastic — housing, local services, artisanal labor, seasonal food — the price adjustment is larger. "
        "The effect is also different for traded goods, whose prices are set in world markets, and nontraded goods, whose prices respond to local demand. "
        "Rents and local services are the most likely categories to show local inflation because they are land- or labor-constrained and not easily traded."))
    story.append(para(
        "Financing is a separate channel. A tax-financed transfer redistributes purchasing power; it does not create net aggregate demand, although it can change who spends and when. "
        "A deficit-financed or money-financed transfer adds to aggregate demand and can be inflationary, especially if the economy is near capacity. "
        "Iran’s experience is the clearest example: a large cash transfer combined with a 25 percent deficit financed by money printing was followed by 35 percent inflation in 2013. "
        "The transfer was not the sole cause, but the financing made the price outcome much worse than a tax-financed transfer would have been."))

    story.append(Paragraph("3.2.2 What the pilot and general-equilibrium studies show", S["h3"]))
    story.append(para(
        "The Kenyan evidence is the strongest available test of large localized cash transfers and prices. "
        "Egger et al. (2022) estimate a local fiscal multiplier of 2.53 using consumption data and 2.5 to 2.8 using income data, with minimal average price inflation, "
        "in a setting where the transfer was about 15 percent of local GDP [10]. "
        "The 2025 GiveDirectly study, covering 280,000 people and 11,000 businesses across 653 villages, found average inflation of 0.1 percent "
        "across 61 markets, more than 70 goods and more than 320,000 price quotes; price effects were less than 1 percent even during the largest transfer periods [12]. "
        "A Malawi pilot with $52 million for 85,000 adults across a sub-district, roughly one year of local GDP, saw prices rise by less than 1 percent [12]."))
    story.append(para(
        "These results do not mean that cash never causes inflation. They mean that in low-income, high-growth settings with elastic supply and large import shares, "
        "a large transfer can be absorbed by output and trade rather than by prices. "
        "They also suggest that the relevant price basket matters: if the study tracks traded staple goods, it may miss local rent and service inflation. "
        "The GiveDirectly study’s 61 markets and 70 goods are unusually broad, which strengthens confidence in the headline result."))
    story.append(para(
        "The Alaska evidence is mixed. Broshy (2020) finds no meaningful difference in Anchorage consumer prices relative to other U.S. metropolitan areas [9]. "
        "Jones and Marinescu (2022b) find suggestive but imprecise positive inflation effects and no good synthetic control [8]. "
        "The difference may reflect the outcome, the control group, the sample period and the treatment intensity. "
        "Alaska’s dividend is a small share of household income for many residents, and the state’s oil economy and high cost of living complicate inference."))
    story.append(para(
        "The city pilots provide little direct price evidence because they are small and generally do not collect market price data. "
        "Stockton’s $1.5 million total transfer over 24 months is a tiny fraction of the city’s economy; Denver’s $10.8 million is similarly small relative to the Denver metro area; "
        "and Minneapolis’s $2.4 million is a very small share of the local economy. "
        "The absence of a measurable price effect in these pilots is therefore not surprising and does not test the national-UBI case."))

    story.append(Paragraph("3.2.3 Transfer intensity and the sensitivity of price effects", S["h3"]))
    story.append(para(
        "The most useful normalization for price effects is transfer intensity: the annual value of transfers divided by local GDP or output. "
        "Table 4 in Section 5 presents a two-way sensitivity grid combining transfer intensity with a price-pass-through parameter. "
        "The grid shows that a transfer at 0.01 percent of local GDP can have a negligible price effect even with a high pass-through, "
        "while a transfer at 15 percent of local GDP can produce a visible price effect if supply is constrained. "
        "The Kenyan estimate of 15 percent intensity with 0.1 percent observed inflation implies a very low empirical pass-through, "
        "or a large output/trade offset; the Iranian estimate implies that the simple transfer-intensity model is inadequate when financing is money-based."))
    story.append(para(
        "A second normalization is the income effect: the transfer divided by recipients’ pre-transfer income. "
        "This is the relevant variable for the labor supply response and for the intensity of local demand from recipients. "
        "A transfer that is 100 percent of a recipient’s income has a much larger demand effect than a transfer that is 5 percent of income, "
        "even if the total transfer is the same. "
        "The OpenResearch $1,000 payment was a large income effect for many recipients; the Stockton $500 payment was smaller relative to local wages; "
        "the Kenya $1,000 lump sum was a large share of very poor households’ income."))
    story.append(para(
        "The evidence does not support a universal rule that UBI causes inflation or that it never does. "
        "It supports a conditional statement: inflation is more likely when transfers are large relative to local income, when supply is inelastic, "
        "when the transfer is money-financed, and when the economy is near capacity. "
        "It is less likely when transfers are small relative to local income, when supply is elastic, when financing is tax-based, and when the price basket is dominated by traded goods."))
    story.append(PageBreak())

    story.append(Paragraph("3.3 Administrative costs", S["h2"]))
    story.append(para(
        "Administrative costs are the costs of identifying eligible people, verifying eligibility, paying benefits, handling appeals and data, "
        "and maintaining the payment and reporting systems. They are distinct from the transfer itself and from the economic cost of taxation. "
        "For a universal program, the main advantage is that eligibility is simple: everyone receives the payment, so there is no means test, "
        "no asset test and little need for caseworkers to determine who qualifies. "
        "The main costs are enrollment, identity verification, payment delivery, customer service, fraud control and data maintenance."))
    story.append(para(
        "Published estimates for targeting-related costs range from 0.6 to 9.0 percent of total program costs and from 3 to 8 percent of the value of transfers. "
        "Targeting procedures can account for up to about 75 percent of administrative costs in some studies, though they can be as low as 18 percent. "
        "A common planning assumption is that a universal payment administered like Social Security costs about 0.7 percent of the total budget. "
        "These ranges are wide because they depend on the existing administrative infrastructure, the country’s capacity for identity and registration, "
        "and whether the program is new or replaces an existing delivery system [19][21]."))
    story.append(para(
        "The pilot evidence is consistent with low marginal delivery costs where existing rails are used. "
        "Stockton used prepaid debit cards; Denver used a combination of cash assistance, phones and data plans for a homeless population; "
        "Kenya used mobile money (M-Pesa) and a network of local agents; Minneapolis and the OpenResearch study used bank or app-based payments. "
        "Mobile money can lower transaction costs and extend reach, but it requires digital literacy, agent networks and fraud controls. "
        "In low-capacity states, registration and identification can be the dominant cost: one World Bank review cites average enrollment and registration costs of about $3-$6 per person "
        "for a foundational ID system, plus 15-25 percent per year for maintenance, software and data updates [21]."))
    story.append(para(
        "The Denver program illustrates the fixed-cost problem. Enrolling 807 homeless adults, providing phones and data plans, "
        "and maintaining intensive case management produced a high cost per participant relative to a simple payment, "
        "even though the program reported $589,214 in public service savings in the first year. "
        "That savings figure is a program estimate and may not capture all costs, but it suggests that administrative and service costs can be partially offset "
        "by reduced use of emergency shelters, hospitals and jails. "
        "The offset is not a reason to ignore administrative cost; it is a reason to measure cost and benefit together."))
    story.append(para(
        "For scalability, the key distinction is between fixed and marginal costs. "
        "Building a payment and ID infrastructure is a large fixed cost that can be amortized across a large population. "
        "The marginal cost of paying an additional recipient through an existing rail is often very low. "
        "A small pilot may look expensive per participant because fixed costs are spread over a small denominator; "
        "a national program can achieve a lower average cost, but it also needs a much larger and more robust infrastructure. "
        "Universal payments may also reduce administrative costs by eliminating eligibility determination, "
        "but they increase the gross transfer and therefore the tax revenue required."))

    story.append(Paragraph("3.4 Fiscal cost and funding mechanisms", S["h2"]))
    story.append(para(
        "The fiscal cost of a UBI depends on three choices: the benefit level, the population covered, and how the program is financed. "
        "Gross cost is the total amount paid; net cost is the redistributive burden after taxes or reduced benefits; "
        "administrative cost is the cost of delivery. Confusing these produces widely different estimates. "
        "Widerquist (2017) illustrates the point with a UBI of $12,000 per adult and $6,000 per child with a 50 percent marginal tax rate: "
        "the gross cost is about $3.415 trillion, but the net cost is about $539 billion, or 2.95 percent of GDP, using 2015 data. "
        "The gross cost is not meaningless, but it overstates the real fiscal burden because most recipients also pay taxes that partly fund their own payment."))
    story.append(para(
        "Rossbach and Widerquist (2026) update the analysis to 2024 data with a UBI of $16,000 per adult and $8,000 per child. "
        "The net cost is approximately $783.7 billion per year, or 2.67 percent of GDP. "
        "The cost per GDP has fallen over time even as the benefit level has risen, reflecting changes in income distribution, tax bases and the offsetting structure of the scheme. "
        "A UBI set at 25 percent of median per capita income is estimated at 6-7 percent of GDP in high-income countries and 3-4 percent in developing countries, before financing [24]."))
    story.append(para(
        "The financing instrument determines who pays, how the burden is distributed and whether the transfer is inflationary. "
        "Broad-based progressive income taxes raise revenue from a wide base but can affect labor supply and investment. "
        "Consumption taxes such as VAT are efficient to collect but regressive unless rebated; a UBI can offset the regressivity, "
        "but the combined tax-and-transfer system must be designed carefully. "
        "Carbon taxes raise revenue from an externality and can be progressive if the revenue is rebated, but they can also raise energy and transport costs. "
        "Wealth and property taxes are progressive in principle but face mobility, valuation and international competition problems. "
        "Resource royalties, as in Alaska, can fund a universal dividend without raising labor taxes, but they are finite, volatile and tied to a specific resource. "
        "Replacing existing benefits can reduce net cost, but it can also reduce adequacy and create transition losses. "
        "Deficit financing or money printing can fund a transfer in the short run, but it risks inflation and currency erosion, as Iran shows."))
    story.append(para(
        "The Alaska case shows that a resource-funded universal dividend can be permanent and politically durable. "
        "The Iran case shows that a money-financed transfer can produce high inflation and currency collapse. "
        "The Kenyan cases show that donor-funded transfers can be large and expansionary, but they are not a sustainable financing model for a national UBI. "
        "The U.S. cost estimates show that a poverty-level UBI is large relative to the federal budget but not impossibly large relative to GDP, "
        "provided that the tax-and-transfer design is explicit."))
    story.append(para(
        "No single financing instrument is sufficient in most countries. "
        "The World Bank’s guidance is that sustainable UBI financing would require a combination of savings in other spending programs and increases in income and consumption taxes. "
        "The sequencing matters: a pilot funded by one-off relief money is not a test of a tax-financed national program. "
        "A credible national proposal should show the gross and net cost, the distribution of net gains and losses, the revenue mix, "
        "the effect on existing benefits, and the expected macroeconomic feedback."))

    story.append(Paragraph("3.5 Distributional and social effects", S["h2"]))
    story.append(para(
        "UBI’s distributional effects depend on the benefit level, the tax-financing structure and the treatment of existing benefits. "
        "A flat universal payment is progressive in absolute terms but may be regressive relative to existing targeted benefits if it replaces them at a lower level. "
        "A UBI financed by a progressive income tax can be highly progressive at the bottom; a UBI financed by a consumption tax may be less so. "
        "The evidence on poverty reduction is positive but context-specific: Alaska’s dividend reduced poverty by 2.1-4.2 percentage points between 1990 and 2019; "
        "Kenyan cash transfers increased consumption and assets and reduced extreme poverty; Stockton and Minneapolis improved food and financial security; "
        "Finland improved self-reported well-being and health."))
    story.append(para(
        "Health and well-being effects are among the most consistent findings. Stockton reported lower mental distress, better physical functioning and greater agency; "
        "Minneapolis reported improvements in clinically validated mental health and well-being while payments were received; "
        "Kenya reported lower depression and better food variety in some arms; Finland reported better self-rated health and lower stress. "
        "These effects may operate through reduced financial stress, better nutrition, improved housing and increased time for caregiving or job search. "
        "They are not necessarily large, and they can attenuate after payments end, as Denver’s 24-month results suggest."))
    story.append(para(
        "Social effects include trust, agency and reduced stigma. Denver participants reported feeling trusted; Ontario participants described feeling trusted and more able to plan; "
        "Stockton participants reported greater confidence in exploring new opportunities. "
        "These are meaningful outcomes for a social policy, even if they are difficult to monetize. "
        "They also raise a distributional question for non-recipients: if a local program raises local demand and rents, non-recipients may face higher housing or service costs. "
        "The Kenyan evidence shows positive spillovers to non-recipients through local business growth, but that is not guaranteed everywhere."))
    story.append(para(
        "The political economy is part of the macroeconomic analysis. A pilot that is visible, well-publicized and universal in its local scope can build support for a national program; "
        "a pilot that is cancelled, stigmatized or poorly evaluated can do the opposite. "
        "Ontario’s cancellation and the resulting loss of evaluation data illustrate the risk. "
        "A credible program needs a governance structure that protects the evaluation from political interference and publishes results regardless of outcome."))

    story.append(Paragraph("3.6 What the impact table shows", S["h2"]))
    story.append(para(
        "Table 3 summarizes the evidence by domain. It distinguishes the direction of the estimated effect, the typical magnitude, "
        "the confidence that can be placed in the finding, and the scale caveat that limits generalization. "
        "The table is deliberately conservative: where the evidence is mixed or based on a single study, the confidence is low or moderate. "
        "It is not a meta-analytic pooled estimate, and it should not be read as one."))
    story.append(PageBreak())
    return story


def comparative_dataset():
    story = []
    story.append(Paragraph("4. Comparative dataset and impact analysis table", S["h1"]))
    story.append(HRule())
    story.append(Spacer(1, 4))
    story.append(para(
        "This section presents the comparative dataset required by the brief. Table 1 records the design parameters of each study. "
        "Table 2 records the main results by domain. Table 3 is the impact analysis table, summarizing direction, magnitude, confidence and scale caveats. "
        "The tables are based on the sources in Annex A; they are not independent re-estimations."))

    story.append(Paragraph("4.1 Table 1: Pilot parameters", S["h2"]))
    rows = [
        ["Stockton SEED", "Stockton, CA; 2019-2021", "125 treated, 200 control; low-income tracts", "$500/month for 24 months; unconditional", "City funds", "RCT; 24-month follow-up"],
        ["Denver DBIP", "Denver, CO; 2022-2025", "807 adults experiencing homelessness", "$1,000/month (A); $6,500 + $500/month (B); $50/month (C); 12 months", "City/philanthropic", "RCT with active control; 24-month survey"],
        ["Minneapolis GBI", "Minneapolis, MN; 2022-2024", "200 low-income residents plus comparison", "$500/month for 24 months", "ARPA federal funds", "RCT; 24-month evaluation"],
        ["OpenResearch", "Two U.S. states; 2020-2023", "1,000 treated, 2,000 control", "$1,000/month for 3 years; control $50/month", "Philanthropic", "RCT; survey, admin and app data"],
        ["Alaska PFD", "Alaska; since 1982", "All residents", "Annual oil-funded dividend; amount varies", "Oil royalties", "Synthetic control; CPS"],
        ["Finland", "Finland; 2017-2018", "2,000 unemployed; control group", "EUR 560/month, tax-exempt, 2 years", "Government", "National RCT; register and survey"],
        ["Kenya GE", "653 villages, rural Kenya; 2017-2019", "10,500+ households; ~280,000 people", "About $1,000 nominal in three transfers", "Donor/NGO", "Village-level RCT; market and enterprise data"],
        ["Kenya UBI", "Rural Kenya; 2017-2023", "Long-term, short-term and lump-sum arms", "$22.50/month for 12 years vs 2 years; lump sum about $500", "Donor/NGO", "Cluster RCT; long-term commitment"],
        ["Iran reform", "Iran; 2010-2013", "About 60 million recipients; later 70+ million", "About $45/person/month (about $90 PPP)", "Budget deficit financed by money printing", "National reform; panel and DiD"],
        ["Ontario OBIP", "Ontario; 2017-2019", "About 4,000 low-income adults", "Three design tiers; cancelled after first payments", "Provincial", "Baseline survey; no official evaluation"],
        ["Wales care leavers", "Wales; 2025-2026", "Care leavers", "Basic income payment; annual report", "Welsh Government", "Qualitative annual evaluation"],
    ]
    story.extend(table("Table 1. Comparative dataset of pilot parameters",
                      ["Pilot", "Location and period", "Population", "Benefit and duration", "Financing", "Design"],
                      rows, [0.82, 1.05, 1.05, 1.35, 0.95, 1.18],
                      note="Sources: [1]-[18], [23]. “RCT” means randomized controlled trial; “DiD” means difference-in-differences. "
                           "The Iran row refers to the 2010 energy subsidy reform and the 2011 cash transfer program. "
                           "The Wales pilot is qualitative and not designed to estimate causal effects.",
                      caption="Table 1. Design parameters. Figures are as reported by the named sources; rounding is the author’s."))
    story.append(Spacer(1, 8))

    story.append(Paragraph("4.2 Table 2: Results by domain", S["h2"]))
    rows2 = [
        ["Stockton", "Full-time employment 28% to 40% vs 25% to 37%; +5 pp, significant, replicated", "Lower income volatility (19% vs 26%), lower mental distress, better physical functioning, greater agency", "No direct market price data", "Prepaid debit cards; small-scale city delivery"],
        ["Denver", "Group B full-time employment 24% to 37% at 10 months; A 5% to about 24%; C 26% to 21%; no significant 24-month group differences", "45% housed at 10 months; bill-paying ability roughly doubled for A and B; 60%+ could pay bills at peak, 35% post-project", "No direct price data", "Phones, data plans, intensive enrollment; $589,214 reported public service savings"],
        ["Minneapolis", "No detectable labor supply effect over 24 months; labor supply index not significantly lower", "Improved food, housing and financial security; mental health and well-being improved while payments received; attenuation at 24 months", "No direct price data", "ARPA-funded; bank/app payments; 200 participants"],
        ["OpenResearch", "Participation -4.2 pp; hours -1 to -2 per week; partners similar; non-transfer income about -$1,900/year", "Higher subjective well-being in year one, reverting later; no evidence of increased drinking or reduced effort", "No direct price data", "App/bank payments; 1,000 treated, 2,000 control"],
        ["Alaska", "No employment effect; part-time work +1.8 pp (17%); nontradable sectors more positive", "Poverty down 2.1-4.2 pp, 1990-2019, after adjusting for under-reporting", "Synthetic control: no meaningful Anchorage CPI difference; J&M find suggestive but imprecise positive effects", "Oil royalties; long-standing administrative system"],
        ["Finland", "No significant first-year employment effect; 49.64 vs 49.25 days; 43.70% vs 42.85% with any earnings; EUR 21 lower average earnings", "Better self-rated health (55% vs 46%), lower stress (17% vs 25%), higher life satisfaction (7.3 vs 6.8)", "No direct price data", "Kela delivery; tax-exempt payment"],
        ["Kenya GE", "No total labor supply change; shift from agricultural wage to non-agricultural self-employment", "Large consumption and asset gains; local multiplier 2.53 (consumption) and 2.5-2.8 (income); spillovers to non-recipients", "Minimal average price inflation; large transfer about 15% of local GDP", "Mobile money; village-level RCT; market and enterprise surveys"],
        ["Kenya UBI", "No total labor supply change; occupational shift; long-term arm saved and invested more", "Lump sum produced the largest income effect; short-term UBI the weakest; lower depression in some arms", "No direct price data in the short-term results", "Mobile money; 12-year commitment design"],
        ["Iran", "No reduction in hours or participation; positive effects for women and self-employed men; negative hours effect for ages 20-29", "Reform progressive in early phase; transfer about 28% of median per capita household income", "Inflation reached 35% in 2013; deficit about 25% financed by money printing", "National payment accounts; money-financed deficit"],
        ["Ontario", "No causal estimate; baseline 33% employed, 47% not in labor force, 70.6% unable to work due to disability", "88% reported less stress and 73% less depression in a 424-person non-random survey; 34% said income supported employment", "No direct price data", "Provincial delivery; cancelled before official evaluation"],
        ["Wales", "Self-reported, mixed: some reduced motivation, others valued time to decide; work not always attainable", "Qualitative reports of stability and agency; not a causal estimate", "No direct price data", "Welsh Government; small-scale care-leaver pilot"],
    ]
    story.extend(table("Table 2. Results by domain",
                      ["Pilot", "Labor market", "Income, health and well-being", "Prices", "Administrative / fiscal note"],
                      rows2, [0.72, 1.55, 1.62, 1.18, 1.38],
                      note="Sources: [1]-[18], [23]. “pp” means percentage points. "
                           "Where a study reports a range or a peak value, the table uses the reported figure without pooling. "
                           "The Denver public service savings figure is a program estimate, not an independent fiscal offset.",
                      caption="Table 2. Results by domain. Entries are summaries of the cited studies; they are not adjusted for differences in sample, duration or outcome definition."))
    story.append(PageBreak())
    return story


def impact_table():
    story = []
    story.append(Paragraph("4.3 Table 3: Impact analysis summary", S["h2"]))
    rows = [
        ["Employment, extensive margin", "Mostly null to slightly positive at small scale; negative in the largest pilots", "Mean +0.8 pp across 30 RCTs; -3.2 pp in the four pilots with 500+; range -18.9 to +20.0 pp", "Moderate for the range; low for a single national effect", "Pilot scale and benefit level; large pilots more negative"],
        ["Hours worked", "Small reductions where benefits are large relative to income", "OpenResearch -1 to -2 hours/week; Finland no significant difference; Alaska part-time +1.8 pp", "Moderate", "Duration, benefit/income ratio, population"],
        ["Labor force participation", "Slightly negative at high benefit levels; no detectable effect at modest levels", "OpenResearch -4.2 pp; Minneapolis no detectable effect; Finland no significant effect", "Moderate", "Selection, caregiving, disability, retirement"],
        ["Self-employment and enterprise", "Positive substitution from wage work; investment effects where payment is long-term or a lump sum", "Kenya: shift to self-employment; long-term UBI higher saving/ROSCA; lump sum largest income effect", "Moderate", "Rural context, access to credit, business environment"],
        ["Headline consumer prices", "Small in high-income pilots; minimal in large Kenyan transfers; high in money-financed Iran", "Kenya 0.1% average inflation at about 15% of local GDP; Malawi <1%; Iran 35% in 2013", "Low to moderate; price data are scarce and heterogeneous", "Transfer intensity, supply elasticity, financing, basket composition"],
        ["Local services and rents", "Potentially larger than headline inflation; rarely measured", "No direct pilot estimate; theoretical and qualitative evidence points to local supply constraints", "Low", "Housing supply, land, labor mobility, local market definition"],
        ["Administrative cost", "Low for universal payments through existing rails; higher for enrollment-intensive populations", "0.6-9.0% of program costs for targeting; 3-8% of transfer value; 0.7% budget assumption for Social Security-like administration", "Moderate", "Existing infrastructure, ID/registration, payment rail, population complexity"],
        ["Fiscal cost", "Large gross; much smaller net after tax clawbacks; financing determines inflation and incidence", "$539 bn net (2.95% GDP) for $12k/$6k; $783.7 bn net (2.67% GDP) for $16k/$8k; 6-7% GDP at 25% of median before financing", "Moderate for cost arithmetic; low for revenue behavioral responses", "Benefit level, population, tax base, treatment of existing benefits"],
        ["Poverty and income", "Positive in most studies; magnitude depends on benefit and context", "Alaska poverty -2.1 to -4.2 pp; Kenya large consumption/asset gains; Stockton and Minneapolis improved food and financial security", "Moderate to high for short run; low for long run", "Benefit level, prices, existing benefits, follow-up"],
        ["Health and well-being", "Generally positive while payments are received; attenuation after they end", "Stockton lower distress and better physical functioning; Minneapolis improved mental health; Finland better self-rated health and lower stress; Denver null at 24 months", "Moderate", "Duration, population, measurement, end-of-program effect"],
        ["Social and agency", "Positive self-reported trust, agency and reduced stigma; difficult to quantify", "Denver and Ontario qualitative reports; Stockton greater agency; Kenya lower depression", "Low to moderate", "Self-report, selection, qualitative design"],
    ]
    story.extend(table("Table 3. Impact analysis summary",
                      ["Domain", "Direction of evidence", "Typical magnitude or range", "Confidence", "Scale caveat"],
                      rows, [1.02, 1.42, 1.72, 1.02, 1.27],
                      note="Sources: [1]-[18], [23]-[25]. “RCT” means randomized controlled trial; “pp” means percentage points. "
                           "Confidence reflects the consistency and precision of the evidence, not the importance of the outcome. "
                           "The table is a summary, not a pooled estimate.",
                      caption="Table 3. Impact analysis summary. The table deliberately includes null and negative findings; a domain is not listed as “positive” unless the evidence supports that direction."))
    story.append(Spacer(1, 8))
    story.append(callout(
        "How to read Table 3: the strongest evidence is for short-run improvements in financial stability and well-being, "
        "and for small labor supply effects at modest benefit levels. "
        "The weakest evidence is for national-scale labor supply, local rents and long-run fiscal sustainability. "
        "Those are the questions that a scaled, well-financed evaluation should answer."))
    story.append(PageBreak())
    return story
