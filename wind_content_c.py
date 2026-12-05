# -*- coding: utf-8 -*-
"""Sections 7-10 and annexes."""

from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, PageBreak

from wind_kit import P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, small, ref, body, CONTENT_W


def section7_story():
    s = []
    s += H1("7", "Planning interventions that work")

    s.append(H2("7.1 Six design principles"))
    s.append(P(
        "The evidence supports a consistent set of design principles, even though the evidence is "
        "stronger on mechanisms than on large-scale outcomes. First, exclusion before appraisal: it is "
        "cheaper to bind an area out of leasing than to litigate over a project that should never have "
        "been applied for. Second, plan before project: cumulative effects are a property of the "
        "pipeline, so the pipeline needs an assessment before the first lease is granted. Third, "
        "condition the lease, not only the construction consent: operating conditions are what make a "
        "25-30 year asset manageable. Fourth, early co-design with fishing communities and other "
        "affected users reduces both conflict and delay. Fifth, compensation is a residual tool, to be "
        "used where avoidance and minimisation have been exhausted and where the affected party can be "
        "made whole. Sixth, measure and adapt: monitoring without a decision trigger is not management."
    ))

    s.append(H2("7.2 The intervention matrix"))
    s.append(P(
        "Table 11 sets out the interventions that recur across the cases and the policy literature. The "
        "evidence column distinguishes what is well supported from what is plausible but thinly tested. "
        "No single intervention solves the problem; the value lies in combining exclusion, assessment, "
        "conditioning and benefit-sharing in the same planning cycle."
    ))
    s += TBL(
        "Table 11. Intervention matrix: what works, where, and what can go wrong.",
        ["Intervention", "What it does", "Where it is most relevant", "Evidence strength", "Precondition and failure mode"],
        [
            ["Binding exclusion maps", "Legally removes sensitive, critical or undeveloped areas from leasing before projects are screened", "All jurisdictions with designation systems; especially where leasing is competitive and fast", "High for avoiding hard conflicts; not a conservation strategy on its own", "Needs robust designation data and political will. Failure: map is stale, under-inclusive or overridden by economic pressure"],
            ["Acceleration areas with independent cumulative assessment", "Combines speed with an ex-ante assessment of the sea-basin case, attached to the area rather than the project", "EU-type acceleration regimes; large pipelined markets", "Moderate to high where the assessment is independent and published", "Failure: assessment becomes a formality, or the exemption removes exactly the evidence needed"],
            ["Plan-level cumulative assessment", "Assesses the combined effects of the approved and foreseeable pipeline against ecological thresholds", "Regions with multiple farms, cables and other users; North Sea, US Northeast, Baltic", "High as a method; uneven in application", "Needs a baseline, consistent metrics and a funding source. Failure: static study never updated"],
            ["Co-location with nature-inclusive design standards", "Designs the project to reduce disturbance and create or enhance habitat inside or near protected areas", "Belgium, Netherlands, Germany and other dense North Sea markets", "Moderate: site-specific evidence is positive, generalisability is limited", "Needs standards, monitoring and enforcement. Failure: 'nature-inclusive' as a label without measurable outcomes"],
            ["Adaptive operating conditions", "Links monitoring to operational changes such as seasonal limits, curtailment or pause protocols", "Projects with mobile species, high noise or migration windows", "Moderate: principles are sound; large-scale effectiveness is not yet well evidenced", "Needs authority, funding and data. Failure: monitoring that documents rather than triggers change"],
            ["Fisheries co-design and benefit-sharing", "Involves fishing communities early and shares revenue, compensation or local benefit", "US Atlantic, Taiwan, European North Sea, small-scale fisheries globally", "Moderate for social acceptance; mixed for ecological outcomes", "Needs credible institutions and fair distribution. Failure: consultation after siting, or compensation too small to matter"],
            ["Standardised mitigation and compensation funds", "Sets transparent calculation and payment rules for lost income and habitat loss", "US fisheries guidance; offset and mitigation markets; EU derogations", "Moderate: standards improve predictability, not necessarily outcomes", "Failure: funds are too small, slow or poorly audited; offsets are not ecologically equivalent"],
            ["Open baselines and shared data", "Funds and publishes standard, seasonal and deep-water baseline data", "All jurisdictions, especially data-limited and deep-water regions", "High as an enabler; direct effect depends on use", "Failure: data are collected but not used; commercial or privacy constraints block access"],
            ["Staged deployment of floating wind", "Pilots or commercial-scale projects with monitoring before larger expansion", "Deep-water markets and emerging floating industries", "Low to moderate: early-stage evidence", "Failure: staging becomes indefinite delay, or monitoring is not funded"],
            ["Decommissioning and circularity standards", "Sets removal, recycling and site-restoration obligations at the outset", "All markets, especially where asset lifetimes are long and end-of-life experience is limited", "Growing: regulatory need is clear; environmental performance data are limited", "Failure: standards are weak, bonds insufficient, or recycling claims unverified"],
        ],
        [34 * mm, 40 * mm, 38 * mm, 38 * mm, 40 * mm],
        font=6.7,
    )

    s.append(H2("7.3 A four-gate sequence"))
    s.append(P(
        "Most regulatory systems have a strong Gate 3 and weak Gates 1, 2 and 4. The sequence below is "
        "a planning model, not a prescription for one jurisdiction. Gate 1 is the sea plan: designate "
        "exclusions, set the cumulative baseline and define the thresholds. Gate 2 is the lease: allocate "
        "space with conditions, bonds and a duty to co-design. Gate 3 is the project: assessment, design, "
        "mitigation and agreement with affected users. Gate 4 is operation: monitoring, triggers, "
        "review and adaptation."
    ))
    s += TBL(
        "Table 10. A four-gate planning sequence for offshore wind and marine conservation.",
        ["Gate", "Core question", "Typical failure", "What good looks like"],
        [
            ["1. Sea plan", "Which areas cannot host energy development, and what is the cumulative baseline?", "Designation follows leasing; baseline is project-specific", "Binding exclusions and a published, updated regional baseline before the first auction"],
            ["2. Lease", "What conditions, bonds and obligations travel with the space?", "Lease is granted for development potential; conditions are added later or not at all", "Conditions, monitoring duties and decommissioning bonds are attached at lease stage"],
            ["3. Project", "Does this design avoid, minimise and restore before offsetting, and is the cumulative case addressed?", "Assessment is project-scoped, late and used to justify a predetermined layout", "Independent cumulative review, alternatives analysis and enforceable design conditions"],
            ["4. Operation", "Is the project performing as assumed, and who changes it when it is not?", "Monitoring is compliance-only; no authority to adapt", "Pre-agreed indicators, triggers, a decision-maker and a funded adaptation budget"],
        ],
        [26 * mm, 52 * mm, 46 * mm, 52 * mm],
        font=7.2,
    )
    s.append(P(
        "The sequence implies that the most cost-effective reform is often at Gate 1. If the exclusion "
        "map is good, fewer projects need Gate 3 defence, and the ones that proceed are those with a "
        "stronger case. If Gate 1 is weak, Gate 3 will absorb the conflict through litigation and delay.",
        small,
    ))

    s.append(H2("7.4 What the evidence supports and what it does not"))
    s.append(B(
        "<b>Supported.</b> Early exclusion reduces the number of incompatible projects; early engagement "
        "with fishing communities improves the terms of agreement; cumulative assessment identifies "
        "effects that single-project review misses; design conditions can reduce specific disturbance "
        "pathways; and published compensation standards reduce disputes."
    ))
    s.append(B(
        "<b>Plausible but thinly tested.</b> That co-location delivers net conservation gains at scale; "
        "that offset schemes reliably achieve equivalent outcomes; that benefit-sharing changes "
        "behaviour rather than compensation; and that adaptive management improves ecological outcomes "
        "rather than compliance."
    ))
    s.append(B(
        "<b>Not supported by the evidence reviewed.</b> That project-level environmental assessment is "
        "sufficient for basin-scale outcomes; that a speed rule can substitute for a spatial plan; or "
        "that monitoring without decision authority improves outcomes."
    ))
    s.append(PageBreak())
    return s


