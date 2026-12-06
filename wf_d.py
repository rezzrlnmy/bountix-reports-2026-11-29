# -*- coding: utf-8 -*-
"""Sections 8-10 and annexes."""

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable

from wind_kit import (
    P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, LIGHT, INK, RULE,
    CONTENT_W, small, body, h1, h2, toc,
)


def section8_story():
    s = []
    s += H1("8", "Employer and worker implications")
    s.append(H2("8.1 Employer economics and decision-making"))
    s.append(P(
        "For an employer, the workforce gap is a cost line with a schedule attached. A vacancy in a "
        "cable crew or a crane operator can delay an installation that is already financed, and the "
        "penalty is not the salary of the missing worker; it is the idle vessel, the lost weather "
        "window, the penalty regime and the risk of a safety incident under time pressure. Employers "
        "therefore have a strong incentive to pay for early training, sign long-lead crew agreements "
        "and build relationships with providers before they need people. The rational response is "
        "also the most fragile: it creates a two-tier market in which well-capitalised developers "
        "lock up scarce specialists and smaller competitors cannot bid."
    ))
    s.append(P(
        "The evidence on transactional recruiting is instructive. GWO/GWEC found that recruitment "
        "agencies can fill immediate gaps for senior technicians and technical advisors, but are "
        "limited in the number of people they can recruit and do not solve continuity or knowledge "
        "retention. A project that relies on agency hires for its core crew will see high turnover, "
        "repeated induction and uneven quality. The better model is a blend: agency or experienced "
        "hire for critical senior roles, funded apprentice or conversion pipelines for volume, and "
        "retention packages for the scarce certificate holders."
    ))
    s.append(P(
        "Employer implications also include training governance. If a provider offers a course but no "
        "placement data, the employer is buying an assumption. A procurement rule that requires "
        "time-to-competency, completion, placement and retention evidence would change the market. "
        "So would a requirement that major projects include a workforce plan in the financial-close "
        "package, with named roles, numbers, locations and mobility arrangements. That is a governance "
        "change, not a training programme."
    ))

    s.append(H2("8.2 Worker experience, career and safety"))
    s.append(P(
        "For workers, the shortage is partly opportunity and partly risk. Scarce certificate holders "
        "can command premium pay and rapid progression, especially in HV, crane and marine roles. "
        "But the same scarcity can mean long mobilisations, remote accommodation, repetitive "
        "campaigns and weak job security when projects pause. A worker who invests two years in HV "
        "training may find the role concentrated in a region with few opportunities, or may be asked "
        "to relocate for a project that is delayed by a vessel. Career progression depends on "
        "recognised portability: if the qualification is not accepted in the next market or by the "
        "next operator, the investment is risky."
    ))
    s.append(P(
        "Safety is the worker-side core of the issue. New entrants are over-represented in the tasks "
        "with the highest consequence, and their inexperience shows up in near-misses before it shows "
        "up in injuries. Workers also need a voice in fatigue and stop-work decisions. A workforce "
        "that is trained but not empowered to stop unsafe work is not a safe workforce. Training "
        "should include not only technical competence but the authority and confidence to escalate."
    ))
    s.append(P(
        "Equity is a further dimension. Offshore wind has historically struggled with gender and age "
        "diversity, and the physical and logistical requirements of remote work can exclude people. "
        "Apprenticeships, transition routes from oil and gas, and flexible training design can widen "
        "the pool. The Scottish plan's focus on under-represented groups and the NYSERDA programme's "
        "free training for disadvantaged communities are examples, though the evidence on their reach "
        "is limited."
    ))

    s.append(H2("8.3 Regional labour-market implications"))
    s.append(P(
        "In the United Kingdom, the gap is large enough that domestic training and retention must "
        "close most of it. A 38,000 shortfall against a 39,898 offshore workforce is not a marginal "
        "mobility problem; it implies a fundamental expansion of the pipeline. In Europe, the aggregate "
        "growth from 442,800 to 607,000 jobs is plausible, but the offshore-specific roles are thinner "
        "and more concentrated. In the United States, the small installed base means the constraint is "
        "building the entire ecosystem: vessels, ports, training centres and crews. In India and "
        "Australia, the constraint is forward-looking: the skills system must be built before the "
        "projects arrive, not after the auction."
    ))
    s.append(P(
        "The regional differences also change the appropriate policy response. A mature market with a "
        "large existing workforce should focus on specialisation, retention and refresher cycles. A "
        "young market should focus on foundational training, instructor capacity and certification "
        "infrastructure. A market with a strong adjacent industry should focus on recognition and "
        "transition. A market with a thin local population should focus on mobility, housing and "
        "port-based recruitment. Treating all markets with the same training prescription would waste "
        "money and miss the binding constraint."
    ))

    s.append(H2("8.4 Contractual and compliance risk"))
    s.append(P(
        "Workforce risk appears in contracts as liquidated damages, schedule guarantees, safety "
        "indemnities and staffing clauses. A contractor that under-resources a crew may meet the "
        "price but breach the safety or schedule obligation. A developer that assumes a supplier's "
        "crew is available may discover that the supplier is prioritising another project. Clarity "
        "on who trains, who certifies, who insures and who bears the cost of a certification lapse "
        "is therefore a commercial issue as well as a workforce one."
    ))
    s.append(P(
        "Compliance risk also includes data. Employers may be reluctant to share workforce data because "
        "of privacy, confidentiality or union agreements, which limits the evidence base. Regulators "
        "may need aggregated, role-level data to identify systemic shortages. A sector-level data "
        "agreement, with anonymised reporting, would be a low-cost way to improve visibility without "
        "compromising commercial confidentiality."
    ))
    s.append(PageBreak())
    return s


