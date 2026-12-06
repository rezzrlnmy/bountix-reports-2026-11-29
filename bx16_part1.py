# -*- coding: utf-8 -*-
"""Front matter, executive summary and the first three analytical chapters."""

from reportlab.platypus import PageBreak, NextPageTemplate, Spacer
from reportlab.platypus.tableofcontents import TableOfContents
from bx16_lib import (S, P, H1, H2, H3, BULLETS, RULE, data_table, caption, callout,
                     CONTENT_W, NAVY, AMBER, INK, MUTED)


def toc():
    t = TableOfContents()
    t.levelStyles = [
        S["toc1"],
        S["toc2"],
    ]
    t.dotsMinLevel = 0
    return t


def front_matter():
    f = [NextPageTemplate("Body"), PageBreak()]
    f.append(P("Contents", "h1"))
    f.append(RULE())
    f.append(Spacer(1, 4 * mm))
    f.append(toc())
    f.append(PageBreak())
    return f


def executive_summary():
    f = [H1("Executive summary")]
    f.append(RULE())
    f.append(P(
        "Three-dimensional printed construction (3DCP) has moved from demonstrator to repeated delivery. "
        "Between 2018 and 2026, projects in the United States, France, Denmark, Germany, Ireland, Japan and the "
        "United Kingdom have produced social housing, student accommodation and single-family homes using printed "
        "concrete shells. The commercial evidence is now strong enough to answer the narrow question: for the right "
        "building typologies, in the right regulatory markets, 3DCP can compete on schedule, labour and geometry, "
        "and can occasionally compete on cost. It is not yet a general-purpose substitute for conventional housing construction.", "lead"))

    f.append(H3("What the evidence shows"))
    f.append(BULLETS([
        "<b>The printed scope is a minority of the total build.</b> Commercial systems are quoted for walls, and increasingly for foundations and roof structures, while MEP, insulation, finishes, landscaping and utility connections remain conventional. ICON's Phoenix order book is priced at USD 25 per square foot for wall systems or USD 80 per square foot including foundation and roof, not for a complete dwelling [S8]. A complete-price comparison therefore requires a scope model, not a printer price.",
        "<b>Project cost data exist, but they are project-stated, not audited.</b> The Skovsporet student village in Holstebro was delivered at EUR 1,880 per square metre as built, excluding design, engineering, utility connections and site or landscaping works, and came in below Denmark's statutory subsidised-housing cost cap [S3][S4]. The ViliaSprint 2 apartment block in Bezannes printed 800 m2 of shell in 34 days against 50 originally planned, with three operators instead of six [S5]. These are the best available evidence; they are not audited cost audits.",
        "<b>Schedule and labour benefits are real but context-dependent.</b> ViliaSprint2 cut shell construction time by about a third and site headcount by half on a controlled twin-building comparison [S5]. Skovsporet printed one 275 m2 building in five working days with a single three-person crew [S3]. Accrington's 46-home scheme targets a 25 per cent cost reduction, 30 per cent labour cost ratio and up to 50 per cent less site time, but these are development projections, not observed results [S10].",
        "<b>Technical compliance is achievable, but certification is the bottleneck.</b> The Dundalk social housing scheme is reported as the first social housing project to comply with ISO/ASTM 52939:2023, and the Kizuki two-storey house in Japan obtained government approval against seismic requirements [S12][S6]. The United States has no comprehensive national code provision for additively constructed concrete walls; ICC 1150 and ACI 564/ITG-12 work is still maturing, and local building officials retain de facto approval power [S17][S18].",
        "<b>Finance and insurance, not printing, are the scaling constraints.</b> Wells Fargo became a preferred lender for ICON homes in 2026, with 30-year mortgages and a 50 basis point rate incentive, but insurers still rely on loss history and may use surplus-lines markets for early adopters [S14][S15]. Appraisal comparables, repairability and long-term performance data remain thin.",
        "<b>The affordability case depends on volume and scope discipline.</b> At an illustrative 1,076 square foot (100 m2) dwelling, an envelope priced at USD 80 per square foot is USD 86,100. If printed scope is 30 per cent of total construction cost, the total is about USD 287,000. A 30 per cent reduction in printed-scope cost and a 10 per cent productivity gain on the conventional remainder produces an estimated saving of about 20 per cent, or roughly USD 52,000. That is a model output under stated assumptions, not a quoted saving [S8][S20].",
    ]))

    f.append(callout(
        "Bottom line for a buyer or funder",
        "3DCP is a credible delivery option for simple, repetitive, ground-supported residential shells where a "
        "regulatory pathway exists and the client values schedule, labour reduction and architectural freedom. It is "
        "not yet a low-cost default for complex, multi-storey or highly constrained sites. The near-term opportunity is "
        "serial production of identical or near-identical housing types, with a code-compliant material path, a pre-agreed "
        "insurance and appraisal protocol, and a total-cost contract that prices the whole building rather than the print.",
        bg=colors.HexColor("#FFF8EC")))

    f.append(H3("Evidence standard"))
    f.append(P(
        "No audited financial statements for these project sponsors were publicly available for the projects examined. "
        "Figures are therefore graded: <b>A</b> audited financial statements (not available); <b>B</b> government or "
        "legislative statistics and code documents; <b>C</b> company or project statements of cost, schedule and "
        "performance; <b>D</b> independent trade or specialist press corroboration; and <b>E</b> analyst or market "
        "estimates. Every use of a <i>C</i> or <i>E</i> figure is labelled in the text. The cost model in Section 5.2 is "
        "an analyst model built from stated assumptions and is not a quotation or a forecast.", "body"))
    f.append(PageBreak())