def section8_story():
    s = []
    s += H1("8", "Policy gap analysis")
    s.append(P(
        "The gaps are not primarily gaps in legal authority. Most jurisdictions have enough statutes, "
        "regulations and strategic frameworks to regulate offshore wind and marine conservation. The gaps "
        "are in integration: how the instruments are sequenced, how they are funded, and who has the "
        "authority to act when they conflict. Table 12 sets out ten gaps, the evidence for each, the "
        "consequence for lease decisions and the highest-value fix."
    ))

    s.append(H2("8.1 The five structural gaps"))
    s.append(B(
        "<b>Scale.</b> The policy unit is the project; the ecological and social unit is often the "
        "population, the basin or the fleet."
    ))
    s.append(B(
        "<b>Time.</b> Consent is designed for a construction phase; the asset operates for decades and "
        "the conservation picture changes."
    ))
    s.append(B(
        "<b>Data.</b> Assessment depends on surveys that are project-specific, seasonal and often "
        "confidential, while decisions are made on incomplete and unequally available information."
    ))
    s.append(B(
        "<b>Governance.</b> The lease authority, the conservation authority and the fisheries authority "
        "frequently sit in different ministries with different mandates and no single cumulative decision."
    ))
    s.append(B(
        "<b>Equity.</b> Costs and benefits are distributed unevenly: developers capture revenue, "
        "fishing communities and coastal residents may bear displacement and uncertainty, and the "
        "global south often has the biodiversity value but least of the data and finance."
    ))

    s.append(H2("8.2 Gap register"))
    s += TBL(
        "Table 12. Policy gaps, evidence, consequences and priority fixes.",
        ["Gap", "Evidence", "Consequence for lease decisions", "Priority fix"],
        [
            ["1. No plan-level cumulative requirement for most packages", "Kuempel et al. (2024); cumulative impact mapping; case appraisals", "Projects approved on isolated findings; combined effects discovered later", "Require cumulative assessment for packages above a threshold, with a published regional baseline"],
            ["2. Acceleration exemptions and overriding-public-interest presumptions", "RED III Articles 16a and 16f; BirdLife (2025); German draft rules", "Assessment skipped or weakened; litigation risk; design lock-in", "Exclude first; independent review for any exemption; publish the reasoning; time-limit presumptions"],
            ["3. Shallow and deep water treated as one regulatory category", "IEA (2019); floating wind literature; BOEM guidance excludes floating", "Floating projects face fixed-bottom assumptions or no applicable mitigation", "Technology-specific thresholds; guidance for mooring, dynamic cables and installation"],
            ["4. Designations without implementation or management", "Protected Planet Report 2024: 21% not implemented; 5.7% implemented or actively managed", "Developers face uncertain constraints; conservation outcomes may not occur", "Link designation support to management plans and monitoring; report implementation, not just area"],
            ["5. High-seas protection and assessment underdeveloped", "BBNJ in force 17 January 2026; coverage data show under 11% of protected area beyond national jurisdiction", "Fragmented governance; assessment gaps beyond national jurisdiction", "Use BBNJ institutions; coordinate high-seas MPAs; require regional assessment"],
            ["6. Fisheries and livelihood impacts managed late and unevenly", "BOEM 2025 guidance; Scottish appraisal; Taiwan model", "Compensation disputes; displaced effort; social opposition", "Early co-design; standard compensation; benefit-sharing; monitor displaced effort"],
            ["7. Monitoring is not linked to decisions", "Case evidence; adaptive management literature", "Conditions become documentation; effects go unaddressed", "Pre-agreed indicators, automatic triggers, named decision-maker and funded adaptation"],
            ["8. Floating and deep-water data and decommissioning are immature", "Floating wind literature; early-stage deployment", "Uncertainty is priced as delay or accepted without evidence", "Staged deployment; technology-specific monitoring; early decommissioning standards"],
            ["9. Spatial justice and global south capacity", "Coverage data; lease-market analysis", "Biodiversity-rich regions lack data, finance and negotiating power", "Capacity finance; open baselines; local benefit-sharing; technical support"],
            ["10. No systematic evaluation of policy or project outcomes", "Evidence base is dominated by process and project documents", "Lessons are not learned; the same conflicts recur", "Post-decision evaluation; public outcome data; policy trials where feasible"],
        ],
        [38 * mm, 44 * mm, 44 * mm, 48 * mm],
        font=6.8,
    )

    s.append(H2("8.3 Which gaps matter most"))
    s.append(P(
        "If the question is where to act first, the evidence points to three. The first is plan-level "
        "cumulative assessment, because it addresses the failure mode that recurs across every case: "
        "the sum of projects is not the sum of assessments. The second is the design of acceleration "
        "rules, because they determine whether speed is paired with evidence or used to replace it. "
        "The third is the link between monitoring and operations, because it is the only mechanism that "
        "can correct a wrong prediction during the life of an asset. The other gaps are important but "
        "tend to follow from these three: better cumulative assessment improves designation, better "
        "acceleration design improves assurance, and adaptive conditions improve the return on monitoring."
    ))
    s.append(P(
        "Equity cuts across all three. A technically sound cumulative assessment that is only available "
        "to well-resourced parties will not resolve distributional conflict. The practical implication "
        "is to fund independent evidence for fishing communities and conservation bodies, and to make "
        "the data and the decision reasons public."
    ))
    s.append(PageBreak())
    return s


