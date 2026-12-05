# -*- coding: utf-8 -*-
"""Condensed content for the Bountix cybersecurity workforce report."""
from cmx4h6bi_lib import (P, B, table, callout, make, PDF, PageBreak, Spacer,
                         colors, inch, Paragraph, S)
from reportlab.platypus import Table as Tbl, TableStyle

# ---------------------------------------------------------------- title
meta = Tbl(
    [[Paragraph("<b>Prepared for</b><br/>IT, security and transformation leaders", S["meta"]),
      Paragraph("<b>Order / bounty</b><br/>cmx4h6bi70224kc2pvqd17y84<br/>cmx4h4o8d021ckc2pyh7wa43y", S["meta"]),
      Paragraph("<b>Date</b><br/>3 December 2026", S["meta"]),
      Paragraph("<b>Evidence base</b><br/>14 public sources, 2022-2026", S["meta"])],
     [Paragraph("<b>Scope</b><br/>Global, with named coverage of the United States, the United Kingdom, the European Union, Latin America, the Middle East and Africa, and Asia-Pacific", S["meta"]),
      Paragraph("<b>Evidence rule</b><br/>Every figure carries a named source and date; estimates are labelled", S["meta"]),
      Paragraph("<b>Structure</b><br/>Executive summary, method, findings, recommendations, bibliography", S["meta"]),
      Paragraph("<b>Companion files</b><br/>None required; one PDF", S["meta"])]],
    colWidths=[1.55 * inch, 2.05 * inch, 1.40 * inch, 2.06 * inch], hAlign="LEFT")
meta.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                         ("TOPPADDING", (0, 0), (-1, -1), 3),
                         ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                         ("LEFTPADDING", (0, 0), (-1, -1), 0),
                         ("LINEBELOW", (0, 0), (-1, 0), 0.4, colors.HexColor("#D5DCE3"))]))

B += [
    Paragraph("BOUNTIX RESEARCH  /  CYBERSECURITY WORKFORCE AND DIGITAL TRANSFORMATION", S["kicker"]),
    Paragraph("The cybersecurity skills gap and its impact on enterprise digital-transformation roadmaps", S["title"]),
    Paragraph("Global evidence, regional variation and mitigation for leaders planning multi-year programmes", S["sub"]),
    meta,
    Spacer(1, 6),
    callout("Bottom line",
            "The shortage is better described as a capability gap than a pure headcount gap. The last global headcount "
            "estimate, roughly 4.8 million unfilled roles published by ISC2 in 2024, was not repeated in its 2025 study, "
            "which found that 95% of more than 16,000 respondents reported at least one skills need and 59% described "
            "their needs as critical or significant. For transformation leaders the consequence is narrower: plan around "
            "demonstrable skills, absorbed vendor and managed-service capacity, and explicit contingency for the people "
            "who will not be available when the schedule slips. That is an assessment of the evidence, not a forecast.", "amber"),
    PageBreak(),
]

# 1. Executive summary
B.append(P("1. Executive summary", "h1"))
B.append(P(
    "Organisations are funding digital transformation while struggling to recruit the people who can secure, integrate "
    "and operate what they build. The evidence shows a workforce problem that is real and widely distributed, but it "
    "does not support a single global figure for a business case. It supports specific findings about skills, "
    "regions and sectors that can change how a programme is resourced, scheduled and contracted."))
B.append(P(
    "ISC2's 2025 Cybersecurity Workforce Study, based on 16,029 respondents across North America, Latin America, "
    "Asia-Pacific and Europe, the Middle East and Africa, is the clearest recent measurement (ISC2, 2025). ISC2 "
    "withdrew its global gap estimate that year, arguing that skills needs now matter more than raw staffing levels. "
    "Ninety-five per cent of respondents reported at least one skills need, up 5 points, while 59% described critical "
    "or significant needs, up 15 points. AI (41%) and cloud security (36%) were the most cited needs. ISC2's 2024 "
    "study had estimated a global gap of about 4.8 million; the World Economic Forum's 2025 survey cited a range of "
    "2.8 million to 4.8 million (WEF, 2025a). The range, not the midpoint, is the honest summary."))