def chapter1():
    f = [H1("1. Purpose, scope and method")]
    f.append(RULE())
    f.append(P(
        "This report examines the commercial viability and scalability of 3D-printed construction materials for "
        "affordable housing. It covers current commercial projects, material composition and durability standards, "
        "cost per unit against conventional methods, permitting bottlenecks, insurance barriers and the stakeholder "
        "map that determines adoption. It is a research and policy document, not a design submission or a procurement "
        "recommendation.", "lead"))

    f.append(H2("1.1 Questions addressed"))
    f.append(data_table([
        ["Question", "What the report does", "Where"],
        ["Is 3DCP commercially viable?", "Compares published project costs, schedules and labour data with conventional benchmarks; builds a transparent unit-cost model.", "Sections 4-5"],
        ["Is it technically sound?", "Reviews printed concrete performance, early-age behaviour, structural certification and international standards.", "Section 3"],
        ["Can it scale?", "Assesses serial production, permitting, insurance, financing and skills across four maturity scenarios.", "Sections 6-10"],
        ["What are the risks?", "Scores likelihood and impact, with mitigations, owners and residual exposure.", "Section 8"],
        ["Who decides?", "Maps developers, regulators, suppliers, lenders, insurers and residents.", "Section 9"],
    ], [42 * mm, 105 * mm, 28 * mm], first_col_bold=True))
    f.append(caption("Table 1.1. Report questions and structure."))

    f.append(H2("1.2 Scope and exclusions"))
    f.append(BULLETS([
        "<b>In scope:</b> cementitious and polymer-based extrusion printing of load-bearing or non-load-bearing residential elements, including shell walls, slabs and, where demonstrated, foundations and roofs; low-cost, social and student housing; permitting, insurance and mortgage financing at the project and market level.",
        "<b>Excluded:</b> binding structural design, geotechnical assessment, detailed cost estimating for a specific site, tax treatment, and evaluation of non-concrete additive methods such as binder jetting or fused deposition modeling except where used as a comparator. Life-cycle assessment is discussed qualitatively, not modelled.",
        "<b>Geography:</b> global evidence, with four working jurisdictions: the United States, France, Denmark and Ireland, plus Japan as a seismic-compliance comparator.",
    ]))

    f.append(H2("1.3 Method and evidence rules"))
    f.append(P(
        "The review is a structured desktop synthesis of public sources published between 2018 and 6 December 2026. "
        "Sources were selected for named origin and public accessibility: government and municipal guidance, statutory "
        "and code documents, international standards, company technical and project announcements, and independent "
        "trade press. Market-size figures are taken from a published industry market study and are labelled as market "
        "estimates. No paywalled dataset, proprietary survey or client-provided data was used.", "body"))
    f.append(P(
        "Three rules govern every figure. First, the number is attributed in-text to a source register entry. Second, "
        "the source type is stated where it affects interpretation: audited accounts, government data, company "
        "statement, trade press or market estimate. Third, any derived number is identified as an estimate and shows "
        "its arithmetic. Where sources conflict, the report gives the range and explains the conflict rather than "
        "choosing the more flattering figure.", "body"))

    f.append(data_table([
        ["Grade", "Source type", "Use in this report", "Availability in this review"],
        ["A", "Audited financial statements", "Revenue, cost, margin, cash", "None for the project sponsors examined; all are private or project-specific"],
        ["B", "Government, municipal, statutory or standards documents", "Code requirements, cost caps, test minima, compliance status", "Available and used"],
        ["C", "Company or project statements", "Project cost, schedule, headcount, savings claims", "Available; unaudited and often marketing-adjacent"],
        ["D", "Independent trade or specialist press", "Corroboration and context", "Available for most projects"],
        ["E", "Analyst, market or model estimates", "Market size, cost ranges, savings scenarios", "Used only with explicit assumptions"],
    ], [14 * mm, 48 * mm, 65 * mm, 48 * mm], first_col_bold=True))
    f.append(caption("Table 1.2. Evidence grading applied throughout. Grade A was not available; the report does not imply audited cost data."))

    f.append(H2("1.4 How to read the cost figures"))
    f.append(P(
        "Construction cost is not one number. This report separates <b>printed scope</b> (the material and machine "
        "work the printer actually performs), <b>conventional scope</b> (everything the printer does not do), and "
        "<b>project costs</b> (land, infrastructure, design, finance, contingency and profit). A printer price can "
        "look low because it prices only the shell. Conversely, a project-level total can look high because it includes "
        "land and infrastructure that no printing method avoids. The report labels each figure by scope and avoids "
        "comparing unlike scopes.", "body"))
    f.append(PageBreak())


