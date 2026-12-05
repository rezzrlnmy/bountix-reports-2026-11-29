"""Sections 1-3."""

from build_cmx7km00403 import P


def exec_summary(S):
    return [
        P("Independent knowledge work is being reorganized around generative AI, but the evidence does not "
          "support a single story about it. Adoption is broad and fast: by late 2025, the majority of "
          "freelancers in several large surveys reported using AI tools in their work, and a substantial "
          "minority described advanced or expert proficiency [1][2]. At the same time, controlled "
          "experiments produce a less comfortable picture. On a standardised coding task, developers "
          "using an AI assistant finished about 55% faster [5]; in a field experiment with 7,137 knowledge "
          "workers, access to a writing and email assistant reduced weekly email time by 12\u201317% [6]. "
          "But when experienced open-source developers were randomly assigned AI on mature, familiar code "
          "bases, completion time rose by 19% [4]. The gap between those results is the central finding "
          "of this report, and it is not a story about whether AI works.", "body"),
        P("Three patterns cut across writing, design, and software development. First, gains concentrate "
          "in bounded, high-volume, easily checked tasks: drafting variants, producing first passes, "
          "summarising, generating options, and handling post-production. Second, costs migrate rather "
          "than disappear: verification, specification, client communication, and the management of "
          "large volumes of plausible output become the binding work. Third, market outcomes and "
          "individual productivity can move in opposite directions. In the largest writer survey, 74% of "
          "AI-using writers reported higher productivity and a 31% average gain, yet 45% of freelancers "
          "said AI had reduced demand for their work and 40% reported lower income [10]. Individual "
          "speed and market price are different variables.", "body"),
    ]


def scope(S):
    return [
        P("The brief asks for a survey of how generative AI is reshaping daily workflows across three "
          "freelance disciplines \u2014 written content, visual design, and software development \u2014 "
          "evaluating reported or measured productivity impacts alongside freelancer sentiment on skill "
          "relevance. This report follows that scope. It covers tool categories and named examples, "
          "adoption metrics where they exist, and qualitative evidence on workflow change, with a "
          "discipline-by-discipline comparison and a summary matrix of benefits and risks.", "body"),
        P("Sources were selected for relevance, recency, and methodological variety. The aim was to "
          "combine survey data (large-sample attitude and usage studies), controlled and field evidence "
          "(randomised or quasi-randomised comparisons), case studies (individual practitioners and "
          "organisations), and expert commentary. Fifteen distinct public sources are used [1]\u2013[15]. "
          "Each is named with publisher, year, and, where available, sample size and fieldwork window. "
          "Where a source is vendor-commissioned or summarizes a survey without publishing its instrument, "
          "that is flagged so the reader can weigh it appropriately.", "body"),
        P("Evidence quality was assessed on four dimensions: design (experiment, survey, case study, "
          "commentary), sample and selection (who was asked, and how they were recruited), measurement "
          "(what was actually counted, and over what period), and reporting (whether effect sizes, "
          "confidence intervals, and pre- or post-period baselines are given). A survey of attitudes "
          "about productivity is not evidence of productivity. A trial on one coding task in one "
          "language is not evidence about a whole profession. The report keeps those distinctions "
          "explicit and avoids aggregating numbers across incompatible measures into a single index.", "body"),
        P("Four limits shape the reading. First, much of the most recent data is self-reported and comes "
          "from platforms or vendors with an interest in adoption; none of it is immune from selection "
          "bias, since people who use AI and are willing to answer a survey about it differ from those "
          "who do not. Second, the strongest experimental evidence is narrow: one coding-task study with "
          "16 developers [4], one coding task with 95 developers [5], and a six-month knowledge-worker "
          "field study centred on email and collaborative documents [6]. Third, publication and "
          "visibility bias is plausible: positive vendor results are easier to release than null results. "
          "Fourth, the market data are short-window. Freelance earnings respond to demand, platform "
          "policy, and macroeconomic conditions as well as to AI, so a year-over-year earnings change "
          "cannot be attributed to AI alone [3].", "body"),
        P("No source was fabricated or silently altered. Quantitative claims are quoted with their "
          "attribution, and estimates that the source itself labels as estimates are described as such. "
          "The report deliberately includes negative and cautionary findings, including the 19% slowdown "
          "in experienced developers [4] and the 45% of freelancers reporting reduced demand [10], so "
          "that the conclusion rests on the full evidence rather than on the most quotable result.", "body"),
    ]


