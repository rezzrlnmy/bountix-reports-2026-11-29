# -*- coding: utf-8 -*-
"""Chapters 4-7: commercial readiness, cost economics, permitting, insurance and finance."""

from reportlab.platypus import PageBreak, Spacer
from reportlab.lib.units import mm
from reportlab.lib import colors
from bx16_lib import S, P, H1, H2, H3, BULLETS, RULE, data_table, caption, callout


def chapter4():
    f = [H1("4. Commercial readiness and project economics")]
    f.append(RULE())
    f.append(P(
        "The sector has crossed the demonstration threshold but has not yet reached routine production. Commercial "
        "projects are real, repeated and increasingly social-hubble led. The commercially relevant question is no longer "
        "whether a printer can build a house, but whether a repeatable delivery model can beat conventional construction "
        "on total cost, schedule and risk at the scale a housing provider needs.", "lead"))

    f.append(H2("4.1 Maturity assessment"))
    f.append(data_table([
        ["Maturity stage", "Characteristics", "Evidence in this review"],
        ["Demonstration", "One-off or few units; high attention; costs not benchmarked; design-led", "Genesis (2018); early Dubai and Apis Cor projects [S7][S13]"],
        ["Pilot / controlled comparison", "Twin building or benchmark site; process measured; limited repetition", "ViliaSprint2 (2026); Skovsporet (2026); Dundalk (2025-2026) [S3][S5][S12]"],
        ["Serial / small-batch", "Multiple units per project; standardised type; repeat crew; local material supply", "Skovsporet 36 units; Accrington 46-home programme; ViliaSprint follow-on of about 40 units [S3][S5][S10]"],
        ["Routine / competitive", "Standard contract pricing; lender and insurer familiarity; multiple suppliers; code pre-approval", "Not yet evidenced for 3DCP residential at scale"],
    ], [35 * mm, 65 * mm, 75 * mm], first_col_bold=True))
    f.append(caption("Table 4.1. Commercial maturity assessment. The sector is between pilot and small-batch serial production."))

    f.append(P(
        "Three indicators support the move to serial production: repetition across a single project (Skovsporet's six "
        "buildings and 36 units), a controlled comparison (ViliaSprint2's twin conventional building), and a stated "
        "follow-on pipeline (about 40 additional apartments using two printers, targeting a four-fold reduction in "
        "print time) [S3][S5]. Three indicators hold it back: no audited cost records, no single adopted code path, "
        "and a financing market that is only beginning to normalise [S14][S15].", "body"))

    f.append(H2("4.2 Cost structure: what the printer does and does not price"))
    f.append(P(
        "A printed concrete shell is one component of a dwelling. The table below is an illustrative decomposition of "
        "a simple, single-storey, ground-supported dwelling. It is a model, not a project estimate. It shows why "
        "printer pricing and total housing cost diverge.", "body"))
    f.append(data_table([
        ["Cost element", "Illustrative share of total construction", "Who typically performs it", "3DCP relevance"],
        ["Site preparation, foundations and ground slab", "12-20 per cent", "Conventional civil contractor", "Partly printable at lower levels; otherwise conventional"],
        ["Printed walls, columns and sometimes roof", "20-40 per cent", "3DCP contractor / printer operator", "The printed scope"],
        ["Floors, roof structure and roofing", "10-18 per cent", "Conventional contractor", "Printable in emerging systems; often conventional"],
        ["MEP: drainage, water, electrical, ventilation, heating", "18-28 per cent", "MEP subcontractors", "Not printed; requires penetrations, sleeves and interfaces"],
        ["Insulation, internal finishes, doors, windows, joinery", "18-28 per cent", "Finishers and trades", "Not printed; finish schedule drives cost"],
        ["External works, landscaping, utility connections", "5-12 per cent", "Civil and landscape contractors", "Not printed; site-dependent"],
        ["Design, permits, supervision, insurance, finance, contingency, profit", "15-25 per cent of all-in cost", "Client, designers, lenders, insurers", "May fall slightly with repetition; not eliminated"],
    ], [48 * mm, 42 * mm, 42 * mm, 43 * mm], first_col_bold=True))
    f.append(caption("Table 4.2. Illustrative cost decomposition. Ranges reflect normal residential construction variation; they are not a quote for any project."))

    f.append(H2("4.3 The economics of repetition"))
    f.append(P(
        "The strongest commercial evidence is not a single low price; it is the combination of repetition, a controlled "
        "process and a cost cap. Skovsporet printed 36 apartments across six buildings with the same three-person crew, "
        "and one 275 m2 building in five working days. The buildings were delivered at EUR 1,880 per square metre as "
        "built, excluding design, engineering, utility connections, site and landscaping, and the project came in below "
        "Denmark's statutory maximum budget for subsidised housing [S3][S4]. That is a materially different proposition "
        "from a one-off demonstration: it is a repeatable, regulated, affordable-housing delivery at a constrained public cost.", "body"))
    f.append(P(
        "The counter-argument is scale. A single printer, a single crew and a single mix serve one site. To spread "
        "mobilisation, quality assurance, certification and overheads, the model needs multiple units, a local supply "
        "chain and a print programme long enough to amortise the equipment. ViliaSprint2's follow-on plan of about 40 "
        "apartments with two printers is an attempt to create exactly that condition; Accrington's 46-home scheme is "
        "another [S5][S10]. Until those programmes are complete and audited, the sector's unit costs remain "
        "project-specific.", "body"))

    f.append(H2("4.4 Contract and procurement models"))
    f.append(BULLETS([
        "<b>Design-build with a 3DCP specialist:</b> fastest route, but concentrates design and performance risk in one party; requires clear scope for printed versus conventional work.",
        "<b>Frameworks and framework agreements:</b> useful for repeated affordable housing types; allow mix qualification, certification and crew training to be pre-agreed.",
        "<b>Public procurement with a cost cap:</b> Denmark's subsidised-housing cap creates a hard budget constraint that can favour a method that hits the cap, but it also leaves little room for innovation premium [S3].",
        "<b>Turnkey shell plus separate conventional package:</b> separates the printed scope from MEP and finishes, making comparison easier and reducing the contractor's interface risk.",
        "<b>Performance-based contracts:</b> price outcomes such as moisture performance, dimensional accuracy or maintenance cost, but require a shared measurement standard that the sector does not yet have.",
    ]))
    f.append(PageBreak())