def section9_story():
    s = []
    s += H1("9", "Risk and mitigation register")
    s.append(P(
        "The register below converts the analysis into risks that an employer, training provider or "
        "government can act on. Likelihood and impact are analyst assessments on a three-point scale "
        "(High, Medium, Low), not probability estimates. The horizon indicates when the risk is most "
        "likely to materialise. Mitigation is specific enough to be assigned, but it is not a substitute "
        "for local legal and safety advice.",
        small,
    ))
    s += TBL(
        "Table 13. Risk and mitigation register.",
        ["Risk", "Likelihood", "Impact", "Horizon", "Mitigation", "Owner"],
        [
            ["HV technician shortage delays cable or substation work", "High", "High", "2026-2030", "Scale OPITO/NQF HV pathways; fund trainer pipelines; pre-authorise staff; use simulation", "Employer + training provider + government"],
            ["Crane operator and vessel mismatch", "High", "High", "2026-2028", "Early vessel contracts; crew pooling; vessel-specific training; longer mobilisation buffers", "Developer + contractor + vessel operator"],
            ["Instructor and assessor shortage limits provider capacity", "High", "High", "2026-2032", "Pay and career path for instructors; trainer accreditation; shared facilities; international instructor exchange", "Providers + industry body + government"],
            ["Certification expiry and refresher gaps", "Medium", "High", "Ongoing", "Automated expiry tracking; refresher funding; retention packages; campaign-based training cycles", "Employer + provider"],
            ["Project stop-start undercuts training investment", "High", "Medium", "2026-2030", "Multi-year workforce plans; ring-fenced training funds; transition agreements; diversified portfolios", "Developers + government"],
            ["Visa, crew-nationality or permit delay", "Medium", "High", "2026-2028", "Mobility workstream; pre-clearance; longer lead times; fallback domestic pipeline", "Employer + government"],
            ["Vessel, cable or port constraint dominates schedule", "High", "High", "2026-2030", "Early logistics contracting; port investment; integrated logistics-workforce planning", "Developer + government + suppliers"],
            ["Inexperience contributes to serious incident", "Medium", "High", "2026-2030", "Competency-based deployment; supervised sea time; fatigue management; stop-work authority", "Employer + regulator + industry body"],
            ["Aging workforce and retirement wave", "High", "Medium", "2028-2035", "Apprenticeships; knowledge transfer; transition from adjacent industries; retention incentives", "Employers + training providers"],
            ["Competition from oil and gas or other heavy industry", "High", "Medium", "2026-2035", "Pay and progression review; transition packages; regional skills hubs", "Government + employers"],
            ["Housing and transport constraints limit recruitment", "Medium", "Medium", "2026-2032", "Port-based recruitment; accommodation planning; transport links; flexible training locations", "Local government + employers"],
            ["Weak outcome data prevents course correction", "High", "Medium", "2026-2030", "Publish time-to-competency, completion, placement and retention; independent evaluation", "Providers + government"],
            ["Training budget competes with operating costs", "High", "Medium", "2026-2030", "Treat training as capital; multi-year funding; safety-cost accounting; procurement criteria", "Employers + funders"],
            ["Digital and data skills gap in O&amp;M", "Medium", "Medium", "2030-2035", "Analyst pathways; vendor training; internal academies; partner with data providers", "Operators + providers"],
        ],
        [44 * mm, 20 * mm, 18 * mm, 22 * mm, 62 * mm, 42 * mm],
        font=6.8,
    )
    s.append(P(
        "Two risks deserve emphasis. The first is the instructor bottleneck: it is upstream of most "
        "other risks, because every training pathway depends on qualified instructors and assessors. "
        "The second is the project-stop-start cycle: it rationalises short-term hiring and long-term "
        "underinvestment, and it makes the sector look more volatile than the underlying need. "
        "Addressing either requires coordination beyond a single company, which is why the register "
        "assigns shared owners rather than only employers.",
    ))
    s.append(PageBreak())
    return s


