# -*- coding: utf-8 -*-
"""Sections 8-11: heatmap, timeline, employer hiring synthesis, curriculum."""

from reportlab.platypus import PageBreak

from rpt_lib import (
    P, B, H1, H2, H3, caption, spacer, rule, callout, table, figure,
    NAVY, ACCENT, TEAL, LIGHT, LIGHT2, GREY, CW,
)

FIG = "build/"


def heatmap_section():
    out = [PageBreak(), H1("8. Skills-demand heatmap")]
    out.append(H2("8.1 How the index was built"))
    out.append(P(
        "The heatmap is an author-assigned demand index, not a measured statistic. It answers a comparative "
        "question: across 2022-2026, which skills rose, held steady or fell in the reviewed evidence? Each of "
        "the 14 skills was rated independently for each period on a 1-to-5 scale. The scale is anchored as "
        "follows: 5 means sharply rising, with new requirements or large relative gains; 4 means rising; "
        "3 means stable and structurally important; 2 means softening; 1 means falling. Ratings were informed "
        "by the vacancy study, the payroll study, the large developer surveys, DORA, the employer surveys and "
        "the curriculum sources, but they are judgements about trajectory."))
    out.append(P(
        "The index deliberately separates production skills from judgement skills. If every skill were rated by "
        "raw growth, the heatmap would be flat and uninformative. The interesting pattern is the divergence: "
        "manual implementation speed falls while verification, systems design, communication and governance "
        "rise. That divergence is the report's central skills claim."))
    out.append(table(
        [
            ["Scale", "Meaning", "Typical evidence signal"],
            ["5", "Sharply rising", "New requirement in postings or curricula; large relative gain in the evidence"],
            ["4", "Rising", "Consistent gain across at least two independent sources"],
            ["3", "Stable / structurally important", "Remains required, but the relative premium is flat"],
            ["2", "Softening", "Less frequently a differentiator; still needed for the role"],
            ["1", "Falling", "Explicitly displaced or de-emphasised in the evidence"],
        ],
        [22 * 2.83, 52 * 2.83, CW - 74 * 2.83], font=8.1,
    ))
    out.append(caption("Table 8.1. Scale anchors for the author-assigned heatmap index."))

    out.append(H2("8.2 The heatmap"))
    out.append(figure(FIG + "fig_heatmap.png", 165 * 2.83,
                     "Figure 2. Skills-demand heatmap, 14 skills across 2022-2026. Values are author-assigned 1-to-5 demand indices based on the cited evidence. "
                     "The index compares trajectories, not absolute market size or wages. Source: author's synthesis of references 1-17."))

    out.append(H2("8.3 What the heatmap shows"))
    out.append(P(
        "<b>Production fell; judgement rose.</b> Manual implementation speed is the only skill rated 5 in 2022 and 1 "
        "in 2026. No other skill moves that far. AI-assisted coding and context engineering rises from 2 to 5, "
        "but that is partly a definitional effect: the skill is new, so it has no 2022 baseline. The more "
        "robust story is the rise of code reading, review and verification (2 to 5), testing and reliability "
        "(2 to 5), systems design (2 to 5), problem framing (2 to 5), communication (2 to 5), learning agility "
        "(2 to 5) and governance (1 to 5)."))
    out.append(P(
        "<b>Foundations did not fall.</b> Mathematical and algorithmic foundations stay at 3-4. Data literacy and "
        "query work rise from 3 to 5. Security rises from 2 to 5. Cloud and platform fundamentals rise from 2 to 4. "
        "Domain and product knowledge rise from 2 to 5. These are not replacement skills for AI; they are the "
        "skills needed to decide what the AI should produce and whether the result is acceptable."))
    out.append(P(
        "<b>The heatmap is a hierarchy, not a checklist.</b> A junior who scores high on implementation speed but "
        "low on verification is now in a weaker position than a junior with the opposite profile, even if the "
        "second candidate writes less code. The heatmap is therefore useful for prioritisation, not for "
        "self-assessment alone. It should be paired with evidence of work: a review, a test plan, an architecture "
        "note, an incident post-mortem."))
    out.append(table(
        [
            ["Skill cluster", "2022 to 2026", "Dominant evidence", "What to demonstrate"],
            ["AI-assisted coding and context", "2 to 5", "Stack Overflow 2026; JetBrains 2025", "A worked task with prompts, constraints and a verified result"],
            ["Code reading, review, verification", "2 to 5", "ACM; DORA; Modestino and Westby", "A review with defects found and severity reasoning"],
            ["Testing and reliability", "2 to 5", "ACM; DORA; Stanford study on verification burden", "A test strategy and a fault-injection example"],
            ["Systems design and architecture", "2 to 5", "Modestino and Westby; ACM", "A design note covering trade-offs and failure modes"],
            ["Data literacy and query work", "3 to 5", "BLS skill data; industry surveys", "A dataset analysis with assumptions stated"],
            ["Security and secure design", "2 to 5", "Stack Overflow 2026; ACM; enterprise guidance", "A threat model or secure-change review"],
            ["Cloud and platform fundamentals", "2 to 4", "JetBrains; industry surveys", "An deployed or simulated service with observability"],
            ["Problem framing and requirements", "2 to 5", "Modestino and Westby; WEF", "A one-page problem statement with success criteria"],
            ["Communication and collaboration", "2 to 5", "Modestino and Westby; WEF", "A written update and a cross-functional negotiation"],
            ["Domain and product knowledge", "2 to 5", "Alcor; regional market studies", "A product or domain artefact tied to a real context"],
            ["Mathematical and algorithmic foundations", "3 to 4", "ACM; BLS", "A proof, complexity analysis or algorithmic trade-off note"],
            ["Learning agility", "2 to 5", "WEF; Microsoft", "A documented rapid ramp on an unfamiliar stack"],
            ["AI governance, ethics and risk", "1 to 5", "ACM; Eurostat; employer guidance", "A risk assessment or governance checklist"],
            ["Manual implementation speed", "5 to 1", "JetBrains delegation data; DORA; ACM", "Not a target; speed without judgement is a liability"],
        ],
        [45 * 2.83, 24 * 2.83, 48 * 2.83, CW - 117 * 2.83], font=7.6,
    ))
    out.append(caption("Table 8.2. Skill clusters, index movement and evidence. The index is author-assigned; the evidence column identifies the main basis."))
    return out


