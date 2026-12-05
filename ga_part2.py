# -*- coding: utf-8 -*-
"""Sections 4-5: productivity, turnaround, client satisfaction and delivery model."""
from rpt_lib import P, B, H1, H2, H3, table, callout, rule, spacer, figure
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import PageBreak

W = 480


def part2():
    out = []

    # ------------------------------------------------------------------ 4. Evidence
    out.append(H1("4. What the evidence says about productivity and turnaround"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The strongest evidence on generative AI in knowledge work comes from controlled experiments, not from "
        "agency marketing. Those studies agree on a direction and disagree on scale. They also agree on a limit: "
        "the gains are largest for well-specified, verifiable tasks inside the current capability of the model, "
        "and they do not automatically compose into faster, better client projects."))

    out.append(H2("4.1 Two experiments that matter"))
    out.append(P(
        "Noy and Zhang (2023) recruited 453 college-educated professionals and gave each two occupation-specific, "
        "incentivized writing tasks. Half were randomly exposed to ChatGPT (GPT-3.5 at the time). Average time on "
        "the post-treatment task fell by 11 minutes, or 40%, relative to a control group that took an average of "
        "27 minutes. Rated quality rose by 0.45 standard deviations, equivalent to an 18% improvement. The gains "
        "were not confined to one ability band: low-ability workers saw the largest quality improvement, and "
        "time fell across the distribution."))
    out.append(P(
        "Dell'Acqua et al. (2026) ran a preregistered field experiment with 758 knowledge workers at Boston "
        "Consulting Group. Participants completed 18 realistic management-consulting tasks, randomized to no AI, "
        "GPT-4, or GPT-4 with a prompt-engineering overview. Within the set of tasks the authors judged to be "
        "inside the technology's frontier, AI users completed 12.2% more tasks, finished 25.1% faster, and "
        "delivered more than 40% higher quality than the control group. The authors' central contribution is the "
        "\"jagged technological frontier\": tasks that look similar to human workers can be materially better or "
        "worse with AI, even within the same workflow."))
    out.append(table([
        ["Study", "Design and sample", "Task", "Reported outcome", "What it does not show"],
        ["Noy and Zhang (2023), <i>Science</i>", "Preregistered online experiment; 453 college-educated professionals; random exposure to ChatGPT vs control", "Two occupation-specific, incentivized mid-level writing tasks",
         "Time -40% (about 11 minutes); quality +18% (0.45 SD); low-ability workers gained most in quality",
         "Agency production, client review, brand constraints, long-run skill effects, team workflow"],
        ["Dell'Acqua et al. (2026), <i>Organization Science</i>", "Preregistered field experiment; 758 knowledge workers at a global consultancy; three conditions", "18 realistic management-consulting tasks within the AI frontier",
         "12.2% more tasks completed; 25.1% faster; more than 40% higher quality vs control",
         "Tasks outside the frontier; project-level cost; client satisfaction; effects after the novelty period"],
        ["OECD (2023), <i>Employment Outlook</i>", "Review of exposure measures and survey evidence; not a causal estimate", "Occupational task exposure",
         "High-skill, non-routine cognitive occupations are the most exposed; earlier measures predate generative AI",
         "Any claim that exposure equals displacement; the report explicitly warns about this"],
    ], [92, 118, 92, 116, 162], font=7.3))
    out.append(P("Table 3. Selected evidence on generative-AI productivity. The first two are controlled experiments; "
                 "the third is conceptual and is used only to frame the exposure debate. Sources: Noy and Zhang "
                 "(2023); Dell'Acqua et al. (2026); OECD (2023).", "caption"))

    out.append(H2("4.2 Why agency results are smaller and noisier"))
    out.append(P(
        "An agency project is not a writing task. It contains a brief, a strategy position, multiple rounds of "
        "client feedback, production scheduling, legal and brand review, versioning, localization and a delivery "
        "handover. AI can compress the drafting and variation steps, but it does not remove the review steps, and "
        "in some cases it adds a review step because outputs must be checked for hallucination, brand consistency "
        "and disclosure. The net effect on calendar time depends on whether the saved time is redeployed to more "
        "work or absorbed by quality control."))
    out.append(P(
        "Two published practitioner accounts illustrate the range. An in-house agency leader quoted in the IHALC "
        "and Adobe survey described a productivity pilot whose \"gains are pretty small - way less than "
        "anticipated\". A creative director at another in-house agency argued that speed does not equal better "
        "output and that the creative risk is using AI to produce \"content machines\" rather than to reach the "
        "craft faster. These are individual accounts, not measurements, but they are a useful corrective to "
        "tool-vendor claims: the same technology can produce large gains on the task it was tested on and modest "
        "gains in a review-heavy workflow."))
    out.append(P(
        "The mechanism matters for leaders. If AI compresses the first draft but the client still requires three "
        "revision rounds, the agency saves drafting time and spends it on revision. If AI compresses the first "
        "draft and the client accepts it with minor changes, the saving is real. The difference is brief quality, "
        "decision speed and the client's tolerance for AI-assisted work - none of which is captured by a tool "
        "benchmark."))

    out.append(H2("4.3 Turnaround cases"))
    out.append(P(
        "Published cases show where speed gains have been reported. They are selected, they are described by the "
        "parties with an interest in the result, and they rarely include a control group. Table 4 therefore reports "
        "the claimed outcome and the verification status side by side."))
    out.append(table([
        ["Case", "What was done", "Reported outcome", "Verification and limits"],
        ["IPG Health Studio Rx (2024), using Adobe Firefly and Custom Models",
         "A global healthcare production company used holding-company AI tooling to build a new brand identity and a family of character assets",
         "Entire new brand identity in weeks; more than 20 final assets delivered in 10 days; about 5x faster than the previous process",
         "Agency/tool-vendor case study; no control group; \"5x\" compares a defined previous process, not all production"],
        ["IBM brand campaign with Ogilvy and production partner Mirada (2024)",
         "In-house and agency teams used Adobe Firefly to develop initial versions of aquatic characters, then hired a CG artist to finish them",
         "Production of each character cut from 15 working days to two",
         "Trade-press case; one campaign, one character type; the finishing artist remains in the loop, so the gain is pre-production, not whole-asset"],
        ["House of Communication for Coca-Cola (2024)",
         "The agency trained models on past Coca-Cola assets and used custom generative workflows across scripting, rendering and editing",
         "Campaign produced in eight weeks with 20% of a typical budget; production costs down 80%; delivery up 90%; more than 7 billion media impressions in the first week",
         "Agency-published case; no independent audit; cost and time definitions are not disclosed; impressions are not a satisfaction measure"],
        ["WPP plc (2026 annual report)",
         "WPP describes an agentic marketing platform (WPP Open), AI-enabled production and a production playbook that directs teams to the right technology",
         "Target of £500 million annualized gross savings by 2028; 80%+ average CO2e reduction in AI-enabled versus traditional shoots; WPP Open used by tens of thousands of employees",
         "Corporate filing; the savings target includes overhead reduction, real-estate rationalization and a new operating model, not AI alone; it is a target, not a realized result"],
    ], [104, 128, 132, 166], font=7.2))
    out.append(P("Table 4. Published turnaround and cost cases. Outcomes are as reported by the case owner; none has "
                 "been independently audited. Sources: IPG Health Studio Rx via Adobe (2024); IBM/Ogilvy/Mirada via "
                 "The Drum (2024); House of Communication (2024); WPP plc (2026).", "caption"))

    out.append(H2("4.4 How to read the evidence"))
    out.extend(B([
        "<b>Task gains do not sum to project gains.</b> A 40% reduction in drafting time is not a 40% reduction in "
        "project time. Briefing, strategy, review, production and approval remain.",
        "<b>Selection bias runs in both directions.</b> Case studies are chosen for success; experiments choose tasks "
        "that are measurable and, in the consulting study, within the AI frontier. The published literature overstates "
        "the share of work that is both high-value and AI-amenable.",
        "<b>The jagged frontier is the practical constraint.</b> Dell'Acqua et al. find both large gains and degraded "
        "performance on apparently similar tasks. An agency that applies AI uniformly will get inconsistent quality "
        "and must route work by task risk, not by department.",
        "<b>Short time horizons hide skill and quality effects.</b> A six-month pilot can show speed gains while "
        "eroding review depth or the tacit knowledge that catches subtle errors. The experiments cited here mostly "
        "do not measure that.",
    ]))
    out.append(callout(
        "Author's estimate, labelled",
        "A reasonable planning range for AI-assisted creative production is a 10-30% reduction in cost per approved "
        "asset for well-specified, high-volume work, with little or no reduction for ambiguous, high-stakes or "
        "heavily branded work. This is an author's synthesis of the task-level studies and case reports, not a "
        "measured agency average. It should be replaced with the agency's own before-and-after data once a pilot "
        "has a control or a matched comparison.",
        bg=colors.HexColor("#F7F9FC"), border=colors.HexColor("#0F6B6B")))


    # ------------------------------------------------------------------ 5. Client satisfaction
    out.append(H1("5. Client satisfaction and the service-delivery model"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The brief asks for documented outcomes on project turnaround and client satisfaction. The turnaround "
        "evidence is richer than the satisfaction evidence. No public source identified for this report establishes "
        "a causal link between agency AI adoption and client satisfaction. What exists is a consistent pattern: "
        "clients value speed, volume and responsiveness, and they remain demanding about quality, understanding "
        "and strategic partnership. AI can improve the first three; it does not automatically improve the last three."))

    out.append(H2("5.1 What clients and agencies say"))
    out.append(P(
        "Setup's 2024 Marketing Relationship Survey, based on more than 400 client and agency respondents, found "
        "that 81% of agencies and 82% of clients use AI. Dissatisfaction with delivery rose to 48% and became the "
        "leading reason clients end agency partnerships, up 14 percentage points on the previous year. Value was "
        "tied for second. At the same time, 40% of clients said they planned to switch agencies in the next six "
        "months, down 15 points from the prior year, and about 70% planned an agency review by the end of the year. "
        "The picture is not simple: retention pressure is high, but switching intentions eased."))
    out.append(P(
        "Basis Technologies found that 50.9% of agency professionals believed client relationships were more "
        "strained than two years earlier, up from 43.4% in 2024. That is a perception measure, not a satisfaction "
        "score, but it aligns with the client-side finding that delivery has become the fault line. In a separate "
        "client survey commissioned by Up to the Light, 49% of clients said their agency meets and sometimes "
        "exceeds expectations, while 80% said their use of AI in brand marketing was still at an early stage and "
        "80% expected agencies to use AI to speed up creative options and processes. Those client surveys were "
        "commissioned by agencies, so they should be read as practitioner evidence rather than as independent "
        "market research."))

    out.append(H2("5.2 The delivery model under pressure"))
    out.append(P(
        "Most agency revenue is still tied to hours, retainers or project fees that assume a certain level of "
        "input. When AI reduces input per unit of output, the model creates a price problem: the client gets the "
        "same deliverable faster or cheaper, so the agency must either raise the value attached to the work, absorb "
        "the margin, or shift to a different commercial structure. WPP's 2025 annual report describes a production "
        "playbook and an agentic platform intended to connect strategy, creative, media and production; its £500 "
        "million savings target is explicitly a group-level financial framework, not a claim that AI alone pays for "
        "it. That distinction is important: automation savings are real, but they are usually shared with overhead "
        "rationalization, scope changes and volume growth."))
    out.append(P(
        "The service-delivery shift that is visible in the cases is from bespoke, one-off production to a "
        "scalable content model: many variants, rapid localization, faster concept exploration and lower cost per "
        "approved asset. That model rewards agencies with strong briefs, standardized production pipelines and "
        "disciplined review. It disadvantages agencies whose advantage is a small number of bespoke ideas and a "
        "deep client relationship, unless they can package the idea and the relationship as the priced service."))

    out.append(H2("5.3 Where value appears, and where it does not"))
    out.append(table([
        ["Delivery stage", "Likely AI effect", "Client-visible value", "Evidence quality"],
        ["Brief and strategy", "Limited; can improve research synthesis and option generation", "Better-aligned work if the strategy is not compromised", "Low: few controlled studies; strategy is hard to measure"],
        ["Concept and idea generation", "High volume of options, faster exploration", "More choice for clients; risk of generic or derivative output", "Moderate: case reports and experiments on concepting tasks"],
        ["Drafting and copy", "High: 40% time reduction in writing tasks; 61.4% of agency professionals draft with AI", "Faster first reads, more variants", "Moderate: strong task experiments, weaker project evidence"],
        ["Visual production", "Moderate to high for concept and variants; lower for final hero assets", "Faster pre-production and localization; final craft still human", "Moderate: case reports (15 days to two per character; 10 days for 20+ assets)"],
        ["Review, QA and compliance", "Variable; can assist checking but adds a new failure mode", "Depends on process design; can protect or erode trust", "Low: quality control is the most cited challenge (35% of SMEs)"],
        ["Client relationship and accountability", "Minimal direct effect", "The core of retention; AI-assisted transparency can help if disclosed", "Low: no causal evidence in this review"],
    ], [92, 132, 150, 156], font=7.3))
    out.append(P("Table 5. Where AI is likely to add value across the service-delivery chain. The ratings are the "
                 "author's synthesis of the cited evidence, not measured effects.", "caption"))

    out.append(H2("5.4 A scorecard agencies can actually use"))
    out.append(P(
        "If leadership wants a defensible read on whether AI is improving the business, it should track a small "
        "set of metrics together. Turnaround time alone can improve while quality or client trust falls. Cost per "
        "approved asset alone can improve while the agency sells less work. Client satisfaction alone can be flat "
        "while internal costs collapse, which may be profitable for a year and fragile after a key client leaves."))
    out.extend(B([
        "<b>Turnaround:</b> median and 90th-percentile days from approved brief to client-ready deliverable, by "
        "service line and client.",
        "<b>Rework:</b> percentage of assets requiring a second full review cycle, and hours of rework per 100 "
        "approved assets.",
        "<b>Cost per approved asset:</b> fully loaded labor, tools, review and production cost divided by assets "
        "that pass without a change order.",
        "<b>Client satisfaction:</b> the same survey instrument over time, with delivery, strategy and partnership "
        "subscores, not a single overall score.",
        "<b>Retention and capability:</b> voluntary turnover by level, internal promotion rate, and the share of "
        "junior staff completing a defined AI-augmented project with human review.",
        "<b>Disclosure and risk:</b> share of client-facing assets with provenance or disclosure handled, and the "
        "number of brand-safety or legal incidents.",
    ]))
    out.append(P(
        "These are not novel metrics; they are a disciplined combination. Their value is that they force the agency "
        "to distinguish speed from quality and cost from value. A single \"AI productivity\" number would hide the "
        "trade-offs that determine whether the adoption is sustainable."))

    return out