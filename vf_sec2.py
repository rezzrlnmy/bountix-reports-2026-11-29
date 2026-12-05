# -*- coding: utf-8 -*-
"""Section 4: the energy physics of vertical farming."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("4. The energy physics of vertical farming"))
    s.append(P(
        "A vertical farm is an energy-conversion machine first and a growing system second. It converts "
        "electricity into photons for photosynthesis, into cooling and dehumidification to keep the air "
        "inside the crop's comfort range, and into motion, pumping, lighting, controls and cleaning. "
        "The crop is the reason the machine runs; the energy bill is the constraint that determines what "
        "can be grown, where and at what price. This section builds the energy balance from first principles, "
        "then shows what the measured and simulated literature actually reports."))

    s.append(H2("4.1 What a vertical farm must supply"))
    s.append(P("The end uses are: <b>photosynthetic light</b>, the dominant load; <b>heating</b>, relevant in "
               "cold climates and in root-zone maintenance; <b>cooling</b>, which removes the heat from "
               "LEDs, pumps, drivers, occupants and the environment; <b>dehumidification</b>, which removes "
               "latent water from transpiration and from any humidification; <b>ventilation and circulation</b>, "
               "which distribute CO2, temperature and humidity and prevent stratification; <b>pumping and "
               "fertigation</b>; <b>controls, sensors and computing</b>; and <b>building systems</b>, "
               "including lighting, security, cold storage and logistics."))
    s.append(P("The loads are not independent. Every watt of LED light becomes almost all heat inside the "
               "envelope. Every cubic metre of air moved carries heat and moisture. Every kilogram of water "
               "evaporated absorbs latent heat, which is why evaporative cooling can be efficient in a hot "
               "arid climate but also consumes water. The design question is how to decouple the crop's "
               "needs from the building's losses: insulate, reuse heat, recirculate air and water, and only "
               "then ask for more renewable electricity."))

    s.append(H2("4.2 The lighting equation, worked"))
    s.append(P("The most useful single calculation for a leafy-green crop is the daily light integral (DLI), "
               "the moles of photosynthetically active photons delivered per square metre per day. If the "
               "target is 200 micromoles per square metre per second (µmol/m2/s) for 16 hours, the DLI is:"))
    s.append(P("DLI (mol/m2/day) = PPFD (µmol/m2/s) x 3600 s/h x photoperiod (h) / 1,000,000", small))
    s.append(P("= 200 x 3600 x 16 / 1,000,000 = 11.52 mol/m2/day.", body))
    s.append(P("If the LED efficacy is 2.5 micromoles per joule (µmol/J), the electrical power per square "
               "metre is PPFD / efficacy = 200 / 2.5 = 80 W/m2. Over 16 hours that is 1.28 kWh/m2/day. "
               "For a 10,000 m2 growing area, that is 12,800 kWh/day, or 4.67 GWh/year. If the crop yields "
               "80 kg/m2/year, the farm produces 800 tonnes and the lighting-only energy is 5.84 kWh/kg. "
               "That number is already above the best simulated lettuce case and well below the typical "
               "commercial range because it ignores HVAC, water, pumps, controls and the fact that 80 kg/m2/year "
               "is a strong yield."))
    s.append(P("The same calculation shows why yield and photoperiod matter as much as efficacy. At 500 "
               "µmol/m2/s and 16 hours, the DLI is 28.8 mol/m2/day and the lighting load is 3.2 kWh/m2/day "
               "at 2.5 µmol/J; at 600 µmol/m2/s it is 4.6 kWh/m2/day. The crop may not need the extra light. "
               "A farm that optimizes for maximum PPFD instead of the crop's DLI and canopy morphology can "
               "double its lighting energy for little or no yield gain."))

    s.append(H3("Worked example: 10,000 m2, 80 kg/m2/year, 10 kWh/kg"))
    rows = [
        ["PPFD", "200 µmol/m2/s", "Instantaneous light intensity"],
        ["Photoperiod", "16 h/day", "Assumed constant; many crops use 12-18 h"],
        ["DLI", "11.52 mol/m2/day", "Within a typical lettuce range"],
        ["LED efficacy", "2.5 µmol/J", "Representative of modern horticultural LED"],
        ["LED power", "80 W/m2", "PPFD / efficacy"],
        ["Daily lighting energy", "1.28 kWh/m2/day", "80 W x 16 h"],
        ["Annual lighting energy", "4.67 GWh", "1.28 x 365 x 10,000"],
        ["Output", "800 t/year", "80 kg/m2/year x 10,000 m2"],
        ["Lighting-only SEC", "5.84 kWh/kg", "4.67 GWh / 800,000 kg"],
        ["Full-facility estimate", "~10 kWh/kg", "Adds HVAC, water, pumps, controls and other loads"],
    ]
    s.extend(T("Table 5. Worked lighting and energy estimate.",
               ["Parameter", "Value", "Basis / note"], rows,
               [40 * mm, 46 * mm, 84 * mm], font=7.4))

    s.append(P("The arithmetic is deliberately simple and deliberately transparent. It is not a design tool. "
               "Real farms have losses in drivers and fixtures, nonuniform light, photons that leave the "
               "canopy, plants that need different PPFD at different growth stages, and HVAC loads that "
               "vary with outdoor conditions. The value of the calculation is to show that the lighting "
               "equation, not the marketing brochure, sets the scale of the energy bill."))

    s.append(H2("4.3 Lighting: the largest single load"))
    s.append(P("LEDs have replaced high-pressure sodium and fluorescent lamps because they can be tuned to "
               "the crop spectrum, dimmed to the canopy, and placed close to the leaves. The literature "
               "reports wall-plug efficacies of 3.84, 3.39 and 2.38 µmol/J for 660, 730 and 450 nm "
               "narrowband LEDs, and 2.31, 2.08 and 2.03 µmol/J for white LEDs at 5700, 5000 and 4000 K "
               "in one study [1]. Those are useful reference points, not universal claims; efficacy depends "
               "on fixture optics, drivers, temperature and spectrum. Modern high-quality horticultural "
               "LEDs can exceed 3.0 µmol/J, and a few products approach or exceed 3.5 µmol/J in the blue-red "
               "region. The difference between 2.0 and 3.5 µmol/J is a 75% reduction in lighting energy "
               "for the same PPFD, which is one of the largest single technical levers available."))
    s.append(P("Lighting typically supplies 55% of indoor-farm power in one review [1], and the UK life-cycle "
               "assessment of a large commercial vertical farm found lighting at 9.68 kWh/kg of a 17.25 kWh/kg "
               "total, or 56.1%, with HVAC at 5.58 kWh/kg (32.55%) and other loads at 1.99 kWh/kg (11.35%) "
               "[5]. That split is a useful sanity check: if a vendor says HVAC is 50% of energy, ask for "
               "the boundary, the climate and the crop; if it says lighting is 20%, ask what the boundary and the tariff are."))
    s.append(P("Lighting is not just a cost item. It determines yield, morphology, time to harvest and "
               "crop quality. The economic optimum is not the minimum PPFD that keeps the crop alive; it is "
               "the PPFD and photoperiod that maximize profit per kWh, which depends on price per kg, yield "
               "response, crop cycle and electricity price. In a high-price herb market, a little more light "
               "can pay for itself. In a low-price lettuce market, it often cannot."))

    s.append(H2("4.4 Cooling, dehumidification and the arid penalty"))
    s.append(P("LEDs produce heat, and the crop also transpires water. In a temperate, humid climate, "
               "latent loads can dominate; in a hot, dry climate, sensible cooling dominates, but the "
               "chiller still has to reject heat to an already hot outside air. The efficiency of a chiller "
               "falls as the condensing temperature rises, so the same cooling load costs more electricity "
               "in Riyadh than in Stockholm. In the Arcasi case study, total energy demand in the Riyadh "
               "scenario was 10.1 GWh/year, 86% above the Stockholm case and 38% above Naples; the optimized "
               "energy cost of lettuce was EUR 1.75/kg in Riyadh, EUR 1.35/kg in Naples and EUR 0.85/kg in "
               "Stockholm [2]. That is not a small difference; it is the difference between a marginal and "
               "an uneconomic project in some markets."))
    s.append(P("The split in that study is consistent with the broader literature: lighting is 65-85% of "
               "primary energy, HVAC is 15-20%, heating is 10-15% in cold-climate cases, and fans are "
               "less than 1% of primary energy in the specific example. These percentages are not additive "
               "because heating and cooling can overlap and because primary energy depends on the conversion "
               "factor. The important point is structural: the more the system relies on electric lighting, "
               "the more it must also pay to remove the light's heat."))
    s.append(P("Arid climates offer a useful secondary option: dry cooling, ground-coupled heat exchange, "
               "night ventilation when outdoor conditions allow, and efficient chillers with variable-speed "
               "compressors. Evaporative cooling can be very effective in dry air, but it consumes water and "
               "can raise the humidity to levels the crop does not want; desiccant dehumidification and "
               "heat recovery are alternatives. The choice is a local engineering question, not a generic "
               "vertical-farm design rule."))

    s.append(H2("4.5 Water, dehumidification and the water-energy link"))
    s.append(P("A recirculating indoor system can recover condensate and irrigation runoff, but it still "
               "must add water for transpiration and for humidification if the air is too dry. In an arid "
               "climate, the air is a good heat sink but a poor humidity sink: dry air makes evaporative "
               "cooling attractive, yet the crop's transpiration can still raise humidity inside a sealed "
               "structure. The net water use per kilogram is therefore a design outcome, not a fixed "
               "property of the crop."))
    s.append(P("The water-energy link cuts both ways. Desalinating water consumes electricity, but the amount "
               "is small per kilogram of produce: 9 L/kg at 3 kWh/m3 is 0.027 kWh/kg, or about 0.27% of a "
               "10 kWh/kg farm. If the farm uses 50 L/kg for irrigation and cooling, the figure rises to "
               "about 0.15 kWh/kg, or 1.5%. The energy penalty of water is not the main cost. The main "
               "costs are the capital and operating cost of the desalinator, the brine and environmental "
               "impacts, the reliability of the water source, and the opportunity cost of water in a basin "
               "that is already over-allocated. Section 8 develops this trade-off."))

    s.append(H2("4.6 Embodied energy, carbon and system boundaries"))
    s.append(P("Operational energy is only part of the footprint. Buildings, racks, LED fixtures, drivers, "
               "pumps, chillers, substrates and electronic components carry embodied energy and embodied "
               "carbon. A vertical farm can have a low operational carbon intensity on a very low-carbon "
               "grid and still a significant embodied footprint, especially if it is built with "
               "high-carbon concrete and long-life equipment that is replaced frequently. The opposite is "
               "also true: a farm on a coal-heavy grid can look better on a narrow operational basis than "
               "a field system once transport and production are included, but only if the boundary is "
               "stated."))
    s.append(P("The literature reports life-cycle GHG intensities for vertical farms ranging from about "
               "0.16 to 25 kg CO2e/kg, with the spread driven by crop, system, grid, boundary and whether "
               "infrastructure is included [1]. A 10 kWh/kg farm on a grid at 0.4 kg CO2/kWh implies about "
               "4 kg CO2e/kg from electricity alone, before embodied emissions. On a solar PPA with near-zero "
               "operational emissions, the operational figure can fall below 1 kg CO2e/kg, but the embodied "
               "and supply-chain emissions remain. That is why the report treats carbon as a separate lens "
               "from cost: a farm can be cheap and carbon-intensive, or expensive and low-carbon, and the "
               "right choice depends on the buyer's objective."))

    s.append(H2("4.7 Efficiency levers, in order of expected impact"))
    rows = [
        ["1. Match crop, DLI and PPFD", "Avoid over-lighting; use crop-specific light recipes; modulate intensity with growth stage", "Lighting energy; yield; crop quality"],
        ["2. Improve LED efficacy and spectrum", "Use high-efficacy fixtures, good optics, drivers and thermal design; tune red/blue/white to the crop", "Lighting energy per mol; capital cost"],
        ["3. Optimize photoperiod and staging", "Use shorter cycles, staggered planting and lower PPFD where the crop does not need more", "Lighting energy; labour; throughput"],
        ["4. Heat recovery and envelope", "Recirculate LED heat, insulate, airtight, use chilled beams or VRF, ground coupling, night purge", "HVAC energy; capital cost"],
        ["5. Dehumidification strategy", "Recirculate air, recover condensate, use desiccant or heat recovery; avoid over-humidification", "Latent load; water use"],
        ["6. Controls and data", "Sensor-driven VPD, temperature, CO2 and lighting; predictive maintenance; demand response", "Energy per kg; yield stability; downtime"],
        ["7. Energy source and tariff", "Solar PPA, wind, time-of-use, demand charge management, storage, firm grid", "Electricity cost; carbon; resilience"],
        ["8. Crop and market mix", "Grow high-value, low-calorie crops with strong offtake; avoid low-price staples", "Revenue per kWh; market risk"],
        ["9. Water and nutrient recovery", "Recirculate, recover condensate, recover nutrients, manage brine", "Water cost; environmental risk"],
        ["10. Scale and standardization", "Modular design, repeatable components, reliable redundancy, operator experience", "Capital cost; opex; uptime"],
    ]
    s.extend(T("Table 6. Efficiency levers and what they move.",
               ["Lever", "What to do", "What it improves"], rows,
               [40 * mm, 76 * mm, 54 * mm], font=7.2))

    s.append(img(os.path.join("vf_figs", "fig_energy_intensity.png")))
    s.append(P("Figure 2. Reported lettuce SEC values. Optimised simulations and measured full-facility "
               "values are not directly comparable; the shaded band is the frequently quoted 10-18 kWh/kg "
               "commercial range, not a regulatory or theoretical limit.", tiny))

    s.append(PageBreak())
    return s