# -*- coding: utf-8 -*-
"""Section 3 (degradation estimation) and section 4 (market)."""

import os
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Image, PageBreak
from report_kit import P, B, N, C, TBL, h1, h2, h3, caption, body, body_small, NAVY, TEAL, SAND, GREY

HERE = os.path.dirname(os.path.abspath(__file__))
FIG1 = os.path.join(HERE, "blx_fig1_degradation.png")
FIG2 = os.path.join(HERE, "blx_fig2_cost_stack.png")
FIG3 = os.path.join(HERE, "blx_fig3_lcos.png")


def sec3():
    s = [Paragraph("3. Degradation estimation and the information problem", h1)]
    s.append(P(
        "A second-life business is an information business with a battery attached. The pack's nameplate capacity "
        "is a legal and marketing number; the quantities that determine value are its remaining energy, its "
        "available power, its resistance, its remaining life and its risk of an unexpected failure. Those quantities "
        "are not directly observable and are not all measured the same way. This section separates the measurement "
        "methods, the modelling methods and the data-provenance problem, because conflating them is how repurposers "
        "end up paying for a test that answers the wrong question."))

    s.append(Paragraph("3.1 What SoH should mean", h2))
    s.append(P(
        "State of health is usually defined as current capacity divided by nominal capacity, but that single ratio "
        "hides at least four distinct properties: remaining energy (charge or discharge capacity at a defined "
        "rate and temperature), available power (the maximum discharge or charge rate before a voltage or thermal "
        "limit), resistance (which drives losses and heating) and remaining life (the number of cycles or years "
        "to a failure threshold). A pack can have acceptable capacity and unacceptable power, or acceptable capacity "
        "and a short remaining life. A rigorous due-diligence report should state which definition is being used, "
        "at what rate, temperature and depth of discharge, and over what sample."))
    s.append(P(
        "Related but different terms matter for contracts. State of charge is the current fill level; state of health "
        "is the condition relative to new; state of safety is the risk of an unsafe event; remaining useful life is "
        "a forecast. A buyer who pays for '75% SoH' is not automatically buying 75% of new-pack power, 75% of new-pack "
        "life or 75% of new-pack safety margin. The gap between those four is where commercial disputes live."))

    s.append(Paragraph("3.2 Measurement methods and what each can support", h2))
    s.append(P(
        "No single low-cost method is both fast and accurate across chemistries and histories. Capacity testing is "
        "the reference method but is slow and, at pack level, often requires dismantling or at least a full "
        "charge-discharge window. Impedance methods are fast and can be integrated into grading lines, but they "
        "measure a proxy that depends on temperature, state of charge and cell history. Machine-learning models can "
        "predict life from early data, but only if the model's operating conditions resemble the pack's."))
    s += TBL(
        "Table 5. Degradation estimation methods, information needs and limits",
        ["Method", "What it measures", "Data or equipment needed", "Typical use and accuracy", "Main limitation"],
        [
            ["Reference performance (capacity) test", "Deliverable energy over a full charge-discharge window", "Cycler, controlled environment, time", "Reference for SoH; slow, so sampled or staged", "Does not directly give power or life; results rate- and temperature-dependent"],
            ["Coulomb counting", "Charge in and out integrated over time", "Current and voltage telemetry; known starting point", "State of charge and cumulative throughput; drifts without correction", "Accumulates error; cannot recover a lost starting point"],
            ["Open-circuit-voltage mapping", "Voltage relaxation versus charge", "Rest periods, voltage logging", "State of charge and rough capacity state", "Weak for flat-voltage chemistries such as LFP at high SoC; needs rest"],
            ["Electrochemical impedance spectroscopy / DC resistance", "Kinetic and transport resistance proxies", "Impedance analyzer or BMS resistance estimates", "Fast screening; tracks degradation trends", "Not a direct capacity measure; interpretation is chemistry- and history-dependent"],
            ["Early-cycle machine learning", "Predicts cycle life or classifies degradation regime from early voltage/current curves", "Lots of labelled cycle-life data; representative conditions", "Best published quantitative error about 9.1% from the first 100 cycles; 4.9% classification error from five cycles [14]", "Needs training data from similar cells and duty; poor transfer to new chemistries or unknown histories"],
            ["Model-based state estimation (filters, equivalent-circuit models)", "Combines measurements with a physical model", "BMS telemetry, parameters, occasional ground truth", "Real-time SoH and SoS support; good for control", "Parameter drift; model error can be systematic and invisible to the filter"],
        ],
        [30 * mm, 32 * mm, 32 * mm, 40 * mm, 36 * mm], font=7.2)

    s.append(Paragraph("3.3 Predicting life before fade: what the evidence supports", h2))
    s.append(P(
        "The strongest published result in this area is Severson and colleagues' study of 124 commercial "
        "lithium-iron-phosphate/graphite cells cycled under fast-charging conditions, with cycle lives from 150 "
        "to 2,300 cycles. Using discharge voltage curves from early cycles, before significant capacity fade, "
        "the best models achieved 9.1% test error in predicting cycle life from the first 100 cycles, and 4.9% "
        "test error in classifying cells into two lifetime groups using only the first five cycles [14]. "
        "The dataset was deliberately generated with a common protocol, which is precisely what a repurposer "
        "usually lacks."))
    s.append(P(
        "The implication is not that a vendor's model is wrong; it is that the model's error is conditional on "
        "the similarity between training and deployment. A model trained on new LFP/graphite cells under one "
        "fast-charge protocol may transfer poorly to a 12-year-old NMC pack with a different thermal history, "
        "a different cell supplier and an unknown abuse history. Transfer learning, physics-informed features and "
        "uncertainty bands can reduce but not eliminate that risk. The practical rule is to treat any short-test "
        "prediction as a prior to be updated with a small number of confirmatory tests, not as a substitute for them."))

    s.append(Paragraph("3.4 The data-provenance problem", h2))
    s.append(P(
        "The best inputs would be the pack's first-life record: charge and discharge energy, peak and average "
        "power, charge rates and cut-offs, temperature exposure, state-of-charge window, abuse events, warranty "
        "claims, repairs, module replacements and any accident or recall history. Those data usually sit with the "
        "vehicle owner, the fleet operator, the OEM's battery management system or the dealer. Ownership is "
        "complicated by commercial sensitivity, data-protection rules and the fact that a repurposer is a third "
        "party with no contractual right to the data unless it negotiates one."))
    s.append(P(
        "The EU battery passport is likely to change the baseline. From 18 February 2027, the passport regime "
        "requires state-of-health and related data to be held for individual batteries, with some fields "
        "available to persons with a legitimate interest and others restricted [12]. A repurposed pack placed on "
        "the EU market after that date sits within the passport framework, which creates both a disclosure duty "
        "and a potential source of standardised data. The precise interaction between a repurposer's own test "
        "record and the original manufacturer's record is not fully settled in the guidance, so a compliant "
        "design should assume that the passport is a floor, not a complete first-life history."))

    s.append(Paragraph("3.5 A practical verification package", h2))
    s.append(P(
        "A defensible incoming process combines non-destructive screening, destructive or near-destructive "
        "sampling of a representative subset, and a conservative derating rule. The package below is a design "
        "template, not a certified procedure; the test matrix must be adapted to the standard, the chemistry and "
        "the application."))
    s += TBL(
        "Table 6. Minimum incoming verification template for a repurposed pack",
        ["Stage", "Checks", "Purpose", "Decision rule"],
        [
            ["Document and provenance review", "Invoice, chain of custody, model and cell identifiers, incident and recall history, prior warranty claims", "Establish what is known before spending on tests", "Reject or escalate missing critical history; do not accept 'unknown' as low risk"],
            ["Non-destructive screening", "Visual and mechanical inspection, connector and busbar condition, open-circuit voltage, insulation and continuity, BMS communication", "Detect gross damage, tampering or mismatched packs", "Any safety-critical defect stops the pack; grade as scrap or repair only with a defined process"],
            ["Representative capacity and power sampling", "Full or partial capacity tests on a statistically selected subset; discharge at application-relevant rate and temperature; pulse or DC resistance checks", "Estimate energy and power capability with a stated confidence", "Derate to the lower confidence bound; do not use the mean as the warranty basis"],
            ["Impedance and trend baseline", "EIS or equivalent at controlled conditions; compare with same-model reference data", "Detect ageing patterns that capacity alone hides", "Flag outliers for review; record baseline for later comparison"],
            ["Assembly and system integration", "Stacking, torquing, insulation, thermal interface, BMS configuration, communication and protection coordination", "Ensure the pack behaves as an integrated system", "System-level test before commissioning; no ship without it"],
            ["Commissioning and warranty baseline", "Confirmed capacity, power, resistance and cycle-count baseline; monitoring thresholds; spare and replacement policy", "Create a contractual reference point", "Warranty and insurance terms reference this baseline, not the datasheet"],
        ],
        [32 * mm, 44 * mm, 42 * mm, 52 * mm], font=7.3)

    s.append(Paragraph("3.6 Cost of information and the value of a conservative answer", h2))
    s.append(P(
        "Testing costs scale with the number of packs and the depth of test, while the cost of a bad pack is a "
        "function of its value and the cost of a field failure. That creates a simple economic logic: test deeply "
        "enough that the expected cost of a false accept is lower than the saving from skipping the test. For a "
        "pack purchased at a steep discount, a modest test spend can be justified; for a pack purchased at a small "
        "discount, the same test spend can destroy the margin. This is why price caps from capacity models "
        "(-$37 to $65/kWh for NMC/NCA in some cases) are only meaningful alongside a test cost and a failure-cost "
        "assumption [16]."))
    s.append(P(
        "Sampling is a trade-off between throughput and confidence. Testing every pack is rare in a commercial "
        "line; testing a sample and applying a derating rule is common. The design question is not 'what is the "
        "average SoH' but 'what is the probability that a pack falls below the application floor, and what do we "
        "do when it does'. A conservative answer - fewer packs, lower rating, a replacement reserve - is often "
        "cheaper than an optimistic one that fails a availability commitment."))

    s.append(Paragraph("3.7 Verdict on degradation estimation", h2))
    s.append(P(
        "Estimation is tractable and improving, but it is not a solved commodity. The best methods require either "
        "rich first-life data or deliberately generated test data, and the published error rates are conditional "
        "on that similarity. For a junior-level assessment, the practical conclusion is: specify the SoH definition, "
        "require a test protocol and a confidence statement, derive the warranty and insurance basis from the "
        "measured distribution rather than the datasheet, and budget for augmentation. The highest-leverage "
        "intervention is not a better algorithm but better data rights and standardised provenance at the point "
        "of repurposing."))
    s.append(PageBreak())
    return s


