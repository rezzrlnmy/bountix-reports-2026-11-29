# -*- coding: utf-8 -*-
"""Section 5 (economics) and section 6 (safety standards)."""

import os
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Image, PageBreak
from report_kit import P, B, N, C, TBL, h1, h2, h3, caption, body, body_small, NAVY, TEAL, SAND, GREY

HERE = os.path.dirname(os.path.abspath(__file__))
FIG1 = os.path.join(HERE, "blx_fig1_degradation.png")
FIG2 = os.path.join(HERE, "blx_fig2_cost_stack.png")
FIG3 = os.path.join(HERE, "blx_fig3_lcos.png")


def _crf(r, n):
    return r * (1 + r) ** n / ((1 + r) ** n - 1)


def _lcos(acq, life, energy_kwh=10000.0, cycles=350, dod=0.90, rte=0.85,
          repurpose=12.0, assembly=138.5, om_per_kw=8.0, power_kw=2500.0, r=0.07):
    throughput = energy_kwh * cycles * dod * rte / 1e6  # GWh/yr
    capex = (acq + repurpose + assembly) * energy_kwh
    annual = capex * _crf(r, life) + om_per_kw * power_kw
    return annual / throughput / 1000.0


def sec5():
    s = [Paragraph("5. Commercial viability: costs, prices and levelised cost", h1)]
    s.append(P(
        "The commercial case rests on a comparison that is easy to state and hard to calculate: what does it cost "
        "to acquire, recondition and integrate a used pack, compared with buying a new one, and what does the "
        "resulting system cost per delivered megawatt-hour over its remaining life? The first half is a supply "
        "and processing question. The second is a risk-and-time question, because a cheaper pack with less life "
        "and more uncertainty can cost more per delivered unit. This section builds the cost stack, explains "
        "the acquisition-price cap, presents a screening LCOS model, and then separates the business models "
        "that determine who actually bears the uncertainty."))

    s.append(Paragraph("5.1 The cost stack", h2))
    s.append(P(
        "A UL 1974-aligned process cost is estimated at about $12/kWh at pack level and $41/kWh at module level "
        "for an annual volume of 500 MWh, excluding the components and labour needed to assemble a full "
        "second-life system [16]. Full assembly of the BESS - inverter, enclosure, thermal management, controls "
        "and the rest - adds at least $127-144/kWh of labour and component cost on top of testing and grading "
        "[16][26]. Those figures are the anchor for the stack below. They are unit costs from a cost model, not "
        "quotes, and they move with volume, pack size, cell configuration and the extent of repair required."))
    s.append(TBL(
        "Table 9. Illustrative cost stack per kWh of BESS capacity",
        ["Component", "Unit cost", "Basis and caveat", "Share of a mid-case stack"],
        [
            ["Acquisition of used packs", "$3-70/kWh (LFP cap); -$37 to $65/kWh (NMC/NCA cap)", "Maximum price that preserves a life-adjusted new-system comparison; depends on first-life history and application [16]", "Dominant variable; can be zero or negative"],
            ["Repurposing: test, grade, disassemble, reassemble", "$12/kWh pack; $41/kWh module", "UL 1974-aligned process, 500 MWh/yr, excluding final system assembly [16][26]", "Small at pack level; larger at module level"],
            ["System assembly and balance", "$127-144/kWh", "Inverter, enclosure, thermal management, controls and integration labour and components [16][26]", "Largest single line"],
            ["Transport and collection", "Not separately quantified here", "Scale- and distance-dependent; can be material for low-volume or long-haul flows", "Excluded; treat as a project-specific add-on"],
            ["Commissioning, certification and insurance", "Not separately quantified here", "System listing, propagation testing, fire engineering, monitoring and cover", "Excluded from the stack; material to the total cost of ownership"],
            ["Augmentation and replacement reserve", "Modelled separately as remaining life", "Capacity fade, knee risk and warranty claims", "The cost that reconciles a cheap pack with a shorter asset life"],
        ],
        [38 * mm, 38 * mm, 58 * mm, 36 * mm], font=7.3))

    s.append(Image(FIG2, width=165 * mm, height=165 * mm * 638 / 1562))
    s.append(Paragraph(
        "Figure 2. Illustrative battery cost stack for a 10 MWh system using $12/kWh repurposing, "
        "$127-144/kWh assembly and three acquisition-price cases. The figure is the author's arithmetic from "
        "the unit costs in [16] and [26]; it excludes transport, certification, insurance, augmentation and "
        "financing. Values are about $142-159, $169-186 and $209-226/kWh respectively.", caption))

    s.append(P(
        "For a 10 MWh system, the arithmetic is: repurposing $120,000; acquisition $30,000, $300,000 or $700,000; "
        "assembly $1.27-1.44 million; and a total of roughly $1.43-1.59 million, $1.70-1.86 million or "
        "$2.09-2.26 million. That is $143-159, $170-186 or $209-226 per kWh of nameplate capacity. The "
        "illustrative point is that assembly dominates, so improvements in repurposing process cost have a "
        "much smaller effect on the total than the acquisition price and the remaining life of the pack. It "
        "also means that a low acquisition price can be wiped out by a low remaining life once the levelised "
        "calculation is done."))

    s.append(Paragraph("5.2 The acquisition-price cap", h2))
    s.append(P(
        "The acquisition-price cap is the maximum a repurposer should pay for a pack if the resulting second-life "
        "system is to match a new system on a life-adjusted capital-cost basis. The modelling reports caps of "
        "about $3/kWh to $70/kWh for LFP and from negative values (about -$37/kWh) to $65/kWh for NMC/NCA, "
        "depending on first-life conditions and the intended second-life application [16]. A negative cap is not "
        "a typo: it means the pack's condition or handling cost makes it cheaper to destroy and recycle than to "
        "repurpose at a profit."))
    s.append(P(
        "The caps are only as good as the inputs. They assume a defined remaining life, a defined duty, a defined "
        "assembly cost and a comparison against a new-system baseline. Change the duty to higher power or deeper "
        "cycles, or assume a shorter remaining life, and the cap falls. That is why a repurposer should negotiate "
        "against its own duty and warranty, not against a published average. The cap is also a negotiating tool: "
        "it converts an opinion about a used battery into a number that can be tested against a quote."))

    s.append(Paragraph("5.3 Levelised cost and the remaining-life problem", h2))
    s.append(P(
        "A harmonised LCOS study of utility-scale second-life lithium-ion systems estimates $234-278/MWh over a "
        "15-year project period, against $211/MWh for a new system [17]. That result is important because it "
        "contradicts the simple assumption that a cheaper battery must produce cheaper energy. The gap can arise "
        "from a higher all-in capital cost per installed kWh, a shorter usable life, augmentation or replacement, "
        "higher balance-of-system and financing costs, or a combination. It is a model result, not a universal "
        "price, and it depends on the harmonisation assumptions; but it is the right order of magnitude for a "
        "conservative benchmark."))
    s.append(P(
        "The author's screening model makes the sensitivity explicit. It uses a 10 MWh system, 350 full cycles per "
        "year, 90% depth of discharge, 85% round-trip efficiency, $8/kW-year fixed operating cost, a 7% discount "
        "rate and $12/kWh repurposing plus $138.5/kWh assembly. It excludes augmentation, replacement, "
        "certification, insurance, grid charging and financing costs. Under those assumptions, LCOS falls from "
        "about $103/MWh at eight years and a $3/kWh acquisition price to about $145/MWh at eight years and "
        "$70/kWh, and from about $70/MWh at fifteen years and $3/kWh to about $98/MWh at fifteen years and "
        "$70/kWh. The range is wide, but every case sits below the harmonised second-life benchmark, which is the "
        "expected result of a screening model that omits the costs the harmonised study carries."))
    s.append(TBL(
        "Table 10. Screening LCOS sensitivity (US$/MWh; author's arithmetic)",
        ["Acquisition price", "8-year remaining life", "12-year remaining life", "15-year remaining life"],
        [
            ["$3/kWh", f"{_lcos(3, 8):.0f}", f"{_lcos(3, 12):.0f}", f"{_lcos(3, 15):.0f}"],
            ["$30/kWh", f"{_lcos(30, 8):.0f}", f"{_lcos(30, 12):.0f}", f"{_lcos(30, 15):.0f}"],
            ["$70/kWh", f"{_lcos(70, 8):.0f}", f"{_lcos(70, 12):.0f}", f"{_lcos(70, 15):.0f}"],
        ],
        [40 * mm, 43 * mm, 44 * mm, 43 * mm], font=8.2))
    s.append(Spacer(1, 2 * mm))
    s.append(P(
        "The model is a screening device, not a substitute for a project LCOS. It shows that acquisition price "
        "and remaining life move the result by more than the repurposing cost does, and that the outcome is "
        "highly sensitive to assumptions that are not observable at the point of purchase. A buyer should "
        "therefore require a degradation curve, a warranty and a clear augmentation policy before accepting a "
        "levelised cost claim."))
    s.append(Image(FIG3, width=165 * mm, height=165 * mm * 638 / 1562))
    s.append(Paragraph(
        "Figure 3. Screening LCOS against remaining life for three acquisition prices, using the same assumptions "
        "as Table 10. The dotted line is the $211/MWh new-system benchmark from the harmonised study [17]. The "
        "model is deliberately simplified and sits below the harmonised second-life range because it excludes "
        "augmentation, replacement, certification, insurance and financing costs.", caption))

    s.append(Paragraph("5.4 Business models and who carries the risk", h2))
    s.append(P(
        "The same physical asset can be sold as an asset, leased, serviced or financed. The business model determines "
        "whether the buyer or the repurposer bears SoH risk, and therefore what price is defensible. Evidence from "
        "stakeholder work indicates that end users are more willing to adopt second-life storage when performance "
        "and technology risk are retained by the service provider rather than transferred at purchase [23]. "
        "That points to service and lease models as the better risk-fit for uncertain packs, and outright asset "
        "sales as suitable only where the pack is well evidenced and the buyer has its own testing capability."))
    s.append(TBL(
        "Table 11. Business models and risk allocation",
        ["Model", "What the customer receives", "Who carries SoH and failure risk", "Capital need", "Fit and caveat"],
        [
            ["Outright asset sale", "A certified system with a warranty", "Buyer, subject to warranty terms", "Low for the seller after certification", "Best for well-evidenced packs and sophisticated buyers; warranty cost is the price of risk transfer"],
            ["Lease or capacity reserve", "Available capacity or energy for a term", "Provider, subject to service levels", "Higher; asset sits on provider balance sheet", "Good fit for uncertain packs and availability-critical buyers; requires insurance and replacement funding"],
            ["Refurbishment-as-a-service", "Testing, reconditioning and integration", "Provider, with a defined return or scrap obligation", "Moderate; process and test capability", "Attractive for OEMs and fleets wanting a controlled pipeline; margin depends on volume and yield"],
            ["Aggregation and offtake", "Access to a portfolio of packs or systems", "Shared; depends on contract", "Low to moderate", "Useful for smoothing supply; diligence burden rises with portfolio size"],
            ["Recycling fallback", "Material recovery, not energy capacity", "Recycler", "Low", "The default when SoH, safety or economics fail; preserves material value but not the second-life value"],
        ],
        [30 * mm, 34 * mm, 36 * mm, 30 * mm, 46 * mm], font=7.3))

    s.append(Paragraph("5.5 What the economics imply", h2))
    s.append(P(
        "Three conclusions follow. First, the acquisition price is the main variable, but it is not the only one: "
        "remaining life, augmentation and risk transfer can offset a low purchase price. Second, the all-in cost "
        "gap to new storage is narrower than the headline battery-price gap because assembly and balance-of-system "
        "costs are shared. Third, the business case is strongest where the operator can retain performance risk "
        "through a service model, where the duty is moderate, and where the alternative is not a new pack but a "
        "less reliable or more expensive option such as diesel backup or delayed decarbonisation."))
    s.append(P(
        "Financing is part of the economics, not an afterthought. Early-stage second-life projects have faced a "
        "financing gap because lenders and insurers lack a standard basis for pricing degradation, warranty and "
        "fire risk; warranty terms vary project to project and degradation data are rarely disclosed in a "
        "comparable format [23]. Standardised data, a credible test protocol and an insurance product are therefore "
        "infrastructure investments, not optional extras. They reduce the cost of capital more than a marginal "
        "improvement in repurposing labour cost."))
    s.append(Paragraph("5.6 Commercial verdict", h2))
    s.append(P(
        "Second-life stationary storage is commercially viable in defined niches and not yet a general substitute "
        "for new lithium-ion. The viable cases share a pattern: a moderate duty cycle, a verified or well-tested "
        "pack, a service or warranty structure that keeps performance risk with the party best placed to manage "
        "it, and an alternative that is expensive or unavailable. The weakest cases are high-duty, high-power or "
        "high-availability applications where a single failure is costly and the pack's remaining life is uncertain. "
        "The market can grow without every project being profitable at the same assumptions; the risk is that "
        "headline growth attracts entrants before the data, certification and insurance infrastructure catches up, "
        "producing a cycle of over-supply of ungraded packs and under-priced warranties."))
    s.append(PageBreak())
    return s