def section9_story():
    s = []
    s += H1("9", "Recommendations")

    s.append(H2("9.1 Ten recommendations"))
    s.append(P(
        "The recommendations are ordered by leverage, not by ease. The first four are structural and "
        "take longer; the rest can begin immediately. Each includes an actor, a timeframe and an indicator "
        "so that it can be evaluated rather than merely announced."
    ))
    s += TBL(
        "Table 13. Recommendation portfolio: action, actor, timeframe, indicator and priority.",
        ["#", "Recommendation", "Actor", "Timeframe", "Indicator", "Priority"],
        [
            ["R1", "Bind exclusion maps before leasing: designate no-go and low-sensitivity areas, and require them to be published and updated", "Legislatures, coastal managers, regional bodies", "1-3 years", "Share of sea area under binding exclusion before first lease; freshness of map", "Highest"],
            ["R2", "Require plan-level cumulative assessment for packages above a threshold, using a regional baseline and consistent metrics", "Regulators, ministries, developers", "2-4 years", "Share of packages with plan-level assessment; number of cumulative findings that change consent", "Highest"],
            ["R3", "Attach operating conditions to the lease: monitoring duties, triggers, a named decision-maker and a funded adaptation budget", "Regulators, lessees", "Immediate to 2 years", "Share of leases with enforceable operating conditions; response time to triggers", "Highest"],
            ["R4", "Reform acceleration rules: no exemption where the area is the only feasible option; independent review and published reasoning for any derogation", "Legislatures, regulators", "1-3 years", "Number of exemptions granted; share independently reviewed; litigation outcomes", "High"],
            ["R5", "Fund independent baselines and open data, including seasonal and deep-water coverage, with standardised metrics", "Governments, funders, regional bodies", "3-5 years", "Coverage of seasonal and deep-water baselines; share of data publicly available", "High"],
            ["R6", "Co-design with fishing communities and other users before siting; include benefit-sharing and standard compensation", "Developers, governments, fishing organisations", "Immediate", "Timing of engagement; share of projects with agreed benefit arrangements; compensation coverage", "High"],
            ["R7", "Require technology-specific assessment for floating and deep-water projects, including mooring, dynamic cables and installation", "Regulators, standards bodies", "1-3 years", "Share of floating consents with technology-specific assessment; monitoring coverage", "High"],
            ["R8", "Stage floating deployment: pilot or commercial-scale demonstration with pre-agreed monitoring before scale-up", "Developers, financiers, regulators", "3-5 years", "Number of staged projects with monitoring before expansion; scale-up decisions", "Medium-high"],
            ["R9", "Standardise mitigation and compensation: transparent calculation, timely payment, audit and equivalence tests", "Regulators, industry, funds", "1-2 years", "Timeliness and coverage of compensation; audit findings; equivalence assessments", "Medium"],
            ["R10", "Mandate post-decision evaluation and public outcome reporting, so that policy and design learn", "All public authorities, regulators", "Ongoing", "Number of evaluations published; use of findings in later decisions", "Medium"],
        ],
        [10 * mm, 62 * mm, 34 * mm, 24 * mm, 44 * mm, 22 * mm],
        font=6.9,
    )

    s.append(H2("9.2 What to do first"))
    s.append(P(
        "<b>In the first 12 months.</b> Publish or refresh the exclusion map for the leasing area; add a "
        "cumulative assessment requirement to the next auction round; attach monitoring and trigger "
        "conditions to new leases; and establish a standing forum with fishing communities and conservation "
        "bodies to set the assessment questions. These are administrative and procedural moves that do "
        "not require waiting for a new statute."
    ))
    s.append(P(
        "<b>In the first three years.</b> Reform acceleration rules so that exemptions are exceptional and "
        "independently reviewed; fund open baselines; issue technology-specific guidance for floating; "
        "and standardise compensation. These changes change the default rather than the exception."
    ))
    s.append(P(
        "<b>In the first decade.</b> Build the regional monitoring and evaluation system, test staged "
        "deployment at scale, and integrate decommissioning and circularity into lease and consenting. "
        "The goal is not a perfect plan but a learning system that can correct course before a mistake "
        "is locked into a 30-year asset."
    ))

    s.append(H2("9.3 What not to do"))
    s.append(B(
        "<b>Do not screen and then refuse.</b> A refusal after leasing creates compensation, litigation "
        "and political cost. Exclusions should be decided before the application."
    ))
    s.append(B(
        "<b>Do not use compensation as the primary mitigation.</b> It is appropriate for residual, "
        "unavoidable effects; it is a poor substitute for avoiding them."
    ))
    s.append(B(
        "<b>Do not apply fixed-bottom mitigation to floating projects by analogy.</b> The impact "
        "pathways are different and the evidence base is thinner."
    ))
    s.append(B(
        "<b>Do not treat a designation as management.</b> A boundary without a plan, monitor and "
        "enforcement is not equivalent to a functioning protected area."
    ))
    s.append(B(
        "<b>Do not use a speed rule to replace a spatial plan.</b> Acceleration works when the area has "
        "already been chosen for low sensitivity, not when the exemption is used to avoid testing it."
    ))
    s.append(PageBreak())
    return s


