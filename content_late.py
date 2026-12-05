# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak


def section9():
    s = []
    s.append(P("9. Methodological limitations and contradictions", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("9.1 The contradictions, stated plainly", h2))
    s.append(P("A synthesis that does not name its contradictions is advocacy. Five contradictions are "
               "material to this topic."))
    s.append(P("<b>Contradictory one: the sign of the productivity effect.</b> Gibbs, Mengel and "
               "Siemroth (2023) estimate an 8 to 19 percent decline in output per hour for skilled "
               "professionals moving to full remote work, Choudhury, Foroughi and Larson estimate a "
               "4.4 percent increase for patent examiners with geographic and schedule flexibility, "
               "and Mang and Anwar (2026) pool 3,574 estimates into a small positive average. The "
               "contradiction is resolved by the outcome and the task: the negative estimates come "
               "from interdependent service work measured as output per hour, the positive estimate "
               "comes from an individually measured, weakly interdependent regulatory task, and the "
               "pooled average weights both. A single sign for 'remote work' is not supported."))
    s.append(P("<b>Contradictory two: engagement and wellbeing point in different directions.</b> "
               "Gallup's data show exclusively remote workers as the most engaged group (31 percent) "
               "but the least likely to be thriving (36 percent against 42 percent for hybrid) and the "
               "most likely to report loneliness (25 percent against 16 percent). These are not "
               "contradictory findings; they are different constructs. The error to avoid is treating "
               "engagement as a proxy for wellbeing or as a proxy for productivity."))
    s.append(P("<b>Contradictory three: hybrid is both neutral and harmful.</b> The large US analysis "
               "finds no measurable productivity difference for hybrid work, while Gibbs, Mengel and "
               "Siemroth (2024) find that hybrid reduced ideas per employee per month by 22 percent "
               "and that the penalty was concentrated in teams with irregular presence. The distinction "
               "is between hybrid as an arrangement label and hybrid as a scheduling design. Hybrid "
               "with coordinated presence is close to neutral on throughput; hybrid with arbitrary "
               "presence is a coordination failure that can be worse than either extreme."))
    s.append(P("<b>Contradictory four: remote work saves money and raises cost per worker.</b> "
               "Global Workplace Analytics, as reported by Fortune, estimated up to USD 11,000 per "
               "employee per year at two to three remote days. Colliers (2023) finds that falling "
               "occupancy below 40 percent raised effective cost per resident full-time equivalent to "
               "EUR 23,823 against a nominal occupancy cost of EUR 9,529. Both can be true because "
               "they measure different things: the first is a planning estimate of avoided costs at "
               "a given utilisation, the second is a cost-per-resident arithmetic at a lower "
               "utilisation with fixed costs retained. The contradiction dissolves only when the "
               "utilisation assumption is made explicit."))
    s.append(P("<b>Contradictory five: the work model matters, and it does not.</b> McKinsey's 2025 "
               "analysis reports that the working model is less important than five organisational "
               "practices for collaboration, connectivity, innovation, mentorship and skill "
               "development. Gibbs et al. report a large negative effect of a specific work model on "
               "output per hour. These are not competing claims about the same outcome: the McKinsey "
               "finding is about the relative importance of levers, and the Gibbs finding is about the "
               "effect of one lever in a specific setting. Practices moderate the model effect; they "
               "do not make the model irrelevant."))

    s.append(P("9.2 Identification and design limits", h2))
    s.append(P("Only a minority of the evidence is quasi-experimental or experimental. The strongest "
               "designs in this review exploit a discontinuity (Gibbs et al. 2023), a policy variation "
               "(Choudhury et al.), a within-firm comparison of co-location (Emanuel et al. 2026), or a "
               "randomised introduction (the excluded Chinese travel-agency experiment, which is "
               "excluded from primary evidence under the order scope). Most other studies are "
               "before-and-after designs, cross-sectional comparisons, or surveys of self-reported "
               "effects. Before-and-after designs cannot separate the arrangement from the pandemic, "
               "from subsequent managerial change, and from general economic conditions. Survey "
               "designs cannot separate selection from causation because firms and workers who choose "
               "remote work differ from those who do not."))
    s.append(P("This is why the report assigns an evidence-strength tag to every classification and "
               "why the firm survey in Section 8 is described as reporting perceptions. It is also why "
               "the report does not compute a pooled effect size across heterogeneous studies: doing so "
               "would produce a number that is precise-looking and not meaningful."))

    s.append(P("9.3 Measurement limits", h2))
    s.append(P("Productivity measurement is the weakest link. Employer performance measures are typically "
               "chosen by managers, are aggregated at a level that may hide individual effects, and are "
               "often not comparable across firms or roles. Output measures in knowledge work frequently "
               "capture activity volume rather than value. Hours measures are especially fragile: the "
               "Gibbs et al. finding that hours rose 18 percent outside business hours while output "
               "was roughly flat shows that a gross-hours denominator can reverse the sign of a "
               "productivity calculation. Self-reported productivity, which dominates survey evidence, "
               "is subject to social desirability and to a well-documented tendency for remote workers "
               "to rate their own output more generously when they perceive scrutiny."))
    s.append(P("Adoption measures have their own problems. 'Worked from home at least sometimes' "
               "concentrates very different patterns into one category; 'usually working from home' "
               "is an intensity measure but depends on self-classification. Cross-country comparisons "
               "are further confounded by differences in occupational structure, by whether the survey "
               "covers the informal sector, and by the treatment of self-employed workers, who are "
               "often excluded from establishment-based samples."))

    s.append(P("9.4 Selection, generalisability and publication bias", h2))
    s.append(P("The best-identified studies cover skilled professionals at large services firms. "
               "That population is atypical in several respects: high digital intensity, measurable "
               "individual output, and managerial capacity to experiment. Extrapolation to manufacturing, "
               "care work, public administration, small firms and routine service work is not supported "
               "by the evidence reviewed here. The UK survey mitigates this by covering 801 firms across "
               "sectors, but it relies on self-report and cannot resolve causality."))
    s.append(P("Publication bias is likely in both directions. Firms with strong results have an "
               "incentive to publish or publicise them, and agencies have an incentive to emphasise "
               "growth. Conversely, firms that failed with remote work have an incentive to emphasise "
               "the failure. The meta-analytic literature partially addresses this by searching for "
               "unpublished estimates, but the underlying study population is still small and "
               "concentrated. The honest conclusion is that the central tendency is probably closer to "
               "zero than either pole of the public debate, with meaningful dispersion driven by task "
               "and practice."))

    s.append(P("9.5 The temporal problem", h2))
    s.append(P("The period 2020-2021 is a crisis regime. Arrangements were implemented under emergency "
               "conditions, often without the management practices that later evidence identifies as "
               "the determining factor. Productivity estimates from that period therefore estimate the "
               "effect of an unmanaged remote-work experiment, not the effect of a designed hybrid "
               "policy. Conversely, 2023-2025 data reflect a more deliberate policy environment but "
               "often lack the individual-level instrumentation needed to measure output. The literature "
               "is therefore weakest exactly where the policy question is most current: well-identified "
               "evidence on designed hybrid arrangements in ordinary conditions is scarce."))

    s.append(P("9.6 What would resolve the disagreements", h2))
    s.append(P("Five design features would materially improve the evidence base. First, outcome measures "
               "that separate individual throughput, team output and firm value added, measured over "
               "at least two horizons. Second, randomisation or credible discontinuity of scheduling "
               "rules, not merely of location, since scheduling is the variable that appears to matter. "
               "Third, stratification by task interdependence and by worker tenure, because the "
               "moderators are identified in the literature but rarely tested interactionally at scale. "
               "Fourth, pre-registered analysis plans and independent measurement to reduce "
               "self-report and incentive effects. Fifth, inclusion of small and mid-market firms with "
               "adequate instrumentation, which is the population least represented in the strongest "
               "studies."))

    rows = [["Limitation", "What it distorts", "Evidence at particular risk", "Mitigation available now"],
            ["Crisis-period implementation (2020-21)", "Confounds arrangement with emergency conditions and absent management practices", "Early before-and-after productivity estimates, including the -8% to -19% range", "Treat as upper-bound estimates of unmanaged remote work; require 2023-25 designed-arrangement evidence for policy"],
            ["Self-reported outcomes", "Social desirability, perceived scrutiny, definitional drift", "The 801-firm survey; most industry whitepapers; Buffer-type samples", "Weight objective or independently verified measures higher; report self-reported and objective measures separately"],
            ["Aggregation and measurement", "Gross-hours denominators can reverse sign; team output hides individual effects", "All output-per-hour estimates where hours are self-managed", "Report output per hour and total output; report hours separately; use validated performance data where available"],
            ["Selection and non-random adoption", "Compares unlike firms and workers", "Most cross-sectional regional comparisons; most corporate case studies", "Prefer discontinuity, mandate or randomisation; adjust for observable heterogeneity; state direction of likely bias"],
            ["Publication and incentive bias", "Central tendency shifted toward salient results", "Vendor studies; advocacy-oriented estimates such as per-employee savings claims", "Seek unpublished estimates; discount planning figures; triangulate across independent sources"],
            ["Narrow populations", "Over-generalises from skilled professionals at large firms", "Generalisations to SMEs, care, manufacturing and public sector", "Use the UK 801-firm survey for firm-level inference; treat sector transfer as a hypothesis, not a finding"],
            ["Short time horizons", "Misses onboarding, mentoring and career effects", "All quarterly and annual output metrics; most cost-benefit claims", "Add annual capability indicators: onboarding time, promotion rates, weak-tie breadth, feedback volume"]]
    s += fig_note("T7", "Methodological limitations, what they distort, and available mitigations",
                  "Author's synthesis of the design and measurement issues discussed in Sections 2 and 9, informed by "
                  "Gibbs, Mengel & Siemroth 2023; Choudhury, Foroughi & Larson; Emanuel, Harrington & Pallais 2026; "
                  "Crescenzi, Rigo & Valliappan 2026; and the meta-analyses of Gajendran et al. 2024 and Mang & Anwar 2026. "
                  "Original compilation.",
                  width=485)
    s.append(make_table(rows, [34 * mm, 40 * mm, 44 * mm, 58 * mm], font=6.7))
    s.append(PageBreak())
    return s


def section10():
    s = []
    s.append(P("10. Conditional synthesis", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("10.1 What the evidence supports", h2))
    s.append(P("The defensible synthesis is conditional rather than categorical. Six propositions are "
               "supported by the evidence reviewed here."))
    s.extend(B([
        "<b>Remote work is structurally higher than the pre-2020 baseline in every region with "
        "reliable data.</b> The exact level varies widely with occupational composition and survey "
        "definition, but the direction is consistent across North America, Europe, Oceania and "
        "Southeast Asia.",
        "<b>Hybrid is the modal and best-supported arrangement.</b> It is the dominant form in the UK, "
        "in Australia's stable equilibrium, in Singapore's establishment data and in the meta-analytic "
        "literature, and it is the arrangement with the fewest reported adverse average effects.",
        "<b>Fully remote work carries a measurable cost for interdependent, coordination-heavy and "
        "early-stage creative work.</b> The estimated cost is in the range of 4 to 19 percent on output "
        "per hour in the best-identified studies, with the largest effects for less-experienced workers "
        "and irregular schedules.",
        "<b>The largest costs are developmental and relational rather than transactional.</b> "
        "Onboarding, feedback, weak-tie formation and early-career progression are consistently "
        "worse at distance, while daily throughput for independent work is close to unchanged.",
        "<b>Management practice is a first-order variable, not a second-order adjustment.</b> Training, "
        "formal remote-management practices and coordinated presence are associated with materially "
        "better reported outcomes, and firms without them are the ones that report failures and "
        "discontinue arrangements.",
        "<b>Cost savings are contingent on lease timing, utilisation and consolidation discipline.</b> "
        "Remote work changes the cost structure; it does not automatically reduce it, and falling "
        "occupancy with fixed costs retained raises cost per productive worker.",
    ]))

    s.append(P("10.2 What the evidence does not support", h2))
    s.append(P("Four common claims should be rejected. The claim that remote work reliably multiplies "
               "productivity is not supported: the pooled effect is small and the distribution is wide. "
               "The claim that remote work reliably destroys productivity is also unsupported: the "
               "negative estimates are specific to interdependent tasks and to crisis implementation. "
               "The claim that a fixed return-to-office mandate is the efficient corrective is "
               "unsupported by any study reviewed here, because the evidence identifies practices and "
               "scheduling as the operative variables, not location as such. And the claim that "
               "self-reported survey preferences should determine policy is unsupported: stated "
               "preference is systematically higher than observed behaviour, and preference data come "
               "from self-selected samples."))

    s.append(P("10.3 A decision framework", h2))
    s.append(P("The evidence supports a four-step decision process rather than a universal policy. "
               "First, classify the work by interdependence and by whether individual output is "
               "measurable. Second, classify the workforce by tenure mix, because developmental needs "
               "are concentrated among juniors. Third, specify a presence pattern at team level with "
               "deliberate anchors for the activities that require synchronous co-presence, rather "
               "than a firm-wide day count. Fourth, instrument the outcome with both a throughput measure "
               "and a capability measure, reviewed at different horizons, and revisit after at least "
               "two cycles because the developmental effects accrue slowly."))
    s.append(P("This framework is consistent with the McKinsey finding that practices matter more than "
               "the model, with the Crescenzi finding that training and formal practices are the "
               "strongest enablers, and with the Gibbs et al. finding that coordination quality, not "
               "location per se, drives the innovation penalty. It is also consistent with the "
               "meta-analytic finding of small average effects, because a framework that varies the "
               "moderators will produce a distribution of effects rather than a single average."))

    s.append(P("10.4 Why the regional comparison is secondary", h2))
    s.append(P("The region-by-region structure required by the order is the right organising device for "
               "a comparative report, but the analysis suggests that arrangement and task dominate "
               "region. A fully remote interdependent role in a low-cost European market and a fully "
               "remote interdependent role in a high-cost North American market face the same "
               "coordination problem; what differs is the cost of the alternative, the availability "
               "of local talent, and the regulatory treatment of home work. Those are real differences, "
               "but they are differences in the cost and feasibility of the choice, not in the "
               "mechanism through which location affects output. The matrix should therefore be read "
               "as a description of where the evidence is and what it shows, not as a ranking of "
               "regions by suitability."))
    s.append(P("The one regional finding with genuine policy weight is distributional. Smaller firms' "
               "ability to benefit from remote work depends on location, with the UK survey finding "
               "that smaller firms outside London and the South East face a materially weaker case. "
               "That is a labour-market geography finding, and it argues for policy attention to "
               "connectivity and managerial capability in lower-opportunity regions rather than for "
               "uniform national remote-work mandates."))
    s.append(PageBreak())
    return s