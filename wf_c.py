# -*- coding: utf-8 -*-
"""Sections 5-7: safety, migration, equipment and logistics."""

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable

from wind_kit import (
    P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, LIGHT, INK, RULE,
    CONTENT_W, small, body, h1, h2, toc,
)
from wf_a import heat


def section5_story():
    s = []
    s += H1("5", "Safety requirements and safety performance")
    s.append(H2("5.1 The entry certification stack"))
    s.append(P(
        "Offshore wind entry requirements are a stack, not a single certificate. At the base is "
        "medical fitness: an offshore medical and, where required, a physical performance test such as "
        "the Chester step test. Above that is the GWO Basic Safety Training standard, which establishes "
        "a common baseline in sea survival, first aid, fire awareness and manual handling, with "
        "working-at-height and technical modules added according to role and provider. GWO Basic "
        "Technical Training adds electrical, mechanical, hydraulic and installation basics for technical "
        "roles. Advanced Rescue Training is required for many operational roles. High-voltage work "
        "adds authorisation under national or utility rules. Seafarer and statutory requirements, "
        "including STCW-related certification where a person is treated as crew, sit alongside these."
    ))
    s.append(P(
        "The stack matters because it creates a minimum time-to-competency that employers cannot "
        "compress by hiring more people. A candidate who passes a technical interview but lacks sea "
        "survival and first aid is not deployable. A candidate who has the safety modules but no HV "
        "authorisation cannot work on the cable or substation. A candidate who has both but no site "
        "experience may be unsafe in a way that no short course fixes. Training policy should therefore "
        "report time to independent deployment, not time to course completion."
    ))

    s += TBL(
        "Table 10. Safety and entry requirements by role family.",
        ["Requirement", "Who it applies to", "Evidence and note", "Source"],
        [
            ["GWO Basic Safety Training", "Most personnel working on or accessing an offshore wind site", "International baseline; 447,372 BST records in 2025", "GWO [3]"],
            ["GWO Basic Technical Training", "Technical, electrical and assembly roles", "45,677 BTT records in 2025; excludes HV and manufacturer modules", "GWO [3]"],
            ["Advanced Rescue Training", "Roles with rescue or medical responsibility", "76,001 ART records in 2025", "GWO [3]"],
            ["Emergency First Aid", "Roles requiring first-aid coverage", "11,405 EFA records in 2025", "GWO [3]"],
            ["Offshore medical and fitness test", "Most offshore personnel", "Medical and physical standards set by employer or flag state", "Industry practice; no single global dataset"],
            ["High-voltage authorisation", "HV cable technicians, electrical technicians, authorised persons", "OPITO HV qualifications, SCQF 7-8, about 280 hours, 6-18 months; 125,000 needed by 2030", "OPITO [12]"],
            ["Seafarer / STCW certification", "Personnel treated as crew on certain vessels", "National maritime requirements; varies by vessel and role", "Industry practice; Ireland action plan [13]"],
            ["Utility switching authorisation", "HV operations and switching roles", "Utility-specific; not portable across operators", "OPITO [12]"],
            ["Site induction and competency record", "All personnel", "Employer-specific; often the last gate before deployment", "Industry practice"],
        ],
        [42 * mm, 42 * mm, 66 * mm, 38 * mm],
        font=7.0,
    )

    s.append(H2("5.2 Advanced and role-specific training"))
    s.append(P(
        "Advanced training is where the pipeline narrows. Advanced Rescue Training requires instructors "
        "and scenarios that reflect vessel evacuation, helicopter transfer, rescue from tarps and "
        "confined-space rescue; it cannot be delivered by simple classroom exposure. HV training "
        "requires realistic switching and isolation practice under assessment conditions. Blade repair "
        "requires composite, rope-access and manufacturer-specific knowledge. These are the modules "
        "with the longest lead times and the smallest provider counts. The GWO record counts show that "
        "ART is well used, but they do not show how many instructors are qualified to deliver it or "
        "how many assessment slots exist per year. That is the missing capacity variable."
    ))
    s.append(P(
        "A related issue is assessment integrity. A certificate is only as useful as the assessment "
        "behind it. Competency-based assessment, observed practice and refresher requirements are "
        "stronger than attendance-based certification. The evidence reviewed here does not allow a "
        "comparison of assessment methods across providers, so the report treats certification quality "
        "as a design requirement rather than a measured attribute. Employers should audit provider "
        "assessment records, not just course completion rates."
    ))

    s.append(H2("5.3 Safety performance in 2024"))
    s.append(P(
        "The G+ Global Offshore Wind Health and Safety Organisation reported 1,967 unique incident "
        "reports in 2024: 403 on construction sites, 228 on operational sites and 30 on development "
        "sites, plus asset-damage, near-miss and hazard reports. The total recordable injury rate was "
        "2.93, up 7% on 2023, and the lost-time injury frequency was 1.27, up 19%. There was one "
        "fatality, during disassembly and scrapping of a monopile when scaffolding collapsed; a second "
        "worker was seriously injured. There were 99 lost-time injuries, 57 restricted-work injuries "
        "and 74 medical-treatment injuries. 245 reports, or 12%, were classified as high-potential, "
        "meaning they had the greatest likelihood of causing serious harm regardless of outcome."
    ))
    s.append(P(
        "The distribution matters. Development sites recorded a 75% year-on-year increase in injuries, "
        "the largest increase of any category. Construction and operation were not static either. "
        "The sector's safety performance is therefore not improving at the rate that deployment growth "
        "might suggest, and the highest-intensity work is occurring where new methods, new workers and "
        "compressed schedules concentrate. That is a training and supervision problem as much as a "
        "behavioural one."
    ))

    s.append(H2("5.4 Inexperience, fatigue and the safety-training link"))
    s.append(P(
        "The common threads in serious offshore wind events are familiar: work at height, working "
        "near water, electrical energy, dropped objects, heavy lifts, and fatigue from shift patterns "
        "and weather delays. In a growing workforce, the share of people within their first year or two "
        "of experience rises. New entrants bring energy but less pattern recognition; they may not "
        "recognise a near-miss as a near-miss, or may not know when to stop work. Training can address "
        "knowledge and procedure, but it cannot substitute for supervision, competent leadership and "
        "a stop-work culture."
    ))
    s.append(P(
        "Fatigue deserves specific mention because it is both a safety issue and a scheduling issue. "
        "Installation campaigns rely on long shifts and weather-driven overtime. Fatigue increases "
        "error rates and reduces the margin for the exception that always appears. Workforce plans "
        "that optimise crew utilisation without modelling fatigue will appear efficient in a cost "
        "model and unsafe in practice. Fatigue management should be a workforce-planning input, not "
        "an occupational-health afterthought."
    ))

    s.append(H2("5.5 Training capacity as a safety control"))
    s.append(P(
        "If training capacity is constrained, employers respond with shortcuts: compressed induction, "
        "less supervised sea time, reliance on experienced workers travelling longer, or hiring "
        "people before they are fully certified. Each shifts risk from the training system to the "
        "workface. The sector's safety record therefore depends on the same pipeline that supplies "
        "technicians. This is the strongest argument for treating training investment as capital "
        "spend with a safety return, not as a discretionary operating cost."
    ))
    s.append(P(
        "Refresher and expiry management is a related bottleneck. Certificates lapse. If a workforce "
        "trains for a campaign and then disperses, the next campaign needs a fresh pipeline. A "
        "successful installation can create a subsequent skills gap when the crew disperses and the "
        "trained people leave for higher-paying work. Retention and refresher planning are part of "
        "safety planning, not separate functions."
    ))

    s.append(H2("5.6 Governance and assurance"))
    s.append(P(
        "Assurance should sit at three levels. The standards body sets the curriculum, audits providers "
        "and maintains records. The regulator or flag state sets statutory requirements for safety, "
        "seafaring and work at sea. The employer owns site safety, competency and the decision to "
        "deploy. Failures often occur at the boundary: a provider is accredited, the worker is "
        "certified, but the employer does not verify competence for the specific task, or the regulator "
        "does not see the project-level risk. Better data exchange between these levels would help, "
        "subject to privacy and commercial sensitivity.",
    ))
    s.append(PageBreak())
    return s


