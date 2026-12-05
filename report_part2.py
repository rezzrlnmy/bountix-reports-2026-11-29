# -*- coding: utf-8 -*-
"""Regional sections 3-6 and cross-regional synthesis 7."""

from reportlab.platypus import PageBreak

from rpt_lib import (
    P, B, H1, H2, H3, caption, spacer, rule, callout, table, figure,
    NAVY, ACCENT, TEAL, LIGHT, LIGHT2, GREY, CW,
)

FIG = "build/"


def na_section():
    out = [PageBreak(), H1("3. North America")]
    out.append(H2("3.1 United States: the strongest evidence on entry-level demand"))
    out.append(P(
        "North America carries the largest share of the global evidence, especially for vacancy and payroll data. "
        "The United States also has the clearest official projection of continued demand, which makes it the "
        "clearest case of a widening gap between aggregate growth and entry-level access."))
    out.append(P(
        "The BLS projects 1,905,400 software developer, QA analyst and tester jobs in 2025, rising to 2,090,800 by "
        "2035, a gain of 185,400 or 10%. Software developers alone are projected at 1,717,800 in 2025 and 1,892,600 "
        "in 2035. Median annual pay is $134,040, the typical entry education is a bachelor's degree, and the "
        "occupation is projected to have 115,200 annual openings on average over 2024-2034 (BLS, 2025). An earlier "
        "BLS release for 2024-2034 put software developers at 1,693,800 in 2024 and 1,961,400 in 2034, a 15.8% "
        "increase and 267,700 new jobs. The two projections differ in base year and horizon, but both imply "
        "substantial absolute growth."))
    out.append(P(
        "Growth at the aggregate level does not imply equal access at the entry level. Modestino and Westby analyse "
        "575,397 online vacancies aggregated into 54,456 job-title-by-month-by-location cells. They find that the "
        "public release of ChatGPT in November 2022 reduced the number of software developer postings requiring "
        "less than four years of experience by 16.3% relative to postings requiring four or more years, over the "
        "following 12 months. The effect is larger relative to other computer and mathematical occupations "
        "(-12.5%) and is not explained by a change in the mix of employers or job titles; it reflects employers "
        "asking for more experience within the same titles. The decline is concentrated among larger firms and "
        "bigger cities, while industries with moderate software exposure are more insulated."))
    out.append(P(
        "The same study examines the top 100 skills for junior developers. Only three increased in relative demand "
        "compared with senior roles: problem solving, interpersonal communication and mathematics. It finds no "
        "evidence that learning a particular AI or machine-learning skill makes inexperienced developers more "
        "employable. That is a striking result for a market that has poured attention into AI credentials. It "
        "suggests employers are not currently screening juniors for AI tool usage as a distinct signal; they are "
        "screening for the judgement that makes AI output usable."))
    out.append(P(
        "The Stanford Digital Economy Lab study using ADP payroll records reaches a related but distinct conclusion. "
        "Early-career workers aged 22-25 in AI-exposed occupations experienced a 16% relative employment decline "
        "after widespread generative AI adoption, controlling for firm-level shocks, while employment for older "
        "workers remained stable. For 22-25-year-old software developers specifically, headcount is down about 20% "
        "from its late-2022 peak. An August 2026 revision describes a divergence of about 19% by mid-2026 between "
        "highly exposed and less exposed young workers. The authors describe the work as descriptive, not causal; "
        "the payroll data show what happened, not why."))

    out.append(H2("3.2 Canada and the North American gradient"))
    out.append(P(
        "Canadian evidence in this review is thinner and mostly indirect. JetBrains' 2025 survey of 24,534 developers "
        "finds that 66% of Canadian respondents describe the job market as challenging, the most negative national "
        "response in the sample, compared with 57% favourable in Japan. That result is about perceived market "
        "conditions, not measured hiring, but it is consistent with a North American pattern in which tight "
        "senior markets coexist with difficult entry-level searches."))
    out.append(P(
        "Microsoft's 2025 Work Trend Index adds an employer-side signal: 82% of leaders in the Eastern United States "
        "say they plan to hire for AI-focused roles in the next 12-18 months, while 73% of leaders report being "
        "familiar or extremely familiar with AI agents, compared with 45% of employees. The gap is a readiness gap, "
        "not a motivation gap. It also suggests that employers may create new roles faster than they can staff them "
        "with people who understand the tools."))
    out.append(P(
        "The North American picture is therefore split. Aggregate software employment is projected to grow, median pay "
        "is high, and the number of annual openings is large. At the same time, the relative entry-level share has "
        "fallen sharply, the fall is concentrated in large organisations and cities, and candidates are being judged "
        "on problem solving, communication and mathematical reasoning rather than on a catalogue of AI skills. "
        "For a junior, the market is not closed because software is unneeded. It is harder to enter because the "
        "first interview is increasingly a test of judgement that a portfolio of generated code does not demonstrate."))

    out.append(H2("3.3 What the North American evidence implies"))
    out.append(table(
        [
            ["Dimension", "Evidence", "Implication for juniors"],
            ["Aggregate demand", "BLS: +10% 2025-2035; +185,400 jobs; 115,200 annual openings", "The occupation is not shrinking; entry is a competition problem, not a demand disappearance"],
            ["Entry-level share", "Modestino and Westby: -16.3% relative junior postings in 12 months; -12.5% vs other computer/math roles", "Fewer relative seats; experience requirements rise within titles"],
            ["Employment", "Stanford/ADP: -16% for ages 22-25 in exposed roles; about -20% for 22-25 developers since late 2022", "The effect is visible in payroll, not only in postings"],
            ["Skills", "Only problem solving, communication and mathematics rose among top-100 junior skills", "AI tool familiarity is not a substitute for judgement"],
            ["Employer intent", "Microsoft: 82% of Eastern US leaders plan AI-focused hiring; 73% vs 45% agent familiarity", "New AI roles may outpace readiness; training and onboarding are constraints"],
        ],
        [34 * 2.83, 66 * 2.83, CW - 100 * 2.83], font=8.0,
    ))
    out.append(caption("Table 3.1. North American synthesis. Sources: BLS (2025); Modestino and Westby (2025); Brynjolfsson, Chandar and Chen (2025); Microsoft (2025)."))
    out.append(spacer(4))
    out.append(callout(
        "Regional reading",
        "The US is the case where the strongest data and the strongest counter-evidence coexist. Do not generalise "
        "the -16.3% posting estimate to the world, and do not use the BLS projection to argue that entry-level "
        "hiring is normal. The honest summary is: more software jobs overall, fewer relative entry seats, and a "
        "higher bar for demonstrating judgement.", bg=LIGHT, border=ACCENT))
    return out


