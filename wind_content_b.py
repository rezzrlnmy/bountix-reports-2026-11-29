# -*- coding: utf-8 -*-
"""Sections 3-6: policy architecture, assessment, cases, shallow vs deep."""

from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, PageBreak

from wind_kit import P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, small


def section3_story():
    s = []
    s += H1("3", "The policy architecture")

    s.append(H2("3.1 Four layers, one decision"))
    s.append(P(
        "Offshore wind conflicts are usually described as a dispute between energy and nature. The "
        "legal reality is more layered. At the top sit universal obligations: the UN Convention on the "
        "Law of the Sea requires states to protect and preserve the marine environment, to assess the "
        "potential impacts of activities that may cause pollution or significant changes, and to give "
        "due regard to the interests of other states. The BBNJ Agreement, in force since 17 January 2026, "
        "adds high-seas marine protected areas and environmental impact assessment beyond national "
        "jurisdiction. The Convention on Biological Diversity and its Global Biodiversity Framework set "
        "the 30-by-30 and restoration agenda and encourage spatial planning that integrates conservation "
        "with other uses [8][9][10]."
    ))
    s.append(P(
        "Below that sit regional regimes: the Marine Strategy Framework Directive, the maritime spatial "
        "planning directive, the habitats and birds directives and their Natura 2000 network, and the "
        "regional sea conventions that coordinate assessment and monitoring across borders. Below those "
        "sit the lease regime: the statute that grants sea space, the regulator that grants or conditions "
        "it, and the consents and permits that attach to construction and operation. At the bottom sits "
        "the project: environmental impact assessment, permitting, monitoring and compensation."
    ))
    s.append(P(
        "The conflict is most often generated at the interface between the lease layer and the "
        "conservation layer. The lease layer optimises for schedule, cost and a single project. The "
        "conservation layer optimises for a legal designation and its integrity. The project layer is "
        "asked to reconcile the two through assessment, but it usually lacks the mandate and the data "
        "to manage the basin. Good policy therefore has to decide, before leasing, which areas are out "
        "of bounds and what cumulative test applies to the remainder."
    ))

    s.append(H2("3.2 The acceleration paradigm and its limits"))
    s.append(P(
        "The European Union's revised Renewable Energy Directive (III) is the most explicit recent attempt "
        "to separate good areas from bad areas before project appraisal. Member states must map renewable "
        "acceleration areas by 21 February 2026, giving priority to already-developed or artificial "
        "land and sea, and must exclude Natura 2000 sites, national nature-protection areas, major bird "
        "and marine mammal migratory routes and areas identified by sensitivity maps [13][20]. In "
        "acceleration areas, permitting must generally be completed within 12 months, with a 24-month "
        "extension in defined circumstances, and the directive presumes that renewable projects serve "
        "the overriding public interest until climate neutrality is achieved [13]."
    ))
    s.append(P(
        "That presumption is the central policy tension. In the EU's environmental legislation, "
        "overriding public interest is the hook that can justify derogations from biodiversity and "
        "habitat duties. A presumption that applies to most renewable projects, for a period that runs "
        "until 2050, converts a case-by-case test into a baseline assumption. The 2022 emergency "
        "regulation had already introduced a rebuttable presumption of overriding public interest for "
        "renewables and grid infrastructure; it expired in June 2025, leaving member states to rely on "
        "the directive's own provisions and on national law [19][21]."
    ))
    s.append(P(
        "The acceleration rules also reach assessment. Projects in acceleration areas can be exempt from "
        "environmental impact assessment, and Article 16f's presumption can interact with the habitats "
        "directive's appropriate assessment. The Commission's guidance and the national implementations "
        "are still settling, and the legal risk is asymmetric: a project that is later found to have "
        "required assessment may face annulment, delay and redesign, while the cost of assessment in "
        "advance is paid only in time. That asymmetry explains why regulators and NGOs read the same "
        "text differently [20][21][22]."
    ))
    s.append(C(
        "What a defensible acceleration rule looks like",
        "Designate by exclusion first: no acceleration area that overlaps a protected site without an "
        "independent, published cumulative assessment; no exemption where the area is the only feasible "
        "option for the project, because then speed is being used to avoid the test that matters. Attach "
        "operating conditions to the lease, not only to the construction consent. Require monitoring "
        "funded by the developer and usable by the regulator. Publish the screening decisions so that "
        "the exclusions can be challenged. Speed is worth having, but only when the area was chosen "
        "partly because it is unlikely to cause the harm that the exemption would hide.",
        width=None,
    ))

    s.append(H2("3.3 Territorial regimes in practice"))
    s.append(P(
        "<b>United Kingdom.</b> The Marine and Coastal Access Act 2009 established marine licensing, "
        "marine conservation zones and a duty to contribute to a coherent network of marine sites; the "
        "Offshore Renewable Energy Act 2015 created area leasing and designated marine areas for offshore "
        "renewables. Development proceeds through a Development Consent Order or marine licence, with "
        "habitat regulations and the Habitats Regulations governing appropriate assessment and compensatory "
        "mitigation for designated sites. The UK's strategy is up to 50 GW by 2030, including 5 GW of "
        "floating wind, and a clean power plan range of 43-50 GW [23][24][25][26]. Highly protected "
        "marine areas are treated as areas where development is not expected to be permitted, which "
        "makes them an effective exclusion layer, but only where the designation is legally robust."
    ))
    s.append(P(
        "<b>United States.</b> The Outer Continental Shelf Lands Act gives the Bureau of Ocean Energy "
        "Management authority to grant renewable energy leases; lessees submit construction and operating "
        "plans, and the agency conducts environmental review under the National Environmental Policy Act "
        "and the Endangered Species Act, with consultation on essential fish habitat under the Magnuson-"
        "Stevens Act. In January 2025 BOEM finalised guidance on mitigating impacts to commercial and "
        "for-hire recreational fisheries: it requires early engagement, siting and design considerations, "
        "safety measures, and compensation for lost income, with a tiered structure of 100% of revenue "
        "exposure in the first year after construction and declining to 50% by the fifth [6][7][28]. "
        "The guidance is a real advance in social impact management. It explicitly does not cover "
        "floating foundations, because the impact analysis was insufficient at the time of writing."
    ))
    s.append(P(
        "<b>Netherlands and Germany.</b> The Netherlands integrates wind planning into sea-area spatial "
        "planning and uses overriding public interest only where alternatives are exhausted; Natura 2000 "
        "derogations are embedded in the process. Germany's offshore wind regime relies on sea-area "
        "designation and a statutory presumption of overriding public interest; proposed amendments "
        "would remove environmental impact assessment and species-protection screening from designated "
        "areas and drop ecological sensitivity from exclusion criteria, drawing criticism from "
        "conservation and technical bodies [21][22]. These cases show the same design choice in different "
        "institutional settings: whether acceleration is a spatial plan that substitutes for assessment, "
        "or a procedural shortcut that replaces it."
    ))
    s.append(P(
        "<b>Taiwan and other fast-growing markets.</b> Taiwan's Offshore Wind Development and Ocean Use "
        "Act created zone-based development and mechanisms to involve fishing communities and local "
        "beneficiaries. The model is relevant where lease conflicts are less about a single protected "
        "area than about displacement, livelihood and consent. The transferable lesson is that benefit "
        "structures and spatial zones can reduce opposition before it becomes legal conflict [34]."
    ))

    s.append(H2("3.4 The instrument map"))
    s.append(P(
        "Table 6 maps the instruments that matter for lease conflicts. The right-hand columns are the "
        "point of the table: different instruments set different thresholds and operate at different "
        "spatial units, and the gaps between them are where conflicts are lost."
    ))
    s += TBL(
        "Table 6. Instrument map: what each instrument protects, the threshold it applies, and its spatial use.",
        ["Instrument", "Jurisdiction / scope", "Conservation function", "Threshold or test", "Spatial planning use", "Coverage gap"],
        [
            ["UNCLOS Part XII", "Universal", "Duty to protect and preserve the marine environment; EIA and due regard", "General obligation; no single numeric threshold", "Frameworks for EIA and regional cooperation", "Weak enforcement; depends on national implementation"],
            ["BBNJ Agreement", "High seas / areas beyond national jurisdiction; in force 17 Jan 2026", "High-seas MPAs, EIA, marine genetic resources", "Precautionary; EIA for planned activities; MPA decision processes", "High-seas protection and assessment", "New; institutions and procedures still developing"],
            ["CBD Global Biodiversity Framework", "196 parties; national", "30% protection and conservation by 2030; restoration; sustainable use", "Coverage, representativeness, connectivity, effective management", "National spatial planning and target-setting", "Mostly voluntary at national level; weak compliance teeth"],
            ["Habitats and Birds Directives / Natura 2000", "EU", "Site integrity, species and habitat protection", "No adverse effect on integrity; appropriate assessment; compensation", "Natura 2000 network and site management", "Exemption and derogation routes; cumulative assessment varies"],
            ["EIA Directive", "EU and many national systems", "Predict and mitigate significant environmental effects", "Significant effect; screening and scoping", "Project-level; sometimes plan or programme", "Project scale; weak cumulative and operational coverage"],
            ["Marine Strategy Framework Directive", "EU", "Good environmental status in marine waters", "Descriptive and qualitative status indicators", "Marine plans and monitoring programmes", "Status-based; slow to reflect new stressors"],
            ["Nature Restoration Law", "EU", "Restore degraded ecosystems, including marine", "Restoration targets and commitments", "Restoration and spatial planning", "Implementation capacity; interactions with energy siting"],
            ["Maritime Spatial Planning Directive", "EU", "Coherent use of sea space", "Consistency with other policies; environmental considerations", "Binding or non-binding maritime plans", "Plans often not enforceable; data and capacity uneven"],
            ["Renewable Energy Directive III", "EU", "Accelerates renewables while protecting environment", "Acceleration area exclusions; overriding public interest; 12-month target", "Renewable acceleration areas", "Exemption and presumption risk; implementation varies"],
            ["UK Marine and Coastal Access Act 2009", "UK", "Marine licensing, MCZs, coherent network", "Adverse effect on conservation objectives", "Marine plans and MCZ designation", "Cumulative assessment limited; devolution complexity"],
            ["UK Offshore Renewable Energy Act 2015", "UK", "Area leasing for offshore renewables", "Designated marine areas; consenting conditions", "Area leasing and designated marine areas", "Environmental conditions sit outside the lease instrument"],
            ["US OCSLA and 30 CFR Part 585", "US federal, outer continental shelf", "Leases, plans and conditions for renewable energy", "Unreasonable interference; undue harm; plan approval", "Competitive or noncompetitive leasing", "Floating foundations not covered by fisheries guidance"],
            ["US NEPA", "US federal", "Environmental impact statement or assessment", "Significant effect; cumulative impacts", "Project and major federal action", "Project scale; agency and judicial discretion"],
            ["US Endangered Species Act", "US federal", "Species and critical habitat", "Jeopardy; adverse modification; consultation", "Species and habitat constraints", "Critical habitat boundaries and listing delays"],
            ["Germany WindSeeG and proposed amendments", "Germany", "Sea-area designation and offshore wind", "Overriding public interest; exclusions", "Sea areas and site development", "Draft rules would remove EIA and species screening in some areas"],
            ["Taiwan Offshore Wind Development and Ocean Use Act", "Taiwan", "Zone-based offshore wind development", "Zoning, environmental review, community involvement", "Demonstration and commercial zones", "Data and monitoring transparency"],
            ["Australia EPBC Act", "Australia", "Significant impact on protected matters", "Significant impact; offsets", "National environmental advice and offsets", "Offset quality and cumulative limits"],
        ],
        [31 * mm, 28 * mm, 33 * mm, 34 * mm, 34 * mm, 40 * mm],
        font=6.5,
    )

    s.append(H2("3.5 Why the architecture produces conflict"))
    s.append(B(
        "<b>Different thresholds.</b> A 30% target is a coverage goal; good environmental status is a "
        "status test; no significant effect is an activity test; jeopardy is a species test. A project "
        "can pass one and fail another without any single rule being broken."
    ))
    s.append(B(
        "<b>Different spatial units.</b> A lease, a site, a basin, a population and a national target are "
        "not the same size. Assessment usually operates at the smallest unit, which is where the "
        "political and commercial advantage lies."
    ))
    s.append(B(
        "<b>Different time horizons.</b> A construction consent is designed for a few years. An asset "
        "lasts 25-30 years. Operational conditions, decommissioning and cumulative change are usually "
        "outside the original decision."
    ))
    s.append(B(
        "<b>Different procedural voices.</b> Developers have resources and deadlines. Conservation "
        "bodies and fishing communities have standing in some forums and not others. The result is a "
        "process that rewards capacity to litigate or delay, not capacity to design well."
    ))
    s.append(PageBreak())
    return s


