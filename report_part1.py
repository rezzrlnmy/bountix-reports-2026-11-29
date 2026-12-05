# -*- coding: utf-8 -*-
"""Front matter, executive summary, sections 1 and 2."""

from reportlab.platypus import Paragraph

from rpt_lib import (
    P, B, H1, H2, H3, caption, spacer, rule, callout, table, figure,
    NAVY, ACCENT, TEAL, LIGHT, LIGHT2, GREY, CW, S, make_toc,
)

FIG = "build/"


def page_title(txt):
    return Paragraph(txt, S["h1front"])


def front_matter():
    out = []
    out.append(page_title("Document control"))
    out.append(table(
        [
            ["Item", "Detail"],
            ["Report", "Skill Demand Shifts From Generative AI Assistants Among Junior Software Developers Worldwide"],
            ["Order / bounty", "cmx4yblp902gdkc2pwj87gkpk / cmx4yasei02frkc2pvhrr1f8l"],
            ["Deliverable", "Cited research report, 22-30 pages, with heatmap, original timeline, employer synthesis and career recommendations"],
            ["Period analysed", "2022 to 2026, with forward look to 2030-2035 where sources project"],
            ["Regions", "North America, Europe, Latin America, Oceania (Australia and New Zealand)"],
            ["Population", "Junior and early-career software developers; hiring managers and educators as secondary populations"],
            ["Evidence base", "17 sources: academic and working papers, government and statistical agency data, industry surveys, job-market intelligence, curriculum guidance"],
            ["Data cut-off", "December 2026. Later revisions to the same studies are noted where they change the headline."],
            ["Author", "Research desk"],
            ["Version / status", "1.0 final for order delivery"],
            ["Verification", "Page and word count checked with pypdf; no unresolved template markers; source list cross-checked against in-text citations"],
        ],
        [38 * 2.83, CW - 38 * 2.83], font=8.2,
    ))
    out.append(spacer(8))
    out.append(page_title("How to read this report"))
    out.append(P(
        "The report separates four kinds of statement. <b>Observed findings</b> are attributed to a named source and "
        "carry the source's own sample and period. <b>Author synthesis</b> combines findings across sources; it is "
        "labelled and is not presented as a new measurement. <b>Author-assigned indices</b>, such as the skills-demand "
        "heatmap, are 1-to-5 judgements used to compare trajectories, not estimates of market size. <b>Forward-looking "
        "statements</b> are either projections from a named organisation or recommendations, and are marked as such."))
    out.append(P(
        "Figures 1 to 4 are the report's own exhibits. Figure 1 compiles published adoption rates. Figure 2 is the "
        "skills-demand heatmap. Figure 3 is the original skills-evolution timeline. Figure 4 is an evidence map that "
        "places the main estimates side by side while warning that they use different measures."))
    out.append(callout(
        "Evidence tiers used in this report",
        "Tier 1: peer-reviewed articles, government statistical series and official projections. "
        "Tier 2: large-industry surveys and vendor research with disclosed samples and methodology. "
        "Tier 3: recruiter, aggregator and news summaries of primary data. Tier 3 is used for regional colour "
        "and is labelled. Where sources conflict, the report says so rather than averaging them."))
    out.append(spacer(10))
    out.append(page_title("Contents"))
    out.append(make_toc())
    return out


