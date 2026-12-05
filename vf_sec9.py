# -*- coding: utf-8 -*-
"""Sections 11-13: recommendations, limitations, conclusion."""
import os

from reportlab.lib.units import mm
from reportlab.platypus import PageBreak

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def recommendations():
    s = []
    s.append(H1("11. Policy and commercial recommendations"))
    s.append(P(
        "The analysis suggests a small number of high-leverage actions. They are aimed at making the "
        "evidence better, the power and water contracts more honest, the crop and market choices more "
        "disciplined, and the investment staged enough to learn. They are not a claim that every arid "
        "region should build vertical farms. They are a framework for deciding where, for what crop, "
        "with what support, and at what scale."))

    s.append(H2("11.1 For governments and public agencies"))
    s.append(B(
        "<b>Publish a minimum data set and definitions.</b> Require or encourage reporting of SEC, WUE, "
        "yield, capex (floor vs cultivated area), energy source and system boundary. A standard data "
        "set makes projects comparable and reduces the cost of due diligence."))
    s.append(B(
        "<b>Design support around results and stages, not announcements.</b> Concessional finance, "
        "guarantees and grants should be tied to measured milestones: metered yield, energy per kg, "
        "uptime and offtake. Full construction grants can subsidize losses before the operating model "
        "is proven."))
    s.append(B(
        "<b>Procure firm renewable power with the load in mind.</b> Solar and wind should be contracted "
        "with storage, demand response or firm capacity so that a farm can use the output when the "
        "crop needs it. A low average price that arrives at 2 p.m. is not a solution for a 24-hour "
        "lighting and cooling load."))
    s.append(B(
        "<b>Price water and energy transparently.</b> Tiered tariffs and water pricing that reflect "
        "scarcity encourage efficiency, but they must be designed with food-security and smallholder "
        "protections. Hidden subsidies can undermine the very efficiency the policy is trying to create."))
    s.append(B(
        "<b>Streamline permitting, land and grid connection for strategic projects.</b> Long lead times "
        "and uncertain interconnection can erase the value of a good technology. A transparent process "
        "with clear milestones is better than an unpredictable one."))
    s.append(B(
        "<b>Support independent verification and extension.</b> Third-party audits, reference sites and "
        "operator training help the market distinguish real performance from marketing. Research funding "
        "should prioritize arid-region field data and hybrid systems, not only LED physics."))
    s.append(B(
        "<b>Use food-security policy strategically.</b> Local production of perishable, high-value crops "
        "can reduce spoilage and improve fresh supply. It is not a substitute for staple-calorie "
        "production, strategic reserves or trade. A portfolio approach is more robust than a single-technology bet."))

    s.append(H2("11.2 For developers and operators"))
    s.append(B(
        "<b>Choose the crop for revenue per kilowatt-hour and per square metre.</b> Start with herbs, "
        "premium leafy greens and microgreens where the market can pay. Avoid staple calories unless "
        "policy explicitly supports them."))
    s.append(B(
        "<b>Design for firm power and the solar profile.</b> Model the load by hour, including lighting, "
        "HVAC, pumps, controls and defrost. Include demand charges, outage risk and the cost of firm "
        "capacity. Use storage, flexibility or a hybrid greenhouse where it improves the economics."))
    s.append(B(
        "<b>Build the cost bridge before the design is frozen.</b> Include energy, water, nutrients, "
        "labour, packaging, maintenance, capital charge and contingency. Identify the largest negative "
        "line and test whether the project survives a 20-30% adverse move in that line."))
    s.append(B(
        "<b>Stage the investment and measure at each tranche.</b> A pilot or first module should produce "
        "metered data that can validate the model. Do not scale on vendor projections; scale on measured "
        "yield, energy and cost."))
    s.append(B(
        "<b>Use hybrid and greenhouse designs where natural light is sufficient.</b> Indoor farming is "
        "not always the lowest-energy option. A high-tech greenhouse, a hybrid greenhouse or a combination "
        "of indoor and glasshouse production may use less electricity per kilogram and have different "
        "risk characteristics."))
    s.append(B(
        "<b>Design for maintenance, spares and food safety.</b> A 24/7 operation needs reliable equipment, "
        "trained staff, standard operating procedures and a contingency plan. Food safety, water quality "
        "and sanitation are part of the cost structure, not an afterthought."))
    s.append(B(
        "<b>Secure offtake and power before construction.</b> Align the scale of the farm with contracted "
        "demand and a firm power agreement. A farm that can sell 70-80% of its output under contract is "
        "in a different risk category from one that must sell spot."))
    s.append(B(
        "<b>Report the boundary.</b> Publish or disclose what is included in the energy and water numbers: "
        "lighting, HVAC, water treatment, desalination, pumping, embodied infrastructure and transport. "
        "Transparency is a commercial asset as well as an ethical one."))

    s.append(H2("11.3 For buyers, investors and lenders"))
    s.append(B(
        "<b>Require metered data and an audited capex.</b> Ask for the energy by end use, the water source "
        "and use, the yield per square metre and per year, and the capex basis. A model that cannot "
        "survive a site visit is not a business case."))
    s.append(B(
        "<b>Benchmark against the right range.</b> Use 10-18 kWh/kg for commercial lettuce and 60-105 kg/m2/year "
        "as planning ranges, with 4.4 kWh/kg treated as a best-case design target, not a promise. Ask "
        "what is included in the boundary and how the figure was produced."))
    s.append(B(
        "<b>Check the energy-cost ratio.</b> Energy cost per kilogram should be a minority of the contract "
        "price. If energy is 60-90% of revenue, the project is highly exposed to tariff and crop-price "
        "moves."))
    s.append(B(
        "<b>Stress-test the capital charge.</b> Capex per annual kilogram, debt service coverage, equity "
        "ratio, asset life and interest rate matter as much as the operating margin. A project with a "
        "thin DSCR can fail even with good yields."))
    s.append(B(
        "<b>Specify performance and penalties.</b> Contracts should define yield, energy, uptime, water "
        "quality, food safety and remedies. Vendor claims should be tied to measurement and payment, not "
        "to brochure language."))
    s.append(B(
        "<b>Treat “green” claims as claims.</b> Water savings, carbon savings and “zero impact” language "
        "require a boundary, a source and a method. A farm on a coal-heavy grid with desalinated water "
        "is not automatically low-carbon, and a farm that saves irrigation water may still be energy-intensive."))

    s.append(H2("11.4 For researchers and policymakers"))
    s.append(B(
        "<b>Produce full-facility, metered arid-region data.</b> Most published values are simulations, "
        "temperate cases or vendor claims. Field data with a common boundary would be more valuable than "
        "another optimized model."))
    s.append(B(
        "<b>Standardize reporting.</b> Adopt a minimum data set for crop, fresh/dry weight, light, HVAC, "
        "water, energy, cost and boundary. Make the data available where possible, with appropriate "
        "commercial protections."))
    s.append(B(
        "<b>Integrate techno-economic and life-cycle analysis.</b> Energy, water, carbon, capital and "
        "market risk should be analyzed together. A project that is energy-efficient but water-intensive "
        "or capital-inefficient is not sustainable."))
    s.append(B(
        "<b>Study hybrid and multi-technology systems.</b> The future is likely to be a portfolio of "
        "greenhouses, indoor farms, aquaculture and field production, not a single dominant technology. "
        "Research should compare them at the system level."))
    s.append(B(
        "<b>Treat failures as data.</b> Post-mortems of bankrupt projects, underutilised plants and "
        "failed expansions are valuable. Public failure analysis can save the next generation from "
        "repeating the same capital and pricing mistakes."))

    s.append(H2("11.5 Recommendation summary"))
    rows = [
        ["Governments", "Publish a minimum data set; stage support; procure firm renewables; price water and energy; streamline permitting", "Reporting coverage; DSCR of supported projects; energy per kg; water per kg", "2-5 years"],
        ["Developers", "Choose high-value crops; design for firm power; build the cost bridge; stage investment; use hybrid designs", "EBITDA per kg; DSCR; uptime; water and energy intensity; capex per annual kg", "Project life"],
        ["Buyers / investors", "Require metered data and audited capex; benchmark ranges; stress-test; contract performance", "Energy cost share of price; DSCR; offtake; variance from business case", "Due diligence / loan life"],
        ["Researchers", "Full-facility arid-region data; standardized reporting; integrated LCA/TEA; failure analysis", "Data completeness; reproducibility; use of findings in project design", "Grant / publication cycle"],
    ]
    s.extend(T("Table 25. Recommendations by actor, action and metric.",
               ["Actor", "High-leverage actions", "What to measure", "Horizon"], rows,
               [26 * mm, 64 * mm, 56 * mm, 24 * mm], font=7.1))

    s.append(H2("11.6 What would change the conclusions"))
    s.append(P("The conclusions are conditional on current costs, tariffs and technology. Several developments "
               "would change them. Cheap firm solar and storage, above all, would make the energy line "
               "more flexible and could allow a wider range of crops and locations. Higher LED efficacy "
               "would reduce lighting energy, but HVAC and other loads would remain. Higher produce prices "
               "for premium crops would improve viability; lower prices would make it harder. Carbon pricing "
               "or a low-carbon grid would change the carbon comparison; water pricing or reallocation would "
               "change the water comparison. Standardized data would make the market more efficient, even "
               "if it does not change the underlying physics. Conversely, energy price escalation, subsidy "
               "removal, water scarcity or a shift toward low-value commodity production would weaken the "
               "case for indoor farming in arid regions."))
    s.append(P("The report's central conclusion is therefore stable: vertical farming can be a useful part "
               "of an arid-region food and water strategy, but it is a premium, high-value, capital-intensive "
               "tool, not a universal solution. Its future depends less on a single technological breakthrough "
               "than on the quality of the power and water contracts, the crop and market selection, and "
               "the discipline to measure and stage investment."))
    s.append(PageBreak())
    return s