def europe_section():
    out = [PageBreak(), H1("4. Europe")]
    out.append(H2("4.1 Enterprise adoption: the 20% signal"))
    out.append(P(
        "European enterprise data show a much lower floor than developer surveys. In 2025, 20.0% of EU enterprises "
        "with ten or more employees and self-employed persons used at least one AI technology, up 6.5 percentage "
        "points from 13.5% in 2024 (Eurostat, 2025). Adoption is sharply size-dependent: 55.0% of large enterprises, "
        "30.4% of medium enterprises and 17.0% of small enterprises. The most common technology is analysis of "
        "written language (11.8%), followed by generation of pictures, video or audio (9.6%), generation of written "
        "or spoken language or programming code (8.8%), and speech recognition (7.2%). In the information and "
        "communication sector, 42.23% of enterprises use natural language generation and speech synthesis."))
    out.append(P(
        "The gap between 20% enterprise adoption and 79-85% developer use is one of the most important facts in "
        "this report. Developers are adopting tools faster than organisations are formally deploying them. That "
        "gap creates three issues: shadow use without governance, uneven skill development within teams, and a "
        "hiring market where candidates may have more tool experience than employers have standardised around. "
        "It also means enterprise adoption figures should not be read as the supply of AI-skilled labour. "
        "Individual use can be high while organised, budgeted and audited use remains low."))
    out.append(P(
        "The code-generation category is particularly relevant. At 8.8% of EU enterprises, it is smaller than text "
        "analysis or image generation, but it is the category closest to junior developer work. A low enterprise "
        "share does not mean low individual use; it means that formal deployment is still selective. For early-career "
        "hiring, the implication is that employers will continue to rely on individual demonstrations of skill "
        "until internal standards mature."))

    out.append(H2("4.2 Hiring market and junior perception"))
    out.append(P(
        "The European Transparent IT Job Market Report 2026/2027 analyses more than 35,000 IT job listings and "
        "15,729 survey responses. It finds that 49% of respondents say AI makes it harder for junior developers "
        "to compete, while 28% say it makes things easier. A much larger share, 77%, say employers already ask for "
        "too much experience for entry-level IT roles. Those three figures tell a consistent story: Europeans "
        "perceive a bar that has risen faster than the supply of prepared candidates."))
    out.append(P(
        "The survey is Tier 2 industry research with a large sample, but it is self-reported and cross-sectional. "
        "It cannot establish causality, and the 49% figure includes respondents across seniority. Its value is "
        "directional: it corroborates the vacancy and payroll findings from outside the US and suggests the "
        "experience-bar problem is not a US-only phenomenon."))
    out.append(P(
        "European labour markets also differ in how easily experience can be substituted. Stronger vocational "
        "systems, apprenticeship routes and public-sector hiring norms can preserve entry-level pathways that "
        "market-led hiring narrows. The sources reviewed do not provide a comparable cross-country measure of "
        "junior vacancies for Europe, so the report treats the regional evidence as a caution against single-market "
        "generalisation rather than as a precise estimate."))

    out.append(H2("4.3 Curriculum, policy and the European gap"))
    out.append(P(
        "The European evidence base is stronger on enterprise adoption than on curriculum change. ACM's CS2023 "
        "guidelines are international and have been adopted or adapted by institutions across Europe, but the "
        "sources reviewed do not include a European curriculum census. That is a real limitation: the region with "
        "the most systematic enterprise AI statistics is not the region with the most systematic education statistics."))
    out.append(P(
        "What can be said is that the direction of curriculum change described by ACM applies broadly: move from "
        "syntax-first instruction to comprehension, verification, testing and problem decomposition; treat AI as "
        "a tool that must be governed; and assess process as well as product. The open question is institutional "
        "capacity. Instructors need time, rubrics and assessment designs that cannot be gamed by generating an "
        "plausible solution. Without those changes, a curriculum can mention AI while still rewarding the old "
        "skill of producing code quickly."))

    out.append(H2("4.4 European synthesis"))
    out.append(table(
        [
            ["Question", "Finding", "Confidence"],
            ["Enterprise AI use", "20.0% of EU enterprises in 2025, up from 13.5%; 55.0% large, 17.0% small", "High: official statistics"],
            ["Code-generation use", "8.8% of EU enterprises generate written/spoken language or code", "High: official category, broad definition"],
            ["Junior competition", "49% say AI makes it harder for juniors; 77% say experience requirements are too high", "Moderate: self-reported, cross-sectional"],
            ["Developer adoption", "79% in 2025 and 83% in 2026 (global survey, includes European respondents)", "Moderate: self-reported, sampling differences"],
            ["Curriculum", "CS2023 adds AI coverage; European adoption not measured in the reviewed sources", "Low for Europe specifically"],
        ],
        [40 * 2.83, 86 * 2.83, CW - 126 * 2.83], font=8.0,
    ))
    out.append(caption("Table 4.1. European evidence summary. Confidence reflects source type and coverage, not the accuracy of the underlying estimate."))
    out.append(spacer(4))
    out.append(callout(
        "Regional reading",
        "Europe combines near-saturation individual developer use with selective enterprise deployment and a "
        "perceived entry-level bar that is too high. The regional risk is not that AI will eliminate juniors "
        "en masse, but that formal hiring will keep requiring experience while the skills needed to earn it "
        "are learned informally on the job.", bg=LIGHT, border=TEAL))
    return out


