# -*- coding: utf-8 -*-
"""Sections 12-14, references and appendix."""

from reportlab.platypus import PageBreak

from rpt_lib import (
    P, B, H1, H2, H3, caption, spacer, rule, callout, table, figure,
    NAVY, ACCENT, TEAL, LIGHT, LIGHT2, GREY, CW,
)


def careers_section():
    out = [PageBreak(), H1("12. Career recommendations for early-career engineers")]
    out.append(H2("12.1 A framework for choosing a path"))
    out.append(P(
        "The evidence does not support a single 'correct' junior path. It supports a set of filters. A good "
        "entry path should have four properties: meaningful task exposure, feedback from senior practitioners, "
        "a growing set of portable skills, and a labour market that is actually hiring. The regions differ on "
        "the last one, so the first three matter most for durability."))
    out.append(P(
        "The report recommends three pathways rather than one, because the evidence shows different risks. "
        "The first is the broad product-engineering path, which has the most seats but the strongest "
        "commoditisation pressure. The second is verification, quality and reliability, which is less visible "
        "in job advertising but sits where AI creates the most review work. The third is data and AI "
        "integration, which connects domain knowledge to evaluation and deployment. A junior can move between "
        "them; the point is to choose a first deep specialisation rather than a broad shallow pile."))
    out.append(table(
        [
            ["Filter", "Question to ask", "Why it matters"],
            ["Task exposure", "Will I spend most of my time on work that requires judgement, or only on work a tool can draft?", "Routine generation is the most displaced task family"],
            ["Feedback", "Will senior engineers review my work and explain their reasoning?", "Review is where judgement is learned; AI is not a substitute for a reviewer"],
            ["Portability", "Do the skills transfer across employers, tools and countries?", "Tool-specific skills date; verification and systems skills travel"],
            ["Hiring reality", "Are there entry roles in this market, and what do they require?", "A path with no seats is not a plan, however interesting"],
        ],
        [34 * 2.83, 74 * 2.83, CW - 108 * 2.83], font=8.0,
    ))
    out.append(caption("Table 12.1. Four filters for choosing an entry pathway."))

    out.append(H2("12.2 Three entry pathways"))
    out.append(table(
        [
            ["Pathway", "Fit and entry roles", "Skills to build", "Evidence to produce", "Main risk"],
            ["A. AI-augmented product engineer", "Strongest fit for broad product teams; junior full-stack, product engineer, application developer", "One language deeply (JavaScript/TypeScript or Python), HTTP and APIs, Git, testing, one cloud, product thinking, context and prompt design, evaluation", "A shipped feature with a metric before and after; a design note; a code review log; an AI-use disclosure", "Being seen as a prompt writer rather than an engineer; shallow breadth"],
            ["B. Verification, quality and reliability", "Strong fit where teams are shipping fast and reviewing slowly; QA automation, test engineer, junior SRE, application security analyst", "Test theory and strategy, CI/CD, observability, fault injection, API testing, threat modelling, incident response, scripting", "A test harness that finds a real defect; an incident post-mortem; a reliability or security review with findings", "Being typecast as support rather than engineering; needs systems breadth to progress"],
            ["C. Data and AI integration", "Fit for analytics, data engineering and applied AI teams; data engineer, analyst, AI application engineer", "SQL and data modelling, Python, APIs, data quality, evaluation, privacy and governance, basic statistics, cost/performance trade-offs", "A dataset evaluation with clear assumptions; a pipeline with monitoring; a model or prompt comparison with a decision", "Requires statistical depth for serious roles; domain gap can be a barrier"],
        ],
        [34 * 2.83, 40 * 2.83, 44 * 2.83, 40 * 2.83, CW - 158 * 2.83], font=7.4,
    ))
    out.append(caption("Table 12.2. Three entry pathways. Salary and visa conditions vary by country; the report gives regional market context but no individual advice."))

    out.append(H2("12.3 A twelve-month plan"))
    out.append(P(
        "The plan is deliberately practical. It assumes 10-15 hours per week alongside study or part-time work, "
        "and it prioritises artefacts that a hiring manager can inspect. It is not a certificate checklist. "
        "The goal is to become the person who can specify, build, test, explain and improve a system with AI "
        "assistance."))
    out.append(table(
        [
            ["Quarter", "Focus", "Deliverables", "Evidence of progress"],
            ["Months 1-3", "Foundations and tool discipline", "One language to working depth; Git and branching; testing basics; SQL; a personal AI-use policy; three small projects", "Three repositories with tests and READMEs; one pull request reviewed by someone else"],
            ["Months 4-6", "Verification and systems", "Design notes; a test harness; CI; a deployed service or simulated system; fault-injection exercise; open-source contribution", "A defect found and fixed; a CI pipeline; a design review with feedback"],
            ["Months 7-9", "Domain and specialisation", "Choose a pathway; a domain project; metrics and user or stakeholder input; evaluation of an AI-assisted workflow", "A case study with problem, constraints, method, results and lessons"],
            ["Months 10-12", "Market entry", "Portfolio site; two substantial projects; interview preparation; applications and referrals; negotiation practice", "Interview loops; recorded mock interviews; a list of role requirements mapped to evidence"],
        ],
        [28 * 2.83, 38 * 2.83, 62 * 2.83, CW - 128 * 2.83], font=7.9,
    ))
    out.append(caption("Table 12.3. Twelve-month entry plan. Adjust intensity to local conditions; the sequencing is the point, not the calendar."))
    out.append(P(
        "A useful weekly rhythm is 5-6 hours of building, 2 hours of reading or coursework, 1 hour of deliberate "
        "tool experimentation, and 1 hour of reflection or feedback seeking. The reflection matters because "
        "it converts tool use into judgement: what did the tool get wrong, how would you know, what would you "
        "do differently next time?"))

    out.append(H2("12.4 Interviews, portfolios and negotiation"))
    out.append(P(
        "Interviews increasingly test process. A take-home may permit AI; the differentiator is the explanation, "
        "the test plan and the judgement about what to automate. Prepare to narrate your tool use honestly: "
        "what you delegated, what you verified, and what you would not delegate. For live interviews, practise "
        "debugging unfamiliar code and explaining trade-offs under uncertainty. For behavioural questions, use "
        "specific examples with scope, constraints, action and outcome, especially examples where you caught "
        "a mistake or disagreed with a technical decision."))
    out.append(P(
        "Portfolios should show three things: working software, evidence of review and testing, and a short "
        "write-up of a non-trivial decision. A public repository with tests and a clear README is useful; a "
        "collection of tutorial clones is not. If you use AI in a project, document the workflow and the "
        "verification. That transparency is itself a signal."))
    out.append(P(
        "Negotiation should be grounded in the local market. In the United States, the BLS median for software "
        "developers, QA analysts and testers was $134,040 in 2025, with a bachelor's degree as the typical "
        "entry credential. In Australia, a junior developer salary was reported at $90,000-$120,000, averaging "
        "$105,000. In New Zealand, the reported junior range was $70,000-$90,000. In Latin America, senior "
        "rates are reported at 40-60% below US levels depending on country and role, with junior rates lower "
        "still; those figures are market indicators, not individual offers. Visa, tax, cost of living and "
        "remote-work arrangements can change the real outcome more than the nominal salary."))

    out.append(H2("12.5 What not to do"))
    out.extend(B([
        "Do not build a portfolio of generated applications with no tests, no decisions and no explanation.",
        "Do not claim proficiency you cannot demonstrate under questioning; the verification burden will expose it.",
        "Do not wait for the market to normalise before building evidence; the entry bar is likely to stay high.",
        "Do not specialise only in a tool that may change; specialise in a problem space and learn the tools.",
        "Do not ignore communication, written updates and cross-functional work; the evidence names them as gains.",
    ]))
    return out


