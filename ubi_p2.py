# -*- coding: utf-8 -*-
"""Part 2: Alaska, Finland, Kenya, Iran, Ontario, Wales and synthesis."""

from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle

from rpt_base import S, NAVY, AMBER, INK, MUTED, RULE, LIGHT, LIGHT2, PALE_AMBER, WHITE, FONT, FONT_B
from ubi_helpers import h1, h2, h3, para, bullets, callout, kpi_strip, table, spacer


def pilot_alaska():
    story = []
    story.append(Paragraph("2.5 Alaska: the Permanent Fund Dividend", S["h2"]))
    story.append(para(
        "Alaska is the only large, permanent, universal cash transfer with a long fiscal history. "
        "Since 1982, every resident has received an annual dividend from the Alaska Permanent Fund, which is financed by oil royalties. "
        "The amount varies with fund earnings and the political formula, and has recently ranged from roughly $1,000 to more than $2,000 per person. "
        "The program is universal, permanent and predictable, which makes it a natural experiment for the long-run effects of unconditional cash."))
    story.append(para(
        "Jones and Marinescu (2022a) use the Current Population Survey and a synthetic control method to estimate the dividend’s labor market effects. "
        "They find no effect on employment, and an increase of 1.8 percentage points in the share of Alaskans working part-time jobs, equivalent to a 17 percent increase. "
        "Labor force participation and hours worked are qualitatively consistent with the primary result. "
        "The calibration suggests that the empirical pattern is consistent with cash stimulating the local economy, a general-equilibrium effect, "
        "with nontradable sectors showing a more positive employment response than tradable sectors [7]."))
    story.append(para(
        "This is an important result for the UBI debate because it covers a large, permanent, universal transfer rather than a temporary pilot. "
        "It does not show that cash has no labor supply effect; it shows that the effect is concentrated on the intensive margin, especially part-time work, "
        "and is too small to detect as a change in aggregate employment. "
        "It also shows that the composition of work can change even when the extensive margin does not: part-time work rose while full-time and aggregate employment did not fall."))
    story.append(para(
        "The price evidence is less clean. Jones and Marinescu (2022b) use a synthetic control method to study Alaska’s consumer prices and inflation. "
        "They find that the method does not produce a good control group, likely because of unusual inflation dynamics around 1982. "
        "There is suggestive evidence of positive inflation and price effects, but the estimates are imprecise and typically not statistically significant [8]. "
        "Broshy (2020) uses a synthetic control to compare the Anchorage metropolitan area with other U.S. metropolitan areas and finds no meaningful difference in consumer prices after the dividend began [9]. "
        "The two studies differ in sample, outcome and control construction, and both are limited by Alaska’s unique resource economy and demographic composition."))
    story.append(para(
        "Berman (2024) estimates that the dividend reduced poverty by 2.1 to 4.2 percentage points between 1990 and 2019, after adjusting for under-reporting of children’s dividend income in official statistics. "
        "The poverty-ameliorating effect has weakened since 2000 as the real value of the dividend has declined. "
        "Taken together, the Alaska evidence supports three conclusions: a permanent universal dividend can coexist with stable aggregate employment; "
        "it can increase part-time work and self-employment or business activity; and it can reduce poverty. "
        "It does not settle the question of local inflation, because Alaska’s oil economy, high cost of living and unique tax structure make it an outlier."))
    return story