def chapter5():
    f = [H1("5. Cost and economic feasibility")]
    f.append(RULE())
    f.append(P(
        "The commercial case is not that 3DCP is universally cheaper. It is that, for a defined housing type in a "
        "defined market, the printed scope can be delivered with fewer labour hours, less waste and greater geometric "
        "freedom, while the rest of the building remains conventional. Whether that produces a saving depends on the "
        "printed scope's share of total cost, the cost of the machine and crew, the cost of the printed mix, and the "
        "speed of the programme.", "lead"))

    f.append(H2("5.1 Comparison rules"))
    f.append(BULLETS([
        "<b>Same scope.</b> Compare printed scope with the equivalent conventional scope, not the printer price with a whole-building price.",
        "<b>Same basis.</b> State geography, date, contract type, preliminaries, contingency, profit and tax. Most published figures are construction cost, not all-in cost.",
        "<b>Same risk.</b> Include the cost of certification, delays, insurance, financing and defects. A low build cost with high uncertainty is not a low cost.",
        "<b>Same output.</b> Compare a defined dwelling type, floor area, storeys, site constraints and standard of finish.",
        "<b>Audited or clearly labelled.</b> Distinguish audited accounts, government data, company statements and analyst estimates. This report uses the last three where the first is unavailable.",
    ]))

    f.append(H2("5.2 Illustrative unit-cost model"))
    f.append(P(
        "The model uses a 1,076 square foot (100 m2) dwelling. It applies ICON's published Phoenix order pricing of "
        "USD 80 per square foot for an enclosure including foundation and roof [S8] to the printed envelope, and "
        "assumes the printed scope is 30 per cent of total construction cost. The conventional remainder is therefore "
        "derived, not observed. All figures are 2026 US dollars and exclude land, financing, fees and profit unless stated.", "body"))
    f.append(data_table([
        ["Line", "Calculation", "Amount (USD)"],
        ["Printed envelope", "1,076 ft2 x USD 80/ft2", "86,080"],
        ["Implied total construction (printed scope = 30%)", "86,080 / 0.30", "286,933"],
        ["Conventional remainder", "286,933 - 86,080", "200,853"],
        ["Implied all-in construction cost per square foot", "286,933 / 1,076", "266.7"],
        ["Illustrative land, finance, fees and profit at 25 per cent of all-in", "286,933 x 0.25 / 0.75", "95,644"],
        ["Illustrative all-in cost", "286,933 + 95,644", "382,577"],
    ], [85 * mm, 55 * mm, 35 * mm], first_col_bold=False, align_center_cols=[1, 2]))
    f.append(caption("Table 5.1. Illustrative unit-cost build-up. The 30 per cent printed-scope share and the 25 per cent non-construction share are analyst assumptions, not observed data."))

    f.append(H2("5.3 Savings scenarios"))
    f.append(P(
        "The scenarios isolate two levers: the cost of the printed scope and the cost of the conventional remainder. "
        "They do not assume that printing automatically lowers conventional costs. Case 3 adds a 10 per cent "
        "productivity or procurement saving on the conventional remainder, which is a planning assumption, not a "
        "measured result.", "body"))
    f.append(data_table([
        ["Scenario", "Printed-scope change", "Conventional-scope change", "Total construction (USD)", "Saving vs base (USD)", "Saving (%)"],
        ["Base", "—", "—", "286,933", "—", "—"],
        ["Case 1: printed scope 20 per cent cheaper", "-20%", "0%", "269,717", "17,216", "6.0"],
        ["Case 2: printed scope 30 per cent cheaper", "-30%", "0%", "261,109", "25,824", "9.0"],
        ["Case 3: printed scope 30 per cent cheaper; conventional 10 per cent cheaper", "-30%", "-10%", "241,024", "45,909", "16.0"],
        ["Case 4: printed scope 40 per cent cheaper; conventional 10 per cent cheaper", "-40%", "-10%", "232,416", "54,517", "19.0"],
    ], [58 * mm, 25 * mm, 28 * mm, 30 * mm, 27 * mm, 18 * mm], first_col_bold=True, align_center_cols=[1, 2, 3, 4, 5]))
    f.append(caption("Table 5.2. Savings scenarios for a 1,076 ft2 dwelling. Derived from Table 5.1; all inputs are estimates. Figures are rounded."))

    f.append(P(
        "The sensitivity is dominated by the printed-scope share. If the printed scope is only 20 per cent of total "
        "construction, a 30 per cent reduction in its cost saves about 6 per cent of total construction. If it is 40 "
        "per cent, the same reduction saves about 12 per cent. The printer price is therefore not the decisive variable; "
        "the scope that gets printed, and the cost of everything that remains, are.", "body"))
    f.append(data_table([
        ["Printed scope as share of total construction", "30% reduction in printed-scope cost: saving on total construction"],
        ["20%", "About 6%"],
        ["30%", "About 9%"],
        ["40%", "About 12%"],
    ], [95 * mm, 80 * mm], first_col_bold=True, align_center_cols=[1]))
    f.append(caption("Table 5.3. Scope-share sensitivity. Arithmetic: saving share = printed-scope share x 30 per cent."))

    f.append(H2("5.4 Project cost evidence"))
    f.append(data_table([
        ["Project", "Published cost or price", "Basis and exclusions", "Use in this report"],
        ["Skovsporet, Holstebro (2026)", "EUR 1,880/m2 (about USD 205/ft2) as built", "Buildings only; excludes design, engineering, utility connections, site and landscaping; below Denmark's subsidised-housing cap [S3][S4]", "Best evidence of an affordable-housing delivery price; printed scope and conventional scope not separated"],
        ["ViliaSprint2, Bezannes (2026)", "No total price disclosed", "800 m2 shell, 12 apartments; 34 print days vs 50 planned; 3 vs 6 operators; 10% to 5% waste; about 10% concrete saving [S5]", "Schedule, labour, waste and geometry evidence; no unit-cost conclusion"],
        ["Accrington, UK (planned)", "GBP 6 million for 46 homes (about GBP 130,000 per home)", "Development budget; projected 25% cost reduction versus comparable construction; includes community centre and training hub [S10][S11]", "Order-of-magnitude affordable-housing budget; not a completed-cost audit"],
        ["ICON Genesis, Austin (2018)", "About USD 10,000 for the printed portion of a 350 ft2 home", "Printed portion only; roof and other works conventional; 2018 price [S7]", "Early demonstration; not comparable to modern delivery costs"],
        ["ICON Phoenix (2024 order pricing)", "USD 25/ft2 walls; USD 80/ft2 including foundation and roof", "Printer scope only; excludes MEP, finishes, land and soft costs; company order pricing [S8]", "Current scope-based price for the printed envelope"],
        ["Dubai Office of the Future (2016)", "About USD 140,000 for a 250 m2 single-storey office", "Government statement; 17 days print; about 50% labour cost reduction claimed; office, not housing [S13]", "Historical scale and schedule benchmark; not a housing cost"],
    ], [35 * mm, 38 * mm, 62 * mm, 40 * mm], first_col_bold=True))
    f.append(caption("Table 5.4. Published cost evidence. None is an audited construction cost audit; Table 1.2 grades the source type."))

    f.append(H2("5.5 Total cost of ownership"))
    f.append(P(
        "Purchase price is not the whole cost. For affordable housing, the recurring costs that matter are operations "
        "and maintenance, insurance, utilities, repairs, common-area costs and the cost of capital. Printed concrete "
        "may affect some of these: less material waste during construction, fewer labour hours, and potentially better "
        "durability or moisture performance. It may also affect them negatively if repair requires specialist "
        "equipment, if finishes cannot be easily accessed, or if insurers price the limited loss history as a risk.", "body"))
    f.append(P(
        "The report does not have the data to produce a reliable 50-year TCO for any project. An illustrative calculation "
        "shows the order of magnitude: if Case 3 delivers a USD 45,909 construction saving on the model dwelling, and "
        "printed walls reduce maintenance by USD 500 per year for 50 years, the undiscounted saving is USD 70,909. "
        "Discounted at 4 per cent, the annuity factor for 50 years is about 21.5, giving a present value of about "
        "USD 20,600 for the maintenance component plus USD 45,909 if the construction saving is realised at completion. "
        "These are planning figures, not a property valuation.", "body"))
    f.append(P(
        "The more important TCO issue is residual value and financeability. A buyer or lender needs to believe the home "
        "can be sold or refinanced in a normal market. That depends on comparables, insurance, inspection familiarity "
        "and repairability more than on the printing method itself [S14][S15].", "body"))

    f.append(H2("5.6 Economic feasibility conclusion"))
    f.append(BULLETS([
        "<b>Feasible in narrow cases:</b> repetitive, ground-supported, single- or low-storey housing where the printed scope is a large share of construction and a cost cap or speed premium justifies the premium.",
        "<b>Not yet feasible as a general claim:</b> "complex" multi-storey design, high-end finishes, sites with difficult access, and markets without a clear code or insurance path.",
        "<b>The binding economics are soft costs and scope discipline:</b> design, certification, procurement, finance and the conventional package can exceed the printed-scope saving.",
        "<b>Scale is a precondition:</b> one-off projects cannot amortise certification and mobilisation; serial production of the same type is required.",
    ]))
    f.append(PageBreak())