def limitations():
    s = []
    s.append(H1("12. Limitations and research agenda"))
    s.append(H2("12.1 Evidence limitations"))
    s.append(P("This is a desk-based synthesis. No primary data were collected, no vendor was contacted and "
               "no product was tested. The report relies on peer-reviewed studies, government and utility "
               "documents, operator press releases, trade coverage and secondary summaries. The evidence "
               "base has several limitations."))
    s.append(B(
        "<b>Few arid-region full-facility measurements.</b> Most published energy and cost data come from "
        "temperate research cases, simulations or single commercial operations. The Riyadh, Dubai and "
        "Saudi cases are important but limited in number and often vendor-reported."))
    s.append(B(
        "<b>Heterogeneous systems and boundaries.</b> Crop, lighting, HVAC, water, scale and boundary "
        "definitions vary widely. The 7-1000 kWh/kg range is a warning about comparability, not a "
        "precise estimate of any one farm."))
    s.append(B(
        "<b>Vendor and operator reports.</b> Scale, water-saving and output claims may be accurate but "
        "are not audited. They are labelled vendor-reported throughout."))
    s.append(B(
        "<b>Price and exchange-rate assumptions.</b> Electricity prices, capex and produce prices vary by "
        "site and year. The report uses reference exchange rates and illustrative prices; a real project "
        "must use current quotes and local tariffs."))
    s.append(B(
        "<b>No financial advice or project appraisal.</b> The scenarios are illustrative arithmetic, not "
        "a recommendation. Readers should obtain legal, technical, financial and environmental advice "
        "for a specific project."))
    s.append(B(
        "<b>Rapid change.</b> Technology costs, tariffs, policies and company fortunes change quickly. "
        "The evidence is current to 5 December 2026, but figures should be refreshed before use in a "
        "binding decision."))

    s.append(H2("12.2 Research agenda"))
    s.append(P("Six questions would most improve the evidence base:"))
    s.append(B(
        "<b>What is the full-facility, metered SEC and WUE of commercial vertical and hybrid farms in "
        "arid regions, by crop and season?</b> This is the highest-priority data gap."))
    s.append(B(
        "<b>How much of the energy is firm power, and how much can be served by solar, storage and "
        "flexibility without compromising yield?</b> The firm-power question is central to both cost "
        "and resilience."))
    s.append(B(
        "<b>What is the water-energy-carbon footprint per kilogram of edible dry matter, including "
        "brine and embodied infrastructure?</b> The boundary and the environmental externalities need "
        "more work."))
    s.append(B(
        "<b>Which crop and market combinations have the best revenue per kilowatt-hour and per square "
        "metre in specific arid regions?</b> This is an applied economics question, not only an engineering one."))
    s.append(B(
        "<b>How do policy, finance and contract design affect bankability?</b> Subsidy design, power "
        "purchasing, offtake and risk allocation are as important as the technology."))
    s.append(B(
        "<b>What can be learned from failures and underutilisation?</b> Post-mortems and operator surveys "
        "can reveal the operational and financial barriers that pilots hide."))

    s.append(H2("12.3 What would change the conclusions"))
    s.append(P("The report would be revised by: a sustained decline in firm solar and storage costs; "
               "LED efficacy above 3.5-4.0 µmol/J with good reliability; a new generation of low-energy "
               "cooling or desiccant dehumidification; produce prices or policy support that make low-value "
               "crops viable; standardized reporting that reduces information asymmetry; or evidence that "
               "hybrid systems can match indoor yields at a fraction of the energy. Conversely, higher "
               "energy prices, water scarcity, subsidy removal or a shift toward low-value commodity "
               "production would weaken the case."))
    s.append(PageBreak())
    return s