def section4_story():
    s = []
    s += H1("4", "Assessment protocols and cumulative effects")

    s.append(H2("4.1 What the assessment chain does"))
    s.append(P(
        "Environmental impact assessment is a decision-support process, not a permitting stamp. It "
        "typically moves through screening and scoping, baseline surveys, impact prediction, mitigation "
        "design, alternatives analysis, a decision, and monitoring. In the EU, the EIA Directive governs "
        "which projects require assessment and what the environmental report must contain; the habitats "
        "directive adds appropriate assessment for Natura 2000 sites, including a check that a plan or "
        "project will not adversely affect site integrity, and a preference for compensatory measures "
        "where adverse effects are unavoidable [15][16]. In the US, NEPA requires detailed analysis "
        "for major federal actions with significant effects, and the Endangered Species Act requires "
        "consultation where listed species or critical habitat may be affected [29]."
    ))
    s.append(P(
        "The mitigation hierarchy is the normative core: avoid, minimise, restore, and only then offset. "
        "It is also where practice most often drifts. Avoidance is a siting choice, and siting is often "
        "made before the assessment begins, because the lease has already been granted. Minimisation is "
        "then designed around a preferred layout. Restoration and offsetting are treated as credits that "
        "close the assessment, rather than as risks that remain. The hierarchy is only as strong as "
        "the point at which it is applied."
    ))

    s.append(H2("4.2 What each stage catches and misses"))
    s += TBL(
        "Table 7. Assessment stage, what it detects well, and the failure mode that matters for wind conflicts.",
        ["Stage", "Detects well", "Misses or under-weights", "Planning implication"],
        [
            ["Screening and scoping", "Whether a project is in scope, which receptors matter, which alternatives exist", "Cumulative context; the need for basin-scale baselines; the difference between designation and function", "Scope the cumulative question at plan level, not at project level"],
            ["Baseline surveys", "Species presence, abundance, benthic habitat, hydrology at the lease boundary", "Seasonality and inter-annual variability; unsurveyed deep water; populations that range beyond the site", "Fund open, standardised baselines; use existing monitoring; accept uncertainty explicitly"],
            ["Impact prediction", "Collision risk, noise, sediment, displacement, habitat loss under stated assumptions", "Synergy with other developments; effects on populations rather than individuals; long-term change", "Model populations and networks; report uncertainty; test scenarios"],
            ["Mitigation design", "Design changes, curtailment, seasonal limits, compensation", "Whether mitigation is enforceable; whether it is funded; whether it is measured", "Attach conditions to the lease with triggers, funding and review"],
            ["Decision", "Whether the project is approved with conditions", "Whether the conditions will be monitored or enforced; whether the cumulative case was ever made", "Publish the cumulative reasoning; make conditions auditable"],
            ["Monitoring and adaptation", "Whether predicted effects occurred; whether conditions work", "Linkage to operational change; data sharing; long-term funding", "Real-time monitoring with authority and responsibility to act"],
        ],
        [30 * mm, 48 * mm, 52 * mm, 50 * mm],
        font=7.0,
    )

    s.append(H2("4.3 How effective is assessment in practice?"))
    s.append(P(
        "The fair conclusion is conditional. Assessment works well when the baseline is good, the "
        "receptor is local and well understood, the mitigation is technically feasible, and the decision-"
        "maker has the authority and resources to enforce conditions. It works poorly when any of those "
        "is missing, and offshore wind often sits at the intersection of all four: large fleets, "
        "data-limited deep water, seasonal and mobile species, long operational lifetimes, and schedules "
        "that reward forward motion."
    ))
    s.append(P(
        "The Belgian case is instructive. The Princess Elisabeth Zone overlaps the Vlaamse Banken Natura "
        "2000 area, and the EDEN2000 programme (2019-2023) examined nature-inclusive development inside "
        "a protected site, including design choices that reduce disturbance and create or enhance habitat "
        "[39]. Fifteen years of monitoring Belgian offshore wind farms has also shown that ecological "
        "responses are not uniform: some communities colonise turbine foundations, others show changes "
        "linked to temperature and natural variability, and effects can extend beyond the turbine footprint "
        "[39]. That is evidence that co-location can work with design and monitoring, and that "
        "project-level assumptions about 'no effect' are often too clean."
    ))
    s.append(P(
        "The UK appraisal of fisheries management measures in offshore marine protected areas shows a "
        "different failure mode: the question is not whether a wind farm affects a protected site, but "
        "how it combines with other developments and fishing restrictions. The Scottish Government's "
        "2024 appraisal notes that the overlap between Berwick Bank and the Firth of Forth Banks Complex "
        "may reduce the additive nature of in-combination effects, while future developments could "
        "increase synergistic impacts, including through fishing vessels being displaced and businesses "
        "going out of business because of spatial constraints [27]. That is a cumulative-effects finding "
        "expressed as a business risk, and it is exactly the kind of analysis that a single-project "
        "assessment will not produce."
    ))
    s.append(P(
        "The US record is more mixed. Cape Wind, proposed for Nantucket Sound in the early 2000s, "
        "became a long-running legal and political conflict and was ultimately cancelled in 2017 after "
        "roughly fifteen years, illustrating how procedural opposition can impose costs greater than "
        "the project's physical footprint [29]. Vineyard Wind, a large commercial project in the same "
        "region, went through federal review and was built with mitigation conditions, including "
        "fisheries compensation and species protections; BOEM's 2025 guidance then systematised the "
        "fisheries compensation logic nationally [6][7][28]. The comparison is not that one route was "
        "correct and the other wrong. It is that the second route was possible only because the first "
        "had consumed so much institutional time that the industry, regulators and communities "
        "redefined what a workable agreement looked like."
    ))

    s.append(H2("4.4 Cumulative assessment: a workable protocol"))
    s.append(P(
        "Cumulative impact assessment is not a single method. It is a discipline with a minimum content: "
        "define the spatial and temporal boundary, inventory the actions, describe effects, combine them, "
        "test against a threshold, and attribute the result. Kuempel and colleagues (2024) set out a "
        "framework for cumulative impact accounting in offshore energy development, using Australian "
        "offshore wind proposals to show how ocean users, including fishing, oil and gas, aquaculture, "
        "shipping and conservation areas, overlap and how that overlap can be used to prioritise "
        "assessment [30]. The framework is useful because it treats overlap as a screening signal, not "
        "as a conclusion."
    ))
    s.append(P(
        "A practical protocol for a lease decision has six steps. First, define the assessment region at "
        "the scale of the ecological unit and the foreseeable development pipeline, not the lease. "
        "Second, inventory actions within that region: existing and approved farms, planned auctions, "
        "cable corridors, dredging, mining, fisheries, shipping and other energy infrastructure. Third, "
        "describe effects for each action using consistent metrics, so that they can be compared. "
        "Fourth, combine them additively and then test for synergy, especially where multiple effects "
        "act on the same life stage or habitat. Fifth, compare the combined result with a defined "
        "threshold, such as site integrity, a population viability criterion, or good environmental "
        "status. Sixth, assign responsibility and triggers for reassessment when the pipeline changes."
    ))
    s.append(P(
        "Two cautions are necessary. Cumulative assessment can become an infinite regress if every new "
        "project requires a new basin study; the solution is tiered assessment, with a robust regional "
        "baseline that is updated on a fixed cycle and project-specific increments. And cumulative "
        "assessment can be used to argue for no project anywhere; the answer is to combine it with "
        "spatial prioritisation, so that the analysis identifies where the same energy can be produced "
        "with less cumulative cost."
    ))

    s.append(H2("4.5 Adaptive management: conditions that change with evidence"))
    s.append(P(
        "Adaptive management is a cycle of monitoring, comparison with expectations, and a decision to "
        "change the operation. It is only adaptive if someone has the authority to change the operation "
        "and the funding to do so. Without those two things, monitoring becomes compliance documentation "
        "and the decision is made once, at consent."
    ))
    s.append(P(
        "Useful operating conditions in the offshore wind context include seasonal restrictions during "
        "migration or breeding windows; vessel speed limits and acoustic monitoring to reduce disturbance "
        "to cetaceans; soft-start and pinger requirements; curtailment during high disturbance events; "
        "real-time bird or marine mammal detection with pause protocols; and post-construction monitoring "
        "tied to pre-agreed response thresholds. Each has a cost, and each should be justified by the "
        "effect it is meant to reduce, not adopted because it is familiar. The test for any condition "
        "is: what would we change, who decides, with what data, and by when?"
    ))
    s.append(B(
        "<b>Indicators.</b> Mortality and injury rates; detected and undetected disturbance; displacement "
        "distance; habitat condition; fish and gear interactions; noise exposure; and socioeconomic "
        "measures such as vessel numbers and participation."
    ))
    s.append(B(
        "<b>Thresholds.</b> Pre-agreed, expressed in the same units as the monitoring, and reviewed "
        "against the baseline rather than against zero."
    ))
    s.append(B(
        "<b>Authority and funding.</b> A named decision-maker, a statutory or contractual power to "
        "change operations, and a maintenance budget that survives the first five years."
    ))
    s.append(B(
        "<b>Data.</b> Open, standardised, and available to regulators and independent researchers, "
        "with privacy and commercial protections where needed."
    ))
    s.append(P(
        "The risk is adaptive washing: monitoring that is designed to demonstrate compliance rather than "
        "to trigger change. The counter is to make the trigger public and the consequence automatic. If "
        "monitoring crosses a threshold, an operational change follows by default unless the operator "
        "and regulator jointly record a different decision and the reasons for it."
    ))

    s.append(H2("4.6 What would make assessment more effective"))
    s.append(N(1, "Plan-level baselines. Fund a small number of high-quality, open sea-basin baselines and use them across projects."))
    s.append(N(2, "Consistent metrics. Agree on the units and life stages for collision, noise, displacement and habitat change so that projects can be compared."))
    s.append(N(3, "Tiered assessment. Use regional studies for the pipeline and project studies for the increment."))
    s.append(N(4, "Population outcomes. Move from number of collisions to expected population effect, and from habitat area to habitat function."))
    s.append(N(5, "Enforceable conditions. Attach monitoring, triggers and funding to the lease, with a named decision-maker."))
    s.append(N(6, "Independent review. Give conservation and fishing communities a role in setting the questions, not only commenting on the answers."))
    s.append(PageBreak())
    return s