def chapter2():
    f = [H1("2. Demand context: why affordable housing needs new methods")]
    f.append(RULE())
    f.append(P(
        "The demand case is not speculative. Global housing inadequacy is at record scale, the shortfall in new units "
        "is large, and cost burdens affect a near-half of tenant households. 3DCP is being tested precisely where "
        "land and labour are expensive, unit sizes are small and repetition is high.", "lead"))

    f.append(H2("2.1 The scale of the gap"))
    f.append(data_table([
        ["Indicator", "Figure", "Source and note"],
        ["People living without secure, safe and adequate housing", "Up to 3.4 billion; more than 1.1 billion in informal settlements", "UN-Habitat, World Cities Report 2026 [S1]"],
        ["People affected by some form of housing inadequacy", "More than 1.6 billion; at least 3.4 billion across the urban-rural continuum when services are counted", "UN-Habitat, WCR 2026 [S1]"],
        ["Global housing shortfall", "More than 268.8 million units; 269 million in 2023, up from 201 million in 2010", "UN-Habitat, WCR 2026 [S1]"],
        ["Tenant households paying more than 30 per cent of income on housing", "44 per cent globally; 55 per cent in Sub-Saharan Africa; 50 per cent in Europe and Northern America; 48 per cent in Latin America and the Caribbean", "UN-Habitat, WCR 2026 [S1]"],
        ["Additional people needing adequate and affordable housing by 2030", "About 3 billion", "UN-Habitat, Priorities 2022-2023 [S2]"],
        ["Share of building stock in developing countries still to be built by 2050", "About 50 per cent", "UN-Habitat, Priorities 2022-2023 [S2]"],
    ], [58 * mm, 62 * mm, 55 * mm], first_col_bold=False))
    f.append(caption("Table 2.1. Global housing need. Figures are UN-Habitat estimates and definitions; they are not 3DCP market projections."))
    f.append(P(
        "The UN-Habitat figures use a broad definition of inadequacy that includes service deprivation, tenure "
        "insecurity and overcrowding, not only unaffordability. They are therefore an upper-bound framing of need. "
        "The housing shortfall is the more useful planning metric: it is a count of units that must be produced, and "
        "it explains why repetitive, standardised housing types are a rational target for digital fabrication.", "body"))

    f.append(H2("2.2 Why 3DCP is being applied to affordable housing"))
    f.append(BULLETS([
        "<b>Repetition.</b> Affordable housing often uses a limited set of unit types across many buildings. Repetition reduces design effort, allows a printer to run continuously and makes tooling or set-up costs easier to spread [S3][S10].",
        "<b>Small, simple footprints.</b> Student flats, social three-bedroom homes and simple courtyard housing are geometrically regular. Complex curved forms can be a design advantage in 3DCP, but they are not the core cost driver in affordable housing.",
        "<b>Labour and schedule pressure.</b> Construction is labour-intensive and exposed to skilled-trades shortages. Printing moves material placement from multiple trades to a smaller operating crew, but it does not eliminate foundations, MEP, roofing, finishes or site supervision [S5][S14].",
        "<b>Architectural freedom.</b> Curved walls and organic forms can be printed at little incremental formwork cost. This can improve quality of space and tenant satisfaction, but it is a value argument, not a universal cost argument [S3].",
        "<b>Material efficiency.</b> Printing can reduce waste and, with optimised geometry, reduce concrete volume. ViliaSprint2 reported waste falling from 10 per cent to 5 per cent and an additional 10 per cent concrete saving from curved geometry [S5]. These are project results, not universal coefficients.",
        "<b>Public policy fit.</b> Denmark's statutory cost cap for subsidised housing, France's social housing pipeline and Ireland's social housing targets create procurement pressure to test new methods under cost constraints [S3][S5][S12].",
    ]))

    f.append(H2("2.3 Market context and cautious sizing"))
    f.append(P(
        "Published market research sizes the wider 3D construction market at USD 20.78 billion by 2031, with a "
        "compound annual growth rate of 35.45 per cent, driven by automation, affordable housing investment and "
        "material innovation [S19]. That figure covers residential, commercial, infrastructure and emergency shelter, "
        "and it is an analyst estimate. It is not evidence that affordable housing specifically will absorb the market, "
        "and it should not be used to size a single programme.", "body"))
    f.append(P(
        "A more defensible market framing is demand-driven: the number of affordable housing units needed (Section 2.1) "
        "multiplied by the share of delivery that could shift to 3DCP in a given market. That share is unknown and "
        "likely low in the near term because of certification, financing and site logistics. The report therefore uses "
        "project evidence and unit-cost modelling rather than a top-down market projection.", "body"))
    f.append(PageBreak())