def section10_story():
    s = []
    s += H1("10", "Recommendations and conclusion")
    s.append(H2("10.1 What employers should do"))
    s.append(N(1, "<b>Plan workforce at financial close.</b> Include role-level demand, location, "
                "mobility, training lead times and retention assumptions in the project business case. "
                "A workforce plan is a schedule input, not an HR appendix."))
    s.append(N(2, "<b>Fund specialisms.</b> Prioritise HV, crane, blade and pre-assembly pathways where "
                "the heat maps show critical or high severity. Multi-year commitments are more useful "
                "than annual course purchases."))
    s.append(N(3, "<b>Buy outcomes, not enrolment.</b> Require time-to-competency, completion, six-month "
                "placement and twenty-four-month retention evidence from providers. Publish internally "
                "and, where appropriate, sector-wide."))
    s.append(N(4, "<b>Blend recruitment routes.</b> Use experienced hires for critical senior roles, "
                "apprenticeships and conversion routes for volume, and retention packages for "
                "certificate holders. Do not rely on agencies for the core crew."))
    s.append(N(5, "<b>Integrate logistics and training.</b> Coordinate vessel, port, cable and workforce "
                "planning so that training is scheduled to real mobilisation dates, not generic calendars."))
    s.append(N(6, "<b>Manage safety exposure.</b> Use competency-based deployment, supervised sea time, "
                "fatigue management and stop-work authority. Treat training capacity as a safety control."))

    s.append(H2("10.2 What training providers should do"))
    s.append(N(1, "<b>Build instructor capacity first.</b> Trainer and assessor pipelines are the binding "
                "constraint. Pay, accreditation and career progression matter as much as course content."))
    s.append(N(2, "<b>Specialise where the demand is.</b> HV, blade repair, marine systems and crane "
                "competence require facilities and scenarios that general electrical or safety courses "
                "cannot replicate."))
    s.append(N(3, "<b>Publish outcome data.</b> Time to competency, completion, placement and retention, "
                "by role and cohort, with methodology and caveats."))
    s.append(N(4, "<b>Design for portability.</b> Map courses to national qualifications, GWO standards "
                "and employer competency frameworks so that learners are not forced to retrain for "
                "each employer."))
    s.append(N(5, "<b>Offer modular, just-in-time delivery.</b> Short modules can be scheduled around "
                "weather windows and mobilisation, provided the competency stack is preserved."))

    s.append(H2("10.3 What governments should do"))
    s.append(N(1, "<b>Put skills in industrial strategy and permitting.</b> IRENA finds that less than "
                "12% of Nationally Determined Contributions explicitly mention energy and low-carbon "
                "education and skills, and that 88% of governments lack an explicit human-capital "
                "commitment in net-zero plans. Skills should appear in the plans that set deployment "
                "targets, not only in training budgets."))
    s.append(N(2, "<b>Fund multi-year pipelines.</b> Training is a capital good with multi-year lead "
                "times. Annual funding cycles are poorly matched to instructor development and "
                "facility build-out."))
    s.append(N(3, "<b>Support portability and recognition.</b> Mutual recognition, credit frameworks "
                "and role-based competence standards reduce duplication and help workers move."))
    s.append(N(4, "<b>Invest in the enabling infrastructure.</b> Ports, vessels, testing facilities and "
                "simulators are part of the training system, not separate from it."))
    s.append(N(5, "<b>Collect role-level data.</b> Aggregated data on enrolments, completions, placements "
                "and retention by role and region would allow evidence-based allocation."))

    s.append(H2("10.4 What workers and unions should do"))
    s.append(P(
        "Workers can choose routes with better portability and progression, ask employers about "
        "placement and retention evidence, and use transition routes from adjacent industries where "
        "experience is recognised. Unions can bargain on training time, fatigue, pay progression and "
        "apprenticeship ratios, and can participate in designing competency standards. The strongest "
        "worker-side action is to make the employment relationship explicit: what certificate is "
        "required, who pays for refresher training, what happens when a project pauses, and what "
        "security accompanies a multi-year commitment."
    ))

    s.append(H2("10.5 A practical measurement plan"))
    s.append(P(
        "A simple dashboard would track: certified-competency ratio by role and region; time to "
        "competency; completion rate; six-month placement rate; twenty-four-month retention; share "
        "of learners from transition routes; and safety-linked exposure (hours worked within twelve "
        "months of certification). The dashboard should be reviewed quarterly by a forum that includes "
        "employers, providers, workers and government. Without a review cycle, the data become a "
        "report rather than a management tool.",
    ))
    s += TBL(
        "Table 14. Recommendations by actor and horizon.",
        ["Actor", "Near term (2026-2028)", "Medium term (2028-2032)", "Long term (2032-2035)"],
        [
            ["Employers", "Workforce plans at financial close; specialism funding; outcome criteria in procurement", "Retention and refresher programs; crew pooling; transition partnerships", "Sector-level workforce strategy; shared training facilities"],
            ["Training providers", "Instructor pipelines; HV and blade specialisation; outcome reporting", "Modular just-in-time delivery; portability mapping; regional hubs", "International accreditation and mutual recognition"],
            ["Government", "Data collection; funding multi-year pipelines; port and vessel planning", "Recognition agreements; apprenticeship reform; skills in permitting", "Long-term industrial skills strategy"],
            ["Workers / unions", "Transparency on certificates and refresher costs; training time", "Apprenticeship ratios; pay progression; safety voice", "Portable career frameworks; lifelong learning accounts"],
        ],
        [32 * mm, 46 * mm, 46 * mm, 64 * mm],
        font=7.2,
    )

    s.append(H2("10.6 Conclusion"))
    s.append(P(
        "The offshore wind sector has a workforce problem that is often described as a shortage and is "
        "better understood as a mismatch. The mismatch is between the pace of installation, the "
        "concentration of specialist work, and the slower systems that produce certified people. "
        "Global demand is measured in hundreds of thousands of technicians by 2030; offshore is a "
        "disproportionate share of that need; and the most acute roles are not the ones that generic "
        "safety training is designed to fill. Training capacity has grown to a credible global scale, "
        "but the evidence on placement and retention is thin, the specialist pathways are small, and "
        "mobility rules can keep qualified people away from the projects that need them."
    ))
    s.append(P(
        "The way forward is not a single national certificate or a single training programme. It is a "
        "stack: a common international safety baseline, a recognised national qualification, "
        "employer-specific authorisation, and published outcomes. It is also a governance change: "
        "workforce planning at financial close, multi-year funding, and joint logistics, training "
        "and safety planning. The sector's next decade will test whether it can build the crews as "
        "fast as it builds the farms. The evidence suggests that it can, if it treats people as "
        "infrastructure with the same planning discipline as vessels and cables."
    ))
    s.append(PageBreak())
    return s


