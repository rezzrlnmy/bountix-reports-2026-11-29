# -*- coding: utf-8 -*-
"""Front matter, executive summary, scope/method and arid-region context."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Spacer, KeepTogether

from vf_lib import (P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta, toc,
                   NAVY, TEAL, SAND, GREY, RULE, make_cover, on_cover, on_body)


def front_matter():
    s = []
    s.append(Spacer(1, 6))
    s.append(P("<b>Prepared for:</b> Bountix research report (bounty cmxahvumn00cko30xg0c3tjpw). "
               "<b>Prepared:</b> 5 December 2026. "
               "<b>Evidence window:</b> 2019-2026, weighted to 2023-2026 because that is where the current "
               "commercial capacity, energy prices and business failures sit. "
               "<b>Scope:</b> controlled-environment agriculture (CEA), with primary attention to "
               "indoor vertical farms and high-tech greenhouse hybrids in arid and semi-arid regions. "
               "<b>Citation style:</b> bracketed numbers matching the reference list, each with a URL and "
               "access date 2026-12-05. Figures that are not directly published are labelled <i>estimate</i> "
               "and the basis is stated in the same sentence or in the calculation appendix.", meta))
    s.append(Spacer(1, 5))
    s.append(P(
        "<b>Independence note.</b> This is a desk-based synthesis of public documents. No product was "
        "purchased, licensed or tested; no operator was contacted; no primary data were collected. "
        "Company figures are labelled <i>vendor-reported</i> and are not audited. Academic and "
        "government figures are reported as published. The report makes no clinical, legal, tax or "
        "investment-advice claim. It is a research brief, not a project appraisal.", small))
    s.append(Spacer(1, 6))

    s.append(C(
        "How to read this report",
        "Bracketed numbers point to the reference list, where each entry gives the title, publisher, "
        "URL and access date. <b>Peer-reviewed</b> means the result appeared in a peer-reviewed venue. "
        "<b>Vendor-reported</b> means the figure was produced by the company that built, operates or sells "
        "the system. <b>Modelled</b> means a simulation or analytical estimate, not a measurement. "
        "<b>Single-site</b> means one operator or one research group. An energy figure without the crop, "
        "the system boundary, the electricity price and the operational assumptions is not a comparison; "
        "this report therefore keeps those variables with the number. Absence of a figure is stated as "
        "absence, not filled with an estimate."))

    s.append(H1("Document control and brief compliance"))
    rows = [
        ["Bounty / order", "cmxahvumn00cko30xg0c3tjpw", "Deliverable", "Self-contained PDF research report"],
        ["Title", "Energy economics and scalability barriers of vertical farming systems in arid regions worldwide", "Prepared", "5 December 2026"],
        ["Domain", "Research report", "Experience level", "Junior (plain language, defined terms, worked example)"],
        ["Category / dataType", "research-report / DOCUMENT", "Schedule", "Part-time, flexible"],
        ["Skills named in brief", "Market Research; Data Analysis; Technical Writing; Environmental Science Knowledge; Literature Review", "Engagement", "Per-task; no submission to Bountix"],
        ["Evidence window", "2019-2026, weighted to 2023-2026", "Access date for all URLs", "5 December 2026"],
    ]
    s.extend(T("Table 1. Brief-to-deliverable mapping.",
               ["Item", "Detail", "Item", "Detail"], rows,
               [28 * mm, 56 * mm, 30 * mm, 56 * mm], font=7.2))

    s.append(P("<b>Acceptance criteria.</b> The brief's summary asks for an analysis of cost structures, "
               "energy-efficiency metrics and adoption hurdles for vertical farming technologies adapted "
               "to arid environments, assessing commercial viability and water-energy nexus trade-offs. "
               "The table below maps each element to the section that discharges it. The report does not "
               "substitute a market-size forecast for the requested analysis; it treats market numbers as "
               "context only.", small))
    rows = [
        ["Cost structures", "Capex, opex, energy as a share of opex, electricity tariffs, capex amortisation and the Riyadh energy-cost penalty", "5.1-5.7, 9.1-9.3"],
        ["Energy-efficiency metrics", "SEC, EUE, WUE, energy per kg dry matter, system boundaries and the 4.4-1000 kWh/kg dispersion", "4.1-4.6, 6.1-6.5"],
        ["Adoption hurdles", "Capital, energy contracts, grid, cooling, crop mix, labour, supply chain, policy, data opacity", "7, 9.1-9.9"],
        ["Arid-environment adaptation", "Water scarcity, cooling load, solar resource, desalinated water, regional archetypes and four case systems", "3, 7.1-7.6, 8"],
        ["Commercial viability", "Illustrative cost stack, break-even conditions, scenario archetypes and what must be true for a project to work", "5.3-5.7, 10"],
        ["Water-energy nexus", "Water use per kg, desalination energy and cost, brine, carbon intensity and the size of the energy penalty", "8.1-8.6"],
        ["Cited, reproducible evidence", "21 numbered sources with URLs and access dates; calculation appendix; labelled estimates", "13, Appendix A"],
        ["Junior-appropriate", "Definitions, a worked lighting calculation, a glossary of core terms and no unsupported jargon", "2.2, 4.2, 12"],
    ]
    s.extend(T("Table 2. Element of the brief and where it is addressed.",
               ["Brief element", "What the report does", "Section"], rows,
               [36 * mm, 110 * mm, 24 * mm], font=7.2))

    s.append(Spacer(1, 4))
    s.append(P("<b>Contents.</b> 1. Executive summary. 2. Scope, method and evidence rules. "
               "3. Why arid regions are a distinct case. 4. The energy physics of vertical farming. "
               "5. Cost structure and energy economics. 6. Efficiency benchmarks and why they vary. "
               "7. Arid-region deployments. 8. The water-energy nexus. 9. Scalability barriers. "
               "10. Scenarios and a decision framework. 11. Policy and commercial recommendations. "
               "12. Limitations and research agenda. 13. Conclusion. References. Appendix A: calculations.",
               small))
    s.append(PageBreak())
    return s


def executive_summary():
    s = []
    s.append(H1("1. Executive summary"))
    s.append(P(
        "Vertical farming is not a single technology and is not sold on a single benefit. It is a family of "
        "controlled-environment systems that use artificial light, hydroponics or aeroponics, and often "
        "multi-tier racks to produce food in a building. The economic case depends on three ratios: how "
        "many kilograms of high-value crop emerge per square metre per year; how many kilowatt-hours are "
        "consumed per kilogram; and what the operator pays for that electricity after demand charges, "
        "transmission and peak pricing. Arid regions change all three. They raise the cooling and dehumidification "
        "load, they make water a strategic input rather than a background cost, and they offer very cheap solar "
        "energy that is rarely available when the crops need it."))

    s.append(P("The short answer is that vertical farming can be commercially viable in arid regions, but only "
               "in a narrow band of crops, scales and energy contracts. It is strongest for high-value, "
               "low-calorie, short-cycle crops sold close to consumers: leafy greens, herbs, microgreens and "
               "some berries. It is weak for staple calories, low-value commodity vegetables and any operation "
               "that assumes subsidised industrial power at the top of the market. The binding constraint is "
               "usually not the LED. It is the stack of capital, cooling, water, grid and market costs that "
               "must all clear a thin margin at the same time."))

    s.append(H2("1.1 Seven findings"))
    s.append(B(
        "<b>Energy intensity is large and variable.</b> Reported lettuce specific energy consumption (SEC) "
        "ranges from about 4.4 kWh/kg in a well-optimised simulated case to 18.7 kWh/kg in a more demanding "
        "simulation, while the full literature spans roughly 7 to 1000 kWh/kg once outliers, poor control and "
        "different system boundaries are included. The often-quoted commercial band is 10-18 kWh/kg; the "
        "technical benchmark for optimised lettuce is 3.1-7.4 kWh/kg [1][2][3][4]. A vertical farm that "
        "reports 4 kWh/kg and one that reports 18 kWh/kg may both be honest and still not be comparable."))
    s.append(B(
        "<b>Aridity adds a cooling penalty, not a lighting penalty.</b> In a Riyadh case study, total energy "
        "demand was 10.1 GWh/year, 86% above the Stockholm case and 38% above Naples; the optimised energy "
        "cost of lettuce was EUR 1.75/kg in Riyadh, EUR 1.35/kg in Naples and EUR 0.85/kg in Stockholm "
        "[2]. The reason is that LED heat must be removed, and hot-climate chillers run at lower efficiency. "
        "Lighting still dominates, but the marginal cost of the arid site is the HVAC train."))
    s.append(B(
        "<b>Electricity price, not electricity efficiency, is the largest swing factor in the tariff.</b> "
        "At 10 kWh/kg, the energy cost is USD 0.40/kg at USD 0.04/kWh, USD 1.20/kg at USD 0.12/kWh and "
        "USD 2.00/kg at USD 0.20/kWh. At a lettuce price of USD 1.00/kg, the last case is insolvent before "
        "labour, substrate or capital. A solar PPA at about USD 0.016/kWh is an order of magnitude below "
        "Dubai's industrial slab of 23-38 fils/kWh plus a 6-fils fuel surcharge, but the farm needs firm "
        "power at night and during dust or grid events [6][7]."))
    s.append(B(
        "<b>Water savings are real but modest in energy terms.</b> A well-run vertical farm uses about 9 L "
        "of water per kg of lettuce, against roughly 100-200 L/kg for field lettuce, a 90-95% reduction "
        "[1][5]. Desalinating that 9 L at 3 kWh/m3 costs about 0.027 kWh/kg, or 0.27% of a 10 kWh/kg farm. "
        "The energy penalty of the water saving is small; the value of the saving is strategic and local. "
        "The larger nexus risk is the carbon intensity of the grid, not the desalination electricity itself."))
    s.append(B(
        "<b>Capital intensity is the scale barrier.</b> Vertical farms are reported at EUR 2,500-3,500/m2, "
        "eight to fifteen times a high-tech greenhouse, with container systems around EUR 3,023/m2 [19]. "
        "Energy is 58-73% of operating cost in one industry breakdown, while labour ranges from 20% to "
        "400% of opex depending on crop and automation [19]. That combination makes the sector sensitive "
        "to interest rates, energy tariffs and crop prices, which is why the 2023-2025 bankruptcies "
        "clustered in a single capital cycle [18][20]."))
    s.append(B(
        "<b>The commercial cases are policy-backed and premium, not commodity-scale.</b> Bustanica in Dubai "
        "is a 330,000 sq ft, USD 40 million facility marketed at more than 1,000 tonnes of leafy greens "
        "per year and 95% less water than conventional agriculture [11]. Badia Farms operates a 4,645 m2 "
        "facility targeting 3,500 kg/day across 30 varieties and has agreed a 236,000 sq ft hybrid expansion "
        "[12][13]. Red Sea Farms is a Saudi saltwater-cooled, solar-linked operation claiming 300 L of fresh "
        "water saved per kg and a 95% saving against other agtech systems [14][15]. Pure Harvest is a "
        "hybrid greenhouse, not a pure vertical farm, with a 6,200 m2 first house and a stated UAE capacity "
        "of about 4,000 t/year [16][17]. None publishes a full audited energy-cost audit in these public "
        "sources, so they are evidence of intent and scale, not proof of unit profitability."))
    s.append(B(
        "<b>The sector is small and the failures are informative.</b> High-technology CEA is estimated at "
        "70,000 ha worldwide, of which vertical farming covers at most about 1,000 ha; total CEA is "
        "about 3.7 million ha, most of it low-tech [18]. At USD 1,500-3,500/m2, USD 30 billion of investment "
        "by 2030 implies only 850-2,000 ha of cultivated area [1]. Plenty raised about USD 940 million and "
        "was valued at about USD 1.9 billion before its value fell below USD 15 million; its California "
        "leafy-greens farm was mothballed at the end of 2024, with energy costs cited [18][20]. Those are "
        "not isolated engineering failures; they are the expected result of fixed capital, firm electricity "
        "and a produce price that does not move with cost."))

    s.append(C(
        "The one-number summary",
        "A 1,000 m2 floor, ten-tier system producing 800 t/year at 10 kWh/kg and USD 0.12/kWh spends about "
        "USD 0.96 million per year on electricity, or USD 1.20/kg. If the produce sells for USD 2.00/kg, "
        "electricity consumes 60% of gross revenue before substrate, labour, packaging, water and capital. "
        "At USD 0.04/kWh the same farm spends USD 0.32 million, or USD 0.40/kg, and the case becomes "
        "plausible for a premium leafy-green crop. The difference between those two worlds is a power "
        "contract, not a lighting breakthrough."))

    s.append(H2("1.2 What this means for different readers"))
    s.append(P("<b>For an owner or developer.</b> Model the firm power requirement, not the annual average. "
               "A solar PPA reduces the energy line only if the project can use the output, or if it can "
               "sell the surplus at a price that covers the tariff. Ask for 12 months of metered electricity, "
               "demand charges and outage data before signing a lease. Treat vendor energy claims as a "
               "range and require a measured SEC at the intended crop density and photoperiod."))
    s.append(P("<b>For an investor.</b> The risk is not that the plants will not grow. It is that the crop "
               "will not earn enough to service capital for 10-15 years. A simple test: energy cost per kg "
               "must be a small fraction of the contract price, and capex per kg of annual output must be "
               "serviceable at the interest rate the project can actually access. If either test fails, "
               "the project needs a premium price, a grant, a offtake contract or a much smaller scale."))
    s.append(P("<b>For a policymaker.</b> The most useful interventions are not subsidies for buildings. "
               "They are transparent benchmarks, renewable-power procurement that matches the load, water "
               "pricing that reflects scarcity, and disclosure requirements that force operators to report "
               "per-kg energy, water and cost. Food-security goals are real, but a food-security program "
               "that underprices electricity or water will subsidise losses rather than resilience."))
    s.append(P("<b>For a researcher.</b> The field needs arid-region, full-facility, metered data with a "
               "common boundary: crop, dry-matter content, photoperiod, PPFD, HVAC setpoints, water source, "
               "energy source, capex and opex. Most published numbers are too optimistically bounded or "
               "too site-specific to compare. A standard minimum data set would do more for the field than "
               "another simulated case study."))

    s.append(PageBreak())
    return s


def scope_method():
    s = []
    s.append(H1("2. Scope, method and evidence rules"))
    s.append(H2("2.1 Review questions"))
    s.append(P("The review asks five questions. First, what does a vertical farm physically consume per kilogram "
               "of output, and how do lighting, cooling, pumping and controls split that load? Second, how do "
               "those consumption figures change when the site is hot, dry and dusty rather than temperate? "
               "Third, what does the cost structure look like across capex, opex, energy, water, labour and "
               "capital recovery, and at what electricity price does a crop stop working? Fourth, what do "
               "actual deployments in arid regions claim, and what can a reader verify? Fifth, which barriers "
               "are technological, which are economic, and which are institutional?"))
    s.append(P("The review is deliberately not a market-sizing exercise. It does not forecast a compound annual "
               "growth rate, and it does not rank vendors. Market numbers are used only to show scale and to "
               "contextualise the small absolute footprint of indoor farming."))

    s.append(H2("2.2 Scope and exclusions"))
    s.append(P("In scope: indoor vertical farms, high-tech greenhouses with supplemental lighting, and hybrid "
               "greenhouse-vertical systems; leafy greens, herbs, microgreens, strawberries, tomatoes and "
               "other high-value crops; arid and semi-arid climates, including the Gulf, North Africa, "
               "Central Asia, the south-western United States, Australia and the Mediterranean. The report "
               "also uses temperate and cool-climate cases as comparison points because the same physics "
               "and cost structure apply."))
    s.append(P("Out of scope: aquaculture and aquaponics as a standalone business, livestock, staple-cereal "
               "production at commercial scale, detailed food-safety regulation, building-code compliance, "
               "tax treatment, and vendor procurement negotiation. The report mentions these only where they "
               "change the energy or cost conclusion. It does not recommend a specific site, technology or "
               "contract."))

    s.append(H2("2.3 Evidence hierarchy and labels"))
    s.append(P("Sources are used in the following order: peer-reviewed studies and government statistical "
               "publications first; operator press releases and fact sheets second; trade and industry analysis "
               "third; news reports only for events (bankruptcies, openings, acquisitions) that primary sources "
               "do not state. Every numeric claim carries a bracketed source. Where the source gives a range, "
               "the range is retained. Where this report calculates a value, the calculation is labelled "
               "<i>estimate</i> and the inputs are shown in Appendix A."))
    rows = [
        ["Peer-reviewed / government", "Measured or modelled data with a stated method", "Preferred for benchmarks; check system boundary"],
        ["Operator / vendor", "Scale, output, water-saving and investment claims", "Directionally useful; not audited; treat as vendor-reported"],
        ["Trade / industry", "Market context, capex ranges, profitability surveys", "Useful for ranges; methodology often opaque"],
        ["News", "Events: bankruptcy, opening, acquisition, contract", "Use for dates and facts, not for performance"],
        ["This report", "Calculations and synthesis", "Labeled estimate; inputs in Appendix A"],
    ]
    s.extend(T("Table 3. Evidence labels and what they support.",
               ["Source type", "What it can support", "What it cannot support"], rows,
               [38 * mm, 70 * mm, 62 * mm], font=7.2))

    s.append(H2("2.4 How the numbers were checked"))
    s.append(P("Three checks were applied. First, unit consistency: all energy figures were converted to "
               "kWh per kg of fresh edible weight unless the source explicitly reports dry matter; the few "
               "dry-matter results are identified. Second, boundary consistency: where a study reports only "
               "lighting, the report says so and does not compare it with a full-facility figure. Third, "
               "price consistency: electricity is reported in USD per kWh at the reference exchange rate "
               "used in the calculation, and local tariffs are reported in their local currency with the "
               "conversion shown where a conversion was made."))
    s.append(P("The illustrative cost stack in Section 5 is not a quote and not a forecast. It is a transparent "
               "arithmetic model with stated inputs, designed to show which variables matter. The regional "
               "scores in Figure 3 are analyst judgments for orientation, not measured indices."))

    s.append(H2("2.5 What this report cannot tell you"))
    s.append(P("It cannot tell you whether a specific site will be profitable. Site-specific output depends on "
               "crop variety, planting density, photoperiod, HVAC design, humidity control, air quality, "
               "labour productivity, contract terms and local prices. It cannot tell you the true cost of "
               "a vendor's system without an audited invoice, a utility bill and a measured yield. And it "
               "cannot resolve the difference between a simulated optimized case and a full facility that "
               "runs 24 hours a day with maintenance, cleaning, cold storage and staff."))
    s.append(PageBreak())
    return s


def arid_context():
    s = []
    s.append(H1("3. Why arid regions are a distinct case"))
    s.append(P("“Arid” is not a single climate. The Gulf coast is hot, humid in summer and salt-laden; "
               "Saudi Arabia and Jordan are hot and dry with extreme daytime peaks; North Africa ranges from "
               "coastal Mediterranean to hyper-arid interior; Central Asia is continental, windy and saline; "
               "the south-western United States has water markets and a grid that is not uniform; Australia has "
               "high solar resources and expensive water in some basins; the Mediterranean coast has mild "
               "winters but hot summers and irrigation pressure. A technology that works in one may fail in "
               "another because the cooling load, water source, electricity tariff and market size differ."))

    s.append(H2("3.1 Water is the binding constraint"))
    s.append(P("Agriculture accounts for roughly 70% of freshwater withdrawals worldwide [9]. In the Middle East "
               "and North Africa, the average water-stress level is reported at 820%, meaning annual withdrawals "
               "are about eight times renewable supply; more than 60% of the region's population lives in "
               "areas of high water stress [10]. The World Bank and UN agencies describe 2.4 billion people as "
               "living in water-stressed countries, and 2.1 billion people as lacking safely managed drinking "
               "water in 2024 [9][10]. These are not abstractions: they set the political and economic value "
               "of water, and they make desalination, reuse and efficiency strategic investments."))
    s.append(P("For a vertical farm, the water argument is usually framed as a 90-95% reduction. That is real, "
               "but it must be stated precisely: the comparison depends on the crop, the growing system, the "
               "recycling rate and the boundary. A lettuce crop in a recirculating hydroponic system may use "
               "9-22 L/kg, against 100-200 L/kg in an open-field system [1][5]. A greenhouse that uses "
               "evaporative cooling can use more water per kilogram than a closed indoor system in some climates. "
               "The claim “95% less water” is therefore a system-level claim, not a universal law."))

    s.append(H2("3.2 Energy is cheap to generate and expensive to consume"))
    s.append(P("Arid regions have some of the best solar resources on Earth. Dubai's Mohammed bin Rashid Al "
               "Maktoum Solar Park awarded a 1,800 MW phase at USD 1.62154 cents/kWh, a world-record low "
               "for the park and among the lowest solar tariffs anywhere [7]. That price is an independent "
               "power producer's levelised cost, not a retail tariff. Dubai's industrial electricity tariff "
               "is 23 fils/kWh for the first 10,000 kWh per month and 38 fils/kWh above that, plus a 6-fils "
               "fuel surcharge and 5% VAT; the industrial all-in range is therefore about 29-44 fils/kWh, "
               "roughly USD 0.079-0.120/kWh [6]. The gap between the solar PPA and the retail tariff is the "
               "economic prize, and the gap is not automatically capturable by a farm that needs light and "
               "cooling around the clock."))
    s.append(P("This is the central energy-economics tension in arid regions. Solar is abundant at noon; "
               "lettuce and herbs need a photoperiod; cooling is needed in the afternoon; and the grid "
               "must be reliable at night. A vertical farm can be an excellent partner for solar if it has "
               "storage, flexible load or a power purchase agreement with a firm component. It is a poor "
               "partner if it assumes it can draw 100% of its energy at the solar price at 2 a.m."))

    s.append(H2("3.3 Food security and import dependence"))
    s.append(P("The UAE imports over 90% of its food, and Saudi Arabia and several Gulf states pursue "
               "food-security policies that include domestic production, strategic reserves and foreign "
               "investment [20]. Vertical farming is attractive in that context because it can produce "
               "perishable, high-value crops close to consumers, reduce transport and spoilage, and signal "
               "domestic capability. It is not a solution to calorie self-sufficiency: the energy and capital "
               "requirements per calorie are far higher than for field crops. The policy question is therefore "
               "what a region wants to localise: fresh herbs and salad for a premium market, or staple calories "
               "for the whole population. The first is economically plausible; the second is not, with current technology."))

    s.append(H2("3.4 Four arid archetypes"))
    rows = [
        ["Gulf states (UAE, Saudi, Qatar, Kuwait, Bahrain, Oman)", "Hyper-arid to arid; hot, humid coastal summers; desalinated water; very high solar insolation", "Retail industrial 23-38 fils/kWh plus 6-fils surcharge; solar PPAs at ~1.6 cents/kWh", "Bustanica, Badia Farms, Red Sea Farms, Pure Harvest", "Cooling, water cost, policy support, small but wealthy markets"],
        ["North Africa (Morocco, Egypt, Algeria, Tunisia)", "Arid to semi-arid; coastal mild, interior hot; groundwater and irrigation stress; large solar potential", "Variable; often industrial tariffs below Gulf retail, with subsidy reform risk", "Greenhouse and hybrid systems; fewer full vertical farms", "Groundwater depletion, energy subsidy reform, water allocation"],
        ["Central Asia (Kazakhstan, Uzbekistan, Turkmenistan, Tajikistan)", "Continental arid; wind, salinity, Soviet-era irrigation legacy; Amu Darya/Syr Darya pressure", "State-influenced tariffs; solar potential; aging infrastructure", "Limited commercial vertical farming; greenhouse and greenhouse-adjacent projects", "Salinity, drainage, water-sharing, grid reliability"],
        ["South-western United States (Arizona, Nevada, California)", "Arid to semi-arid; Colorado River shortage; high land and water values; strong solar and grid", "Commercial industrial tariffs, often USD 0.06-0.15/kWh depending on state and load", "Some indoor and greenhouse operations; aerospace and technology capital", "Water rights, land cost, grid interconnection, labour"],
        ["Australia (Perth, Adelaide, Melbourne fringe)", "Semi-arid to arid in the south and west; high solar; water restrictions in some basins", "Industrial tariffs above the US; high solar feed-in and PPA growth", "Greenhouses and some indoor operations", "Water, labour, distance to market, capital"],
        ["Mediterranean coast (Spain, Italy, Greece, Turkey, Israel)", "Semi-arid to arid; hot dry summers, mild winters; intensive greenhouse tradition", "Industrial tariffs vary widely; Spain has had wholesale price spikes", "High-tech greenhouses and some vertical farms", "Irrigation, energy prices, competition from Dutch and Moroccan greenhouses"],
    ]
    s.extend(T("Table 4. Arid-region archetypes and dominant constraints.",
               ["Archetype", "Climate and water", "Energy context", "Dominant systems / examples", "Key barrier"], rows,
               [28 * mm, 32 * mm, 32 * mm, 38 * mm, 40 * mm], font=6.7))

    s.append(img(os.path.join("vf_figs", "fig_regional.png")))
    s.append(P("Figure 1. Regional barrier profile. Scores are analyst judgments for orientation, not measured "
               "indices; they summarise the qualitative discussion in Sections 7 and 9.", tiny))

    s.append(H2("3.5 What “arid-adapted” should mean"))
    s.append(P("An arid-adapted system is not simply a vertical farm with more insulation. It is a system "
               "designed around four local constraints: a water source that is accounted for in the cost and "
               "carbon balance; a cooling strategy that uses the dry air without wasting water; an energy "
               "strategy that matches the solar resource to the load; and a market that can absorb the output "
               "at a price that covers the cost. A system that ignores one of those is not arid-adapted; it "
               "is a temperate-climate farm relocated to a difficult site."))
    s.append(PageBreak())
    return s