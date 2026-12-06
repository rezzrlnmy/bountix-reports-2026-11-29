# -*- coding: utf-8 -*-
"""Front matter, executive summary and sections 1-3."""
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Spacer, KeepTogether, Image
from bnd_lib import (h1, h2, h3, bullets, table, source, note, callout, kpi_row,
                    ValueChainFlow, TOC, S, P, B)
import bnd_data as d

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmxauqouv00jwo30xp8gwzrli.pdf"


def contents():
    return [
        Spacer(1, 2),
        P("Contents", "h1"),
        __import__("bnd_lib").HRule(),
        Spacer(1, 6),
        P("This report is organised around the order's five deliverables: a transparent LCOA model, "
          "cost trajectories, transport and storage options, a trade-route feasibility assessment, and a "
          "ranked list of near-term corridors. A project status table and a source register close the document.",
          "lead"),
        Spacer(1, 6),
        TOC(),
        Spacer(1, 10),
        P("How to read the numbers", "h2"),
        P("Three kinds of number appear. <b>Published figures</b> are attributed to a named source in the text and "
          "again in Annex A. <b>Modelled figures</b> are produced by the transparent arithmetic in Annex B and are "
          "labelled estimates; they are not forecasts of contractual prices. <b>Indicative ranges</b> show the spread "
          "across published studies and are not single-point predictions. Where a source gives a range and the model "
          "uses the midpoint, that choice is stated.", "body"),
        P("All costs are in 2025-2026 US dollars unless a year is stated. Ammonia is measured as NH3, hydrogen as H2, "
          "and energy on a lower heating value (LHV) basis. Delivered cost means FOB plant gate plus ocean freight plus "
          "3% insurance and brokerage; it excludes import duties, port handling at the destination and the buyer's "
          "own cracking or utilization costs.", "body"),
        PageBreak(),
    ]