def sec4():
    s = [Paragraph("4. Market structure and demand", h1)]
    s.append(P(
        "The market for second-life EV batteries is best understood as a supply of qualified packs meeting a "
        "demand for flexible capacity. Demand for stationary storage is growing and is not the constraint. Supply "
        "of retired EV packs is growing but is lagging, geographically mismatched and entangled with recycling "
        "competitors who want the same packs. The commercial question is therefore less 'will anyone buy?' than "
        "'who can lawfully, safely and affordably convert a retired pack into a certified, bankable asset, and "
        "at what price?'" ))

    s.append(Paragraph("4.1 Supply: when packs become available", h2))
    s.append(P(
        "Global EV battery demand reached about 1 TWh in 2024 and is projected to exceed 3 TWh by 2030 in the "
        "IEA's stated policies scenario [1]. That growth supports a large and rising pool of retired packs, but "
        "with a lag: vehicles sold today retire years later, and the first large cohorts are concentrated in "
        "markets with early EV adoption. The IEA also notes that most companies in the reuse sector are based in "
        "Europe, and that economic viability is complicated by upstream competition from recyclers seeking access "
        "to end-of-life batteries and downstream competition from falling new-battery prices [1]."))
    s.append(P(
        "Feedstock is not only retired EVs. End-of-life EV and storage batteries are expected to account for only "
        "about one-third of recyclable feedstock by 2030, with manufacturing scrap making up much of the rest; "
        "it will take about a decade for end-of-life batteries to become the main feedstock [1][2]. For second-life "
        "repurposing, the implication is that early supply will be episodic and geographically concentrated, and "
        "that a repairer cannot rely on a steady national pipeline without contractual offtake or collection "
        "arrangements."))

    s.append(Paragraph("4.2 Demand: where stationary storage needs capacity", h2))
    s.append(P(
        "Stationary storage demand is being driven by peak shaving, renewable integration, grid services, backup "
        "resilience and, increasingly, data-centre and electrification loads. The IEA's earlier outlook put "
        "stationary storage battery demand at about 400 GWh in 2030, roughly 12% of EV battery demand in the same "
        "year in both the stated-policies and announced-policies scenarios [2]. That is a small share of total "
        "battery demand, but it is a high-value share because grid-connected systems compete on reliability and "
        "duration as much as on $/kWh."))
    s.append(P(
        "Second-life packs are a credible supply source for the lower end of that market: 2-hour to 4-hour systems, "
        "C&I peak shaving, solar shifting and backup. They are a weaker source for the fastest grid-response "
        "products and for applications where a single failure breaches a service-level agreement, unless the "
        "operator can absorb the risk through monitoring, spares and service."))

    s.append(Paragraph("4.3 How large is the market? The estimates disagree", h2))
    s.append(P(
        "Published 2030 estimates span more than an order of magnitude, which is itself informative: the market is "
        "young, definitions differ and some forecasts extrapolate from small bases. The table separates the "
        "estimates and flags the scope problem rather than presenting a single number."))
    s += TBL(
        "Table 7. Competing 2030 estimates for second-life EV batteries",
        ["Source", "Stated figure", "Period and base", "Scope note"],
        [
            ["Technavio [24]", "Market increases by US$1.93 billion during 2026-2030; CAGR 24.7%", "2025 base; 2026-2030 forecast", "A growth increment, not a 2030 stock; fragmented market"],
            ["Research and Markets [25]", "US$20.25 billion by 2030; CAGR 39.1%", "2023-2030", "Broad second-life EV battery market; includes multiple applications and geographies"],
            ["Marqstats [27]", "US$1.84 billion in 2025 rising to US$7.95 billion by 2030; CAGR 33.94%", "2025-2030", "Second-life EV battery energy storage specifically"],
            ["Custom Market Insights [28]", "US$92 billion by 2030; CAGR 45.2%", "2022-2030; US$255 million in 2021", "Outlier: the implied base and growth are not consistent with the other estimates; treat as a scoping error, not a forecast"],
        ],
        [30 * mm, 46 * mm, 36 * mm, 58 * mm], font=7.4)
    s.append(P(
        "A defensible planning range is therefore roughly US$8-20 billion of 2030 market value depending on "
        "definition, with the Technavio increment interpreted as additional value rather than total size. "
        "The strategic read is that the market is large enough to matter and too uncertain to support a single "
        "unit-economics assumption. A business case should carry a range and a break-even acquisition price, "
        "not a point forecast."))

    s.append(Paragraph("4.4 Competitive structure", h2))
    s.append(P(
        "The supply side includes OEM-backed take-back and repurposing programmes, independent battery "
        "repairers and refurbishers, storage integrators who buy and reconfigure packs, and recyclers who may "
        "prefer material recovery. Recycling and repurposing compete for the same feedstock but are not perfect "
        "substitutes: repurposing preserves more value per pack when the pack is healthy and the application "
        "matches, while recycling captures material value and is often the better fallback for low-SoH, damaged "
        "or mixed-chemistry packs. A pathway analysis finds direct recycling most profitable for NMC and "
        "hydrometallurgical recycling most economical for LFP, with lifecycle benefits that depend heavily on "
        "how long the battery is used before recycling [15]."))
    s.append(P(
        "The competitive moat is therefore not cell chemistry. It is qualification: a certified process, a test "
        "laboratory capability, a warranty and insurance product, a logistics network, and a customer relationship "
        "that can absorb performance risk. That favours specialised operators and integrators over commodity "
        "buyers, and it explains why the market remains fragmented."))

    s.append(Paragraph("4.5 Regional differences", h2))
    s += TBL(
        "Table 8. Regional supply, demand and regulatory posture",
        ["Region", "Supply position", "Demand position", "Regulatory and standards posture", "Implication for a repurposer"],
        [
            ["European Union", "Early and active second-life sector; IEA reports most reuse companies are European", "Strong storage build-out and C&I demand", "Batteries Regulation with repurposing chapter, passport from 2027, due diligence and recycled-content rules; harmonised safety testing still developing [10][12]", "High compliance value if data and passport processes are built early; smaller but more rule-driven market"],
            ["United States", "Large retired-pack pool, fragmented collection", "Very large stationary storage build-out and C&I demand", "No federal battery-specific second-life rule; NFPA 855, UL listings, transport rules and state codes; fire-code interpretation varies [7][8]", "Scale with the highest certification burden; liability and insurance terms are decisive"],
            ["China", "Large domestic EV fleet and battery manufacturing base", "Large grid and C&I storage deployment", "Rapidly evolving domestic standards and policy support; less directly comparable to EU/US regimes [1]", "Cost and scale advantages, but standards and off-take structures differ; do not assume transferability"],
            ["Rest of world", "Episodic supply, often informal collection", "Growing storage demand, uneven grid access", "Mixed: some adoption of IEC/UL principles, limited dedicated second-life rules", "Opportunity for pilots and service models; higher information and enforcement risk"],
        ],
        [22 * mm, 34 * mm, 32 * mm, 46 * mm, 36 * mm], font=7.2)

    s.append(Paragraph("4.6 Market verdict", h2))
    s.append(P(
        "Demand is credible and supply is real but constrained by qualification, logistics and financing rather "
        "than by lack of interest. The headline market numbers are too widely scattered to use as a planning input "
        "without a scope adjustment. The practical opportunity is in narrow applications where a verified pack, a "
        "certified system and a service contract can beat a new pack on total cost of ownership, and in building "
        "the data and certification capability that makes the broader market possible later."))
    s.append(PageBreak())
    return s