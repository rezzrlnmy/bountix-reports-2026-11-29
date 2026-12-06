# -*- coding: utf-8 -*-
"""Sections 3 and 4: gap analysis and training pipeline."""

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable

from wind_kit import (
    P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, LIGHT, INK, RULE,
    CONTENT_W, small, body, h1, h2, toc,
)
from wf_a import heat


def section3_story():
    s = []
    s += H1("3", "Skills gap analysis and heat map")
    s.append(H2("3.1 How the heat maps were built"))
    s.append(P(
        "The heat maps are the report's central synthesis. They take the roles that appear most "
        "frequently in independent industry and government assessments, assign each role to a project "
        "phase, and rate severity for an immediate construction window (2026-2028) and a longer "
        "operational window (2030-2035). The split is deliberate. A construction-phase shortage is "
        "about mobilisation: can the project crew be on site, with the right certificates, when the "
        "vessel and the weather window arrive? An operational shortage is about retention: can the "
        "asset be serviced for twenty-five years by people who remain qualified, local and available?"
    ))
    s.append(P(
        "Severity follows the definitions in Section 1.3. Critical means the shortage is already "
        "constraining schedules or contracting within about a year. High means a one-to-three-year "
        "constraint requiring intervention now. Medium means a three-to-five-year risk manageable with "
        "normal workforce planning. Low means not currently binding. The ratings are analyst judgements "
        "built from named evidence, not published classifications. They should be read as a way of "
        "prioritising attention, not as a measurement of precision.",
        small,
    ))
    s.append(P(
        "Role selection used three filters. The role must be specific to offshore wind or to offshore "
        "installation, not a generic occupation that merely has some wind jobs. It must be named in "
        "at least two independent sources, or be supported by a training-provider or government "
        "statement about scarce provision. And it must have a plausible certification or experience "
        "pathway, otherwise it cannot be addressed by training policy. The result is a short list of "
        "roles where workforce policy can plausibly move the needle.",
        small,
    ))

    s.append(H2("3.2 High-demand technical roles"))
    s.append(P(
        "Six roles recur across the evidence: marine crane operators, high-voltage cable technicians "
        "and jointers, turbine assembly specialists, blade technicians, pre-assembly technicians and "
        "field engineers. Each has a different bottleneck. Crane operators are limited by vessel "
        "access and a small pool of certified operators, not by the number of people who can lift. HV "
        "cable technicians are limited by specialist training and the cost of high-voltage authorisation. "
        "Turbine assembly specialists are campaign-bound and can be partly supplied from onshore "
        "manufacturing and general mechanical trades. Blade technicians are growing in importance as "
        "turbines enlarge and as inspection moves from visual to drone and rope-access methods. "
        "Pre-assembly technicians sit between factory and site and are sensitive to logistics. Field "
        "engineers combine electrical, mechanical and commissioning knowledge and are hard to replace "
        "because the role absorbs experience from several disciplines."
    ))

    s += TBL(
        "Table 4. High-demand offshore wind roles, the binding constraint and the relevant training pathway.",
        ["Role", "Why it is scarce", "Training or certification route", "Lead time", "Primary phase"],
        [
            ["Marine crane operator", "Vessel and crane capacity; small certified pool; high consequence for error", "GWO sea survival and safety modules plus vessel-specific crane and rigging competence; operator licensing where required", "6-18 months including sea time", "C&amp;I"],
            ["HV cable technician / jointer", "Specialist high-voltage knowledge; fragmented provider offer; 125,000 needed globally by 2030", "OPITO HV qualifications (SCQF 7-8), about 280 guided learning hours, 6-18 months; national HV authorisation", "6-18 months", "C&amp;I and O&amp;M"],
            ["Turbine assembly specialist", "Campaign peaks; heavy-lift coordination; competition from onshore and other heavy industry", "GWO Basic Technical Training, mechanical/electrical modules; NCCER wind service technician where recognised", "3-12 months", "C&amp;I"],
            ["Blade technician", "Larger blades; rope access and composite skills; 7,000 European gap", "GWO working at height and blade repair; manufacturer and composite certification; IRATA or equivalent where required", "3-12 months", "C&amp;I and O&amp;M"],
            ["Pre-assembly technician", "Factory-to-site interface; logistics awareness; 5,000 European gap", "GWO BTT plus pre-assembly and rigging modules; employer site induction", "3-9 months", "C&amp;I"],
            ["Field engineer", "Combines electrical, mechanical and commissioning experience; small senior pool", "Degree or advanced technical qualification plus commissioning experience; GWO and HV authorisation", "2-5 years to competence", "C&amp;I and O&amp;M"],
            ["Electrical / automation technician", "Protection, control and SCADA; generic electrician is not sufficient offshore", "GWO BTT electrical; HV certification; utility switching authorisation; instrumentation training", "6-24 months", "C&amp;I and O&amp;M"],
            ["Supervisor / lead technician", "Experience gate; aging workforce; retention", "Competency-based leadership training; site experience; safety and fatigue management", "3-10 years", "C&amp;I and O&amp;M"],
            ["Geotechnical and civil investigation engineer", "Project-based, relocatable, not a mass shortage; competition from oil and gas and construction", "Degree and professional registration; offshore induction; site specific methods", "2-5 years", "C&amp;I"],
            ["Remote monitoring / data analyst", "Digitalisation of O&amp;M and a different skill set; growing fleet", "Data, controls or analytics qualification plus wind domain knowledge; vendor platforms", "6-24 months", "O&amp;M"],
        ],
        [34 * mm, 44 * mm, 54 * mm, 30 * mm, 22 * mm],
        font=6.9,
    )

    s.append(H2("3.3 Construction-phase gap heat map, 2026-2028"))
    s.append(P(
        "The construction-phase map asks where a project is most likely to lose time in the next two "
        "to three years. It is dominated by roles that must be present before the installation window: "
        "crane operators, HV cable crews, pre-assembly teams and experienced supervisors. Turbine "
        "assembly is high but slightly less acute because assembly work can be resequenced within a "
        "campaign, whereas a crane or a cable landing point cannot.",
    ))
    s += heat(
        "Table 5. Construction-phase skills gap heat map, 2026-2028. Severity is an analyst assessment using the definitions in Section 1.3; "
        "the evidence column names the source basis. Darker red means a more immediate constraint.",
        ["Role", "Region", "C&amp;I severity", "O&amp;M severity", "Basis and note"],
        [
            ["Marine crane operator", "North Sea / UK / US Atlantic", "Critical", "Medium", "Vessel access and certified-operator pool; UK study cites a global vessel shortage in 1-3 years [17]; GWO supply-chain bottlenecks [11]"],
            ["HV cable technician / jointer", "Europe / US / India", "Critical", "High", "125,000 needed globally by 2030; 6-18 month courses; Ireland sees HV/electrical provision risk [12][13]"],
            ["Pre-assembly technician", "Europe / UK", "Critical", "Low", "5,000 European gap; factory-to-site logistics; campaign-driven [7]"],
            ["Turbine assembly specialist", "Europe / UK", "High", "Low", "Campaign-bound; transferable from onshore manufacturing; assembly is resequencable [7]"],
            ["Blade technician", "Europe / UK", "High", "High", "7,000 European gap; larger blades and inspection demand persist into operations [7]"],
            ["Electrical / automation technician", "Global", "High", "High", "Protection, control and SCADA; generic electrician not sufficient; Ireland sees electrical provision shortfall [13]"],
            ["Supervisor / lead technician", "Global", "High", "Medium", "Experience gate and aging workforce; retention is as important as recruitment [1][8]"],
            ["Heavy transport / logistics specialist", "Global", "High", "Low", "Oversize routes, permits and port logistics; not a training scarcity so much as a planning constraint [17]"],
            ["Geotechnical / civil investigation engineer", "Global", "Medium", "Low", "Project-based and relocatable; competition with other sectors, not a mass shortage [1]"],
            ["Metocean / weather-window specialist", "Global", "Medium", "Medium", "Planning and campaign management; small pool, exposed to weather [1]"],
            ["Safety / fatigue trainer", "Global", "Medium", "Medium", "Instructor capacity is a reported bottleneck for GWO scaling [2][3]"],
            ["Remote monitoring / data analyst", "Global", "Low", "High", "O&amp;M digitalisation; different skill set; not a construction bottleneck [1]"],
        ],
        [38 * mm, 34 * mm, 24 * mm, 24 * mm, 90 * mm],
        font=6.8,
    )

    s.append(H2("3.4 Operational gap heat map, 2030-2035"))
    s.append(P(
        "The operational map is not a milder version of the construction map. It is a different problem. "
        "By the early 2030s the fleet will be larger and older, with more turbines, more cables and "
        "more complex HV systems. The roles that matter are those that keep assets running: HV "
        "operations, blade maintenance, service technicians, cable fault repair, remote monitoring "
        "and supervision. Construction-specific roles such as pre-assembly and heavy transport fall "
        "away, while data and digital roles rise.",
    ))
    s += heat(
        "Table 6. Operational skills gap heat map, 2030-2035. Severity is an analyst assessment; the fleet "
        "assumption is a larger and older offshore fleet plus continued HV expansion.",
        ["Role", "Region", "C&amp;I severity", "O&amp;M severity", "Basis and note"],
        [
            ["HV operations / authorised person", "Europe / US / India", "High", "High", "Long asset life and HV expansion; 125,000 global need by 2030; authorisation is not quickly transferable [12]"],
            ["Blade technician", "Europe / UK", "High", "High", "Maintenance and inspection grow with fleet age and blade size; 7,000 European gap [7]"],
            ["Turbine / service technician", "Global", "High", "High", "Fleet age increases major inspections; service capability lags installation in newer markets [1][7]"],
            ["Cable fault repair / HV operations", "Europe / US", "Medium", "High", "Few specialist teams; subsea cable damage and HVDC expansion; limited redundancy [12][17]"],
            ["Remote monitoring / data analyst", "Global", "Low", "High", "Digital O&amp;M and predictive maintenance; different workforce; supply growing but uneven [1]"],
            ["Marine technician", "North Sea / UK", "Medium", "Medium", "Vessel, engine and systems maintenance; overlap with marine trades [1]"],
            ["Asset manager / engineering lead", "Global", "Medium", "Medium", "Experience and judgement; retirement wave; not a training-volume problem [1]"],
            ["Safety / fatigue trainer", "Global", "Medium", "Medium", "Continuous refresh and instructor pipeline; safety performance depends on it [18]"],
            ["Decommissioning specialist", "Europe / US", "Low", "Medium", "Rises as the first fleets reach end of life; skills currently thin [1]"],
            ["Port / logistics coordinator", "Global", "High", "Low", "Construction campaign; deep-water port shortages cited in the UK [17]"],
            ["Metocean / weather specialist", "Global", "Medium", "Medium", "Campaign and operations planning; small pool [1]"],
            ["Training provider / instructor", "Global", "Medium", "High", "Provider capacity is the systemic constraint; instructor certification lags demand [2][3]"],
        ],
        [40 * mm, 32 * mm, 24 * mm, 24 * mm, 90 * mm],
        font=6.8,
    )

    s.append(H2("3.5 Reading the maps"))
    s.append(P(
        "Three patterns stand out. First, the construction map is more top-heavy: four roles are "
        "critical, and they are concentrated in lifting, cabling and factory-to-site assembly. The "
        "operational map has no critical roles but more high roles, spread across HV, blades, service "
        "and data. That is the signature of a maturing sector: acute campaign bottlenecks give way to "
        "chronic capability gaps. Second, several roles are high in both phases. HV technicians, blade "
        "technicians, electrical/automation technicians and supervisors cannot be treated as a "
        "construction-only or operations-only workforce. Third, the role that appears most often as a "
        "systemic constraint is the training instructor and provider. If the pipeline cannot produce "
        "and certify people, the other ratings are symptomatic rather than causal."
    ))
    s.append(P(
        "The maps also show where a single intervention would have leverage. A national HV qualification "
        "with a recognised credit rating can move multiple employers at once, because the same credential "
        "is accepted across projects. A vessel-specific crane programme is harder to scale because it is "
        "tied to equipment and port practice. A blade repair qualification can scale through manufacturer "
        "and rope-access networks. This is why Section 4 rates pathways on portability as well as content.",
    ))

    s.append(H2("3.6 Regional read-outs"))
    s.append(P(
        "Regional context matters more than the global total. The United Kingdom has the most "
        "granular public data: a survey-based estimate of 55,071 wind workers in 2025, of whom 39,898 "
        "are offshore, and a modelled shortfall of about 38,000 by 2030, rising to 57,000 under a "
        "larger build. Europe's aggregate is dominated by the North Sea and the Baltic, with offshore "
        "accounting for 49,400 direct and 46,600 indirect jobs in 2024. The United States has very "
        "little installed capacity today but a large planned pipeline and a different constraint set: "
        "vessel, port and workforce-mobility rules rather than an existing deep pool. India and Australia "
        "are pre-construction or early-stage for offshore, so their gaps are pipeline risks rather than "
        "current project delays."
    ))

    s += TBL(
        "Table 7. Regional read-outs: workforce base, reported gap and the binding constraint.",
        ["Market / region", "Workforce base", "Reported gap or projection", "Binding constraint", "Source"],
        [
            ["United Kingdom", "55,071 wind workers; 39,898 offshore (2025)", "About 38,000 short by 2030 baseline; 57,000 under 52 GW build", "Offshore roles, vessels, campaign sequencing; 34,000 of the gap offshore", "RenewableUK [8]"],
            ["European Union / North Sea", "442,800 wind jobs in Europe (2024); 49,400 offshore direct", "607,000 by 2030; 7,000 blade, 6,500 field engineer, 5,000 pre-assembly gaps", "Blade, field engineering, pre-assembly; 22 GW/yr EU build required", "WindEurope [7][9]"],
            ["United States", "174 MW offshore installed (2024); about 4,000 offshore technicians/year planned", "25,000+ need entry-level training for 9.1 GW to 2025 (earlier GWO forecast)", "Vessels, ports, crew nationality, visa rules; shallow existing base", "GWO/GWEC [1][20]; GWO [2]"],
            ["India", "Offshore demand about 4,754 technicians (2023), rising to about 19,200 (2032-2033)", "Pre-operational; supply chain, ports and certification to be built", "Project pipeline, port and installation capability, training from scratch", "GWO/GWEC [1]"],
            ["Australia", "42,000 clean-energy shortfall projected by 2030; 900 applications for 60 pre-apprenticeship places", "22,000 additional apprentices needed, about 40% above 2026 levels", "Apprentice places, training capacity, electrician pipeline", "Powering Skills Organisation [16]"],
            ["France", "Offshore peak above 4,500 workers in 2025", "Temporary decline 2026-2029, then above 4,000 by 2034-2035", "Campaign timing and redeployment, not aggregate shortage", "GWO/GWEC [1]"],
        ],
        [32 * mm, 42 * mm, 44 * mm, 44 * mm, 26 * mm],
        font=6.9,
    )

    s.append(H2("3.7 Why the shortages persist"))
    s.append(P(
        "Five mechanisms explain persistence. First, certification and licensing are fragmented across "
        "nations and employers, so a qualified person may need additional authorisation to work on a "
        "specific project. Second, provider capacity is constrained by instructors, assessment "
        "accreditation and facilities; adding a course is not the same as adding a certified assessor. "
        "Third, geography is structural: many projects are in remote or offshore locations where housing, "
        "transport and family constraints limit the available pool. Fourth, competition is real: oil and "
        "gas, renewable O&amp;M and heavy manufacturing compete for the same technicians, and wind often "
        "cannot match pay or progression. Fifth, project stop-start cycles make employers reluctant to "
        "invest in long-term training, while workers are reluctant to train for a sector with visible "
        "project cancellations. The result is a low-level equilibrium of vacancies, overtime and delay."
    ))
    s.append(P(
        "A sixth factor is measurement. Most employers know they have a vacancy; fewer know whether the "
        "vacancy is a skills gap, a location gap, a wage gap or a contract gap. Without role-level "
        "data, training providers cannot target intake and employers cannot distinguish a pipeline "
        "problem from a scheduling problem. The report therefore recommends reporting four metrics "
        "before recommending a training programme: time to competency, completion rate, six-month "
        "placement rate and twenty-four-month retention. A course with high enrolment and low completion "
        "is not a successful pipeline.",
    ))

    s.append(H2("3.8 Leading indicators to track"))
    s.append(B("<b>Certified-competency ratio:</b> people holding the specific credential per approved "
               "vacancy, by role and region, not total enrolments."))
    s.append(B("<b>Time to competency:</b> months from enrolment to first independent deployment, including "
               "instructor, assessment and sea-time constraints."))
    s.append(B("<b>Completion and placement:</b> completion rate, six-month placement rate and employer "
               "acceptance of the qualification."))
    s.append(B("<b>Retention:</b> twenty-four-month retention in the role or the sector, by route "
               "(apprenticeship, conversion, international)."))
    s.append(B("<b>Mobility:</b> number of qualified people able to move to the project without a new "
               "visa, licence or site induction."))
    s.append(B("<b>Safety-linked exposure:</b> hours worked by staff within twelve months of certification, "
               "and near-miss rates by experience band."))
    s.append(PageBreak())
    return s