def executive_summary():
    rows = d.ranking()[:8]
    rank_rows = []
    for r in rows:
        rank_rows.append([r[0], r[1], r[2], r[3], r[4], r[5], r[6]])
    out = [
        PageBreak(),
        P("Executive summary", "h1"),
        __import__("bnd_lib").HRule(),
        Spacer(1, 4),
        P("Green ammonia is a technically proven product and an unfinished commercial one. The chemistry, the "
          "electrolyser and the liquefaction chain all work; the constraint is the price of the renewable electricity "
          "and capital that sits behind them, plus the absence of a market that will pay a durable premium for "
          "low-carbon molecules. This report models that gap for twelve production hubs and eighteen trade routes, "
          "and separates what is pilot-feasible now from what requires the 2030-2035 cost curve to deliver.",
          "lead"),
        Spacer(1, 4),
        kpi_row([
            ("USD 728/t", "Base-case LCOA, Yanbu, 2026"),
            ("USD 678-1,094/t", "Range across twelve hubs"),
            ("USD 718-984/t", "Delivered corridor cost"),
            ("USD 490/t", "Conventional ammonia, CFR NW Europe"),
        ]),
        Spacer(1, 6),
        h2("Five findings"),
        h3("1. The base case is not competitive on delivered cost, but the gap is narrower than headline headlines suggest"),
        P("The base case (USD 18/MWh power, USD 2,000/kW installed electrolyser, 60% load factor, 64% stack efficiency) "
          "gives an LCOA of <b>USD 728/t</b> at Yanbu. Conventional ammonia is modelled at <b>USD 490/t</b> CFR "
          "North-West Europe, a premium of <b>USD 238/t</b> or 49%. Published ranges for green ammonia "
          "(USD 600-1,200/t) bracket the base case, which is a useful check on the model rather than a surprise.",
          "body"),
        h3("2. Capital cost matters more than stack cost, and electricity matters more than both"),
        P("At the base parameters, installed electrolyser capital and its balance of plant contribute about "
          "<b>61%</b> of LCOA, electricity about <b>23%</b>, and synthesis plus liquefaction about <b>16%</b>. A "
          "USD 30/kW reduction in installed cost moves LCOA by about USD 11/t; a USD 10/MWh move in power price "
          "moves it by about USD 93/t. The policy priority is therefore deployment and low cost of capital, not "
          "stack subsidies alone. Published installed costs for outside China were USD 1,900-2,500/kW in 2025, "
          "against USD 500-1,100/kW in China (IEA, Global Hydrogen Review 2026)."),
        h3("3. Shipping is not the binding constraint for most corridors; project bankability is"),
        P("At modelled 50,000 t parcels and a USD 50,000/day charter, freight is <b>USD 13-52/t</b> on the European "
          "routes and <b>USD 12-34/t</b> on Asian routes. The Suez toll, not the voyage, is what makes the "
          "Egypt and Red Sea sailings expensive: it adds roughly USD 24/t before the 15% chokepoint surcharge. "
          "The real bottleneck is that only 10.8 Mt of low-carbon ammonia capacity had reached FID against "
          "328 Mt announced (S&P Global, June 2026), and of the 41 ordered ammonia carriers, deliveries are "
          "spread to 2027-2029."),
        h3("4. The best-ranked corridors are short-haul and resource-led, not the flagship long-haul projects"),
        P("Ranking all eighteen routes on delivered cost gives Duqm-Singapore at <b>USD 718/t</b>, "
          "Duqm-Rotterdam at <b>USD 750/t</b>, Yanbu-Singapore at <b>USD 769/t</b> and Yanbu-Rotterdam at "
          "<b>USD 800/t</b>. The Australian and Brazilian long-haul routes rank last (USD 933-984/t) because "
          "they combine higher hub costs with 18,000-18,500 km sea legs. For EU fertilizer, the practical "
          "shortlist is Duqm-Rotterdam and Yanbu-Rotterdam; for East Asian power and fertilizer, Duqm and "
          "Yanbu to Singapore."),
        h3("5. 2026-2028 is a contract business; 2030-2035 is a scale business"),
        P("The base case falls to <b>USD 640/t by 2030</b> and <b>USD 545/t by 2035</b>; a low scenario reaches "
          "USD 460/t by 2035 and a high scenario stays at USD 880/t. Only the low scenario crosses the "
          "USD 490/t benchmark, and only on the best-resource sites. Near-term trade therefore has to be "
          "carried by offtake structures, auctions or premium pricing: the H2Global Ain Sokhna contract was "
          "awarded at EUR 1,000/t delivered (net product EUR 811/t) for 2027-2033, and Q1 2026 green ammonia "
          "fetched about USD 860/t CFR Germany. Those prices are not evidence of a free-market parity; they are "
          "evidence that subsidised demand will clear the gap for a defined volume."),
        Spacer(1, 4),
        h2("Ranked near-term corridors (top eight by delivered cost)"),
        table(["Route", "Origin", "Destination", "FOB USD/t", "Freight USD/t", "Delivered USD/t", "Premium vs USD 490/t"],
              rank_rows, [0.55, 1.05, 1.35, 0.8, 0.85, 0.95, 1.15],
              align=["L", "L", "L", "R", "R", "R", "R"]),
        source("Modelled by the author using the parameters in Annex B; freight from the route model (USD 50,000/day, "
               "15 knots, 3.5 port days, USD 1.2m Suez toll, 15% Red Sea surcharge where applicable, 8% charter margin). "
               "FOB is the hub LCOA. Conventional ammonia benchmark USD 490/t CFR NW Europe (Platts, cited in 2026 press reporting)."),
        h2("What would change the view"),
        bullets([
            "<b>Installed cost below USD 1,400/kW</b> with a 60% load factor: base LCOA falls by about USD 134/t to "
            "USD 594, within 21% of the fossil benchmark on a FOB basis.",
            "<b>Power at USD 25/MWh</b> with USD 2,000/kW: LCOA falls to about USD 663, a 37% premium rather than 49%.",
            "<b>A offtake premium of USD 150/t</b> makes the Duqm and Yanbu European contracts bankable at 2026 "
            "costs; that is roughly the spread between the H2Global delivered price and conventional ammonia.",
            "<b>Suez disruption or a sustained 100% increase in chokepoint surcharges</b> raises European delivered "
            "cost by USD 30-60/t and would re-rank the Egyptian and Red Sea routes downward.",
            "<b>A 2030 all-announced cost outcome</b> (USD 1,100-1,500/kW) is the difference between a USD 640/t "
            "base case and a USD 540/t low case, and between a 30% and a 7% premium to fossil ammonia.",
        ]),
        note("The analysis is a screening model, not a project appraisal. It excludes working capital, financing fees, "
             "decommissioning, ammonia storage at the plant, destination handling and any hydrogen or ammonia leakage. "
             "It should not be used to approve a specific project."),
        PageBreak(),
    ]
    return out


