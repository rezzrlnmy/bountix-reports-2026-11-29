"""Sections 4-6."""

from build_cmx7km00403 import P


def writing_tools(S):
    return [
        P("Writing is the most heavily instrumented of the three disciplines, and the tooling is broad "
          "rather than specialised. General-purpose chatbots handle drafting, outlining, summarising, "
          "rewriting, and search-style research, while dedicated writing assistants focus on marketing "
          "copy, headlines, and tone. Usage is common but rarely total. In a survey of 1,481 writers "
          "fielded in August and September 2025, 61% used AI tools at least sometimes and 26% used them "
          "daily; thought leadership writers reported the highest use (84%), followed by content "
          "marketing writers (73%), with journalism and fiction lower [10].", "body"),
        P("The task mix shows where the value is claimed. Among AI users, 72% use tools for titles or "
          "headings, 71% as a replacement for web search, 68% for brainstorming, 68% for finding words "
          "or phrases, 63% for research, 58% for outlines, and 51% for spotting flaws in their own "
          "writing. Only 9% use AI to create software code and 20% to create illustrations, which "
          "confirms that the writing cohort is using language models as writing aids rather than as a "
          "general productivity overlay [10]. The most important structural detail is what comes next: "
          "63% generate text that they then edit, while just 7% use AI to generate content published "
          "with little or no significant editing, and only 1% do that daily [10]. In other words, the "
          "dominant workflow is human-authored output with machine-generated intermediate passes, not "
          "machine-authored output released unchanged.", "body"),
    ]


def writing_workflow(S):
    return [
        P("Self-reported productivity gains are large and concentrated among heavier users. Among "
          "nonfiction writing professionals who use AI, 74% felt it made them more productive, reporting "
          "an average increase of 31%; only 2% said it made them less productive. Among the most "
          "advanced users, 92% reported productivity increases, and 43% said AI improved writing "
          "quality while 9% said it worsened it [10]. These figures are self-assessments collected by "
          "survey, with no time-and-motion or output-standardisation component, so they measure "
          "experienced benefit rather than verified efficiency. They are nevertheless consistent with "
          "the task mix: if the tool handles outlines, first drafts, and search, the saved minutes "
          "accumulate quickly for writers who already know the subject.", "body"),
        P("Market outcomes diverge sharply from individual productivity. Among freelance writing "
          "professionals, 45% said AI had reduced demand for their work and 40% reported declines in "
          "income; across freelancers and small agency workers, four in ten said AI had reduced their "
          "income. At the same time, 21% of advanced users reported increased demand and 25% reported "
          "higher income, and 92% of advanced users reported productivity gains [10]. This is the "
          "clearest single example in the report of aggregate and individual metrics pointing in "
          "different directions. A freelancer can genuinely finish more work per hour while the market "
          "price per finished piece falls because the marginal cost of plausible text has fallen. The "
          "freelancer's exposure is therefore to price and volume, not only to speed.", "body"),
        P("Quality control and disclosure shape the workflow in ways that numbers rarely capture. A "
          "study of freelance workers and platform clients found that 78.83% of workers reported using "
          "AI, that 53.8% considered disclosure unnecessary while only 40.7% of clients agreed, and "
          "that workers tended to disclose passively \u2014 only when asked \u2014 whereas clients "
          "preferred proactive disclosure [12]. The same research notes that perceived AI use can "
          "depress evaluations of both the work and the person who produced it, regardless of actual "
          "quality. Writers therefore face a double verification burden: checking factual claims and "
          "fabricated references in generated text, and managing a client relationship in which the "
          "disclosure decision itself affects perceived value. That is a cost of doing business with AI "
          "that does not appear in hours-saved estimates.", "body"),
    ]


def design_tools(S):
    return [
        P("Design adoption is broader in reach than writing adoption and more concentrated in specific "
          "stages. An Adobe and Advanis survey of creative professionals found that 99% were using "
          "generative AI in some capacity; 88% said it helped them produce content faster and 87% "
          "believed it improved the quality of their work, and over 65% said the quality of "
          "AI-generated images had improved over the preceding year. Usage spans the workflow: 97% use "
          "generative AI at some stage, with production at 72%, post-production and delivery at 49%, "
          "creation at 59%, and ideation at 60% [7]. A separate Adobe study with The Harris Poll, "
          "surveying more than 16,000 creators in eight countries in September 2025, found 86% actively "
          "using creative generative AI, led by editing, upscaling, and enhancement (55%), generating "
          "new assets such as images and video (52%), and ideation (48%) [8].", "body"),
        P("Organisational demand is shifting as well. Adobe Design Research and Strategy's analysis of "
          "two waves of U.S. job postings separated by six months, combined with surveys of 1,433 working "
          "creatives and 3,300 people training to enter creative fields, found that generative AI became "
          "an explicit requirement in a rising share of postings \u2014 a five-point increase across the "
          "two waves. Graphic designer roles accounted for 11% of AI-requiring postings, video editor "
          "10%, UX/UI designer 8%, animator, photographer, and motion graphics designer 6% each, and art "
          "director 5%. Seventy-seven rate generative AI as extremely or very important to their future "
          "creative career [9]. These are hiring signals, not productivity measurements, but they show "
          "where expected skill value is moving: toward people who can direct, select, and defend AI "
          "output rather than only execute a brief.", "body"),
    ]