B.append(P(
    "The consequences for roadmaps are indirect but measurable. ISACA's 2025 survey of more than 3,800 professionals "
    "found 55% of teams understaffed and 65% with unfilled positions, while only 29% had trained non-security staff "
    "to move into security roles, down from 41% (ISACA, 2025). Half reported retention difficulty, and 66% said their "
    "role was more stressful than five years ago. The UK government's 2025 analysis estimated 143,000 workers, a net "
    "gap of about 3,800, and 49% of businesses reporting a basic technical skills gap, with 32,370 core postings, "
    "down 33% (DSIT, 2025). Fewer vacancies did not mean less pressure."))
B.append(P(
    "IBM's 2025 Cost of a Data Breach Report put the global average breach cost at USD 4.44 million, down 9% from "
    "USD 4.88 million, while the United States reached a record USD 10.22 million (IBM, 2025); the 2026 edition "
    "recorded a rebound to USD 4.99 million, up 12% (IBM, 2026). Cisco's 2025 index found the shortage to be a major "
    "challenge for 86% of organisations, with only 4% at a mature readiness level (Cisco, 2025). Those figures do "
    "not prove that every delay was caused by hiring, but they justify treating skills shortage as a budget line "
    "with a price."))
B.append(callout("What this report concludes",
                "The global headcount gap is unstable as a metric: publishers revised it, widened its range and in one "
                "case withdrew it. The persistent signal is skills, with acute needs in AI, cloud security, risk "
                "assessment and application security. UK and US data show demand growing faster than entry supply. "
                "Mitigation works only when tied to role design and retention, not training alone. Managed services "
                "and automation are legitimate mitigations with their own dependency risks.", ""))

# 2. Purpose and scope
B.append(P("2. Purpose, scope and evidence base", "h1"))
B.append(P(
    "The report gives decision-makers an evidence-based account of how the skills gap affects the planning, delivery "
    "and risk profile of enterprise digital-transformation programmes. It asks how large the gap is and how published "
    "estimates should be read; which sectors and regions are most exposed; and which mitigations the literature "
    "supports, and where it runs out."))
B.append(P(
    "The scope is global, with named coverage of the United States, the United Kingdom, the European Union, Latin "
    "America, the Middle East and Africa, and Asia-Pacific, plus a global aggregate: seven geographies in total. "
    "It covers supply and demand, skills needs, staffing and retention, breach-cost outcomes, and mitigation through "
    "upskilling, automation and managed services. It does not cover product pricing or individual career advice. It "
    "is a desk review of published research; no primary survey was fielded and no client data were used. The evidence "
    "base comprises 14 public sources from 2022 to 2026, selected for named responsibility, a stated method or date, "
    "and direct relevance; limitations are recorded in the text."))

# 3. Methodology
B.append(P("3. Methodology and the limits of the evidence", "h1"))
B.append(P(
    "Sources were identified through targeted searches of publisher, agency and statistical-office publications, then "
    "screened against three criteria: named publisher and date; a figure, survey result or policy position bearing on "
    "supply, demand or impact; and publication within the last five years. Where sources measured the same construct "
    "differently, both were retained and the disagreement reported rather than averaged."))
B.append(P(
    "Data were extracted into a common frame of geography, year, sample, measure, value and source, and compared only "
    "where definitions were compatible. A workforce gap is the distance between demand and supply; a skills need is a "
    "self-reported capability shortfall; a vacancy count is an employer's stated requirement. Mixing them is the most "
    "common error in this field. Every quantitative statement carries a named source and year. Figures described by "
    "their publisher as estimates, or resting on projection, are labelled as such. The report contains no primary "
    "data collection and no forecasting beyond the projection periods stated by the source."))
B.append(P(
    "Four limits matter. Most sources are self-reported surveys, often by bodies that also sell training or services; "
    "sampling and question wording are not always disclosed, and self-reported needs differ from measured competency. "
    "Definitions differ: a gap may count net entrants, unfilled roles, or the difference between required and active "
    "staff, so the 2024 and 2025 ISC2 figures are not a time series. Evidence is weighted towards high-income economies "
    "and large organisations, so thinner data for smaller markets should not be read as absence of risk. And the "
    "literature mostly documents correlation between shortages and stated strain, not causation; this report does not "
    "claim that a specific delay was caused by a specific vacancy. Several sources describe 2024 or 2025 conditions "
    "and remain the best available, but a 2024 figure should not be presented as a 2026 fact."))