def exec_summary():
    out = [H1("Executive summary")]
    out.append(P(
        "Generative AI assistants moved from novelty to default infrastructure for junior developers in about three years. "
        "By 2026, 83% of surveyed developers used at least one AI tool, 66% used a coding assistant or coding agent, "
        "and 26% used agents or automated workflows (Stack Overflow, 2026). JetBrains reports 85% regular use among "
        "24,534 developers in 194 countries, with 62% relying on at least one AI coding assistant, agent or editor "
        "(JetBrains, 2025). The practical question for early-career engineers is therefore no longer whether to use "
        "these tools. It is which capabilities become more valuable when production becomes cheap."))
    out.append(P(
        "The labour-market evidence points to a relative shift, not a simple collapse in demand for software. "
        "Analysis of 575,397 online vacancies finds that the number of junior software developer postings fell by "
        "16.3% relative to senior postings in the 12 months after ChatGPT's public release (Modestino and Westby, 2025). "
        "A separate study using ADP payroll records finds a 16% relative employment decline for workers aged 22-25 "
        "in AI-exposed occupations, and about a 20% decline for 22-25-year-old software developers since their "
        "late-2022 peak (Brynjolfsson, Chandar and Chen, 2025). Yet the same period shows continued projected growth: "
        "the US BLS projects 10% growth in software developer employment from 2025 to 2035, or 185,400 net new jobs, "
        "and 115,200 annual openings for bachelor's-level workers (BLS, 2025). The plausible reading is a change in "
        "the entry funnel and in what an entry candidate must demonstrate, not the disappearance of the occupation."))

    out.append(H2("Six findings"))
    out.append(P(
        "<b>1. Adoption is close to saturation; differentiation has moved to skill.</b> Routine use is now the norm in "
        "surveys, while 15-17% of developers still report no use. The variation that matters is in task coverage: "
        "agents reach only about a quarter of developers, and 73% of assistant users work with them daily. Tools are "
        "not the constraint; the quality of direction, review and verification is."))
    out.append(P(
        "<b>2. Entry-level demand is weaker relative to senior demand, even as total demand grows.</b> "
        "The junior-to-senior posting ratio fell after late 2022 and has not recovered on the evidence available. "
        "The decline is concentrated in larger firms and larger cities, and it shows up as employers asking for more "
        "experience within the same job titles rather than only as a change in the mix of titles. That distinction "
        "matters for candidates: the bar moved inside the role."))
    out.append(P(
        "<b>3. The premium shifted from writing code to judging code.</b> DORA reports small individual gains from AI "
        "adoption, including a 2.1% productivity increase per 25% higher adoption, alongside a 1.5% decline in "
        "delivery throughput and a 7.2% decline in stability. Code quality rose 3.4% and review speed 3.1%, but those "
        "gains did not translate into better delivery outcomes. Verification, testing, architecture and problem "
        "framing therefore carry more weight than raw code production."))
    out.append(P(
        "<b>4. Employers say they want AI capability, but the training system has not caught up with the hiring bar.</b> "
        "68% of developers expect employers to require AI proficiency, and 70% of employers in the World Economic "
        "Forum's survey expect to hire staff with new skills. At the same time, 49% of European IT respondents say "
        "AI makes it harder for juniors to compete, 77% say employers ask for too much experience, and leader and "
        "employee familiarity with AI agents differs sharply (73% versus 45% in Microsoft's 2025 index). "
        "Demand for the skill is real; supply of confident, verifiable skill is thinner."))
    out.append(P(
        "<b>5. Region changes the exposure and the offset.</b> Enterprise AI use in the EU reached 20.0% in 2025, "
        "with a 55.0% take-up among large firms and 17.0% among small firms (Eurostat, 2025). In Australia and New "
        "Zealand, AI appears in roughly 15-20% of technology job advertisements, but most of those ads ask for AI use "
        "rather than AI construction. Latin America offers a large, comparatively cost-competitive talent pool and a "
        "fast-growing AI market, with senior pay well below US levels. The US combines the deepest research base, "
        "the highest pay and the sharpest measured entry-level contraction."))
    out.append(P(
        "<b>6. Curriculum is changing, but slowly and unevenly.</b> CS2023 (2024) adds AI coverage and a dedicated "
        "generative AI chapter, and ACM's curriculum guidance describes a shift from writing code to prompting, "
        "comprehending, verifying, editing and testing. Foundational knowledge is still treated as necessary. "
        "The gap is in assessment, capstone practice and the confidence of instructors to grade process rather than "
        "polished output."))

    out.append(H2("What this means for an early-career engineer"))
    out.append(P(
        "The strongest available evidence supports a narrow conclusion: juniors who can only produce code will face a "
        "harder market than juniors who can specify a problem, use a tool well, test the result, explain the trade-off "
        "and work with senior engineers. That is not a return to rote computer science. It is a shift in where value "
        "is created in the junior role. The report therefore recommends three entry pathways, a twelve-month plan "
        "built around verifiable artefacts, and interview preparation that demonstrates judgement rather than speed "
        "alone. Section 12 sets these out in detail."))
    out.append(spacer(4))
    out.append(callout(
        "Bottom line",
        "Expect fewer traditional entry seats and a higher bar per seat. Expect the tools to remain. Build evidence of "
        "judgement: an evaluation harness, a reviewed migration, an incident write-up, a measured adoption experiment. "
        "Those artefacts are more persuasive than a list of prompts.", bg=LIGHT, border=TEAL))
    out.append(P(
        "<i>What would change this conclusion:</i> evidence that agents absorb verification work at scale, employer "
        "returns to structured junior hiring with mentorship, or a sustained reversal in the junior-to-senior posting "
        "ratio. None of these is established in the 2022-2026 sources reviewed."))

    out.append(H1("1. Introduction, scope and method"))
    out.append(H2("1.1 Purpose and research questions"))
    out.append(P(
        "Junior developers now routinely depend on AI pair-programming tools, yet the industry has not settled on what "
        "foundational skills remain essential or which new capabilities employers prioritise. This report addresses "
        "that gap for four regions and five years. It asks five questions."))
    out.extend(B([
        "How did adoption of generative AI assistants and agents change among developers and enterprises between 2022 and 2026?",
        "What happened to the relative demand for junior versus senior software developer work, and where is the evidence strongest?",
        "Which technical and cognitive skills show rising, stable or falling demand in job postings, surveys and curricula?",
        "What do employers say they intend to hire, train and reduce, and where do those intentions conflict?",
        "What entry pathways and capability plans are defensible for a junior engineer entering this market?",
    ]))
    out.append(P(
        "The report is a synthesis, not a primary study. It does not collect new survey data, run a labour-market "
        "model, or claim causal identification from secondary sources. Where a source is correlational or descriptive, "
        "the report says so."))

    out.append(H2("1.2 Scope and definitions"))
    out.append(P(
        "The period is January 2022 to December 2026, with projections to 2030-2035 where a source publishes them. "
        "The regions are North America (United States and Canada), Europe (EU member states plus the United Kingdom "
        "where sources permit), Latin America (Mexico, Brazil, Colombia, Argentina and Chile as the main cases) and "
        "Oceania (Australia and New Zealand). The primary population is software developers in their first three to "
        "five years, including graduates, interns converting to full-time, and career changers in entry-level roles."))
    out.append(P(
        "<b>Junior developer.</b> A role or candidate with less than four years of post-qualification experience, "
        "following the convention used in the vacancy study. <b>AI assistant.</b> A tool that generates, completes, "
        "explains or transforms code or text, including autocomplete, chat and agentic coding tools. <b>Agent.</b> "
        "A system that plans and executes multi-step tasks with tool access, as distinct from a single-turn assistant. "
        "The distinction matters because adoption of agents is much lower than adoption of assistants."))
    out.append(P(
        "The report does not attempt a formal wage index by country. Salary figures are presented as reported by "
        "recruiter and advisory sources, in local or US dollars as stated, and should be read as market indicators "
        "rather than precise benchmarks."))

    out.append(H2("1.3 Method and evidence base"))
    out.append(P(
        "The method was a structured evidence review with six steps: define the question and population; search for "
        "academic, official, industry and job-market sources; extract sample, period, measure and finding; classify "
        "each source by tier; synthesise across sources while preserving disagreement; and separate observed findings "
        "from synthesis and recommendation. Sources were included if they covered 2022-2026, described a named "
        "method and sample, and spoke to at least one research question. Sources were excluded if they were "
        "undisclosed vendor marketing, anonymous commentary, or duplicates of a primary source."))
    out.append(P(
        "Seventeen sources met the criteria. They include peer-reviewed or working papers with administrative or "
        "vacancy data, government projections, a European statistical series, an international employer survey, "
        "large developer and IT surveys, and regional market studies. Table 1.1 summarises the source mix; the full "
        "list, with links, is in the References."))
    out.append(table(
        [
            ["Source tier", "Examples in this report", "Role in the argument"],
            ["Tier 1: academic, official, statistical", "Modestino and Westby vacancy study; Stanford ADP study; ACM CS2023; BLS projections; Eurostat", "Core estimates and official context"],
            ["Tier 2: large surveys and industry research", "Stack Overflow; JetBrains; DORA; WEF; Microsoft Work Trend Index", "Adoption, perception and employer intention"],
            ["Tier 3: regional market and recruiter data", "DevITJobs; Jobs and Skills Australia coverage; Alcor; Robert Walters; SEEK/PwC reporting", "Regional calibration and hiring colour"],
            ["Compilation", "Our World in Data developer AI-use series", "Cross-check on adoption levels"],
        ],
        [42 * 2.83, 66 * 2.83, CW - 108 * 2.83], font=8.0,
    ))
    out.append(caption("Table 1.1. Source tiers. Tier 3 sources are labelled in the text and are not used alone to support a causal claim."))

    out.append(H2("1.4 How to read the numbers"))
    out.append(P(
        "Estimates in this report are not mutually interchangeable. A vacancy study measures employer postings; a payroll "
        "study measures employment; a survey measures self-reported behaviour or opinion. A 16% fall in junior postings "
        "and a 16% fall in young employment can both be true while absolute junior employment rises. The report states "
        "the measure with each figure and avoids converting one into another."))
    out.append(P(
        "The skills-demand heatmap (Figure 2) is an author-assigned 1-to-5 index. It answers a comparative question: "
        "which skills are rising or falling across the period, according to the reviewed evidence. It does not measure "
        "the number of jobs, the wage premium, or the share of postings mentioning a skill. The timeline (Figure 3) "
        "is an original synthesis of dated evidence and practice shifts. The evidence map (Figure 4) places estimates "
        "side by side and rates research design, not effect size."))
    out.append(callout(
        "Key limitation",
        "No source reviewed provides a single global, representative panel of junior developer hiring from 2022 to 2026. "
        "The picture is assembled from the US, EU, Australia, New Zealand and Latin America. Regional totals should not "
        "be extrapolated to countries without a source."))

    out.append(H1("2. The 2022-2026 shift"))
    out.append(H2("2.1 Four waves of adoption"))
    out.append(P(
        "Adoption followed a recognizable sequence: assisted completion, then chat and explanation, then autonomous "
        "agents. Each wave changed the task mix and the employer signal. Figure 1 compiles the published adoption rates "
        "that are comparable across surveys. The series is not a single panel: question wording, samples and years "
        "differ, so the trend is directional."))
    out.append(figure(FIG + "fig_adoption.png", 160 * 2.83,
                     "Figure 1. Share of developers using at least one AI tool, with 2025 daily use. Sources: Stack Overflow Developer Survey 2023-2026 (reference 1); JetBrains State of Developer Ecosystem 2025 (reference 2). The 2026 survey covers 17,464 respondents."))
    out.append(P(
        "The first wave, late 2022 to 2023, was driven by code completion and chat. ChatGPT's public release in "
        "November 2022 made generative assistance a mainstream developer topic within weeks. By the 2023 developer "
        "survey, 44% of respondents reported using AI tools; the following year that figure reached 62%, and 2025 "
        "reached 79%. The 2026 survey reports 83% using at least one tool, with coding assistants at 66%, general "
        "chat at 63%, agents at 26%, and internal company tools at 18%; 17% report no use. JetBrains, using a "
        "different question, reports 85% regular use and 62% reliance on a coding assistant, agent or editor."))
    out.append(P(
        "The second wave, 2023 to 2024, was about integration. Tools moved from side panels into IDEs, pull-request "
        "flows and ticketing systems. Quality concerns surfaced: inconsistent output, weak understanding of complex "
        "code, and the risk that fluent code hides errors. DORA's 2024 report found that 76% of respondents relied "
        "on AI for at least one daily responsibility, while also reporting that AI adoption was associated with "
        "slightly worse delivery stability and throughput despite gains in individual productivity and documentation."))
    out.append(P(
        "The third wave, 2025 to 2026, is agentic. Developers can now delegate multi-step work: run tests, fix failures, "
        "open pull requests, and in some cases iterate without constant supervision. Agents are less common than "
        "assistants (26% in the 2026 Stack Overflow survey) but are where the task displacement is most visible, "
        "because they absorb sequences that previously required a junior's time."))

    out.append(H2("2.2 What changed in the work"))
    out.append(P(
        "The clearest task-level finding is that routine generation was displaced before judgement was. The table "
        "below groups tasks by whether the reviewed evidence shows displacement, stability or augmentation. "
        "It is a synthesis, not a task-level time series."))
    out.append(table(
        [
            ["Task family", "2022-2023", "2024-2026", "Evidence and interpretation"],
            ["Writing boilerplate, getters, schema glue", "Rapidly displaced", "Largely automated", "JetBrains: boilerplate is a top delegation task; DORA: code generation is the most common AI use"],
            ["Writing documentation and commit summaries", "Displaced", "Automated, with review risk", "DORA: documentation quality +7.5%; trust remains uneven"],
            ["Writing first-draft features", "Mixed", "Faster but more review", "DORA: +2.1% individual productivity per 25% adoption; no delivery-performance gain"],
            ["Debugging unfamiliar code", "Augmented", "Augmented, then owned by the engineer", "ACM: verification and comprehension become core; juniors still accountable"],
            ["System design and trade-offs", "Stable", "Rising in relative value", "Modestino and Westby: problem solving is one of only three top-100 junior skills gaining relative demand"],
            ["Code review and quality ownership", "Stable", "Rising", "DORA: review speed +3.1%, but stability -7.2%; review becomes a control point"],
            ["Testing and test design", "Stable", "Rising", "ACM: verification and test authoring remain foundational; AI-written tests need scrutiny"],
            ["Manual code typing and volume", "Baseline", "Falling in value", "Heatmap index declines from 5 to 1; no source measures typing as a standalone wage skill"],
            ["Security and compliance review", "Niche", "Rising", "Stack Overflow: 34.6% use AI for finding or fixing security issues, 37.9% expect to use it more"],
            ["Communication and coordination", "Stable", "Rising", "Modestino and Westby: interpersonal communication is a relative gain; WEF ranks analytical thinking and social skills highest"],
        ],
        [44 * 2.83, 27 * 2.83, 36 * 2.83, CW - 107 * 2.83], font=7.5,
    ))
    out.append(caption("Table 2.1. Task-level synthesis. Categories overlap; a task can be automated at the first draft and still require human ownership."))

    out.append(H2("2.3 Why the hiring response lagged the tool response"))
    out.append(P(
        "Three mechanisms explain the gap between near-saturation tool use and weaker entry-level demand. "
        "First, hiring cycles and experience-based screening lag technology adoption: employers hire for demonstrated "
        "experience, and a candidate with two years of AI-assisted output may look less experienced, not more, unless "
        "they can show judgement. Second, detection and accountability remain human: teams need someone to own "
        "correctness, security and production risk, and that ownership is easier to assign to experienced staff. "
        "Third, measurement lag: posting data reflect requisitions, and requisitions respond to budget, attrition "
        "and skill-mix decisions that may take a year or more."))
    out.append(P(
        "The lag is not uniform. The vacancy study finds the junior-to-senior decline concentrated among larger firms "
        "and larger cities, with more moderate exposure in industries less intertwined with software. That pattern "
        "is consistent with firms having enough engineering depth to absorb AI assistance into existing teams and "
        "less need for an additional junior pair of hands. It also means the entry-level shock is not evenly felt: "
        "smaller firms, less AI-intensive industries and some regions may retain more conventional intake."))
    out.append(P(
        "The policy and curriculum implication is that the bottleneck is not tool access. It is the credibility of "
        "entry-level evidence. If employers cannot distinguish a junior who can direct and verify AI from one who "
        "cannot, they will default to experience proxies. The next sections test that claim across regions and skill domains."))
    return out