def section_1():
    return [
        *h1("1", "Scope, method and evidence base",
           "What was asked, what was reviewed, and how the estimates are bounded"),
        h2("1.1 Question and scope"),
        P("The order asks for an assessment of the cost competitiveness of green ammonia against incumbent fuels and "
          "an evaluation of logistics feasibility for major export-import corridors supporting heavy-industry "
          "decarbonization. The scope covers the value chain from renewable electricity generation through "
          "electrolysis, ammonia synthesis, liquefaction or compression, ocean shipping, and import terminal "
          "handling. It covers Chile, Australia and the Middle East as production clusters and Europe and East "
          "Asia as demand centres, with West Africa and the Americas as additional candidates.", "body"),
        P("The report is a screening and ranking exercise. It is not a feasibility study for a named project: it does "
          "not model site-specific wind and solar resource, seabed conditions, permit timelines, local content, "
          "or the creditworthiness of a specific offtaker. Those steps are necessary before financial close, and "
          "the shortlist here is designed to concentrate that work rather than replace it.", "body"),
        h2("1.2 Method in five steps"),
        bullets([
            "<b>Parameterisation.</b> Electrolyser installed cost, stack efficiency, electricity price, load factor, "
            "synthesis cost and liquefaction cost were set from published ranges, with the base case chosen at the "
            "central value and one-way sensitivities at plausible extremes.",
            "<b>Levelised cost.</b> LCOA is the sum of electrolyser electricity, levelised electrolyser capital and "
            "fixed operating cost, synthesis cost, and liquefaction or compression cost. The capital charge uses a "
            "20-year annuity factor at an 8% real discount rate (CRF 0.1019), consistent with the IEA assumption "
            "range of 6-20% and with a mid-range industrial cost of capital.",
            "<b>Hub adjustment.</b> Twelve hubs are modelled with distinct electricity prices, installed costs and "
            "load factors. Hubs are resource and logistics archetypes, not announced projects.",
            "<b>Route model.</b> Sea distance, steaming time at 15 knots, 3.5 port days, charter day rate, Suez "
            "toll, Red Sea surcharge and an 8% charter margin produce freight per tonne. The route set covers "
            "18 lanes between eleven production nodes and five demand nodes.",
            "<b>Ranking and stress.</b> Routes are ranked by delivered cost to the demand centre. A separate "
            "sensitivity grid tests power price, capital cost, load factor, efficiency, synthesis cost and "
            "liquefaction cost, and a qualitative risk register covers physical, regulatory, commercial and "
            "logistics bottlenecks.",
        ]),
        h2("1.3 Evidence base and its limits"),
        P("The evidence base is public and dated. It includes the IEA Global Hydrogen Review 2025 and 2026, the IEA "
          "assumptions annex, IRENA's renewable ammonia and renewable power cost publications, the Ammonia Energy "
          "Association's Low-Emission Ammonia Data (LEAD) reports, UNFCCC supplementary methodology material, "
          "Clifford Chance's state-of-the-market review, independent shipping and maritime-fuel analyses, and "
          "2026 price reporting cited in trade press. A consolidated register with URLs is in Annex A.", "body"),
        P("Three limits matter. First, announced project costs are rarely audited; FID-stage costs are better "
          "evidence than announcement costs, and the report uses FID anchors where they exist. Second, green "
          "ammonia prices are thin and often depend on a subsidy or offtake contract, so a traded price is not "
          "the same as a cost. Third, shipping freight is cyclical: the model uses a 2025-2026 day rate and "
          "does not forecast freight rates, so route costs should be read as structure, not as a 2026 quote.", "body"),
        callout("Reading convention: a figure stated as \"modelled\" is an output of Annex B and is labelled as an "
                "estimate throughout. A figure stated as \"published\" comes from a named source. Where the two are "
                "compared, the comparison is the argument, not a claim that the model is authoritative."),
        h2("1.4 Deliverable map"),
        table(["Deliverable", "Where it sits", "Evidence standard"],
              [["Cost curve projections", "Sections 3-5 and Figure 1-4", "Published anchors plus transparent interpolation"],
               ["Sensitivity analyses", "Section 4.4 and Table 4.3", "One-way plus combined hub variation"],
               ["Trade flow diagrams", "Section 7.4 and Figures 5-6", "Route arithmetic and schematic topology"],
               ["Risk assessment of logistics bottlenecks", "Section 9", "Likelihood-impact register with mitigations"],
               ["Ranked near-term corridors", "Sections 7.3 and 7.5", "Delivered cost, then qualitative fit"]],
              [1.65, 2.15, 2.45], align=["L", "L", "L"]),
        source("Author's structure. Page references in the contents are generated at build time."),
        PageBreak(),
    ]