# 4. The gap
B.append(P("4. The size and shape of the gap", "h1"))
B.append(P("4.1 The headline number is unstable, and that is the finding", "h2"))
B.append(P(
    "ISC2's 2024 study reported about 4.76 million people, up roughly 19% on the previous year, against an estimated "
    "active workforce of about 5.47 million (ISC2, 2024, as reported in secondary summaries). It was not a count of "
    "advertised jobs but the difference between the professionals respondents said their organisations required and "
    "the active workforce, making it a survey-derived need estimate rather than a vacancy register."))
B.append(P(
    "ISC2's 2025 study, published on 4 December 2025, published no gap estimate, explaining that respondents had "
    "prioritised critical skills over more people and that earlier measures no longer described the market (ISC2, "
    "2025). The World Economic Forum's Global Cybersecurity Outlook 2025 presented a range of 2.8 million to 4.8 "
    "million instead (WEF, 2025a). A range is more defensible but shows how much depends on definition and sample. "
    "Leaders quoting 4.8 million as current fact are out of date; the defensible statement is that demand continues "
    "to outpace supply in most surveyed markets while the magnitude is uncertain."))
B.append(P("4.2 Skills needs are near-universal and increasingly specific", "h2"))
B.append(P(
    "ISC2 found that 95% of respondents reported at least one skills need, up 5 points on 2024, and 59% described "
    "critical or significant needs, up 15 points; 23% reported one or more critical needs and a further 36% "
    "significant shortages, while only 5% reported none. AI was the most cited need at 41%, followed by cloud "
    "security at 36%, risk assessment at 29%, application security at 28%, and security engineering and GRC at 27% "
    "each (ISC2, 2025). The ranking matters as much as the total: the bottleneck is shifting towards AI and cloud "
    "capability, not general network administration."))
B.append(P(
    "ISACA's second-quarter 2025 survey of more than 3,800 professionals found 55% of teams understaffed, down from "
    "57%, and 65% with unfilled positions. Soft skills were the largest gap at 59%, up from 51%, with cloud computing "
    "second at 37% (ISACA, 2025). Even as headcount pressure appears to stabilise, the capability mix is changing "
    "faster than teams can absorb it. Adaptability was the top qualification factor at 61%, with prior experience at "
    "60%, suggesting employers weight judgement and applied experience over certification alone."))
B.append(P("4.3 Demand is growing faster than entry supply in several markets", "h2"))
B.append(P(
    "The Bureau of Labor Statistics projects information security analyst employment from 192,900 in 2025 to 233,400 "
    "in 2035, a 21% increase and about 40,600 additional jobs, with roughly 14,100 openings a year, against 3.1% "
    "growth across all occupations (BLS, 2025). That is a floor on required hiring, since it excludes adjacent roles "
    "such as security engineering, cloud operations and GRC."))
B.append(P(
    "The UK data show the same dynamic in a smaller market. DSIT estimated about 143,000 people in UK cyber security "
    "roles in 2024, up 5%, and a net gap of about 3,800, stable after 3,500 in 2024 and 11,100 in 2023; the market "
    "needed at least 12,900 additional people in 2025 but expected only about 9,100 entrants. Forty-nine per cent of "
    "businesses reported a basic technical skills gap and 30% an advanced one. Core postings fell 33% to 32,370, which "
    "is often misread as relief. A lower posting count alongside a stable gap is more consistent with longer "
    "time-to-fill and employer caution than with an easing shortage."))
B.append(P("4.4 The cost side makes the gap a board issue", "h2"))
B.append(P(
    "IBM's 2025 report, based on 600 organisations, put the global average breach cost at USD 4.44 million, down 9% "
    "from USD 4.88 million, while the United States averaged USD 10.22 million, up 9% and the highest regional "
    "figure (IBM, 2025). The 2026 edition, covering 602 organisations from March 2025 to February 2026, recorded "
    "USD 4.99 million, up 12% and a new record (IBM, 2026). The swing reflects improved containment and then a "
    "rebound; it is not evidence that risk has fallen. The cost of a breach is large enough to dwarf the management "
    "cost of an under-resourced security team that would detect and contain an incident."))
B.append(P(
    "The human cost is measurable too. ISACA found 43% of professionals expected a likely or very likely attack in "
    "the next year, while only 41% were confident in their team's response capabilities; 35% reported increased "
    "attacks, down from 38%. Sixty-six per cent said their role was more stressful than five years ago, and 47% named "
    "high stress as the top reason for attrition (ISACA, 2025). Attrition is a project risk because it destroys "
    "institutional knowledge when continuity matters most."))