def timeline_section():
    out = [PageBreak(), H1("9. An original skills-evolution timeline")]
    out.append(H2("9.1 Why this exhibit is original"))
    out.append(P(
        "The timeline in Figure 3 is the report's own synthesis. It is not a figure from any source. It dates "
        "the shifts that the cited sources document and orders them by the period in which the evidence or "
        "practice change becomes visible. The purpose is to show how tooling, hiring and curriculum moved at "
        "different speeds: tooling fastest, hiring slowest, curriculum in between but uneven."))
    out.append(P(
        "Each entry marks an evidence or practice shift, not a measured skill level. The timeline deliberately "
        "uses overlapping periods because the sources are annual or quarterly and because adoption, hiring and "
        "teaching do not change on the same date. Where a source gives a precise year, the entry uses that year; "
        "where the evidence is a range, the entry says so."))
    out.append(figure(FIG + "fig_timeline.png", 165 * 2.83,
                     "Figure 3. Original skills-evolution timeline, 2022-2026. Entries are the author's synthesis of the cited sources; "
                     "they mark evidence or practice shifts, not measured skill levels."))

    out.append(H2("9.2 Reading the timeline"))
    out.append(P(
        "<b>Phase 1, late 2022 to 2023: tooling becomes ordinary.</b> ChatGPT's release and the arrival of general "
        "availability coding assistants changed what a junior could produce in an hour. The hiring response was "
        "not immediate. The junior share of postings began to fall, but employers still described experience "
        "as the main screen. Curriculum responses were early and mostly advisory."))
    out.append(P(
        "<b>Phase 2, 2024: evidence arrives and the experience bar rises.</b> DORA provided the first large-scale "
        "evidence that individual productivity gains coexist with delivery-stability costs. The vacancy study "
        "quantified the junior-to-senior shift. Employers began to ask for more experience within existing titles. "
        "Curricula started to address AI explicitly, but most changes were to content, not to assessment."))
    out.append(P(
        "<b>Phase 3, 2025: agents and early-career evidence.</b> Adoption reached 79-85% in major surveys; agents "
        "entered common use; the Stanford ADP study documented relative employment declines for young workers "
        "in exposed occupations. Employers increasingly described AI proficiency as an expectation, not a bonus. "
        "Curriculum guidance moved toward verification, review and evaluation."))
    out.append(P(
        "<b>Phase 4, 2026: the market re-rates the junior.</b> 83% use at least one tool and 26% use agents. "
        "The scarce junior skill is the ability to supervise generated work: specify, test, review, explain and "
        "own. Entry-level hiring remains selective, but the occupation is still projected to grow. The "
        "curriculum gap is now about assessment and workplace evidence, not about whether AI should be taught."))

    out.append(H2("9.3 What the timeline implies"))
    out.append(P(
        "The sequence matters for advice. A junior who learns tools first and judgement second will be "
        "commoditised. A junior who learns judgement first and tools second will be slower to produce but more "
        "durable. The evidence does not support waiting for tools to become obsolete; it supports learning them "
        "while building the ability to evaluate their output. That is why the recommended plan in Section 12 "
        "pairs weekly tool practice with artefacts that require judgement."))
    out.append(P(
        "The timeline also explains why simple predictions have failed. Anyone who said in late 2022 that "
        "generative AI would eliminate entry-level coding within a year was reading the tool capability curve, "
        "not the hiring, accountability and curriculum curves. Anyone who said nothing would change ignored the "
        "tool curve. The truth is a phase shift in the entry task: from producing code to supervising code "
        "production. That shift is visible in the timeline and in the skills heatmap."))
    out.append(callout(
        "Timeline caveat",
        "The timeline is a synthesis, not a dated dataset. Entries are placed by the period in which evidence "
        "or practice becomes visible, which can lag the underlying change by months. Use it for sequence and "
        "framing, not for precise timing.", bg=LIGHT, border=ACCENT))
    return out