def section6_story():
    s = []
    s += H1("6", "Migration and permitting constraints")
    s.append(H2("6.1 Why migration belongs in a skills report"))
    s.append(P(
        "A skills shortage is not only a domestic supply problem. It is also a question of who is "
        "allowed to work, where, and on what basis. Offshore wind projects are often in remote "
        "locations with a thin local population, and they use vessels that fly various flags. That "
        "makes labour mobility a technical variable: a qualified technician who cannot be sponsored, "
        "crewed or registered is functionally unavailable. Migration rules can be faster or slower "
        "than training, and they can create bottlenecks that no training programme can fix."
    ))
    s.append(P(
        "This section does not advocate a particular immigration policy. It describes the constraints "
        "that appear in the public record and the mitigation options that employers and governments "
        "can use. The aim is to prevent a report that treats training as the only lever. In practice, "
        "the binding constraint may be a visa processing time, a crew-nationality rule, a medical "
        "revalidation, or a local-content requirement that a training programme cannot satisfy."
    ))

    s.append(H2("6.2 United States: temporary work and crew nationality"))
    s.append(P(
        "The H-2B program allows temporary, non-agricultural workers to fill seasonal or temporary "
        "needs when qualified U.S. workers are not available. It is subject to a statutory annual cap "
        "of 66,000, divided between the two halves of the fiscal year, and demand has often exceeded "
        "the cap. USCIS reported that 141,298 people were issued H-2B visas or otherwise acquired "
        "H-2B status in FY2025, including beneficiaries approved under the supplemental cap; that is "
        "more than twice the statutory base cap, which shows how heavily supplemental allocations "
        "are used. The program is temporary by design, which makes it a poor fit for the multi-year "
        "crews that offshore installation requires."
    ))
    s.append(P(
        "Crew nationality is a separate constraint. The Congressional Research Service has documented "
        "debate over proposals to restrict foreign workers in the U.S. offshore energy sector, including "
        "the Coast Guard Authorization Act of 2023. Offshore wind industry advocates argued that "
        "restrictions would threaten development by reducing the pool of specialised workers available "
        "to crew wind vessels. Under current authorities only a portion of the offshore energy workforce "
        "may be foreign citizens, and open-registry flag states often supply crews with qualifications "
        "that domestic regimes may not recognise. The result is a two-sided risk: over-restriction can "
        "stall a project, while under-restriction can raise security, safety and local-content concerns."
    ))

    s.append(H2("6.3 Europe, the United Kingdom and local-content rules"))
    s.append(P(
        "European and UK policy combines labour-market rules with industrial policy. Posted-worker "
        "rules determine which workers can supply services temporarily, while local-content, "
        "domestic-hiring and supply-chain requirements can favour local crews. These rules are "
        "often justified by tax-base, skills-transfer and community benefits, but they can also "
        "reduce the pool of experienced workers for a project that needs certified specialists "
        "immediately. The interaction is not automatically negative: a well-designed local-content "
        "rule can fund training and apprenticeships. A poorly designed one can create a "
        "qualification-only bottleneck, where local workers have the paper credential but not the "
        "experience or the vessel access."
    ))
    s.append(P(
        "The UK case is instructive because it has strong training institutions and a large offshore "
        "pipeline but a tight labour market and a history of project uncertainty. RenewableUK's "
        "workforce survey is a domestic sample, not a migration study, but its finding of a 38,000 "
        "gap by 2030 implies that domestic training and retention must close most of the gap. "
        "Relying on migration for the remainder would be slower and more volatile than scaling "
        "domestic pipelines, especially where the roles require years of experience."
    ))

    s.append(H2("6.4 Other markets"))
    s.append(P(
        "India and Australia are pre-construction or early-stage for offshore wind in the relevant "
        "segments, so migration is less about filling existing crews and more about building a "
        "certification base. In India, the GWO/GWEC outlook describes offshore demand rising sharply "
        "through the early 2030s; the constraint is likely to be ports, installation capability and "
        "training infrastructure as much as visa policy. In Australia, the Powering Skills Organisation "
        "reports apprenticeship backlogs and a mismatch between applications and places; migration "
        "may supplement, but it will not solve a problem that is fundamentally about training places "
        "and employer uptake. Brazil's ABEEólica guideline is a standards initiative, not a migration "
        "policy, but it shows how a national skills framework can be built with international partners."
    ))

    s.append(H2("6.5 Constraint register"))
    s += TBL(
        "Table 11. Migration and permitting constraints, with mitigation.",
        ["Constraint", "Where it bites", "Evidence", "Mitigation"],
        [
            ["H-2B annual cap and supplemental reliance", "US temporary offshore and vessel crew", "66,000 base cap; 141,298 in FY2025 including supplemental", "Use permanent or longer-term visas where roles are ongoing; build domestic apprentice pipelines; plan crew schedules around allocation"],
            ["Crew nationality and flag-state rules", "US offshore energy vessels", "CRS documents debate over restrictions and limited foreign-crew share", "Pre-clear nationality plans; use flag states with recognised qualifications; train local crew where feasible"],
            ["Posted-worker and local-content rules", "EU and UK projects", "Industrial-policy objectives can reduce the available pool", "Pair local-content requirements with funded training and apprenticeships; recognise comparable qualifications"],
            ["Medical and fitness revalidation", "All international movers", "Offshore medical and fitness tests; employer-specific standards", "Standardise pre-departure medicals; avoid duplicate tests; build processing time into mobilisation"],
            ["Occupational licensing and authorisation", "HV, electrical, crane and marine roles", "Utility-specific switching authorisation; national licensing", "Mutual-recognition agreements; role-based competence frameworks; pre-project authorisation mapping"],
            ["Visa processing and onboarding", "Remote project locations", "Processing and onboarding times are rarely included in workforce plans", "Add lead time to schedules; use pre-assignment and remote training; track approval rates by nationality and role"],
        ],
        [40 * mm, 38 * mm, 48 * mm, 62 * mm],
        font=7.0,
    )
    s.append(P(
        "The evidence does not support a precise global estimate of the workforce share that migration "
        "can supply. It supports a narrower conclusion: mobility rules can delay a project by months "
        "even when the training is complete, and the delay is invisible in skills statistics that "
        "count qualifications rather than deployable people. Any workforce plan should therefore "
        "include a mobility workstream with named owners, approval timelines and fallback sourcing.",
        small,
    ))
    s.append(PageBreak())
    return s