def section_2():
    return [
        *h1("2", "The value chain: stages, losses and the cost stack",
           "Where the cost is created, and where the energy is lost"),
        h2("2.1 Chain map"),
        P("Green ammonia has five economic stages. Renewable generation supplies electricity, possibly with storage "
          "or curtailment management. The electrolyser splits water into hydrogen and oxygen at 50-55 kWh per kg of "
          "hydrogen. Synthesis combines hydrogen with nitrogen from the air at 0.55-0.75 MWh per tonne of ammonia, "
          "with purification and water treatment added. Liquefaction or compression prepares the product for "
          "shipping, and the vessel moves it to a terminal that may include a storage tank, a loading arm and, for "
          "some buyers, cracking back to hydrogen.", "body"),
        P("The chain's defining feature is that energy is lost twice: once in electrolysis (about 20-30% against "
          "LHV, depending on stack efficiency) and again in synthesis, liquefaction and transport. A tonne of "
          "ammonia carries about 5.17 MWh of LHV; the renewable electricity required to make it is roughly 9-11 "
          "MWh at the plant gate before liquefaction. This is why green ammonia is an energy-intensive product "
          "and why power price dominates the cost stack.", "body"),
        ValueChainFlow(),
        source("Author's schematic. Energy and cost ranges are drawn from IEA (Global Hydrogen Review 2025 and 2026), "
               "IRENA (Innovation Outlook: Renewable Ammonia, 2022) and the parameter set in Annex B."),
        h2("2.2 Stage-by-stage cost and loss profile"),
        table(["Stage", "Energy input / output", "Cost driver", "Indicative share of LCOA", "Main uncertainty"],
              [["Renewable generation", "9-11 MWh electricity per t NH3",
                "LCOE, capacity factor, curtailment", "20-30%", "Resource quality and offtake for power"],
               ["Electrolyser", "50-55 kWh per kg H2",
                "Installed CAPEX, stack life, O&M", "40-55%", "Installed cost outside China; utilisation"],
               ["Synthesis", "0.55-0.75 MWh/t plus heat",
                "Energy, catalysts, water treatment", "6-12%", "Scale and heat integration"],
               ["Liquefaction / compression", "0.4-1.0 MWh/t",
                "Refrigeration, boil-off, loading", "5-12%", "Storage mode and boil-off assumptions"],
               ["Ocean shipping", "Bunker fuel; 5-30 days",
                "Day rate, distance, tolls, port time", "3-10%", "Charter market and chokepoint risk"],
               ["Import and cracking", "0.5-1.5 MWh/t if cracked",
                "Terminal, recompression, cracking", "5-15%", "Whether the buyer wants NH3 or H2"]],
              [1.15, 1.55, 1.45, 1.15, 1.45], align=["L", "L", "L", "L", "L"]),
        source("Author's allocation from the model in Annex B; shares are indicative for the base case and shift with "
               "hub parameters. IEA Global Hydrogen Review 2025 and 2026 for energy requirements and CAPEX ranges."),
        h2("2.3 Why ammonia rather than hydrogen or methanol"),
        P("Ammonia is the cheapest established way to move hydrogen at scale because it is liquid at -33 C at "
          "atmospheric pressure, or at 8-10 bar at ambient temperature, and because the global tanker and "
          "terminal base was built for it. Hydrogen must be liquefied at -253 C or compressed to 350-700 bar, "
          "both of which add cost and energy. Methanol is easier to handle but requires carbon or CO2 and is "
          "less energy-dense per unit volume. For fertilizer, ammonia is the molecule, not a carrier. For shipping, "
          "ammonia's advantage is that a dual-fuel engine can burn it with a small pilot fuel, at the cost of "
          "safety design, NOx and N2O controls and a new bunker standard.", "body"),
        P("The trade-off is that the buyer must want ammonia. A fertilizer plant can use it directly. A refinery "
          "or power buyer may need cracking, which costs 25-40% of the ammonia energy value and adds a terminal "
          "asset. That is why the same molecule can be a barrel of substitute fuel in one corridor and a "
          "low-value commodity in another: the value is created by the offtaker's process, not by the molecule.", "body"),
        h2("2.4 Conversion losses in numbers"),
        table(["Link", "Efficiency or loss", "Per tonne NH3", "Comment"],
              [["Electricity to hydrogen (64% LHV)", "36% loss", "About 3.6 kWh per kg NH3 equivalent",
                "Stack efficiency is the single most sensitive technical parameter"],
               ["Hydrogen to ammonia (synthesis + purification)", "85-90%", "0.55-0.75 MWh/t",
                "Heat integration can recover much of the compression duty"],
               ["Ammonia to liquid (liquefaction)", "85-92%", "0.4-1.0 MWh/t",
                "Storage at -33 C avoids compression energy but adds refrigeration"],
               ["Laden voyage", "98-99.5% retained", "Boil-off 0.1-0.3%/day",
                "Depends on tank type, loading and ambient conditions"],
               ["Unloading and terminal handling", "95-98%", "0.02-0.05 USD/t plus energy",
                "Often the largest unmeasured cost in early projects"]],
              [1.85, 1.35, 1.65, 2.35], align=["L", "L", "L", "L"]),
        source("Author's compilation from IEA (Global Hydrogen Review 2025), IRENA (Innovation Outlook: Renewable "
               "Ammonia, 2022) and standard ammonia plant engineering practice. Figures are indicative ranges."),
        note("The 2.17 tonnes of ammonia per tonne of VLSFO energy content follows from LHV values of 5.17 and "
             "11.20 MWh/t. It is why a fuel-price comparison must be per gigajoule or per tonne of energy, not per "
             "tonne of molecule."),
        PageBreak(),
    ]


