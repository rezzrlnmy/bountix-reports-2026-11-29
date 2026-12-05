# -*- coding: utf-8 -*-
"""Section 9: scalability barriers."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def section():
    s = []
    s.append(H1("9. Scalability barriers"))
    s.append(P(
        "Scaling a vertical farm from a pilot to a bankable asset is not the same as scaling a greenhouse "
        "or a field operation. The crop may be the same, but the cost structure, the energy contract, the "
        "water source, the control system and the market are different. This section organizes the barriers "
        "into capital, energy, climate, crop, operations, supply chain, policy and data. It then ranks them "
        "for arid regions and proposes mitigations. The central finding is that barriers are additive and "
        "interacting: a good LED can be cancelled by a bad power contract, a cheap solar PPA can be undone "
        "by demand charges, and a high yield can be destroyed by a small market that cannot absorb the output."))

    s.append(H2("9.1 Capital intensity and the scale paradox"))
    s.append(P("Vertical farms are capital-intensive because they replace land, sunlight and weather with "
               "building, racks, lighting and climate control. Reported capex of EUR 2,500-3,500/m2 is eight "
               "to fifteen times a high-tech greenhouse, and container systems at about EUR 3,023/m2 are "
               "also far above open-field or tunnel costs [19]. The capex does not fall proportionally with "
               "scale: a larger facility may buy cheaper LEDs and better automation, but it also needs more "
               "cooling, more electrical capacity, more water treatment and more redundancy. The result is "
               "a scale paradox: growth can lower unit capex somewhat, but it increases absolute exposure "
               "and the amount of capital at risk if prices, yields or demand move against the project."))
    s.append(P("The post-mortem model in Section 5.2 illustrates the point. A USD 24 million facility producing "
               "about 544 t/year had capex of about USD 44,000 per annual tonne, or about USD 44 per kg of "
               "annual output, before operating costs. At a 5.42% yield on cost, the project was far from "
               "covering its debt at a 7.25% debt cost; the DSCR was 0.82x at 60% loan-to-cost [19]. Those "
               "numbers are not a prediction for every project, but they show the order of magnitude of the "
               "capital-recovery challenge. A project that needs a 10-15% return and has a 12-year life "
               "must generate enough cash flow to service debt and still leave a margin for maintenance, "
               "replacement and risk."))
    s.append(P("Scale also changes the market. A 1,000 t/year facility can be a significant fraction of a "
               "local premium leafy-green market but a rounding error in a national staple market. If the "
               "local market is too small, the operator must expand geographically, add crops or export, "
               "each of which adds logistics, cold chain and regulatory complexity. The scalability barrier "
               "is therefore not only physical; it is the availability of a customer base that can absorb "
               "the output at a viable price."))

    s.append(H2("9.2 Energy price and contract structure"))
    s.append(P("Energy is the largest controllable opex line in a vertical farm and the most sensitive to "
               "tariff design. At 10 kWh/kg, every USD 0.01/kWh change in the effective electricity price "
               "is USD 0.10/kg. At the post-mortem's 16.53 kWh/kg, the same change is USD 0.165/kg. A move "
               "from USD 0.12 to USD 0.18/kWh, the example in the post-mortem, cut EBITDA by 41.5% [19]. "
               "That is not a small operational fluctuation; it is a change in the viability of the business."))
    s.append(P("The tariff is not a single number. It includes the commodity energy charge, fuel surcharges, "
               "transmission and distribution, demand charges, power factor penalties, taxes and any "
               "capacity reservation. A solar PPA can lower the commodity price, but the farm may still "
               "pay for grid connection, firm capacity, backup generation and demand charges. A time-of-use "
               "tariff can help if the load can shift, but lighting is often a firm daytime load and "
               "cooling peaks in the afternoon. The contract structure—fixed-price, indexed, take-or-pay, "
               "with or without a capacity obligation—matters as much as the headline price. Arid regions "
               "with high solar insolation but variable cloud, dust and grid reliability need a firm-power "
               "strategy, not just a low average price."))

    s.append(H2("9.3 Climate, extreme events and system resilience"))
    s.append(P("Hot, dry, dusty climates create a combination of high sensible cooling loads, low ambient "
               "humidity, high solar irradiance, dust deposition and extreme heat events. The cooling "
               "system must reject heat to air that is already hot; the chiller's efficiency falls as the "
               "condensing temperature rises. Dust can reduce solar gains and foul filters and panels; "
               "heat waves can push the cooling system outside its design point; grid outages can stop "
               "lighting, pumps and controls. A vertical farm that lacks redundancy may lose a whole crop "
               "in a single event. The design should include emergency cooling, backup power, air filtration, "
               "water storage and a climate-control strategy that can operate during partial outages."))
    s.append(P("Arid regions also have a water-security dimension. A heat wave increases evapotranspiration "
               "and cooling demand; a drought can reduce municipal water or increase desalination costs. "
               "The farm's water and energy systems should be sized for the worst plausible year, not the "
               "average. That is a capital cost, and it is part of why arid-region projects can be more "
               "expensive than their nominal climate metrics suggest."))

    s.append(H2("9.4 Crop mix and market pull"))
    s.append(P("The crop must earn enough per square metre and per kilowatt-hour to support the capital "
               "and operating structure. Leafy greens, herbs and microgreens have high value per kilogram "
               "and relatively short cycles; they are the natural early market. Tomatoes and strawberries "
               "can be higher value per plant but require more light, space and often more complex "
               "pollination and truss management. Staple crops are not viable in current indoor systems "
               "because the energy and capital per calorie are too high. The market pull is equally "
               "important: a premium local market may pay USD 8-15/kg for herbs, while a commodity lettuce "
               "market may pay USD 1-2/kg. The same farm can be viable in one crop and not the other."))
    s.append(P("Market pull also includes seasonality, shelf life and retailer specifications. A local "
               "restaurant or high-end grocery may buy small volumes frequently; a large retailer may "
               "require consistent quality, packaging, food-safety certification and long-term contracts. "
               "A farm that produces well but cannot sell at a stable price has a yield problem in economic "
               "terms. The most common failure mode is not a crop that refuses to grow; it is a farm that "
               "produces a surplus of a crop with a falling price and no diversified offtake."))

    s.append(H2("9.5 Operations, labour and food safety"))
    s.append(P("Labour is highly variable: the review's range of 20-400% of opex reflects crop, automation, "
               "country and production model [19]. A low-automation leafy-green farm can be labour-intensive "
               "in seeding, transplanting, harvesting, packing and cleaning; a highly automated facility can "
               "shift labour into maintenance, controls and engineering. Skilled technicians are scarce and "
               "expensive, especially for LED, HVAC, refrigeration and data systems. The 24/7 operation "
               "requires shifts, training, redundancy and succession planning. Food safety is not a "
               "peripheral concern: water quality, nutrient solutions, sanitation, pest control and employee "
               "hygiene all affect produce safety. A food-safety incident can shut a facility and destroy "
               "customer confidence."))
    s.append(P("Arid regions add heat stress for workers, dust and water constraints for sanitation, and "
               "sometimes labour-market and visa constraints. Automation can reduce direct labour but "
               "increases the need for reliable equipment and technical support. The operational barrier "
               "is therefore not simply “too much labour”; it is the difficulty of maintaining a sterile, "
               "precise, continuous operation with a stable workforce in a remote or harsh environment."))

    s.append(H2("9.6 Supply chain, logistics and market access"))
    s.append(P("Vertical farms are often sited near consumers to reduce transport and freshness, but the "
               "local market may be small. A facility in a business district may serve restaurants and "
               "hotels; a facility near an airport or industrial zone may serve institutional customers; "
               "a facility near a large city may serve retail. Each channel has different volume, price, "
               "packaging, food-safety and delivery requirements. Cold chain is critical for leafy greens "
               "and berries; a farm that cannot maintain temperature in storage and transport loses shelf "
               "life and revenue. Import competition can also limit price: a country that imports cheap "
               "field-grown produce may not be able to pay a domestic premium for locally grown "
               "vertical-farmed produce unless food security, freshness or premium positioning justifies it."))
    s.append(P("The supply chain also includes inputs: LEDs, drivers, racks, substrates, nutrients, seeds, "
               "spare parts and service technicians. A remote facility may face long lead times and high "
               "transport costs for critical spares. Standardisation and modularity help, but they can "
               "reduce crop-specific optimisation. The scalability barrier is the interaction of market "
               "size, logistics, food-safety certification and input availability, not any single factor."))

    s.append(H2("9.7 Policy and institutional risk"))
    s.append(P("Policy can make or break a project. Subsidies, concessional finance, land leases, tax "
               "incentives, food-security programs and renewable-power mandates can improve bankability. "
               "Tariff reform, subsidy removal, currency movements, changes in water allocation, export "
               "restrictions or land-use rules can reverse the economics. Arid regions often have strategic "
               "food-security objectives that support domestic production, but the support may be tied to "
               "specific crops, scales or ownership structures. A project designed around a subsidy that "
               "expires in five years is not a 12-year asset."))
    s.append(P("Institutional risk also includes the reliability of the grid, the speed of permitting, the "
               "availability of land and water rights, and the enforceability of contracts. In some "
               "markets, these are manageable with experienced partners and phased investment; in others, "
               "they are material risks. The report does not assess a specific jurisdiction's legal or "
               "regulatory regime; it flags policy and institutional risk as a first-order scalability "
               "barrier that belongs in any project finance model."))

    s.append(H2("9.8 Data opacity and the comparability barrier"))
    s.append(P("The literature and the market are full of numbers that cannot be compared because the "
               "boundaries differ. A vendor may report lighting-only energy, a research group may report "
               "a simulated optimum, a utility may report a delivered tariff, and a government may report "
               "a market size. Capex may be per floor or per cultivated area; yield may be capacity or "
               "actual; water may be irrigation only or total; carbon may be operational or lifecycle. "
               "This opacity is a barrier in its own right because it prevents investors, operators and "
               "policymakers from comparing projects and from learning from failures. The minimum data set "
               "in Table 16 is a practical response: require the same fields from every project."))

    s.append(H2("9.9 Barrier matrix and severity in arid regions"))
    rows = [
        ["Capital intensity", "Large fixed capex; long asset life; thin margins", "High", "EUR 2,500-3,500/m2; 8-15x greenhouse; post-mortem DSCR 0.82x [19]", "Staged investment; modular design; concessional finance; offtake"],
        ["Energy price and contract", "Firm power; demand charges; tariff risk; solar profile mismatch", "High", "58-73% of opex in one review; 41.5% EBITDA drop from a 0.06/kWh move [19]", "Solar PPA with firm capacity; storage; demand management; index clauses"],
        ["Cooling and climate", "High sensible load; lower chiller COP; dust and heat events", "High", "Riyadh 86% above Stockholm; 10.1 GWh/year [2]", "Site-specific HVAC design; heat recovery; redundancy; dry/ground coupling"],
        ["Water source", "Desalination or municipal water; brine; allocation risk", "Medium-High", "9-22 L/kg vs 100-200 L/kg field; 3 kWh/m3 RO [1][8]", "Recirculation; reuse; renewable-powered desal; brine plan"],
        ["Crop and market", "Low value per kg for staples; small local market; price volatility", "High", "Energy cost can exceed a USD 1-2/kg lettuce price; herbs higher value", "High-value crop mix; offtake; multiple channels; not staples"],
        ["Labour and operations", "24/7 operation; skilled technicians; food safety; maintenance", "Medium-High", "20-400% of opex in one review [19]", "Automation; training; standard operating procedures; redundancy"],
        ["Grid and extreme events", "Outages; heat waves; dust; interconnection", "Medium-High", "Arid design extremes; no single public figure for all sites", "Backup power; grid resilience; robust design; insurance"],
        ["Policy and institutions", "Subsidy expiry; tariff reform; permitting; land/water rights", "Medium", "Context-dependent; not quantified", "Long-term contracts; policy diversification; legal review"],
        ["Data opacity", "Different boundaries; vendor claims; no standard metrics", "High", "7-1000 kWh/kg range; floor vs cultivated capex ambiguity", "Minimum data set; independent audits; standardised reporting"],
        ["Supply chain and logistics", "Small market; cold chain; input lead times", "Medium", "Context-dependent", "Local offtake; modular inputs; service networks"],
    ]
    s.extend(T("Table 19. Barrier matrix for arid-region vertical farming.",
               ["Barrier", "Mechanism", "Severity", "Evidence", "Mitigation"], rows,
               [26 * mm, 36 * mm, 20 * mm, 44 * mm, 44 * mm], font=6.8))

    s.append(H2("9.10 Which constraint binds first?"))
    s.append(P("The binding constraint depends on the project. For a low-value lettuce crop in a liberalized "
               "market with grid electricity, the binding constraint is often the energy cost and the "
               "produce price: the project cannot cover its cash costs. For a high-value herb crop with "
               "a solar PPA, the binding constraint may be capital cost and utilization. For a large "
               "facility in a hot, humid Gulf summer, the binding constraint may be cooling capacity and "
               "grid reliability. For a water-scarce inland site, the water source and brine plan may "
               "bind. The report's recommendation is to identify the binding constraint with site-specific "
               "data and direct investment there, rather than spreading marginal spending across many "
               "inefficiencies."))
    s.append(P("A useful diagnostic is to build a simple per-kg bridge: produce value, minus energy, water, "
               "nutrients, labour, packaging, maintenance, capital charge and contingency. The largest "
               "negative line is where the project is most exposed. If energy is the largest line, fix the "
               "power contract. If labour is the largest line, redesign the crop or automate. If market "
               "is the largest line, change the crop or the customer. If capital is the largest line, "
               "reduce the scale or improve the yield. This is more useful than a single “efficiency "
               "score” because it tells the team what to do next."))

    s.append(C(
        "The binding constraint is usually a stack of small frictions, not one fatal factor",
        "A vertical farm can have good LEDs, a reasonable crop and a strong team and still fail because "
        "the power contract includes a demand charge it did not model, the local market cannot absorb "
        "the volume, or the cooling system is undersized for a heat wave. The practical implication is "
        "to stress-test the whole cost bridge, not just the lighting electricity use, and to stage the "
        "investment so that the next tranche is justified by measured performance."))

    s.append(PageBreak())
    return s