def section5_story():
    s = []
    s += H1("5", "Case studies")
    s.append(P(
        "Four cases are selected to cover the main mechanisms: co-location inside a protected site "
        "(Belgium), in-combination effects in a designated area (United Kingdom), litigation and "
        "mitigation-led consenting in the US Atlantic (Cape Wind and Vineyard Wind), and the stress test "
        "of acceleration rules in Germany. Each case is summarised in Table 8 and then described in "
        "about a page of analysis. The cases are not a ranked scorecard; they show different points on "
        "the trade-off between speed, assurance and participation."
    ))
    s += TBL(
        "Table 8. Case-study evidence: the design response, the assessment and the lesson.",
        ["Case", "Design response", "Assessment and evidence", "Outcome", "Lesson"],
        [
            ["Belgium: Princess Elisabeth Zone / Vlaamse Banken Natura 2000", "Co-location with nature-inclusive design; energy island concept", "EDEN2000 (2019-2023) and long-term monitoring; Natura 2000 assessment", "Co-location feasible with design conditions; monitoring shows variable ecological responses", "Design and monitoring can make co-location credible, but the conditions must be enforceable"],
            ["UK: Berwick Bank / Firth of Forth Banks Complex", "Consent within a designated marine protected area, with fisheries measures", "Scottish Government sustainability appraisal (2024); in-combination and cumulative analysis", "Overlap may reduce additive effects; future developments could increase synergistic and business risks", "Cumulative and social effects are part of the conservation case, not an afterthought"],
            ["US: Cape Wind (2000s-2017) and Vineyard Wind", "Cape Wind: single large project after prolonged opposition. Vineyard Wind: review with mitigation conditions", "NEPA and ESA processes; BOEM review; fisheries mitigation guidance (2025)", "Cape Wind cancelled after about fifteen years; Vineyard Wind built with conditions and a national compensation framework", "Procedural conflict can be costlier than the project; mitigation agreements can make a path possible"],
            ["Germany: WindSeeG and proposed acceleration amendments", "Sea-area designation; proposed removal of EIA and species screening in some designated areas", "Legal analysis; conservation and technical critiques (2025)", "Policy in flux; legal uncertainty for developers and conservation bodies", "Speed rules that remove assessment shift risk to litigation and redesign"],
        ],
        [34 * mm, 36 * mm, 38 * mm, 40 * mm, 38 * mm],
        font=6.8,
    )

    s.append(H2("5.1 Belgium: co-location inside a Natura 2000 site"))
    s.append(P(
        "Belgium's North Sea includes the Princess Elisabeth Zone, an area developed for offshore wind "
        "and a proposed energy island, which overlaps the Vlaamse Banken Natura 2000 area. The EDEN2000 "
        "programme, running from 2019 to 2023, examined options for nature-inclusive development inside "
        "the site, including design and layout choices intended to reduce pressure on protected features "
        "and to create or improve habitats [39]. The Belgian Institute for Natural Sciences has also "
        "published long-term monitoring of Belgian offshore wind farms, showing that ecological responses "
        "vary by habitat, species and time, and that some effects are linked to climate-driven variation "
        "rather than to the turbines alone [39]."
    ))
    s.append(P(
        "The case supports a narrow but important conclusion. Co-location is not automatically a concession "
        "to nature, and it is not automatically acceptable. It can be a genuine conservation strategy when "
        "the design is based on site-specific data, when the protected features are identified, and when "
        "monitoring is funded and linked to conditions. It becomes weak when 'nature-inclusive' is used as "
        "a label without measurable design standards or when the assessment treats the protected area as "
        "a boundary rather than as a functioning system."
    ))
    s.append(C(
        "Lesson for planners",
        "Co-location should be approved against design standards, not narrative. Specify the feature, the "
        "mechanism, the design response, the monitoring indicator and the consequence if the indicator "
        "fails. Otherwise the project has traded a hard exclusion for an uncertain and unenforceable compromise.",
    ))

    s.append(H2("5.2 United Kingdom: Berwick Bank and the Firth of Forth Banks Complex"))
    s.append(P(
        "Berwick Bank is an offshore wind farm in Scottish waters that overlaps the Firth of Forth Banks "
        "Complex marine protected area. The Scottish Government's 2024 sustainability appraisal of "
        "fisheries management measures in offshore marine protected areas examines how wind farm development "
        "and fishing restrictions interact. It notes that the overlap may reduce the additive nature of "
        "in-combination effects, because the wind farm already changes fishing behaviour, but that the "
        "extent of future developments could increase synergistic impacts, including through spatial "
        "constraints on fishing vessels and the risk of businesses going out of business [27]."
    ))
    s.append(P(
        "The case is valuable because it treats a social and economic effect as part of the conservation "
        "analysis. If displacement pushes fishing effort into other areas, the ecological and social "
        "outcome depends on what happens next. A project assessment that counts the lease area and stops "
        "will miss that. A plan-level assessment can ask whether the affected fleet can adapt, whether "
        "effort is displaced to less productive or more sensitive ground, and whether compensation or "
        "relocation measures are needed."
    ))
    s.append(P(
        "The lesson is not that the overlap is fatal. It is that the unit of assessment must include the "
        "fleet, the effort and the alternative areas. That is a planning problem, not only a technical one."
    ))

    s.append(H2("5.3 United States: Cape Wind and Vineyard Wind"))
    s.append(P(
        "Cape Wind was proposed for Nantucket Sound in the early 2000s as a large offshore wind project. "
        "It faced opposition from a coalition including some fishing interests, environmental groups and "
        "indigenous nations, and a long series of regulatory and legal proceedings. It was cancelled in "
        "2017, after roughly fifteen years, without reaching construction [29]. The case is a reminder "
        "that the cost of conflict includes the capital, institutional and political resources absorbed "
        "by a process that never produced a machine."
    ))
    s.append(P(
        "Vineyard Wind, in the same region, pursued a large commercial project through federal review with "
        "mitigation conditions, including measures related to fisheries and to protected species. BOEM's "
        "January 2025 final guidance on fisheries mitigation provides a national framework: early "
        "engagement with fishing communities before site-specific surveys; consideration of design and "
        "siting to reduce conflict; safety and navigation measures; and compensation for lost income "
        "using a tiered structure (100% of revenue exposure in the first year after construction, then "
        "80%, 70%, 60% and 50% in the following years) [6][7][28]. The guidance does not apply to "
        "floating foundations, which BOEM said require further impact analysis [6]."
    ))
    s.append(P(
        "The contrast with Cape Wind should not be overstated. Vineyard Wind also faced delay and "
        "uncertainty, and its schedule was affected by supply-chain and market conditions. But the "
        "difference in outcome is consistent with a broader pattern: agreements that include affected "
        "communities early, and that specify compensation and monitoring in advance, are more durable "
        "than processes that treat those issues as late-stage obstacles."
    ))

    s.append(H2("5.4 Germany: the stress test for acceleration"))
    s.append(P(
        "Germany's offshore wind regime is built on sea-area designation and a statutory presumption of "
        "overriding public interest. Proposed amendments would remove environmental impact assessment "
        "and species-protection screening from designated areas, and ecological sensitivity has been "
        "described as no longer an exclusion criterion. Conservation and technical bodies have argued "
        "that this would intensify conflicts with climate and biodiversity protection and would weaken "
        "the evidence base for site selection, particularly for sensitive seabird habitats [21][22]."
    ))
    s.append(P(
        "The German case is a stress test rather than a completed project. Its value is that it shows the "
        "policy choice plainly: acceleration can be achieved by designating areas, or by exempting "
        "projects from assessment. The first is spatial planning and can be verified. The second is "
        "procedural and shifts the risk to courts, redesign and delay. If a government wants speed, "
        "the evidence-supported route is to make the designation do the work, with independent assessment "
        "of the cumulative case and enforceable conditions on what is built."
    ))

    s.append(H2("5.5 Where spatial planning resolved the dispute: three patterns"))
    s.append(P(
        "The brief asks for cases where spatial planning successfully resolved zoning disputes. The honest "
        "answer is that the four cases show resolution of different kinds, and that none eliminates "
        "environmental effects. Three patterns recur. In the first, the dispute is bounded before "
        "projects are designed: a designated sea area or marine plan fixes where development may occur, "
        "so the argument moves from whether to how. The UK designated-marine-area and Scottish MPA "
        "appraisal route works this way, and it is why the UK case produces a management debate rather "
        "than a consenting debate [27]."
    ))
    s.append(P(
        "In the second, resolution is achieved by design standards and monitoring inside a designated "
        "area. Belgium's Princess Elisabeth Zone and the EDEN2000 work show that co-location with a "
        "Natura 2000 site can be made credible when the protected features are identified, the design "
        "response is specified and monitoring is funded; the ecological response is variable, so the "
        "arrangement is conditional rather than guaranteed [39]. In the third, the dispute is settled "
        "between users through compensation and benefit agreements: BOEM's 2025 fisheries mitigation "
        "guidance and the Vineyard Wind agreement systematise payment for lost fishing income, which "
        "makes the arrangement durable for operators and communities even where ecological effects "
        "remain [6][7][28]."
    ))
    s.append(P(
        "The common feature is that planning work when it is used to choose a place, a design or a "
        "settlement before the project is committed. It works less well when it is used to label an "
        "area as sustainable without a test, or to compensate a loss that could have been avoided.",
        small,
    ))
    s.append(PageBreak())
    return s