def design_workflow(S):
    return [
        P("The workflow evidence is more interesting than the adoption headline because it is uneven "
          "across the creative process. Among U.S. creative professionals who brainstorm, 91.6% rated "
          "brainstorming as enjoyable and 84.7% said AI enabled it. AI use is also high in mechanical "
          "post-production: 57.6% of U.S. photo professionals report substantial generative AI use on "
          "removing distracting background elements, 50.0% on compositing multiple images, and 45.1% on "
          "colour and tone retouching; 48.6% of U.S. video creators report substantial use in visual "
          "effects. By contrast, only 8.3% of video professionals report substantial AI use in planning "
          "camera and lighting setups, 13.3% in filming or capturing shots, and 8.1% of photo "
          "professionals in setting up equipment. Only 24.1% use generative AI in reviews with "
          "collaborators or clients [9]. The pattern is redistribution: AI absorbs the repetitive, "
          "checkable tail of production and expands exploratory ideation, while the judged, relational "
          "parts of the work remain human-heavy.", "body"),
        P("Enthusiasm coexists with reservation. In the Adobe/Advanis survey, about 40% of creative "
          "professionals felt embarrassed about using generative AI, 45% said they would never fully "
          "trust it to create final assets, and 83% agreed that artists whose work trained AI models "
          "should be compensated [7]. Those positions matter commercially because clients and art "
          "directors often gate final assets on provenance and credit. A named freelance digital "
          "illustrator, Delane Barrus, describes a practice rather than a replacement: he does not use "
          "AI to generate the full image but to manipulate an image to a precise result faster than "
          "painting it by hand, combining practical product photography, objects built in Substance 3D "
          "Designer, and AI-generated backgrounds; the resulting campaign creative was used across "
          "multiple ads [7]. As founder of Dreaming in Public, Nato Thompson puts the risk in distributional "
          "terms: \u201cWhat feels urgent to me in this post-pandemic, mid-AI moment is making sure "
          "artists don\u2019t feel alone or disposable.\u201d [7]", "body"),
    ]


def dev_tools(S):
    return [
        P("Software development has the deepest experimental literature and the widest gap between tool "
          "categories. Autocomplete assistants are the baseline; chat-based coding agents and "
          "issue-to-pull-request workflows are newer and less well evaluated. The most cited controlled "
          "result comes from a study of 95 professional developers randomly split into two groups, asked "
          "to write an HTTP server in JavaScript: those using GitHub Copilot completed the task in about "
          "1 hour 11 minutes versus 2 hours 41 minutes for controls, a 55% speed difference that was "
          "statistically significant (p = .0017), with a 95% confidence interval for the speed gain of "
          "21% to 89% [5]. The wide interval is itself informative: the average is large, but the "
          "distribution of individual gains is not uniform.", "body"),
        P("Field evidence points in the same direction but with smaller and more heterogeneous effects. "
          "A field experiment across 66 firms and 7,137 knowledge workers found that treated users "
          "spent about two fewer hours per week on email, with intent-to-treat estimates of a 1.4-hour "
          "(12%) reduction in Outlook email time and a local average treatment effect of 2 hours (17%) "
          "[6]. Although the outcome was email rather than code, the design is the strongest in the "
          "evidence base and it shows that access effects and use effects differ materially. Field "
          "trials across three companies reported a 26.08% increase in completed tasks for Copilot "
          "users, with the largest gains among less experienced developers, while a mixed-methods case "
          "study in a large public-sector agile organisation found no statistically significant change "
          "in commit-based activity after adoption [15]. The case-study literature is therefore "
          "consistent with faster task completion for many users alongside unchanged aggregate activity "
          "metrics at the team level.", "body"),
    ]


def dev_workflow(S):
    return [
        P("The most important null result is also the most specific. In a randomised controlled trial, "
          "16 experienced open-source developers with moderate AI experience completed 246 tasks in "
          "mature projects where they had an average of five years of prior experience. Before starting, "
          "they forecast that allowing AI would reduce completion time by 24%; after the study they "
          "estimated a 20% reduction. Observed, however, was a 19% increase in completion time when AI "
          "was allowed \u2014 AI tooling slowed the developers down [4]. The authors attribute the result "
          "to the interaction of mature codebases, limited model familiarity with that context, and the "
          "cost of generating, interpreting, and integrating suggestions. The finding does not generalise "
          "to greenfield feature work or to autocomplete-only use, but it directly contradicts the "
          "assumption that experienced engineers gain uniformly from assistance.", "body"),
        P("The workflow consequences are about review and learning rather than keystrokes. When generated "
          "code is accepted, it still needs tests, context, and an accountable author; a 55% faster "
          "completion on a synthetic task does not automatically translate into a 55% shorter delivery "
          "cycle once review, integration, and rework are included. The case study found no significant "
          "change in commit-based activity after adoption, which is what one would expect if the time "
          "saved were absorbed by verification, surrounding work, or changed task selection [15]. There "
          "is also a distributional concern: field trials report the largest gains for less experienced "
          "developers, which could narrow the skill gap in throughput while leaving architectural and "
          "judgement advantages intact, or could widen it if juniors substitute generated output for "
          "the practice that builds judgement. The evidence reviewed here cannot distinguish those "
          "paths, and that ambiguity is itself a finding for staffing and training policy.", "body"),
    ]