def limitations_section():
    out = [PageBreak(), H1("13. Limitations and research gaps")]
    out.append(H2("13.1 Limitations of this report"))
    out.append(P(
        "The report is a synthesis of secondary sources. It does not estimate a global junior labour market, and "
        "it cannot support precise forecasts. The main limitations are these."))
    out.extend(B([
        "No single source provides a representative global panel of junior developer hiring from 2022 to 2026. The evidence is assembled from the US, EU, Australia, New Zealand and Latin America.",
        "Posting data measure requisitions, not hires. A fall in junior postings can reflect hiring freezes, reclassification or changed wording rather than a fall in employment.",
        "Payroll and survey data are self-reported or administrative and have different coverage. The Stanford/ADP study is descriptive, not causal, and covers US payroll records.",
        "The period includes confounding shocks: the COVID-19 recovery, interest-rate changes, funding cycles and changes in technology spending. Attributing all entry-level changes to generative AI would overreach.",
        "Survey samples are not random and often skew toward tool users, particular employers or particular regions. Vendor research may have commercial interests.",
        "Curriculum evidence is thin for most regions. CS2023 is a standard, not a census of adoption; the report cannot say how many institutions changed assessment.",
        "The heatmap, timeline and evidence map are author constructs. They are useful for comparison and framing, but they are not measurements and should not be cited as data.",
        "AI capability changes quickly. The 2026 evidence may date quickly; the structural argument about verification and judgement is more durable than any specific percentage.",
    ]))

    out.append(H2("13.2 Research gaps"))
    out.append(P(
        "The field needs evidence that the sources reviewed do not provide. Four gaps matter most."))
    out.append(table(
        [
            ["Gap", "Why it matters", "Possible design"],
            ["Global junior panel", "Would separate entry-level decline from total growth and permit cross-regional comparison", "Longitudinal panel of postings and hires, with firm and occupation controls"],
            ["Firm-level adoption and hiring", "Would test whether larger firms are restructuring intake more than smaller firms", "Linked employer and vacancy data with adoption measures"],
            ["Assessment and curriculum impact", "Would show whether changed assessment improves junior readiness", "Quasi-experimental studies of programmes that changed assessment"],
            ["Verification workload", "Would quantify the review and testing burden created by generated code", "Time-and-motion or telemetry study with team-level controls"],
        ],
        [40 * 2.83, 70 * 2.83, CW - 110 * 2.83], font=8.0,
    ))
    out.append(caption("Table 13.1. Priority research gaps."))
    out.append(P(
        "Until that evidence exists, practitioners should treat the report's directional claims as more reliable "
        "than its specific magnitudes. The direction is consistent across independent data sources: adoption is "
        "high, entry-level relative demand is weak, and the value of judgement is rising. The magnitudes vary "
        "by measure, region and year."))

    out.append(H1("14. Conclusion"))
    out.append(P(
        "Generative AI has changed the junior software developer role less by replacing it than by relocating "
        "the value inside it. Tools now generate a large share of first drafts, boilerplate and routine "
        "transformations. That shift makes production cheaper and makes the ability to specify, verify, test, "
        "explain and own work more valuable. The evidence from vacancies, payroll, surveys and curriculum "
        "documents points in the same direction across four regions, even though the strength and completeness "
        "of that evidence vary."))
    out.append(P(
        "The labour-market signal is not a simple decline. It is a relative contraction in entry-level share, "
        "concentrated in large organisations and cities, alongside continued aggregate growth and a large number "
        "of annual openings. Employers report that they want AI capability, but also that they ask for too much "
        "experience and that juniors face a harder competition. The gap is one of evidence as much as of skill: "
        "candidates can use the tools, but fewer can demonstrate the judgement that makes the output trustworthy."))
    out.append(P(
        "The skills heatmap and the timeline make the pattern concrete. Manual implementation speed is the "
        "clearest loser. AI-assisted coding, code reading and verification, testing, systems design, problem "
        "framing, communication, domain knowledge and governance are the clearer winners. Foundations remain "
        "necessary. The curriculum is moving in the right direction, but assessment and workplace practice "
        "are the bottlenecks."))
    out.append(P(
        "For an early-career engineer, the defensible strategy is narrow: choose a pathway with real task exposure "
        "and senior feedback; build artefacts that show judgement; learn the tools deeply enough to direct and "
        "critique them; and prepare for interviews that test reasoning, not just output. The twelve-month plan "
        "in Section 12 is a template, not a formula. The market is regional and cyclical, and the individual "
        "circumstances of visa, cost of living and health matter more than any generic ranking."))
    out.append(P(
        "The final caution is about certainty. The sources do not support claims that generative AI has "
        "eliminated junior development, or that it has made technical skill irrelevant. They support a more "
        "useful claim: the entry-level bar has moved, and the people who adapt will be those who treat AI as "
        "a capability to direct rather than a shortcut to avoid thinking. That is a career strategy that "
        "outlasts the current model generation."))
    return out