def pilot_finland():
    story = []
    story.append(Paragraph("2.6 Finland: the national basic income experiment, 2017-2018", S["h2"]))
    story.append(para(
        "Finland ran a national randomized basic income experiment from January 2017 to December 2018. "
        "It selected 2,000 unemployed people at random and gave them a tax-exempt monthly payment of 560 euros, regardless of other income or job-search activity. "
        "A control group of unemployed people was not selected. The experiment was designed to test whether a basic income could simplify the social security system "
        "and improve recipients’ well-being and employment prospects [15][16]."))
    story.append(para(
        "The first-year preliminary results found no significant employment effect. "
        "Recipients were employed for an average of 49.64 days in 2017, against 49.25 days for the control group, a difference of about half a day. "
        "The share with earnings or self-employment income was 43.70 percent versus 42.85 percent, about one percentage point higher. "
        "Average earnings and self-employment income were 21 euros lower for recipients than controls (4,230 versus 4,251 euros). "
        "The conclusion was that the basic income did not improve or worsen labor market outcomes in the first year [15]."))
    story.append(para(
        "The survey results were more positive. At the end of the experiment, 55 percent of recipients described their health as good or very good, against 46 percent of controls; "
        "17 percent reported a quite high or very high degree of stress, against 25 percent. "
        "Life satisfaction averaged 7.3 on a 10-point scale for recipients versus 6.8 for controls. "
        "Recipients were more confident about their future and their ability to influence society, reported less difficulty concentrating and fewer health problems, "
        "and were more likely to say that a basic income would make it easier to accept a job or start a business [15]."))
    story.append(para(
        "The final evaluation, published in stages, confirmed that employment effects were small and inconsistent across windows, "
        "and noted that the introduction of a stricter activation model in 2018 affected both groups and complicated interpretation. "
        "The authors emphasize that the experiment was exceptional because participation was not voluntary, which strengthens the causal interpretation relative to voluntary pilots. "
        "It was also limited to unemployed people, paid a modest benefit, and lasted only two years [16]."))
    story.append(para(
        "Finland is outside the brief’s six-year window but remains foundational because it is the closest thing to a national, randomized, unconditional cash experiment in a high-income country. "
        "Its null employment result and positive well-being results are a useful counterpoint to the more optimistic U.S. pilots. "
        "They suggest that a modest unconditional payment to unemployed people may improve security and health without creating a large work incentive loss, "
        "but they do not show what would happen to employed workers, to a much larger benefit, or to a national tax-financed program."))
    return story


def pilot_kenya():
    story = []
    story.append(Paragraph("2.7 Kenya: general-equilibrium evidence from large cash transfers", S["h2"]))
    story.append(para(
        "The Kenya studies are the most important source of evidence on what happens when a large cash transfer changes demand in a local economy. "
        "Egger, Haushofer, Miguel, Niehaus and Walker (2022) conducted a randomized controlled trial in 653 villages in rural Kenya with a population of about 280,000 people. "
        "More than 10,500 poor households received a one-time transfer worth roughly $1,000 nominal (three transfers totaling about KES 87,000, or $1,871 in purchasing power parity). "
        "The implied fiscal shock was about 15 percent of local GDP, unusually large for a cash transfer study. "
        "The design also randomized the intensity of transfers across sublocations, which allows separate identification of local general-equilibrium effects [10]."))
    story.append(para(
        "The results show large positive local economic effects. The estimated local fiscal multiplier is 2.53 using consumption data and approximately 2.5 to 2.8 using income data. "
        "Both estimates reject the hypothesis that the multiplier is less than or equal to one with 90 percent confidence. "
        "There are large positive spillovers to non-recipient households and firms, and minimal average price inflation. "
        "The authors interpret the results as evidence that cash transfers can stimulate local economies when recipients spend locally and local supply can expand [10]."))
    story.append(para(
        "A second Kenyan study, by Banerjee, Faye, Krueger, Niehaus and Suri (2023), compares a 12-year UBI of $22.50 per month, "
        "a two-year UBI of the same amount, and a lump-sum payment of about $500. "
        "The study finds that labor supply did not change overall, but shifted out of wage employment and into self-employment. "
        "There was a significant reduction in hours of wage work, all in agriculture, and a slightly larger increase in non-agricultural self-employed work. "
        "The long-term UBI encouraged saving and investment, with much higher rotating savings and credit association participation; "
        "the short-term UBI was the least effective design, while the lump sum produced the largest income effect. "
        "The authors conclude that there is no evidence of UBI promoting laziness, but substantial effects on occupational choice [11]."))
    story.append(para(
        "A 2025 GiveDirectly study updates the general-equilibrium evidence. "
        "It followed more than 280,000 people and 11,000 businesses across 653 Kenyan villages. "
        "A one-time $1,000 transfer to 10,500 households generated about 2.5 times its value in new economic activity by the end of two years. "
        "Business revenue rose by 65 percent, and about 80 percent of recipient spending stayed within local markets. "
        "Average price inflation was 0.1 percent, measured across 61 local markets, more than 70 everyday goods and more than 320,000 price quotes; "
        "even during the largest transfer periods, price effects were less than 1 percent and were precisely estimated across goods categories. "
        "Non-recipients also gained: within a year, they spent about $335 more per year and earned about $225 more per year than comparable non-recipients in control villages [12]."))
    story.append(para(
        "The same source describes a Malawi pilot in which more than $52 million was given to 85,000 adults across a sub-district, roughly one year of local GDP. "
        "Prices rose by less than 1 percent, and most families exited extreme poverty. "
        "Together, the Kenyan and Malawi evidence suggests that large localized transfers can be strongly expansionary without producing headline inflation, "
        "provided that local supply can respond and that the price basket includes goods with elastic supply. "
        "The evidence also shows that delivery design matters: a lump sum or a long-term commitment can produce more investment and saving than short monthly tranches, "
        "even when the total cash received to date is similar."))
    story.append(para(
        "These studies are working papers and program reports rather than peer-reviewed journal articles, and they focus on very poor rural populations. "
        "The 15 percent of local GDP shock is far larger than any city pilot. "
        "That makes the Kenya evidence unusually informative about general-equilibrium mechanisms, but also limits its external validity to high-transfer-intensity settings."))
    return story