def hiring_section():
    out = [PageBreak(), H1("10. Employer hiring-intention synthesis")]
    out.append(H2("10.1 What employers and developers say"))
    out.append(P(
        "Employer evidence comes from several designs: international employer surveys, developer surveys that ask "
        "about expectations, job-posting analysis and payroll data. They answer different questions. Table 10.1 "
        "separates them and records the limitation of each."))
    out.append(table(
        [
            ["Source", "Sample and period", "Finding relevant to entry-level hiring", "Limitation"],
            ["WEF Future of Jobs 2025", "About 1,000 employers, 14 million workers, 55 economies; 2025 survey, horizon 2030", "70% expect to hire staff with new skills; 85% plan to upskill; 40% expect to reduce staff where AI automates tasks; 50% plan to transition staff", "Employer expectation, not observed hiring; self-reported"],
            ["Microsoft Work Trend Index 2025", "Global survey and productivity data, 2025", "82% of Eastern US leaders plan AI-focused hiring in 12-18 months; 73% vs 45% leader/employee agent familiarity; 83% say AI enables earlier complex work", "Regional and leader-weighted; not a junior-specific measure"],
            ["JetBrains State of Developer Ecosystem 2025", "24,534 developers, 194 countries, Apr-Jun 2025", "68% expect employers to require AI proficiency; 61% of juniors find the market challenging; 66% say current metrics do not reflect their contribution", "Developer perception; vendor field; self-reported"],
            ["DevITJobs European IT Market Report 2026/2027", "35,000+ listings and 15,729 survey responses; 2026", "49% say AI makes it harder for juniors to compete; 28% say easier; 77% say employers ask for too much experience", "Self-reported, cross-sectional; seniority mix not isolated"],
            ["Modestino and Westby (vacancy study)", "575,397 vacancies, 54,456 cells, Nov 2022-2023", "Junior-to-senior posting ratio falls 16.3% relative in 12 months; employers raise experience within titles", "US online postings only; requisitions, not hires"],
            ["DORA 2024", "Large software-profession sample, 2024", "76% rely on AI for at least one daily responsibility; individual gains coexist with lower delivery stability; 39.2% have little or no trust in AI", "Self-reported productivity; correlation, not causation"],
            ["Stanford/ADP (Canaries)", "ADP payroll records through 2025-2026", "16% relative employment decline for ages 22-25 in exposed occupations; about 20% for 22-25 developers since late 2022", "Descriptive, not causal; US payroll coverage"],
            ["Jobs and Skills Australia 2025", "National skills analysis and employer consultation, Aug 2025", "Entry-level jobs may transform more than diminish; technology may be first to restructure entry intake; employer reports fewer junior hires", "Mixed methods; forward-looking; employer testimony"],
        ],
        [38 * 2.83, 38 * 2.83, 58 * 2.83, CW - 134 * 2.83], font=7.3,
    ))
    out.append(caption("Table 10.1. Employer and market evidence on entry-level hiring. Sources as listed; full references at the end of the report."))

    out.append(H2("10.2 Where the evidence contradicts itself"))
    out.append(P(
        "<b>Hire more versus reduce staff.</b> WEF reports that 70% of employers expect to hire staff with new "
        "skills while 40% expect to reduce staff where AI can automate tasks. These are not necessarily "
        "contradictory: a firm can reduce routine roles and add specialised ones. The practical question is "
        "whether the new roles are entry-level. The evidence reviewed does not establish that they are. "
        "Many new AI roles may require prior experience, which would leave juniors facing a net reduction "
        "in accessible seats even in a growing total."))
    out.append(P(
        "<b>Upskilling 85% versus hiring new 70%.</b> A large share of employers plan to develop existing staff, "
        "which is consistent with a preference for experience over external juniors. If upskilling targets "
        "mid-level and senior engineers, it does not solve the entry-level pipeline. The sources do not "
        "break down upskilling by level, so this remains an interpretation."))
    out.append(P(
        "<b>Individual productivity versus delivery stability.</b> DORA finds gains for individuals and small "
        "quality gains, but lower throughput and stability. The reconciliation is that AI improves task "
        "execution while increasing the volume of code that must be reviewed, tested and secured. If the "
        "review capacity does not scale, system-level performance can fall even as individual output rises. "
        "That is a team-design problem, and it is one reason juniors who can design reviews and tests are "
        "more valuable than juniors who can write more code."))
    out.append(P(
        "<b>Employers want AI skills versus candidates cannot prove them.</b> The expectation is widely stated. "
        "The shortage is evidentiary: a candidate who has used a tool for two years may not be able to explain "
        "failure modes, evaluate output or take responsibility. Employers default to experience proxies when "
        "the signal is weak. This is the central hiring problem of the period."))

    out.append(H2("10.3 Hiring intentions by firm and region"))
    out.append(P(
        "The vacancy study finds the junior-to-senior decline concentrated among larger firms and bigger cities. "
        "Large firms have more engineering depth, more reviewers and more capacity to absorb AI assistance "
        "into existing teams; they also have more incentive to protect quality and risk. Smaller firms may "
        "retain more conventional intake because they cannot spare the senior review time, or because they "
        "are less AI-intensive. The sources do not provide a clean firm-size hiring series for Europe, "
        "Latin America or Oceania, so this pattern should be treated as a US-anchored finding with regional "
        "plausibility, not a universal law."))
    out.append(P(
        "Regionally, the European survey suggests the experience-bar problem is common, not US-specific. "
        "Oceania shows high AI mention rates but tight total demand. Latin America shows scale and cost "
        "advantage, with less published junior-specific data. The common thread is that employers are "
        "shifting the entry bar toward judgement, and the availability of that evidence varies by market."))

    out.append(H2("10.4 What this means for candidates"))
    out.extend(B([
        "Treat AI tool use as table stakes, not a differentiator. The differentiator is evidence of judgement.",
        "Prepare to explain a failure: a model output that was wrong, how you detected it, and what you changed.",
        "Bring artefacts that show process: a design note, a test plan, a review, an incident write-up, an evaluation.",
        "Expect experience questions to be sharper, not softer. Prepare concrete stories with scope, constraints and outcomes.",
        "Do not assume that a certificate in an AI tool substitutes for a verified engineering result.",
    ]))
    out.append(callout(
        "Hiring synthesis in one line",
        "Employers are not rejecting AI; they are rejecting unearned confidence. The hiring bar has moved from "
        "output to oversight.", bg=LIGHT, border=TEAL))
    return out


