"""Sections 7-9 and references."""

from build_cmx7km00403 import P


def matrix_read(S):
    return [
        P("The matrix is a comparison of evidence, not a scorecard. Each discipline row records the "
          "strongest positive signal available and the strongest cautionary signal available, so the "
          "four columns answer different questions: what the tool is claimed to change, what can go "
          "wrong, what should be measured, and at what grain. \u201cIndicator to track next\u201d is "
          "deliberately not hours saved, because hours saved is the metric most vulnerable to selection "
          "and task-mix effects. Rate per finished piece, first-review acceptance, rework per change, "
          "and value added per asset are closer to what markets actually pay for.", "body"),
    ]


def conclusion(S):
    return [
        P("The evidence supports a two-speed task frontier. The sign of AI's effect on a freelancer's "
          "output is not determined by the tool, the discipline, or the year; it is determined largely "
          "by two properties of the task: how novel the context is, and how cheaply the result can be "
          "verified. Where a task is bounded, familiar, and checkable against an external standard, "
          "AI compresses cycle time substantially \u2014 55% on a controlled coding task [5], 26.08% more "
          "completed tasks in field trials [15], and 12\u201317% less email time in a 7,137-person field "
          "experiment [6]. Where the task is context-heavy, novel, or accountable, the same tools can "
          "slow experienced workers down by 19% [4] and leave team-level commit activity unchanged "
          "[15]. The frontier is therefore not a line that moves uniformly across a profession; it is a "
          "gap that widens between kinds of work.", "body"),
        P("The mechanism is a transfer of effort, not an elimination of it. Generation gets cheaper; "
          "evaluation, specification, and accountability do not. In writing, 63% of professionals use AI "
          "to draft text they then edit, while only 7% publish unreviewed output and 1% do so daily "
          "[10]. In design, AI is used heavily in production and post-production but in only 24.1% of "
          "reviews with collaborators [9]. In software, faster completion coexists with unchanged commit "
          "activity, which is what happens when saved time is absorbed by review, integration, or "
          "rework [15]. The practical implication is that a freelancer's marginal product is increasingly "
          "a bundle of generated draft plus verified delivery, and the market will pay for the bundle, "
          "not for the draft.", "body"),
        P("This reframes the skill-shift question. The expected transition is not from writers to "
          "\u201cno writers\u201d or from designers to prompt operators, but from execution to "
          "direction and verification: framing the problem, selecting among plausible outputs, "
          "establishing quality criteria, and standing behind the result. Upwork's data show freelancers "
          "already report advanced AI proficiency (54%) and strong learning orientation, with 84% excited "
          "by tools reshaping their services and 88% believing their skills are more in demand than ever "
          "[2]. The risk is that these beliefs outrun the market: 45% of freelancers report reduced "
          "demand and 40% report lower income in the largest writer survey [10], while the 2026 platform "
          "data show contract-start growth of 90% in generative AI and creative production alongside a "
          "13% fall in per-contract earnings, and a 45% earnings increase only for more complex AI work "
          "[3]. Skill demand and task price are moving in different directions.", "body"),
        P("The original conclusion, then, is that the relevant unit of analysis is the task bundle, not "
          "the tool or the profession. A freelancer who bundles specification, generation, verification, "
          "and delivery into a priced outcome captures most of the available gain; a freelancer who sells "
          "unbundled execution exposes the low-margin part of the bundle to AI price pressure. This also "
          "explains why the same individual can report a 31% productivity increase and a 40% income "
          "decline: the first is a within-task measurement, the second is a market clearing price for "
          "that task. Policy and practice should therefore target the bundle \u2014 pricing, disclosure, "
          "and review standards \u2014 rather than adoption rates alone.", "body"),
    ]