def section4_story():
    s = []
    s += H1("4", "Training pipeline effectiveness")
    s.append(H2("4.1 Architecture of the training system"))
    s.append(P(
        "Offshore wind training has four layers. The first is the international standard: GWO's "
        "Basic Safety Training, Basic Technical Training, Advanced Rescue Training and related modules, "
        "which are widely recognised because turbine OEMs, operators and contractors use them as a "
        "common language. The second is the accredited provider: an organisation that meets GWO's "
        "requirements to deliver and record courses. The third is the national qualification: "
        "vocational certificates, apprenticeships, seafarer certifications and utility authorisations "
        "that give the training legal or contractual effect in a labour market. The fourth is the "
        "employer competency record: site-specific authorisation, medical fitness and experienced "
        "supervision. A course can be excellent at layer one and still not produce a deployable worker "
        "without layers three and four."
    ))
    s.append(P(
        "This architecture explains both the sector's strength and its weakness. The strength is a "
        "portable safety baseline and a large provider network. The weakness is that the layers are "
        "not integrated: a person can complete GWO training and still be unplaceable because the "
        "national qualification is missing, the employer will not accept the provider, or the "
        "geographic location does not match the project. Integration is the policy gap, not the "
        "existence of standards."
    ))

    s.append(H2("4.2 Scale of the GWO delivery base"))
    s.append(P(
        "GWO's 2025 annual report is the best available measure of training throughput. It records "
        "603,575 course completions by 140,544 technicians across 636 training providers in 2025, with "
        "an average of 6.16 training records per technician. By standard, BST accounts for 447,372 "
        "records, Advanced Rescue Training 76,001, Basic Technical Training 45,677 and Emergency "
        "First Aid 11,405. Europe has 359 providers and 363,928 records; North America 94 providers "
        "and 96,774 records; Asia 103 providers and 91,325 records; Oceania 50 providers and 9,463 "
        "records. The provider base has grown to 55 countries, with more than 600 active centres."
    ))
    s.append(P(
        "Three readings follow. First, the system is large: it is not a niche offering. Second, BST "
        "dominates volume, which is expected because it is the entry requirement, but it means most "
        "records are safety baseline rather than specialist technical capability. Third, the advanced "
        "modules are substantial: 76,001 ART records suggest a meaningful rescue and medical pipeline, "
        "while BTT at 45,677 is about one-tenth of BST. HV and other specialist certifications sit "
        "outside GWO's counted records and are therefore under-observed in this dataset."
    ))
    s.append(P(
        "Scale is not the same as sufficiency. GWO's earlier forecast estimated that about 450,000 "
        "technicians would need industry-standard training between 2022 and 2026, and that only 28% "
        "of the estimated workforce held at least one valid BST certificate at the end of 2021. Even "
        "with strong 2025 delivery, the cumulative requirement from the early 2020s is not visibly "
        "closed. The relevant test is not courses delivered per year but certified people per year, "
        "net of refresher and expiry, against the requirement for specific roles.",
    ))

    s.append(P(
        "An earlier GWO/GWEC offshore workforce outlook provides a useful intensity check: it equated "
        "23,111 trained persons with 3,627 MW of installations in 2019, about 6.4 persons per MW, "
        "and identified barriers to establishing training centres, including a lack of available "
        "instructors and insufficient numbers of certifying auditors familiar with the standards [11]. "
        "That is a 2019 baseline and a different project mix, but it names the same bottleneck that "
        "the 2025 data imply: the constraint is not only course places but the people who can certify "
        "and assess them."
    ))

    s += TBL(
        "Table 8. GWO training records, 2025, and what they imply.",
        ["Metric", "2025 value", "What it indicates", "Limitation"],
        [
            ["Training providers", "636", "Breadth of delivery across markets", "Provider count is not capacity per market or instructor quality"],
            ["Training records", "603,575", "Course completions in the year", "One person may have multiple records; not unique technicians per course"],
            ["Technicians with records", "140,544", "Reach of the system", "Records may span multiple years; not a workforce census"],
            ["Average records per technician", "6.16", "Depth of training per person", "Combines standards of different weight"],
            ["BST records", "447,372", "Entry-level safety baseline", "Does not show technical or HV capability"],
            ["BTT records", "45,677", "Technical training pipeline", "Excludes HV and manufacturer-specific modules"],
            ["ART records", "76,001", "Rescue and medical capability", "Not a measure of emergency response quality"],
            ["EFA records", "11,405", "Emergency first aid coverage", "Refresh cycles and validity vary"],
            ["Europe records / providers", "363,928 / 359", "Largest regional block", "Regional aggregate masks national shortages"],
            ["North America records / providers", "96,774 / 94", "Mature but smaller base", "US offshore capacity is still small"],
            ["Asia records / providers", "91,325 / 103", "Fast-growing delivery base", "Country mix matters more than regional total"],
            ["Oceania records / providers", "9,463 / 50", "Small base, high relevance to Australian projects", "Tiny absolute volume"],
        ],
        [40 * mm, 34 * mm, 52 * mm, 60 * mm],
        font=7.1,
    )

    s.append(H2("4.3 Specialist high-voltage training"))
    s.append(P(
        "High-voltage work is the clearest case of a role where the training pathway is technically "
        "defined but socially scarce. OPITO, the global not-for-profit energy skills body, launched a "
        "suite of HV qualifications in late 2025: a High Voltage Training Certificate, an Advanced "
        "Training Certificate and a Control Training Certificate, at SCQF levels 7 and 8, with about "
        "280 guided learning hours per qualification and a completion range of 6-18 months depending on "
        "prior experience and delivery format. The qualifications cover switching, isolation, permit "
        "systems, turbine and substation isolation, and the roles of Authorised Person, Senior "
        "Authorised Person and Person in Control of Electrical Installation. They align with ENA SHE "
        "Standard 07 and EN 50110."
    ))
    s.append(P(
        "OPITO's estimate is blunt: 125,000 qualified HV technicians will be needed by 2030. That is "
        "a global figure and likely an order of magnitude larger than current certified supply in many "
        "markets. The Irish Offshore Wind Skills Action Plan 2024 found a similar shape: HVAC and HVDC "
        "skills are usually not included in general electrical courses because they require specialised "
        "knowledge, and the plan rates the electrical subject classification as medium risk of "
        "provision shortfall. It estimates about 390 FTE of demand between 2024 and 2040, an average "
        "of about 24 FTE a year, with NFQ level 6 credentials sought for electrical and HV roles."
    ))
    s.append(P(
        "The implication is that HV training is not a short course add-on. It is a multi-year "
        "specialist pathway requiring experienced trainers, live or realistic simulated systems, and "
        "assessment against a recognised framework. Employers that treat HV as an in-house induction "
        "will continue to rent competence from a small pool. Providers that scale it must solve the "
        "trainer pipeline, because a trainer who is not themselves authorised cannot assess authorisation-level competence."
    ))

    s.append(H2("4.4 National and regional training responses"))
    s.append(P(
        "Ireland's action plan is a useful model because it is provision-focused rather than aspirational. "
        "It identifies subjects with potential shortfalls in public education institutes, including "
        "electrical, HVAC and HVDC courses, and maps them to NFQ levels, typical providers and course "
        "lengths. It also links training to maritime and seafarer pathways, including Certificate of "
        "Competency and STCW-related requirements, and calls for work with SOLAS, the National Maritime "
        "College and industry to ensure sufficient provision [13]. The plan's value is that it treats a "
        "shortfall as a capacity question: how many places, at what level, delivered by whom, at what cost."
    ))
    s.append(P(
        "Scotland's 2025 action plan takes a different approach: twelve initial actions, seven priority "
        "job roles, and a focus on regions where demand will be greatest, including Aberdeen and the "
        "North-East, the Highlands and Islands, and Tayside, Central and Fife. It includes a new Level 5 "
        "Engineering Foundation Apprenticeship, expansion of the ECITB work-ready programme, training "
        "for people moving from oil and gas, and partnerships with colleges and the Energy Skills "
        "Partnership. The emphasis on transition workers is important because the supply of experienced "
        "mechanical and electrical people already exists in adjacent industries; the task is recognition, "
        "refresher and site competence, not starting from zero [14]."
    ))
    s.append(P(
        "New York illustrates a different model: a university and college network responding to a "
        "state offshore wind pipeline. The 2024 academic symposium documents a 160-hour offshore wind "
        "technician programme combining GWO Basic Safety Training, GWO Basic Technical Training and "
        "NCCER wind service technician credentials, a 195-hour electrical programme with OSHA 30, "
        "SST, NCCER Construction Core and NCCER Electrical Level 1, and a micro-credential in HVDC "
        "power systems. It also documents demand pressure: electrical was waitlisted for fall 2024 "
        "with 58 people on the waitlist, and the HVDC cohort reached 30 professionals. These are "
        "small-scale, high-quality interventions; they show what a credible pathway looks like, not "
        "what a national supply looks like [14][15]."
    ))

    s.append(H2("4.5 Training pathway comparison"))
    s.append(P(
        "The comparison below assesses pathways on six criteria: accreditation and recognition, "
        "curriculum coverage for the specific role, capacity and throughput, employer acceptance, "
        "availability of employment-outcome data, and scalability. Ratings are analyst judgements on a "
        "five-point scale, where five is strongest. They are designed to compare pathways, not to rank "
        "individual providers. A high overall score does not mean a programme is adequate for every role; "
        "the criterion notes explain the trade-off."
    ))
    s += TBL(
        "Table 9. Training pathway comparison. Ratings are analyst assessments (1-5) and are not publisher ratings.",
        ["Pathway", "Accreditation", "Curriculum coverage", "Capacity / throughput", "Employer acceptance", "Outcome data", "Overall"],
        [
            ["GWO BST and BTT at accredited providers", "5: international standard, 636 providers, 55 countries", "4: safety baseline and basic technical; limited HV and specialisms", "4: large throughput; constrained by instructors and assessors", "5: widely required by OEMs, operators and contractors", "2: completion records only; placement not published", "4.0"],
            ["OPITO HV qualifications", "5: SCQF 7-8 credit rated; industry standards", "5: switching, isolation, permits, AP/SAP/PCEI roles", "2: 6-18 months, small specialist cohort", "4: recognised by energy employers; national add-ons may remain", "2: no published placement data", "3.4"],
            ["Ireland FET/PD electrical and HV provision", "4: NFQ level 6, public and ETB providers", "4: electrical, HVAC, HVDC, safety and seafarer modules", "3: medium shortfall risk; 24 FTE/year average demand", "4: aligned with industry and maritime requirements", "2: provision plan, not placement data", "3.4"],
            ["Scotland engineering foundation apprenticeship and ECITB work-ready", "4: SCQF level 5, colleges and ECITB", "4: engineering foundation, work-ready, transition from oil and gas", "3: new programme, phased scale-up", "4: employer and industry partnership", "2: early stage", "3.2"],
            ["US community-college / university micro-credentials (NYSERDA-linked)", "4: GWO, NCCER and state credentials", "4: 160-195 hour technician, electrical and HVDC pathways", "3: cohort-based; electrical waitlist shows constraint", "4: state-aligned and employer-engaged", "3: cohort numbers, not systematic placement rates", "3.4"],
            ["Australia pre-apprenticeship and energy apprenticeship packages", "3: training packages and VET, uneven across states", "3: broad electrotechnology; offshore specialism limited", "2: 900 applications for 60 places; backlogs", "3: employers participate but only a quarter employ apprentices", "1: weak outcome transparency", "2.4"],
        ],
        [38 * mm, 28 * mm, 34 * mm, 34 * mm, 34 * mm, 28 * mm, 18 * mm],
        font=6.6,
    )
    s.append(P(
        "The pattern is consistent: pathways with strong accreditation and employer acceptance often "
        "have weak outcome data, while pathways with better outcome data are small or early. That is a "
        "structural problem in the evidence base, not proof that training does not work. It does mean "
        "that claims of effectiveness should be treated cautiously. A defensible statement is that GWO "
        "training is widely accepted and scales; that OPITO HV qualifications are technically credible "
        "and credit-rated but new; that national plans identify real provision gaps; and that no "
        "large-scale source in this review publishes the four metrics that would settle effectiveness: "
        "time to competency, completion, placement and retention.",
    ))

    s.append(H2("4.6 Collaborative initiatives"))
    s.append(P(
        "Collaboration takes several forms. Standards harmonisation is the oldest: GWO's REcognition "
        "programme aligned industry standards and was applied to the ECITB's Connected Competence "
        "scheme, significantly reducing training time for participants working toward Basic Technical "
        "Training certification. National guideline development is a second form: Brazil's ABEEólica "
        "guideline for safety and professional training, developed with the Japan Wind Power Association "
        "and American Clean Power, is the third national guideline of its kind, alongside counterparts "
        "from Japan and the United States. Credit rating and portability form a third: OPITO's SCQF "
        "rating gives learners credit points that remain with them and supports recognition across borders. "
        "Public-private transition partnerships form a fourth: Scotland's colleges, ECITB, Energy Skills "
        "Partnership and oil-and-gas workers; Ireland's SOLAS, National Maritime College and ETBs."
    ))
    s.append(P(
        "These initiatives are useful because they address different failure modes. REcognition addresses "
        "duplication and time-to-competency. National guidelines address the absence of a common curriculum. "
        "Credit rating addresses mobility and learner recognition. Transition partnerships address the "
        "unused supply of experienced workers in adjacent industries. What is missing is a routine, "
        "independent evaluation of these partnerships against placement and retention outcomes. Most "
        "describe activity; few publish results."
    ))

    s.append(H2("4.7 Judgement on pipeline effectiveness"))
    s.append(P(
        "The pipeline is effective at producing a safety baseline and ineffective at guaranteeing a "
        "specialist workforce. GWO's scale is real, and its standards are embedded in procurement and "
        "site access. But the system's measured output is dominated by BST, its advanced modules are "
        "smaller, and its data do not include the HV, crane and blade specialisms that the heat maps "
        "identify as critical. National plans are directionally right but often stop at provision "
        "targets without placement or retention conditions. The most effective model is not a single "
        "national certificate but a stack: a common international safety baseline, a recognised national "
        "qualification, employer-specific authorisation, and published outcome data for each layer."
    ))
    s.append(PageBreak())
    return s