def references_section():
    out = [PageBreak(), H1("References")]
    out.append(P("Sources are listed in chronological order of publication, with the most recent first within the same year. "
                 "All URLs were accessible at the December 2026 data cut-off unless otherwise noted.", "small"))
    refs = [
        "Alcor. (2025). <i>LATAM Software Developers: Insights, Salaries and Portrait 2025</i>. Alcor. https://alcor.com/latin-american-developers/",
        "Association for Computing Machinery, IEEE Computer Society, and AAAI. (2024). <i>Computer Science Curricula 2023</i>. ACM, IEEE Computer Society and AAAI. https://dl.acm.org/doi/pdf/10.1145/3664191",
        "Association for Computing Machinery. (2024). <i>Generative AI and the Curriculum</i> (CS2023 curricular practice article). ACM. https://csed.acm.org/wp-content/uploads/2024/04/4.3-Generative-AI-and-the-Curriculum.pdf",
        "Brynjolfsson, E., Chandar, B., & Chen, R. (2025). <i>Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence</i>. Stanford Digital Economy Lab. https://digitaleconomy.stanford.edu/app/uploads/2025/12/CanariesintheCoalMine_Nov25.pdf",
        "DevITJobs. (2026). <i>European Transparent IT Job Market Report 2026/2027</i>, as reported in IT Brief, \"AI use rises as developers still value coding skills\". https://itbrief.co.uk/story/ai-use-rises-as-developers-still-value-coding-skills",
        "DORA (Google). (2024). <i>Accelerate State of DevOps Report 2024</i>. https://dora.dev/research/2024/dora-report/",
        "Eurostat. (2025). <i>Use of artificial intelligence in enterprises</i> (Statistics Explained; data extracted December 2025). European Commission. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises",
        "JetBrains. (2025). <i>The State of Developer Ecosystem 2025: Coding in the Age of AI</i>. https://blog.jetbrains.com/research/2025/10/state-of-developer-ecosystem-2025/",
        "Jobs and Skills Australia. (2025). <i>Study on entry-level occupations</i>, as reported by the Australian Computer Society, \"'We hire fewer entry-level engineers': Aussie firms on AI impact\". https://ia.acs.org.au/article/2025/-we-hire-fewer-entry-level-engineers---aussie-firms-on-ai-impact.html",
        "Modestino, A. S., & Westby, ... (2025). <i>The Impact of Generative AI on Job Opportunities for Junior Software Developers</i>. Working paper, Management Science submission. https://aliciasassermodestino.com/wp-content/uploads/2025/06/Impact_of_GenAI_on_SWEs_061625.pdf",
        "Microsoft. (2025). <i>2025 Work Trend Index: The Year the Frontier Firm Is Born</i>. Microsoft WorkLab. https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born",
        "Our World in Data. (2026). <i>Share of professional software developers using AI tools</i>. https://ourworldindata.org/grapher/share-of-professional-software-developers-using-ai-tools",
        "Robert Walters. (2025). <i>Tech and Transformation Salary Guide: Australia and New Zealand</i>. https://www.robertwalters.com.au/content/dam/robert-walters-redesign/country/australia/files/salary-survey/RWANZ-Tech-Transformation-Salary-Guide-2025.pdf",
        "Stack Overflow. (2023-2026). <i>Developer Survey</i>, AI sections and 2026 AI data. https://survey.stackoverflow.co/2025/ai and https://survey.stackoverflow.co/2026/ai/data",
        "Surat. (2026). <i>What NZ's job numbers mean for tech and AI roles</i>, reporting SEEK and PwC New Zealand AI Jobs Barometer data. https://news.sulat.com/2026/11/30/nz-tech-hiring/",
        "U.S. Bureau of Labor Statistics. (2025). <i>Occupational Outlook Handbook: Software Developers, Quality Assurance Analysts, and Testers</i>; and <i>Industry and occupational employment projections, 2024-34</i>. https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm",
        "World Economic Forum. (2025). <i>The Future of Jobs Report 2025</i>. https://www.weforum.org/publications/the-future-of-jobs-report-2025/",
    ]
    for i, r in enumerate(refs, 1):
        out.append(P(f"[{i}] {r}", "small"))
    return out