def crosscutting(S):
    return [
        P("Adoption is best understood as a gradient, not a switch. At the organisational level, McKinsey's "
          "November 2025 survey of 1,993 participants found that 88% reported their organisations use AI "
          "in at least one business function, up from 78% a year earlier, with agentic use scaling most "
          "quickly in IT and knowledge management [13]. For freelancers, the gradient is also about "
          "skill: Upwork's 2025 index of 3,000 U.S. skilled knowledge workers found that 54% of "
          "freelancers reported advanced or expert-level skill in using AI tools at work, against 38% of "
          "full-time employees, and that 62% used AI at least several times per week versus 53% of "
          "employees [2]. A separate Upwork survey of 2,500 workers in the U.S., U.K., Australia, and "
          "Canada \u2014 625 of them freelancers \u2014 found that 88% of freelancers said AI had positively "
          "affected their careers, 90% said it helped them learn new skills faster, and 42% credited it "
          "with helping them specialize in a niche; 68% of freelancers in writing, translation, and "
          "design said they were interested in working alongside AI agents [1]. These are attitudes and "
          "self-assessed proficiency, not measured output, and they should be read as evidence of "
          "orientation rather than of result.", "body"),
        P("The platform-level picture adds a demand-side dimension. Upwork's 2026 index reported that "
          "skilled freelancers had risen to 38% of U.S. knowledge workers, up from 28% the prior year, "
          "and that freelancers performing AI work on the marketplace earned 34% more per hour than "
          "those who did not incorporate AI [3]. That same report found a split inside the category: "
          "generative AI and creative production work saw 90% year-over-year growth in contract starts "
          "while per-contract earnings fell 13%, whereas freelancers doing more complex work with AI saw "
          "earnings rise 45% [3]. The implication is that \u201cAI work\u201d is not one labour market. "
          "Volume-based, lower-complexity execution appears to be absorbing the demand growth while "
          "losing price; judgement-heavy execution appears to be gaining both volume and rate.", "body"),
        P("Measured time effects are real in some settings and absent or negative in others. The clearest "
          "positive field evidence is the six-month experiment across 66 firms and 7,137 knowledge "
          "workers, in which treated users spent about two fewer hours per week on email; the "
          "intent-to-treat estimate was a 1.4-hour (12%) reduction in Outlook email time, and the "
          "local average treatment effect was 2 hours (17%) [6]. A separate controlled coding experiment "
          "with 95 professional developers found that Copilot users completed an HTTP server task 55% "
          "faster than controls (about 1 hour 11 minutes versus 2 hours 41 minutes), a result with a "
          "95% confidence interval of 21% to 89% [5]. Both are meaningful, and both are narrow: one "
          "measures email overhead, the other a single well-specified programming task.", "body"),
        P("The cautionary result is equally important. In a randomised controlled trial of 16 experienced "
          "open-source developers working on mature projects where they had about five years of prior "
          "experience, completing 246 tasks with early-2025 AI tools allowed, completion time increased "
          "by 19% \u2014 developers had forecast a 24% reduction and later estimated 20%, so the "
          "mismatch was not only between people and reality but between expectation and measurement "
          "[4]. A public-sector case study of GitHub Copilot in a large agile organisation likewise "
          "found no statistically significant change in commit-based activity after adoption, despite "
          "faster completion in some task conditions [15]. "
          "These results do not refute the productivity findings. They locate them: the benefit appears "
          "to depend on how well-specified the task is and how much of the work the model has already "
          "seen equivalent to.", "body"),
        P("Self-reported savings deserve caution. A widely cited figure says freelancers using AI save an "
          "average of 8.1 hours per week, with 76% reporting use and 64% reporting increased "
          "productivity [14]. That source is a vendor-cited summary that does not disclose a sampling "
          "frame, instrument, or control group in the material available here, so it is treated as "
          "low-weight corroboration rather than a benchmark. It is still directionally useful: an "
          "8.1-hour weekly saving is large enough to be visible in cash flow, and it is consistent with "
          "the finding that creative professionals now spend substantial shares of the week prompting, "
          "generating, and iterating with AI rather than simply saving the same hours [11]. Time saved "
          "and time spent working with AI are not the same quantity; the second can expand as output "
          "expectations rise.", "body"),
        P("Quality control is where the workflow changes are most visible and least measured. In the "
          "writer survey, 63% of professionals used AI to generate text they then edited further, while "
          "only 7% used it to generate content published with little or no significant editing, and just "
          "1% did so daily [10]. In design, 45% of creative professionals said they would never fully "
          "trust AI to create final assets and 40% felt embarrassed using it, even as 88% reported "
          "producing content faster and 87% believed quality had improved [11]. In software, the burden "
          "shifts to review: accepted AI-generated code still requires tests, context, and accountability "
          "that do not scale linearly with the speed of generation [4][6]. The net effect is a workflow "
          "with more plausible output per unit of input and a higher share of total effort spent checking "
          "what is accepted.", "body"),
        P("Client and disclosure dynamics add a third layer. A study of freelance workers and platform "
          "clients found that 78.83% of workers reported using AI, that 53.8% of workers considered "
          "disclosure unnecessary while only 40.7% of clients agreed, and that workers tended to disclose "
          "passively \u2014 only when asked \u2014 while clients preferred proactive disclosure [12]. "
          "Because perceived AI use can depress evaluations of both work and worker regardless of actual "
          "quality, disclosure is a market institution, not merely an ethical preference [12]. The "
          "practical consequence is that the same deliverable can be valued differently depending on "
          "whether the client knew AI was involved, which argues for explicit terms rather than "
          "concealment.", "body"),
        P("Skill expectations are upward and uneven. Freelancers report strong interest in AI-supported "
          "learning: 70.4% used AI for upskilling and 82% expressed strong interest in AI-powered "
          "learning systems, although AI learning tools were not their preferred learning method "
          "compared with project-based learning and self-paced courses [11]. Upwork's index found 84% of skilled freelancers excited by "
          "tools reshaping their services, 82% believing they had more work opportunities than a year "
          "earlier, and 88% believing their skills were more in demand than ever [2]. Those are forward "
          "looking beliefs, and belief is not employment. The evidence base does not yet contain a "
          "longitudinal panel tracking freelancers' rates and skills over several years, which is the "
          "single largest gap in the literature reviewed here.", "body"),
    ]