def latam_section():
    out = [PageBreak(), H1("5. Latin America")]
    out.append(H2("5.1 Market scale and the talent pool"))
    out.append(P(
        "Latin America is a large and growing software market with a substantial developer pool. Alcor's 2025 "
        "portrait estimates more than two million developers in the region and about 220,000 STEM graduates "
        "per year, with Mexico, Brazil, Colombia, Argentina and Chile as the main hubs. The regional software "
        "market was projected at $23.5 billion in 2025, with South America alone at $16.3 billion; the region "
        "is also described as having more than 3,000 fintech companies and around 60 unicorns. These figures "
        "come from a commercial research firm and should be treated as market intelligence rather than official "
        "statistics."))
    out.append(P(
        "The scale matters for entry-level hiring in two ways. First, a large graduate pipeline creates a large "
        "candidate pool, which can support volume hiring even when individual roles are fewer. Second, the region's "
        "cost structure makes it attractive for nearshore and offshore delivery, which can create demand for "
        "developers who can work across time zones and in English. Those requirements are themselves skill "
        "filters: a junior who cannot communicate asynchronously or work across a time boundary is less "
        "competitive regardless of local market conditions."))
    out.append(P(
        "The binding constraint for many employers is not raw junior supply but mid-level and senior depth. "
        "Alcor's compensation data show senior engineers earning substantially less than their US counterparts, "
        "with the gap often 40-60% depending on country and role. That gap is an employer benefit, but it also "
        "means the region's talent is priced for a different market. When AI raises output per developer, the "
        "relative cost advantage narrows, and employers may shift toward regions with stronger research and "
        "specialist depth rather than only lower hourly cost."))

    out.append(H2("5.2 AI adoption and hiring patterns"))
    out.append(P(
        "Latin American AI adoption is uneven and concentrated. The region has strong AI research and application "
        "clusters in Mexico, Brazil and Chile, and AI/ML is one of the fastest-growing specialisms. Alcor's "
        "country comparison puts Chile and Mexico at the higher end of its AI-adoption index, while noting "
        "differences in English proficiency and innovation rankings. The sources do not provide a region-wide "
        "share of developers using assistants, so the report does not assign a single regional adoption rate."))
    out.append(P(
        "Hiring appears to follow the global pattern in shape, if not in magnitude. Employers use AI assistants "
        "in delivery, and the tools are most attractive for routine work where cost and speed dominate. That "
        "can displace the most repetitive junior tasks: CRUD screens, simple integrations, test scaffolding and "
        "documentation. It can also raise the value of developers who can own a service end to end, work with "
        "local regulations, and communicate with clients. For a junior, the practical implication is that "
        "domain knowledge and communication are not soft extras in this market; they are part of the deliverable."))

    out.append(H2("5.3 Wages, cost and the nearshore logic"))
    out.append(P(
        "Salary data from Alcor show senior gross annual incomes that are well below US levels: for example, "
        "an AI/ML engineer is reported at $84,600 in Mexico, $72,000 in Colombia, $75,000 in Chile and $66,300 "
        "in Argentina, against $151,800 in the US. A Python developer is reported at $60,000 in Mexico, "
        "$79,800 in Colombia, $75,000 in Chile and $51,600 in Argentina, against $132,000 in the US. These are "
        "gross figures from a single commercial source, before tax and benefits, and should not be used for "
        "precise budgeting."))
    out.append(P(
        "The nearshore logic is strongest where time-zone overlap and language are acceptable. Mexico and Brazil "
        "offer large pools and proximity to the US; Colombia and Argentina offer deep talent in specific roles; "
        "Chile is often cited for innovation and AI adoption. The region's advantage is not that juniors are "
        "cheap for its own sake. It is that employers can combine a large talent pool, a cost structure and "
        "enough cultural and time-zone overlap to run distributed teams. AI changes the economics by raising "
        "output per developer, which reduces the value of pure headcount arbitrage and increases the value of "
        "judgement, ownership and client communication."))

    out.append(H2("5.4 Latin American synthesis"))
    out.append(table(
        [
            ["Dimension", "Evidence", "Implication"],
            ["Talent pool", "2M+ developers; about 220,000 STEM graduates per year", "Large candidate pool; competition may be intense at the entry end"],
            ["Market size", "About $23.5bn in 2025; South America about $16.3bn", "Growing market, but growth is not evenly distributed across countries"],
            ["Cost advantage", "Senior pay 40-60% below US levels depending on country and role", "Cost arbitrage weakens as AI raises output per developer"],
            ["AI specialisation", "AI/ML growing; Mexico, Brazil and Chile strongest in the sources", "Specialist demand may outrun general junior supply"],
            ["Hiring implication", "Routine tasks automate; end-to-end ownership and communication rise", "Portfolio should show owned work, not only generated code"],
        ],
        [38 * 2.83, 74 * 2.83, CW - 112 * 2.83], font=8.0,
    ))
    out.append(caption("Table 5.1. Latin American synthesis. Sources: Alcor (2025); regional market estimates as cited therein."))
    out.append(spacer(4))
    out.append(callout(
        "Regional reading",
        "Latin America is a scale and cost market with a growing specialism gap. The opportunity for a junior is "
        "to move quickly from general production to a valued specialisation, while building the communication "
        "and ownership skills that make distributed work viable.", bg=LIGHT, border=ACCENT))
    return out