def chapter3():
    f = [H1("3. Technical performance and materials")]
    f.append(RULE())
    f.append(P(
        "3DCP is not a single material or a single machine. Commercial systems extrude a fresh, rheologically controlled "
        "cementitious or polymer-based mix through a nozzle, building the structure layer by layer. Performance depends "
        "on mix design, printing parameters, interlayer bonding, structural form and the subsequent conventional build-up.", "lead"))

    f.append(H2("3.1 Process and material system"))
    f.append(BULLETS([
        "<b>Extrusion-based concrete printing</b> is the dominant commercial route for housing. A mortar-like mix with fine aggregates, admixtures and often fibres is deposited in layers. The fresh mix must be workable at the nozzle but stable enough to carry its own weight and the weight of subsequent layers.",
        "<b>Key fresh properties:</b> pumpability and printability, thixotropy, buildability, open time, bleeding and segregation. These are mix-specific and are validated by trial printing before a structural pour.",
        "<b>Hardened properties:</b> compressive strength, tensile and flexural behaviour, elastic modulus, bond to subsequent layers, durability and finishability. Printed concrete can achieve structural strengths, but its properties are directional and vary with layer orientation and age.",
        "<b>Fibres and reinforcement:</b> synthetic macro-fibres and steel reinforcement are used to control cracking and provide post-crack behaviour. Printed concrete is not automatically reinforcement-free; in some projects the printed shell is combined with conventional slabs, frames or ties.",
        "<b>Polymer and hybrid systems:</b> some systems use polymer binders or hybrid materials for faster curing or complex geometry. They have less long-term durability data than cementitious systems and are outside the core of this report.",
    ]))

    f.append(H2("3.2 What project evidence shows about performance"))
    f.append(data_table([
        ["Project", "Technical scope", "Performance or compliance evidence"],
        ["ViliaSprint2, Bezannes, France (2026)", "800 m2 three-storey social housing shell; load-bearing structure and all walls printed on site; curved concrete shell with timber balconies; Holcim TectorPrint printable concrete with synthetic macro-fibres in ECOPact range", "Shell printed in 34 effective days versus 50 planned; 3 operators versus 6 for conventional shell; waste 10 per cent to 5 per cent; about 10 per cent concrete saving from geometry; about 60 per cent energy self-sufficiency with 500 m2 photovoltaics and hybrid heat system; RE2020 2025 targets [S5]"],
        ["Skovsporet, Holstebro, Denmark (2026)", "36 student apartments, 1,650 m2, six buildings, 38-50 m2 units; one 275 m2 building printed in five working days by a three-person crew; locally sourced low-CO2 cement", "Completed below Denmark's statutory subsidised-housing cost cap; EUR 1,880/m2 as built excluding design, engineering, utility connections, site and landscaping; 90 per cent of existing trees retained [S3][S4]"],
        ["O House, Kurihara, Japan (2025)", "50 m2 two-storey reinforced concrete house; 31 m2 ground floor, 19 m2 upper; 39 m3 of material; printed from 0.5 m below ground to 7 m height; arches, floor slab and roof slab printed", "Government-approved two-storey 3D-printed reinforced concrete house meeting Japan's seismic design requirements; four-person crew; seasonal printing from below 10 C to 35 C [S6]"],
        ["Dundalk, Ireland (2025-2026)", "Three social housing homes, each about 1,184 ft2; BOD2 printer; Harcourt Technologies and Roadstone with Louth County Council", "Reported as Europe's first social housing project compliant with ISO/ASTM 52939:2023; construction reported 35 per cent faster than traditional methods [S12]"],
        ["Luen, Germany (2023-2025)", "Three-storey social housing, six apartments, two printed storeys plus timber and cladding third storey; Europe's first publicly funded 3D-printed residential project", "118 hours of printing reported; first tenants moved in; project took about 1.5 years end to end [S20]"],
        ["Genesis, Austin, USA (2018)", "350 ft2 one-bedroom home; first permitted 3D-printed home in the United States; printed walls and roof, conventional other works", "Printed in about 48 hours at a cost of about USD 10,000 for the printed portion [S7]"],
        ["Phoenix, USA (launched 2024)", "Multi-story robotic construction system; wall systems, foundations and roof structures", "Order pricing from USD 25/ft2 for walls or USD 80/ft2 including foundation and roof; company estimates printing costs could be halved and walls about 30 per cent cheaper than conventional methods [S8][S9]"],
        ["Accrington, UK (planned)", "46 eco-homes, mix of houses and three-storey blocks; mobile gantry printer; community centre and training hub", "Projected USD/GBP budget of GBP 6 million; target 25 per cent cost reduction, 30 per cent versus 70 per cent labour cost ratio, up to 50 per cent less site time and up to 60 per cent less waste [S10][S11]"],
    ], [35 * mm, 55 * mm, 85 * mm], first_col_bold=True))
    f.append(caption("Table 3.1. Project technical scorecard. Cost, schedule and savings figures are company or project statements unless otherwise noted; they have not been independently audited."))

    f.append(H2("3.3 Standards, certification and code pathways"))
    f.append(P(
        "International standards have begun to address qualification, but building codes remain local. The key documents are:", "body"))
    f.append(BULLETS([
        "<b>ISO/ASTM 52939:2023</b>, <i>Additive manufacturing for construction — Qualification principles — Structural and infrastructure elements</i>. It provides qualification principles for structural and infrastructure elements. The Dundalk scheme is reported as the first social housing project to comply with it [S12][S17].",
        "<b>ICC 1150</b>, <i>Standard for 3D Automated Construction Technology for 3D Concrete Walls</i>, under development by the International Code Council. It is intended to provide structural criteria for additively constructed concrete walls, with or without structural steel reinforcement, for interior and exterior walls in one- and multi-storey structures. ICC AC 509 was published in 2021 as acceptance criteria; 1150 was still in development as of the standards review [S17][S18].",
        "<b>ACI Committee 564</b>, <i>3-D Printing with Cementitious Materials</i>, and Innovation Task Group 93-12, working toward code requirements and prescriptive provisions for additively constructed above-grade concrete walls for residential structures, for incorporation into ACI 332 and the International Residential Code [S17].",
        "<b>RILEM Technical Committee 304-ADC</b>, <i>Assessment of Additively Manufactured Concrete and Structures</i>, is developing test methods and recommendations, including an interlaboratory study of mechanical properties. RILEM work is scientific and test-method based; it is not a building code [S17].",
        "<b>Dubai Municipality 3DCP Guideline (June 2024)</b> applies the Dubai Building Code to 3D concrete printing, requires mix testing under ASTM C31 or C109 with at least five specimens at 28 days, sets a minimum average 28-day compressive strength of 17 MPa cylinder / 20 MPa cube, requires flexural bond testing per ASTM E518, and references ICC-ES AC 509 and BS EN 206 [S16].",
        "<b>National pathways:</b> Japan approved a two-storey printed reinforced concrete house against seismic requirements; France completed a first on-site full-structure print at multi-family scale with a twin conventional building for comparison; Ireland pursued ISO/ASTM 52939 compliance for social housing [S5][S6][S12].",
    ]))

    f.append(callout(
        "What the standards landscape means commercially",
        "Certification is a local, project-level risk. A material can pass an international qualification principle and still "
        "be rejected by a building official who has no pre-approved path. The commercially successful projects to date are "
        "those where the regulator, the designer and the contractor engaged early, or where the printed element was a "
        "limited scope within a conventional structural system. The absence of a single adopted code is not fatal, but it "
        "adds cost, time and variance across jurisdictions.",
        bg=colors.HexColor("#F2F6FA")))

    f.append(H2("3.4 Durability, repairability and end-of-life"))
    f.append(P(
        "Durability claims in this sector are young. Printed concrete can be designed for structural use, but the evidence "
        "base for long-term performance of printed interlayer bonds, fibre dispersion and repair in aggressive environments "
        "is still accumulating. The projects with the strongest compliance stories are those that used an established "
        "concrete producer's printed mix, tested the fresh and hardened properties, and integrated the printed shell with "
        "conventional slabs, frames and services [S5][S6][S12]. Repairability is also a financial issue: a printed wall "
        "that cannot be cut, chased or repaired easily may raise maintenance and insurance costs over a 50- to 100-year "
        "design life. This is an open question, not a demonstrated advantage.", "body"))
    f.append(PageBreak())