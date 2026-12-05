# -*- coding: utf-8 -*-
"""Sections 6-9, references and appendix."""
from rpt_lib import P, B, H1, H2, H3, table, callout, rule, spacer, figure, S
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.platypus import PageBreak

W = 480


def part3():
    out = []

    # ------------------------------------------------------------------ 6. Framework
    out.append(H1("6. An original framework: augmented, scaled, substituted and stalled"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The evidence in this report is mostly task-level. That is useful for procurement and process design, but "
        "it is not directly actionable for a staffing or pricing decision, which happens at the level of roles and "
        "project bundles. This section offers a simple four-quadrant framework to bridge that gap. It is the "
        "report's original contribution. It is a heuristic, not a validated psychometric instrument, and it has not "
        "been tested on a sample of agencies. Its purpose is to force a conversation about three questions that "
        "adoption roadmaps often skip: what work is being automated, who remains accountable for the output, and "
        "which tasks are also the training ground for the next generation of practitioners."))

    out.append(H2("6.1 The two axes"))
    out.append(P(
        "The framework uses two axes. <b>Substitution potential</b> is the extent to which current AI can produce a "
        "usable output for the task without a human generating the core content. It is higher for well-specified, "
        "high-volume, easily checked work and lower for ambiguous, high-stakes or relationship-dependent work. "
        "<b>Human accountability</b> is the extent to which a named person must own, explain or sign off the output. "
        "It is higher when the client, a regulator, a brand or a colleague can reasonably ask \"who is responsible "
        "for this?\" and when the cost of a silent error is high."))
    out.append(P(
        "The quadrants are not job titles. Most roles contain work in more than one quadrant, and the same task can "
        "move between them as tools improve. The useful unit of analysis is therefore the task or task bundle, "
        "with the role as context."))

    out.append(table([
        ["Quadrant", "Definition", "Typical work", "Default operating model"],
        ["Augmented Craft", "Low substitution potential, high human accountability", "Strategy, creative direction, editorial judgment, client relationship, final art direction",
         "AI for research, options and drafting; a named human owns the idea, the rationale and the delivery. No AI-only sign-off."],
        ["Scaled Production", "High substitution potential, low human accountability at the unit level", "Format variants, resizing, captioning, basic localization, asset tagging, first-pass transcription",
         "AI produces at volume; a human verifies against a checklist and samples output. Re-deploy saved time to higher-value work."],
        ["Shadow Substitution", "High substitution potential, high accountability and developmental value", "Junior research summaries, routine reporting, first-draft copy, basic retouching, QA checks",
         "Do not simply remove the task. Decompose it: AI does the volume, a senior does a structured review, and a junior owns a defined, supervised output."],
        ["Firm-side Friction", "Low substitution potential, low accountability", "Scheduling, expense claims, internal admin, document routing",
         "Automate the friction without changing the client-facing team. Measure time saved, not output quality."],
    ], [78, 104, 150, 176], font=7.4))
    out.append(P("Table 6. The four-quadrant agency work framework. Author's framework; heuristic, not empirically "
                 "validated. Quadrant placement should be set per task, not per job title.", "caption"))

    out.append(H2("6.2 How to place a task"))
    out.append(P(
        "Five criteria do most of the work. They are deliberately simple so that a team can apply them in a workshop."))
    out.extend(B([
        "<b>Repetition and volume.</b> Is the task repeated many times with similar inputs? High repetition raises "
        "substitution potential, but only if the inputs are genuinely similar.",
        "<b>Verifiability.</b> Can a reviewer check the output cheaply and quickly? High verifiability makes "
        "automation safer; low verifiability pushes work back to the high-accountability quadrant even if the model "
        "can produce something plausible.",
        "<b>Accountability and cost of error.</b> Who is exposed if the output is wrong, and how large is the "
        "consequence? Client-facing, regulated or brand-sensitive work scores high.",
        "<b>Training value.</b> Is the task currently how juniors learn judgment? If yes, automation creates a "
        "pipeline risk that pure cost analysis misses.",
        "<b>Client exposure.</b> Will the output be published, sent to a client or used to make a decision? "
        "Exposure raises accountability and often lowers acceptable automation.",
    ]))
    out.append(P(
        "A practical rule follows: <b>automate the volume, keep the accountability, and preserve the ladder.</b> "
        "Where a task is high-substitution and high-accountability, decompose it rather than choosing between AI "
        "and a human. AI can produce the first draft, the variant set or the check; a named human remains responsible "
        "for the decision and the client conversation. Where a task is high-substitution and low-accountability, "
        "automate it and measure the time released. Where a task is low-substitution and high-accountability, use AI "
        "as a research and options tool but keep the judgment human. Where a task is low on both, remove the "
        "administrative friction and do not pretend it is a strategic issue."))

    out.append(H2("6.3 Applying the framework to common roles"))
    out.append(table([
        ["Role", "Dominant work", "Quadrant(s)", "Evidence confidence", "Leadership implication"],
        ["Strategy / insight lead", "Framing the problem, synthesis, client dialogue", "Augmented Craft", "Moderate",
         "Use AI for research synthesis and option generation; protect the strategic judgment and the client conversation."],
        ["Creative director", "Idea, art direction, quality bar", "Augmented Craft", "Moderate",
         "Use AI to expand the option set and speed presentation; the director remains the quality owner."],
        ["Art director", "Concept development, visual execution", "Augmented Craft; Scaled Production for variants", "Moderate",
         "Separate treatment exploration from production adaptation; review the former closely, checklist the latter."],
        ["Copywriter", "Strategic copy, headlines, social variants", "Augmented Craft; Scaled Production for variants; Shadow Substitution for junior first drafts", "Moderate",
         "Move junior writers to supervised, judgment-bearing briefs; use AI for volume variants with a named reviewer."],
        ["Designer", "Concept, layout, asset production", "Augmented Craft; Scaled Production for adaptation", "Moderate",
         "Keep concept and craft human; automate resizing, formats and asset tagging; audit for style drift."],
        ["Animator / motion designer", "Pre-visualization, animation, localization", "Scaled Production for pre-vis; Augmented Craft for final motion", "Low to moderate",
         "Use AI for pre-vis and variants; retain a skilled animator for timing, feel and final render."],
        ["Producer", "Scheduling, vendor management, delivery", "Firm-side Friction; Augmented Craft for vendor and client issues", "Low",
         "Automate coordination where possible; protect the escalation and client-communication judgment."],
        ["Account manager", "Briefing, client management, scope", "Augmented Craft", "Moderate",
         "Use AI for prep and summary; never automate the client relationship or the bad-news conversation."],
        ["Data / analytics", "Reporting, analysis, interpretation", "Scaled Production for reporting; Augmented Craft for interpretation", "Moderate",
         "Automate recurring reports; require human interpretation before the numbers reach a client."],
        ["Junior researcher", "Research synthesis, summaries", "Shadow Substitution", "Moderate (pipeline risk), low (direct output quality)",
         "Highest priority for redesign: keep supervised judgment-bearing work and make AI-assisted review explicit."],
        ["Production coordinator", "Coordination, scheduling, admin", "Firm-side Friction", "Low",
         "Automate coordination; do not confuse it with production judgment."],
    ], [78, 104, 104, 78, 146], font=7.0))
    out.append(P("Table 7. Illustrative placement of common creative-agency roles. The mapping is a discussion aid; "
                 "roles overlap and vary by shop size and client. Evidence confidence reflects how much direct "
                 "evidence exists for that role's task mix, not the quality of the source.", "caption"))

    out.append(H2("6.4 Using the framework without over-trusting it"))
    out.append(P(
        "The framework should be used as a structured conversation, not as an algorithm. A sensible process is to "
        "sample 20-30 live tasks from a project, score each on the five criteria, and compare the results with what "
        "the team actually does. Then run a small pilot that changes the process, not just the tool, and measure "
        "the six metrics in Section 5.4. Review the placement quarterly, because model capability, client norms "
        "and price competition move quickly."))
    out.append(P(
        "The main limitations are that the framework has no validated thresholds, it does not capture team dynamics "
        "or union and employment-law constraints, and it can be gamed by reclassifying work. It is best used to "
        "surface disagreements about accountability, not to settle them. If a team cannot agree who owns the output "
        "after AI, that disagreement is the finding, and it should be resolved before scaling."))


    # ------------------------------------------------------------------ 7. Risks
    out.append(H1("7. Risks and uncertainty"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The risks of AI in creative agencies are not limited to cost and productivity. The most serious are "
        "organizational: losing the entry-level pipeline, creating review bottlenecks, and making quality claims "
        "that the agency cannot substantiate. This section separates the risks by who is exposed and what can be "
        "done. The likelihood and impact ratings in Table 8 are the author's judgement, not survey findings."))

    out.append(H2("7.1 Talent pipeline and institutional knowledge"))
    out.append(P(
        "The entry-level risk has two components. The first is immediate: fewer junior roles mean fewer entry "
        "points. The IPA data show a 19.2% fall in staff aged 25 and under and a 47.2% fall in creative vacancies "
        "in the year to September 2025. The second is longer-term: the tasks that juniors learn from are often the "
        "tasks AI handles best. If an agency replaces a junior research role with a prompt and a summary, it may "
        "gain short-term capacity and lose the next art director. The mitigation is not to preserve busywork; it is "
        "to redesign the junior role around judgment-bearing, supervised work and to make the review process part "
        "of the training."))

    out.append(H2("7.2 Quality, provenance and legal exposure"))
    out.append(P(
        "Generative outputs can be plausible, on-brand-looking and wrong. The risks include factual error, "
        "uncredited likeness, copyright and licensing ambiguity, biased representation, and the loss of provenance "
        "when a client cannot tell what was generated. The IHALC and Adobe survey found that 60% of in-house "
        "leaders rate consumer transparency 8 or 10 out of 10, and 28% gave a 10, which suggests disclosure will "
        "become an expectation rather than a preference. Content Credentials and similar provenance standards are "
        "a technical response, but they only work if they are adopted across the chain, from generator to "
        "publisher. Legal exposure also depends on jurisdiction, client contract and the specific model and data "
        "used; this report does not provide legal advice and the agency should take jurisdiction-specific advice."))

    out.append(H2("7.3 Over-automation, deskilling and homogenization"))
    out.append(P(
        "There is a real risk that speed incentives push agencies toward a narrower aesthetic and a thinner review "
        "layer. If every client receives fifteen AI-generated variants and the same visual grammar, the market can "
        "look more efficient while becoming less distinctive. Deskilling is subtler: practitioners may lose the "
        "tacit knowledge of why a composition or a sentence works, which is exactly the knowledge needed to catch "
        "AI errors. The mitigation is to keep deliberate craft work in the portfolio, to require reviewers to "
        "explain their changes, and to evaluate work on distinctiveness and client outcome, not only on volume and "
        "speed."))

    out.append(H2("7.4 Measurement, attribution and vendor dependence"))
    out.append(P(
        "Most agency AI claims are not attributable. A project may be faster because the client responded quickly, "
        "because the scope was smaller, or because the team was more experienced. Case studies rarely hold these "
        "constant. Vendor dependence adds a second risk: if the agency's production process is built on one model "
        "provider, changes in pricing, terms or capability can disrupt the business. A sensible posture is to keep "
        "the work product and the review process portable, to require exit and data-portability terms, and to "
        "maintain at least one non-AI path for critical deliverables."))



    # ------------------------------------------------------------------ 8. Implications
    out.append(H1("8. Implications for agency leaders"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "The evidence supports a set of disciplined choices rather than a single adoption playbook. The common "
        "thread is that AI changes the economics of production before it changes the economics of judgment. "
        "Leaders should therefore separate the two, protect the second, and measure the first honestly."))

    out.append(H2("8.1 Five principles"))
    out.extend(B([
        "<b>Buy cost per approved asset, not tool licenses.</b> The relevant unit is the deliverable that passes "
        "review, not the number of prompts or seats.",
        "<b>Automate volume, keep accountability.</b> High-substitution, low-accountability work can be produced at "
        "scale. High-accountability work needs a named human owner, even when AI drafts it.",
        "<b>Protect the training ladder.</b> If a task is both a volume task and a learning task, redesign it rather "
        "than deleting it. Track junior projects, promotions and apprenticeship participation.",
        "<b>Make disclosure and provenance part of delivery.</b> Clients and regulators are moving toward expectations "
        "of transparency; an agency that builds disclosure into production will face fewer surprises.",
        "<b>Measure quality and client trust together with speed.</b> A fall in cost per asset with a rise in rework "
        "or a fall in client satisfaction is not a success.",
    ]))

    out.append(H2("8.2 A 90-day pilot agenda"))
    out.append(table([
        ["Action", "Owner", "Metric", "Evidence or rationale"],
        ["Audit 20-30 live tasks and place them in the four-quadrant framework", "Creative operations + practice leads",
         "Share of tasks placed; time to complete; rework rate", "Sections 6.1-6.4; task-level evidence in Sections 3-4"],
        ["Run one controlled pilot with a matched comparison group or pre/post baseline", "Managing director + data/analytics",
         "Cost per approved asset; turnaround; rework; client feedback", "Noy and Zhang (2023); Dell'Acqua et al. (2026) show task effects; agency-level effects are unmeasured"],
        ["Redesign one junior role to include supervised, judgment-bearing work", "Practice lead + HR",
         "Junior project hours; review depth; 12-month progression", "IPA (2026); SparkToro (2025); Sunup (2025)"],
        ["Build a disclosure, provenance and brand-safety checklist", "Legal + brand + production",
         "Share of client assets with disclosure/provenance handled; incidents", "IHALC and Adobe (2024); client expectations in Section 5"],
        ["Report a monthly scorecard to leadership", "Finance + practice leads",
         "Six-metric dashboard (Section 5.4)", "Prevents tool-count vanity metrics; aligns speed with quality"],
        ["Review the commercial model for at least one service line", "Commercial director",
         "Price/margin per approved asset; client retention", "Section 5.2; WPP (2026) shows scale and overhead effects, not a pure AI effect"],
    ], [142, 104, 112, 152], font=7.3))
    out.append(P("Table 9. A 90-day pilot agenda. The actions are designed to produce evidence before the agency makes "
                 "headcount or pricing commitments at scale.", "caption"))

    out.append(H2("8.4 The decision leaders should make"))
    out.append(P(
        "The real decision is not \"adopt or not adopt\". It is where to spend the time and attention that AI "
        "frees, and what to protect while doing it. Agencies that use the gain to invest in strategy, craft, client "
        "relationships and talent are likely to compound the advantage. Agencies that use it mainly to cut costs "
        "and reduce headcount may win a short-term margin and lose the pipeline, the distinctive work and the "
        "client trust that sustain the business. The evidence does not support a confident prediction about which "
        "outcome will dominate; it does support a clear design principle: keep the human judgment and the human "
        "accountability, and make the volume work cheap and well-reviewed."))


    # ------------------------------------------------------------------ 9. Conclusion
    out.append(H1("9. Conclusion"))
    out.append(rule())
    out.append(spacer(4))
    out.append(P(
        "Generative AI has changed the cost structure of creative production more than it has changed the nature of "
        "creative judgment. The surveys reviewed here show near-universal tool use among agencies and creative "
        "professionals, while the workflow data show that most use is still concentrated in ideation, drafting and "
        "first-pass production. The controlled experiments show large, real gains on well-specified tasks: 40% less "
        "time and 18% better rated quality in writing, and 12.2% more tasks completed, 25.1% faster and more than "
        "40% higher quality for consultants working inside the AI frontier. Those are meaningful numbers, but they "
        "are not a forecast of agency-wide productivity."))
    out.append(P(
        "The labour-market evidence points to a more specific and more consequential pattern: a contraction at the "
        "entry level and in high-exposure task composition. UK creative and non-media headcount fell 14.3%, staff "
        "aged 25 and under fell 19.2%, and creative vacancies fell 47.2% in the year to September 2025, while 88.3% "
        "of agencies said AI was having a considerable impact on how they work. Revelio's posting data show the "
        "same shape at a task level: AI-exposed tasks fell from 29.0% to 25.5% of listed activities, mostly because "
        "firms hired fewer high-exposure roles. These trends are consistent with AI, but they are not proof of "
        "causation; interest rates, ad spending and business conditions also moved."))
    out.append(P(
        "The practical implication is that agency leaders should treat AI as a production and prototyping technology "
        "with a governance and talent-design problem attached. The four-quadrant framework in Section 6 is a way to "
        "make that problem concrete: identify the work that can be scaled, the work that must remain human-owned, "
        "the work that is currently a training ground, and the administrative friction that can simply be removed. "
        "The evidence supports a 10-30% planning range for cost per approved asset in well-specified high-volume "
        "work, not a universal multiplier, and it does not support confident claims about client satisfaction from "
        "AI adoption."))
    out.append(P(
        "The final judgment is a matter of strategy, not of measurement. Creative agencies compete on ideas, "
        "relationships and the ability to make the uncertain feel safe. AI can make the production of ideas cheaper "
        "and the demonstration of options faster. It cannot decide which idea is true to the brand, why a client "
        "should trust the work, or what the next generation of practitioners needs to learn. The agencies that do "
        "best will be the ones that use the technology to buy those things time, while building the review, "
        "disclosure and training systems that make the output trustworthy."))


    # ------------------------------------------------------------------ References
    out.append(H1("References"))
    out.append(rule())
    out.append(spacer(4))
    refs = [
        "Adobe. (2024). <i>State of Creativity Report 2024</i>. Adobe Systems Incorporated. https://www.adobe.com/",
        "Basis Technologies. (2025). <i>2025 Advertising Agency Report</i>. Basis Technologies. https://basis.com/",
        "Dell'Acqua, F., McFowland, E., III, Mollick, E., Lifshitz, H., Kellogg, K., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2026). Navigating the jagged technological frontier. <i>Organization Science</i>. Preregistered field experiment with 758 knowledge workers.",
        "FunctionFox. (2025). <i>The Creative Industry Trends Report 2025</i>. FunctionFox. https://functionfox.com/",
        "House of Communication. (2024). <i>Coca-Cola - Holidays are coming 2024</i> [case study]. https://www.house-of-communication.com/",
        "IHALC & Adobe. (2024). <i>AI Survey 2024</i>. In-House Agency Leaders Club and Adobe. https://www.ihalc.com/",
        "IBM, Ogilvy & Mirada. (2024, April 3). AI-led production saves in-house and agency teams hundreds of hours, early tests show. <i>The Drum</i>. https://www.thedrum.com/",
        "Institute of Practitioners in Advertising (IPA). (2026). <i>IPA Agency Census 2025</i>. IPA. https://ipa.co.uk/",
        "LinkedIn. (2024). <i>Fall 2024 Global Marketing Jobs Outlook: NAMER, EMEA, APAC and LATAM</i>. LinkedIn Marketing Solutions. https://business.linkedin.com/",
        "Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. <i>Science, 381</i>(6654), 187-192. https://doi.org/10.1126/science.adh2586",
        "OECD. (2023). <i>OECD Employment Outlook 2023: Artificial Intelligence and the Labour Market</i>. OECD Publishing. https://doi.org/10.1787/08785bba-en",
        "Revelio Labs. (2025). <i>The tasks you won't see in job postings anymore</i>; <i>AI Labor Market Tracker</i>. https://www.reveliolabs.com/",
        "Setup. (2024). <i>Marketing Relationship Survey 2024</i>. Setup.",
        "SparkToro. (2025). <i>The 2025 State of Digital Agencies</i>. SparkToro. https://sparktoro.com/",
        "Sunup. (2025). <i>How AI is changing marketing: 2025 research report</i>. https://studiosunup.com/",
        "Up to the Light. (2024). <i>What clients think 2024</i>. Up to the Light. https://www.uptothelight.co.uk/",
        "WPP plc. (2026). <i>Annual Report 2025</i>. WPP plc. https://www.wpp.com/",
    ]
    ref = ParagraphStyle("ref", parent=S["small"], fontSize=7.0, leading=9.1, spaceAfter=1.6)
    for i, r in enumerate(refs, 1):
        out.append(Paragraph(f"<b>[{i}]</b> {r}", ref))


    out.append(spacer(12))
    out.append(P("<b>End of report.</b> Prepared 5 December 2026 for Bountix order cmx5fgvrv02sjkc2p0y0j33qx. "
                 "Research document; not legal, financial or career advice.", "small"))
    return out