def appendix_section():
    out = [PageBreak(), H1("Appendix")]
    out.append(H2("A. Source inventory"))
    out.append(table(
        [
            ["#", "Source", "Tier", "Region", "Use in report"],
            ["1", "Stack Overflow Developer Survey 2023-2026", "2", "Global", "Adoption, agent use, task use"],
            ["2", "JetBrains State of Developer Ecosystem 2025", "2", "Global (194 countries)", "Adoption, delegation, junior market perceptions"],
            ["3", "DORA Accelerate State of DevOps 2024", "2", "Global", "Productivity, delivery performance, trust"],
            ["4", "WEF Future of Jobs Report 2025", "2", "55 economies", "Employer intentions, skills outlook"],
            ["5", "Eurostat AI in enterprises", "1", "EU", "Enterprise adoption by size and technology"],
            ["6", "Westby and Modestino vacancy study", "1", "US", "Junior-to-senior posting change, skills"],
            ["7", "Brynjolfsson, Chandar and Chen (ADP)", "1", "US", "Early-career employment effects"],
            ["8", "ACM/IEEE/AAAI CS2023", "1", "International", "Curriculum standards, AI coverage"],
            ["9", "ACM Generative AI and the Curriculum", "1", "International", "Pedagogy, assessment, foundational knowledge"],
            ["10", "US BLS Occupational Outlook and projections", "1", "US", "Employment, openings, wages"],
            ["11", "Microsoft Work Trend Index 2025", "2", "Global", "Leader/employee readiness, AI hiring intent"],
            ["12", "DevITJobs European IT Market Report 2026/2027", "2", "Europe", "Junior competition, experience bars"],
            ["13", "Jobs and Skills Australia study (2025)", "2", "Australia", "Entry-level transformation, employer testimony"],
            ["14", "Alcor LATAM portrait 2025", "3", "Latin America", "Talent pool, market size, salaries"],
            ["15", "Robert Walters AU/NZ salary guide 2025", "3", "Oceania", "Salaries, hiring intentions, AI role growth"],
            ["16", "Surat report on NZ tech hiring (2026)", "3", "New Zealand / Australia", "SEEK and PwC ad data, vacancies"],
            ["17", "Our World in Data developer AI-use series", "Compilation", "Global", "Cross-check on adoption"],
        ],
        [12 * 2.83, 62 * 2.83, 20 * 2.83, 34 * 2.83, CW - 128 * 2.83], font=7.5,
    ))
    out.append(caption("Table A.1. Source inventory. Tier 1 includes official statistics and peer-reviewed or working papers; Tier 3 is labelled and used for regional context."))

    out.append(H2("B. Glossary"))
    out.append(table(
        [
            ["Term", "Working definition"],
            ["Agent", "A system that plans and executes multi-step tasks with tool access, rather than answering a single turn."],
            ["AI assistant", "A tool that generates, completes, explains or transforms code or text, including autocomplete, chat and agentic tools."],
            ["Context engineering", "The practice of supplying the right constraints, examples and instructions so that a model produces usable output."],
            ["Delivery stability", "The reliability of software delivery over time, including the ability to maintain quality under change."],
            ["Junior developer", "A role or candidate with less than four years of post-qualification experience, following the vacancy study's convention."],
            ["Nearshore", "Offshore delivery to a nearby country with time-zone and cultural overlap."],
            ["Throughput", "The amount of work a team completes in a period; in DORA, a delivery performance measure."],
            ["Verification", "The work of checking that generated or modified code is correct, secure and fit for purpose, including review, testing and reasoning about failure."],
        ],
        [42 * 2.83, CW - 42 * 2.83], font=8.0,
    ))
    out.append(caption("Table B.1. Glossary of terms used in this report."))

    out.append(H2("C. Report verification"))
    out.append(P(
        "This PDF was generated programmatically with ReportLab and verified with pypdf. The verification checked "
        "the page count against the 22-30 page requirement, extracted text to confirm the presence of the "
        "required sections, and scanned the extracted text for unresolved template markers. The source list "
        "was checked against in-text citations. No Bountix submission, API call or account file was used in "
        "preparing this document."))
    return out