def chapter6():
    f = [H1("6. Permitting, code and regulatory pathways")]
    f.append(RULE())
    f.append(P(
        "Permitting is often described as a paperwork problem. In practice it is a design and risk-allocation problem. "
        "The building official must be satisfied that a novel structural system is safe, durable and maintainable, using "
        "a code path, a standards basis and a review process that the local authority can defend. Where that path does "
        "not exist, the project is delayed or the printed element is limited to a non-structural or tightly bounded scope.", "lead"))

    f.append(H2("6.1 Why permitting is a bottleneck"))
    f.append(BULLETS([
        "<b>No single adopted code provision.</b> The United States is developing ICC 1150 and ACI 564/ITG-12 provisions, but as of the standards review these were not a complete national code path for residential additively constructed walls. Local officials retain approval authority [S17][S18].",
        "<b>Structural design basis.</b> The printed shell must be analysed for its actual layer orientation, early-age behaviour, load introduction and connections to foundations, floors and roofs. Conventional analysis assumptions may not apply.",
        "<b>Inspection sequencing.</b> The shell is often inspected before MEP and finishes. If the printed element is incomplete or the mix is not qualified, later trades may be blocked. Sequencing and hold points must be planned.",
        "<b>Material qualification.</b> Each mix may need trial batching, testing and approval. A change of cement, aggregate or admixture can invalidate a prior approval.",
        "<b>Fire, energy and acoustic performance.</b> Printed geometry and added insulation affect fire stopping, thermal bridging and acoustic separation. Codes apply these requirements regardless of construction method.",
        "<b>Site and logistics.</b> The printer, pump, power, concrete supply and crew need access, laydown and commissioning. Planning permission or site consents may cover the building but not the temporary plant.",
    ]))

    f.append(H2("6.2 Jurisdiction comparison"))
    f.append(data_table([
        ["Jurisdiction", "Code / permit route", "What was demonstrated", "Practical constraint"],
        ["United States", "International Code Council / International Residential Code; ICC 1150 under development; ACI 564 and ITG-12 working toward ACI 332 and IRC provisions; local authority approval", "Genesis, Austin (2018), first permitted US 3D-printed home; Phoenix order pricing (2024); Wolf Ranch development", "No comprehensive national additive-wall code; local AHJ familiarity and appraisal practice vary; printed scope is usually walls with conventional roof and MEP [S7][S8][S17][S18]"],
        ["France", "National building permit; RE2020 energy and environmental requirements; local urban planning consent", "ViliaSprint2, Bezannes: 800 m2, 12 social housing units, on-site full-structure print, twin conventional building; RE2020 2025 targets and about 60 per cent energy self-sufficiency", "Building permit and inspection process still conventional; contractor and designer coordination is critical; follow-on project not yet built [S5]"],
        ["Denmark", "Building permit and statutory cost cap for subsidised housing; public housing procurement", "Skovsporet, Holstebro: 36 student units, 1,650 m2, six buildings, below the statutory cost cap; EUR 1,880/m2 as built", "Cost cap is tight and excludes design, engineering, utility connections, site and landscaping; public procurement and land assembly dominate [S3][S4]"],
        ["Ireland", "Building regulations and local authority building control; social housing procurement", "Dundalk, Grange Close: three social homes, about 1,184 ft2 each; reported first social housing project compliant with ISO/ASTM 52939:2023; 35% faster than traditional methods", "ISO compliance is a qualification milestone, not a full building code; cost and financing data limited [S12]"],
        ["Japan", "Building Standard Law; seismic design requirements; local confirmation", "O House, Kurihara: 50 m2 two-storey reinforced concrete house; government approval; 39 m3 of material; 7 m height", "Timber dominates; seismic and fire requirements are stringent; one project does not establish a production path [S6]"],
    ], [24 * mm, 45 * mm, 55 * mm, 51 * mm], first_col_bold=True))
    f.append(caption("Table 6.1. Jurisdictional comparison. Code status is as of the sources cited and may change; local practice varies within every jurisdiction."))

    f.append(H2("6.3 The permit path in practice"))
    f.append(P(
        "A credible 3DCP permit package usually contains: a code-compliant structural design and calculation; a mix "
        "design with fresh and hardened test results; a trial-print or mock-up plan; a construction sequence showing "
        "inspection hold points; a geotechnical and foundation design; MEP interfaces; a fire and energy strategy; "
        "and a quality assurance plan. The exact package is jurisdiction-specific. The common failure mode is to treat "
        "the printed shell as a self-sufficient building when it is one component of a conventional structural and "
        "service system.", "body"))
    f.append(P(
        "Projects that have progressed furthest tended to do one or more of the following: use an established concrete "
        "producer's printed mix; engage the building official early; build a comparison or mock-up; limit the printed "
        "scope to walls or a shell; and integrate the printed element with conventional slabs, frames and roofs [S5][S6][S12]. "
        "These are project-management practices as much as technical ones.", "body"))

    f.append(H2("6.4 Bottleneck ranking"))
    f.append(data_table([
        ["Bottleneck", "Likelihood of delay", "Impact", "Why", "Mitigation"],
        ["No adopted code path / official unfamiliarity", "High", "High", "Reviewer must rely on engineer's judgement and standards; no pre-approved detail", "Early engagement; third-party review; code-equivalent analysis; mock-up; written technical basis"],
        ["Mix qualification and material variability", "Medium-high", "Medium-high", "Fresh and hardened properties vary with supply, weather and batching", "Qualify locally; trial prints; retain producer; test per project; acceptance criteria"],
        ["Structural connection design", "Medium", "High", "Interfaces to foundations, slabs and roofs are conventional but must be coordinated with printed geometry", "Design the whole structure, not the shell alone; standard connection details; testing"],
        ["Inspection sequencing and hold points", "Medium", "Medium", "Shell must be inspected before subsequent trades; delays compound", "Pre-agreed sequence; digital as-built; hold-point permits"],
        ["Fire, energy and acoustic compliance", "Medium", "Medium-high", "Printed geometry and insulation need design attention", "Integrate performance design early; test assemblies; code consultant"],
        ["Site logistics and temporary consents", "Medium", "Medium", "Printer, pump, power, concrete and laydown require space and permissions", "Site feasibility study; early utility and access agreement; mobile plant plan"],
    ], [40 * mm, 26 * mm, 22 * mm, 45 * mm, 42 * mm], first_col_bold=True))
    f.append(caption("Table 6.2. Permit and regulatory bottleneck ranking. Ratings are analyst judgements based on the project and standards evidence in this review."))
    f.append(PageBreak())