def annex_a_story():
    s = []
    s += H1("Annex A", "Source register")
    s.append(P(
        "Twenty-two numbered sources are cited in the text. All are publicly available. The register "
        "records the publisher, year, the specific evidence used, and the URL. Where a source is a "
        "report hosted by an intermediary, that is noted. No source was accessed through a paywall "
        "or login.",
        small,
    ))
    refs = [
        ("[1]", "Global Wind Organisation and Global Wind Energy Council, Global Wind Workforce Outlook 2025-2030 (2025-2026). Used for 493,000 technicians in 2026, 628,000 by 2030, the 10%-vs-25% capacity-demand asymmetry, country demand patterns, and the finding that transactional recruiting is limited.", "https://www.gwec.net/reports/global-wind-workforce-outlook/2025-2030"),
        ("[2]", "Global Wind Organisation and Global Wind Energy Council, Global Wind Workforce Outlook 2022-2026 (2022). Used for 426,700 technicians in 2021, 568,800 by 2026, the 33% growth, about 450,000 needing GWO training, and 119,000 (28%) holding at least one BST certificate at the end of 2021.", "https://www.globalwindsafety.org/statistics/global-wind-workforce-forecast-2022-2026"),
        ("[3]", "Global Wind Organisation, Annual Report 2025: Skills at Scale for the Energy Transition (2026). Used for 636 providers, more than 600 centres, 55 countries, 140,544 technicians, 603,575 courses, 6.16 records per technician, and records by standard (BST 447,372; BTT 45,677; ART 76,001; EFA 11,405).", "https://www.globalwindsafety.org/statistics/annual-report-2025"),
        ("[4]", "Global Wind Energy Council, Global Offshore Wind Report 2025 (2025). Used for 83.2 GW installed at end-2024, 8 GW of additions, 17,500 FTE roles per GW over a project lifetime, and 8,700 direct roles per GW.", "https://tethys.pnnl.gov/sites/default/files/publications/Williams-et-al-2025.pdf"),
        ("[5]", "Global Wind Energy Council, Global Offshore Wind Report 2026 (2026), with the 2025 edition for historical capacity. Used for 92.5 GW at end-2025, 9.3 GW added in 2025, 8 GW in 2024, 7.1% share of global wind, 174 MW U.S. offshore capacity, and the 2026 report's installation outlook.", "https://www.gwec.net/news/gwec-report-fast-track-offshore-wind-to-help-prevent-future-energy-crises"),
        ("[6]", "Global Wind Energy Council, Global Wind Report 2025 (2025). Used for 1,136 GW total global wind capacity and 117 GW of new installations in 2024.", "https://26973329.fs1.hubspotusercontent-eu1.net/hubfs/26973329/2.%20Reports/Global%20Wind%20Report/GWEC%20Global%20Wind%20Report%202025.pdf"),
        ("[7]", "WindEurope, Europe's Wind Energy Workforce Report (December 2025). Used for 442,800 European wind jobs in 2024, 607,000 by 2030, 49,400 offshore direct and 46,600 offshore indirect jobs, 288,000 direct jobs by 2030, and the 7,000 blade, 6,500 field-engineer and 5,000 pre-assembly gaps.", "https://www.rinnovabili.it/wp-content/uploads/2025/12/europes-wind-energy-workforce-report.pdf"),
        ("[8]", "RenewableUK, Wind Industry Skills Intelligence Report 2025 (2025). Used for 12,323 job records from 20 companies, 55,071 total wind workers, 39,898 offshore workers, the about-38,000 baseline gap by 2030, and the 57,000 upper-case gap under a 52 GW offshore build.", "https://www.renewableuk.com/media/jvsdey0k/ruk-owic-offshore-wind-skills-report_2025.pdf"),
        ("[9]", "WindEurope, Wind energy in Europe: 2025 Statistics and the outlook for 2026-2030 (26 February 2026). Used for 304 GW of European wind capacity, 39 GW offshore, 2 GW of offshore additions in 2025, the 343 GW EU and 439 GW Europe 2030 outlooks, and the 22 GW a year EU installation rate.", "https://windeurope.org/data/products/wind-energy-in-europe-2025-statistics-and-the-outlook-for-2026-2030/"),
        ("[10]", "International Renewable Energy Agency, Delivering on the UAE Consensus: Tracking progress toward tripling renewable energy capacity and doubling energy efficiency by 2030 (2024). Used for the finding that fewer than 12% of Nationally Determined Contributions explicitly reference energy and low-carbon education and skills, and that 88% of governments lack an explicit human-capital commitment in net-zero plans.", "https://www.irena.org/Digital-Report/Tracking-progress-toward-tripling-renewable-energy-capacity-and-doubling-energy-efficiency-by-2030"),
        ("[11]", "Global Wind Organisation and Global Wind Energy Council, Global Offshore Wind Workforce Outlook 2020 (2020). Used for the 23,111 trained persons equated with 3,627 MW of installations in 2019 (about 6.4 persons per MW), and for the identified bottlenecks in instructor availability and certifying auditors.", "https://www.gwec.net/hubfs/2.%20Reports/Policy/5ee730234801fc6de2a022ca_2020.06.12%20GWO+GWEC%20Report_AW.pdf?hsLang=en"),
        ("[12]", "OPITO, Powering Offshore Wind: OPITO's High Voltage Qualification (26 November 2025). Used for the 125,000 HV technicians needed by 2030, the SCQF levels 7-8 credit rating, about 280 guided learning hours, the 6-18 month completion range, the AP/SAP/PCEI roles, and alignment with ENA SHE Standard 07 and EN 50110.", "https://opito.com/news/powering-offshore-wind-opitos-high-voltage-qualification"),
        ("[13]", "Government of Ireland, Offshore Wind Skills Action Plan 2024 (2024). Used for the medium risk of electrical/HVAC/HVDC provision shortfall, the about 390 FTE of demand between 2024 and 2040 (about 24 FTE a year), NFQ level 6 requirements, and the SOLAS, National Maritime College and ETB roles.", "https://assets.gov.ie/static/documents/offshore-wind-skills-action-plan-2024.pdf"),
        ("[14]", "Scottish Government, Scotland's Offshore Wind Skills Priorities and Action Plan (November 2025). Used for the twelve initial actions, seven priority job roles, the Level 5 Engineering Foundation Apprenticeship, ECITB and Energy Skills Partnership involvement, and the priority regions.", "https://www.gov.scot/news/scotlands-future-offshore-wind-workforce/"),
        ("[15]", "New York State Energy Research and Development Authority, New York State Offshore Wind Academic Symposium 2024 (2024). Used for the 160-hour offshore wind technician programme with GWO BST, GWO BTT and NCCER credentials; the 195-hour electrical programme; the 58-person electrical waitlist; the 30-person HVDC cohort; and the 50 students a year electrical programme.", "https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Programs/Offshore-Wind/Full_Academic_Symposium_Slide_Deck2024.pdf"),
        ("[16]", "Powering Skills Organisation, Workforce Plan 2025: High Load, Short Supply, Bridging the Gap to 2030 (2025). Used for the about-42,000 clean-energy worker shortfall by 2030, 55,000 energy apprentices in training, about 44,000 electrician apprentices, 900 applications for 60 pre-apprenticeship places, and the need for about 22,000 additional apprentices.", "https://poweringskills.com.au/wp-content/uploads/2025/08/PSO_2025_WorkforcePlan_v24_WEB.pdf"),
        ("[17]", "UK Government, UK renewables deployment supply chain readiness study 2026 update (2026). Used for the about-40% European high-capacity installation-vessel shortfall in 2026, the global vessel shortage in one to three years, severe HVDC and cable-vessel constraints, the deep-water port shortage, and the 2026-2038 cable-vessel outlook.", "https://assets.publishing.service.gov.uk/media/69ef36b020a498c16734afcc/UK-renewables-deployment-supply-chain-readiness-study-2026-update.pdf"),
        ("[18]", "G+ Global Offshore Wind Health and Safety Organisation, 2024 Incident Data Report (2025). Used for 1,967 unique reports, a TRIR of 2.93, an LTIF of 1.27, one fatality, 99 lost-time injuries, 57 restricted-work injuries, 74 medical-treatment injuries, 245 high-potential incidents, and the 75% increase in development-site injuries.", "https://www.gplusoffshorewind.com/?a=1652189"),
        ("[19]", "Congressional Research Service, Offshore Energy: Vessel and Crew Nationality Requirements (IF12413). Used for the debate over restricting foreign workers in U.S. offshore energy, the Coast Guard Authorization Act of 2023, the limited foreign-crew share, and the role of open-registry flag states.", "https://www.congress.gov/crs-product/IF12413"),
        ("[20]", "U.S. Citizenship and Immigration Services, Characteristics of H-2B Nonagricultural Temporary Alien Workers, FY2025 (2026). Used for the 141,298 people issued H-2B visas or acquiring H-2B status in FY2025, including supplemental-cap beneficiaries; the 66,000 statutory base cap is corroborated by USCIS program guidance.", "https://www.uscis.gov/sites/default/files/document/reports/fy25_h2b_characteristic_report_6_2_26.pdf"),
        ("[21]", "Cedefop, 'Thyroid' occupations: Offshore renewable energy plant operators. Used for the European offshore wind employment projection from about 110,000 in 2020 to about 350,000 by 2030, the Rystad estimate of about 900,000 global jobs by 2030, and the finding that 17-32% of companies reported skill gaps.", "https://www.cedefop.europa.eu/nl/data-insights/thyroid-occupations-offshore-renewable-energy-plant-operators-0"),
        ("[22]", "Global Wind Organisation, Global Wind Workforce Outlook 2021-2025 (2021). Used for the estimate of at least 280,000 additional trained workers for 490 GW of new capacity, 480,000 GWO-trained workers required, and the split of 308,000 onshore and 172,000 offshore.", "https://www.globalwindsafety.org/statistics/global-wind-workforce-forecast-2021-2025"),
    ]
    for num, text, url in refs:
        s.append(Paragraph(f"<b>{num}</b> {text}<br/><font color='#0f6f6c' size='7.2'>{url}</font>", body))
    s.append(Spacer(1, 6))
    s.append(C(
        "Note on source use",
        "Where a figure is an estimate, model or projection, the source is described as such. Where two "
        "sources disagree, both are cited. No source was used to imply a precision the underlying data "
        "do not support. The report does not use proprietary company data, non-public surveys or "
        "undated claims.",
        width=CONTENT_W,
    ))
    s.append(PageBreak())
    return s