def curriculum_section():
    out = [PageBreak(), H1("11. Curriculum and the workforce pipeline")]
    out.append(H2("11.1 Standards: what CS2023 changed"))
    out.append(P(
        "The ACM/IEEE/AAAI Computer Science Curricula 2023, published in January 2024, is the current "
        "international reference. It defines 17 knowledge areas and a competency framework, and it expands "
        "artificial intelligence from a smaller knowledge area in CS2013 to a substantial core requirement. "
        "The revision process involved 182 educators from 30 countries. It includes a chapter on generative "
        "AI in introductory programming and a curricular practice article on generative AI and the curriculum."))
    out.append(P(
        "Importantly, CS2023 is explicit that it is too early to predict the effects of generative AI on "
        "computer science education. Its gen AI content is described as a speculative exercise, not a forecast. "
        "That caution is appropriate. The guidelines identify directions: AI literacy and critical thinking for "
        "every student, exposure to deployed generative models including LLMs, attention to bias and evaluation, "
        "and connections between AI, data science and software engineering. They do not prescribe a single course."))
    out.append(P(
        "The ACM curricular practice article makes the pedagogical claim that matters most: the skill set expected "
        "of students is changing, but the foundational knowledge they need is not. It describes a shift from "
        "learning to program by writing, with reliance on syntax, toward learning to program by prompting, "
        "comprehending, verifying, editing, modifying and testing code. Problem decomposition is likely to see "
        "increased focus. Those are higher-order activities, and they are harder to assess automatically."))

    out.append(H2("11.2 Assessment is the binding constraint"))
    out.append(P(
        "Curriculum documents can change in a year. Assessment changes more slowly because it is tied to "
        "accreditation, grading calendars, instructor workload and institutional risk. If an exam asks students "
        "to produce a correct program, a generative tool can produce a plausible answer. If an exam asks "
        "students to explain why a design fails, to find the defect in an unfamiliar codebase, or to justify a "
        "test strategy, the tool is less decisive."))
    out.append(P(
        "The practical assessment shifts described in the sources include: oral defences and walkthroughs; "
        "in-lab debugging and modification; take-home tasks with an AI-use policy and a process log; evaluation "
        "tasks in which students critique or improve generated work; and portfolio review with reflection. "
        "Each shift rewards understanding and makes responsible tool use visible. Each also requires training "
        "and markers who can judge process, which is the real cost."))
    out.append(P(
        "There is also an equity dimension. Students with paid tools, fast internet and prior exposure may "
        "benefit more from AI-assisted learning than others. Institutions that ban tools outright may widen "
        "the gap by removing a common scaffold; institutions that adopt without support may reward access "
        "rather than learning. The sources do not resolve this, but it is a design constraint for any curriculum change."))

    out.append(H2("11.3 Employers, bootcamps and on-the-job learning"))
    out.append(P(
        "Formal curricula are only one pipeline. Employers run academies, onboarding and internal certification; "
        "bootcamps and online platforms market AI-assisted learning; and the job itself is a training environment. "
        "The evidence on these routes is weaker than the evidence on degrees and surveys. What can be said is "
        "that employers who restructure entry-level intake are also changing the training environment: fewer "
        "junior seats means fewer apprenticeships, which makes the remaining seats more valuable and the "
        "mentorship more important."))
    out.append(P(
        "For individuals, the implication is to create the apprenticeship that the market is not providing. "
        "That can mean open-source contributions with review, a part-time internship, a research assistantship, "
        "or a self-directed project with a real user and a rigorous evaluation. The artefact matters more than "
        "the label: a reviewed contribution is evidence of working with others, and a measured project is "
        "evidence of judgement."))

    out.append(H2("11.4 Curriculum recommendations"))
    out.append(table(
        [
            ["Actor", "Recommendation", "Why"],
            ["Universities", "Assess process and judgement: oral defences, in-lab debugging, critique of generated work", "Output-only assessment is gameable and no longer reflects the job"],
            ["Universities", "Make AI use explicit, with a policy and a disclosure norm", "Clear boundaries separate learning from plagiarism and build responsible use"],
            ["Employers", "Fund structured junior onboarding with review capacity, not just tools", "AI increases review load; without reviewers, juniors produce unverified work"],
            ["Employers", "Define entry-level criteria around verification, testing and communication", "The evidence says the bar is moving to these skills"],
            ["Governments and standards bodies", "Invest in junior-specific labour-market data", "The evidence base lacks a global junior panel; policy is flying partly blind"],
        ],
        [34 * 2.83, 74 * 2.83, CW - 108 * 2.83], font=8.0,
    ))
    out.append(caption("Table 11.1. Curriculum and pipeline recommendations. These are author recommendations derived from the cited evidence, not findings."))
    out.append(P(
        "The curriculum conclusion is deliberately modest. The field is too new for confident predictions. "
        "What the evidence supports is a direction: keep the foundations, add AI literacy, and change assessment "
        "so that it measures the judgement the tools cannot supply. Institutions that only add AI content "
        "without changing assessment will produce graduates who can use the tools but cannot be trusted with them."))
    return out