B.append(Spacer(1, 2))
B.append(P("Table 1. Regional skill-gap metrics and evidence coverage, 2024-2026", "h2"))
B.append(table(
    ["Geography / region", "Published metric", "Source and year"],
    [
        ["Global", "Estimated shortfall range 2.8m-4.8m professionals; skills gap up 8% since 2024; two of three organisations report moderate-to-critical gaps", "WEF, 2025a"],
        ["Global", "95% report at least one skills need; 59% critical or significant; AI 41%, cloud security 36%", "ISC2, 2025"],
        ["Global", "55% of teams understaffed; 65% have unfilled positions; 29% trained non-security staff (down from 41%)", "ISACA, 2025"],
        ["United States", "192,900 employed in 2025 rising to 233,400 by 2035 (+21%; about 14,100 openings a year)", "BLS, 2025"],
        ["United States", "Average breach cost USD 10.22m in 2025, up 9%, the highest regional figure", "IBM, 2025"],
        ["United Kingdom", "About 143,000 employed; net gap about 3,800; 49% report a basic technical gap; 32,370 core postings, down 33%", "DSIT, 2025"],
        ["European Union", "No EU-wide gap estimate in the sources reviewed; 4,875 incidents analysed for July 2024-June 2025, with phishing 60% and vulnerability exploitation 21.3% of initial access", "ENISA, 2025; ENISA, 2024"],
        ["Latin America", "Estimated shortfall of 1.3 million professionals; cybersecurity enrollments up 106% year on year", "Coursera, 2025"],
        ["Middle East and Africa", "No separate gap estimate in the sources reviewed; the ISC2 2025 sample includes the region", "ISC2, 2025"],
        ["Asia-Pacific", "No separate gap estimate in the sources reviewed; cybersecurity enrollments up 14% year on year", "Coursera, 2025"],
    ],
    [1.15 * inch, 4.55 * inch, 1.36 * inch]))
B.append(P("Note: values are as published by the named source and are not harmonised. Ranges are shown as published. Absence of an estimate is a finding about evidence coverage, not evidence of no shortage.", "small"))

# 5. Regional
B.append(P("5. Regional and sectoral variation", "h1"))
B.append(P(
    "Aggregate figures obscure large differences. The sources are strongest for the United States and the United "
    "Kingdom, moderate for the European Union and Latin America, and thin for the Middle East and Africa and parts of "
    "Asia-Pacific. That asymmetry is itself a management risk: a global planning assumption may fit no local market."))
B.append(P("5.1 North America and the United States", "h2"))
B.append(P(
    "The United States combines strong supply data with high breach costs. The BLS projection of 14,100 annual openings "
    "is a floor on required hiring, excluding adjacent security roles. IBM's USD 10.22 million US average is 2.3 times "
    "the global average of USD 4.44 million (IBM, 2025), implying a larger talent pool and a higher cost of failure. "
    "Cisco's global index found 86% of organisations identified the shortage as a major challenge, more than half "
    "reported more than ten positions to fill, and only 4% were mature (Cisco, 2025). That is the best available "
    "proxy for the US posture in these sources, but it is not a US-only figure."))
B.append(P("5.2 United Kingdom", "h2"))
B.append(P(
    "The UK is the best-measured market. DSIT estimated 143,000 workers, a net gap of about 3,800, and 49% of "
    "businesses reporting a basic technical gap, with 30% reporting advanced gaps (DSIT, 2025). The gap is small "
    "relative to the workforce but persistent, remaining in the same range after falling from 11,100 in 2023. The "
    "supply arithmetic is clearer than the headline: about 12,900 additional people were needed against about 9,100 "
    "entrants. The 33% fall in core postings to 32,370 suggests employers are not converting demand into advertised "
    "roles at the same rate, whether through screening, deferral or a narrower role definition. Vacancy volume and "
    "skills scarcity can therefore move in opposite directions."))
B.append(P("5.3 European Union", "h2"))
B.append(P(
    "The EU is well covered on threats but thinly on workforce numbers. ENISA's 2025 Threat Landscape analysed 4,875 "
    "incidents from July 2024 to June 2025, with phishing responsible for about 60% of observed initial access and "
    "vulnerability exploitation for 21.3%; ransomware was the most impactful threat and hacktivism almost 80% of "
    "incidents, mostly low-impact DDoS (ENISA, 2025). ENISA's Foresight 2030 work ranked skill shortage second among "
    "the top ten emerging threats to 2030 (ENISA, 2024). No source in this review published an EU-wide gap comparable "
    "to the UK or US figures. That absence is a gap in the evidence, not a finding that the EU has no gap."))