def section10_story():
    s = []
    s += H1("10", "Limitations and research agenda")

    s.append(H2("10.1 What this report cannot settle"))
    s.append(P(
        "The report is a policy analysis, not a site assessment or a cost-benefit study. It does not "
        "quantify the trade-off between energy output and biodiversity loss, because that would require "
        "site-specific data, agreed valuation methods and a welfare judgement that the evidence does not "
        "supply. It does not resolve legal questions about derogations, offsets or the scope of "
        "international obligations. Country descriptions simplify federal, devolved and regional systems, "
        "and the case selection is illustrative rather than representative. The evidence base is also "
        "biased toward English-language and published material; informal agreements, unpublished "
        "monitoring and local knowledge are likely to change the picture in specific places."
    ))
    s.append(P(
        "The most important uncertainty is outcome data. We know a good deal about what projects are "
        "built, what is assessed and what is permitted. We know much less about what happens to "
        "populations, habitats and fishing communities over 25-30 years, and about whether mitigation "
        "and compensation work in practice. Any conclusion that mitigation is sufficient should be "
        "treated as provisional until those outcomes are measured."
    ))

    s.append(H2("10.2 Research agenda"))
    s.append(N(1, "<b>Population-level effects.</b> Move from collision and disturbance counts to expected "
                "population consequences, with explicit demography and uncertainty."))
    s.append(N(2, "<b>Cumulative accounting.</b> Develop methods that combine projects, users and time "
                "into comparable metrics, and test them against observed outcomes."))
    s.append(N(3, "<b>Monitoring-to-management.</b> Evaluate whether adaptive conditions change "
                "operations and outcomes, and under what institutional conditions they work."))
    s.append(N(4, "<b>Floating and deep water.</b> Establish baselines for moorings, dynamic cables and "
                "installation; monitor staged deployments; and compare environmental performance across "
                "designs."))
    s.append(N(5, "<b>Benefit-sharing and fisheries.</b> Test whether benefit-sharing changes participation, "
                "investment and compliance, and how compensation should be calculated when multiple "
                "users are affected."))
    s.append(N(6, "<b>Equity and capacity.</b> Measure who bears the costs of conservation and energy "
                "development, and what finance and capacity allow biodiversity-rich regions to participate "
                "in leasing markets."))

    s.append(H2("10.3 Conclusion"))
    s.append(P(
        "Offshore wind and marine conservation are not inevitable adversaries. The evidence shows that "
        "conflicts are concentrated in specific mechanisms: hard exclusion, adjacency and in-combination "
        "effects, species-specific disturbance, fisheries displacement, cumulative change, legal "
        "procedural conflict and floating-specific impacts. Each mechanism has a different planning "
        "lever, and the most effective levers are the ones applied before a project is designed: where "
        "the sea is allocated, what cumulative test applies, and what conditions travel with the lease."
    ))
    s.append(P(
        "The policy trajectory is moving toward acceleration, and that is not inherently wrong. Faster "
        "deployment is necessary for decarbonisation and energy security. But acceleration is safest "
        "when it is spatially anchored: the areas that are fast-tracked should be the ones that were "
        "already shown to be low-sensitivity, with an independent cumulative assessment and enforceable "
        "operating conditions attached. Speed that bypasses evidence does not reduce conflict; it "
        "defers it, usually to the moment when a designation, a court or a cumulative-effects study "
        "can stop the project."
    ))
    s.append(P(
        "The practical task for policymakers and developers is therefore a sequencing discipline: "
        "exclude first, assess the plan, design the project, condition the lease and adapt the operation. "
        "That sequence protects both the energy transition and the ecosystems that make it legitimate. "
        "It also protects the public investment, because a lease that survives scrutiny is cheaper than "
        "a project that is overturned after construction."
    ))
    s.append(PageBreak())
    return s


