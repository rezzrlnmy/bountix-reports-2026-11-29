# -*- coding: utf-8 -*-
"""Section 5: cost structure and energy economics."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("5. Cost structure and energy economics"))
    s.append(P(
        "The energy physics of Section 4 becomes money only when it is combined with a price per kilowatt-hour, "
        "a capex per square metre, a yield per square metre and a price per kilogram. This section assembles "
        "those inputs, shows how sensitive the result is to each one, and separates what is known from what "
        "is assumed. The central result is uncomfortable for a low-value crop and manageable for a high-value "
        "one: at an industrial electricity price, energy alone can consume most or all of the gross margin "
        "on lettuce, while herbs and microgreens have enough revenue per kilowatt-hour to absorb a much "
        "higher energy cost."))

    s.append(H2("5.1 The cost architecture"))
    s.append(P("A vertical farm has two broad cost blocks. <b>Capital expenditure (capex)</b> covers the "
               "building shell, racking, growing zones, LED fixtures and drivers, HVAC and dehumidification, "
               "pumps, piping, electrical infrastructure, controls, automation, cold storage and commissioning. "
               "<b>Operating expenditure (opex)</b> covers electricity, water, nutrients and substrate, "
               "labour, packaging and transport, maintenance, insurance, rent, security, software and "
               "financing costs. Energy is not always the largest opex line; labour can be larger in labour-intensive "
               "crops and in low-automation facilities. But energy is the largest controllable line and the one "
               "most sensitive to climate and tariff."))
    s.append(P("Industry breakdown reported in a 2024 review puts energy at 58-73% of operating cost in "
               "vertical farming, compared with 5-34% in greenhouses, while labour ranges from 20% to 400% "
               "of opex depending on crop and automation; greenhouses show 14-39% labour and 5-34% energy "
               "[19]. Those ranges are wide because the systems are different. The lesson is that a vertical "
               "farm is not simply a greenhouse with more racks; it changes the cost mix toward energy and "
               "capital and away from land."))
    rows = [
        ["Building shell and finishing", "Often a small share in modular farms; large in permanent buildings", "Varies with indoor vs container vs building"],
        ["Racking, growing zones and climate control", "A major share; cooling and dehumidification are expensive", "8-15x a high-tech greenhouse per m2"],
        ["LED fixtures and drivers", "Large and increasingly efficient; spectrum and efficacy vary", "Replacement life of several years"],
        ["HVAC, dehumidification and pumps", "Large in hot climates; depends on COP and humidity control", "Scales with heat rejection and latent load"],
        ["Electrical infrastructure and controls", "Large; must support peak load and redundancy", "Depends on grid connection and backup"],
        ["Substrate, nutrients and water treatment", "Often a modest share per kg, but high in some systems", "Depends on recirculation and crop"],
        ["Labour", "Highly variable; 20-400% of opex in the review", "Crop, automation, country"],
        ["Packaging, transport and cold chain", "Often a modest share for local premium crops; larger for distant markets", "Market distance and shelf life"],
        ["Maintenance, insurance, rent, software, financing", "Recurring and often underestimated in early models", "Lease terms, interest rate, age"],
    ]
    s.extend(T("Table 7. Cost blocks in a vertical farm.",
               ["Cost block", "Typical role", "What drives it"], rows,
               [44 * mm, 66 * mm, 60 * mm], font=7.2))

    s.append(H2("5.2 Capex: the barrier that does not shrink with scale"))
    s.append(P("Reported capex for vertical farms is EUR 2,500-3,500/m2 in 2021-2022, down from about "
               "EUR 4,000/m2 in 2014-2017; container systems are around EUR 3,023/m2; open-field agriculture "
               "is EUR 0.5-50/m2 and tunnels EUR 8-30/m2. A high-tech greenhouse is around EUR 300/m2, so "
               "vertical farms are eight to fifteen times more capital-intensive per square metre [19]. "
               "The capex figure is not directly comparable across studies because some report floor area, "
               "some report cultivated area, some include only the growing equipment and some include the "
               "building. This ambiguity is itself a scalability barrier: investors cannot compare vendors "
               "on a common basis."))
    s.append(P("A post-mortem model of a failed 1,200,000 lb/year (about 544 t/year) facility estimated "
               "USD 24 million of capex, including a USD 5.5 million insulated shell, USD 11.2 million "
               "for eight-tier racking and LED systems, and USD 5.8 million for industrial dehumidification "
               "HVAC; that was about 60% above an equivalent Venlo greenhouse. The model used 9,000,000 kWh/year, "
               "or 16.53 kWh/kg, and showed that raising the price from USD 0.12 to USD 0.18/kWh cut EBITDA "
               "by 41.5%, to USD 760,000; a yield on cost of 5.42% against 7.25% for debt and a DSCR of "
               "0.82x at 60% loan-to-cost meant the project did not cover its debt service [19]. That is a "
               "useful worst case: it is not a single bad bulb, it is a business model that was thin before "
               "the tariff moved."))
    s.append(P("The capex per kg of annual output is the number that matters for solvency. A EUR 2,500/m2 "
               "facility producing 80 kg/m2/year has capex per annual kg of EUR 31.25/kg, before opex. "
               "At a EUR 2/kg produce price, that is 15.6 years of gross revenue per square metre before "
               "any operating cost. At EUR 6/kg, it is 5.2 years. This simple arithmetic explains why "
               "high-value crops and high yields are not optional: they are what convert a large fixed "
               "capital base into a serviceable asset."))

    s.append(H2("5.3 Electricity prices: retail, solar and the firm-power gap"))
    s.append(P("Dubai's electricity tariff for a commercial/industrial customer is 23 fils/kWh for the first "
               "10,000 kWh per month and 28 fils/kWh for the next 30,000 kWh, with 32 and 38 fils/kWh above "
               "that; the industrial tariff is 23 fils/kWh up to 10,000 kWh and 38 fils/kWh above 10,000 kWh. "
               "A 6-fils/kWh fuel surcharge and 5% VAT apply. The industrial all-in range is therefore "
               "29-44 fils/kWh before VAT, or about USD 0.079-0.120/kWh at the fixed peg [6]. The 1,800 MW "
               "phase of the Mohammed bin Rashid Al Maktoum Solar Park was awarded at USD 1.62154 cents/kWh, "
               "about USD 0.016/kWh, for independent power production; that is a PPA price for solar output, "
               "not a retail tariff, and it does not by itself deliver firm 24-hour power [7]."))
    rows = [
        ["Solar PPA, MBR Solar Park phase 6", "USD 0.0162/kWh", "Independent power producer; 1,800 MW; financial closing Feb 2024", "Only for the solar output; firm capacity and grid costs are additional"],
        ["Dubai industrial, low block", "23 fils/kWh + 6 fils = 29 fils/kWh", "Up to 10,000 kWh/month; before VAT", "About USD 0.079/kWh"],
        ["Dubai industrial, high block", "38 fils/kWh + 6 fils = 44 fils/kWh", "Above 10,000 kWh/month; before VAT", "About USD 0.120/kWh; 5% VAT makes it about USD 0.126"],
        ["Dubai residential top slab", "380 fils/kWh + 6 fils = 386 fils/kWh", "Above the highest residential block; before VAT", "About USD 1.05/kWh; not a typical farm tariff"],
        ["Illustrative high tariff", "USD 0.20/kWh", "Used for sensitivity, not a named tariff", "USD 2.00/kg at 10 kWh/kg"],
        ["Temperate industrial range", "USD 0.08-0.20/kWh", "Illustrative range for comparison", "Depends on country, load, demand charges and time of use"],
    ]
    s.extend(T("Table 8. Electricity price contexts used in the analysis.",
               ["Price context", "Tariff / PPA", "Condition", "Conversion / note"], rows,
               [42 * mm, 40 * mm, 44 * mm, 44 * mm], font=7.0))
    s.append(P("The conversion used in the text is 1 AED = USD 0.27225 (the UAE dirham's fixed peg) and "
               "1 EUR = USD 1.08 for illustrative local-currency conversions. These are reference rates "
               "for this report, not a treasury quote. Demand charges, transmission and distribution fees, "
               "power factor penalties and outage replacement costs are additional and are often the largest "
               "hidden difference between a published energy price and the bill.", tiny))

    s.append(H2("5.4 The Riyadh penalty: how much hotter climate costs per kilogram"))
    s.append(P("The Arcasi study compared a lettuce production system in Riyadh with Stockholm and Naples. "
               "The Riyadh scenario's total energy demand was 10.1 GWh/year, 86% above Stockholm and 38% "
               "above Naples. The optimized energy cost of lettuce was EUR 1.75/kg in Riyadh, EUR 1.35/kg "
               "in Naples and EUR 0.85/kg in Stockholm. The ratio is 2.06:1.54:1.00. At a produce price of "
               "EUR 2.00/kg, energy would consume 87.5% of gross revenue in Riyadh, 67.5% in Naples and "
               "42.5% in Stockholm before any other cost. That is the arid penalty in one sentence: the "
               "same crop, the same technology and the same produce price can move from a viable margin "
               "to an insolvent one because the chiller has to work harder."))
    rows = [
        ["Riyadh", "10.1 GWh/year", "1.75 EUR/kg", "2.06", "87.5% at EUR 2/kg", "Highest cooling and dehumidification load"],
        ["Naples", "Not stated as a separate total", "1.35 EUR/kg", "1.54", "67.5%", "Hot summers, milder winters than Riyadh"],
        ["Stockholm", "Reference case", "0.85 EUR/kg", "1.00", "42.5%", "Heating is the seasonal penalty, not cooling"],
    ]
    s.extend(T("Table 9. Arid-vs-temperate energy cost comparison (Arcasi et al. 2024).",
               ["Site", "Energy demand", "Optimized energy cost", "Index (Stockholm = 1)", "Share of EUR 2/kg revenue", "Interpretation"], rows,
               [19 * mm, 24 * mm, 28 * mm, 26 * mm, 38 * mm, 35 * mm], font=7.0))
    s.append(P("The study is a model, not a metered farm. Its value is that it isolates the climate effect "
               "under a consistent boundary. It shows that a 10-20% energy cost difference is not the issue; "
               "the difference between a temperate site and a hot-arid site can be a factor of two. Any "
               "project-level business case must use site-specific cooling capacity, chiller COP and "
               "tariff, not a global average.", tiny))

    s.append(H2("5.5 An illustrative cost stack and what it implies"))
    s.append(P("The stack below is an estimate built from the sources in this report, not a quote. It assumes "
               "10 kWh/kg, 9 L/kg of desalinated water, 80 kg/m2/year, a 10,000 m2 floor area with ten tiers, "
               "a USD 2.00/kg produce price, and capex of EUR 2,500/m2 of floor area over a 12-year life at "
               "80% utilization. The capex term is deliberately small because it assumes the published capex "
               "figure refers to floor area; if it refers to cultivated area, the capex term rises by roughly "
               "an order of magnitude and the project fails on cost. That ambiguity is discussed after the table."))
    rows = [
        ["Energy (10 kWh/kg at USD 0.04 / 0.12 / 0.20 per kWh)", "0.40", "1.20", "2.00", "Tariff; the largest controllable line"],
        ["Desalinated water (9 L/kg at USD 1.00/m3)", "0.01", "0.01", "0.01", "Energy and capex of the water source not included"],
        ["Nutrients and substrate", "0.15", "0.15", "0.15", "Estimate; depends on recirculation and crop"],
        ["Labour", "0.80", "0.80", "0.80", "Estimate; ranges from 0.30 to 1.50 in the literature"],
        ["Packaging and transport", "0.25", "0.25", "0.25", "Estimate; depends on market distance"],
        ["Capex amortisation (EUR 2,500/m2 floor, 10,000 m2, 12 years, 80% utilization)", "0.35", "0.35", "0.35", "Order-of-magnitude; floor vs cultivated area ambiguity"],
        ["<b>Total, USD/kg</b>", "<b>1.96</b>", "<b>2.76</b>", "<b>3.56</b>", "Before tax, financing fees and contingency"],
    ]
    s.extend(T("Table 10. Illustrative cost stack per kg fresh lettuce (USD).",
               ["Component", "USD 0.04/kWh", "USD 0.12/kWh", "USD 0.20/kWh", "Basis / caveat"], rows,
               [50 * mm, 20 * mm, 20 * mm, 20 * mm, 60 * mm], font=7.0))
    s.append(P("At a produce price of USD 2.00/kg, the solar case contributes about USD 0.04/kg before "
               "financing, the grid case about -USD 0.76/kg, and the high-tariff case about -USD 1.56/kg. "
               "At USD 3.00/kg, the same cases contribute about USD 1.04, USD 0.24 and -USD 0.56/kg. "
               "The cost stack shows three things. First, energy is large at an industrial tariff and small at a "
               "solar PPA. Second, water is small in cost terms; the water argument is about scarcity and "
               "strategy, not about a few cents per kilogram. Third, labour and capex dominate the total, "
               "which means a project that only optimizes lighting will still fail if it cannot control "
               "labour and capital. The stack also shows why a USD 1.00/kg lettuce price is difficult: even "
               "the solar case leaves little for financing, maintenance and return on capital."))
    s.append(P("If the capex figure is interpreted as EUR 2,500/m2 of cultivated area rather than floor area, "
               "the capex amortisation term rises by roughly ten times, from about USD 0.35/kg to about "
               "USD 3.1/kg. The total becomes about USD 5.1-6.7/kg. That is not a realistic lettuce cost at "
               "any of the produce prices used here. The ambiguity is therefore not academic: it is the "
               "difference between a conceivable premium-crop project and an implausible commodity project. "
               "A credible business case must state which area the capex figure refers to."))

    s.append(img(os.path.join("vf_figs", "fig_cost_stack.png")))
    s.append(P("Figure 3. Illustrative cost stack at three electricity prices. Labour, nutrients, packaging "
               "and capex are estimates; the energy line is the only one that responds to the tariff. "
               "The chart is a sensitivity aid, not a cost forecast.", tiny))

    s.append(H2("5.6 What the deployments claim, and what they do not disclose"))
    rows = [
        ["Bustanica (Dubai; Emirates Flight Catering x Crop One)", "330,000 sq ft, three floors, >1,000,000 kg/year, >3,000 kg/day, >1 million plants at a time, 95% less water than conventional agriculture; US$40 million investment", "1,000 t/year over about 30,660 m2 = about 32.6 kg/m2/year floor; if 10 kWh/kg, about 10 GWh/year, about USD 1.2 million/year at USD 0.12/kWh", "Operator press release; no audited energy or cost data; product mix not specified"],
        ["Badia Farms (Dubai)", "4,645 m2, 3,500 kg/day, 30+ varieties; 236,000 sq ft hybrid expansion over 27 years", "1,278 t/year; at 10 kWh/kg about 12.8 GWh/year, about USD 1.53 million/year at USD 0.12/kWh", "Operator and media reports; expansion terms not fully disclosed; no audited yield or cost"],
        ["Red Sea Farms (Saudi Arabia)", "Saltwater cooling and irrigation; 6+ ha planned; 85-90% fresh-water cut; up to 300 L saved per kg; 95% vs other agtech; solar-linked", "No output or energy cost disclosed; water saving is the main quantified claim", "Company claims; independent verification not public; hybrid/irrigation system, not purely indoor"],
        ["Pure Harvest Smart Farms (Abu Dhabi)", "6,200 m2 first greenhouse, about 10 t/week, 4,000 t/year UAE capacity target; 45,000 m2 effective capacity; about USD 116.4 million raised; solar-linked; hybrid greenhouse, not pure vertical", "520 t/year at first-house output; at 10 kWh/kg about 5.2 GWh/year, about USD 624,000/year at USD 0.12/kWh", "Operator and Forbes reporting; capacity target vs actual output; energy source not fully disclosed"],
    ]
    s.extend(T("Table 11. Arid-region deployments: scale, implied energy and evidence quality.",
               ["System", "Stated scale / claims", "Implied energy at 10 kWh/kg", "Evidence quality"], rows,
               [36 * mm, 46 * mm, 46 * mm, 42 * mm], font=6.9))
    s.append(P("The arithmetic is illustrative and assumes the stated output is actually achieved, uses "
               "10 kWh/kg for all systems, and uses a single Dubai industrial tariff. Real systems differ "
               "in crop mix, lighting intensity, HVAC, water source and energy contract. The point is not "
               "to validate the companies; it is to show that even a generous output claim implies an "
               "energy bill large enough to be a first-order business risk. None of the public sources "
               "provides a full energy-cost audit, and this report does not infer one.", tiny))

    s.append(H2("5.7 Financing, the 2023-2025 failures and the discipline they impose"))
    s.append(P("The 2023-2025 wave of vertical-farm failures is often described as a technology problem. "
               "It was better understood as a capital-and-price problem. Plenty raised about USD 940 million "
               "and was valued at about USD 1.9 billion; its value fell below USD 15 million, and its "
               "California leafy-greens farm was mothballed at the end of 2024 with energy costs cited. "
               "Bowery Farming, valued at about USD 2.3 billion, halted all operations in late 2024. "
               "AeroFarms filed for Chapter 11 in June 2023; its Compton site, backed by Walmart at about "
               "USD 400 million, opened in May 2023 and closed in December 2024, citing California energy "
               "costs. Kalera filed for Chapter 11 in April 2024; AppHarvest, with USD 691 million raised, "
               "filed in July 2023 and reported a USD 166 million loss in one year; Fifth Season shut in "
               "2023; Infarm cut about 90% of its headcount in 2023 after about USD 604 million raised; "
               "Growing Underground in the UK also failed. Trade coverage put losses at about USD 2.7 billion "
               "across four companies: Plenty, AppHarvest, Bowery and AeroFarms [18][20]."))
    s.append(P("These failures do not prove that every vertical farm is uneconomic. They show that a project "
               "with large fixed capital, firm electricity demand, a thin produce margin and slow execution "
               "can fail even when the physics works. The lessons are practical: size to contracted demand, "
               "secure firm power or a genuinely low-cost PPA, stage the investment, measure yield and energy "
               "per kilogram before scaling, and choose crops and markets where the price per kilogram can "
               "carry the cost structure. A technology that is technically excellent but financially "
               "unsupported is not a scalable business."))

    s.append(H2("5.8 A simple viability rule and a crop mix"))
    s.append(P("A useful planning rule is that energy cost per kilogram should be no more than about 25-30% "
               "of the contract price. At 10 kWh/kg, that implies an electricity price of about USD 0.03-0.06/kWh "
               "for a USD 1.00-2.00/kg lettuce crop, and about USD 0.20-0.45/kWh for an herb crop priced "
               "at USD 8-15/kg. The second range is easier to meet with a solar PPA, a grid tariff or a "
               "blended power purchase agreement. The first is hard unless the farm has a very cheap firm "
               "power source or a very high yield."))
    rows = [
        ["Lettuce and leafy greens", "USD 1.00-2.00", "10", "USD 0.30-0.60 at USD 0.03-0.06/kWh", "High value per kg is hard; premium local markets or food-security subsidies required"],
        ["Herbs and culinary greens", "USD 8-15", "10-15", "USD 0.20-0.45 at USD 0.20-0.45/kWh", "Better revenue per kWh; labour and yield still critical"],
        ["Microgreens", "USD 15-30", "8-15", "USD 0.15-0.40 at USD 0.02-0.05/kWh", "High value, short cycle; market size and perishability limit scale"],
        ["Tomatoes", "USD 2-4", "10-20", "USD 0.40-1.60 at USD 0.04-0.20/kWh", "Higher energy and capex; greenhouse hybrids may compete"],
        ["Staple calories", "USD 0.20-1.00", "10-30", "USD 0.10-3.00", "Not viable with current vertical-farm economics; field or greenhouse is the comparator"],
    ]
    s.extend(T("Table 12. Illustrative energy-cost thresholds by crop (10-20 kWh/kg unless stated).",
               ["Crop", "Illustrative price (USD/kg)", "Energy (kWh/kg)", "Energy cost at low tariff", "Implication"], rows,
               [28 * mm, 26 * mm, 22 * mm, 38 * mm, 56 * mm], font=7.0))
    s.append(P("The crop mix conclusion is not “grow only herbs”. It is that the crop must be chosen for "
               "revenue per kilowatt-hour and per square metre, not only for calories or for local supply "
               "prestige. Herbs, microgreens and premium salad crops can carry a high energy cost; staple "
               "crops cannot. A region that wants food security should pair vertical farming with field "
               "greenhouse, protected agriculture and strategic reserves, not assume that indoor farming "
               "can replace staple production.", small))
    s.append(PageBreak())
    return s