def oceania_section():
    out = [PageBreak(), H1("6. Oceania")]
    out.append(H2("6.1 Australia: high hiring intentions, tighter supply"))
    out.append(P(
        "Australia's 2025 technology market remained active on the hiring side. Robert Walters' salary guide reports "
        "that 74% of Australian businesses planned to recruit new staff in 2025, and it lists a junior developer "
        "(0-3 years) at $90,000-$120,000 permanent, averaging $105,000. Senior software roles ranged from "
        "$130,000 to $210,000 depending on stack. The same guide reports strong growth in AI-specific roles: "
        "generative AI engineer +73%, AI manager +45%, AI engineer +36% and AI intern +35% year on year."))
    out.append(P(
        "Those hiring intentions sit alongside a tighter supply picture. Jobs and Skills Australia counted tech "
        "vacancies at a record low of 5,743 in October, and reported that software engineers and developers "
        "were no longer in shortage for the first time in five years. SEEK data show Australian job ads down 6.4% "
        "on the year, while AI appears in 15.5% of Australian technology ads. In other words, the market is not "
        "short of AI interest; it is short of total tech vacancies, and the shortage label has moved off "
        "software engineering."))
    out.append(P(
        "The Australian government's 2025 study, summarized by the Australian Computer Society, found that "
        "entry-level jobs may be more likely to transform than diminish, but that the technology sector may be "
        "among the first to restructure its entry-level intake. One employer told the study that it had shifted "
        "toward more senior hires and fewer juniors as it adopted genAI agents and coding assistants; all of its "
        "engineering teams used GitHub Copilot. The study concluded that entry-level roles should be monitored "
        "closely. That is a rare case of a national skills body naming the exact risk this report examines."))

    out.append(H2("6.2 New Zealand: use without construction"))
    out.append(P(
        "New Zealand's pattern is similar but milder. SEEK reports that AI appears in 19.8% of New Zealand technology "
        "ads, compared with 4.2% of all ads, while Australia's figure is 15.5% of technology ads. PwC's New Zealand "
        "AI Jobs Barometer counted AI-related job ads rising from about 3,900 in 2024 to about 9,600 in 2025, "
        "with AI skills named in 2.7% of postings. Most of those ads ask candidates to use AI, not to build it. "
        "That distinction is crucial: a large share of demand is for augmented productivity, not for new AI "
        "engineering roles."))
    out.append(P(
        "New Zealand's hiring was described as moderate but steady, with organisations facing competition for "
        "experienced tech talent and contract opportunities expected to grow as implementation matures. The "
        "Robert Walters guide lists a junior developer at $70,000-$90,000 permanent and a senior software "
        "developer at $140,000-$180,000. The gap between junior and senior pay is wide, which means the "
        "mid-level transition is the critical filter. A junior who cannot demonstrate independent delivery "
        "may remain stuck at the entry threshold."))

    out.append(H2("6.3 What Oceania shows"))
    out.append(table(
        [
            ["Indicator", "Australia", "New Zealand"],
            ["AI share of technology ads", "15.5%", "19.8%"],
            ["AI share of all ads", "Not reported in the source used", "4.2%"],
            ["AI-related ad growth", "Not reported in the source used", "About 3,900 (2024) to 9,600 (2025)"],
            ["Tech vacancies", "Record low of 5,743 in October", "Not reported in the source used"],
            ["Hiring intentions", "74% of businesses planning to recruit", "Moderate but steady"],
            ["Junior developer salary", "$90,000-$120,000 (avg $105,000)", "$70,000-$90,000"],
            ["AI-specific role growth", "Generative AI engineer +73%; AI manager +45%; AI engineer +36%", "Not reported in the source used"],
        ],
        [52 * 2.83, 58 * 2.83, CW - 110 * 2.83], font=8.0,
    ))
    out.append(caption("Table 6.1. Oceania comparison. Sources: Robert Walters (2025); Jobs and Skills Australia via the Australian Computer Society (2025); SEEK and PwC data as reported by Surat (2026)."))
    out.append(spacer(4))
    out.append(P(
        "The regional lesson is that AI saturation in advertising does not equal a booming entry-level market. "
        "Both countries show strong interest in AI, but also tight or shrinking total tech demand and a "
        "shortage classification that has shifted away from software engineering. The safest interpretation "
        "is selective: AI skills raise the ceiling, but the number of seats is set by the wider tech cycle, "
        "and the junior route is more competitive than the aggregate hiring intentions suggest."))
    return out