def mislead(S):
    return [
        P("Three aggregation errors explain most of the conflicting headlines. The first is measuring "
          "the wrong quantity: self-reported hours saved conflate time removed from a task with time "
          "reallocated to more output, more clients, or more checking. A vendor-cited figure of 8.1 "
          "hours saved per week [14] is large enough to matter but rests on a summary that does not "
          "publish its sampling frame or control group in the material available here, while the "
          "experimental literature spans 12% fewer email hours [6] to 19% slower completion on mature "
          "code [4]. Averaging those numbers produces a meaningless middle.", "body"),
        P("The second is composition: gains in high-volume, low-judgment tasks can coexist with losses in "
          "high-judgment tasks, and surveys that ask about \u201cwork\u201d as a whole will smooth the "
          "offset. The design data show this directly \u2014 substantial AI use in background removal, "
          "compositing, retouching, and visual effects, but only 8.3% use in camera and lighting "
          "planning and 24.1% in client reviews [9]. A single adoption percentage for \u201cdesigners\u201d "
          "hides a task-level distribution that is closer to a bifurcation.", "body"),
        P("The third is the level of the outcome: task speed, output volume, quality, client trust, and "
          "earnings are different variables that can move in opposite directions. The writer survey is "
          "the clearest case \u2014 74% of AI-using writers report higher productivity and a 31% average "
          "gain, while 45% of freelancers report reduced demand and 40% lower income [10]. A report that "
          "cites only the first is marketing; a report that cites only the second is alarmism. The honest "
          "reading is that AI raises individual throughput in many tasks while exerting downward price "
          "pressure on undifferentiated execution, and the net effect on a given freelancer depends on "
          "whether they can move up the value chain within the same cycle.", "body"),
    ]


def implications(S):
    return [
        P("For freelancers, the evidence argues for repriceable bundles rather than time-based billing "
          "on undifferentiated execution. Practical steps include quoting deliverable-based scopes with "
          "explicit review rounds; disclosing AI use in the proposal rather than after the fact, since "
          "clients prefer proactive disclosure and passive disclosure is associated with lower trust "
          "[12]; documenting verification steps so that quality control is visible and billable; and "
          "moving toward specialisations where context and accountability are the product, such as "
          "regulated, technical, or brand-specific work. None of this requires rejecting the tools; it "
          "requires pricing the part of the work the tools do not compress.", "body"),
        P("For clients, the useful move is to treat AI as a procurement variable. Specify whether AI-assisted "
          "delivery is acceptable, require disclosure, define acceptance criteria that can be checked "
          "without relying on the supplier's self-report, and pilot on a task class where rework can be "
          "measured. Pilots should compare cycle time, rework rate, and defect escape rate rather than "
          "hours alone; the evidence suggests speed gains can be real at task level and invisible or "
          "negative at project level.", "body"),
        P("For researchers, the priority is longitudinal, task-level data: panel surveys that track the same "
          "freelancers across rate changes, studies that record task novelty and verification cost, and "
          "trials that report distribution rather than mean effects. The absence of such data is the "
          "largest reason the literature still contains confident claims in both directions.", "body"),
    ]


def limitations(S):
    return [
        P("This review is narrative, not systematic: sources were selected for relevance and methodological "
          "variety, not through a registered protocol, so publication and selection bias cannot be "
          "excluded. Several large samples are vendor- or platform-commissioned, and the strongest "
          "experimental results are narrow in task and population. Market data are short-window and "
          "confounded by demand, platform policy, and macro conditions. Finally, the evidence base is "
          "thin on the things that determine long-run outcomes: career trajectories, rates after several "
          "years, and the effect of AI on the apprenticeship pipeline. Those gaps are where the next "
          "research should concentrate.", "body"),
    ]