def annex_a_story():
    s = []
    s += H1("Annex A", "Supplementary dataset: legislative instruments and biodiversity threshold coverage")
    s.append(P(
        "The brief asks for a supplementary dataset mapping key legislative instruments and their "
        "coverage of biodiversity thresholds. Annex A provides that dataset in tabular form. It covers "
        "universal, regional, EU, national and bilateral-relevant instruments that are likely to appear "
        "in lease decision-making. The coverage column describes the threshold or test that the "
        "instrument applies, not the strength of enforcement; enforcement is addressed in the gap column. "
        "The dataset is a planning aid and is not legal advice."
    ))
    s += TBL(
        "Table A1. Legislative instrument coverage dataset (22 instruments).",
        ["ID", "Instrument", "Jurisdiction / scope", "Biodiversity threshold or test", "Spatial instrument", "Coverage gap / note"],
        [
            ["A1", "UNCLOS Part XII", "Universal", "General duty to protect and preserve the marine environment; EIA and due regard", "Regional and national frameworks", "No single numeric threshold; enforcement depends on states"],
            ["A2", "BBNJ Agreement (in force 17 January 2026)", "High seas / areas beyond national jurisdiction", "Precautionary approach; EIA for planned activities; MPA decision processes", "High-seas MPAs and area-based management", "New; institutions and procedures developing"],
            ["A3", "CBD Global Biodiversity Framework, Target 3", "196 parties; national", "At least 30% of land and inland waters and marine and coastal areas by 2030; effectively and equitably managed", "National spatial planning; protected and conserved areas", "Coverage and implementation targets; limited compliance teeth"],
            ["A4", "CBD Global Biodiversity Framework, Target 2", "196 parties; national", "Restore at least 30% of degraded terrestrial, inland water, coastal and marine ecosystems", "Restoration planning and spatial priorities", "Restoration baselines and finance gaps"],
            ["A5", "Habitats Directive 92/43/EEC and Birds Directive 2009/147/EC", "EU", "No adverse effect on site integrity; preserve populations and habitats; appropriate assessment", "Natura 2000 network; SPAs and SACs", "Derogations and exemptions; cumulative assessment varies"],
            ["A6", "EIA Directive 2011/92/EU", "EU and many national systems", "Significant effect on the environment; screening and scoping", "Project-level assessment; sometimes plan or programme", "Project scale; cumulative and operational gaps"],
            ["A7", "Marine Strategy Framework Directive 2008/56/EC", "EU", "Good environmental status, described through qualitative indicators", "Marine plans and monitoring programmes", "Status-based and slow to reflect new stressors"],
            ["A8", "Nature Restoration Law (EU) 2024/1991", "EU", "Restoration targets and commitments for degraded ecosystems", "Restoration and spatial planning", "Implementation capacity; interaction with energy siting"],
            ["A9", "Maritime Spatial Planning Directive 2014/89/EU", "EU", "Consistency with other policies; environmental considerations", "Maritime spatial plans", "Enforceability and data capacity vary"],
            ["A10", "Renewable Energy Directive III (EU) 2023/2413", "EU", "Acceleration area exclusions; overriding public interest; 12-month permit target", "Renewable acceleration areas", "Exemption and presumption risk; implementation varies"],
            ["A11", "UK Marine and Coastal Access Act 2009", "UK", "Adverse effect on conservation objectives; marine licensing; MCZs", "Marine plans; MCZ network", "Cumulative assessment limited; devolution complexity"],
            ["A12", "UK Offshore Renewable Energy Act 2015", "UK", "Designated marine areas; consenting conditions", "Area leasing and designated marine areas", "Environmental conditions sit outside the lease instrument"],
            ["A13", "Conservation of Habitats and Species Regulations 2017 (UK)", "UK", "Appropriate assessment; compensatory mitigation for designated sites", "Site and plan assessment", "Compensation and cumulative assessment"],
            ["A14", "US Outer Continental Shelf Lands Act and 30 CFR Part 585", "US federal, OCS", "Unreasonable interference with other uses; undue harm; plan approval", "Leases and construction/operating plans", "Floating foundations outside fisheries guidance"],
            ["A15", "US National Environmental Policy Act", "US federal", "Significant effect; cumulative impacts", "Project and major federal action review", "Project scale; agency and judicial discretion"],
            ["A16", "US Endangered Species Act", "US federal", "Jeopardy to species; adverse modification of critical habitat; consultation", "Species and habitat constraints", "Listing and critical habitat delays"],
            ["A17", "US Magnuson-Stevens Act / essential fish habitat", "US federal", "Conservation and management; EFH assessment", "Fisheries management and EFH consultation", "Cumulative and regional effects"],
            ["A18", "Germany WindSeeG and proposed amendments", "Germany", "Overriding public interest; sea-area designation", "Sea areas and site development", "Draft rules would remove EIA and species screening in some areas"],
            ["A19", "Taiwan Offshore Wind Development and Ocean Use Act", "Taiwan", "Zoning, environmental review, community involvement", "Demonstration and commercial zones", "Data and monitoring transparency"],
            ["A20", "Australia Environment Protection and Biodiversity Conservation Act 1999", "Australia", "Significant impact on protected matters; offsets", "National environmental advice and offset policy", "Offset quality and cumulative limits"],
            ["A21", "OSPAR Convention and regional sea conventions", "North-East Atlantic and regional", "Environmental protection; EIA guidance; regional cooperation", "Regional marine plans and assessments", "Coordination and enforcement vary"],
            ["A22", "National maritime spatial planning laws (illustrative: Netherlands, Denmark, Japan, Korea)", "National", "Integration of energy, conservation and other uses", "Binding or non-binding sea plans", "Enforceability, data and capacity"],
        ],
        [12 * mm, 42 * mm, 34 * mm, 48 * mm, 38 * mm, 44 * mm],
        font=6.3,
    )
    s.append(P(
        "How to use the dataset: treat the threshold column as the legal test that applies, the spatial "
        "column as the unit at which the test is applied, and the coverage column as the planning risk. "
        "Where an instrument sets a coverage target (A3, A4) but the spatial instrument is weak, the "
        "target is unlikely to be delivered. Where an instrument sets a project-level test (A6, A15, A16) "
        "but the decision is package-level, the gap is cumulative assessment. Where a spatial instrument "
        "exists but has no enforcement (A9, A22), the plan is advisory.",
        small,
    ))
    s.append(PageBreak())
    return s