def synthesis_section():
    out = [PageBreak(), H1("7. Cross-regional synthesis")]
    out.append(H2("7.1 The four-region comparison"))
    out.append(P(
        "The regions agree on the direction of the shift and differ on the strength of the evidence, the level of "
        "adoption and the offset available to juniors. Table 7.1 compares them. It is a synthesis of the preceding "
        "sections, not a new measurement."))
    out.append(table(
        [
            ["Region", "Adoption evidence", "Entry-level evidence", "Curriculum evidence", "Net read"],
            ["North America", "79-85% developer use; 20.0% EU-style enterprise data not applicable; US enterprise data limited", "Strongest: -16.3% relative junior postings; -16% young payroll; about -20% for 22-25 developers", "CS2023 and ACM guidance are international; US institutions adapting", "High exposure, high pay, sharpest entry-level contraction"],
            ["Europe", "20.0% of enterprises; 55.0% large, 17.0% small; developers 79-83%", "49% say AI makes it harder for juniors; 77% say experience bars too high", "CS2023 applied; no European curriculum census in the sources", "Individual use high, enterprise deployment selective, perception of a too-high bar"],
            ["Latin America", "No region-wide developer rate; AI/ML growing; Mexico, Brazil, Chile leading in commercial indices", "No region-wide junior vacancy series in the sources", "Not measured in the reviewed sources", "Scale and cost advantage; specialism and communication become decisive"],
            ["Oceania", "AI in 15.5% of Australian tech ads and 19.8% of NZ tech ads; use without construction", "Tight total tech demand; record-low vacancies; juniors in short supply relative to senior roles", "Not measured in the reviewed sources", "High interest, modest entry-level expansion; narrow but real opportunity"],
        ],
        [26 * 2.83, 38 * 2.83, 40 * 2.83, 34 * 2.83, CW - 138 * 2.83], font=7.4,
    ))
    out.append(caption("Table 7.1. Cross-regional comparison. Cells summarise the cited evidence; where a region has no comparable series, the table says so rather than interpolating."))

    out.append(H2("7.2 Strength of the evidence"))
    out.append(P(
        "The evidence is not equally strong across regions. North America has the only studies that combine "
        "large vacancy or payroll datasets with a clear pre/post event around ChatGPT. Europe has the best "
        "official enterprise statistics but weaker junior-specific data. Latin America and Oceania have useful "
        "market and salary data but no region-wide entry-level series. A reader should therefore weight the "
        "North American estimates more heavily for causal claims, use the European enterprise data for "
        "deployment context, and treat the Latin American and Oceania figures as market indicators."))
    out.append(figure(FIG + "fig_evidence.png", 160 * 2.83,
                     "Figure 4. Evidence map. The x-axis combines estimates of relative change with different measures; the y-axis is the author's rating of research design. "
                     "Points are not directly comparable. Sources: Modestino and Westby (2025); Brynjolfsson, Chandar and Chen (2025); DevITJobs (2026)."))

    out.append(H2("7.3 Convergences and divergences"))
    out.append(P(
        "<b>Convergences.</b> First, adoption is high among developers and uneven among enterprises. Second, the "
        "entry-level signal is consistently negative or cautious, whether measured by postings, payroll or survey "
        "perception. Third, the skills that gain are cognitive and social: problem solving, communication, "
        "verification, architecture and domain judgement. Fourth, employers say they want AI skills more than "
        "they can currently staff for. Fifth, formal curriculum is moving, but assessment and practice lag."))
    out.append(P(
        "<b>Divergences.</b> The US shows the sharpest measured contraction and the deepest research base. Europe "
        "shows a large gap between individual use and enterprise deployment, with a strong perception of inflated "
        "experience requirements. Latin America offers scale and cost, with less granular data. Oceania shows "
        "high AI mention rates in ads alongside tight total demand and a narrowing shortage classification. "
        "These differences mean that a single global junior strategy would be a mistake. The durable advice is "
        "portable; the specific salary, visa and market timing advice is not."))
    out.append(spacer(4))
    out.append(callout(
        "The synthesis in one paragraph",
        "Generative AI has made production cheaper and judgement more expensive. Developer adoption is now close to "
        "saturation, enterprise adoption is selective, and the entry-level market has absorbed the change by "
        "raising the experience and demonstration bar rather than by eliminating the occupation. The regions "
        "differ in measurement and offset, not in direction. For a junior, the portable strategy is to become "
        "the person who can specify, build, test, explain and improve AI-assisted work.", bg=LIGHT, border=NAVY))
    return out