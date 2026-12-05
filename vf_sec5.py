# -*- coding: utf-8 -*-
"""Section 7: arid-region deployments."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("7. Arid-region deployments"))
    s.append(P(
        "A review of energy physics is only useful if it is connected to projects that actually exist. "
        "This section examines four public cases in the Gulf and Saudi Arabia: Bustanica in Dubai, "
        "Badia Farms in Dubai, Red Sea Farms in Saudi Arabia, and Pure Harvest Smart Farms in Abu Dhabi. "
        "They are not a random sample. They are the cases that receive the most public attention, and "
        "they differ in design, scale, ownership and energy strategy. What they share is a policy and "
        "market context: food-security goals, import dependence, high solar potential, water scarcity, "
        "and a willingness to spend capital on strategic production. What they do not share is transparent, "
        "audited energy and cost reporting. That gap is itself a finding."))

    s.append(H2("7.1 Bustanica: scale, leadership and a water claim"))
    s.append(P("Bustanica is a vertical farm in Dubai World Central developed by Emirates Flight Catering "
               "(EKFC) and Crop One. It opened in 2022, occupies 330,000 sq ft across three floors, and "
               "was reported with a US$40 million investment, a capacity of more than 1,000,000 kg per year, "
               "a daily output of more than 3,000 kg, and more than one million plants at a time. EKFC "
               "described it as using about 95% less water than conventional agriculture. In 2024 EKFC "
               "acquired the business, making it 100% UAE-owned [11]."))
    s.append(P("The scale arithmetic is worth doing. 330,000 sq ft is about 30,660 m2 of floor area. "
               "More than 1,000,000 kg per year is more than 1,000 tonnes. That is about 32.6 kg/m2/year "
               "of floor area, or roughly 163 kg/m2/year if the facility has six effective growing tiers. "
               "At 10 kWh/kg, the energy demand is about 10 GWh/year; at Dubai's high industrial block of "
               "44 fils/kWh (about USD 0.120/kWh), the energy cost is about USD 1.2 million per year. "
               "At a solar PPA price of USD 0.016/kWh, it would be about USD 0.16 million per year, before "
               "firm-capacity and grid costs. At a high tariff of USD 0.20/kWh, it would be about "
               "USD 2.0 million per year. The range is wide because the tariff and the crop price are not "
               "in the public source."))
    s.append(P("Bustanica's 95% water claim is vendor-reported. It is plausible for a recirculating hydroponic "
               "leafy-green system compared with open-field lettuce, but it is not a water audit. The claim "
               "does not specify the comparison crop, the irrigation method, the recycling rate, the water "
               "source or the boundary. A reader should treat it as a directional benefit, not a verified "
               "saving. The same applies to the output figures: they are capacity or operational claims, "
               "not audited yields or financial statements."))

    s.append(H2("7.2 Badia Farms: a mid-scale operator and a hybrid expansion"))
    s.append(P("Badia Farms operates a 50,000 sq ft (about 4,645 m2) facility in Dubai's Industrial City, "
               "reported from the second quarter of 2020, with a target of 3,500 kg/day across more than "
               "30 varieties and roughly 1,000 lettuce heads per day in early reporting. In 2024 it agreed "
               "a 27-year agreement for a 236,000 sq ft expansion in Food Tech Valley, combining vertical "
               "and horizontal growing models [12][13]."))
    s.append(P("The first facility's output implies about 1,278 tonnes per year at 3,500 kg/day, or about "
               "275 kg/m2/year of floor area. At 10 kWh/kg, that is about 12.8 GWh/year. At 44 fils/kWh "
               "(about USD 0.120/kWh), the energy cost is about USD 1.53 million per year; at 29 fils/kWh "
               "(about USD 0.079/kWh), about USD 1.01 million; at a high tariff of USD 0.20/kWh, about "
               "USD 2.56 million. These figures assume the stated output is achieved, 10 kWh/kg, and a single "
               "tariff. They are order-of-magnitude indicators, not a bill."))
    s.append(P("Badia's hybrid expansion is important for the adoption question because it shows that "
               "operators in the region are not forced to choose between a pure indoor vertical farm and "
               "a conventional greenhouse. A hybrid can use vertical racks for high-value crops and a "
               "greenhouse or horizontal area for lower-value, higher-volume crops. That flexibility may "
               "be more economically robust than a single-technology design, but it also complicates "
               "measurement and energy accounting."))

    s.append(H2("7.3 Red Sea Farms: saltwater, solar and a water-saving claim"))
    s.append(P("Red Sea Farms is a Saudi company founded in 2018. It has raised about USD 10 million in "
               "venture capital and is developing saltwater-cooled and saltwater-irrigated greenhouse "
               "systems, with a pilot at KAUST and a plan for more than six hectares. The company claims "
               "an 85-90% reduction in fresh water use, up to 300 litres of fresh water saved per kilogram "
               "of produce, and a 95% saving compared with other agtech systems [14][15]."))
    s.append(P("Red Sea is not a pure indoor vertical farm. Its design combines greenhouse growing with "
               "saltwater cooling and irrigation, which is a different energy and water system from an "
               "indoor lettuce farm. The 300 L/kg claim is a water-saving figure, not an energy figure; "
               "it does not tell the reader how much electricity the saltwater cooling, pumping or "
               "desalination (if any) consumes. The 85-90% fresh-water reduction is a company claim and "
               "should be read with that caveat. The case is nevertheless important because it shows a "
               "regional innovation path that uses the desert's saltwater and solar resources rather than "
               "assuming abundant fresh water."))

    s.append(H2("7.4 Pure Harvest Smart Farms: a hybrid greenhouse, not a pure vertical farm"))
    s.append(P("Pure Harvest Smart Farms, founded in Abu Dhabi in the mid-2010s, built what it describes "
               "as the first climate-controlled greenhouse in the UAE in 2017. A pilot is reported at "
               "about 600 tonnes per year, with more than one tonne per day at a 5,000 m2 site. The company "
               "has a first greenhouse of about 6,200 m2, a target of about 10 t/week, and a stated UAE "
               "capacity of about 4,000 t/year, with effective capacity of about 45,000 m2 across a larger "
               "portfolio. It has raised about USD 116.4 million and is pursuing partnerships in Saudi Arabia "
               "and Kuwait. The system is a hybrid greenhouse with supplemental climate control and solar "
               "integration, not a pure indoor vertical farm [16][17]."))
    s.append(P("At the first-house output of 520 t/year, 10 kWh/kg implies about 5.2 GWh/year. At 44 fils/kWh "
               "(about USD 0.120/kWh), the energy cost is about USD 624,000 per year; at 29 fils/kWh "
               "(about USD 0.079/kWh), about USD 412,000; at USD 0.20/kWh, about USD 1.04 million. These "
               "are not disclosures from the company; they are arithmetic illustrations using the stated "
               "output and a generic energy intensity. The company's own energy source, tariff and measured "
               "yield are not specified in the public sources used here."))
    s.append(P("The Pure Harvest case is a useful corrective to the assumption that “vertical farm” means "
               "the same thing everywhere. A hybrid greenhouse can use natural light, lower artificial "
               "lighting and a different crop mix; it may have lower energy per kilogram than an indoor "
               "farm, but it also depends on external climate, water and land. The boundary between "
               "“vertical farming” and “high-tech greenhouse” is often blurred in marketing. For analysis, "
               "the reader should ask where the light comes from, how much is artificial, and what the "
               "system boundary includes."))

    s.append(H2("7.5 What the cases demonstrate and what they do not"))
    rows = [
        ["Bustanica", "Large-scale operation in a wealthy, policy-supportive market; food-security and import-substitution story; water-saving claim", "No audited energy, cost or yield data; crop mix and product pricing not specified; water claim is vendor-reported", "What is the metered kWh/kg, the tariff and the actual yield per m2?"],
        ["Badia Farms", "Mid-scale operation with multiple varieties; hybrid expansion; operational continuity since 2020", "Expansion terms and total capacity not fully disclosed; no independent energy or cost data", "What is the capex per m2, the utilization and the energy per kg for each growing model?"],
        ["Red Sea Farms", "Saltwater cooling/irrigation innovation; solar linkage; water-saving claim; agtech ecosystem", "Not a pure indoor vertical farm; no output or energy cost disclosed; company claims are unaudited", "What is the total primary energy per kg, including saltwater cooling and pumping?"],
        ["Pure Harvest Smart Farms", "Abu Dhabi pioneer; hybrid greenhouse; 6,200 m2 first house; 4,000 t/year UAE capacity target; about USD 116.4 million raised", "Capacity target vs actual output; energy source and tariff not fully disclosed; hybrid boundary differs from pure vertical", "What is the artificial-light share, the natural-light share and the total energy per kg?"],
    ]
    s.extend(T("Table 17. What the arid-region cases demonstrate and what they leave open.",
               ["Case", "What the public record shows", "What it does not show", "The question to ask"], rows,
               [28 * mm, 46 * mm, 48 * mm, 48 * mm], font=7.0))

    s.append(H2("7.6 Adoption lessons from the Gulf cases"))
    s.append(B(
        "<b>Policy capital and strategic framing matter.</b> The cases are associated with food-security, "
        "diversification and import-substitution goals, not only with commercial returns. Public or "
        "strategic capital can absorb risks that a purely commercial lender would not. That support is "
        "valuable, but it can also delay the discipline that a competitive market imposes."))
    s.append(B(
        "<b>Scale is real, but the scale is modest relative to global agriculture.</b> A 1,000 t/year "
        "facility is large by vertical-farming standards and small by agricultural standards. It can "
        "matter for a specific premium crop or a specific airport/industrial customer, but it cannot "
        "replace field production of staples."))
    s.append(B(
        "<b>Hybrid designs may be the pragmatic path.</b> Pure indoor vertical farming is the most "
        "energy-intensive option. High-tech greenhouse, hybrid greenhouse and indoor/glasshouse "
        "combinations can use natural light and lower the energy penalty. The adoption question is not "
        "“indoor vs greenhouse” in the abstract; it is which crop, which climate and which capital cost "
        "make each option work."))
    s.append(B(
        "<b>Water claims need energy and boundary disclosure.</b> A 95% water reduction is valuable, but "
        "it can be achieved with more electricity for cooling, desalination or pumping. The useful "
        "question is the combined water-energy-carbon footprint per kg, not the water number alone."))
    s.append(B(
        "<b>Transparency is the next adoption hurdle.</b> The cases show that the technology can operate "
        "at scale. They do not show that the unit economics are robust. Public disclosure of metered "
        "energy, water, yield and cost would help operators, investors and policymakers far more than "
        "another impressive scale announcement."))

    s.append(C(
        "The cases are evidence of appetite and capability, not evidence of unit economics",
        "Bustanica, Badia, Red Sea Farms and Pure Harvest show that capital, permitting and operational "
        "capacity exist in arid regions. They do not provide a comparable set of audited energy and cost "
        "figures. A reader who needs a business case should require a site-specific data package: metered "
        "electricity by end use, water source and use, yield per square metre and per kilogram, capex by "
        "component, operating hours, crop mix and contract terms. Until then, the cases support the "
        "conclusion that vertical and hybrid farming can be part of an arid-region strategy; they do not "
        "support a claim that the strategy is profitable at a given tariff."))

    s.append(PageBreak())
    return s