B.append(P("5.4 Latin America, the Middle East and Africa, and Asia-Pacific", "h2"))
B.append(P(
    "Coursera's 2025 Global Skills Report estimated a global shortfall of nearly five million cybersecurity "
    "professionals and a Latin American shortfall of 1.3 million, while reporting a 106% year-on-year increase in "
    "Latin American enrollments (Coursera, 2025). Enrollments measure pipeline effort, not employability, and a 106% "
    "rise from a small base still leaves a large absolute gap. For the Middle East and Africa, the ISC2 2025 sample "
    "included the region but no separately attributable gap was published. Asia-Pacific showed a 14% increase in "
    "enrollments, the smallest of the regions reported. A global mitigation programme can therefore be strong on "
    "enrolment and weak on retention where local salaries and career paths differ from a headquarters design."))
B.append(P(
    "Three of the seven geographies in Table 1 lack a published gap estimate. Organisations there should treat their "
    "own intake, time-to-fill and attrition data as primary evidence, and use published figures only as context."))

# 6. Impact on roadmaps
B.append(P("6. How the gap changes digital-transformation roadmaps", "h1"))
B.append(P(
    "A skills gap rarely appears as a single delay. It appears as slower design decisions, longer integration "
    "windows, more vendor dependency, thinner operating-model redundancy and a higher chance that security "
    "assumptions are never stress-tested by experienced staff. Each is a planning input."))
B.append(P("6.1 Time, sequence and the cost of delay", "h2"))
B.append(P(
    "Security skills are scarcest where programmes are most exposed: architecture review, threat modelling, identity "
    "and access design, secure build pipelines and incident readiness. When scarce, those capabilities are absorbed "
    "by the same small group delivering the transformation, creating a queue invisible in the project plan. ISACA's "
    "finding that 38% needed three to six months to hire entry-level staff, and 39% the same for non-entry-level "
    "roles, illustrates the lag (ISACA, 2025). A six-month time-to-fill is a delay at the point where design can "
    "still be corrected cheaply, not at the end of the programme."))
B.append(P(
    "The UK posting data warn against assuming that falling applicants mean falling requirements. Core postings fell "
    "33% while the gap stayed at about 3,800 (DSIT, 2025). The plausible reading is narrower selection and greater "
    "competition, which raises the cost of filling critical roles even as advertised volume declines."))
B.append(P("6.2 Risk exposure and the incident window", "h2"))
B.append(P(
    "Programmes increase the attack surface through new cloud services, APIs, data flows and third-party integrations, "
    "all requiring security judgement during delivery. IBM's global average of USD 4.44 million, and the US figure of "
    "USD 10.22 million, set a scale against which under-resourced assurance is a cheap line item to defend (IBM, "
    "2025). ISACA found 43% expected a likely or very likely attack in the next year, while only 41% were confident "
    "in response capabilities (ISACA, 2025). That gap between perceived likelihood and confidence is the operational "
    "signature of a skills constraint: the organisation knows it can be attacked and lacks enough people to practise "
    "response. ENISA's finding that phishing accounted for about 60% of initial access, with phishing-as-a-service "
    "lowering the skill required to run a campaign, shows the offence side industrialising (ENISA, 2025). Delaying "
    "assurance to protect the schedule trades a known, bounded cost for an unbounded one."))
B.append(P("6.3 Vendor, outsourcing and managed-service dependence", "h2"))
B.append(P(
    "When in-house skills are scarce, organisations buy capability, converting a hiring problem into a governance "
    "problem. ISACA found 46% said more than half of their cyber staff had transitioned from roles outside the field, "
    "indicating how much of the workforce is acquired through conversion and hiring rather than a traditional "
    "pipeline (ISACA, 2025). Managed services can fill gaps and provide round-the-clock coverage, but introduce "
    "provider dependency, lock-in and the risk that the client's own oversight skills atrophy. The sources provide no "
    "reliable cost comparison between managed services and insourcing; any such comparison is an estimate and should "
    "be tested against service, jurisdiction and exit terms."))
