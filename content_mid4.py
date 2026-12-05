# -*- coding: utf-8 -*-
from build_lib import *
from reportlab.platypus import PageBreak


def section7():
    s = []
    s.append(P("7. Operational cost and the economics of space", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("7.1 The cost structure matters more than the policy label", h2))
    s.append(P("Remote work is usually discussed as a labour-cost and benefit item, but the largest "
               "directly observable change is in the cost and use of physical space. The relevant "
               "metric is cost per productive full-time equivalent, not cost per seat, because a "
               "fixed cost spread over fewer occupied seats rises even when the total does not "
               "fall. Colliers' Occupier Cost Index for 2023 reports the cost of office occupancy "
               "in Europe at EUR 9,529 per full-time equivalent per year, an increase of about four "
               "percent on the prior year. The same report found that actual occupancy in many "
               "buildings fell below 40 percent, which raised the effective cost of an occupied "
               "full-time equivalent to EUR 23,823 and identified a potential saving of up to 28 "
               "percent through better utilisation, consolidation and service redesign "
               "(Colliers 2023). The distinction between nominal occupancy cost and cost per "
               "resident is the single most important technical point in this section."))
    s.append(P("Two further anchors illustrate the magnitude and its limits. Cisco reported cutting "
               "its office footprint by about half and saving roughly USD 500 million, a result "
               "driven by a deliberate consolidation programme rather than by remote work alone. "
               "Global Workplace Analytics, as reported by Fortune in 2022, estimated up to USD "
               "11,000 per employee per year in savings at two to three remote days per week, and "
               "found that 60 percent of firms planned reductions of at least 50 percent in office "
               "space. Those figures are planning estimates from an advocacy-oriented source and "
               "should be read as order-of-magnitude, not as measured average savings. The same "
               "reporting notes that the pre-pandemic norm of about 150 square feet per employee "
               "is now widely treated as excess in hybrid arrangements."))

    s.append(P("7.2 Where savings come from and where they disappear", h2))
    s.append(P("Savings arise from four channels: reduced hot-desking and ancillary space, "
               "lower service and cleaning intensity per occupied seat, avoided lease and fit-out "
               "costs, and reduced absenteeism and turnover cost. Each has a different evidence "
               "profile. Space and lease savings are the most documented and are largely a function "
               "of utilisation and lease expiry timing. Absenteeism and turnover savings are real "
               "but are usually small relative to rent and are easily overstated when applied to "
               "work that cannot be done remotely. Coordination and throughput costs can offset "
               "savings, particularly where teams are distributed across time zones or where "
               "presence is irregular, because the cost of scheduling and re-specifying work is a "
               "real operating expense."))
    s.append(P("The cost side also includes items that do not appear in a facilities budget. "
               "Home-office equipment and connectivity, expanded IT and security support, "
               "increased real-estate transaction costs during consolidation, and the managerial "
               "time required to run distributed teams all fall on the organization or on the "
               "employee. The evidence does not support a general claim that remote work is cost-"
               "saving for the employer; it supports the narrower claim that space-intensive "
               "firms with high occupancy and disciplined consolidation can save substantially, "
               "while firms with fixed costs, regulated premises or heavy coordination needs may "
               "not."))

    s.append(P("7.3 Illustrative decomposition of the space question", h2))
    s.append(P("Table 5 separates cost channels by mechanism and by the quality of available "
               "evidence. It is deliberately qualitative in its conclusions: the published data "
               "support directional claims about space and utilisation far better than they support "
               "precise percentage estimates of total remote-work savings. The table is an original "
               "synthesis and is not a source of measured averages.", body))
    rows = [["Cost channel", "Mechanism", "What the evidence shows", "Anchor figure", "Evidence strength"],
            ["Occupancy and rent", "Fixed or stepped lease cost per seat; cost per resident FTE rises as occupancy falls", "Colliers 2023: EUR 9,529 per FTE per year in Europe; occupancy below 40% raised effective cost to EUR 23,823 and implied up to 28% savings through utilisation", "EUR 9,529 and EUR 23,823 per FTE per year (2023)", "Moderate, single index"],
            ["Space consolidation", "Reduction in footprint, hot-desking and ancillary space", "Cisco reported ~50% footprint reduction and ~USD 500 million saved; 60% of firms planned at least 50% space reduction (2022 planning data)", "~USD 500 million (Cisco); 50% footprint (Cisco)", "Weak to moderate, firm case"],
            ["Absenteeism and turnover", "Reduced commuting, improved retention", "Remote work improves retention and recruitment, especially for location-flexible workers; magnitude varies by role and labour market", "Direction positive; no reliable pooled average", "Moderate for direction, weak for size"],
            ["Coordination and management", "Scheduling, re-specification, supervisory time", "Irregular hybrid presence is associated with lower innovation and higher coordination cost; scheduled presence mitigates", "Idea output -22% per employee per month where hybrid presence is uncoordinated", "Moderate, single firm"],
            ["Home infrastructure and IT", "Equipment, connectivity, security and support", "Reported by firms and employees; rarely quantified in peer-reviewed work and often borne partly by employees", "Not reliably measured in the sources used here", "Weak"],
            ["Real-estate transaction cost", "Lease breakage, fit-out and migration", "Concentrated in consolidation events; large in absolute terms but episodic", "Not estimated in the sources used here", "Weak"]]
    s += fig_note("T5", "Operational cost channels of remote and hybrid work, with evidence strength",
                  "Sources: Colliers 2023; Cisco case as reported in Fortune 2022; Global Workplace Analytics via Fortune 2022; "
                  "Gibbs, Mengel & Siemroth 2024; Barrero, Bloom & Davis 2023. Original synthesis by the author. "
                  "Anchor figures are as reported by the cited source and are not pooled or re-estimated.",
                  width=485)
    s.append(make_table(rows, [26 * mm, 32 * mm, 52 * mm, 34 * mm, 24 * mm], font=6.6))
    s.append(Spacer(1, 2 * mm))
    s.append(P("7.4 What the cost evidence does not establish", h2))
    s.append(P("Three claims should be treated as unsupported. First, that a specific percentage "
               "saving applies to a generic firm: the available estimates are firm-specific, "
               "period-specific and frequently produced by parties with an interest in the answer. "
               "Second, that remote work reduces total employment cost: it redistributes cost across "
               "space, equipment, coordination and management, and the net effect depends on the "
               "baseline lease structure. Third, that lower occupancy is automatically cheaper: if "
               "fixed costs remain and utilisation falls, cost per productive FTE rises, as the "
               "Colliers figures demonstrate. The defensible conclusion is that remote work changes "
               "the cost structure and that the savings are contingent on lease timing, utilisation "
               "and consolidation discipline."))
    s.append(PageBreak())
    return s


def section8():
    s = []
    s.append(P("8. Small and mid-market firms and voluntary remote-first models", h1))
    s.append(Rule(175 * mm, color=TEAL, thickness=1.0, space=4))
    s.append(P("8.1 Why the 50 to 2,000 employee band is a distinct case", h2))
    s.append(P("Large-firm evidence dominates the literature because large firms have the data "
               "infrastructure to measure productivity. That is a serious limitation, because the "
               "managerial and connectivity constraints that determine whether remote work works "
               "are more acute in smaller organizations. Crescenzi, Rigo and Valliappan (2026) "
               "address this directly with a CBI Economics-supported survey of 801 UK firms, of "
               "which 707 (88 percent) had adopted remote or hybrid work at some point. The survey "
               "was fielded in the first two weeks of July 2025. The report's size bands are "
               "micro (1-9 employees), small, medium (50-249) and large (250+); the 50-2,000 band "
               "specified in the order is therefore represented by the medium and large categories, "
               "with the caveat that 'large' aggregates firms of very different scale and the "
               "survey does not separate firms in the 250-2,000 range from larger ones. This is a "
               "real limitation and is stated rather than smoothed over."))

    s.append(P("8.2 Adoption is hybrid and it is staying", h2))
    s.append(P("Among the 707 adopting firms, about half had increased remote or hybrid use since "
               "the pandemic (30 percent) and 22 percent had maintained it, while 31 percent had "
               "scaled back and only 16 percent had discontinued it altogether. Hybrid is the "
               "dominant model: half of firms that adopted remote work have a one-to-two-day-per-"
               "week policy, and one in four allow three to four days. Among firms that reduced "
               "remote use, more than 80 percent of their employees are in hybrid arrangements and "
               "only 5 percent are fully remote. The practical reading is that the debate has moved "
               "from whether to allow remote work to how to schedule presence."))

    s.append(P("8.3 Reported productivity effects are strongly patterned by firm trajectory and capability", h2))
    s.append(P("The survey's central finding is that reported productivity effects are not distributed "
               "evenly. Firms that had discontinued remote work were considerably more likely to "
               "report negative productivity effects, at 65 percent, compared with 39 percent of "
               "firms that had reduced, 23 percent of those that had increased and 18 percent of "
               "those that had maintained. The authors report that this finding is robust to "
               "controls for sector, size, age and geography. The pattern should be read carefully: "
               "firms that discontinue may discontinue because they were failing, so reverse causation "
               "is plausible. The authors themselves note that the data are self-reported perceptions "
               "and that longitudinal evidence would be needed to establish causality more firmly."))
    s.append(P("Three enablers stand out. Early adoption is the strongest: firms that implemented "
               "remote work before 2020 report 42 percent positive and only 21 percent negative "
               "productivity outcomes, while late adopters are far more likely to report negative "
               "effects. Systematic investment in training more than doubles the likelihood of a "
               "positive report: 42 percent of firms that invested in remote and hybrid training "
               "report positive productivity impacts against 20 percent of those that did not. "
               "Formal management practices are associated with 32 percent positive outcomes "
               "against 20 percent among firms without such practices, with examples including "
               "structured check-ins, revised key performance indicators and virtual team building. "
               "The authors report that adopting even a single formal practice reduces the likelihood "
               "of negative impacts."))

    s.append(P("8.4 Wellbeing, recruitment and the spatial distribution of benefit", h2))
    s.append(P("More than half of firms identify staff wellbeing as a key benefit of remote and "
               "hybrid work, and around a quarter report improved access to labour markets, with "
               "large firms far more likely to cite easier recruitment and access to specialised "
               "skills. The distributional finding is important and often omitted: large firms can "
               "draw on national labour pools, while smaller firms' ability to benefit depends "
               "strongly on being based in London or the South East. Leadership resistance is most "
               "prevalent among large firms, whereas micro and small firms more frequently face "
               "connectivity constraints, and firms reporting negative productivity impacts are "
               "more likely to cite limited internal capacity as a barrier. The report concludes "
               "that remote work amplifies existing organisational strengths and weaknesses."))
    s.append(P("This has a direct implication for the order's requirement that the report address "
               "voluntary remote-first firms in the 50 to 2,000 employee band. Voluntary remote-first "
               "models are not merely a policy choice at smaller firms; they are often a response to "
               "recruitment constraints and to the absence of a local labour pool. The evidence "
               "suggests that the model works best where it is paired with formal management "
               "practices and training, and that it is most fragile in small firms with weak digital "
               "infrastructure and limited managerial capacity. The policy implication is that "
               "support for smaller firms should target capability, not permission."))

    rows = [["Firm characteristic (801 UK firms, 707 adopters)", "Reported finding", "Interpretation"],
            ["Adoption trajectory", "30% increased, 22% maintained, 31% scaled back, 16% discontinued remote or hybrid work", "Hybrid is the residual form; discontinuation is a minority"],
            ["Policy design", "Half of adopting firms use a 1-2 day per week policy; one in four allow 3-4 days; among those who reduced, >80% of employees are hybrid and only 5% fully remote", "Presence scheduling, not remote permission, is the operative variable"],
            ["Reported negative productivity effect", "65% of firms that discontinued; 39% of those that reduced; 23% of those that increased; 18% of those that maintained", "Strong association with discontinuation; reverse causation plausible"],
            ["Early adoption (pre-2020)", "42% positive, 21% negative productivity outcomes", "Early adopters report the most favourable profile"],
            ["Investment in remote/hybrid training", "42% positive vs 20% positive among non-investing firms", "Training roughly doubles the likelihood of a positive report"],
            ["Formal management practices", "32% positive vs 20% positive among firms without them", "Practices such as check-ins, revised KPIs and virtual team building are associated with gains"],
            ["Wellbeing as a key benefit", "More than half of firms", "Wellbeing is the most widely cited advantage"],
            ["Labour-market access", "Around a quarter of firms; large firms far more likely", "Recruitment benefit is size-dependent"],
            ["Spatial pattern", "Smaller firms' benefit depends on London/South East location; micro and small firms report connectivity constraints; large firms report leadership resistance", "Capability and location, not policy ideology, determine outcomes"]]
    s += fig_note("T6", "Firm-level evidence on remote and hybrid work from an 801-firm UK survey",
                  "Source: Crescenzi, Rigo & Valliappan (2026), Remote Work and Firm Productivity: Which UK Firms Benefit and Why, "
                  "LSE/CBI Economics, March 2026, based on a CBI Economics-supported survey fielded in the first two weeks of July 2025. "
                  "Self-reported perceptions, not objective performance measures. Original compilation.",
                  width=485)
    s.append(make_table(rows, [48 * mm, 72 * mm, 56 * mm], font=6.9))
    s.append(Spacer(1, 2 * mm))
    s.append(P("8.5 What smaller firms should take from the evidence", h2))
    s.append(P("The SME evidence supports four practical conclusions. First, treat hybrid scheduling "
               "as the design problem: a defined pattern of presence, coordinated at team level, "
               "is associated with better outcomes than discretionary presence. Second, invest in "
               "managerial capability before investing in policy: training and formal practices are "
               "the two enablers with the clearest reported association with positive outcomes. "
               "Third, address connectivity explicitly, because for small firms it is a binding "
               "constraint rather than a nicety. Fourth, measure outcomes locally: the firm-level "
               "survey's central message is that remote work amplifies existing capabilities, so "
               "the relevant question is what this firm's collaboration, onboarding and monitoring "
               "practices look like, not what another firm of a similar size reports."))
    s.append(PageBreak())
    return s