def annex_b_story():
    s = []
    s += H1("Annex B", "Glossary and method notes")
    s.append(H2("B.1 Glossary"))
    gloss = [
        ["C&amp;I", "Construction and installation: the phase that builds the wind farm, including foundations, turbines, cables and commissioning."],
        ["O&amp;M", "Operations and maintenance: the long-term servicing, inspection and repair of the fleet."],
        ["BST", "GWO Basic Safety Training: the international safety baseline, including sea survival, first aid, fire awareness and manual handling."],
        ["BTT", "GWO Basic Technical Training: technical modules for electrical, mechanical, hydraulic and installation roles."],
        ["ART", "GWO Advanced Rescue Training: rescue and medical response training."],
        ["EFA", "GWO Emergency First Aid."],
        ["HV / HVDC", "High voltage / high-voltage direct current, used for long-distance export and grid connection."],
        ["FTE", "Full-time equivalent: a workload measure, not necessarily one person."],
        ["LTIF / TRIR", "Lost-time injury frequency / total recordable injury rate: safety performance indicators."],
        ["SCQF", "Scottish Credit and Qualifications Framework, used by OPITO to credit-rate its HV qualifications."],
        ["NFQ", "National Framework of Qualifications (Ireland)."],
        ["FET / PD", "Further education and training / professional development."],
        ["VET", "Vocational education and training."],
        ["FID", "Final investment decision."],
        ["CTV / SOV / WTIV", "Crew transfer vessel / service operation vessel / wind turbine installation vessel."],
        ["CLV", "Cable-lay vessel."],
    ]
    s += TBL("Table B1. Glossary.", ["Term", "Meaning"], gloss, [34 * mm, 152 * mm], font=7.4)

    s.append(H2("B.2 Method notes"))
    s.append(B("<b>Source selection.</b> Public sources were preferred when they were official statistics, "
               "standards-body data, government skills plans, or industry associations with published methods. "
               "Trade press and consultancy summaries were used only to corroborate a primary source or to "
               "describe a mechanism."))
    s.append(B("<b>Unit consistency.</b> The report distinguishes technicians, employees, FTE and people. "
               "A technician count is not a total employment count. Where a source uses FTE, the report says so."))
    s.append(B("<b>Scenario dependence.</b> Gap figures depend on deployment scenarios. The UK 38,000 gap is "
               "a baseline; 57,000 is a larger-build case. The global 628,000 is a 2030 requirement, not a "
               "headcount that must be employed on any single day."))
    s.append(B("<b>Analyst ratings.</b> Heat-map severity, pathway ratings and risk likelihood/impact are "
               "structured judgements. They are reproducible from the stated criteria and evidence but are "
               "not official classifications."))
    s.append(B("<b>Currency.</b> The report reflects public sources available by 6 December 2026. Market "
               "conditions can change quickly, particularly after a vessel order, auction, visa rule or "
               "project decision."))
    s.append(B("<b>Limitations.</b> The report does not include company-level hiring data, private training "
               "provider financial data, or non-public government workforce projections. Those would likely "
               "change the magnitude of some estimates, even if the direction would not."))
    s.append(Spacer(1, 8))
    s.append(C(
        "Closing note",
        "This report was produced as a self-contained research deliverable. It contains no credentials, "
        "no proprietary data and no commercial solicitation. All figures are attributed to named public "
        "sources or labelled as estimates. It is not legal, investment, tax or safety advice.",
        width=CONTENT_W,
    ))
    return s