B.append(P("6.4 Budget allocation and the opportunity cost of delay", "h2"))
B.append(P(
    "Budgets are how a skills gap becomes a roadmap decision. ISACA found 53% considered their cybersecurity budget "
    "underfunded, down from 59%, while 41% expected increases, down from 47% (ISACA, 2025). The modest improvement "
    "is not a surplus; it is more consistent with spending shifting from headcount to services, automation and cloud "
    "security. The World Economic Forum's finding that 63% of employers identify skills gaps as the biggest barrier "
    "to business transformation locates the barrier in the operating model, not only the labour market (WEF, 2025b)."))

# 7. Sectors
B.append(P("7. Sectors most exposed", "h1"))
B.append(P(
    "Exposure is driven by regulated data, downtime costs and the availability of transferable skills. The public "
    "sector stands out: 49% of public-sector organisations in the World Economic Forum's 2025 survey said they did "
    "not have the workforce to meet cybersecurity objectives, a 33% increase on 2024 (WEF, 2025a). That single item "
    "aligns with structural features such as legacy estates, procurement cycles, pay constraints and essential-service "
    "obligations."))
B.append(P(
    "Financial services combines regulated data, high breach costs and transferable technology skills, though the "
    "USD 10.22 million figure is a global-industry average, not a financial-services-specific one. Healthcare and "
    "critical infrastructure face availability pressures and longer asset lifecycles in operational technology. "
    "ENISA's ranking of supply-chain compromise of software dependencies as the top emerging threat to 2030 is "
    "directly relevant to firms assembling products from third-party components (ENISA, 2024). Manufacturing faces a "
    "related split: the skills that run a plant are not the skills that secure its network. The evidence supports a "
    "qualitative hierarchy, not a measured index: public services and critical infrastructure first, then financial "
    "services and healthcare, then industrial and retail operations with large third-party estates."))

# 8. Mitigation
B.append(P("8. Mitigation: upskilling, automation and managed services", "h1"))
B.append(P("8.1 Upskilling and internal mobility", "h2"))
B.append(P(
    "Upskilling is the most proposed mitigation and the least consistently delivered. The World Economic Forum's 2025 "
    "survey found 85% of employers planned to prioritise upskilling, with 70% expecting to hire staff with new skills, "
    "40% planning to reduce staff whose skills became less relevant, and 50% planning to transition staff from "
    "declining to growing roles (WEF, 2025b). In a workforce of 100, 59 would need training by 2030: 29 upskilled in "
    "their current roles, 19 upskilled and redeployed, and 11 unlikely to receive needed reskilling. These are "
    "projections of employer intent, illustrating scale rather than forecasting any organisation."))
B.append(P(
    "Delivery is weaker than intent. ISACA found only 29% of enterprises had trained non-security staff to move into "
    "security roles, down from 41%, although 46% said more than half their cyber staff had transitioned from outside "
    "the field (ISACA, 2025). In the UK, 53% of businesses used AI day-to-day and 65% expected demand for AI skills "
    "to grow, but only 42% had provided any AI training (DSIT, 2025). For EU essential and important entities, NIS2 makes management-body training a legal requirement (EU, 2022), which moves skills from optional to mandated. Adoption outpaces institutional readiness. The "
    "11-in-100 projection warns who is left behind, disproportionately older workers, lower-qualified staff and those "
    "without employer-funded development."))
B.append(P("8.2 Automation and AI-enabled operations", "h2"))
B.append(P(
    "Automation can raise output per scarce specialist but raises the value of the skills needed to supervise it. AI "
    "was the most cited skills need at 41%, ahead of cloud security at 36% (ISC2, 2025). IBM found 13% of "
    "organisations had experienced a breach of an AI model or application, and 97% of those lacked proper AI access "
    "controls (IBM, 2025). Automating triage, monitoring and reporting can reduce junior workloads, while judgement "
    "in architecture, threat modelling and response remains concentrated. Automating without upskilling supervisors "
    "may shift risk rather than reduce it."))
B.append(P("8.3 Managed security services and shared capacity", "h2"))
B.append(P(
    "Managed security services are a credible short-term mitigation where hiring is slow, providing monitoring, "
    "response and specialist expertise otherwise requiring a large permanent team. The sources do not quantify their "
    "effectiveness or cost, so this report treats them as a procurement and governance decision rather than a proven "
    "solution. Three conditions matter: clear service levels and data-handling terms; retained client ability to "
    "review, challenge and exit; and a plan to convert managed capacity into internal knowledge. Without them, a "
    "managed service can mask a gap while increasing dependence."))
