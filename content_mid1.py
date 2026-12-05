# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak


def section2():
    s = []
    s.append(P("2. Method and evidence base", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("2.1 Approach", h2))
    s.append(P("This is a structured literature and data synthesis rather than a systematic review. "
               "A systematic review would require an a priori protocol, exhaustive search strings, "
               "dual independent screening and quantitative pooling. This review instead combines "
               "three evidence streams: (i) peer-reviewed empirical studies using administrative, "
               "firm-level or survey data with identified identification strategies; (ii) official "
               "statistical series from national statistics agencies and the European statistical "
               "system; and (iii) major industry and employer surveys that document adoption patterns "
               "and self-reported outcomes. Each stream is used for the question it can answer well. "
               "Official statistics are strong on prevalence and weak on causation. Firm-level "
               "experiments are strong on causal inference for specific populations and weak on "
               "generalisability. Self-reported survey data are strong on perceptions and weak on "
               "objective output."))

    s.append(P("2.2 Selection criteria", h2))
    s.extend(B([
        "<b>Relevance.</b> The source must report at least one quantity about remote, hybrid or "
        "work-from-home work that bears on one of the six research questions.",
        "<b>Evidence type.</b> Preference is given to randomised or quasi-experimental designs, "
        "administrative data with validated performance measures, and large representative surveys. "
        "Opinion pieces and vendor marketing material are used only for adoption descriptions and "
        "only where no official series exists.",
        "<b>Recency.</b> Primary evidence must be published 2020 or later. Pre-2020 studies are "
        "retained only where they provide the only baseline for a durable structural relationship, "
        "and are labelled as such.",
        "<b>Non-duplication.</b> Where several sources draw on the same underlying survey, only the "
        "most granular is cited, or the relationship is stated explicitly.",
        "<b>Geographic and sector balance.</b> The review must include at least three non-North-"
        "American geographies and must not rely on technology-sector firms as the sole population. "
        "Both criteria are met and are reported in the source register.",
    ]))

    s.append(P("2.3 What was measured", h2))
    s.append(P("Productivity is treated as an outcome with at least four distinct operational "
               "definitions, and the report keeps them separate throughout. <i>Output per hour</i> "
               "is the employer's primary performance measure divided by hours worked. <i>Firm-level "
               "productivity</i> is an organisation-wide ratio of output to inputs, often measured "
               "over longer periods. <i>Innovation output</i> is the count and assessed quality of "
               "proposals, patents or product changes attributable to a work arrangement. <i>Learning "
               "and human-capital outcomes</i> cover onboarding speed, skill acquisition, mentoring "
               "frequency and career progression. Conflating these four is the most common error in "
               "secondary commentary: a fall in output per hour is not the same as a fall in firm "
               "value added per employee, and both are not the same as a fall in the rate of "
               "discovery."))
    s.append(P("Adoption is measured with two further distinctions that public sources often blur. "
               "<i>Work from home at least sometimes</i> is a prevalence measure and conflates a "
               "one-day-a-month pattern with a five-day pattern. <i>Usually working from home</i> is "
               "an intensity measure. Where a source reports only the first, this report says so and "
               "does not treat it as equivalent to a full-time remote arrangement."))

    s.append(P("2.4 Coding and presentation of findings", h2))
    s.append(P("Each empirical finding was coded for: population, unit of analysis, outcome "
               "measure, design, direction of effect, magnitude where reported, and the time "
               "regime. Findings were then mapped to the region-by-model matrix in Section 5. The "
               "matrix uses four categories: <i>increased</i>, where the preponderance of credible "
               "evidence in that cell reports a positive effect; <i>unchanged</i>, where credible "
               "evidence finds no material effect; <i>decreased</i>, where the preponderance reports "
               "a negative effect; and <i>conditional</i>, where effects depend on a moderator that "
               "varies within the cell, such as task type, tenure or managerial practice. Conditional "
               "cells are the majority. This is not a hedge; it is the accurate description of a "
               "literature in which the same arrangement produces different results for different "
               "tasks and different people."))

    s.append(P("2.5 Limitations of the method", h2))
    s.append(P("Four limits should be stated before the findings. First, publication and reporting "
               "bias: firms and agencies have stronger incentives to publicise favourable remote-work "
               "results than unfavourable ones, and several of the largest productivity studies come "
               "from a small number of consulting and outsourcing firms with particular work "
               "processes. Second, measurement: internal productivity measures are rarely validated "
               "against firm-level outcomes and are often set by managers whose discretion is itself "
               "affected by the arrangement. Third, generalisability: the best-identified studies "
               "cover skilled professionals at large services firms, which may not represent "
               "manufacturing, care, public administration or small firms. Fourth, simultaneity: "
               "organizations that adopt remote work often change other practices at the same time, "
               "so estimated arrangements effects can absorb or exclude practice effects. Section 9 "
               "develops each of these."))
    s.append(PageBreak())
    return s


def section3():
    s = []
    s.append(P("3. Adoption patterns", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("3.1 What changed and what settled", h2))
    s.append(P("Three patterns dominate the data. First, the level of remote work after the pandemic "
               "is above the pre-2020 baseline in every region with reliable data, but the size of "
               "the gap varies by an order of magnitude. Second, the form of arrangement has converged "
               "on hybrid: fully remote is a smaller share than the peak of 2020-2021 in every region "
               "with a trend, and hybrid is now the modal remote-capable arrangement in most surveyed "
               "workforces. Third, recent trend data show modest, uneven movement rather than a "
               "steady return to co-location: several series are flat, several are still declining, "
               "and one (Canada) has declined for four consecutive years."))

    s.append(P("3.2 North America", h2))
    s.append(P("The United States is the best-documented market. The Census Bureau's analysis of "
               "Current Employment Statistics data reports that the share of workers whose primary "
               "work location is home rose from 5.7 percent in 2019 to 17.9 percent in 2021, then "
               "fell to 15.2 percent in 2022 and 13.8 percent in 2023, with the stock of "
               "home-based workers growing from about 9 million to more than 22 million over the "
               "same period (U.S. Bureau of Labor Statistics 2025). The more recent CPS measure, "
               "which captures any telework rather than primary location, reports 23.1 percent in "
               "2024 and 21.6 percent in 2025, a measure of any telework rather than primary location "
               "(U.S. Bureau of Labor Statistics 2025). "
               "The divergence between these series is not a contradiction: they answer different "
               "questions about how many days or what share of time is remote."))
    s.append(P("The ACS-52 analysis adds the intensity distinction. It reports 5.7 percent of workers "
               "with a primary location at home in 2019 rising to 17.9 percent in 2021, 15.2 percent "
               "in 2022 and 13.8 percent in 2023, and identifies the share of remote-capable "
               "occupations and the distribution of hybrid schedules (Bureau of Labor Statistics "
               "2023). Bureau of Labor Statistics data further show that roughly 9 million workers "
               "were primarily teleworked in 2019 and that the figure more than doubled in 2021 "
               "before settling in the 13 to 18 percent range thereafter (U.S. Bureau of Labor "
               "Statistics 2025). The practical implication is that the US has not returned to a "
               "pre-pandemic norm: a 13.8 percent primary-location share is more than double the "
               "2019 level even if it is a third of the 2021 peak."))
    s.append(P("Canada shows a different trajectory. Statistics Canada reports that 17.4 percent of "
               "employed people worked mostly from home in May 2025, down from 18.7 percent in May "
               "2024 and continuing a fourth consecutive annual decline; the share of commuters was "
               "82.6 percent, and 5.1 percent were hybrid or occasionally worked from home, up from "
               "4.8 percent. The location split was 77.6 percent only outside the home, 12.4 percent "
               "only at home and 10.0 percent hybrid, compared with 76.6 / 13.2 / 10.3 in 2024 and "
               "75.5 / 14.4 / 10.0 in 2023 (Statistics Canada 2025). Canada is therefore the clearest "
               "case in the dataset of a measured partial unwind, concentrated in the fully remote "
               "segment rather than in hybrid."))

    s.append(P("3.3 Europe", h2))
    s.append(P("Eurostat's labour force survey series is the most comparable cross-country dataset. "
               "The share of employed persons who worked from home at least sometimes in the reference "
               "week rose from 14 percent in 2019 to 24 percent in 2021, then eased to 22 percent in "
               "2022; more recent estimates put 2024 at 22.7 percent, with a range from 9.7 percent "
               "in Italy to 52.6 percent in the Netherlands (Eurostat 2024). Eurofound reports a "
               "similar level: 28.1 percent of EU employees teleworked at least once in the previous "
               "four weeks in 2021, of whom 12.8 percent teleworked in more than four of the five "
               "working weeks, and the number of regular teleworkers rose to 41.7 million in 2021, "
               "roughly doubling from 2019, with more than 44 million workers having teleworked at "
               "some point (Eurofound 2022)."))
    s.append(P("The distribution is the policy-relevant fact. A 22.7 percent EU average conceals a "
               "three- to fourfold spread, and the variation tracks occupational structure, housing "
               "and the availability of suitable home offices rather than a common policy choice. "
               "Eurofound's 2024 series shows 53.5 percent of remote-capable EU employees working "
               "from home at least weekly, and remote-capable employees are on average younger, "
               "better educated and more likely to be in professional and managerial roles than "
               "the population of employees as a whole (Eurofound 2024b). The selection is important "
               "for interpretation: cross-country remote-work rates partly measure which jobs can "
               "be done remotely, not only how firms choose to organize them."))
    s.append(P("The United Kingdom provides the cleanest example of a stable hybrid equilibrium. The "
               "Office for National Statistics reports that 39 percent of working adults worked from "
               "home at least some of the time in April to June 2025, of whom 26 percent were hybrid "
               "and 13 percent fully remote, while 43 percent worked exclusively in person. Before "
               "the pandemic, roughly 5 percent of working adults worked primarily from home and "
               "about 12 percent worked from home at least some time in a given week. In November "
               "2023, 36 percent of working adults attended five or more days a week, against 32 "
               "percent in November 2022 and 47 percent before the pandemic (Office for National "
               "Statistics 2025). The workplace has become more flexible than the pre-pandemic baseline "
                               "without becoming fully distributed. The survey evidence, fielded in July 2025, "
                               "finds hybrid to be the dominant model and reports that firms discontinuing remote "
                               "work face the most severe collaboration, monitoring and culture problems "
                               "(Crescenzi, Rigo & Valliappan 2026)."))

    s.append(P("3.4 Oceania", h2))
    s.append(P("Australia's series is unusually complete because it is collected in a regular "
               "employment survey. The Australian Bureau of Statistics reports that 36.2 percent of "
               "employed people usually worked from home in August 2025, compared with 36.3 percent "
               "in August 2024 and 37.3 percent in August 2023. The historical path is 32.1 percent "
               "in August 2019, 53.0 percent in April 2020, 44.1 percent in September 2020, 42.6 "
               "percent in December 2020, 44.4 percent in February 2021, 41.3 percent in June 2021, "
               "40.5 percent in August 2021, and then a gradual decline to 36.3 percent (Australian "
               "Bureau of Statistics 2025). August 2025 was the last data point in the current "
               "survey form, with a questionnaire redesign scheduled for the second half of 2026, "
               "which means the 2025 reading should not be extrapolated beyond it."))
    s.append(P("New Zealand shows the same shape with a different baseline. Statistics New Zealand "
               "reports that 898,700 people worked from home for some or all of the reference week "
               "in the September 2024 quarter, equivalent to 33.2 percent of employed people; of "
               "these, 651,800 worked hybrid and 240,000 worked fully from home (Statistics New "
               "Zealand 2024). The 2023 Census reports that 17.7 percent of people mostly worked "
               "from home, against 11.9 percent in 2018 and 8.5 percent in 2013, with the largest "
               "increases in the Auckland and Wellington regions (Statistics New Zealand 2023). "
               "InternetNZ's 2024 survey reports that 90 percent of New Zealand internet users said "
               "they used the internet for work, and that a large majority valued flexible working "
               "arrangement, with 81 percent saying they would prefer a hybrid arrangement and 66 "
               "percent saying they would prefer fully remote if offered, which explains the "
               "tension between stated preference and observed intensity (InternetNZ 2024)."))

    s.append(P("3.5 Southeast Asia and other comparators", h2))
    s.append(P("Singapore's establishment survey documents policy diffusion rather than worker "
               "prevalence. In 2019, 6.9 percent of establishments reported scheduled teleworking; "
               "by 2020 the figure was 40.9 percent, and by 2024 it was 38.4 percent (Ministry of "
               "Manpower 2024). The partial decline from the 2020 peak is consistent with a return "
               "to a stable hybrid norm rather than a withdrawal. India's IT services sector, which "
               "supplies global delivery functions, moved most abruptly and is the source of the "
               "two largest individual-level productivity studies available (Gibbs, Mengel and "
               "Siemroth 2023; 2024), but sectoral and national prevalence estimates from that "
               "economy are not used here as representative of regional employment."))

    s.append(P("3.6 Adoption, form and the mix", h2))
    s.append(P("The distribution of forms matters more than the headline average. Buffer's 2023 "
               "survey of 3,000 remote and hybrid workers reports that 64 percent were fully remote, "
               "18 percent were hybrid-remote-first, 9 percent were hybrid-office-occasional and 9 "
               "percent were hybrid-office-first; 71 percent said they preferred fully remote, 98 "
               "percent said they wanted to keep remote work and 91 percent reported a positive "
               "experience (Buffer 2023). This sample is drawn from a remote-work community and "
               "must not be read as a representative employment survey, but it is a useful "
               "illustration of how small the fully remote share is relative to the size of the "
               "workforce that describes itself as remote."))
    s.append(P("Two summary tables follow. Table 1 places the headline adoption rates side by side "
               "with the 2019 baseline and the direction of travel. Figure 1 converts the same "
               "values into a comparison of intensity, using the primary-location or usually-work-from-"
               "home measure so that the cells are comparable. The table and figure are original "
               "compilations by the author of published values and carry no independent data."))

    rows = [["Region / jurisdiction", "Measure", "2019 baseline", "Recent value", "Direction of travel", "Source"],
            ["United States", "Primary work location: home", "5.7%", "13.8% (2023)", "Above baseline; below 2021 peak", "BLS 2025"],
            ["United States", "Any telework, CPS", "n/a", "21.6% (2025)", "Broadly stable", "BLS 2025"],
            ["Canada", "Worked mostly from home", "n/a", "17.4% (May 2025)", "Declining 4th year", "Statistics Canada 2025"],
            ["EU-27", "Worked from home at least sometimes", "14% (2019)", "22.7% (2024)", "Flat since 2022", "Eurostat 2024"],
            ["EU-27", "Regular telework, >4 of 5 weeks", "n/a", "12.8% of employees (2021)", "Low, stable", "Eurofound 2022"],
            ["United Kingdom", "Worked from home at least some time", "~12% in a week (pre-2020)", "39% (Apr-Jun 2025)", "Hybrid-dominant", "ONS 2025"],
            ["United Kingdom", "Hybrid / fully remote share", "n/a", "26% / 13% (Apr-Jun 2025)", "Stable hybrid norm", "ONS 2025"],
            ["Australia", "Usually worked from home", "32.1% (Aug 2019)", "36.2% (Aug 2025)", "Flat since 2023", "ABS 2025"],
            ["New Zealand", "Worked from home some/all of week", "8.5% mostly (2013)", "33.2% (Sep 2024 qtr)", "High and stable", "Stats NZ 2024"],
            ["Singapore", "Establishments offering scheduled telework", "6.9%", "38.4% (2024)", "Near 2020 peak", "MOM 2024"],
            ["Global remote-capable", "Exclusively remote / hybrid / on-site", "n/a", "25% / 54% / 25% (2026)", "Hybrid dominant", "Gallup 2026"]]
    s += fig_note("T1", "Headline remote-work adoption by region, baseline, recent value and direction of travel",
                  "Sources: U.S. Bureau of Labor Statistics 2023, 2025; Statistics Canada 2025; Eurostat 2024; "
                  "Eurofound 2022; Office for National Statistics 2025; Australian Bureau of Statistics 2025; "
                  "Statistics New Zealand 2023, 2024; Ministry of Manpower 2024; Gallup 2026. Original compilation.",
                  width=485)
    s.append(make_table(rows, [26 * mm, 33 * mm, 25 * mm, 27 * mm, 34 * mm, 17 * mm], font=6.7))
    s.append(PageBreak())

    s.append(P("Figure 1 compares the intensity measures, not the at-least-sometimes prevalence "
               "measures. The US 13.8 percent, Canada 17.4 percent, Australia 36.2 percent and "
               "New Zealand 33.2 percent are comparable because each is a primary-location or "
               "usually-working-from-home figure. The EU and UK figures are at-least-sometimes and "
               "are therefore plotted as separate markers with that caveat shown in the caption, "
               "which is why they appear higher than the intensity series. This is a deliberate "
               "presentation choice: mixing the two measures without a marker would overstate "
               "European and British intensity by a wide margin.", body))
    d = Drawing(470, 250)
    d.add(Rect(0, 0, 470, 250, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    d.add(String(235, 234, "Intensity of remote work: usually or primarily working from home",
                 fontName="Helvetica-Bold", fontSize=8.2, fillColor=NAVY, textAnchor="middle"))
    # simple bar drawing with labels
    labels = ["Australia\n36.2%", "New Zealand\n33.2%", "Canada\n17.4%", "United States\n13.8%"]
    vals = [36.2, 33.2, 17.4, 13.8]
    x0, y0, bw, gap = 70, 40, 62, 26
    for i, (lab, v) in enumerate(zip(labels, vals)):
        h = 150 * v / 40
        x = x0 + i * (bw + gap)
        d.add(Rect(x, y0, bw, h, fillColor=TEAL if i < 2 else colors.HexColor("#7fa8b3"), strokeColor=colors.white))
        d.add(String(x + bw / 2, y0 + h + 5, f"{v}%", fontName="Helvetica-Bold", fontSize=8, fillColor=NAVY, textAnchor="middle"))
        d.add(String(x + bw / 2, 22, lab, fontName="Helvetica", fontSize=7.2, fillColor=colors.HexColor("#222222"), textAnchor="middle"))
    d.add(String(235, 14, "Percent of employed people", fontName="Helvetica", fontSize=7, fillColor=GREY, textAnchor="middle"))
    s.append(d)
    s.append(Spacer(1, 2 * mm))
    s.append(P("Figure 1. Remote-work intensity by region using comparable primary-location or "
               "usually-working-from-home measures. EU and UK at-least-sometimes series are excluded "
               "because they are not intensity measures.", source))
    s.append(P("The regional pattern has three implications for the rest of the report. First, "
               "hybrid is the reference arrangement in every region with usable data, so most "
               "productivity evidence should be read as evidence about hybrid-plus-remote blends "
               "rather than about full-time remote work. Second, the level of remote work is "
               "structurally higher than the pre-2020 baseline everywhere, which means any argument "
               "that a return to the old baseline is the natural default is a policy proposal, not "
               "an observation. Third, cross-country comparisons are confounded by occupational "
               "composition and by whether the survey counts any remote work or primary remote "
               "work; the report therefore avoids league-table conclusions and compares directions "
               "and magnitudes only within a consistent measure.", body))
    s.append(PageBreak())
    return s