# -*- coding: utf-8 -*-
"""Section 6: efficiency benchmarks and why they vary."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("6. Efficiency benchmarks and why they vary"))
    s.append(P(
        "An efficiency benchmark is only meaningful with a definition, a system boundary and an operating "
        "context. The same vertical farm can look efficient when measured as lighting energy per kilogram "
        "of lettuce and inefficient when measured as total site energy per kilogram of dry matter, "
        "including cooling, water treatment and embodied infrastructure. This section defines the metrics, "
        "compares the published values, explains the dispersion, and sets out what a credible benchmark "
        "looks like for an arid-region project. It also warns against using a simulated optimum as a "
        "commercial target."))

    s.append(H2("6.1 The metrics that matter"))
    rows = [
        ["Specific energy consumption (SEC)", "kWh per kg fresh edible product", "Operational energy intensity; the most common headline metric", "Depends on crop, fresh vs dry weight, boundary and photoperiod"],
        ["Energy use efficiency (EUE)", "kg edible product per kWh", "Inverse of SEC; useful for ranking systems but hides scale and price", "High EUE can come from a very high-value crop with little energy"],
        ["Water use efficiency (WUE)", "g edible product per litre of water", "Water productivity; distinguishes recirculating and open systems", "Does not include water for cooling or desalination"],
        ["Water use intensity (L/kg)", "litres of water per kg product", "Operational water consumption; useful for arid planning", "Needs to separate irrigation, humidification and cooling"],
        ["Energy per kg dry matter", "kWh per kg dry mass", "Normalizes water-rich crops; closer to photosynthetic cost", "Dry-matter content must be measured; fresh-weight comparisons mislead"],
        ["Capex per m2", "USD or EUR per m2 of floor or cultivated area", "Capital intensity; the scale barrier", "Floor vs cultivated area must be stated"],
        ["Capex per kg annual output", "USD or EUR per kg per year", "Capital recovery; better for solvency than capex per m2", "Depends on yield, utilization and asset life"],
        ["Levelized cost of energy (LCOE)", "USD/kWh over the life of a generation asset", "Solar/wind PPA economics; not the farm's retail tariff", "Assumes a discount rate, lifetime and utilization"],
        ["Levelized cost of water (LCOW)", "USD/m3 over the life of a water asset", "Desalination or reuse economics", "Includes energy, capital, brine and maintenance"],
        ["Debt service coverage ratio (DSCR)", "cash flow available for debt / debt service", "Financing viability; below 1.0x means shortfall", "Depends on assumptions and lender terms"],
        ["Return on investment (ROI)", "annual net income / investment", "Simple profitability measure; ignores timing and risk", "Can be misleading without a discounted cash flow"],
    ]
    s.extend(T("Table 13. Core efficiency and financing metrics.",
               ["Metric", "Units", "What it answers", "Main pitfall"], rows,
               [34 * mm, 30 * mm, 54 * mm, 52 * mm], font=7.0))

    s.append(P("A critical distinction is fresh weight versus dry matter. Lettuce is roughly 95% water, so a "
               "1 kg harvest contains only a few grams of dry matter. A farm that reports 10 kWh/kg fresh "
               "is using about 20 times more energy per kg of dry matter. That is not necessarily wrong: "
               "the customer buys fresh weight, and much of the water is a product component. But for "
               "comparing crops and for understanding the photosynthetic cost, dry matter is the more "
               "meaningful denominator. The back-of-the-envelope estimate that produces about USD 10/kg "
               "of dry plant matter and about USD 0.50/kg of fresh leafy vegetable or tomato highlights "
               "the same point: the fresh-weight price and the dry-matter cost are separated by the water "
               "content, and any business case must state which one it is using [21]."))

    s.append(H2("6.2 Selected published values"))
    rows = [
        ["Stanghellini & Katzin 2024", "Lettuce, simulated/analytical", "4.4 kWh/kg at an optimal 80/20 light/HVAC split; about 400 kWh/m2/year", "Best-case optimized; not a full-facility measured claim", "[1][3]"],
        ["Blom et al. (reported in Pennisi 2025)", "Lettuce, simulated low-PPFD case", "5.3 kWh/kg", "Simulation; low light", "1"],
        ["Eaton et al. (reported in Pennisi 2025)", "Lettuce, optimized case", "6.2 kWh/kg", "Model optimization", "1"],
        ["Zhang & Kacira (reported in Pennisi 2025)", "Lettuce, low vs high DLI", "7.1-7.7 vs 7.7-8.3 kWh/kg", "Simulation; DLI sensitivity", "1"],
        ["Martin et al. 2023", "Large commercial UK vertical farm, lettuce", "17.25 kWh/kg; lighting 9.68, HVAC 5.58, other 1.99", "Full-facility LCA; measured or metered boundary", "5"],
        ["van Delden et al. 2021", "Lettuce, literature synthesis", "12.5 kWh/kg; range 10-20", "Review estimate; varies by system", "4"],
        ["Pennisi et al. 2025", "Lettuce, commercial literature", "10-18 kWh/kg; 60-105 kg/m2/year; 0.08-0.13 kg/kWh", "Review of commercial and research cases", "1"],
        ["Plant Physiology 2025 (back-of-envelope)", "Leafy vegetable or tomato; dry-matter basis", "About USD 10/kg dry plant matter; about USD 0.50/kg fresh; energy about 5% of dry-matter cost", "Analytical estimate; not a measured facility", "21"],
        ["Orsini / Stanghellini range", "Lettuce, broad literature", "7-1000 kWh/kg", "Includes outliers, different boundaries and poor operation", "3"],
        ["Arcasi et al. 2024", "Lettuce, growth-chamber model; Riyadh, Naples, Stockholm", "10-18 kWh/kg; technical benchmark 3.1-7.4; minimum about 4.76; Riyadh total 10.1 GWh/year", "Modelled; climate-sensitive; not a full commercial farm", "2"],
    ]
    s.extend(T("Table 14. Selected specific energy consumption values and their limits.",
               ["Source", "System / crop", "Reported value", "What the value does and does not mean", "Ref."], rows,
               [32 * mm, 30 * mm, 40 * mm, 54 * mm, 14 * mm], font=6.8))

    s.append(H2("6.3 Benchmark ranges, not a single target"))
    rows = [
        ["Technical/optimised benchmark", "3.1-7.4 kWh/kg", "Simulated or analytically optimized lettuce; best possible under stated assumptions", "Use as a ceiling for good design, not a forecast for an operating farm"],
        ["Best published case", "About 4.4 kWh/kg", "Stanghellini & Katzin optimal simulation; about 400 kWh/m2/year", "A design target for a well-controlled leafy crop, with HVAC included as stated"],
        ["Typical commercial range", "10-18 kWh/kg", "Pennisi et al. review; Martin et al. 17.25; van Delden 12.5", "Better basis for planning than the optimized cases"],
        ["Measured full-facility example", "17.25 kWh/kg", "UK commercial vertical farm; lighting 9.68, HVAC 5.58, other 1.99", "A useful reality check; depends on crop, lighting and climate"],
        ["Outlier/full literature range", "7-1000 kWh/kg", "Stanghellini & Katzin review of the literature", "Shows the dispersion; not a planning range"],
    ]
    s.extend(T("Table 15. Benchmark ranges and how to use them.",
               ["Category", "Range", "What it represents", "Use in a business case"], rows,
               [32 * mm, 26 * mm, 54 * mm, 58 * mm], font=7.1))
    s.append(P("The gap between the best case (about 4.4 kWh/kg) and a typical commercial case (10-18 kWh/kg) "
               "is the central uncertainty in the sector. It is not a single measurement error. It reflects "
               "crop type, light intensity, photoperiod, LED efficacy, HVAC design, climate, operating "
               "control, scale, system boundary and whether water and embodied energy are included. A project "
               "that plans on 4.4 kWh/kg and operates at 15 kWh/kg has a pricing model that is wrong by a "
               "factor of three. A project that plans on 18 kWh/kg and operates at 12 kWh/kg has headroom. "
               "The prudent planning range for an arid leafy-green farm is therefore above the optimized "
               "literature values, closer to 12-18 kWh/kg unless a site-specific measurement supports lower.", small))

    s.append(H2("6.4 Why the literature spans 4.4 to 1000 kWh/kg"))
    s.append(B(
        "<b>Crop and product form.</b> Lettuce is a fast, relatively low-light crop; strawberries, tomatoes "
        "and herbs have different light, temperature and cycle requirements. A fresh, water-rich product "
        "and a dry, dense product are not comparable on a fresh-weight basis."))
    s.append(B(
        "<b>Light recipe.</b> PPFD, photoperiod, DLI and spectrum change both yield and energy. A low-PPFD, "
        "long-day case can have a different SEC from a high-PPFD, short-day case even at the same daily "
        "light integral."))
    s.append(B(
        "<b>LED efficacy and fixture losses.</b> A 2.0 µmol/J fixture and a 3.5 µmol/J fixture use 75% "
        "more electricity for the same PPFD. Driver losses, optics, dimming and fixture temperature matter."))
    s.append(B(
        "<b>HVAC and climate.</b> Cooling and dehumidification can be a small share in a temperate, dry "
        "controlled environment and a much larger share in a hot, humid or dusty site. The chiller's "
        "condensing temperature, refrigerant, heat rejection and control strategy matter more than the "
        "nameplate."))
    s.append(B(
        "<b>System boundary.</b> Lighting-only, farm-gate, full-facility and life-cycle boundaries give "
        "very different answers. Embodied energy, water treatment, transport and packaging can change the "
        "ranking."))
    s.append(B(
        "<b>Operating control and scale.</b> A pilot that can be optimized to the last kilowatt-hour is not "
        "the same as a 10,000 m2 facility with mixed crop zones, downtime, cleaning, maintenance and staff. "
        "Scale can improve efficiency through automation or worsen it through diversity."))
    s.append(B(
        "<b>Data quality.</b> Metered data, modeled data, vendor estimates and literature review values "
        "are not the same evidence. A range that includes 1000 kWh/kg is a sign that the literature is "
        "heterogeneous, not that the typical farm is a thousand times less efficient than the best case."))

    s.append(H2("6.5 What “efficient” should mean for an arid-region project"))
    s.append(P("For an arid region, efficiency should be judged on several axes at once: energy per kg of "
               "edible product; water per kg; carbon per kg; capital per square metre and per kg of annual "
               "output; yield per square metre; reliability and uptime; and revenue per square metre. A "
               "system that uses 20 kWh/kg but sells herbs at USD 12/kg and recovers 95% of its water may "
               "be economically and strategically better than a system that uses 8 kWh/kg to sell lettuce "
               "at USD 1.50/kg. The opposite is also possible: a high-efficiency system with no offtake "
               "is not efficient in any useful sense."))
    s.append(P("Two further cautions apply. First, vertical farming is not a calorie-efficiency technology. "
               "Leafy greens and herbs are high-value, low-calorie products; converting the same electricity "
               "into staple calories would be far less efficient per calorie than field agriculture. "
               "Second, energy return on energy invested (EROI) is low for food systems in absolute terms, "
               "and vertical farming's EROI is lower still because it uses electricity rather than solar "
               "radiation directly. EROI is not a useful standalone decision metric for a commercial crop; "
               "it becomes useful when comparing alternatives or assessing transition risk."))

    s.append(H2("6.6 A minimum data set for any credible claim"))
    rows = [
        ["Crop and variety", "Species, cultivar, planting date, harvest cycle", "Yield per m2 and per kg energy cannot be interpreted without it"],
        ["Fresh vs dry weight", "Dry-matter content, water content, edible fraction", "Prevents fresh/dry comparisons"],
        ["Light", "PPFD, photoperiod, DLI, spectrum, LED efficacy, fixture losses", "Separates lighting from total energy"],
        ["HVAC", "Cooling and heating setpoints, COP, chiller type, outside conditions, dehumidification method", "Explains the arid penalty"],
        ["Water", "Source, irrigation, humidification, cooling, recycling rate, discharge", "Separates irrigation from desalination and cooling"],
        ["Energy", "Metered kWh by end use, demand charges, tariff, source, on-site generation, storage", "Makes the cost stack reproducible"],
        ["Output", "Annual kg, kg/m2, kg/m3, crop mix, sell-through", "Prevents capacity vs actual output confusion"],
        ["Cost", "Capex by component, opex by category, labor, financing, lease terms", "Allows capex per kg annual output"],
        ["Boundary", "Farm gate vs lifecycle; included/excluded items; start year", "Makes comparisons honest"],
        ["Time", "Metered period, season, uptime, outliers", "A single season is not a business case"],
    ]
    s.extend(T("Table 16. Minimum data set for a credible energy and cost claim.",
               ["Field", "What to report", "Why it matters"], rows,
               [32 * mm, 76 * mm, 62 * mm], font=7.1))

    s.append(C(
        "Do not compare a simulated optimum with a measured full-facility case",
        "A 4.4 kWh/kg simulation and a 17.25 kWh/kg measured farm can both be correct. The first is a design "
        "target under stated assumptions; the second is an operational reality. Use the simulation to "
        "identify what is possible, the measured case to set a planning range, and a site-specific "
        "metered trial to decide whether the project works."))

    s.append(PageBreak())
    return s