def section7_story():
    s = []
    s += H1("7", "Equipment and logistics constraints")
    s.append(H2("7.1 Vessels, cables and the critical path"))
    s.append(P(
        "Offshore wind construction is a logistics business as much as an energy business. The UK "
        "government's 2026 supply-chain readiness study describes severe HVDC cable shortfalls in "
        "2025-2026, sufficient HVAC cables through the period with a minor array-cable shortfall in "
        "2026, severe cable-vessel constraints up to and including 2026, and significant intermittent "
        "constraints thereafter to 2038. It also reports a global vessel shortage expected in the "
        "next one to three years, particularly for vessels suitable for the largest turbines and "
        "foundations, and estimates about a 40% shortfall of suitable high-capacity installation "
        "vessels against European demand in 2026. Deep-water port capacity is described as still "
        "short, putting asset deployment at risk."
    ))
    s.append(P(
        "These are not separate problems. A project needs a turbine installation vessel with the "
        "right crane and deck, a cable-lay vessel with the right carousel and dynamic positioning, "
        "a heavy-lift or foundation vessel, a port with the right depth and yard, and a crew trained "
        "for the vessel and the task. If any one is missing, the others idle. The workforce consequence "
        "is that training investment can be undermined by logistics: a certified crane operator is "
        "useless if there is no suitable vessel, and a trained cable crew is idle if the cable has "
        "not arrived."
    ))

    s.append(H2("7.2 Ports, heavy lift and the onshore interface"))
    s.append(P(
        "Ports are the quiet constraint. A deep-water port can receive a large foundation, a jack-up "
        "or a turbine installation vessel; a standard port cannot. The onshore interface also includes "
        "high-voltage substations, converter stations and cable landing systems, each of which needs "
        "specialist installation and commissioning crews. The UK study's finding that the port "
        "shortage is not modelled but is recognised by interviewees is important: it is a known "
        "risk that does not appear in the formal capacity numbers."
    ))
    s.append(P(
        "Heavy lift adds a further layer. Larger turbines and foundations require vessels with "
        "sufficient crane capacity, deck space and stability; the order book is concentrated, and "
        "build capacity is concentrated in a small number of yards. The result is that vessel "
        "availability, not turbine availability, may determine the installation schedule. For "
        "workforce planning, this means the relevant question is not only how many crane operators "
        "exist, but how many can be mobilised to a specific vessel, port and weather window."
    ))

    s.append(H2("7.3 How logistics shapes training demand"))
    s.append(P(
        "Logistics affects training demand in three ways. First, it changes the timing: a vessel "
        "contract may commit a project to a 12-month installation window, so the employer must "
        "have certified crews ready before the contract is signed. Second, it changes the mix: "
        "vessel-specific familiarisation, crane competence and port induction are not interchangeable "
        "across equipment. Third, it changes the geography: crews may be recruited near the port or "
        "the vessel base, not near the wind farm. Training providers that ignore logistics will "
        "produce qualified people in the wrong place at the wrong time."
    ))
    s.append(P(
        "The workforce implication for employers is to integrate vessel, port and workforce planning "
        "before financial close. The implication for governments is to treat port and vessel capacity "
        "as industrial infrastructure, not as a private supplier detail. The implication for training "
        "providers is to offer modular, vessel- and port-specific modules that can be scheduled "
        "against real mobilisation dates rather than generic annual calendars.",
    ))

    s += TBL(
        "Table 12. Equipment and logistics constraints and their workforce consequences.",
        ["Constraint", "Reported position", "Workforce consequence", "Mitigation"],
        [
            ["High-capacity installation vessels", "About 40% shortfall against European demand in 2026; global shortage in 1-3 years", "Crane-operator and vessel-crew scarcity; schedule compression; overtime", "Early vessel contracts; pre-mobilisation training; crew pooling across projects"],
            ["Cable-lay vessels", "Severe constraints through 2026; intermittent significant constraints to 2038", "HV cable technician and vessel-crew bottlenecks; deferred cable landing", "Long-lead crew contracts; standardised HV modules; port and vessel coordination"],
            ["HVDC equipment", "Severe shortfall in 2025-2026", "Commissioning and HV authorisation demand; limited specialist availability", "Early design and training pipeline; utility partnerships; simulation-based HV training"],
            ["Deep-water port capacity", "Recognised but not modelled; risk to deployment", "Crews and equipment cannot mobilise; local labour pool underused", "Port investment; dual-use infrastructure; logistics workforce planning"],
            ["Large-turbine components", "Order books concentrated; build capacity in limited yards", "Assembly, transport and heavy-lift crews; regional imbalance", "Standardised interfaces; regional pre-assembly; transport planning"],
            ["Weather and campaign windows", "Weather-driven schedules; limited windows", "Fatigue, overtime and rushed work; training and induction compressed", "Weather-aware scheduling; fatigue management; buffer in training and mobilisation"],
        ],
        [38 * mm, 46 * mm, 48 * mm, 56 * mm],
        font=7.0,
    )
    s.append(P(
        "The common thread is that equipment and logistics constraints convert a skills shortage into "
        "a schedule risk. A training programme can be fully funded and still not deliver a project "
        "on time if the vessel, cable or port is missing. Conversely, a logistics plan that ignores "
        "workforce readiness can commit a project to a mobilisation date it cannot meet. The two "
        "must be planned together, ideally at the same governance forum.",
        small,
    ))
    s.append(PageBreak())
    return s