def section6_story():
    s = []
    s += H1("6", "Shallow water and deep water")

    s.append(H2("6.1 Why depth is a policy variable"))
    s.append(P(
        "Depth is often treated as an engineering detail. It is better understood as a policy variable, "
        "because it determines which foundation is viable, which installation methods exist, what the "
        "seabed is exposed to, what data are available, and which consenting assumptions are reasonable. "
        "Most operating offshore wind is fixed-bottom in shallow water, typically to about 50-60 m, "
        "where jacket or monopole foundations are mature and installation is well understood. Deeper "
        "water requires floating platforms or advanced fixed-bottom designs, with different costs, "
        "mobility, mooring and cable systems [31][35]."
    ))
    s.append(P(
        "The International Energy Agency's Offshore Wind Outlook 2019 estimated that about 80% of the "
        "global offshore wind resource lies in water deeper than 60 m [31]. If that estimate is broadly "
        "right, the shallow-water segment that dominates today's installed base is also the segment with "
        "the least long-run resource. Deep-water expansion is not a niche; it is where the growth has to "
        "happen. That makes the governance of floating projects a core conservation issue, not a technology "
        "sidebar."
    ))

    s.append(H2("6.2 The shallow and deep comparison"))
    s += TBL(
        "Table 9. Shallow-water and deep-water contexts: engineering, ecology, data and governance differences.",
        ["Dimension", "Shallow water (roughly 0-60 m)", "Deep water (generally beyond 60 m)"],
        [
            ["Typical foundation", "Monopile, jacket or other fixed-bottom; installation by vessels with heavy lift", "Floating platforms (spar, semi-submersible, TLP) or advanced fixed-bottom; mooring or dynamic positioning"],
            ["Installation", "Mature, cost-competitive, weather-limited but well understood", "Specialised vessels, longer lead times, higher technical risk; floating installation is less standardised"],
            ["Seabed disturbance", "Localised during installation; cable and foundation footprint can be significant in sediment transport environments", "Anchor and mooring footprint; scour; dynamic cable and vessel traffic; potentially novel effects on deep benthic habitats"],
            ["Main ecological pathways", "Collision risk (birds, bats), underwater noise (piling), displacement, habitat change, fishing gear interaction", "Noise and vibration from installation and operations, mooring and anchor effects, cable and vessel risk, altered surface and benthic conditions; less baseline data"],
            ["Data availability", "Relatively good in mature markets; still seasonal and variable", "Often poor; deep habitats are under-surveyed; few long-term monitoring records"],
            ["Consenting fit", "Existing fixed-bottom assessment models and mitigation guidance", "Fixed-bottom frameworks may not fit; several regimes explicitly exclude floating, including US fisheries guidance"],
            ["Cost and scale", "Lower unit cost where soil and grid allow; economies of scale in larger arrays", "Higher cost and greater variability; learning curve; larger distance to shore and grid interface"],
            ["Decommissioning", "Well-established removal or recycling pathways in many markets", "Less experience; mooring and floating structure removal and recycling are emerging issues"],
            ["Planning implication", "Siting and layout can be optimised at project scale; cumulative effects still matter across arrays", "Technology-specific standards; staged deployment; mandatory mooring, cable and vessel baselines; monitoring before scale-up"],
        ],
        [34 * mm, 62 * mm, 74 * mm],
        font=7.0,
    )
    s.append(P(
        "The table is a simplification. Depth bands vary by country, soil conditions and turbine size, and "
        "the boundary between shallow and deep is a practical one. The policy point is that a single "
        "mitigation package built for monopiles in 30 m of water should not be assumed to apply to a "
        "floating farm moored in 80 m with a dynamic export cable.",
        small,
    ))

    s.append(H2("6.3 Conservation implications of the shift offshore"))
    s.append(P(
        "Deep-water development changes the conservation argument in four ways. First, it moves pressure "
        "to habitats that are less surveyed and less protected: deep benthic communities, cold-water "
        "corals where they occur, and sedimentary systems that may be slow to recover. Second, it adds "
        "impact pathways that are not well represented in fixed-bottom guidance, including mooring "
        "anchors, dynamic cables and the vessel traffic needed for installation and maintenance. Third, "
        "it often occurs in jurisdictions with weaker monitoring capacity or farther from port, which "
        "raises the cost of detection and response. Fourth, it changes the scale of the social and "
        "economic footprint: larger platforms, more vessels and longer cable routes."
    ))
    s.append(P(
        "There is also a spatial-justice dimension. Deep water is often farther from the communities that "
        "will host the transmission and port infrastructure, and closer to areas used by small-scale "
        "fishing and traditional users. Benefit-sharing and local content arrangements may matter more "
        "in deep-water markets, where the project is more visible in port and more dependent on local "
        "services."
    ))
    s.append(P(
        "For planning, the implication is to treat floating as a distinct governance track. That means "
        "technology-specific environmental thresholds; baseline studies for moorings, anchors and dynamic "
        "cables; staged deployment with monitoring before commercial scale; and decommissioning standards "
        "set at the outset. It also means not assuming that a floating project's smaller seabed footprint "
        "means a smaller total footprint. The platform may occupy less seafloor, but the mooring system, "
        "cable and vessel network can extend well beyond it."
    ))

    s.append(H2("6.4 What this means for the recommendations"))
    s.append(B(
        "Do not apply fixed-bottom mitigation to floating projects by analogy. Require a technology-specific "
        "assessment, especially for anchoring, dynamic cables and installation vessels."
    ))
    s.append(B(
        "Stage floating deployment: pilot or commercial-scale demonstration with pre-agreed monitoring, "
        "then scale only if the environmental case holds."
    ))
    s.append(B(
        "Include floating projects in basin-scale cumulative assessment, because their cable and vessel "
        "corridors can create effects at a distance from the platform."
    ))
    s.append(B(
        "Set decommissioning and recycling requirements early, when the design and the regulatory "
        "relationship are still flexible."
    ))
    s.append(PageBreak())
    return s