def annex_b_story():
    s = []
    s += H1("Annex B", "Source list")
    s.append(P(
        "All sources were accessed on 5 December 2026. URLs are given for public documents; legal "
        "instruments are cited by title and number. The list is ordered by the citation number used in "
        "the text and tables."
    ))
    refs = [
        "Global Wind Energy Council (2025) <i>Global Offshore Wind Report 2025: Delivering the Next Wave of Growth for Offshore Wind</i>. GWEC, Lisbon. https://www.gwec.net/reports/globaloffshorewindreport/2025",
        "Global Wind Energy Council (2025) 'Offshore wind installed capacity reaches 83 GW as new report finds 2024 a record year for construction and auctions', 25 April 2025. https://www.gwec.net/news/offshore-wind-installed-capacity-reaches-83-gw-as-new-report-finds-2024-a-record-year-for-construction-and-auctions",
        "Global Wind Energy Council (2025/2026) <i>Global Offshore Wind Report 2026</i>, and GWEC news summary 'GWEC Report: Fast-Track Offshore Wind To Help Prevent Future Energy Crises' (9.3 GW installed in 2025; 92.5 GW cumulative; 11.4 GW auctioned). https://www.gwec.net/news/gwec-report-fast-track-offshore-wind-to-help-prevent-future-energy-crises",
        "International Renewable Energy Agency (2026) <i>Renewable energy statistics 2026</i>. IRENA, Abu Dhabi. https://www.irena.org/Publications/2026/Jul/Renewable-energy-statistics-2026",
        "International Renewable Energy Agency (2026) <i>Renewable capacity statistics 2026: highlights</i>. IRENA, Abu Dhabi. https://www.irena.org/Publications/2026/Mar/Renewable-capacity-statistics-2026",
        "US Bureau of Ocean Energy Management (2025) <i>Guidelines for Providing Information for Mitigating Impacts to Commercial and For-Hire Recreational Fisheries on the Outer Continental Shelf Pursuant to 30 CFR Part 585</i>, January 2025. https://www.boem.gov/sites/default/files/documents/renewable-energy/Fisheries-Mitigation-Guidance_0.pdf",
        "US Bureau of Ocean Energy Management (2025) 'BOEM Finalizes Fisheries Mitigation Guidance', 16 January 2025. https://www.boem.gov/newsroom/notes-stakeholders/boem-finalizes-fisheries-mitigation-guidance",
        "UN Treaty Collection (2026) <i>Agreement under the United Nations Convention on the Law of the Sea on the Conservation and Sustainable Use of Marine Biological Diversity of Areas beyond National Jurisdiction</i>, status as at 30 March 2026. https://treaties.un.org/Pages/ViewDetails.aspx?chapter=21&amp;clang=_en&amp;mtdsg_no=XXI-10&amp;src=TREATY",
        "Congressional Research Service (2025) <i>The Biodiversity Beyond National Jurisdiction (BBNJ) Agreement (High Seas Treaty)</i>, In Focus IF12283. https://www.congress.gov/crs_external_products/IF/HTML/IF12283.html",
        "Convention on Biological Diversity (2022) <i>Kunming-Montreal Global Biodiversity Framework</i>, Decision 15/4. Montreal.",
        "UNEP-WCMC and IUCN (2024) <i>Protected Planet Report 2024</i>. UNEP-WCMC, Cambridge.",
        "UNEP-WCMC and IUCN (2025) <i>Protected Planet: The World Database on Protected Areas</i> (marine and coastal coverage, 2025). Cambridge. https://www.protectedplanet.net",
        "Directive (EU) 2023/2413 of the European Parliament and of the Council of 18 October 2023 amending Directive (2018/2001) as regards the promotion of renewable energy use.",
        "Directive (EU) 2018/2001 of the European Parliament and of the Council of 11 December 2018 on the promotion of the use of energy from renewable sources.",
        "Directive 2011/92/EU of the European Parliament and of the Council of 13 December 2011 on the assessment of the effects of certain public and private projects on the environment.",
        "Council Directive 92/43/EEC of 21 May 1992 on the conservation of natural habitats and of wild flora and fauna; Directive 2009/147/EC of 30 November 2009 on the conservation of wild birds.",
        "Directive 2008/56/EC of the European Parliament and of the Council of 19 June 2008 establishing a framework for community action in the field of marine environmental policy.",
        "Directive (EU) 2024/1991 of the European Parliament and of the Council of 27 June 2024 on the restoration of Europe's biodiversity.",
        "Council Regulation (EU) 2022/2577 of 14 December 2022 on a Union framework to facilitate the acceleration of renewable energy deployment.",
        "Krabbe, S. and Arguello, D. (2025) 'Reconciling Marine Conservation with Offshore Wind Parks'. Tethys / PNNL publication. https://tethys.pnnl.gov/sites/default/files/publications/Krabbe_Arguello_2025.pdf",
        "BirdLife International (2025) <i>Green Power: renewable energy and biodiversity</i>. BirdLife International, Cambridge. https://www.birdlife.org/wp-content/uploads/2025/10/paper-2energy-report_online_Smallest.pdf",
        "Institute of Applied Ecology (2025) <i>Overview of Renewable Energy Spatial Planning and Offshore Wind Acceleration in Germany</i>. Follow-up consultation document. https://tethys.pnnl.gov/sites/default/files/publications/Institute_of_Applied_Ecology_2025.pdf",
        "Marine and Coastal Access Act 2009 (UK).",
        "Offshore Renewable Energy Act 2015 (UK).",
        "The Conservation of Habitats and Species (Offshore Wind) (Amendment etc.) Regulations 2026 (UK SI 2026/82), citing the Clean Power Action Plan range of 43-50 GW of offshore wind by 2030. https://www.legislation.gov.uk/ukia/2026/82/pdfs/ukia_20260082_en.pdf",
        "UK Government (2023) <i>Seizing our opportunities: independent report of the Offshore Wind Champion</i>. London. https://assets.publishing.service.gov.uk/media/65a662c1867cd800135ae90b/offshore-wind-champion-independent-report.pdf",
        "Scottish Government (2024) <i>Fisheries Management Measures in Offshore Marine Protected Areas within Scottish Waters: Sustainability Appraisal</i>. Edinburgh. https://gov.scot/binaries/content/documents/govscot/publications/impact-assessment/2024/08/fisheries-management-measures-within-scottish-offshore-marine-protected-areas-mpas-sustainability-appraisal/documents/fisheries-management-measures-offshore-marine-protected-areas-within-scottish-waters-sustainability-appraisal/fisheries-management-measures-offshore-marine-protected-areas-within-scottish-waters-sustainability-appraisal/govscot:document/fisheries-management-measures-offshore-marine-protected-areas-within-scottish-waters-sustainability-appraisal.pdf",
        "30 CFR Part 585, Renewable Energy and Alternate Uses of Existing Facilities on the Outer Continental Shelf.",
        "National Environmental Policy Act, 42 U.S.C. 4321 et seq.; Endangered Species Act, 16 U.S.C. 1531 et seq.; Outer Continental Shelf Lands Act, 43 U.S.C. 1331 et seq.; Magnuson-Stevens Fishery Conservation and Management Act, 16 U.S.C. 1801 et seq.",
        "Kuempel, C.D., et al. (2024) 'Frameworks and best practices for cumulative impact accounting in offshore energy development'. <i>Marine Policy</i>, 163, 106129. https://tethys.pnnl.gov/sites/default/files/publications/Kuempel-et-al-2024.pdf",
        "International Energy Agency (2019) <i>Offshore Wind Outlook 2019</i>. OECD/IEA, Paris.",
        "Halpern, B.S., et al. (2008) 'A global map of human impact on marine ecosystems'. <i>Science</i>, 319, 948-952.",
        "'Addressing offshore wind farms compatibilities and conflicts with marine conservation through the application of modelled benchmarking scenarios' (2024). <i>Renewable Energy</i>. https://www.sciencedirect.com/science/article/pii/S1364032124006208",
        "Rezaei, P., Contestabile, D., Vicinanza, A. and Azzellino, A. (2023) 'Towards understanding environmental and cumulative impacts of floating wind farms: lessons learned from the fixed-bottom offshore wind farms'. <i>Ocean &amp; Coastal Management</i>, 243, 106772.",
        "'Making eco-sustainable floating offshore wind farms: Siting, mitigations, and compensations' (2024). <i>Renewable Energy</i>. https://www.sciencedirect.com/science/article/pii/S1364032124001096",
        "IPCC (2022) <i>Climate Change 2022: Mitigation of Climate Change</i>. Contribution of Working Group III to the Sixth Assessment Report. Cambridge University Press.",
        "IPCC (2019) <i>IPCC Special Report on the Ocean and Cryosphere in a Changing Climate</i>. Cambridge University Press.",
        "O'Leary, J., et al. (2016) 'Effective conservation of the high seas depends on coherently managed transnational marine protected areas'. <i>Nature Ecology &amp; Evolution</i>.",
        "Belgian Institute for Natural Sciences (2024) '15 years of monitoring the ecological effects of Belgian offshore wind farms still yields new insights', and EDEN2000 project outputs (2019-2023). https://www.naturalsciences.be",
        "ACCOAMS (2015) <i>Regional guidelines to optimise the use of the marine space for offshore renewable energy development in the North Sea</i>. Afton-Olsen Associates for the ACCOAMS project.",
        "Offshore Wind Development and Ocean Use Act (Taiwan, 2018).",
        "Environment Protection and Biodiversity Conservation Act 1999 (Australia).",
        "German WindSeeG (WindSeeG, 2017) and proposed offshore wind acceleration amendments discussed in Institute of Applied Ecology (2025).",
        "Marine Strategy Framework Directive and maritime spatial planning instruments are cited in the text; the full EU acquis is available via EUR-Lex. https://eur-lex.europa.eu",
    ]
    for i, r in enumerate(refs, 1):
        s.append(Paragraph(f"[{i}]&nbsp;&nbsp;{r}", ref))
    s.append(PageBreak())
    return s


