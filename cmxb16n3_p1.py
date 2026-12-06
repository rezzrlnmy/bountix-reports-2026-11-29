# -*- coding: utf-8 -*-
"""Report body, part 1: contents, executive summary, context, commercial landscape, materials."""

from reportlab.platypus import Spacer, PageBreak, KeepTogether, Table, TableStyle, NextPageTemplate
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.units import mm
from cmxb16n3_lib import (S, P, B, src, data_table, table_caption, callout, note_box,
                         story_header, HRule)


def contents_block():
    f = [Spacer(1, 2), P("Contents", "h1"), HRule(), Spacer(1, 4)]
    toc = TableOfContents()
    toc.levelStyles = [S["toc0"]]
    f.append(toc)
    f.append(Spacer(1, 8))
    f.append(note_box(
        "<b>How to read this report.</b> The evidence base is deliberately narrow: named public sources only, "
        "with figures attributed in the text and consolidated in Annex A. Figures taken directly from a source "
        "are labelled by that source. Figures built by the author from those inputs are labelled <b>author estimate</b> "
        "or <b>model output</b>. No figure in this report should be read as an audited financial statement of any "
        "project. Project costs reported by vendors or developers are treated as claims until independently verified.",
        width=140 * mm))
    return f


def part1():
    f = []
    f.append(NextPageTemplate("main"))
    f.append(PageBreak())
    f += contents_block()
    f.append(PageBreak())

    # ------------------------------------------------------------------ summary
    f += story_header(
        "Executive summary",
        "The technology works at small scale and in the right conditions. It has not yet demonstrated a cost advantage "
        "at housing scale, and the binding constraints are cost per unit, certification and financing rather than printing.",
    )

    f.append(P(
        "<b>The question.</b> Can 3D-printed construction materials deliver materially cheaper, faster and more consistent "
        "housing than conventional methods for affordable-housing programmes? The evidence supports a qualified yes for "
        "specific building types, geographies and procurement models, and a qualified no for the claim that the technology "
        "is a general-purpose route to affordable housing. Across published projects, reported costs range from roughly "
        "parity with conventional construction in East Africa to a 65% reduction in one partial-scope concrete comparison, "
        "with most completed projects reporting savings in the 10-30% range claimed by vendors and 0-20% observed in "
        "independent cost cases. The gap between the two is explained by what is included in the price: printing usually "
        "addresses wall structure and formwork elimination, not foundations, roofs, services, finishes, design, permitting, "
        "insurance or financing costs that dominate the affordability gap.",
    ))

    f.append(P(
        "<b>Key finding 1: material performance is adequate for non-structural and lightly loaded walls, not for "
        "structural autonomy.</b> Printed concrete typically loses 30-56% of compressive strength relative to cast "
        "concrete of the same mix, with the largest losses in the build direction because of weak interlayer bonding. "
        "One experimental study reports a monolithic reference of 72.8 MPa against printed specimens of 23.5 and 31.0 MPa "
        "in the two weakest loading directions, a 32-43% reduction. These are laboratory values from selected mixes; "
        "they do not by themselves establish compliance with a structural code, and they explain why printed walls are "
        "normally combined with conventional slabs, foundations, roofs and reinforcement.",
        style="body",
    ))

    f.append(P(
        "<b>Key finding 2: cost claims are scope-dependent, and the published range is wide.</b> Reported unit costs "
        "include: US list prices of about USD 224 per square foot for 3D-printed homes versus USD 258 for comparable "
        "nearby homes (a 13% gap, but a sale price, not a construction cost); EUR 1,880 per square metre delivered "
        "for a 36-unit Danish student village, excluding design, utilities and site works; Kenyan production at about "
        "KSh 40,000 per square metre, described by the project as the same as conventional construction; and an Indian "
        "vendor claim of about INR 5-5.5 lakh for a 600 square foot unit, roughly 20% of a standard two-bedroom flat. "
        "The Indian figure is a vendor cost claim with limited independent verification; the Danish and Kenyan cases "
        "are closer to delivered construction cost but cover different scopes and geographies.",
    ))

    f.append(P(
        "<b>Key finding 3: the cost advantage comes from formwork elimination and labour substitution on walls, "
        "not from the printer.</b> Concrete used in construction 3D printing is often ordinary concrete at roughly "
        "USD 100-200 per cubic metre, against USD 900-1,300 per cubic metre for proprietary mortar systems. COBOD "
        "estimates that difference alone is worth over USD 30,000 per home. The printer is a fixed-cost asset: its "
        "unit economics depend on utilisation, and a single machine printing low volumes cannot amortise set-up, "
        "maintenance, logistics, supervision and engineering. This is why economies of scale matter more than the "
        "hourly print rate.",
    ))

    f.append(P(
        "<b>Key finding 4: regulation is fragmented and approval is the main schedule risk.</b> Only a small number "
        "of jurisdictions have adopted explicit provisions for printed walls. Dubai's Decree 24 of 2021 sets a target "
        "of 25% of buildings in Dubai to use 3D printing by 2030 and created a regulatory pathway, but it is a "
        "policy target, not a uniform technical standard. The International Code Council's Appendix AW to the "
        "International Residential Code, built around UL 3401, creates a route to approval through a certified "
        "organisation, while the absence of dedicated ASTM or ASCE standards means projects may still require "
        "multiple rounds of testing and alternative-means-and-methods review. In the United States, at least one "
        "major mortgage provider began backing printed homes in 2025, but insurers continue to request loss history "
        "that the category does not yet have.",
    ))

    f.append(P(
        "<b>Key finding 5: affordability is a land and financing problem as much as a construction problem.</b> "
        "UN-Habitat estimates that 3 billion people will need adequate housing by 2030, equivalent to 96,000 new "
        "units every day, and that 1.6 billion people live in inadequate housing. Construction cost is only one "
        "component; land, site servicing, utilities, tenure and financing often determine whether a unit is "
        "affordable. A printed wall that saves 20% of construction cost can leave the all-in cost per unit unchanged "
        "if land and services dominate the budget. Programs that treat 3D printing as a standalone cost-saving tool "
        "rather than as part of a site, tenure and finance bundle are therefore likely to disappoint.",
    ))

    f.append(P(
        "<b>Key finding 6: scalability is constrained by machine utilisation, skills, certification and data, "
        "not by the availability of printed buildings.</b> The commercial portfolio is still small relative to "
        "global housing demand. Projects are typically one-offs or small pilots with bespoke design, custom mixes "
        "and high supervision ratios. Print speed is reported at roughly 0.3-1.0 square metres per hour for walls, "
        "so a 100-square-metre home may take several days to a few weeks to print, with finishing and fitting "
        "taking longer. Every additional building type, mix, reinforcement detail and local material changes the "
        "qualification burden. The industry's scalability problem is repeatability under standard conditions.",
    ))

    f.append(P("<b>Market snapshot.</b> The table below summarises the evidence used in this report. It is not a market size estimate.", "body"))

    f.append(data_table(
        ["Dimension", "Evidence position", "Implication"],
        [
            ["Global demand", "3 billion people need adequate housing by 2030; 96,000 units/day (UN-Habitat); 1.6 billion in inadequate housing (UN-Habitat 2022).", "Demand is large but not the binding constraint; affordability and delivery capacity are."],
            ["Printed projects", "Small number of completed or announced projects across the US, Denmark, Germany, Kenya, India and the Middle East.", "Portfolio is too thin for reliable cost curves; most evidence is case-based."],
            ["Reported cost gap", "Claims of 10-30% savings from vendors and developers; observed cases at parity to 65% on partial scope.", "Use ranges, not point estimates; require scope-matched comparisons."],
            ["Material strength", "30-56% lower compressive strength than cast concrete in laboratory studies; anisotropy strongest in build direction.", "Printed walls need conventional roofs, slabs, foundations and often reinforcement."],
            ["Regulation", "Dubai target 25% by 2030; IRC Appendix AW/UL 3401 pathway; limited ASTM/ASCE standards.", "Approval is project-specific; schedule and cost risk sit with the permitting authority."],
            ["Financing", "Major US mortgage provider began backing printed homes in 2025; insurers still ask for loss history.", "Lender and insurer acceptance is improving but not standard."],
            ["Scalability", "Fixed printer cost, low utilisation, bespoke mixes, skills gap, data gaps.", "Scale requires standardised product, multiple machines and repeatable certification."],
        ],
        [1.25, 2.65, 1.55],
    ))
    f.append(table_caption("Table 1. Evidence position by dimension. Sources: UN-Habitat; COBOD project materials; AP News; AJG; World Bank construction survey; and project reports listed in Annex A."))

    f.append(P(
        "<b>Overall assessment.</b> On current evidence, 3D-printed construction is commercially viable as a "
        "niche or regional solution for specified building types: single-storey, repetitive, low-rise units with "
        "simple geometry, available local concrete and an approval pathway. It is not yet viable as a general "
        "substitute for conventional construction across affordable-housing portfolios. The strongest near-term "
        "use is probably hybrid: print walls and complex geometry, conventional roof, slab and services, with "
        "standardised designs and a certified builder. The strongest strategic use for governments is as a "
        "certification and delivery-capacity tool in markets with labour shortages, or for rapid response in "
        "post-disaster and remote sites, rather than as a broad cost-reduction programme.",
    ))

    f.append(P(
        "<b>Recommendation.</b> Fund and procure pilot portfolios of 50-200 units per jurisdiction with fixed "
        "design, standardised mixes, independent structural certification, a full cost audit against a matched "
        "conventional budget, and published data. Scale only after at least two completed units per year per "
        "machine and a verified cost-per-square-metre that includes all site, finance, insurance and residual "
        "costs. Treat vendor savings claims as hypotheses until tested.",
    ))


    # ------------------------------------------------------------------ 1 context
    f += story_header(
        "1. Context, scope and method",
        "Affordable housing initiatives face a delivery gap that is partly financial and partly logistical. "
        "3D printing is being evaluated as a way to compress both.",
    )

    f.append(P(
        "<b>1.1 The housing challenge.</b> UN-Habitat estimates that 3 billion people will need access to adequate "
        "housing by 2030, about 40% of the world's population, equivalent to 96,000 new affordable and accessible "
        "units every day. A separate UN-Habitat assessment puts the number of people living in inadequate housing "
        "at 1.6 billion, of whom about 1 billion live in slums and informal settlements. These are demand estimates "
        "that include upgrading, rental provision and shared housing, not only new detached units. They matter to "
        "this report because they set the scale of the opportunity and the scale of the challenge: no single "
        "technology, including additive construction, can close a gap of that size without parallel progress in "
        "land titling, utility connections, finance and construction labour.",
    ))

    f.append(P(
        "<b>1.2 What 3D-printed construction is.</b> Additive construction in this report means the robot-assisted "
        "extrusion of cementitious or other materials layer by layer to build walls, and sometimes other elements, "
        "directly from a digital model. It is not the same as 3D printing of small components, nor as modular "
        "prefabrication, although the two are often combined. The dominant route for housing is concrete extrusion: "
        "a material, usually a cementitious mortar or ready-mix concrete with rheology modifiers, is pumped through "
        "a nozzle and deposited as layers that must hold their shape before the next layer is added. Alternative "
        "routes include binder jetting and powder-bed processes, which are more common in small components and "
        "have limited scale for habitable buildings.",
    ))

    f.append(P(
        "<b>1.3 Scope and boundaries.</b> The report covers commercial and technical evidence from approximately "
        "2015 to 2026, with earlier project references only where they explain the current state of practice. It "
        "focuses on building-scale additive construction for affordable or low-cost housing, including student "
        "accommodation and social housing where the cost logic is comparable. It excludes architectural styling, "
        "interior design, speculative real-estate returns, and detailed structural design. It includes: project "
        "case evidence; material and mechanical performance; cost structures; comparisons with conventional "
        "methods; regulatory and insurance barriers; and a risk and stakeholder analysis. It does not provide a "
        "country-by-country market forecast, a procurement recommendation, or legal advice.",
    ))

    f.append(P(
        "<b>1.4 Method and evidence grading.</b> The report was built from public named sources: company and "
        "project disclosures, government and municipal publications, standards bodies, academic reviews, and "
        "reputable news reporting. Sources were selected for relevance to construction materials and affordable "
        "housing, not for commercial interest. Each figure in the text is attributed either to a named source or "
        "is labelled as an author estimate or model output. The evidence is graded as follows:",
    ))

    f.append(data_table(
        ["Grade", "Definition", "Use in this report"],
        [
            ["A", "Named primary source: company disclosure, government publication, standard, peer-reviewed study, or audited data.", "Used for technical values, policy targets and project claims attributed to the issuer."],
            ["B", "Reputable secondary reporting of a primary event or figure (news, trade press).", "Used for project timelines, prices and approvals, with the primary claim named where possible."],
            ["C", "Author estimate or model output derived from graded inputs.", "Used for cost ranges, scenarios and sensitivity analysis; always labelled."],
            ["D", "Vendor or developer claim not independently verified.", "Used only with the source identified and a caveat about verification."],
        ],
        [0.7, 2.6, 2.15],
    ))
    f.append(table_caption("Table 2. Evidence grading. Grade D is used for vendor savings claims and is treated as a hypothesis."))

    f.append(P(
        "<b>1.5 Limitations.</b> Publication bias favours successful or landmark projects. Cost data are rarely "
        "auditable and are often reported as either material cost, construction cost or delivered cost. Building "
        "codes, insurance markets and labour costs vary by jurisdiction, so a result in one market may not transfer. "
        "Many projects use hybrid construction, which complicates attribution of savings. Finally, the evidence base "
        "is time-sensitive: mix designs, certification pathways and lender policies have changed rapidly, and a "
        "figure from 2018 should not be treated as current without a date. The report therefore emphasises ranges, "
        "conditions and sources rather than a single blended cost per unit.",
    ))


    # ------------------------------------------------------------------ 2 commercial
    f += story_header(
        "2. Commercial landscape and market readiness",
        "The project set is small, geographically clustered and dominated by demonstration and public-funded pilots. "
        "Commercial scale is emerging but has not been proven at portfolio level.",
    )

    f.append(P(
        "<b>2.1 Who is doing it.</b> The field includes large construction-technology firms, concrete producers, "
        "engineering consultancies and specialist printer manufacturers. ICON (United States) is among the most "
        "visible, with a body of printed homes in Texas and a partnership with a major homebuilder. COBOD (Denmark) "
        "sells printers and has completed projects in Europe and elsewhere, often through partners. 3DCP Group "
        "(Denmark) delivered the Holstebro student village. PERI 3D Construction (Germany) has delivered social "
        "housing in Lünen. 14Trees (Kenya) has delivered the Mvule Gardens development in Kilifi. Tvasta (India) "
        "has built early structures and is pursuing housing pilots. WinSun (China) has been active in prototype "
        "housing and low-cost housing programmes. These are not equivalent players: some sell machines, some sell "
        "construction services, and some design materials. That commercial mix matters because the party that "
        "controls the printer is often not the party that bears the cost of approval.",
    ))

    f.append(P(
        "<b>2.2 Project evidence.</b> The table consolidates named projects with the details that matter for cost "
        "and readiness. It deliberately distinguishes list prices, delivered costs, vendor claims and partial-scope "
        "studies.",
    ))

    f.append(data_table(
        ["Project / market", "What was built", "Reported cost or performance", "Source type and caveats"],
        [
            ["ICON / Lennar, Georgetown, Texas (2025)", "Largest announced 3D-printed community in the US; printed wall systems, 100 homes in a larger development.", "Average USD 224/sq ft for available printed homes versus USD 258/sq ft for other houses in the area; 13% gap.", "News reporting of listing prices. Not a construction cost; lot, lot premium and finishes may differ."],
            ["ICON, Austin, Texas (2022-2025)", "Printed homes including income-restricted and market-rate units; walls printed in about two weeks, finishing in about six months.", "Units priced USD 469,990-578,990; vendor claim of 10-30% lower build cost than conventional; walls printed in about two weeks.", "News and company claims. Prices are sale prices; savings claim is vendor-supplied."],
            ["ICON / New Story, El Salvador (announced 2018)", "Planned 100-home community; 33 m2 prototype printed in about two days; 600-800 sq ft units in about 24 hours claimed.", "Prototype cost about USD 10,000; target cost about USD 4,000 per home, reduced from an earlier USD 10,000 estimate.", "Press reports of a plan. The USD 4,000 target was not realised as a delivered community and should not be used as a cost benchmark."],
            ["3DCP Group / COBOD, Holstebro, Denmark", "Student village of 36 printed apartments, 38-50 m2 each, six blocks of six units.", "EUR 1,880/m2 delivered as built, excluding design, engineering, utility connections and site/landscaping; Lünen is described as the first publicly funded printed residential project in Europe, this as the largest student village in Europe.", "Company and municipal reporting. Scope exclusions are material; design and site costs sit outside the figure."],
            ["PERI 3D Construction, Lünen, Germany", "Three-storey social housing, 651 m2, six units, two printed floors and a timber hybrid top floor.", "Described as the first publicly funded 3D-printed residential project in Europe.", "Company project description. No delivered cost per square metre disclosed in the source."],
            ["14Trees / Mvule Gardens, Kilifi, Kenya", "Affordable housing development; ten homes reportedly sold to a local cement producer.", "About KSh 40,000/m2 to produce a home, described as the same as conventional construction; conventional method estimated at two to three weeks.", "Reporting of project claims. Local labour, cement supply and scope not fully specified."],
            ["Tvasta, India", "India's first 3D-printed house, 600 sq ft, at IIT Madras; later pilot structures.", "About INR 5-5.5 lakh, described as about 20% of a standard 2BHK; 21 days construction; 10-14 days for 500 sq ft; 4-8 workers.", "Vendor and trade-press reporting. Excludes land, foundations, roofs, services and often permits; not an independent cost audit."],
            ["WinSun / Al-Mobty, China", "Agreement to lease 100 printers to build 1.5 million affordable homes, 30 million m2 of printed area.", "Agreement, not completed delivery.", "Research summary of a programme. A lease commitment is not a cost or delivery record."],
            ["Ras Alain multipurpose hall, Jordan (study)", "Study comparing printed and conventional construction of the same building.", "Concrete material cost 8,872.5 JD printed versus 26,287 JD conventional on a reduced scope, a 65% reduction; 325 m3 at about 27.3 JD/m3.", "Peer-reviewed comparison. Partial scope (no cladding or insulation); material-only, not total build cost."],
        ],
        [1.15, 1.55, 1.75, 1.6],
    ))
    f.append(table_caption("Table 3. Named construction 3D-printing projects and cost evidence. Prices are as reported in the cited source; they are not adjusted for inflation, exchange rate, scope or date. Full citations in Annex A."))

    f.append(P(
        "<b>2.3 Market readiness by geography.</b> Readiness is better described by approval pathway, material "
        "supply and financing than by geography alone. Four tiers emerge:",
    ))

    f.append(data_table(
        ["Tier", "Characteristics", "Examples", "Readiness assessment"],
        [
            ["Policy-led", "Government target and enabling decree; early projects; often public funding or demonstration status.", "Dubai/UAE (25% target by 2030; Decree 24 of 2021).", "Regulatory intent is strong; delivered volume remains small. Useful for procurement, but targets are not technical standards."],
            ["Commercial-scale emerging", "Private developers using printed walls in hybrid builds; lender and insurer participation emerging.", "United States (ICON/Lennar community; mortgage backing reported in 2025).", "Closest to commercial delivery, but pricing includes developer margin and the printed portion is limited."],
            ["Public/social housing pilots", "Public or nonprofit funding; social or student housing; focus on approval and delivery method.", "Denmark (Holstebro; Lünen).", "Strong public-interest fit and design experimentation; costs exclude several major components."],
            ["Emerging-market pilots", "Local material supply, lower labour costs, affordability pressure; often vendor-led.", "Kenya (14Trees); India (Tvasta).", "Potential for real affordability gains where labour and formwork dominate, but evidence is thin and scope often excluded."],
        ],
        [1.0, 1.85, 1.5, 1.7],
    ))
    f.append(table_caption("Table 4. Market readiness tiers. The tiers overlap; a project may be commercial in one dimension and pilot in another."))

    f.append(P(
        "<b>2.4 What the portfolio tells us.</b> Three patterns stand out. First, most completed projects are "
        "small or modular in footprint relative to conventional housing programmes, so they do not yet generate "
        "the utilisation needed to amortise equipment. Second, hybrid construction is the norm: printed walls with "
        "conventional roofs, slabs, foundations and services. Third, public and social housing dominates the "
        "evidence base, which is unsurprising because public funders can absorb demonstration risk and because "
        "affordable-housing programmes have a policy mandate to try new methods. Private market delivery has "
        "lagged, in part because lenders and insurers require a track record that the portfolio has not yet "
        "produced. The result is a credible pilot sector and an unproven scaling sector.",
    ))

    f.append(P(
        "<b>2.5 Demand-side dynamics.</b> Affordable-housing demand is driven by income, rent burdens, vacancy "
        "and land supply more than by construction technology. Where land is scarce and serviced sites are "
        "available, faster wall construction can shorten the critical path and reduce financing carry. Where land "
        "is the dominant cost, printing offers little direct relief. Where labour is scarce or formwork is costly, "
        "printing can be competitive even at higher material cost. Where labour is cheap and abundant, as in many "
        "low-income markets, the labour-saving case weakens and the material and equipment costs must be very low. "
        "This is why a single global cost claim is not credible: the technology is location-specific.",
    ))


    # ------------------------------------------------------------------ 3 materials
    f += story_header(
        "3. Material performance and technical readiness",
        "Printed concrete is a real material with a real weakness: interlayer bond. Performance depends more on mix, "
        "printing parameters and loading direction than on the printer brand.",
    )

    f.append(P(
        "<b>3.1 What is printed.</b> The common material is a cementitious extrusion paste: cement or blended cement, "
        "fine and coarse aggregate, water, and rheology, air-entrain and retarder additives. The mix must be fluid "
        "enough to flow through the nozzle and stiff enough to support the layers above it. This window is narrow. "
        "A mix that is too fluid slumps; a mix that is too stiff clogs the nozzle or leaves voids. Printers "
        "typically use high-pressure pumping, a nozzle of a few centimetres, and a controlled deposition rate. "
        "Some systems print with standard ready-mix concrete plus admixtures; others use proprietary mortar. "
        "The cost difference is large: COBOD reports conventional concrete at about USD 100-200/m3 compared with "
        "USD 900-1,300/m3 for proprietary mortar systems.",
    ))

    f.append(P(
        "<b>3.2 Geometry and construction sequence.</b> Additive construction is most effective for walls, soffits "
        "and complex curves where formwork would be expensive. A typical building prints foundation or slab on grade, "
        "then walls in segments, then roofs or floors conventionally. Print height is limited by the machine and by "
        "stability; multi-storey printing requires stabilisation, movement joints and often a printed or cast core. "
        "Reinforced printed walls may include vertical bars, horizontal bars or mesh between layers, but the "
        "reinforcement must be placed without disturbing the bond, and the printing head must clear it. Open "
        "hollow cores can be printed to reduce material and improve thermal performance, but they complicate "
        "plumbing, electrical and fire performance. Tvasta reports wall thicknesses of 150-250 mm, hollow centres, "
        "rebar in vertical and horizontal layers, and a 50-70 year design life, with roofs and foundations still "
        "conventional.",
    ))

    f.append(P(
        "<b>3.3 Mechanical performance.</b> Laboratory evidence consistently shows that printed concrete is weaker "
        "than cast concrete of the same mix, especially in the build direction. A systematic review reports "
        "compressive strength reductions of 30-56% and attributes much of the variation to weak interlayer bonding "
        "and the absence of vibration or formwork-induced confinement. Another experimental study reports a monolithic "
        "compressive strength of 72.8 MPa, with printed specimens at 23.5 and 31.0 MPa in the two weakest loading "
        "directions, a 32.3-42.6% reduction, with failures occurring at interlayer interfaces. Splitting tensile "
        "and flexural strengths are also affected; one review reports a 14% reduction in splitting tensile strength "
        "across layers. The practical implication is that design values must be based on tested printed performance, "
        "not on cast-concrete assumptions, and that structural elements should be oriented and detailed to avoid "
        "the weakest path.",
    ))

    f.append(data_table(
        ["Parameter", "Reported finding", "Source type", "Engineering interpretation"],
        [
            ["Compressive strength, monolith vs printed", "Monolithic 72.8 MPa; printed 23.5 and 31.0 MPa in the two weakest directions; 32.3-42.6% lower; interlayer failure.", "Peer-reviewed experimental study (laboratory).", "Design values for printed walls must be low and direction-specific; not a substitute for code-verified structural design."],
            ["Compressive strength reduction range", "30-56% lower than conventional concrete in reviewed studies.", "Systematic review of comparative studies.", "The wide range reflects mix, geometry, loading and test-standard differences. It is not a single performance specification."],
            ["Splitting tensile strength", "About 14% reduction across layers reported.", "Review of comparative studies.", "Tensile and shear capacities are more sensitive to interlayer quality than compression."],
            ["Flexural strength", "Up to 45% reduction in the longitudinal printing direction for the smallest interlayer time gap (30 s).", "Peer-reviewed experimental study.", "Interlayer time and printing direction are design variables, not just process details."],
            ["Anisotropy", "Marked strength variation with loading direction; weak interfaces act as preferred failure planes.", "Review and experimental literature.", "Print orientation, layer overlap and interlayer time must be controlled and recorded."],
            ["Service life claim", "50-70 years for 3D-printed structures, per a supplier.", "Vendor statement.", "Unverified for printed-wall assemblies; durability depends on cover, permeability, exposure and maintenance."],
            ["Material cost", "Conventional concrete about USD 100-200/m3; proprietary mortar about USD 900-1,300/m3.", "Manufacturer project materials.", "The cost gap is the main source of claimed savings, but it applies only to printed material volume."],
        ],
        [1.25, 1.95, 1.25, 1.7],
    ))
    f.append(table_caption("Table 5. Technical performance data from public sources. Laboratory values are not code compliance determinations. Citations in Annex A."))

    f.append(P(
        "<b>3.4 Durability and exposure.</b> Durability is an evidence gap as much as a material property. Printed "
        "concrete may have different porosity, water transport and cover than cast concrete, and interlayer zones "
        "can be preferential paths for water and chlorides. Long-term field data for printed walls in affordable-"
        "housing exposure categories are limited. Suppliers cite design lives of 50-70 years, but these are "
        "engineering targets or vendor statements, not multi-decade field evidence. For affordable housing, the "
        "risk is not only structural but maintenance-related: if a printed wall is difficult to repair, retrofit or "
        "finish, the lifecycle cost can exceed the initial saving. Repairability should therefore be a procurement "
        "requirement, tested before scale-up.",
    ))

    f.append(P(
        "<b>3.5 Standards and qualification.</b> The standards landscape is still developing. ASTM Committee F42 "
        "has a construction subcommittee and proposed work on additive construction qualification, fresh and very "
        "early-age properties, construction and documentation, curing and extraction, and hardened mechanical "
        "properties. The American Concrete Institute has a committee on 3D printing with cementitious materials. "
        "The International Code Council adopted Appendix AW to the International Residential Code, which references "
        "UL 3401 and a certified organisation route, while UL 3041 provides a qualification/report route for "
        "custom specifications. In practice, many projects still rely on alternative materials, design and methods "
        "provisions, multiple testing rounds and case-by-case review by the building official. The absence of a "
        "single recognised standard is a schedule and cost driver, not a technical detail.",
    ))

    f.append(P(
        "<b>3.6 Print speed and productivity.</b> Reported print rates vary widely with geometry, wall thickness, "
        "mix and machine. A 2,000 sq ft home is reported to take about seven days for walls; a 100 sq ft structure "
        "may print in days; Tvasta reports 10-14 days for 500 sq ft and 21 days for its first 600 sq ft house. "
        "These figures include machine set-up, movement, pauses and inspection, not just nozzle time. Finishing, "
        "roofing, services and fit-out often take longer than printing. For affordable housing, the relevant metric "
        "is not hours per square metre but total calendar time from design to occupancy, including approval and "
        "financing. On that metric, printing can shorten one phase while lengthening others through design "
        "development and approval.",
    ))


    return f