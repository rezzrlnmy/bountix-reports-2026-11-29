# -*- coding: utf-8 -*-
"""3.5-3.7, Section 4 comparative synthesis, Section 5 discussion (condensed)."""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors


def P(text, style):
    return Paragraph(text, style)


def table(data, widths, font=7.2):
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", font),
        ("FONT", (0, 1), (-1, -1), "Helvetica", font),
        ("LEADING", (0, 0), (-1, -1), font + 1.7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f6f9")]),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b9c2cc")),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def build(styles):
    body = styles["body"]
    small = styles["small"]
    story = []

    # ------------------------------------------------------------ 3.5 sector
    story.append(Paragraph("3.5 Sector-level differences", styles["h2"]))
    story.append(Paragraph(
        "Sector is the most over-used explanation for success or failure and the least well evidenced. "
        "Trials are not designed to compare sectors: organisations volunteer when their work is divisible "
        "into fewer days, and the evaluation samples participants. The table separates measured evidence "
        "from plausible inference; entries marked &ldquo;thin&rdquo; are not estimates of effect.",
        body))
    story.append(Paragraph(
        "<b>Technology and IT.</b> Microsoft Japan&rsquo;s 2019 summer pilot covered 2,300 regular office "
        "workers who took five consecutive Fridays off with pay. Sales per employee rose 39.9% against "
        "August 2018, printing fell 58.7%, electricity fell 23.1%, and 92.1% of respondents said they liked "
        "the arrangement. Meetings were capped at 30 minutes and attendance at five. The company called it "
        "a pilot and did not commit to expansion (Bloomberg, 2019). The 40% figure is a single-month, "
        "single-subsidiary, sales-based result produced alongside a meeting and communication redesign; it "
        "cannot be attributed to fewer days alone. Section 3.7 treats the case in detail.",
        body))
    story.append(Paragraph(
        "<b>Professional services.</b> This is the best-represented sector: 46% of multinational cohort "
        "respondents worked in professional services, with 34% in civil, social and other services and 29% "
        "at nonprofits (Fan et al., 2025). The German pilot also included professional services alongside "
        "manufacturing, construction, healthcare and social services, IT and utilities, with stable revenue "
        "and profit and lower hours (Backmann et al., 2024). Task modularity, output measurement and "
        "managerial discretion are the advantages; client responsiveness, billing and deadline coverage are "
        "the constraints. The evidence supports maintained output more strongly than efficiency gains.",
        body))
    story.append(Paragraph(
        "<b>Healthcare and social services.</b> The Icelandic trials included playschools, care homes for "
        "people with disabilities and special needs, social service providers and hospitals, alongside "
        "offices (Haraldsson & Kellam, 2021). Iceland reported that productivity and service provision "
        "remained the same or improved in most trial workplaces. The constraint is shift coverage: a 35- or "
        "36-hour week for nursing or care staff requires redistribution across staff and years, not simply "
        "longer days. The German evaluation found no strong absenteeism improvement (Backmann et al., 2024).",
        body))
    story.append(Spacer(1, 4))
    story.append(P("<b>Table 1. Sector-level synthesis</b>", small))
    story.append(Spacer(1, 2))
    sector_rows = [
        ["Sector", "Evidence base", "Model and scale", "Reported outcomes", "Caveats"],
        ["Technology / IT",
         "Microsoft Japan (2019); German pilot (2024)",
         "One month, 2,300 office workers; 45 German orgs across sectors",
         "Sales per employee +39.9%; printing -58.7%; electricity -23.1%; 92.1% favourable",
         "One month, one subsidiary, sales metric, simultaneous meeting redesign; vendor-reported"],
        ["Professional services",
         "Fan et al. (2025); Backmann et al. (2024)",
         "2,896 employees / 141 orgs; 45 German orgs",
         "Burnout -0.44; satisfaction +0.52; stable revenue and profit with -3.95 hours",
         "46% of sample; self-reported wellbeing; no output measure"],
        ["Manufacturing",
         "Backmann et al. (2024); UK cohort (2022-23)",
         "45 German orgs incl. manufacturing; 61 UK orgs",
         "No significant change in revenue or profit; hours -3.95 per week",
         "Not evaluated separately; shift coverage and line stoppages untested"],
        ["Healthcare / social services",
         "Haraldsson & Kellam (2021); Backmann et al. (2024)",
         "2,500+ staff across offices, schools, care homes, hospitals; 45 German orgs",
         "Productivity and service provision same or improved in most workplaces; no strong absenteeism evidence",
         "Shift and coverage constraints; small samples in many settings"],
        ["Public sector",
         "Haraldsson & Kellam (2021); Hindustan Times (2025)",
         "2,500+ Icelandic staff; 160,000 Tokyo employees from 2025",
         "Revenue neutral; service provision same or improved in most; 86% of Icelandic workforce covered by shorter hours or a right to request",
         "Public-service mandates; Tokyo is a flexitime option, not a mandate"],
    ]
    story.append(table(sector_rows, [62, 82, 92, 156, 96]))
    story.append(Spacer(1, 3))
    story.append(P("<i>Synthesized by the author from the named studies. Outcomes are reported as the source "
                   "reported them; no sector-specific effect size has been estimated.</i>", small))

    # ------------------------------------------------------------ 3.6 regional
    story.append(Paragraph("3.6 Regional variation, enablers and obstacles", styles["h2"]))
    story.append(Paragraph(
        "Regional differences reflect institutions more than working culture: whether change arrives through "
        "collective bargaining, a legal right to request, public procurement or company policy. The Eurofound "
        "review of EU and Norwegian initiatives from 2020 to February 2024 finds a predominance of pilots, "
        "collective agreements and company models rather than national mandates, with sectoral limitations "
        "and employer resistance as the principal challenges (Eurofound, 2026).",
        body))
    story.append(Paragraph(
        "<b>United Kingdom.</b> Employer-led and voluntary, supported by a campaign and a base of small "
        "professional-services firms. The 2022 pilot produced at least 89% retention and 51% permanence at one "
        "year (4 Day Week Global et al., 2023; Autonomy, 2024). Enablers are organisational autonomy, pre-trial "
        "workshops and a clear 100&ndash;80&ndash;100 message. Obstacles are coverage-dependent roles, "
        "scheduling costs and an employer refusal right in any statutory variant.",
        body))
    story.append(Paragraph(
        "<b>Germany.</b> The pilot combined academic evaluation with financial and physiological data, and was "
        "dominated by small and medium firms (73%), with 60% organisation-wide and 40% selected-team "
        "implementation; 85% designated one full day off, 34% cut 20% and 20% cut 11&ndash;19% "
        "(Backmann et al., 2024). Enablers are evaluation infrastructure and a willing employer base. "
        "Obstacles are heterogeneity: only about one third of the 41 remaining firms removed a full day, 20% "
        "discontinued, and there was no significant absenteeism or environmental benefit.",
        body))
    story.append(Paragraph(
        "<b>Iceland.</b> Collective-bargaining led and public-sector first. The 2015 and 2017 trials moved staff "
        "from 40 to 35 or 36 hours without pay cuts, followed by union-negotiated permanent reductions for tens "
        "of thousands of workers; roughly 86% of the working population now has shorter hours or a right to "
        "request them (Haraldsson & Kellam, 2021). Enablers are high union density, a credible public-sector "
        "precedent and a service-provision argument. Obstacles are sector-by-sector negotiation and weak "
        "coverage of non-union and frontline roles.",
        body))
    story.append(Paragraph(
        "<b>Belgium and the EU policy network.</b> Belgium&rsquo;s 2022 Labour Deal, enacted 29 September and in "
        "force 20 November 2022, lets a 38-hour week be worked over four 9.5-hour days; a 40-hour week requires "
        "a collective agreement. The employee must request in writing, the employer may refuse in writing within "
        "a month, agreements last up to six months and can be renewed, and detrimental treatment or dismissal is "
        "prohibited; voluntary overtime on the fifth day is barred (Deloitte Legal, 2022). This is compression, "
        "not reduction. Other EU developments show the same tension: Spain&rsquo;s proposal to cut the standard "
        "week from 40 to 37.5 hours was approved by the Council of Ministers in February 2025 but blocked in "
        "September 2025; Italy&rsquo;s 6 November 2024 public-sector agreement allowed a compressed week with no "
        "reduction in total hours or pay, voluntarily and without the two largest unions, and EssilorLuxottica "
        "later agreed to extend its four-day model to 20 weeks a year from 1 January 2026; Poland&rsquo;s "
        "ministry-funded pilot tests 40-to-35 hours with employer-chosen models; Malta opposed a four-day week "
        "on cost grounds; and Copenhagen ran a pilot from March 2024 with longer days for a four-day week "
        "(Eurofound, 2025, 2026).",
        body))
    story.append(Spacer(1, 4))
    story.append(P("<b>Table 2. Regional and regulatory comparison</b>", small))
    story.append(Spacer(1, 2))
    region_rows = [
        ["Jurisdiction / region", "Instrument", "Enabler", "Obstacle"],
        ["United Kingdom",
         "Employer-led voluntary pilot; 61 orgs, ~2,900 workers (2022)",
         "Campaign infrastructure, workshops, small professional-services base",
         "No legal mandate; coverage-dependent roles; 5 discontinued and 2 non-responses at 12 months"],
        ["Germany",
         "Company pilot with academic evaluation; 45 orgs, 41 with data (2024)",
         "Objective measurement, SME participation, mixed implementation",
         "Heterogeneous models; about one third removed a full day; 20% discontinued; no absenteeism or environmental benefit"],
        ["Iceland",
         "Union-led public-sector trials 2015-2019; permanent reductions 2019-2021",
         "High union density, public-sector precedent, service-provision argument",
         "Sector-by-sector negotiation; weak coverage of non-union and frontline roles"],
        ["Japan",
         "Employer pilot (2019); Tokyo option from April 2025",
         "Overwork and demographic policy agenda; large public employers as signals",
         "No uniform statutory reduction; Tokyo is a flexitime option; long-hours norm outside participants"],
        ["Belgium / EU",
         "Right to request compressed week (2022); pilots and agreements 2020-early 2024; Spain proposal blocked 2025; Italy public-sector agreement 2024",
         "Legal protection from detriment; social partnership; agency review; targeted funding (Poland)",
         "Employer refusal right; 40-hour week needs a collective agreement; cost, sectoral limits, legislative churn, unequal union participation"],
        ["North America / Oceania",
         "Company trials within the pooled multinational cohort",
         "Flexibility preferences and employer branding",
         "No separate national evaluation identified; pooled results only"],
    ]
    story.append(table(region_rows, [70, 122, 140, 156]))
    story.append(Spacer(1, 3))
    story.append(P("<i>Synthesized from the named studies, the Belgian legal analysis and Eurofound (2025, 2026). "
                   "Instrument descriptions reflect legal or policy design, not measured employment effects.</i>", small))

    # --------------------------------------------------------------- 3.7 cases

    # ------------------------------------------------- 4 comparative synthesis
    story.append(Paragraph("4. Comparative synthesis", styles["h1"]))
    story.append(Spacer(1, 3))
    story.append(P("<b>Table 3. Comparative synthesis of the principal studies</b>", small))
    story.append(Spacer(1, 2))
    comp_rows = [
        ["Study (year)", "Design and sample", "Delivered hours", "Wellbeing and output", "Retention and cost"],
        ["Fan et al. (2025), Nature Human Behaviour",
         "Prospective pre-post with 12 non-equivalent US comparison companies; 2,896 employees at 141 orgs; six countries",
         "Company 39.21 to 34.01 hours (-5.20); individual 38.98 to 34.26 (-4.72); about 13% of baseline, not 20%",
         "Burnout -0.44 (95% CI -0.47 to -0.42; ES 0.55); satisfaction +0.52; mental health +0.39; physical health +0.28; all significant vs controls. No output, revenue or service measure",
         "Recruitment and retention perceived as improved; ~90% continued; 12-month follow-up sustained wellbeing"],
        ["Backmann et al. (2024), University of M&uuml;nster",
         "Six-month pilot with surveys, interviews, smartwatch/hair physiology and financial data; 45 orgs, 41 with data; manufacturing and healthcare included",
         "-0.45 workdays and -3.95 hours per week; overtime -1.58 hours per month",
         "Mental and physical health improved; -89 stress minutes/week vs control; +1,848 steps; +24.45 min activity; +38 min sleep; life satisfaction up. Revenue and profit not significantly different, read by authors as suggesting some gain",
         "No significant absenteeism effect; no solid objective turnover improvement; 73% continue/extend, 20% discontinue, 7% undecided; 83% employees want to continue"],
        ["4 Day Week Global et al. (2023)",
         "Pre-post evaluation of 61 UK organisations, ~2,900 workers, June-December 2022; 100-80-100",
         "20% hours reduction by design",
         "71% lower burnout; 39% less stressed; 43% better mental health; 37% better physical health; 46% less fatigue. Business performance and productivity 7.5/10 each; revenue +1.4% average (23 orgs) and +35% vs prior-year comparable period; not controlled",
         "Sick days -65%; staff leaving -57% vs prior year; 56/61 intended to continue; 18 permanent"],
        ["Autonomy (2024); Haraldsson & Kellam (2021)",
         "12-month UK follow-up of the same 61 orgs (28 in deeper follow-up); mixed-methods Icelandic trials 2015-2019 with 2,500+ staff and comparison workplaces",
         "UK: policy still operating in at least 54/61 (89%); 31 (51%) permanent; 7% chose a 4.5-day week. Iceland: 40 to 35/36 hours with no pay cut",
         "UK: benefits described as lasting; no new outcome measures. Iceland: productivity and service provision same or improved in most workplaces; revenue neutral; better stress, burnout, health and balance",
         "UK: 5 discontinued, 2 non-responses; 89% operating, 51% permanent. Iceland: union-negotiated permanent reductions; about 86% of the workforce with shorter hours or a right to request"],
        ["Campbell (2024); Jahal et al. (2024)",
         "Systematic and scoping reviews: 31 academic articles; 1,769 records over 52 years",
         "Assorted, including compressed and reduced-hours designs",
         "Favourable morale and job satisfaction in most studies, but benefits may fade; productivity inconclusive, with intensified monitoring and scheduling problems as negatives",
         "Reduced turnover and cost reductions reported in many studies; not pooled"],
    ]
    story.append(table(comp_rows, [70, 104, 84, 140, 90], font=6.8))
    story.append(Spacer(1, 3))
    story.append(P("<i>Author&rsquo;s synthesis of the cited studies. ES = effect size; CI = confidence interval. "
                   "The 20% design target was not delivered uniformly: about 13% at company level in the "
                   "multinational trial and about 10% in Germany.</i>", small))
    story.append(Paragraph(
        "Four patterns emerge. First, <b>hours delivered fall short of the label</b>: 5.20 hours is about 13% of a "
        "39.21-hour baseline, and 3.95 hours is about 10%, so 100&ndash;80&ndash;100 is a design target, not a "
        "delivered dose. Second, <b>wellbeing effects replicate</b> across designs and countries, with moderate "
        "effect sizes and no harmful signal in comparison groups, but they rest on self-report. Third, "
        "<b>output evidence is maintained rather than enhanced</b>: the best financial data show stability, and "
        "the most dramatic productivity figures come from single-month, single-company cases with concurrent "
        "process changes. Fourth, <b>continuation is high but not universal</b>, from 89% still operating at 12 "
        "months in the UK to 73% continuing or extending in Germany, with 20% discontinuing.",
        body))
    story.append(Paragraph(
        "The synthesis supports a narrow conclusion: income-preserving four-day arrangements are associated with "
        "improved self-reported wellbeing and maintained output in office-based and mixed-skill organisations, "
        "most strongly in professional services and public-sector service delivery, with genuinely uncertain "
        "effects in shift-based manufacturing, healthcare coverage and highly regulated operations. It does not "
        "support a fixed productivity percentage across sectors, or automatic retention gains.",
        body))

    # -------------------------------------------------------------- 5 discussion
    story.append(Paragraph("5. Discussion", styles["h1"]))
    story.append(Paragraph(
        "<b>The intervention is a family, not a policy.</b> &ldquo;Four-day week&rdquo; covers at least three "
        "changes: fewer hours at constant pay, the same hours over four longer days, and flexible output with "
        "variable hours. Belgium is the clearest compression case (38 hours over four 9.5-hour days, with 40 "
        "hours requiring a collective agreement) (Deloitte Legal, 2022). The multinational trials are the "
        "reduction case (100% pay for 80% hours) (Fan et al., 2025). Iceland sits between them (40 to 35 or "
        "36 hours, no pay cut) (Haraldsson & Kellam, 2021). Conflating them produces claims that are neither "
        "true nor false; any policy must state which intervention it adopts, because cost, legal treatment and "
        "coverage implications differ.",
        body))
    story.append(Paragraph(
        "<b>The evidence is strongest where work is divisible.</b> The multinational sample is 65% women, 73% "
        "college-educated and dominated by professional services, nonprofits and social services, with many "
        "small firms and high remote or hybrid rates (Fan et al., 2025). Those are conditions under which a 20% "
        "hours cut can be absorbed by scheduling, meeting discipline and task prioritisation without breaking "
        "service. The German inclusion of manufacturing and construction tests the harder case; its stable "
        "financial metrics are encouraging, but the sample was not designed to establish sector effects "
        "(Backmann et al., 2024). The defensible generalisation is conditional: the model works where output "
        "is definable, coverage can be redistributed and managers can redesign work.",
        body))
    story.append(Paragraph(
        "<b>Measurement determines the answer.</b> Where only self-reported wellbeing is collected, results are "
        "consistent but susceptible to selection, social desirability and novelty. Where objective physiology "
        "and financial data are added, as in Germany, wellbeing effects persist but productivity evidence "
        "remains indirect and behavioural outcomes weaker (Backmann et al., 2024). Randomisation is absent: "
        "organisations volunteer, and volunteers may differ in management quality, financial slack and "
        "commitment. The largest study&rsquo;s authors state that findings likely overestimate the true effect "
        "and call for a government-sponsored randomised study (Fan et al., 2025). That is the right standard "
        "before a national mandate.",
        body))
    story.append(Paragraph(
        "<b>Policy design determines durability.</b> The UK&rsquo;s 89% retention but 51% permanence suggests "
        "voluntary pilots work as pilots and need deliberate formalisation (Autonomy, 2024). Belgium&rsquo;s "
        "right to request is protective but includes an employer refusal right, so uptake may be low without "
        "sectoral bargaining or works-council engagement (Deloitte Legal, 2022). Iceland&rsquo;s durability came "
        "from collective bargaining and public-sector precedent (Haraldsson & Kellam, 2021). National proposals "
        "can be approved and then blocked, as with Spain&rsquo;s 37.5-hour proposal in September 2025 "
        "(Eurofound, 2025). Voluntary goodwill alone produces uneven adoption; a clear right plus sectoral "
        "negotiation and funded evaluation is more likely to produce durable change.",
        body))
    story.append(Paragraph(
        "<b>What would change the conclusion.</b> A randomized trial in shift-based or coverage-critical sectors "
        "showing maintained or improved output; objective productivity measures with long follow-up showing "
        "sustained gains rather than maintenance; and evidence that retention effects appear beyond six to "
        "twelve months. Conversely, a controlled trial showing output loss in specific service models would "
        "justify sector-specific restrictions. Until then, managers should run measured pilots with "
        "pre-specified metrics, and policymakers should fund evaluation rather than impose a universal mandate.",
        body))
    return story