def section_3():
    return [
        *h1("3", "Electrolyser and renewable power cost trajectories",
           "What has actually fallen, what has not, and what the 2030 anchor implies"),
        h2("3.1 The electrolyser cost picture"),
        P("Electrolyser installed cost is the second-largest cost line after electricity. The IEA's Global Hydrogen "
          "Review 2026 reports that in 2025 the cost of installing an alkaline electrolyser outside China remained "
          "broadly in line with 2024 at <b>USD 1,900-2,500/kW</b>, while a Chinese electrolyser installed in "
          "China cost <b>USD 500-1,100/kW</b>. The 2025 review had put the outside-China range at USD 2,000-2,600/kW "
          "and the China range at USD 600-1,200/kW for 2024. The direction is clear: the outside-China cost has "
          "been sticky, and the gap with China has narrowed because EPC and contingency, not the stack, dominate "
          "installed cost.", "body"),
        P("That distinction is the core of the cost story. Stacks are 15-20% of installed CAPEX and balance of "
          "plant another 25-30%; the rest is engineering, procurement, construction and contingency, which is "
          "site-specific. A cheaper stack shipped to a high-cost EPC market saves less than the sticker price "
          "suggests. The IEA estimates that installing Chinese electrolysers outside China costs USD 1,500-2,450/kW "
          "rather than the USD 600-1,200/kW China-to-China figure, and that the full project CAPEX reduction "
          "from a Chinese stack is roughly 20%, with hydrogen cost savings even lower because electricity is a "
          "large share of the bill.", "body"),
        table(["Parameter", "2024", "2025", "2030 FID-based", "2030 all-announced", "Source"],
              [["Outside-China installed CAPEX (USD/kW)", "2,000-2,600", "1,900-2,500", "1,500-1,900", "1,100-1,500", "IEA GHR 2025, 2026"],
               ["China installed CAPEX (USD/kW)", "600-1,200", "500-1,100", "450-900 (global average)", "n/a", "IEA GHR 2025, 2026"],
               ["Stack share of installed CAPEX", "15-20%", "15-20%", "15-20%", "15-20%", "IEA GHR 2025"],
               ["Balance-of-plant share", "25-30%", "25-30%", "25-30%", "25-30%", "IEA GHR 2025"],
               ["EPC and contingency share", "more than half", "more than half", "more than half", "more than half", "IEA GHR 2025, 2026"],
               ["Assumed stack efficiency (LHV)", "63%", "64%", "64%", "64%", "IEA GHR 2025 annex"]],
              [1.95, 0.85, 0.85, 1.05, 1.15, 1.35], align=["L", "R", "R", "R", "R", "L"]),
        source("IEA, Global Hydrogen Review 2025, Chapter 3 and assumptions annex; IEA, Global Hydrogen Review 2026, "
               "Chapter 3. Ranges are as published. The 2030 columns are IEA STEPS-based estimates for projects "
               "that have reached FID and for the full announced pipeline respectively."),
        h2("3.2 What the cost trajectory implies"),
        P("The IEA's 2030 FID-based outside-China range of USD 1,500-1,900/kW is a 30% reduction from 2025; the "
          "all-announced range of USD 1,100-1,500/kW implies up to a 50% reduction but is described by the IEA as "
          "unlikely to be achieved because deployment is running behind the announcement pipeline. For modelling, "
          "that distinction is the difference between a 2030 base case and a 2030 optimistic case, and it is "
          "carried into the trajectory in Section 5.", "body"),
        P("The practical implication for a developer is that a 2026 FID should be underwritten to the FID-based "
          "range, not the announcement range. A project that assumes USD 1,200/kW in 2028 is relying on a cost "
          "reduction that the IEA associates with full deployment of the announced pipeline, which requires "
          "exactly the volume the project is trying to create. That circularity is the central financing problem "
          "in the sector.", "body"),
        h2("3.3 Renewable power: the other half of the equation"),
        P("IRENA's 2024 renewable cost review puts the global weighted-average LCOE at USD 0.034/kWh for new "
          "onshore wind and USD 0.043/kWh for new utility-scale solar PV, with offshore wind at USD 0.079/kWh. "
          "Those are global averages weighted by actual commissioning. Best-resource projects in Chile, Morocco, "
          "Australia, Oman and Chile's solar corridors can reach materially lower levels, while high-latitude or "
          "intermittent-poor sites can exceed them. IRENA's renewable ammonia outlook estimates production at "
          "USD 720/t at the best sites today, falling to USD 480/t by 2030 and USD 310/t by 2050, and notes that "
          "an electricity price below USD 20/MWh is required to compete with fossil ammonia.", "body"),
        P("The power-price sensitivity is brutal because electrolysis is a near-continuous load. At 52 kWh per kg "
          "H2 and a 0.60 load factor, each USD 10/MWh of power price adds about USD 93/t of ammonia. A site that "
          "achieves USD 20/MWh has a structural cost advantage that a stack-cost improvement of USD 500/kW cannot "
          "match. This is why the report treats resource quality as a first-order variable and why the best-ranked "
          "corridors are resource-led rather than scale-led.", "body"),
        table(["Power option", "Indicative LCOE (USD/MWh)", "Role in the chain", "Main constraint"],
              [["Best-site solar PV", "20-40", "Daytime electrolyser load, with storage or hybrid",
                "Night-time supply, curtailment, offtake"],
               ["Best-site onshore wind", "25-45", "Base load with storage or flexible grid",
                "Seasonality, grid connection, land"],
               ["Hybrid solar-wind with storage", "35-60", "Firm-ish supply for a dedicated plant",
                "Capital cost, storage cycling, complexity"],
               ["Offshore wind", "60-90", "High-capacity-factor supply for large plants",
                "Cost, installation, transmission"],
               ["Grid-connected with renewable attribute", "50-150", "Bridge capacity, blending, RFNBO compliance",
                "Additionality, hourly matching, price volatility"]],
              [1.75, 1.45, 1.85, 2.15], align=["L", "R", "L", "L"]),
        source("IRENA (2025), Renewable Power Generation Costs in 2024, for global weighted averages; the range "
               "column is the author's interpretation of best-to-average resource and technology cases, not a "
               "single published dataset."),
        h2("3.4 What the cost trajectory does not capture"),
        P("Three omissions are material. First, cost of capital: an 8% real discount rate is a mid-range industrial "
          "assumption, but a project with a construction loan and a single offtaker may face a higher effective "
          "cost, while an infrastructure fund with a long-tenor commitment may face a lower one. A 2-point change "
          "in the discount rate moves LCOA by roughly 8-12%. Second, curtailment and mismatch: if the electrolyser "
          "runs at a discount to LCOE when power is cheap, the effective power cost can be lower than the headline "
          "LCOE, but the load factor falls and capital cost per tonne rises. Third, subsidy and tax-credit design: "
          "grant-funded CAPEX changes the project economics without changing the physical cost, and should be "
          "modelled separately if the purpose is to assess commercial viability.", "body"),
        PageBreak(),
    ]