def sec6():
    s = [Paragraph("6. Safety standards and certification", h1)]
    s.append(P(
        "Safety standards determine whether a second-life system can be installed, insured and operated. They also "
        "determine cost: certification is a fixed and variable expense that falls with volume but is unavoidable "
        "at project scale. This section maps the standard stack, explains what each instrument does and does not "
        "cover, and uses the January 2025 Moss Landing fire and other incident lessons to identify where second-life "
        "systems differ from new ones."))

    s.append(Paragraph("6.1 The safety stack", h2))
    s.append(P(
        "Battery safety is layered. Cell-level behaviour determines whether thermal runaway can occur; module and "
        "pack design determines whether a runaway is contained, vented or propagated; system design determines how "
        "the battery interacts with power conversion, thermal management, monitoring and protection; installation "
        "and code determine spacing, fire resistance, access and emergency response; and operations determine whether "
        "the system is maintained, monitored and shut down correctly. A second-life pack introduces an extra layer "
        "of uncertainty at the top of the stack: the cell's history is partly unknown, so the design must assume "
        "a range of conditions rather than a single validated one."))
    s.append(P(
        "The standards landscape is not a single chain. In the United States and Canada, UL 1974 covers the "
        "repurposing process, UL 1973 covers battery pack and module performance and safety, UL 9540 covers the "
        "complete energy storage system, and UL 9540A provides a test method for thermal-runaway fire propagation. "
        "NFPA 855 governs installation and is adopted or referenced by codes in many jurisdictions. IEC "
        "complementary standards cover industrial lithium-battery safety and grid-integrated storage, including "
        "unplanned modification of electrochemical systems. Transport is governed separately by UN 38.3 testing and "
        "dangerous-goods rules such as 49 CFR 173.185 in the United States. The EU regulates the product, the "
        "process and the data through the Batteries Regulation [3][4][7][10]."))

    s.append(Paragraph("6.2 What each standard does and does not do", h2))
    s.append(TBL(
        "Table 12. Safety standards and their second-life scope",
        ["Instrument", "Scope", "Covers second life?", "What it does not do"],
        [
            ["UL 1974", "Evaluation for repurposing or remanufacturing batteries; sorting, grading, testing and process/facility requirements", "Yes, as the process standard; cells from the same model and manufacturer; stationary systems tested to UL 1973 at worst-case SoH with actual repurposed cells [4]", "It is a process standard, not a product certification; it does not make a battery grid-ready, and it does not cover remanufacturing involving repair or replacement of parts [3][7]"],
            ["UL 1973", "Battery pack and module design, construction, testing and performance for stationary, auxiliary and other applications", "Yes, applied to the repurposed pack or module", "It does not evaluate the facility process or the full installation; second-life-specific testing conditions must be specified"],
            ["UL 9540", "Whole energy storage system, including power conversion, controls, installation and integration", "Yes; the same core requirements apply to new and second-life systems [3]", "It is not a thermal-runaway propagation test by itself; it does not replace fire-code review or site-specific engineering"],
            ["UL 9540A", "Test method for evaluating thermal-runaway fire propagation at cell, module, unit and installation levels", "Yes, but results depend on the actual cells, modules and configuration", "It is a test method, not a pass/fail certification; it provides data for suppression and code design, not a blanket approval [3][7]"],
            ["NFPA 855", "Installation, placement, fire protection and emergency planning for stationary energy storage systems", "Indirectly; it expects a UL 1974-compliant repurposer and reconditioned, tested, approved reused equipment [7]", "It is not a product certification and does not itself validate battery history; local code interpretation varies"],
            ["IEC 62619 / 62933-5-3", "Industrial lithium-battery safety; safety requirements for grid-integrated storage, including unplanned modification", "IEC 62933-5-3 explicitly addresses unplanned modification; IEC 62619 covers industrial cells and batteries", "Neither is a complete second-life process standard; they do not replace UL 1974 where that is the local expectation [4]"],
            ["UN 38.3 / 49 CFR 173.185", "Transport testing and dangerous-goods classification and shipping", "Partly: they govern movement, not second-life fitness", "They do not assess capacity, power, remaining life or end-use safety"],
        ],
        [24 * mm, 40 * mm, 48 * mm, 58 * mm], font=7.1))

    s.append(Paragraph("6.3 Incident learning: Moss Landing and the limits of the evidence", h2))
    s.append(P(
        "On 16 January 2025, a battery module in the 300 MW / 1,200 MWh first phase of the Moss Landing energy "
        "storage facility in California ignited, causing a large fire that damaged much of the phase. There were "
        "no reported injuries. The site was a legacy design that predated NFPA 855, and investigators and "
        "subsequent analyses emphasised that failed fire-suppression couplings sprayed water onto energized "
        "batteries, contributing to a chain reaction. The incident damaged insurers' and lenders' assumptions and "
        "accelerated review of maintenance, emergency planning and fire-code requirements; most new facilities "
        "now favour outdoor containerized designs and integrated cooling [8][9]."))
    s.append(P(
        "The lessons for second-life systems are specific. First, the failure was not a single cell's runaway "
        "but a system-level interaction between suppression design, energization and fire load. Second, legacy "
        "sites need retroactivity assessment, not just new-build compliance. Third, limited large-scale fire "
        "testing remains a constraint: a full fire test is one of the few ways to establish safe spacing and "
        "propagation behaviour, and upcoming NFPA 855 revisions are expected to make such testing more "
        "explicit [8][9]. For second-life packs, the unknown history adds a further question: whether the "
        "propagation behaviour observed for new cells is representative of a pack with prior cycling, abuse or "
        "mixed modules."))
    s.append(P(
        "There is also a counterpoint worth stating: second-life packs are often operated at lower state of charge "
        "and lower power per unit, which can reduce the energy available in a runaway relative to a fully charged "
        "new pack. That does not make them inherently safer at system level, because the number of cells and "
        "modules is larger and the history is less known. The defensible position is that second-life safety is "
        "conditional on testing, design and operations, not intrinsically better or worse."))

    s.append(Paragraph("6.4 The standards gap", h2))
    s.append(P(
        "A review of stationary battery safety standards found that, so far, second-life batteries are considered "
        "in only two standards: UL 1974 and IEC 62933-5-3, and that a commonly accepted approach to safety testing "
        "of second-life batteries compliant with the EU regulation was still to be developed [4]. That gap has "
        "practical consequences. A repurposer may satisfy the process standard and still face project-by-project "
        "questions about which test reports are acceptable, which state-of-health sample is representative, and "
        "how propagation data from new cells can be extrapolated. Insurers and lenders then price that uncertainty "
        "through exclusions, deductibles or higher premiums rather than through a clear technical standard."))
    s.append(P(
        "The gap is not uniform across jurisdictions. The US relies heavily on UL listings and NFPA 855, with "
        "local fire-code interpretation adding variance. The EU is building a product-and-data regime through "
        "the Batteries Regulation but has not yet produced a single harmonised second-life safety test. Other "
        "markets may adopt IEC principles or national standards without a dedicated second-life framework. The "
        "result is a compliance patchwork: a system that is acceptable in one jurisdiction may need additional "
        "evidence in another."))

    s.append(Paragraph("6.5 Design and operational controls", h2))
    s.append(TBL(
        "Table 13. Safety controls for second-life stationary systems",
        ["Layer", "Control", "Why it matters"],
        [
            ["Cell and pack selection", "Same model and manufacturer; verified history; conservative SoH derating; rejection of damaged or unknown packs", "Reduces the chance of installing a pack with latent defects or an unpredictable failure tail"],
            ["Testing and certification", "UL 1974 process, UL 1973 pack/module, UL 9540 system, UL 9540A propagation evidence, NFPA 855 installation review", "Creates a defensible safety case and a basis for insurance and code approval"],
            ["Thermal and fire protection", "Thermal management, venting and gas detection, fire suppression appropriate to the chemistry and configuration, spacing and barriers", "Limits propagation and gives responders a workable window; suppression must not create a new hazard"],
            ["Monitoring and controls", "State-of-health and state-of-safety monitoring, early-warning thresholds, automatic isolation, BMS coordination", "Moves failure detection from catastrophic to manageable; supports warranty and insurance claims"],
            ["Installation and commissioning", "System-level testing, protection coordination, site-specific fire engineering, emergency plan and responder training", "Addresses the Moss Landing lesson that installation and suppression interactions can dominate outcomes"],
            ["Operations and end of life", "Inspection intervals, thermal-event review, augmentation or replacement triggers, re-certification after modification, responsible end-of-life pathway", "Keeps the safety case valid over the asset life and avoids a silent drift into unmanaged risk"],
        ],
        [30 * mm, 68 * mm, 72 * mm], font=7.5))

    s.append(Paragraph("6.6 Safety verdict", h2))
    s.append(P(
        "The standards provide a credible process for evaluating, testing and installing second-life systems, but "
        "they do not provide a guarantee. The residual risk is concentrated in unknown first-life history, "
        "mixed or repaired packs, installation quality and emergency response. A prudent operator should treat "
        "certification as the floor, not the ceiling: require worst-case-SoH testing, document the test sample, "
        "insure the residual risk where possible, and design the installation so that a single module event is "
        "not a site event. The absence of a harmonised second-life safety test is a real market friction, and it "
        "is one of the strongest arguments for standardised data and test protocols at the point of repurposing."))
    s.append(PageBreak())
    return s