B.append(P("8.4 Career architecture and retention", "h2"))
B.append(P(
    "Retention is a supply strategy. ISACA found half of respondents struggled to retain cyber talent, 66% reported "
    "greater stress than five years ago, and 47% named high stress as the top attrition reason (ISACA, 2025). "
    "Adaptability and prior experience were the top qualification factors at 61% and 60%, arguing for structured "
    "pathways for adjacent technologists rather than a narrow hiring pipeline. The UK report found women made up 17% "
    "of the cyber security workforce and 12% of senior positions, against 48% female representation in the wider UK "
    "workforce (DSIT, 2025). Broadening the pool is a fairness and capacity issue, slower than hiring but more durable."))

# 9. Recommendations
B.append(P("9. Recommendations for leaders", "h1"))
B.append(P(
    "These are decisions, not generic advice, and assume a programme lifespan of at least twelve months. Each names "
    "an owner and a review point.", "b"))
B.append(P(
    "1. Replace the global headline with a local skills register: for each critical role, record the required "
    "capability, current holder, observed time-to-fill and hardest skill to source. Use Table 1 as context, not a "
    "target. Owner: programme office with the security lead; quarterly.", "b"))
B.append(P(
    "2. Separate headcount risk from capability risk in the business case. With 95% reporting some need and 59% "
    "critical needs, a fixed-hire assumption is not a plan (ISC2, 2025). Budget contract or service capacity as "
    "contingency with defined exit terms.", "b"))
B.append(P(
    "3. Protect design and assurance gates. Schedule architecture, threat modelling and response testing before "
    "build scale-up. A six-month hiring lag is a design-window risk, not an end-state risk. Owner: delivery lead "
    "with the CISO; each phase gate.", "b"))
B.append(P(
    "4. Tie training to role transitions, not awareness. The fall in training provision from 41% to 29%, and the UK's "
    "42% AI-training figure, show intent not converting into delivery (ISACA, 2025; DSIT, 2025). Fund specific "
    "transitions and measure completion and time-to-competence.", "b"))
B.append(P(
    "5. Build a retention and workload plan. With 66% reporting greater stress and 47% naming stress as the top "
    "attrition reason, retention is often the cheapest supply (ISACA, 2025). Review on-call load, retirement exposure "
    "and pay positioning against local market data.", "b"))
B.append(P(
    "6. Govern managed services as capability transfer, not a black box. Require service-level evidence, named "
    "technical accountability, data-handling terms and a documented exit or knowledge-transfer plan. Treat dependency "
    "as a risk-register item.", "b"))
B.append(P(
    "7. Sequence automation around scarce judgement. Automate repetitive monitoring, triage and reporting, but invest "
    "in supervision and response. Where AI is in scope, require access controls and model-risk review; 97% of "
    "organisations reporting AI-related breaches lacked proper AI access controls (IBM, 2025).", "b"))
B.append(P(
    "8. Measure what roadmaps depend on: time-to-fill, offer acceptance, attrition, internal conversion, training "
    "completion and exercise quality. Publish to the steering group quarterly. If the metrics are absent from the "
    "governance pack, the risk will not be resourced.", "b"))

# 10. Limitations and conclusion
B.append(P("10. Limitations and conclusion", "h1"))
B.append(P(
    "This is a desk review of 14 public sources, not an original study. It fields no survey, interviews no respondents "
    "and validates no organisation's claims. Sources are uneven in quality and geography, and several are commercial "
    "or professional-body publications with their own interests. The report therefore prioritises official statistics "
    "and institutional research, uses industry surveys only where no better source exists, and labels every estimate. "
    "It does not support a precise global headcount, a sector index or a cost-benefit calculation for a specific "
    "programme."))
B.append(P(
    "The central conclusion is that the gap is best managed as a portfolio of capability, retention and vendor risks "
    "rather than a single hiring target. Headcount estimates have moved, been widened and in one case withdrawn, "
    "making any single number a liability in a board paper. The persistent evidence is that most teams report some "
    "skills need, AI and cloud security are the fastest-growing demands, entry supply is growing more slowly than "
    "demand in the best-measured markets, and stress and attrition already constrain delivery. Programmes that plan "
    "around those facts will be more resilient than those that plan around a stale global figure. The next six months "
    "are the point of action: fund a local skills register and retention plan now, or defer them until a vacancy "
    "becomes a delay. The evidence does not suggest delay is the lower-risk option."))