def pilot_iran():
    story = []
    story.append(Paragraph("2.8 Iran: the 2010 subsidy reform and the price effect of financing", S["h2"]))
    story.append(para(
        "Iran’s 2010 energy subsidy reform is the clearest natural experiment linking a large cash transfer to inflation. "
        "In December 2010, the government raised energy prices by factors ranging from two to nine and began monthly cash transfers of about $45 per person, "
        "or about $90 in purchasing power parity, to roughly 60 million people. "
        "The reform was intended to compensate households for higher energy prices and to shift from subsidized energy to cash."))
    story.append(para(
        "The fiscal design mattered more than the transfer design. The program ran a deficit of about 25 percent of expenditure, financed by printing money. "
        "Inflation rose sharply, reaching 35 percent in 2013, and the rial collapsed in 2012. "
        "The erosion of the transfer’s real value eroded public support, and parliament subsequently froze further price adjustments. "
        "Salehi-Isfahani argues that the reform’s early phase was progressive and that the cash transfers helped households cope, "
        "but that money-financed deficits, not the cash transfer itself, drove the inflation [13]."))
    story.append(para(
        "The labor supply evidence is also informative. Salehi-Isfahani and Mostafavi-Dehzooei (2018) study the national cash transfer program, "
        "which began in 2011 and covered more than 70 million people, amounting to about 28 percent of median per capita household income. "
        "Using panel data and exogenous variation in the timing and intensity of transfers, they find no evidence that cash transfers reduced labor supply in terms of hours worked or labor force participation. "
        "To the contrary, they find positive effects on the labor supply of women and self-employed men. "
        "The only notable negative result is for workers aged 20-29, who have weak ties to the labor market, where hours worked fell. "
        "The overall conclusion is that the program did not affect labor supply in any appreciable way [14]."))
    story.append(para(
        "The Iranian case is therefore a caution about conflating three different things: the transfer, the financing and the price level. "
        "A large, well-targeted cash transfer can be labor-supply neutral or even positive. "
        "A large, money-financed transfer can generate high inflation and currency depreciation, which erodes the real value of the transfer and shifts income to holders of foreign assets. "
        "For UBI design, the lesson is that the financing mechanism is a macroeconomic variable, not a technical detail."))
    return story


def pilot_ontario():
    story = []
    story.append(Paragraph("2.9 Ontario, Canada: the cancelled basic income pilot", S["h2"]))
    story.append(para(
        "The Ontario Basic Income Pilot was launched in 2017 with about 4,000 low-income adults in Hamilton, Brantford, Lindsay and Thunder Bay. "
        "It used three design tiers: a basic income, a simplified social assistance replacement and a self-employed component. "
        "The program was cancelled in July 2018, only months after the first payments, and the final payments were made in March 2019. "
        "The provincial government cancelled the official evaluation, so there is no credible causal outcome evidence [17]."))
    story.append(para(
        "The baseline survey, released after cancellation, describes a population with severe material need. "
        "At baseline, 33 percent of respondents were employed, 20 percent were unemployed and 47 percent were not in the labor force. "
        "A large share reported disabilities: 70.6 percent said they were unable to work because of a disability. "
        "Only 18.2 percent were food secure, while 53.1 percent reported severe food insecurity. "
        "Shelter costs exceeded 57 percent of monthly income for many respondents, 49.6 percent said housing was severely unaffordable, "
        "and in Hamilton about 40 percent reported severe psychological distress [17]."))
    story.append(para(
        "A non-random survey of 424 participants, reported by Basic Income Canada Network after cancellation, found that 88 percent reported less stress, "
        "73 percent reported less depression, and 34 percent said the basic income supported employment by enabling transportation, childcare or business development. "
        "But 80 percent said they expected previous problems to return, and 61 percent said they had to cancel or change future plans when the pilot ended [17]."))
    story.append(para(
        "The Ontario case is important for three reasons. First, it shows that a pilot can be cancelled before it produces causal evidence, "
        "which is itself a policy risk for any future program. Second, the baseline data show why a target population may have high employment limitations: "
        "a large share had disabilities, and the program was not designed as a general labor-supply experiment. "
        "Third, the participant survey shows the value of unconditional cash for stress, depression and agency, but it is not a counterfactual and cannot be used to estimate effects."))
    story.append(para(
        "The absence of results is a finding. It means that claims about Ontario’s labor market effects should be treated as unsupported. "
        "It also highlights the importance of pre-registration, baseline measurement and a commitment to evaluation before a pilot begins."))
    return story