def conclusion():
    s = []
    s.append(H1("13. Conclusion"))
    s.append(P(
        "Vertical farming in arid regions is neither a universal solution nor a failed technology. It is "
        "a capital-intensive, energy-intensive, water-efficient way to produce high-value perishable crops "
        "close to consumers. The water saving is real and strategically important: a recirculating system "
        "can use about 9 L/kg against 100-200 L/kg for open-field lettuce. The energy penalty is also real: "
        "typical commercial systems use 10-18 kWh/kg, and the arid penalty can add a factor of two to the "
        "energy cost of a kilogram of lettuce compared with a temperate site. The economics depend on the "
        "product per kilowatt-hour, the price per kilogram and the price of firm electricity."))
    s.append(P(
        "The evidence supports a narrow but meaningful role: premium leafy greens, herbs and microgreens "
        "for local and institutional markets, supported by policy capital, firm renewable power and a "
        "water strategy that treats desalination, reuse and efficiency as one system. It does not support "
        "using indoor vertical farming to replace staple-calorie production, or assuming that a low "
        "average solar price is the same as cheap firm power. The 2023-2025 failures show that the gap "
        "between technical capability and financial viability is where most projects die."))
    s.append(P(
        "The most useful next step is not another global market forecast. It is a site-specific data package: "
        "metered energy by end use, water source and use, yield per square metre and per kilogram, itemized "
        "capex, operating costs, contract terms and a stress-tested cash flow. With that data, a project "
        "can be judged on its own merits. Without it, the market will continue to confuse impressive "
        "technology claims with durable business models."))
    s.append(P("The report's five takeaways are: (1) energy intensity is large and variable; use 10-18 kWh/kg "
               "for planning and treat 4.4 kWh/kg as a best case. (2) Arid climates add a cooling and "
               "dehumidification penalty; the Riyadh case is about twice the Stockholm energy cost per kg. "
               "(3) Firm power and the power contract matter more than the average solar price. (4) Water "
               "savings are real but modest in energy terms; the strategic value is in scarcity and "
               "resilience. (5) Commercial viability is crop-, price- and site-specific; premium high-value "
               "crops with firm power are the strongest candidates, staples are not."))
    s.append(P("Prepared by the report author for the Bountix research brief. This document is a desk-based "
               "synthesis of public sources and is not investment, legal, tax or engineering advice. "
               "All URLs were accessed on 5 December 2026.", small))
    return s