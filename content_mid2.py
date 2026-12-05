# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak


def section4():
    s = []
    s.append(P("4. Productivity: what the evidence shows", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("4.1 Why the literature appears contradictory", h2))
    s.append(P("The apparent contradiction between studies reporting positive and negative remote-work "
               "effects dissolves once four questions are held constant: which outcome is measured, "
               "at what unit of analysis, under what identification strategy, and over what horizon. "
               "A study of output per hour for experienced software engineers and a study of firm "
               "value added per employee for a mixed workforce are not measuring the same thing, and "
               "neither is comparable to a study of idea quality. Once those distinctions are applied, "
               "the evidence is more coherent than the headline summary suggests: short-run individual "
               "throughput is roughly neutral to modestly negative for tasks that depend on coordination "
               "and on tacit knowledge transfer; hybrid arrangements recover much of the coordination "
               "loss while retaining a portion of the flexibility gain; and the largest costs appear in "
               "onboarding, weak-tie formation and long-run skill accumulation rather than in daily "
               "output."))

    s.append(P("4.2 Individual output per hour", h2))
    s.append(P("The single most cited individual-level estimate comes from Gibbs, Mengel and Siemroth "
               "(2023), who use personnel and analytics data from more than 10,000 skilled professionals "
               "at an Indian IT services firm that abruptly moved all employees from office to home in "
               "March 2020. Their result is a decline in output per hour of 8 to 19 percent, with the "
               "range arising from different reasonable productivity definitions. The mechanism matters "
               "as much as the magnitude: hours worked increased, including an 18 percent increase in "
               "work outside normal business hours, while output declined slightly in absolute terms. "
               "The firm's primary performance measure held roughly flat, so the entire productivity "
               "effect is a time-elasticity effect. Employees worked more to produce the same output. "
               "That pattern is consistent with a coordination and interruption-cost story rather than "
               "with a simple loss of concentration, and it predicts that the effect should be largest "
               "for interdependent, process-heavy work and smallest for independent, individually "
               "measurable work."))
    s.append(P("Choudhury, Foroughi and Larson study a different design and find a positive effect. At "
               "the United States Patent and Trademark Office, examiners were given geographic as well "
               "as schedule flexibility. The authors estimate a 4.4 percent increase in output, with no "
               "increase in rework, and report that examiners in the treatment group worked measurably "
               "more. The contrast with Gibbs et al. is informative: the patent office separates "
               "examiners from their managers and from each other for most of the work, so the "
               "coordination penalty that dominates in a service-delivery environment is largely absent. "
               "The same study also reports that the gain was concentrated in examiners whose work "
               "lacked strong interdependence."))
    s.append(P("Barrero, Bloom and Davis (2023) provide the broader market-level picture. Their analysis "
               "of survey and payroll data finds that working from home is now a persistent feature of "
               "the US labor market, with 40 percent of workers in the most remote-friendly occupations "
               "working from home at least one day a week, and estimates that fully remote work is "
               "associated with productivity roughly 10 percent below fully in-person work while hybrid "
               "work shows no measurable productivity difference. The same paper finds that remote "
               "work improves recruitment and retention, particularly for workers who value location "
               "flexibility. The 10 percent figure is a market association, not a causal estimate for a "
               "specific firm, but its direction and its hybrid null result are consistent with the "
               "individual-level studies."))

    s.append(P("4.3 Collaboration and information flow", h2))
    s.append(P("Yang et al. (2022) analyse communications metadata for 61,182 Microsoft employees over "
               "2020. They report that the composition of collaboration networks became more siloed, "
               "with cross-group collaboration falling by roughly 25 percent, and that total workday "
               "time in meetings and calls fell by about 5 percent while asynchronous and after-hours "
               "communication increased. The important finding is not the time change but the network "
               "change: the firm's connectivity across teams weakened at the same time as individual "
               "output measures in many teams held up. That combination explains a great deal of the "
               "mixed literature, because cross-group weak ties are the mechanism by which firms "
               "generate novel solutions, and they are precisely the tie that remote work degrades "
               "first."))
    s.append(P("Emanuel, Harrington and Pallais (2026) address the same question with a different design. "
               "Using Fortune 500 engineering data from 2019 to 2024, they find that co-location with "
               "teammates increased the coding feedback an engineer received by 18.3 percent and "
               "improved code quality. The effect was not uniform: gains were concentrated among "
               "less-tenured and younger engineers, while more experienced engineers wrote less code "
               "when seated near teammates. That last result is a useful corrective to a naive "
               "proximity narrative. Proximity is not universally productive; it is productive for "
               "feedback-seeking and skill acquisition, and it can displace independent, deep work "
               "for senior practitioners."))
    s.append(P("These three studies point to a consistent mechanism: remote work changes the mix of "
               "communication from synchronous, high-bandwidth, implicitly shared context to "
               "asynchronous, explicit, ticket-mediated communication. That shift is efficient for "
               "transactional work and costly for work that requires mutual interpretation. The "
               "practical implication for management is that the relevant question is not how many "
               "days are remote but which activities require the synchronous, co-present mode, and "
               "whether those activities are scheduled deliberately."))

    s.append(P("4.4 Innovation and idea generation", h2))
    s.append(P("Gibbs, Mengel and Siemroth (2024) extend their firm's data to innovation, covering more "
               "than 48,000 employees at the same Indian IT services firm. They find that the quantity "
               "of ideas submitted per employee per month did not change when work moved fully remote, "
               "but the assessed quality of ideas fell. In the subsequent hybrid phase, the quantity "
               "of ideas fell by 22 percent per employee per month relative to office work, and the "
               "innovation penalty was largest in teams that were poorly coordinated in terms of when "
               "members were physically present. The coordination interaction is the central finding: "
               "hybrid work is not a fixed quantity of remote work but a schedule design problem, and "
               "a hybrid schedule that spreads presence unpredictably can be worse than either extreme "
               "for discovery."))
    s.append(P("Brucks and Levav (2022) provide a complementary laboratory result. Using a large set of "
               "idea-generation tasks, they find that participants working virtually produced fewer "
               "and less creative ideas than participants working in the same room, and that this "
               "effect was mediated by the degree to which participants could build on one another's "
               "ideas. The laboratory result does not transfer directly to a large organization, but it "
               "identifies the mechanism: remote work constrains the improvisational, "
               "serendipitous exchange that produces novel combinations, particularly in early-stage "
               "creativity where the goal is exploration rather than refinement. The implication is "
               "temporal. Remote work may be adequate for convergent, well-specified work and costly "
               "for divergent, exploratory work, and organisations that run both from the same policy "
               "will capture the first benefit and bear the second cost."))

    s.append(P("4.5 Human capital, onboarding and long-run outcomes", h2))
    s.append(P("The strongest long-run evidence concerns early-career development, and it comes from two "
               "directions. Emanuel and Harrington (2024) study a Fortune 500 firm before and after "
               "office closures and find that remote workers answered 12 percent fewer calls per hour "
               "before the pandemic, that the gap narrowed by 4 percent once everyone was remote, and "
               "that an 8 percent productivity gap persisted because of negative selection into remote "
               "jobs; call quality and the promotion rates of formerly on-site workers declined. Their "
               "cost-benefit analysis concludes that turnover and rent savings can outweigh the "
               "productivity loss but not the cost of attracting less productive workers. "
               "Emanuel, Harrington and Pallais (2026) use national US data and find scarring effects on "
               "young college graduates: in remotable jobs, the young graduate unemployment rate rose "
               "relative to older graduates between 2017-2019 and 2022-2024, a pattern absent in "
               "non-remotable jobs, and the authors estimate that remote work accounts for 64 percent "
               "of the total increase in young graduate unemployment over that period. The mechanism "
               "is not that remote work prevents learning in principle; it is that it removes the "
               "informal, observational and low-cost forms of learning that juniors depend on, and "
               "that mentorship only functions when colleagues are physically present."))
    s.append(P("This creates a generational and tenure gradient that is invisible in aggregate "
               "productivity statistics. Aggregate output per hour can rise while the pipeline of "
               "future senior capability is thinned. The economic cost of that thinning is real but "
               "slow to appear, which is precisely why it is underweighted in short-horizon "
               "evaluations and in the corporate attention that typically accompanies a return-to-office "
               "debate. A defensible synthesis must therefore treat remote work as a portfolio of "
               "decisions by role and career stage rather than as a single organizational variable."))

    s.append(P("4.6 Heterogeneity: who and what", h2))
    s.append(P("The moderators that recur across the literature are: task interdependence; the "
               "presence of a measurable individual output; the experience level of the worker; the "
               "quality of the managerial practice surrounding the arrangement; and the availability "
               "of a suitable home workspace. Gajendran et al. (2024) synthesise 108 studies with "
               "45,288 observations and report a small positive average relationship between remote "
               "work and supervisor-rated performance, a small negative relationship with face-to-face "
               "interaction and co-worker satisfaction, and no meaningful average effect on "
               "productivity when productivity is measured objectively. Their most useful contribution "
               "is the dual-pathway argument: remote work raises perceived autonomy and reduces "
               "interruption, which lifts some performance perceptions, while reducing informal "
               "coordination, which costs others. The net is close to zero on average with substantial "
               "variance around it."))
    s.append(P("Mang and Anwar (2026) pool 3,574 estimates from 82 studies and find a small, "
               "statistically significant positive effect of remote work on productivity in both "
               "the pre-pandemic and post-pandemic periods, with the post-pandemic estimate somewhat "
               "larger. The authors are explicit that the pooled magnitude is economically small and "
               "that the distribution of effects is wide. This is the most direct available answer to "
               "the question 'what is the average effect', and it is not the dramatic figure that "
               "either side of the public debate usually cites."))
    s.append(P("A third source of heterogeneity is selection. Firms and workers that choose remote work "
               "differ systematically from those that do not, and the difference is correlated with "
               "the outcome. Studies that exploit exogenous variation, such as a firm-wide mandate, a "
               "policy change at a public agency, or a randomisation of shift and location, are more "
               "credible than comparisons of remote and on-site volunteers. This is why the strongest "
               "estimates in this report come from the Choudhury, Foroughi and Larson and Emanuel "
               "studies, and why the industry survey results in Section 8 should be read as reported "
               "perceptions rather than as causal effects."))

    s.append(P("4.7 What the productivity evidence supports", h2))
    s.append(P("Three conclusions are well supported. First, fully remote work imposes a measurable "
               "cost on tasks that require coordination, tacit knowledge transfer or early-stage "
               "creativity, with estimated output-per-hour reductions in the 4 to 19 percent range "
               "across the best-identified studies, and the effect is largest for interdependent work "
               "and for less-experienced workers. Second, hybrid work recovers much of the coordination "
               "loss and is the arrangement with the most consistent neutral-to-positive profile in the "
               "meta-analytic literature, provided presence is scheduled and coordinated. Third, "
               "remote work reliably produces benefits in autonomy, recruitment and retention, which "
               "are real economic returns even when they do not appear in an hourly output measure. "
               "The absence of a large, universal productivity gain is the finding. The existence of "
               "conditional gains and costs is the practical content of the evidence."))

    rows = [["Study / source", "Population and setting", "Design", "Outcome", "Reported effect"],
            ["Gibbs, Mengel & Siemroth (2023)", ">10,000 IT professionals, Indian IT services firm, Mar 2020 discontinuity", "Before-after, personnel and analytics data", "Output per hour", "-8% to -19%; hours +18% outside business hours; output roughly flat"],
            ["Choudhury, Foroughi & Larson", "US Patent and Trademark Office examiners, geographic and schedule flexibility", "Quasi-experimental policy variation", "Output, rework", "+4.4% output; no increase in rework"],
            ["Barrero, Bloom & Davis (2023)", "US labour market, remote-friendly occupations", "Survey and payroll data", "Productivity, recruitment, retention", "Fully remote ~10% below fully in-person; hybrid no measurable difference"],
            ["Yang et al. (2022)", "61,182 Microsoft employees, 2020", "Longitudinal network analysis of metadata", "Collaboration structure, meeting time", "Cross-group collaboration ~-25%; meetings and calls ~-5%"],
            ["Emanuel, Harrington & Pallais (2026)", "Fortune 500 engineers, 2019-2024", "Within-firm comparison of co-location", "Coding feedback, code quality", "Feedback +18.3%; quality gain; concentrated in less-tenured engineers"],
            ["Gibbs, Mengel & Siemroth (2024)", ">48,000 employees, same firm, office / remote / hybrid phases", "Event study", "Idea quantity and assessed quality", "Idea quantity unchanged fully remote; quality down; hybrid -22% ideas per employee per month; worst in poorly coordinated teams"],
            ["Brucks & Levav (2022)", "Laboratory idea-generation tasks", "Experimental, virtual vs in-room", "Number and creativity of ideas", "Fewer and less creative ideas virtually; mediated by ability to build on others' ideas"],
            ["Gajendran et al. (2024)", "108 studies, 45,288 observations", "Meta-analysis", "Performance, satisfaction, interaction", "Small positive supervisor-rated performance; small negative co-worker satisfaction; null objective productivity"],
            ["Mang & Anwar (2026)", "82 studies, 3,574 estimates", "Meta-analysis", "Productivity", "Small positive effect pre- and post-pandemic; post-pandemic somewhat larger; economically modest"],
            ["Emanuel & Harrington (2024)", "US college graduates entering labour market, 2021-2022", "Observational with comparison groups", "Early-career outcomes", "Remote-only entry associated with scarring"]]
    s += fig_note("T2", "Evidence on productivity, collaboration and innovation, by design and outcome",
                  "Sources as listed in the right-hand column and in the reference list. Effects are as reported by the original authors; "
                  "ranges reflect differing definitions within a single study where the source reports one. Original compilation by the author.",
                  width=485)
    s.append(make_table(rows, [27 * mm, 34 * mm, 27 * mm, 27 * mm, 47 * mm], font=6.6))
    s.append(Spacer(1, 3 * mm))

    s.append(P("Figure 2 summarises the distribution of reported productivity effects by outcome type. "
               "It is a summary of the magnitudes reported above, not a pooled estimate, and the "
               "visual spread is the finding: the same arrangement produces effects that range from a "
               "double-digit loss on interdependent service work to a 4.4 percent gain on an "
               "individually measured regulatory task.", body))
    d = Drawing(470, 240)
    d.add(Rect(0, 0, 470, 240, fillColor=colors.white, strokeColor=colors.HexColor("#cccccc")))
    d.add(String(235, 224, "Reported effects on productivity and related outcomes",
                 fontName="Helvetica-Bold", fontSize=8.2, fillColor=NAVY, textAnchor="middle"))
    items = [("Fully remote, interdependent\nservice work", -19, -8, colors.HexColor("#a33b3b")),
             ("Fully remote, individual\nmeasurable task", 4.4, 4.4, TEAL),
             ("Hybrid, scheduled and\ncoordinated", -1, 1, colors.HexColor("#c9a227")),
             ("Co-location, junior\nfeedback loop", 18.3, 18.3, colors.HexColor("#7fa8b3"))]
    x0, y0, bw, gap = 58, 40, 70, 26
    for i, (lab, lo, hi, col) in enumerate(items):
        x = x0 + i * (bw + gap)
        if lo < 0:
            d.add(Rect(x, y0 + 100 * lo / 25, bw, 100 * abs(lo) / 25, fillColor=col, strokeColor=colors.white))
        else:
            d.add(Rect(x, y0 + 100 * 0 / 25, bw, 100 * hi / 25, fillColor=col, strokeColor=colors.white))
        d.add(String(x + bw / 2, 16, lab, fontName="Helvetica", fontSize=6.6, fillColor=colors.HexColor("#222222"), textAnchor="middle"))
    d.add(Line(58, 100, 58 + 3 * (bw + gap) + bw, 100, strokeColor=colors.HexColor("#888888")))
    s.append(d)
    s.append(Spacer(1, 2 * mm))
    s.append(P("Figure 2. Reported productivity effects by task type and work arrangement, as reported in the "
               "cited studies. Bars are drawn at the reported point estimate where a single figure is given, "
               "and at the reported range where a range is given. Original visualisation by the author.", source))
    s.append(PageBreak())
    return s