def pilot_wales():
    story = []
    story.append(Paragraph("2.10 Wales: basic income for care leavers, 2025-2026", S["h2"]))
    story.append(para(
        "The Welsh Government has run a basic income pilot for care leavers, with annual evaluation reports through 2025-2026. "
        "The pilot targets a specific population with a history of state care, who often face housing instability, disrupted education and weak labor market connections. "
        "The 2025-2026 annual report reports self-reported effects that are varied: some participants described the payment as giving them space to decide what to do rather than taking the first available job; "
        "others described reduced motivation to engage in work while receiving the basic income. "
        "Many young people said work itself was not always attainable or reliable, and that the few available jobs were precarious [18]."))
    story.append(para(
        "The Welsh evidence is qualitative and small-scale, and it is not designed to estimate labor supply effects. "
        "Its value is that it captures the experience of a population for whom the standard UBI-versus-work framing is incomplete: "
        "the binding constraints may be housing, health, care responsibilities and the availability of stable jobs, not the marginal reward for an additional hour."))
    story.append(para(
        "It also illustrates a design lesson: a basic income for a specific vulnerable group may be better understood as an income support and stabilization tool "
        "than as a universal labor-market intervention. "
        "The evaluation’s mixed self-reports are consistent with the broader literature: cash can reduce stress and increase agency, "
        "but it cannot by itself overcome structural barriers such as rising housing costs, weak health systems and a thin labor market."))
    return story


def pilot_synthesis():
    story = []
    story.append(Paragraph("2.11 Synthesis: patterns, contradictions and evidence gaps", S["h2"]))
    story.append(para(
        "The studies cluster into three design families. The first is the localized, time-limited pilot: Stockton, Denver, Minneapolis, the OpenResearch study, Ontario and Wales. "
        "These tests are internally valid for a specific population and period, but they are small, short and often funded by one-off money. "
        "The second is the permanent universal program: Alaska. It provides long-run evidence but cannot be randomized and is confounded by oil revenues, demographics and policy change. "
        "The third is the general-equilibrium cash transfer at scale: Kenya and Iran. These studies vary local demand strongly and can estimate multiplier and price effects, "
        "but they are not UBI proposals and often involve transfers that replace subsidies or are funded by donors."))
    story.append(para(
        "Four patterns are consistent across the evidence. First, recipients use unconditional cash for basic needs, debt, housing, transportation, education and caregiving. "
        "Second, income volatility and financial stress fall, and perceived well-being improves in most studies. "
        "Third, labor supply effects are usually small at modest benefit levels; large benefits and large programs show more negative employment effects, "
        "but the evidence is sensitive to scale, duration and population. "
        "Fourth, price effects are small for goods with elastic supply and large transfers, and potentially larger for inelastic local services and housing, "
        "especially when financing is deficit-based."))
    story.append(para(
        "The contradictions are as informative as the patterns. "
        "Stockton found a significant positive employment effect; Minneapolis found no detectable effect; Denver found no significant 24-month difference in financial well-being; "
        "the OpenResearch study found a 4.2-point participation fall; Alaska found no employment effect but a 1.8-point part-time increase; "
        "Finland found no first-year employment effect; and Kenya found no total labor supply change but a shift from wage to self-employment. "
        "These differences reflect benefit size, recipient population, duration, comparison group, labor market context and outcome definition. "
        "They do not support a single coefficient for “a UBI.”"))
    story.append(para(
        "The biggest evidence gaps are: no national randomized UBI experiment; no local price study with the precision of the Kenyan market data for a high-income country; "
        "few pilots longer than three years; few studies that measure rents, local services and owner-occupied housing costs separately; "
        "and limited evidence on long-run effects after payments end. "
        "Publication bias may favor positive well-being results and significant employment findings, although the AEI meta-analysis includes many null and negative results [23]. "
        "The result is a literature that is good for mechanism and direction, weaker for precise magnitude at scale."))
    story.append(PageBreak())
    return story