def references(S):
    refs = [
        "Upwork Research Institute. \u201cFrom Tools to Teammates: Navigating the New Human-AI Relationship.\u201d "
        "Upwork Research Institute, July 9, 2025. Survey by Walr on behalf of Upwork and Workplace "
        "Intelligence, March 24\u2013April 9, 2025; 2,500 workers (1,250 executives, 625 full-time "
        "employees, 625 freelancers) in the U.S., U.K., Australia, and Canada. "
        "https://www.upwork.com/research/navigating-human-ai-relationships",
        "Upwork Research Institute. \u201cThe Future Workforce Index: Evolving Talent Trends in 2025 and "
        "Beyond.\u201d April 23, 2025. Survey of 3,000 U.S. skilled knowledge workers. "
        "https://www.upwork.com/research/future-workforce-index-2025",
        "Upwork Research Institute. \u201cThe Future Workforce Index 2026\u201d (press release). 2026. "
        "https://investors.upwork.com/news-releases/news-release-details/"
        "upworks-future-workforce-index-2026-how-ai-redefining-value-work",
        "Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). \u201cMeasuring the Impact of Early-2025 AI on "
        "Experienced Open-Source Developer Productivity.\u201d arXiv:2507.09089. "
        "https://arxiv.org/abs/2507.09089",
        "GitHub Blog. \u201cResearch: quantifying GitHub Copilot's impact on developer productivity and "
        "happiness.\u201d 2023. Controlled experiment with 95 professional developers. "
        "https://github.blog/news-insights/research/research-quantifying-github-copilots-impact-on-developer-productivity-and-happiness/",
        "Microsoft Research (2025). \u201cShifting Work Patterns with Generative AI.\u201d arXiv:2504.11436. "
        "Field experiment across 66 firms and 7,137 knowledge workers over six months.",
        "Adobe, with Advanis (2025). \u201cHow Creative Pros Are Using Generative AI to Keep Up with "
        "Unprecedented Content Demands.\u201d Adobe Blog, October 23, 2025. Includes practitioner "
        "interview with freelance illustrator Delane Barrus and commentary by Nato Thompson, founder of "
        "Dreaming in Public.",
        "Adobe, with The Harris Poll (2025). \u201cInaugural Adobe Creators' Toolkit Report.\u201d Adobe MAX, "
        "October 28, 2025. Survey of over 16,000 creators in eight countries, September 2025. "
        "https://news.adobe.com/news/2025/10/adobe-max-2025-creators-survey",
        "Adobe Design Research and Strategy (2026). \u201cHow AI is redistributing creative work.\u201d Analysis "
        "of two waves of U.S. job postings, surveys of 1,433 working creatives and 3,300 people training "
        "to enter creative fields, and 18 months of qualitative research.",
        "Bernoff, J. (2026). \u201cAI and the Writing Profession.\u201d Survey of 1,481 writers (1,190 nonfiction "
        "writing professionals and 291 fiction authors), fielded August\u2013September 2025; commissioned by "
        "Gotham Ghostwriters. Reported by IBPA, June 5, 2026. "
        "https://bernoff.com/wp-content/uploads/2026/02/AI-Writing-Survey.pdf",
        "\u201cUpskilling with Generative AI: Practices and Challenges for Freelance Knowledge Workers.\u201d "
        "ACM (2025). Mixed-methods survey and interview study with 71 freelance knowledge workers. "
        "https://dl.acm.org/doi/10.1145/3808045.3808068",
        "\u201cBetter Ask for Forgiveness than Permission: Practices and Policies of AI Disclosure in Freelance "
        "Work.\u201d ACM (2025). Studies with 100 freelance workers and 145 clients. "
        "https://dl.acm.org/doi/10.1145/3772318.3791920",
        "McKinsey & Company (2025). \u201cThe state of AI in 2025: Agents, innovation, and transformation.\u201d "
        "Global survey of 1,993 participants, June 25\u2013July 29, 2025.",
        "Fiverr. \u201cFreelancing and Future of Work Statistics,\u201d citing the International Freelancer Day "
        "Survey 2025. Vendor-cited summary; sampling frame and instrument not available in the source "
        "used here.",
        "\u201cDeveloper Productivity With and Without GitHub Copilot: A Longitudinal Mixed-Methods Case "
        "Study.\u201d arXiv:2509.20353 (2025). Public-sector agile organisation; also summarizes Cui et al. "
        "(2024) field trials across three companies.",
    ]
    out = []
    for i, r in enumerate(refs, 1):
        out.append(P("[%d]  %s" % (i, r), "ref"))
    return out