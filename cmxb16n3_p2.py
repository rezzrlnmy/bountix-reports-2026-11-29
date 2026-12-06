# -*- coding: utf-8 -*-
"""Report body, part 2: cost structures, economic feasibility, regulation and insurance."""

from reportlab.platypus import Spacer, PageBreak
from cmxb16n3_lib import (S, P, B, src, data_table, table_caption, callout, note_box,
                         story_header, HRule)


def part2():
    f = []

    # ------------------------------------------------------------------ 4 costs
    f += story_header(
        "4. Cost structures: where the money goes and what printing changes",
        "3D printing is best understood as a substitution for formwork, labour and waste in wall construction. "
        "It is not a substitution for the whole building.",
    )

    f.append(P(
        "<b>4.1 The cost architecture of an affordable house.</b> A housing unit has many cost components. "
        "Land and site acquisition are usually the largest in high-demand markets but vary enormously. For a "
        "new build on a serviced plot, construction is typically the dominant controllable cost. World Bank "
        "construction-survey data for residential buildings show materials at roughly 50-75% of value, labour at "
        "roughly 20-40%, and equipment at roughly 5-20%, with the material share rising in lower-income settings "
        "(about 72.5-77.5%) and the labour share falling (about 20%). That distribution has two consequences. "
        "First, cost-reduction strategies that target labour alone have a limited ceiling where labour is already "
        "a small share. Second, material price and material quantity are the main levers, which is why printed "
        "concrete volume, mix choice and wall geometry matter more than printer speed.",
    ))

    f.append(P(
        "<b>4.2 What additive construction substitutes.</b> Conventional wall construction often requires formwork, "
        "shuttering, falsework, bracing, stripping, curing and a masonry or concrete labour crew. Printing replaces "
        "much of that with a pump, nozzle, printer, supervision and a mix that must be produced and transported. "
        "The substitution is partial: foundations, floors, roofs, services, finishes, doors, windows and fittings "
        "usually remain conventional. Printing can also reduce waste from formwork and cut-off offcuts, and can "
        "produce geometries (curves, hollow cores, integrated channels) that would otherwise cost a formwork premium. "
        "Those benefits are real but project-specific. They are largest where formwork is complex or labour is "
        "expensive, and smallest where boxes are simple and labour is cheap.",
    ))

    f.append(P(
        "<b>4.3 A project-cost evidence table.</b> The table below converts the qualitative cases into comparable "
        "unit-cost evidence where the source permits. It is deliberately conservative about inference: a cost per "
        "square metre is only comparable when the scope, date and currency basis are known.",
    ))

    f.append(data_table(
        ["Case", "Reported figure", "Implied unit cost", "Scope and comparability"],
        [
            ["Holstebro, Denmark (36 units)", "EUR 1,880/m2 delivered as built", "About EUR 1,880/m2 (about USD 2,050/m2 at an illustrative rate)", "Excludes design, engineering, utility connections, site and landscaping. Public/social student housing; complex curved walls that formwork would make costly."],
            ["Kilifi, Kenya (14Trees)", "About KSh 40,000/m2 production cost", "About KSh 40,000/m2", "Described as equal to conventional construction. Local market, local labour and cement supply; scope not itemised."],
            ["India (Tvasta, 600 sq ft)", "About INR 5-5.5 lakh", "About INR 830-920/sq ft (about USD 10-11/sq ft at an illustrative rate)", "Vendor claim for a small pilot; likely excludes land, foundations, roof, services and permits. Not comparable to a full delivered unit cost."],
            ["Austin, Texas (ICON, listing)", "USD 469,990-578,990 for printed homes", "About USD 393-484/sq ft", "Sale price, not construction cost. Includes developer margin, land/ lot contribution and full finish; comparable nearby homes listed at about USD 258/sq ft in one Georgetown report."],
            ["Georgetown, Texas (ICON/Lennar)", "USD 224/sq ft printed versus USD 258/sq ft comparable", "13% lower list price", "Available listing prices in the same market; lot premium, design and finish may differ. Not a construction-cost audit."],
            ["Jordan (Ras Alain study)", "8,872.5 JD printed versus 26,287 JD conventional on reduced scope", "65% lower concrete material cost", "Material-only comparison; excludes cladding and insulation; single building; not total construction cost."],
            ["El Salvador (ICON/New Story, 2018)", "USD 10,000 prototype; USD 4,000 target per home", "About USD 300/m2 prototype; target about USD 120/m2", "Prototype and future target, not delivered cost. The target was not achieved as a delivered community."],
        ],
        [1.25, 1.55, 1.55, 2.1],
    ))
    f.append(table_caption("Table 6. Unit-cost evidence from named projects and studies. Illustrative currency conversions are author calculations at approximate 2026 rates and are used only to show order of magnitude. Full citations in Annex A."))

    f.append(P(
        "<b>4.4 The central cost insight.</b> The reported cost gap is not a property of the technology; it is a "
        "property of the cost structure being displaced. If conventional wall work is dominated by formwork and "
        "skilled labour, printing has a large value. If wall work is already a small, cheap, labour-intensive "
        "component, printing can be at parity or more expensive. The World Bank mix data imply that in "
        "lower-income settings materials are the larger share and labour is about a fifth to a quarter, so the "
        "labour-substitution case is structurally weaker even though construction labour may be scarce in "
        "absolute terms. A programme that assumes a 20-30% saving everywhere is therefore mis-specified.",
    ))


    # ------------------------------------------------------------------ 4.5 model
    f.append(P(
        "<b>4.5 Illustrative unit-cost model.</b> The model below is an author construction, not a quote. It uses "
        "one representative unit: 111 m2 gross floor area (about 1,195 sq ft), single storey, 180 m2 of external "
        "wall area, 0.22 m wall thickness and about 39.6 m3 of printed concrete. Wall work is assumed to be 35% "
        "of conventional construction cost. The printed wall cost is material volume at a stated concrete price "
        "plus a machine, supervision and logistics allowance. Conventional wall cost is 180 m2 at a stated rate. "
        "All rates are analyst assumptions calibrated to the public evidence, not audited project costs.",
    ))

    # Model parameters (kept here so the table is reproducible).
    wall_area = 180.0          # m2
    thickness = 0.22           # m
    volume = wall_area * thickness
    concrete_price = 150.0     # USD/m3, low end of public range
    machine_allowance = 3000.0 # USD per unit, assumption
    printed_material = volume * concrete_price
    printed_wall = printed_material + machine_allowance
    wall_share = 0.35

    tiers = [
        # label, conventional total, conventional wall rate
        ("Low-income emerging market", 24000, 45),
        ("Middle-income emerging market", 60000, 90),
        ("High-income market", 140000, 180),
    ]
    rows = []
    for label, total, wall_rate in tiers:
        conv_walls = wall_area * wall_rate
        conv_total = total
        printed_total = conv_total - conv_walls + printed_wall
        rows.append([
            label,
            f"USD {conv_total:,.0f}",
            f"USD {conv_walls:,.0f} ({conv_walls/conv_total:.0%})",
            f"USD {printed_wall:,.0f}",
            f"USD {printed_total:,.0f}",
            f"{(printed_total/conv_total - 1):+.1%}",
        ])

    f.append(P(
        "<b>Model result.</b> With standard concrete at USD 150/m3 and a USD 3,000 machine allowance, the printed "
        "wall is cost-competitive with conventional wall work in the high-income case and roughly parity in the "
        "low-income case. The overall saving is small in low-income markets and reaches about 20-30% in middle- and "
        "high-income markets, which is consistent with the vendor range but not proof of it. The model excludes "
        "land, design, permitting, financing, insurance and residual value; including those would compress the "
        "percentage saving further in low-income markets and could change the ranking.",
        style="body",
    ))

    f.append(data_table(
        ["Market tier", "Conventional total", "Conventional wall work (35% assumed share)", "Printed wall cost", "Printed total (model)", "Change vs conventional"],
        rows,
        [1.45, 0.95, 1.55, 1.0, 1.2, 1.1],
    ))
    f.append(table_caption("Table 7. Author unit-cost model for a 111 m2 unit. Inputs: 180 m2 wall area, 0.22 m thickness, 39.6 m3 concrete at USD 150/m3, USD 3,000 machine/supervision allowance, wall work at 35% of conventional cost. Model output, not a project quote."))

    f.append(P(
        "<b>4.6 Sensitivity to the material route.</b> The single largest swing is the concrete price. Using the "
        "same 39.6 m3, standard concrete at USD 150/m3 costs about USD 5,940; a proprietary mortar at "
        "USD 1,100/m3 costs about USD 43,560. The difference is about USD 37,600 per unit, which is larger than "
        "the entire assumed saving in the middle-income case. This explains why proprietary systems can struggle "
        "to compete outside niche geometries, and why local material supply and mix development are strategic "
        "capabilities rather than procurement details.",
    ))

    f.append(data_table(
        ["Material route (39.6 m3)", "Material cost", "Printed wall cost with USD 3,000 allowance", "Change vs USD 150/m3 route"],
        [
            ["Standard concrete at USD 150/m3", f"USD {printed_material:,.0f}", f"USD {printed_wall:,.0f}", "Base case"],
            ["Mid-range concrete at USD 400/m3", f"USD {volume*400:,.0f}", f"USD {volume*400+3000:,.0f}", f"USD {volume*250:,.0f} higher"],
            ["Proprietary mortar at USD 1,100/m3", f"USD {volume*1100:,.0f}", f"USD {volume*1100+3000:,.0f}", f"USD {volume*950:,.0f} higher"],
        ],
        [2.35, 1.2, 2.15, 1.55],
    ))
    f.append(table_caption("Table 8. Sensitivity to concrete/mortar price. Public range cited by COBOD: about USD 100-200/m3 for conventional concrete versus USD 900-1,300/m3 for proprietary mortar. Model output."))


    # ------------------------------------------------------------------ 5 economics
    f += story_header(
        "5. Economic feasibility against conventional methods",
        "The plausible case is a modest, project-dependent saving on wall construction, plus schedule and design-"
        "flexibility benefits that are difficult to quantify and easy to overstate.",
    )

    f.append(P(
        "<b>5.1 What a fair comparison must include.</b> A defensible comparison compares all-in cost per habitable "
        "unit, over the same scope and service life, including: land or site contribution; site preparation and "
        "foundations; structure (printed and conventional); envelope and roof; services; finishes; external works; "
        "design, engineering and certification; permitting and inspection; construction management; insurance; "
        "finance and contingency; and residual or end-of-life costs. Most published comparisons stop at wall or "
        "material cost. That is the single biggest reason the evidence looks more favourable than delivery.",
    ))

    f.append(P(
        "<b>5.2 Decomposing the 10-30% claim.</b> If a vendor reports a 20% saving, the saving is the sum of "
        "several effects: formwork elimination (often the largest); labour productivity on walls; reduced waste; "
        "faster cycle time and lower financing carry; design flexibility that avoids a formwork premium; and "
        "possibly reduced scaffolding and site labour. It is also net of added costs: machine transport and "
        "set-up, mix development and testing, additional supervision, quality assurance, certification, "
        "maintenance, and any lost productivity from hybrid interfaces. A 20% gross saving can become a 5% net "
        "saving once these are included. The difference is not a reason to reject the technology; it is a reason "
        "to require a scope-matched budget.",
    ))

    f.append(P(
        "<b>5.3 Hidden costs that rarely appear in case studies.</b> The printer is not the only capital item. "
        "A project may need a pump, aggregates storage, batching or mix plant, curing area, a generator or grid "
        "connection, a crane or lift, a secure site, and a trained operator and technician. The mix may need "
        "trial batches and adjustments for local aggregate, humidity and temperature. The design may need a "
        "structural engineer experienced with interlayer behaviour, and the contractor may need a certification "
        "route through a qualified organisation. If the first project requires bespoke engineering, the learning "
        "curve is steep and the unit cost is high. The second and third projects usually look better; that is the "
        "portfolio argument, but it requires a portfolio.",
    ))

    f.append(P(
        "<b>5.4 Schedule and financing carry.</b> Construction time is only one part of project time. Design, "
        "approvals, procurement and financing often dominate the schedule, and printing can add design constraints "
        "(the printer geometry, the mix and the build sequence must be coordinated early). A two-week saving on "
        "walls is worth little if approval takes six months and the loan funds are released against milestones. "
        "The economic case is strongest where printing shortens the critical path and where the site is otherwise "
        "ready. It is weakest where the project is design-led or approval-led. For affordable housing, the "
        "financing cost of delay can exceed the construction saving.",
    ))

    f.append(P(
        "<b>5.5 Machine economics and break-even utilisation.</b> The printer is a fixed-cost asset. A simple "
        "break-even illustration: if a machine costs USD 500,000, is depreciated over seven years and has "
        "USD 30,000 of annual maintenance and operating cost, annual fixed cost is about USD 130,000. If each "
        "printed unit saves USD 15,000 against conventional, the machine needs about nine prints per year to "
        "break even; if the saving is only USD 2,000, it needs about 65. These are illustrative figures, but "
        "the logic is robust: low utilisation destroys the business case even when the per-unit saving is real.",
    ))

    f.append(data_table(
        ["Assumed saving per unit", "Annual fixed cost", "Break-even prints per year", "Prints per month"],
        [
            ["USD 30,000", "USD 130,000", "5", "0.4"],
            ["USD 15,000", "USD 130,000", "9", "0.7"],
            ["USD 5,000", "USD 130,000", "26", "2.2"],
            ["USD 2,000", "USD 130,000", "65", "5.4"],
        ],
        [1.9, 1.7, 2.0, 1.5],
    ))
    f.append(table_caption("Table 9. Break-even utilisation illustration. Machine cost USD 500,000 over seven years plus USD 30,000 annual maintenance/operating. Author model; values are illustrative."))

    f.append(P(
        "<b>5.6 Lifecycle and non-cost value.</b> A full economic case includes lifecycle cost. Printed concrete "
        "may offer thermal mass, reduced formwork waste and design freedom; it may also offer poorer repairability "
        "and uncertain durability. Energy operating costs depend on the building envelope and services, not on "
        "the printing method alone. Carbon depends on the cement mix, transport distance and grid intensity; a "
        "low-carbon mix can offset some of the benefit of less formwork, while a long-distance proprietary mortar "
        "can increase it. The report does not assign a single carbon figure because credible project-level data "
        "are not available in the public sources reviewed. This is a material gap for procurement decisions that "
        "promise sustainability outcomes.",
    ))

    f.append(P(
        "<b>5.7 Conclusion on economics.</b> The evidence supports a conditional economic case: printing can be "
        "cost-competitive or modestly cheaper for repetitive, low-rise, formwork-intensive wall construction in "
        "higher-cost labour markets or complex geometries, at scale and with a certified delivery model. It does "
        "not support a general claim of large savings, particularly in low-cost, labour-abundant settings or in "
        "small, one-off projects. The most defensible planning assumption is a saving on the wall/structure scope "
        "of 0-30%, with a central case around 10-20% after all-in costs, and a requirement to test it on the "
        "actual programme.",
    ))


    # ------------------------------------------------------------------ 6 regulation
    f += story_header(
        "6. Regulatory, permitting and insurance barriers",
        "Approval is project-specific, slow and often the largest single schedule risk. Insurance follows evidence, "
        "and the evidence base is still thin.",
    )

    f.append(P(
        "<b>6.1 The approval chain.</b> A printed home must satisfy the same high-level requirements as any "
        "building: structural safety, fire, health and sanitation, energy, accessibility, foundations and site "
        "safety. The novelty is in the evidence used to demonstrate compliance. Conventional construction benefits "
        "from decades of standardised details and codes. Printed construction may require project-specific testing, "
        "a structural calculation that accounts for interlayer behaviour, material certification, and an approval "
        "route that the local authority understands. In many jurisdictions, the default route is alternative "
        "materials, design and methods, which places the burden on the applicant and can extend time. The risk is "
        "not that the building is unsafe; it is that the approval process is unpredictable.",
    ))

    f.append(P(
        "<b>6.2 Jurisdictional practice.</b> The table distinguishes policy targets, code provisions and actual "
        "approval practice. A target is not a standard, and a standard is not a permit.",
    ))

    f.append(data_table(
        ["Jurisdiction / instrument", "What it provides", "What it does not provide", "Implication"],
        [
            ["Dubai, UAE: Decree No. 24 of 2021 and the Dubai 3D Printing Strategy", "A legal and policy framework; a target of at least 25% of buildings to use 3D printing by 2030; a pathway for integrating printed construction.", "A single universal technical standard or a guarantee of fast approval for every project.", "Useful for procurement and market signal. Projects still need material, structural and fire approval."],
            ["United States: International Residential Code Appendix AW, referencing UL 3401", "A code-based route for 3D-printed walls through a certified organisation and building-official approval; UL 3041 supports qualification/reporting for custom specifications.", "Automatic approval; adoption by every local authority; a full national standard for all printed elements.", "Adoption varies by state and municipality. Early projects may still need alternative-means review."],
            ["United States: IBC alternative materials provision (Section 104.11) and acceptance criterion AC509 for 3D-printed concrete walls", "A route to demonstrate equivalence to the code intent through a qualified submittal.", "Presumption of compliance; a universal design allowables table.", "Useful, but submittal cost and time fall on the project."],
            ["India: BMTPC performance appraisal for technology; local municipal/panchayat building permissions; national building code", "Technology appraisal and a local approval process; Tvasta reports a BMTPC performance appraisal certificate.", "A national 3D-printing code or standardised approval pathway for all projects.", "Approval is local and project-specific; design and materials still need local compliance."],
            ["Kenya: county building control and national building standards", "Permit and inspection requirements; an active affordable-housing pipeline.", "A dedicated printed-construction standard with field data.", "The 14Trees case describes cost parity, not a regulatory exemption."],
            ["Germany: state building codes and public funding conditions; Lünen social housing", "A permitted public residential project; engineering and code review.", "A uniform federal printed-wall code.", "Public funding can absorb demonstration risk but not certification cost."],
            ["Denmark: municipal building permission and the Holstebro project", "A permitted publicly funded residential project with design and engineering review.", "A national printed-construction code beyond general building law.", "The first publicly funded project in Europe shows feasibility, not a scalable approval template."],
        ],
        [1.6, 1.7, 1.5, 1.55],
    ))
    f.append(table_caption("Table 10. Regulatory landscape by jurisdiction. Legal descriptions are summaries for decision support, not legal advice; instruments change and local practice varies. Annex A lists sources."))

    f.append(P(
        "<b>6.3 Insurance and risk transfer.</b> Insurers price what they can observe. The printed-construction "
        "category lacks a long loss history, so underwriters may rely on analogues from masonry, precast or "
        "manufactured construction, or may decline or exclude specific perils. Common issues include: defective "
        "work and material defects; design professional liability; builders' risk during printing and curing; "
        "third-party injury; equipment breakdown; cyber risk (file corruption or a hack could stop or spoil a "
        "print); and environmental or noise exposure. Policies often exclude defective work, cyber and "
        "environmental damage unless endorsed. A lender may require a builder's risk policy, a warranty and "
        "inspection regime. The absence of standard policy wordings makes coverage negotiable and project-specific, "
        "which adds cost and delay.",
    ))

    f.append(P(
        "<b>6.4 Lending and financing.</b> Construction finance depends on appraisals, guarantees, insurance and "
        "an enforceable contract. A novel construction method can complicate appraisals because the value is not "
        "easily compared with completed comparables. In the United States, a major mortgage provider announced "
        "support for mortgages on printed homes in 2025, a meaningful signal. But a single lender's participation "
        "does not create a secondary-market standard, and it may be limited by geography, loan size or borrower "
        "profile. For affordable housing, grants, subsidies and public land can de-risk the early market, but they "
        "can also mask a cost disadvantage that will reappear at scale.",
    ))

    f.append(P(
        "<b>6.5 Contracting and liability.</b> The shift from site labour to machine operation changes the risk "
        "allocation. A traditional contract may treat the contractor as responsible for workmanship; a printed "
        "project may involve a printer owner, a mix supplier, a designer, a machine operator and a general "
        "contractor. If a print fails, whose liability applies? The contract must address machine ownership and "
        "maintenance, mix specification and testing, acceptance criteria, cure and storage, remedy of defects, "
        "and the treatment of rework. Prefabrication can shift risk from field construction to product liability, "
        "which is not automatically better for an affordable-housing programme with limited bargaining power. "
        "Clear interfaces and independent testing are cheaper than litigation.",
    ))

    f.append(P(
        "<b>6.6 A practical approval and insurance checklist.</b> Before committing to a printed housing programme, "
        "a developer should obtain: a written pre-application discussion with the building authority; a code "
        "analysis identifying the approval route; material test reports and a mix-design qualification plan; a "
        "structural design that addresses interlayer behaviour and load paths; a fire and energy assessment; an "
        "insurance indication from at least two markets; a lender appetite memo; a contract that allocates machine, "
        "mix and workmanship risk; and a pilot with independent verification. If any of these cannot be obtained, "
        "the project should be re-scoped or the technology should not be used for that delivery model.",
    ))


    return f