# Bibliography
B.append(PageBreak())
B.append(P("Bibliography", "h1"))
B.append(P(
    "Sources are listed alphabetically by author or institution and were publicly available at the time of writing. "
    "URLs are provided for verification; confirm the edition and date, as some publisher pages are updated.", "small"))
bib = [
    "[1] Bureau of Labor Statistics. (2025). Information Security Analysts: Occupational Outlook Handbook. U.S. Department of Labor. https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm (accessed 3 December 2026).",
    "[2] Cisco. (2025). 2025 Cybersecurity Readiness Index. Cisco Systems, Inc., 7 May 2025. https://investor.cisco.com/news/news-details/2025/Cisco-Study-Reveals-Alarming-Deficiencies-in-Security-Readiness/default.aspx (accessed 3 December 2026).",
    "[3] Coursera. (2025). Global Skills Report 2025. Coursera, Inc. https://www.coursera.org/skillsreport (accessed 3 December 2026).",
    "[4] Department for Science, Innovation and Technology. (2025). Cyber security skills in the UK labour market 2025. GOV.UK, 19 September 2025 (updated 2 February 2026). https://www.gov.uk/government/publications/cyber-security-skills-in-the-uk-labour-market-2025 (accessed 3 December 2026).",
    "[5] European Union Agency for Cybersecurity (ENISA). (2024). ENISA Foresight 2030: Emerging Cybersecurity Threats. ENISA, Athens. https://www.enisa.europa.eu/topics/foresight (accessed 3 December 2026).",
    "[6] European Union Agency for Cybersecurity (ENISA). (2025). ENISA Threat Landscape 2025. ENISA, October 2025. https://www.enisa.europa.eu/publications/enisa-threat-landscape-2025 (accessed 3 December 2026).",
    "[7] IBM Security and the Ponemon Institute. (2025). Cost of a Data Breach Report 2025. IBM, 30 July 2025. https://www.ibm.com/downloads/documents/us-en/131cf87b20b31c91 (accessed 3 December 2026).",
    "[8] IBM Security and the Ponemon Institute. (2026). Cost of a Data Breach Report 2026. IBM. https://www.ibm.com/downloads/documents/us-en/16dd90a741c46c2c (accessed 3 December 2026).",
    "[9] ISACA. (2025). State of Cybersecurity 2025: Global Update on Workforce Efforts, Resources, and Cybersecurity Operations. ISACA, Schaumburg, IL, 2025. https://www.isaca.org/state-of-cybersecurity (accessed 3 December 2026).",
    "[10] International Information System Security Certification Consortium (ISC2). (2024). 2024 Cybersecurity Workforce Study. ISC2, Alexandria, VA. https://www.isc2.org (accessed 3 December 2026).",
    "[11] International Information System Security Certification Consortium (ISC2). (2025). 2025 Cybersecurity Workforce Study. ISC2, 4 December 2025. https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study (accessed 3 December 2026).",
    "[12] World Economic Forum. (2025a). Global Cybersecurity Outlook 2025. World Economic Forum, Geneva. https://reports.weforum.org/docs/WEF_Global_Cybersecurity_Outlook_2025.pdf (accessed 3 December 2026).",
    "[13] World Economic Forum. (2025b). The Future of Jobs Report 2025. World Economic Forum, Geneva, 7 January 2025. https://www.weforum.org/publications/the-future-of-jobs-report-2025 (accessed 3 December 2026).",
    "[14] European Parliament and Council of the European Union. (2022). Directive (EU) 2022/2555 on measures for a high common level of cybersecurity across the Union (NIS2). Official Journal of the European Union, L 320, 16 October 2022.",
]
for item in bib:
    B.append(P(item, "bib"))
B.append(P(
    "Note on the 2024 ISC2 gap figure: the value of approximately 4.76 million is cited from the 2024 study as "
    "reported in secondary summaries and vendor analyses, because the primary report is not reproduced in full here. "
    "It is used only to document the movement of the headline estimate; the 2025 withdrawal of the measure is treated "
    "as the more recent and authoritative statement.", "small"))

if __name__ == "__main__":
    make(PDF)
    print("built", PDF)