def annex_c_story():
    s = []
    s += H1("Annex C", "Glossary")
    terms = [
        ["Acceleration area", "An area designated under EU law for faster permitting of renewable energy projects, subject to exclusion of Natura 2000 and other sensitive areas."],
        ["Adaptive management", "A cycle of monitoring, comparison with expectations and a decision to change operations, requiring authority, funding and data."],
        ["Appropriate assessment", "The EU assessment required for plans or projects likely to affect a Natura 2000 site, to determine whether adverse effects on site integrity are likely."],
        ["Compensation", "Payment or restoration provided for residual effects that cannot be avoided or minimised; distinct from mitigation that reduces the effect at source."],
        ["Cumulative impact", "The combined effects of an action and other past, present or reasonably foreseeable actions, assessed together."],
        ["Designated area", "An area bounded by a legal conservation or environmental designation, such as a Natura 2000 site, marine protected area or marine conservation zone."],
        ["EIA", "Environmental impact assessment: a process of predicting and mitigating significant environmental effects of a project or plan."],
        ["Floating foundation", "A foundation that floats and is held in place by mooring systems or dynamic positioning, used in deeper water."],
        ["Good environmental status", "The MSFD descriptor of the healthy, clean and productive marine environment that EU member states are required to achieve."],
        ["In-combination effect", "The interaction between the effects of several developments, which may be additive, synergistic or offset by other changes."],
        ["Lease", "A grant of ocean space for energy generation, with conditions attached; distinct from project consent."],
        ["Mitigation hierarchy", "The preferred order: avoid, minimise, restore, and only then offset."],
        ["MPA", "Marine protected area: an area protected by legal or other effective means for conservation."],
        ["Natura 2000", "The EU network of protected areas designated under the habitats and birds directives."],
        ["OECM", "Other effective area-based conservation measure: an area that is not a protected area but delivers in-situ conservation outcomes."],
        ["Overriding public interest", "A legal test that can justify derogations from environmental duties; in EU law it is the hook for acceleration and exemption."],
        ["RAA", "Renewable acceleration area under the revised Renewable Energy Directive."],
        ["Spatial planning", "The process of allocating uses of sea space, often through maritime spatial plans, to reduce conflict and improve outcomes."],
        ["Threshold", "The legal or policy test that must be met, such as no significant effect, no adverse effect on integrity, or good environmental status."],
    ]
    s += TBL("Table C1. Glossary of terms used in this report.",
             ["Term", "Definition"], terms, [45 * mm, 125 * mm], font=7.6, zebra=True)
    s.append(Spacer(1, 8))
    s.append(C(
        "Document control",
        "Title: Offshore wind leases and marine conservation zones: policy trade-offs and spatial planning solutions globally. "
        "Bounty: cmxafqh4e00bqo30xrpfjuviy. Date: 5 December 2026. Evidence accessed: 5 December 2026. "
        "Prepared for: Bountix research report. This document is self-contained; all figures and tables are included. "
        "It is a research report, not legal advice, and should be read with the primary sources in Annex B.",
        width=CONTENT_W,
    ))
    return s