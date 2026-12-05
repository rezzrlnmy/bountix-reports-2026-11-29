# -*- coding: utf-8 -*-
"""Section 8: the water-energy nexus."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("8. The water-energy nexus"))
    s.append(P(
        "Water and energy are usually discussed separately, but in arid regions they are a single system. "
        "Water for food can be irrigated from groundwater or rivers, pumped with electricity, treated "
        "with energy, or desalinated with energy. Energy for cooling and pumping can be generated from "
        "solar, wind, gas or coal, each with a different water and carbon profile. A vertical farm's "
        "water claim is therefore only meaningful alongside its energy source and its water source. This "
        "section separates the water footprint from the energy penalty, quantifies the desalination link, "
        "and explains why the water saving is strategic even when the energy cost of the water is small."))

    s.append(H2("8.1 Water footprints: what is actually being compared"))
    s.append(P("A recirculating indoor lettuce system is reported at about 9-22 L/kg, or 110 g of fresh "
               "weight per litre, against roughly 100-200 L/kg for open-field lettuce. That is a 90-95% "
               "reduction in operational water use per kilogram of product [1][5]. Pennisi et al. report "
               "0.110 kg fresh weight per litre, or 9.1 L/kg, with 0.98 kg CO2e/kg and 10 kWh/kg for the "
               "reference system; a photovoltaic and wind-powered variant reaches 0.75 kg CO2e/kg [1]. "
               "The same review's table puts vertical farming at 88 kg edible per vertical square metre "
               "per year, with greenhouse systems at 5-33 kWh/kg and 30-190 g CO2e/kg, and greenhouse "
               "water use at 16-200 L/kg versus 0.5-16 L/kg for vertical farming. Those ranges are broad "
               "because they cover different crops, climates, systems and boundaries."))
    s.append(P("The comparison is not apples-to-apples. Open-field lettuce uses mostly rainfall (green water) "
               "and irrigation water (blue water), while a recirculating indoor system uses almost entirely "
               "blue water from a municipal, well or desalinated source. The “95% less water” claim is "
               "usually about operational water applied to the crop, not about the total water footprint "
               "including the energy used to make that water clean. In an arid region, the blue-water "
               "substitution is the point: the farm is not stealing from the same aquifer as field lettuce; "
               "it is using a managed, often desalinated or recycled supply. The energy cost of that "
               "substitution is the nexus question."))
    s.append(P("Red Sea Farms claims up to 300 L of fresh water saved per kilogram and an 85-90% reduction "
               "in fresh water use through saltwater cooling and irrigation [14][15]. Bustanica claims "
               "about 95% less water than conventional agriculture [11]. These are company or operator "
               "claims. They are directionally consistent with the published ranges for closed hydroponic "
               "systems, but they do not provide a water audit, a comparison baseline or an energy "
               "account."))

    s.append(H2("8.2 Desalination: small per kilogram, large at scale"))
    s.append(P("Seawater reverse osmosis typically uses 2.5-3 kWh per cubic metre of product water, with "
               "the record Saudi plant reported at 2.27 kWh/m3; thermal desalination uses much more, "
               "with multi-stage flash at about 4 kWh/m3 plus 120 kWh/m3 of thermal energy and "
               "multi-effect distillation at 1.5-2.5 kWh/m3 plus about 80 kWh/m3 of thermal energy. "
               "Pre- and post-treatment and pumping add about 0.84 kWh/m3. The energy intensity of "
               "desalination is therefore 2.5-3 kWh/m3 for modern RO, with thermal options higher in "
               "thermal energy but not necessarily in total primary energy [8]."))
    s.append(P("At 9 L/kg, desalinating the water used for lettuce requires 0.027 kWh/kg. At 50 L/kg, it "
               "requires 0.15 kWh/kg. Both are small compared with 10-18 kWh/kg of farm electricity: 0.27% "
               "and 1.5%, respectively. The desalinator's capital and operating cost are also small per "
               "kilogram if the water costs about USD 1.00/m3: USD 0.009/kg at 9 L/kg and USD 0.050/kg "
               "at 50 L/kg. The water-energy penalty is not the reason to doubt the water saving; the "
               "reasons are the cost and reliability of the water source, the brine and marine impacts, "
               "and the fact that the farm may need a dedicated water treatment and pumping train."))
    s.append(P("Scale changes the picture. A 1,000 m3/day desalination plant at 3 kWh/m3 uses 3,000 kWh/day, "
               "or about 1.1 GWh/year, and costs about USD 132,000/year at USD 0.12/kWh, before capital "
               "and maintenance. That is a meaningful industrial load, but it is small next to a vertical "
               "farm's own 10 GWh/year. The farm's cooling and lighting load dominates; the water source "
               "is a supporting utility. The exception is a small, water-scarce site where the desalinator "
               "is the only water supply and its energy is not cheap or reliable."))

    s.append(H2("8.3 The size of the energy penalty, in perspective"))
    rows = [
        ["Open-field lettuce (illustrative 200 L/kg)", "200 L/kg", "0.6 kWh/kg if the water is desalinated or pumped", "About 6% of 10 kWh/kg", "Most field water is rainfall/irrigation; the figure is an upper-bound illustration, not a typical field energy use"],
        ["High-water greenhouse (illustrative 200 L/kg)", "200 L/kg", "0.6 kWh/kg", "About 6%", "Depends on irrigation and climate"],
        ["Recirculating VF (9.1 L/kg)", "9.1 L/kg", "0.027 kWh/kg", "About 0.27%", "Typical reference case; desalinated or municipal water"],
        ["High-water VF (50 L/kg)", "50 L/kg", "0.15 kWh/kg", "About 1.5%", "Includes some humidification or cooling water"],
        ["Desalination only (1,000 m3/day at 3 kWh/m3)", "1,000 m3/day", "3,000 kWh/day", "About 1.1 GWh/year", "A supporting utility, not the farm's main load"],
    ]
    s.extend(T("Table 18. Water use and the energy penalty of desalination.",
               ["Scenario", "Water use", "Energy to produce the water", "Share of 10 kWh/kg", "Note"], rows,
               [38 * mm, 24 * mm, 34 * mm, 32 * mm, 42 * mm], font=7.1))
    s.append(P("The table uses modern RO at 3 kWh/m3 and does not include the energy of treatment, pumping, "
               "distribution or the desalinator's own parasitic loads. It also does not include the carbon "
               "intensity of the electricity. Its purpose is to show that the water-energy trade-off is "
               "not primarily a lighting-energy story. The water saving is large in volumetric terms; the "
               "energy penalty is small per kilogram. That is why the policy case for water-efficient "
               "farming is strong, while the case for calling every vertical farm “green” requires the "
               "grid, the water source and the embodied emissions to be disclosed.", tiny))

    s.append(H2("8.4 Brine, treatment and the environmental boundary"))
    s.append(P("Reverse osmosis does not produce only product water. It rejects a portion of the feed as "
               "brine, typically about half of the feed at moderate recovery, depending on the system. "
               "For 9 L/kg of product, the brine stream is on the order of 18 L/kg, before accounting for "
               "cleaning and pretreatment. At 800 t/year, that is about 14,400 m3/year of brine. The "
               "salinity, temperature, chemical cleaning agents and discharge method determine the "
               "environmental impact. In a coastal arid region, brine discharge can affect marine "
               "ecosystems; in an inland basin, it can affect soil and groundwater. The energy and water "
               "numbers are not the whole environmental story."))
    s.append(P("Thermal desalination has different brines and a much larger thermal footprint; membrane "
               "systems have concentrate management, pretreatment and membrane replacement. The report "
               "does not attempt a site-specific brine assessment because the data are not public. The "
               "general point is that a water-saving claim should be accompanied by a water-quality, "
               "brine and discharge plan, not only a litres-per-kilogram figure."))

    s.append(H2("8.5 Carbon, grid intensity and the water-energy-carbon triangle"))
    s.append(P("The carbon intensity of a vertical farm is the product of its electricity use per kilogram "
               "and the grid's carbon intensity, plus embodied emissions. At 10 kWh/kg and 0.4 kg CO2/kWh, "
               "the operational figure is about 4 kg CO2e/kg; at 0.6 kg CO2/kWh, about 6 kg CO2e/kg. "
               "On a solar PPA with near-zero operational emissions, the operational figure can fall "
               "below 1 kg CO2e/kg, but embodied LED, building and equipment emissions remain. The "
               "published life-cycle range for vertical farms is about 0.16-25 kg CO2e/kg, driven by "
               "crop, system, grid and boundary [1]. Open-field lettuce is often reported in the range "
               "of 0.2-3 kg CO2e/kg, but the comparison depends on transport, packaging and production "
               "method."))
    s.append(P("The water-energy-carbon triangle has three levers: reduce water use per kg; use low-carbon "
               "electricity; and avoid wasting energy on water pumping, treatment or cooling. A farm that "
               "uses 9 L/kg but runs on a gas-heavy grid may have a higher carbon footprint than a farm "
               "that uses 50 L/kg on a solar PPA, depending on the boundaries. Conversely, a farm that "
               "uses 9 L/kg on a coal-heavy grid may be worse than field lettuce in a wet region. There "
               "is no universal “low-water, low-carbon” label; the claim must specify the source, the "
               "grid, the boundary and the crop."))

    s.append(H2("8.6 Policy levers for the water-energy nexus"))
    s.append(B(
        "<b>Price water and energy transparently.</b> Subsidies that make desalinated water or industrial "
        "electricity artificially cheap can encourage waste and delay efficiency. Tiered tariffs, "
        "demand charges and water pricing that reflects scarcity change behavior, but they must be "
        "designed to protect food-security and smallholder needs."))
    s.append(B(
        "<b>Match the water source to the use.</b> Treated wastewater, stormwater, condensate and "
        "irrigation return flows can substitute for high-quality desalinated water in non-food or "
        "lower-risk applications. Food-safety rules determine where that substitution is allowed."))
    s.append(B(
        "<b>Procure renewable power with the right profile.</b> Solar is abundant at noon; cooling and "
        "lighting need firm power. Storage, flexible loads, grid contracts and PPAs should be designed "
        "together, not separately."))
    s.append(B(
        "<b>Disclose the water and energy boundary.</b> A standard report should state the water source, "
        "the desalination or treatment energy, the brine management, the electricity source and the "
        "carbon intensity. Without that, “95% less water” and “10 kWh/kg” cannot be compared."))
    s.append(B(
        "<b>Use water-efficient crops and systems.</b> Leafy greens, herbs and microgreens are water-rich "
        "but high-value; staple crops are calorie-rich but low-value per cubic metre. The nexus argument "
        "supports a diversified strategy: high-value water-efficient crops indoors, field and greenhouse "
        "production for staples, and strict water allocation for both."))

    s.append(C(
        "The water saving is real; the energy cost of the water is small",
        "At 9 L/kg and 3 kWh/m3, desalinating the water in 1 kg of lettuce costs about 0.027 kWh, or 0.27% "
        "of a 10 kWh/kg farm. The financial cost at USD 1.00/m3 is about USD 0.009/kg. That does not make "
        "water unimportant; it makes water a strategic and regulatory constraint rather than a per-kilogram "
        "line item. The right policy response is to price water and energy transparently, disclose the "
        "boundary, and manage brine and discharge, not to assume that water savings automatically imply "
        "energy or carbon savings."))

    s.append(PageBreak())
    return s