def chapter7():
    f = [H1("7. Insurance, financing and risk transfer")]
    f.append(RULE())
    f.append(P(
        "A house is not just a building; it is collateral, a risk-bearing asset and a sale item. Financing and insurance "
        "convert construction into a mortgageable, insurable asset. 3DCP's progress depends as much on those systems as "
        "on the printer. The good news is that the barriers are understood and addressable. The bad news is that they "
        "require time, data and standardisation.", "lead"))

    f.append(H2("7.1 Lending and appraisal"))
    f.append(P(
        "Lenders underwrite the borrower, the property, the loan and the secondary-market risk. For a 3DCP home, the "
        "unusual features are the limited comparable sales, the unfamiliar construction method, the split between "
        "printed and conventional scope, and the questions of durability, repairability and insurance. In 2026, "
        "Wells Fargo announced itself as a preferred lender for ICON homes, offering 30-year mortgages and a 50 basis "
        "point interest-rate incentive. The announcement is significant because a national lender's participation can "
        "prompt appraisers, insurers and investors to develop processes [S14][S15].", "body"))
    f.append(BULLETS([
        "<b>Appraisal:</b> sales-comparison is the default. Without enough sold pairs of similar 3DCP homes, the appraiser may use cost or income approaches, which can produce a value that does not match the market.",
        "<b>Comparables:</b> a single project cannot establish a market. A programme of repeated, similar units with disclosed specifications creates the data set.",
        "<b>Condition and inspection:</b> lenders and insurers need evidence of structural adequacy, moisture control, roof and envelope performance, and maintenance access.",
        "<b>Loan performance:</b> early repayment, default and loss-given-default data are absent. A preferred-lender agreement does not by itself create a deep secondary-market buyer pool.",
        "<b>Documentation:</b> clear scope drawings, material certificates, test reports, warranties and as-built records reduce appraisal and underwriting friction.",
    ]))

    f.append(H2("7.2 Insurance"))
    f.append(P(
        "Insurers price based on loss history, replacement cost, repairability and exposure. 3DCP has little claims "
        "history. That does not mean it is uninsurable; it means the first policies may be priced conservatively, "
        "written on surplus lines, or limited to specific scopes. The American Property Casualty Insurance Association "
        "has noted that the industry will want to see how these homes perform over time and under different environmental "
        "conditions before becoming more comfortable, and that standards and proof of compliance will speed that process [S14].", "body"))
    f.append(data_table([
        ["Insurance line", "What the insurer needs", "3DCP issue", "Practical path"],
        ["Builders' / construction all-risk", "Defined works, subcontractors, plant, temporary works, design risk", "Novel material and process; equipment breakdown; third-party damage", "Project-specific schedule; named perils; subcontractor controls; inspection milestones"],
        ["Homeowners / property", "Fire, wind, flood, liability, replacement cost, code upgrade", "Limited loss history; repairability; unfamiliar assembly", "Start with standard policy where available; document performance; consider parametric or specialist products"],
        ["Liability / professional", "Design, construction and operational liability", "Clear allocation between designer, printer contractor and trades", "Contractual indemnities; professional indemnity; certificates of insurance"],
        ["Machine / equipment", "Printer, pump, aggregate plant, spare parts", "High-value, custom equipment; long lead times", "Manufacturer cover; site insurance; spare-parts plan"],
        ["Environmental / contamination", "Soil, groundwater, dust, noise", "Concrete mixing and site activities", "Site permits; environmental management plan"],
    ], [32 * mm, 42 * mm, 45 * mm, 56 * mm], first_col_bold=True))
    f.append(caption("Table 7.1. Insurance considerations by line. This is a risk-screening summary, not insurance advice or a quotation."))

    f.append(H2("7.3 Risk transfer and contractual protections"))
    f.append(BULLETS([
        "<b>Define the printed scope precisely:</b> geometry, mix, reinforcement, tolerances, finishes, interfaces and exclusions.",
        "<b>Allocate performance risk:</b> structural adequacy, durability, watertightness, fire performance and maintenance. Use warranties, guarantees and retention where the evidence supports them.",
        "<b>Require testing and traceability:</b> mix batches, test results, equipment calibration and as-built records.",
        "<b>Plan for repair:</b> identify access routes, drilling/cutting methods and spare components. A printed wall that cannot be repaired may be a long-term liability.",
        "<b>Use a phased risk transfer:</b> the 3DCP contractor may carry process risk during printing; the main contractor carries construction and completion risk; the owner carries performance and asset risk.",
    ]))

    f.append(H2("7.4 Financing barriers and mitigations"))
    f.append(data_table([
        ["Barrier", "Why it matters", "Mitigation", "Evidence / owner"],
        ["No comparable sales", "Appraisal and valuation uncertainty", "Programme of repeated units; disclosed specifications; broker and appraiser engagement", "Lender / appraiser; S14"],
        ["Insurance unavailability or high premium", "Financing and resale condition", "Standard policy where possible; specialist insurer; performance data; documented repairs", "Insurer / broker; S14"],
        ["Code path uncertainty", "Delay and cost overrun", "Early authority engagement; third-party review; mock-up; code-equivalent design", "Authority / designer; S17"],
        ["Limited loss history", "Conservative pricing and underwriting", "Instrument and monitor a reference project; publish performance data; use phased coverage", "Insurer / project team; S14"],
        ["Equipment and supply chain risk", "Schedule and cost", "Local material supply; service agreement; spare parts; contingency", "3DCP contractor; S3"],
        ["Thin resale market", "Buyer and lender reluctance", "Standardised design; visible quality; consumer education; lease-to-own or shared-equity products where appropriate", "Developer / lender; S14"],
    ], [35 * mm, 38 * mm, 55 * mm, 47 * mm], first_col_bold=True))
    f.append(caption("Table 7.2. Financing barriers, mitigations and evidence owners. This table is a planning aid, not a lender's credit assessment."))

    f.append(H2("7.5 What would change the finance picture"))
    f.append(BULLETS([
        "A standard, code-referenced structural and material specification that multiple lenders and insurers can accept without project-specific negotiation.",
        "A minimum dataset of at least several completed, similar homes with disclosed cost, inspection, insurance and performance data.",
        "Standard appraisal guidance for 3DCP housing, including when cost or income approaches are appropriate.",
        "Insurance products with defined warranties, maintenance obligations and claims procedures, rather than case-by-case surplus-lines cover.",
        "Public or green lending priorities that reward lower embodied carbon and labour productivity, provided affordability and durability are maintained.",
    ]))
    f.append(PageBreak())