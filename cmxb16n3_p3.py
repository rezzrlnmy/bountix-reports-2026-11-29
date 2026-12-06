# -*- coding: utf-8 -*-
"""Report body, part 3: risk matrix, stakeholder map, readiness, conclusions, annexes."""

from reportlab.platypus import Spacer, PageBreak
from reportlab.lib.units import mm
from cmxb16n3_lib import (S, P, B, src, data_table, table_caption, callout, note_box,
                         story_header, HRule)


def part3():
    f = []

    # ------------------------------------------------------------------ 7 risk
    f += story_header(
        "7. Risk assessment matrix and scalability constraints",
        "The risks are manageable individually and dangerous in combination. Approval delay plus a weak insurance "
        "position plus underutilised equipment is a portfolio-level failure, not a project-level one.",
    )

    f.append(P(
        "<b>7.1 How to read the matrix.</b> Likelihood and impact are scored 1 (rare/minor) to 5 (almost "
        "certain/catastrophic). The score is the product. A score of 15 or more is high, 8-14 medium and 7 or "
        "less low. The scores are author judgements based on the evidence in this report; they are not a formal "
        "quantitative risk assessment and should be re-scored for a specific project, site and jurisdiction. "
        "Residual risk assumes the mitigation is implemented and verified, not merely planned.",
    ))

    f.append(data_table(
        ["ID", "Risk", "L", "I", "Score", "Rating", "Mitigation", "Residual"],
        [
            ["R1", "Permitting and approval delay: building official rejects or defers the printed design; multiple testing rounds.", "4", "5", "20", "High", "Pre-application meeting; code-route analysis; early engagement of the authority; certified-route design; independent testing; schedule buffer.", "Medium"],
            ["R2", "Cost overrun: mix development, trial batches, certification, machine setup and hybrid interfaces exceed budget.", "3", "4", "12", "Medium", "Fixed-design pilot; full cost audit against matched conventional budget; contingency; staged procurement; independent cost verification.", "Low-medium"],
            ["R3", "Structural or durability failure: interlayer weakness, anisotropic performance, moisture or reinforcement defect.", "2", "5", "10", "Medium", "Design values from tested printed material; reinforcement and load-path design; fire and durability testing; independent peer review; warranty and insurance.", "Low-medium"],
            ["R4", "Insurance unavailability or unfavourable terms: no loss history, exclusions for defective work or cyber.", "4", "3", "12", "Medium", "Early broker engagement; analogue risk analysis; endorsements; contractual risk transfer; loss-data collection from pilot units.", "Medium"],
            ["R5", "Lender or appraiser resistance: valuation, financing or mortgage acceptance is uncertain.", "3", "3", "9", "Medium", "Lender appetite memo; completed comparables; public guarantee or subsidy; phased drawdown; mortgage-provider participation.", "Low-medium"],
            ["R6", "Machine underutilisation: fixed costs dominate because volume is too low or the printer cannot run continuously.", "4", "4", "16", "High", "Portfolio of units per machine; shared or rented capacity; multi-product use; throughput measurement; avoid single-unit projects.", "Medium"],
            ["R7", "Skills and labour gap: trained operators, mix technicians, QA inspectors and printed-construction trades are scarce.", "3", "3", "9", "Medium", "Training and certification; operator-in-charge requirements; partnerships with technical institutes; supervision plan; local employment.", "Low"],
            ["R8", "Material supply and mix performance: local aggregate, cement or admixtures unavailable; mix not repeatable across seasons.", "3", "4", "12", "Medium", "Approved mix register; local trial batches; supplier qualification; stock and logistics plan; seasonal testing; backup supply.", "Medium"],
            ["R9", "Design and IP constraints: bespoke geometry, proprietary software or contract terms limit replication.", "2", "3", "6", "Low", "Standardised design library; clear IP and data-ownership terms; modular building sections; open or licensed formats.", "Low"],
            ["R10", "Contractor capability: the builder cannot manage a printer, a new trade interface and a new QA regime.", "3", "3", "9", "Medium", "Capability assessment; training; supervision; prefabrication of complex components; single-point responsibility where possible.", "Low-medium"],
            ["R11", "Supply chain disruption: pump, nozzle, spare parts, cement or aggregate delays.", "2", "3", "6", "Low", "Spares inventory; qualified second sources; lead-time monitoring; inventory buffers; flexible build sequencing.", "Low"],
            ["R12", "Financing and currency risk: interest rates, exchange rates, inflation or subsidy withdrawal change the economics.", "3", "2", "6", "Low", "Fixed-price or indexed contracts where possible; currency hedging; phased funding; affordability covenants; contingency.", "Low"],
            ["R13", "Community and social acceptance: residents, future occupants or local workers question safety, quality or equity of the outcome.", "2", "2", "4", "Low", "Early engagement; visible design and construction information; independent certification; resident feedback; fair tenure and affordability terms.", "Low"],
            ["R14", "Cyber and data risk: file corruption, hacking or loss of the print model stops or spoils the build.", "2", "3", "6", "Low", "Backups and version control; access control; cyber insurance; on-site data protocol; offline fallback.", "Low"],
            ["R15", "Regulatory change: rules, standards or subsidy terms change after design or during construction.", "2", "3", "6", "Low", "Regulatory monitoring; flexible design; contract adjustment clauses; compliance reviews at milestones; legal review.", "Low"],
        ],
        [0.42, 1.72, 0.28, 0.28, 0.45, 0.62, 1.85, 0.72],
        align=["C", "L", "C", "C", "C", "C", "L", "C"],
    ))
    f.append(table_caption("Table 11. Risk assessment matrix. L = likelihood, I = impact, each 1-5; score = L x I. Scores are author judgements; see section 7.1 for thresholds."))

    f.append(P(
        "<b>7.2 The three risks that matter most.</b> Approval delay (R1) has the highest score because it is "
        "common and because it destroys the schedule value that printing is supposed to create. Machine "
        "underutilisation (R6) is the scalability constraint: a printing business must fill machines, and "
        "affordable-housing programmes are often small, dispersed or intermittent. Insurance and lender "
        "resistance (R4, R5) are the market-access constraints: a building that can be approved but cannot be "
        "financed or insured is not deliverable. These three interact. A delayed approval raises financing "
        "costs, which raises the required saving, which makes a marginal project less viable, which reduces "
        "volume, which worsens utilisation. Scalability is therefore a system property.",
    ))

    f.append(P(
        "<b>7.3 Scalability constraints in detail.</b> Six constraints recur across the evidence. "
        "<b>(i) Volume and utilisation.</b> Printers are capital-intensive and need continuous work. A single "
        "house is not a business case. <b>(ii) Standardisation.</b> Every new plan, mix, reinforcement detail or "
        "local material creates engineering and testing work. Standard designs and a mix register are "
        "prerequisites. <b>(iii) Certification.</b> Approval is project-specific and slow; a recognised route "
        "with published acceptance criteria would reduce both cost and time. <b>(iv) Skills.</b> Printing requires "
        "a different competence profile: machine operation, mix design, monitoring, QA and repair. "
        "<b>(v) Supply chain.</b> Cement, aggregate, admixtures, pumps, nozzles and spares must be reliable at "
        "scale. <b>(vi) Data.</b> The industry needs field performance data on strength, durability, energy and "
        "cost; without it, insurers, lenders and code officials cannot move quickly. The absence of open, "
        "comparable data is a hidden tax on adoption.",
    ))

    f.append(P(
        "<b>7.4 Portfolio effects.</b> A single printed unit is a demonstration. A portfolio of 50-200 units "
        "with a repeated design, a standard mix and a certified builder can produce learning, bulk purchasing, "
        "bargaining power with the printer supplier and a track record for insurers and lenders. The portfolio "
        "should include variations (climate, seismic, soil, finish level) to test robustness, but not so many "
        "that learning is lost. The right model is a core design with controlled variations, not a collection of "
        "one-off landmarks.",
    ))


    # ------------------------------------------------------------------ 8 stakeholders
    f += story_header(
        "8. Stakeholder map",
        "Adoption requires alignment across parties with different objectives. The printer supplier is usually not "
        "the party that bears the permitting or financing risk, which is a structural misalignment.",
    )

    f.append(P(
        "<b>8.1 Stakeholder categories.</b> The map covers developers and homebuilders, public housing agencies and "
        "government, building regulators and inspectors, lenders and insurers, material suppliers, printer and "
        "machine manufacturers, engineering and design consultants, contractors and labour, utilities, residents "
        "and communities, standards bodies and research institutions, and donors or development finance "
        "institutions. Their interests and influence vary by market. In a public programme, the funder may be the "
        "dominant stakeholder; in a private market, the lender and insurer may have more veto power than the "
        "developer.",
    ))

    f.append(data_table(
        ["Stakeholder", "Primary interest", "Influence", "What they need", "Engagement action", "Risk if ignored"],
        [
            ["Developer / homebuilder", "Return, schedule, reputation, compliance.", "High", "Predictable cost and time; approval certainty; a defensible constructability story.", "Early pilot with full cost and schedule audit; standard designs; contractual clarity.", "Underpricing risk; reputational damage if a project fails inspection."],
            ["Public housing agency / government", "Affordable units, policy targets, public value, fiscal risk.", "High in public programmes", "Cost evidence; delivery capability; alignment with housing and climate goals; value for money.", "Pilot procurement; data publication; lifecycle costing; community consultation.", "Poor-value or uninsurable assets; political and legal challenge."],
            ["Building regulator / building official", "Safety, code compliance, public protection.", "High (veto)", "Clear evidence, an understandable approval route, competent design and construction oversight.", "Pre-application meetings; code-route mapping; independent testing; training for inspectors.", "Delay, rejection or case-by-case discretion."],
            ["Lender / appraiser", "Principal and interest, collateral, low default.", "High", "Appraisals, insurance, guarantees, comparables and a clear repayment path.", "Lender appetite memo; phased drawdown; completed comparables; guarantee structures.", "Financing gap; project stalls."],
            ["Insurer / broker", "Loss ratio, exposure, long-tail risk.", "High (can decline)", "Loss history, inspection, warranty, risk transfer and clear peril definitions.", "Early broker involvement; pilot loss data; endorsements; contractual indemnities.", "Uninsurable or expensive coverage."],
            ["Material supplier (cement, aggregate, admixtures)", "Volume, repeat orders, margin, technical support.", "Medium-high", "Predictable demand; approved mix; quality consistency; logistics.", "Supply agreements; joint trial batches; local sourcing; quality protocols.", "Mix failure, delay, cost volatility."],
            ["Printer / machine manufacturer", "Unit sales, service revenue, reputation, data.", "Medium-high", "A use case that runs the machine; service network; feedback for product improvement.", "Shared utilisation; service-level agreements; training; data sharing.", "Low utilisation and poor machine economics."],
            ["Engineering / design consultant", "Design quality, liability, technical credibility.", "High", "Tested material data, code guidance, clear acceptance criteria.", "Joint research; peer review; standardised test protocols; early involvement.", "Bespoke engineering cost and delay; liability exposure."],
            ["Contractor / labour", "Work, wages, safety, skills recognition.", "Medium-high", "Stable work, fair pay, safety, training and a defined role.", "Skill pathways; fair contracting; supervision; local hiring.", "Poor execution, safety incidents, resistance."],
            ["Residents / communities", "Adequate, safe, affordable and dignified housing; voice; local benefit.", "Medium (social licence)", "Information, consultation, affordability, tenure and maintenance.", "Early engagement; participatory design; resident feedback; complaint handling.", "Opposition, delays, trust deficit."],
            ["Utilities / infrastructure providers", "Load, connection cost, reliability.", "Medium", "Scheduled connections, capacity and metering arrangements.", "Early coordination; design for connections; shared infrastructure.", "Late connections and holding costs."],
            ["Standards body / research institution", "Technical rigour, consensus, published evidence.", "Medium", "Test data, use cases, balanced participation.", "Collaborative testing; open protocols; data contribution.", "Standards lag; evidence gaps."],
            ["Donor / development finance", "Impact, additionality, risk-adjusted return.", "Medium-high in emerging markets", "Measurable outcomes, credible delivery partner, transparency.", "Impact frameworks; co-financing; milestone reporting; independent evaluation.", "Funding gap or misaligned incentives."],
        ],
        [1.15, 1.25, 0.72, 1.35, 1.45, 1.28],
    ))
    f.append(table_caption("Table 12. Stakeholder map. Influence is qualitative. Engagement should be continuous, not a one-off consultation."))

    f.append(P(
        "<b>8.2 Power and interest.</b> A simple power/interest reading produces four groups. High power, high "
        "interest: regulators, lenders, insurers and public funders; manage closely and involve early. High "
        "power, lower interest: printer and machine suppliers, large material suppliers; keep satisfied and "
        "inform. Low power, high interest: residents, contractors and local workers; keep informed and consult "
        "genuinely. Low power, lower interest: adjacent utilities and small suppliers; monitor. The map should "
        "be updated at each milestone, because influence changes when a project reaches approval, financing or "
        "occupation.",
    ))

    f.append(P(
        "<b>8.3 Governance principles.</b> Three principles follow. First, separate the approval evidence from "
        "the commercial claim: the building official needs safety evidence, the lender needs valuation and "
        "insurance, and the developer needs a cost and schedule model. One document rarely serves all three. "
        "Second, put independent verification at the centre: independent material testing, structural review "
        "and cost audit reduce the information asymmetry that drives risk premiums. Third, design for "
        "maintainability and repair from the start, because the party who inherits the asset in 20 years is not "
        "the party who approved it in 2026.",
    ))


    # ------------------------------------------------------------------ 9 readiness
    f += story_header(
        "9. Market readiness and adoption pathway",
        "The technology is ready for controlled pilots in selected segments, not for broad affordable-housing "
        "substitution. The pathway should be gated on evidence, not on enthusiasm.",
    )

    f.append(P(
        "<b>9.1 Readiness levels.</b> A simple four-level framework is useful. Level 1: concept or laboratory. "
        "Level 2: single demonstration project with bespoke engineering. Level 3: repeated production under a "
        "standard design and certified route, with at least a small portfolio and independent data. Level 4: "
        "market participation, with multiple providers, standard contracts, insurance and lending products, "
        "and price discovery. Most published projects are Level 2. The Holstebro and Lünen projects are strong "
        "Level 2/3 examples in social housing. The US community is closer to commercial Level 3/4 for wall "
        "systems, but the printed scope is limited and the evidence is list-price based.",
    ))

    f.append(data_table(
        ["Level", "Definition", "Evidence required", "Current position"],
        [
            ["1. Concept / laboratory", "Prints and tests in a laboratory or demo setting.", "Material and mechanical tests; basic constructability.", "Broadly available; not market ready."],
            ["2. Demonstration", "One or a few bespoke buildings, often public-funded.", "Permitted and occupied building; post-occupancy data if available.", "Most projects."],
            ["3. Repeated production", "Repeated units under a standard design, mix and approval route.", "At least two completed units per year per machine; independent cost and performance data; lender and insurer participation.", "Emerging in selected markets."],
            ["4. Market participation", "Multiple providers, standard contracts and products; price discovery.", "Competitive tendering; insurance and mortgage products; published cost ranges; repair and retrofit market.", "Not yet for printed housing as a whole."],
        ],
        [1.15, 1.85, 1.95, 1.3],
    ))
    f.append(table_caption("Table 13. Readiness levels. Level 3 is the minimum for a credible scaling claim; Level 4 is the condition for a market."))

    f.append(P(
        "<b>9.2 Adoption scenarios.</b> The following scenarios are author judgements, not forecasts. They show "
        "how the assessment changes with approval maturity, volume and standardisation.",
    ))

    f.append(data_table(
        ["Scenario", "Assumptions", "Unit saving vs conventional (all-in, author estimate)", "Market outcome"],
        [
            ["Conservative", "Project-by-project approvals; bespoke mixes; low volume; limited insurance.", "0-10%", "Niche and public-funded pilots; limited commercial replication."],
            ["Base", "Standard designs and mixes in at least two jurisdictions; 50-200 units per programme; insurance and lender participation.", "10-20% on wall/structure scope; smaller all-in saving.", "Regional delivery for repetitive, low-rise, formwork-intensive housing; hybrid construction."],
            ["Accelerated", "Recognised standards and accepted test protocols; large portfolios; local material integration; proven durability data.", "20-30% on wall/structure scope; possible all-in advantage in selected segments.", "Broader affordable-housing use, but still segment-specific; not a universal substitute."],
        ],
        [1.05, 2.25, 1.75, 1.65],
    ))
    f.append(table_caption("Table 14. Adoption scenarios. Savings are author estimates on the wall/structure scope unless stated; they are not forecasts of market prices."))

    f.append(P(
        "<b>9.3 A gated pathway.</b> Stage 1 (0-18 months): pre-application and regulatory mapping; one "
        "standard design; material qualification; insurance and lender indications; a full cost baseline. "
        "Stage 2 (18-36 months): 10-30 units with independent verification; post-occupancy monitoring; cost "
        "audit; contractor and insurer feedback. Stage 3 (36-60 months): 100+ units or multiple sites; "
        "standard contracts; portfolio purchasing; published performance data; expansion to a second design or "
        "climate. Stage 4: market participation, subject to evidence. Each stage has a go/no-go gate. A programme "
        "that cannot meet a gate should stop or re-scope rather than spend its way through.",
    ))

    f.append(P(
        "<b>9.4 Indicators to track.</b> Cost per habitable square metre by scope; printing time versus "
        "conventional wall time; rework and scrap rate; first-pass approval rate; insurance premium and "
        "exclusions; lender and appraisal outcomes; utilisation per machine per year; defects and repairs; "
        "energy and water use; carbon per m2; resident satisfaction; and time from design to occupancy. These "
        "indicators should be defined before the pilot, not after, so that results are comparable.",
    ))


    # ------------------------------------------------------------------ 10 conclusions
    f += story_header(
        "10. Conclusions and recommendations",
        "3D printing is a promising delivery option for a defined set of affordable-housing cases. It is not "
        "yet a general solution, and the gap between claim and evidence is the central finding.",
    )

    f.append(P(
        "<b>10.1 What the evidence supports.</b> First, printed concrete can be structurally adequate for walls "
        "when designed with tested material properties, appropriate reinforcement and conventional floors, roofs "
        "and foundations. Second, material costs can be low when standard concrete is used locally, and the "
        "gap to proprietary mortar is large enough to determine competitiveness. Third, in some markets and "
        "schemes, printed wall construction can be cost-competitive or modestly cheaper, particularly where "
        "formwork and skilled wall labour are expensive. Fourth, public and social housing has been willing to "
        "fund demonstrations, and at least one major US mortgage provider has begun participating. Fifth, "
        "approval pathways are emerging, notably in Dubai and through the US code route, but they remain "
        "project-specific.",
    ))

    f.append(P(
        "<b>10.2 What the evidence does not support.</b> It does not support a general claim of 20-40% savings, "
        "a 50-70 year service life for printed-wall assemblies without long-term data, or the idea that printing "
        "removes the need for land, services, design, permitting, insurance or finance. It does not support "
        "treating the USD 4,000 El Salvador target, the USD 10,000 prototype or the 65% Jordan material-only "
        "figure as delivered housing costs. It also does not support a conclusion that the technology is ready "
        "for mass affordable-housing production on the current evidence base.",
    ))

    f.append(P(
        "<b>10.3 Recommendations by actor.</b> For developers and homebuilders: use hybrid, standard-design "
        "pilots; require a scope-matched cost audit; do not approve a printed project without an insurance "
        "indication and a lender appetite memo; build a portfolio, not a showcase. For public agencies and "
        "governments: fund demonstration and repeated production separately; invest in approval pathways and "
        "inspector training; require open data; pair technology with land, tenure and finance reform; and avoid "
        "target-driven procurement that rewards announcements over delivered, verifiable units. For lenders and "
        "insurers: develop product and appraisal guidance based on pilot data; use guarantees and phased "
        "drawdowns; and publish the conditions under which coverage is available. For material suppliers and "
        "machine manufacturers: invest in local mix development, repeatability and service networks; support "
        "open test protocols; and make utilisation, not unit price, the commercial metric. For researchers: "
        "produce long-term field data on durability, repair, energy and cost, with standard test methods and "
        "published negative results.",
    ))

    f.append(P(
        "<b>10.4 What would change this assessment.</b> The assessment would become more favourable if: a "
        "recognised standard or code route reduced approval time by more than half; a portfolio demonstrated a "
        "verified all-in saving of 20% or more in a low- or middle-income market; insurers and lenders offered "
        "standard products without exceptional terms; long-term field data confirmed durability and repairability; "
        "and local material supply made the printed mix cheaper than conventional alternatives. It would become "
        "less favourable if cost overruns, approval delays or insurance exclusions proved systematic, or if "
        "printed structures proved difficult to retrofit and repair. The technology is not binary; the evidence "
        "should determine the segment, the scale and the pace.",
    ))


    f.append(PageBreak())

    # ------------------------------------------------------------------ Annex A
    f += story_header(
        "Annex A. Source register",
        "Public named sources only. Access date: 6 December 2026. URLs are provided for verification; some pages "
        "may change. Vendor and developer claims are identified as such in the text.",
    )

    sources = [
        ("S1", "UN-Habitat, \"Housing: The Challenge\"", "United Nations human settlements programme", "3 billion people need adequate housing by 2030; 96,000 units/day.", "https://unhabitat.org/ru/node/142201"),
        ("S2", "UN-Habitat, \"Priorities 2022-2023: Adequate Housing, Cities and Climate Change...\"", "UN-Habitat", "1.6 billion people in inadequate housing; 3 billion more by 2030; 50% of building stock in developing countries by 2050 yet to be built.", "https://unhabitat.org/sites/default/files/2022/05/priorities_2022-2023_adequate_housing_cities_and_climate_change_and_localising_sdgs_04142022.pdf"),
        ("S3", "McKinsey & Company, \"Delivering on construction productivity is no longer optional\"", "McKinsey, 9 August 2024", "Construction productivity +0.4%/yr 2000-2022 vs 2% total economy and 3% manufacturing; 8% decline 2020-2022; USD 40 trillion potential shortfall by 2040.", "https://www.mckinsey.com/capabilities/operations/our-insights/delivering-on-construction-productivity-is-no-longer-optional"),
        ("S4", "McKinsey Global Institute, \"Reinventing construction: A route to higher productivity\"", "McKinsey Global Institute, 2017", "Construction labour productivity ~1%/yr vs 2.8% total economy and 3.6% manufacturing; USD 1.6 trillion value-added opportunity.", "https://www.mckinsey.com/~/media/mckinsey/business%20functions/operations/our%20insights/reinventing%20construction%20through%20a%20productivity%20revolution/mgi-reinventing-construction-a-route-to-higher-productivity-full-report.pdf"),
        ("S5", "World Bank, \"Validation of the Construction and Civil Engineering Survey\" (ICPRC06)", "World Bank", "Materials 50-75%, labour 20-40%, equipment 5-20% of residential construction value; lower-income material share 72.5-77.5%.", "https://thedocs.worldbank.org/en/doc/460761487260949395-0050022017/original/ICPRC06ConstructionSurveyValidation.pdf"),
        ("S6", "Spectrum News, \"Resident gives inside look into largest 3D-printed community in the world\"", "Spectrum News, 3 July 2025", "Georgetown, Texas: USD 224/sq ft average for available 3D-printed homes vs USD 258/sq ft for other houses; ICON/Lennar community.", "https://spectrumlocalnews.com/tx/austin/news/2025/07/03/3d-printed-community"),
        ("S7", "Smithsonian Magazine, \"Can 3D Printing Help Address the Affordable Housing Crisis in the United States?\"", "Smithsonian Magazine", "ICON/Lennar 100-home project; prices USD 469,990-578,990; walls printed in about two weeks, finishing about six months; vendor claim 10-30% cheaper.", "https://www.smithsonianmag.com/innovation/can-3d-printing-help-address-affordable-housing-crisis-in-united-states-180983821/"),
        ("S8", "The Pricer, \"How Much Does A 3D Printed House Cost?\"", "The Pricer", "ICON Mueller income-restricted units from USD 195,000 for about 650 sq ft; Pangea proposed USD 172,000 for 900 sq ft; calculations of per-square-foot costs.", "https://www.thepricer.org/how-much-does-a-3d-printed-house-cost/"),
        ("S9", "CBS Austin, \"ICONic Innovation: Inside the Rise of the 3D-Printed Neighborhood\"", "CBS Austin", "2,000 sq ft walls printed in about seven days; 200 mph wind and three-hour fire rating; about USD 40/month summer electric bill for a 1,800 sq ft home.", "https://cbsaustin.com/news/local/iconic-innovation-inside-the-rise-of-the-3dprinted-neighborhood"),
        ("S10", "COBOD International, \"Housing & Residential\" project page", "COBOD", "Lünen social housing (651 m2, six units); German first printed home; Skovsporet/Holstebro 36-unit student village; concrete USD 100-200/m3 vs USD 900-1,300/m3 proprietary mortar; 10-30% customer-reported savings.", "https://cobod.com/customer-projects/markets/housing-residential/"),
        ("S11", "COBOD, \"Europe's Largest 3D Printed Project Completed Below Denmark's Social Housing Cost Cap\"", "COBOD press release", "Holstebro Skovsporet: 36 printed apartments, 38-50 m2, EUR 1,880/m2 delivered as built, excluding design, engineering, utility connections and site/landscaping.", "https://cobod.com/europes-largest-3d-printed-project-completed-below-denmarks-social-housing-cost-cap/"),
        ("S12", "Global Construction Review, \"'How we built Europe's largest printed housing project'\"", "Global Construction Review", "Holstebro developed by NordVestBO, designed by Saga Space Architects with MS+; units 38-50 m2; EUR 1,880/m2 below Norway's statutory maximum budget for subsidised housing; low-CO2 concrete.", "https://www.globalconstructionreview.com/how-we-built-europes-largest-printed-housing-project/"),
        ("S13", "The Africa Report, \"Can 3D printed homes close Kenya's affordable housing gap?\"", "The Africa Report", "14Trees Mvule Gardens, Kilifi; KSh 40,000/m2 production cost described as equal to conventional construction; conventional method two to three weeks; ten homes sold to Bamburi Cement.", "https://www.theafricareport.com/321297/can-3d-printed-homes-close-kenyas-affordable-housing-gap/"),
        ("S14", "\"Conventional Construction and 3D Printing: A Comparison Study on...\" (Ras Alain multipurpose hall, Jordan)", "Hindawi / Journal of Applied Mathematics, 2020, DOI 10.1155/2020/1424682", "Concrete material cost 8,872.5 JD printed vs 26,287 JD conventional on reduced scope, a 65% reduction; 325 m3 at about 27.3 JD/m3; WinSun 100-printer/1.5-million-home agreement.", "https://onlinelibrary.wiley.com/doi/10.1155/2020/1424682"),
        ("S15", "Associated Press, \"Nine homes in the Bangor area could be a proving ground for the 3D-printed housing market in Maine\"", "Associated Press", "Wells Fargo announced mortgage backing for ICON homes in May 2025; insurers want loss history; ICC Appendix AW provisions on material testing, shear/combined load and wall-foundation-roof connections.", "https://apnews.com/article/3d-printed-homes-university-maine-penquis-bangor-5c04cfb238af04c2d9fb4780cdc13de6"),
        ("S16", "AJG, \"3D Construction Trends And 3D Concrete Printing\"", "AJG", "No ASTM or ASCE standards applied at the time; multiple testing rounds; ICC Appendix AW/UL 3401; approval delays; cyber risk; insurer education.", "https://www.ajg.com/news-and-insights/3d-construction-trends-and-3d-concrete-printing/"),
        ("S17", "Cohen Seglias, \"Five Barriers to Bringing 3D-Printed Construction to the Philadelphia Area\"", "Cohen Seglias", "No Pennsylvania local building department approval for a 3D-printed project to date; Appendix AW/UL 3401; insurance exclusions for defective work, cyber and environmental liability; skilled-labor and procurement barriers.", "https://www.cohenseglias.com/news-article/five-barriers-to-bringing-3d-printed-construction-to-the-philadelphia-area/"),
        ("S18", "HUD USER, \"3D Concrete Printed Construction Systems Part 2\"", "US Department of Housing and Urban Development", "Barriers: codes/standards, design guidance, expertise; liability shift with prefabrication; builder's warranty; code-compliance options including alternative methods.", "https://www.huduser.gov/portal/sites/default/files/pdf/3D-Concrete-Printed-Construction-Systems-Part-2.pdf"),
        ("S19", "National Association of Home Builders, \"3D Printing Best Practices Guidance Document\"", "NAHB", "Permit/licensing conflicts; inspection scheduling; product liability and off-site manufacture; builder's risk and product-liability policy needs; AC509 acceptance criterion under IBC 104.11.", "https://www.nahb.org/-/media/NAHB/advocacy/docs/legal-issues/construction-liability/builder-resources/3d-printing-best-practices-guidance.pdf"),
        ("S20", "\"Recent developments on low carbon 3D printing concrete...\"", "ScienceDirect / low-carbon construction journal, 2024", "Absence of design/construction guidance and specific specifications; shape and size determined by printer/material properties; standards gap.", "https://www.sciencedirect.com/science/article/pii/S2772397624000352"),
        ("S21", "\"Comparative analysis of mechanical performance in conventional and 3D-printed concrete\"", "Journal of Building Pathology and Rehabilitation, 2026", "30-56% compressive strength reduction in reviewed studies; anisotropy; interlayer weakness; 14% splitting tensile reduction across layers reported elsewhere.", "https://link.springer.com/article/10.1007/s41024-026-00816-8"),
        ("S22", "\"Buildability and Mechanical Properties of 3D Printed Concrete\"", "Peer-reviewed study (PMC7663512)", "Monolithic 72.8 MPa vs printed 23.5 and 31.0 MPa in two loading directions; 32.3-42.6% reduction; interlayer failure; metal lath effects.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7663512/"),
        ("S23", "ASTM Committee F42 / The Concrete Society webinar, \"Additive Construction with Cement-based Materials\"", "ASTM International / Concrete Society", "Proposed standards: WK74302, WK89299 (qualification), WK89706 (fresh/very early properties), WK89707 (construction and documentation), WK89801 (curing/extraction), WK89802 (hardened mechanical properties); revision of ISO/ASTM 52939.", "https://www.concrete.org/portals/0/files/pdf/webinars/ws_S24_Platt.pdf"),
        ("S24", "Government of Dubai / UAE, \"Dubai 3D Printing Strategy\"", "UAE government platform, updated 30 December 2024", "Target of 25% of buildings in Dubai based on 3D printing by 2030; three sectors and five pillars.", "https://u.ae/about-the-uae/strategies-initiatives-and-awards/strategies-plans-and-visions/industry-science-and-technology/dubai-3d-printing-strategy"),
        ("S25", "Dubai Municipality, \"3D Printing in the Construction sector\"", "Dubai Municipality", "Decree No. 24 of 2021 regulates 3D printing in Dubai construction; 25% of all new buildings target by 2030.", "https://www.dm.gov.ae/municipality-business/3d-printing-in-the-construction-sector/"),
        ("S26", "Dubai Law Department, Decree No. 24 of 2021, \"Regulating the Use of Three-dimensional Printing in Construction Works in the Emirate of Dubai\"", "Government of Dubai", "Article 3 sets a path to a minimum of 25% of buildings to be built from the decree's effective date until the beginning of 2030; Article 4 requires plans.", "https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Decree%20No.%20(24)%20of%202021%20Regulating%20the%20Use%20of%20Three-dimensional%20Printing%20in%20Construction%20Works.html"),
        ("S27", "Thomson Reuters Foundation, \"Can 3D-printed houses provide cheap, safe homes for the world's poor?\"", "Thomson Reuters Foundation, 15 March 2018", "ICON/New Story El Salvador: 33 m2 prototype printed in about two days; 600-800 sq ft units in about 24 hours claimed; about 100 homes in 18 months; cost target about USD 4,000, down from USD 10,000; prototype cost about USD 10,000.", "https://news.trust.org/item/20180315203405-6dj0e/"),
        ("S28", "Treehugger, \"Affordable House Can Be 3D Printed for $4,000 in Less Than 24 Hours\"", "Treehugger, 2018", "ICON/New Story prototype about USD 10,000; production estimate USD 3,500-4,000; 100-home El Salvador plan; first permitted US 3D-printed home claim.", "https://www.treehugger.com/icon-d-printed-affordable-homes-4858287"),
        ("S29", "Tvasta Manufacturing Solutions, \"Explore 3D Printing Resources for Construction & Innovation\" (FAQ)", "Tvasta", "600 sq ft first house; 10-14 days for 500 sq ft; 21 days for first 600 sq ft; 4-8 workers; 150-250 mm walls with hollow cores; rebar; 50-70 year life; conventional foundations and roofs; G+2 target; BMTPC performance appraisal.", "https://www.tvasta.construction/resources/"),
        ("S30", "TechCircle, \"Indian firms are turning to 3D printing to build houses for individuals, businesses\"", "TechCircle, 21 November 2021", "Tvasta 600 sq ft house at IIT Madras built in 21 days; cost about INR 5-5.5 lakh, about 20% of a standard 2BHK; vendor claim up to 30% cheaper; in-house value chain.", "https://www.techcircle.in/2021/11/21/india-firms-are-turning-to-3d-printing-to-build-houses-for-individuals-businesses/"),
        ("S31", "IIT Madras, \"VP Venkaiah Naidu visits India's first 3D-printed house at IIT Madras\"", "IIT Madras press release, 1 July 2021", "About 600 sq ft first 3D-printed house on campus; cost, time and eco-friendly material claims; inauguration context.", "https://www.iitm.ac.in/happenings/press-releases-and-coverages/vp-venkaiah-naidu-visits-indias-first-3d-printed-house-iit"),
    ]

    rows = [[a, b, c, d, e] for a, b, c, d, e in sources]
    f.append(data_table(
        ["ID", "Source", "Publisher / year", "What it supports", "URL"],
        rows,
        [0.38, 1.62, 1.18, 1.85, 1.75],
    ))
    f.append(table_caption("Table A1. Source register (31 sources). All figures in the report are traceable to one or more of these sources or are explicitly labelled as author estimates or model outputs."))

    # ------------------------------------------------------------------ Annex B
    f += story_header("Annex B. Model assumptions and formulas", "Reproducibility notes for the cost and utilisation models.")

    f.append(P(
        "<b>B.1 Unit-cost model.</b> The model computes: printed material = wall area x wall thickness x concrete "
        "price; printed wall = printed material + machine/supervision allowance; conventional wall = wall area x "
        "conventional wall rate; printed total = conventional total - conventional wall + printed wall; change = "
        "printed total / conventional total - 1. The wall share is an assumption (35%), not a measured value. The "
        "model holds the non-wall scope constant, which is a simplifying assumption: in practice, printing may "
        "change foundations, roof complexity and site logistics.",
    ))
    f.append(P(
        "<b>B.2 Utilisation break-even.</b> Required prints per year = annual fixed cost / saving per unit. "
        "Annual fixed cost in the illustration is USD 500,000 / 7 + USD 30,000 = USD 130,000. The model does not "
        "include the cost of capital on working capital, training, insurance, site overhead or the possibility "
        "that a machine produces more than one unit at a time.",
    ))
    f.append(P(
        "<b>B.3 Sensitivity.</b> The material-route table scales the same 39.6 m3 at USD 150, 400 and 1,100/m3. "
        "The difference columns are arithmetic differences, not adjusted for tax, freight or waste. The concrete "
        "price range is taken from COBOD's published comparison; the mid-range is an author interpolation.",
    ))
    f.append(P(
        "<b>B.4 What would make the model more credible.</b> Actual project budgets; machine invoices and "
        "utilisation logs; independent material tests; local labour and formwork rates; insurance quotations; "
        "lender appraisals; and post-occupancy data. Until then, the model is a structured way to reason about "
        "trade-offs, not a cost forecast.",
    ))

    # ------------------------------------------------------------------ Annex C
    f += story_header("Annex C. Glossary", "Terms used in the report.")
    f.append(data_table(
        ["Term", "Meaning"],
        [
            ["Additive construction / 3D construction printing", "Robot-assisted layer-by-layer deposition of materials, usually cementitious, to build building elements."],
            ["Interlayer bond / interlayer strength", "The adhesion and strength between successive printed layers; the main source of anisotropy and weakness."],
            ["Anisotropy", "Direction-dependent mechanical behaviour, typically stronger in-plane than in the build direction."],
            ["Formwork / shuttering", "Temporary moulds used to contain concrete; printing is intended to eliminate or reduce them for walls."],
            ["Hybrid construction", "A building in which some elements are printed and others are cast, precast or built conventionally."],
            ["Delivered cost", "Construction cost including the stated scope, usually excluding land, design, financing and contingency unless stated."],
            ["All-in cost", "Total cost to the programme, including land/site contribution, design, permits, construction, finance, insurance and residual costs."],
            ["Level 3 readiness", "Repeated production under a standard design, mix and approval route, with independent data and market participants."],
            ["Print rate", "Volume or area deposited per unit time; calendar build time also includes set-up, pauses, inspection and curing."],
            ["Proprietary mortar", "A specialised printing mortar supplied by a machine or material vendor, typically much more expensive than ordinary concrete."],
            ["Standard concrete", "Ordinary ready-mix or site-mixed concrete with admixtures suitable for printing; lower cost but more variable."],
            ["Acceptance criterion (AC)", "A documented technical basis, such as AC509, used to demonstrate compliance with a code provision."],
        ],
        [1.85, 3.6],
    ))
    f.append(Spacer(1, 10))
    f.append(note_box(
        "<b>End of report.</b> Prepared by the Bountix research desk, December 2026. This document is a research "
        "synthesis for internal decision support. It is not legal, financial, engineering or investment advice. "
        "Users should verify all figures against the cited sources before procurement or publication.",
        width=140 * mm))

    return f