# -*- coding: utf-8 -*-
"""Cover, executive summary, section 1 (scope/method) and section 2 (technical feasibility)."""

import os
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from report_kit import P, B, N, C, TBL, body, body_small, h1, h2, h3, caption, NAVY, TEAL, SAND, GREY, subtitle, kicker, cover_meta, callout_title, callout_body

HERE = os.path.dirname(os.path.abspath(__file__))
FIG1 = os.path.join(HERE, "blx_fig1_degradation.png")
FIG2 = os.path.join(HERE, "blx_fig2_cost_stack.png")
FIG3 = os.path.join(HERE, "blx_fig3_lcos.png")


def cover():
    navy = Table([[Paragraph(
        "BOUNTIX RESEARCH REPORT &nbsp;|&nbsp; EVIDENCE ASSESSMENT",
        ParagraphStyle_cover_kicker())]],
        colWidths=[170 * mm])
    navy.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    title = Paragraph(
        "Commercial viability and safety standards for second-life electric vehicle battery "
        "repurposing in stationary energy storage applications",
        ParagraphStyle_title())
    sub = Paragraph(
        "Technical feasibility, degradation estimation, regulation, liability and market structure, "
        "with an evidence table and a criteria compliance matrix",
        ParagraphStyle_subtitle())
    meta = Table([
        [Paragraph("Prepared for", cover_meta), Paragraph("Bountix research-report bounty cmxahvzwi00cso30xoo7qx28w", cover_meta)],
        [Paragraph("Deliverable", cover_meta), Paragraph("Self-contained PDF research report (DOCUMENT, research-report)", cover_meta)],
        [Paragraph("Experience level", cover_meta), Paragraph("Junior; industry research, policy brief and data-insight blend", cover_meta)],
        [Paragraph("Date and evidence window", cover_meta), Paragraph("5 December 2026; evidence 2014-2026, analytical focus 2024-2026", cover_meta)],
        [Paragraph("Coverage", cover_meta), Paragraph("Grid-scale, commercial and industrial, microgrid, EV-charging support and backup storage", cover_meta)],
        [Paragraph("Citation style", cover_meta), Paragraph("Bracketed numbers matching the reference list; every figure attributed or labelled as the author's arithmetic", cover_meta)],
    ], colWidths=[42 * mm, 128 * mm])
    meta.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))

    box = Table([[[
        Paragraph("Scope note", callout_title),
        Paragraph(
            "The commissioning brief's narrative description field arrived as an object placeholder rather than "
            "structured text. This report therefore treats the bounty title, summary, skills list and experience "
            "level as the scope statement, and adds an explicit acceptance-criteria compliance matrix in Appendix C. "
            "The brief requested a complete, cited document; that is the standard applied here.", callout_body),
    ]]], colWidths=[170 * mm])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAND),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))

    story = [
        navy, Spacer(1, 22 * mm), title, Spacer(1, 5 * mm), sub, Spacer(1, 12 * mm), meta, Spacer(1, 14 * mm), box,
        Spacer(1, 16 * mm),
        Paragraph(
            "This is an evidence review, not a due-diligence report on any named project. It does not constitute "
            "investment, legal, safety or engineering advice. All market-size estimates are third-party forecasts "
            "with different scopes; they are compared, not averaged, and the divergence is itself a finding.",
            ParagraphStyle_note()),
    ]
    return story


def ParagraphStyle_cover_kicker():
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_LEFT
    return ParagraphStyle("ck", fontName="Helvetica-Bold", fontSize=8.2, leading=11,
                         textColor=colors.HexColor("#9fc7c4"), alignment=TA_LEFT)


def ParagraphStyle_title():
    from reportlab.lib.styles import ParagraphStyle
    return ParagraphStyle("ct", fontName="Helvetica-Bold", fontSize=24, leading=28.5,
                         textColor=colors.HexColor("#12314f"), alignment=0, spaceAfter=0)


def ParagraphStyle_subtitle():
    from reportlab.lib.styles import ParagraphStyle
    return ParagraphStyle("cs", fontName="Helvetica", fontSize=12.2, leading=16.5,
                         textColor=colors.HexColor("#26313c"), alignment=0, spaceAfter=0)


def ParagraphStyle_note():
    from reportlab.lib.styles import ParagraphStyle
    return ParagraphStyle("cn", fontName="Helvetica-Oblique", fontSize=7.9, leading=10.8,
                         textColor=colors.HexColor("#4a5560"), alignment=0, spaceAfter=0)


def exec_summary():
    s = []
    s.append(Paragraph("Executive summary", h1))
    s.append(P(
        "Second-life EV batteries are technically good enough for stationary storage today, but the business case "
        "is not solved by chemistry. The binding constraints are verified state of health (SoH), liability and "
        "insurance, and certification cost. A repurposed pack can cost less to acquire than a new one, yet a "
        "levelised cost of storage (LCOS) that is not lower is entirely possible once remaining life, augmentation "
        "and financing are included. The decision is therefore application-specific and contract-specific, not a "
        "single market verdict."))

    s.append(Paragraph("Key findings", h2))
    s.append(N(1, "<b>The technical case is real but narrower than the market narrative.</b> "
                 "EV packs are typically retired near 80% SoH after 10-20 years and retain 70-80% of nominal capacity, "
                 "which suits peak shaving, daily cycling and backup duty but not high-power or deep-cycle duty [18]. "
                 "Stationary Li-ion design targets of about 6,000 full equivalent cycles and a 70% end-of-life "
                 "threshold are consistent with that use [19]."))
    s.append(N(2, "<b>Degradation estimation is the weakest link in the chain.</b> "
                 "Coulomb counting, open-circuit-voltage mapping, impedance spectroscopy and machine learning each "
                 "answer a different question; only models trained on early-cycle data predict lifetime before "
                 "fade, and the best published error for that task is about 9% on a 124-cell LFP/graphite dataset "
                 "spanning 150-2,300 cycles [14]. A repurposer without first-life data must buy or generate test "
                 "evidence, not infer SoH from a BMS report."))
    s.append(N(3, "<b>Certification is a process, not a product stamp.</b> "
                 "UL 1974 evaluates the sorting, grading and repurposing process; it does not make a battery "
                 "grid-ready. The finished system must still be listed to UL 9540 and UL 1973, with UL 9540A "
                 "thermal-runaway propagation testing informing fire-code compliance. NFPA 855 expects a "
                 "UL 1974-compliant repurposer and reconditioned, tested and approved equipment [3][4][7]. "
                 "Only two standards currently address second life directly, so a harmonised safety case is still "
                 "being built [4]."))
    s.append(N(4, "<b>Cost advantages are real at the component level, not guaranteed at the system level.</b> "
                 "A UL 1974-aligned process costs about $12/kWh at pack level and $41/kWh at module level, and "
                 "full BESS assembly adds $127-144/kWh [16][26]. Acquisition-price caps from the same modelling "
                 "range from about $3/kWh to $70/kWh for LFP and from negative values to $65/kWh for NMC/NCA, "
                 "meaning some NMC packs are a liability unless they carry high residual value [16]. "
                 "Harmonised LCOS work puts second-life systems at $234-278/MWh against $211/MWh for new systems "
                 "over a 15-year project [17]."))
    s.append(N(5, "<b>Regulation is converging but unevenly applied.</b> "
                 "The EU Batteries Regulation has applied since 18 February 2024, creates a repurposing chapter, "
                 "requires a battery passport with state-of-health data from 18 February 2027, and sets recycling "
                 "efficiency and recovery targets that raise the value of taking back packs [10][12]. "
                 "The US has no federal battery-specific second-life rule; it relies on NFPA 855, UL listings, "
                 "transport rules and state codes, which produces patch rather than one standard [7][8]."))
    s.append(N(6, "<b>Liability is the most underpriced risk.</b> "
                 "Financial risk typically sits with the installer rather than the cell or pack maker, most insurers "
                 "do not cover lithium fires, and there is no clear statutory answer to who is liable when a "
                 "repurposed pack fails [21][22][23]. A 30-50% cost advantage is commonly cited as the discount "
                 "needed to compensate buyers for SoH and warranty uncertainty [23]. That is a pricing rule of "
                 "thumb, not a guarantee, and it explains why conservative buyers demand service-level agreements "
                 "rather than asset purchases."))

    s.append(Spacer(1, 4 * mm))
    s.append(C(
        "Verdict: conditionally viable",
        "Second-life repurposing is a viable route to stationary storage for operators who can (a) verify pack "
        "history and test a representative sample, (b) retain performance and safety liability through a service "
        "or warranty structure, and (c) size the asset for a duty cycle that tolerates 70-80% SoH and accelerated "
        "fade. It is not a drop-in cost substitute for new lithium-ion. The strategic case is strongest where "
        "new-pack supply is expensive or constrained, where the duty is moderate, and where the buyer values "
        "supply-chain resilience and embodied-carbon savings alongside price."))

    s.append(Paragraph("What would change the conclusion", h2))
    s.append(B("<b>Falls:</b> new-pack prices falling below the second-life all-in cost, or harmonised second-life "
               "safety testing becoming cheap and fast."))
    s.append(B("<b>Rises:</b> grid-charging and augmentation costs, insurance availability, certification fees, "
               "or a stricter reading of fire-code propagation requirements."))
    s.append(B("<b>Data:</b> standardised first-life telemetry (BMS data, cycle counts, abuse events) as a condition "
               "of warranty, which would reduce the information discount more than any chemistry advance."))
    s += TBL(
        "Table 1. The report at a glance",
        ["Dimension", "Position in this report"],
        [
            ["Question", "Can degraded EV packs be reused for stationary storage at a commercial and safety standard that a rational buyer would accept?"],
            ["Approach", "Structured review of standards, regulation, peer-reviewed ageing and degradation work, agency LCOS and cost modelling, and third-party market forecasts; no primary fieldwork."],
            ["Evidence base", "24 numbered sources, tiered in Appendix A; claims tagged as published, observed or author arithmetic."],
            ["Headline result", "Technically feasible for moderate-duty stationary storage; commercially conditional; safety and liability frameworks are the binding constraints."],
            ["Main uncertainty", "Remaining life and first-life history at pack level, plus insurance pricing, are not observable from public data at project scale."],
            ["What this is not", "Not a site assessment, not a battery engineering design, not legal advice, and not a forecast of any named project."],
        ],
        [34 * mm, 136 * mm], font=7.9)
    s.append(PageBreak())
    return s


def sec1():
    s = [Paragraph("1. Scope, method and evidence base", h1)]

    s.append(Paragraph("1.1 Question and boundaries", h2))
    s.append(P(
        "The report asks whether degraded electric-vehicle batteries can be repurposed for stationary energy "
        "storage applications in a way that is technically feasible, compliant with applicable safety standards, "
        "legally defensible on liability, and commercially attractive to a buyer. It covers grid-scale and "
        "utility storage, commercial and industrial (C&I) storage, microgrids, EV-charging support and backup "
        "power. It excludes battery cell manufacturing, pack redesign for EV applications, and detailed process "
        "design of a repurposing plant. Recycling is treated as a comparator and as the fallback when second-life "
        "economics fail, not as the main pathway."))
    s.append(P(
        "The brief's skills list - battery technology, regulatory analysis, lifecycle assessment, economic "
        "evaluation and risk management - sets the five analytical lenses used below. The experience level is "
        "junior, so the report explains mechanisms rather than assuming specialist knowledge, while still "
        "distinguishing observed evidence from modelling."))

    s.append(Paragraph("1.2 Method", h2))
    s.append(P(
        "The method is a structured evidence review, not a systematic review and not an original study. Sources "
        "were screened in four tiers: (i) primary legal and standards texts, including regulation articles, "
        "standard scopes and code summaries; (ii) peer-reviewed ageing, degradation and pathway studies; "
        "(iii) agency and national-lab cost, LCOS and incident work; and (iv) third-party market forecasts. "
        "Each tier is used for what it is good at: standards for what is required, peer-reviewed work for "
        "mechanisms and error rates, agency work for system-level cost, and forecasts for direction and range."))
    s.append(P(
        "Claims are tagged in Appendix A as <b>published</b> (reported value), <b>observed</b> (documented incident "
        "or filing fact) or <b>author arithmetic</b> (a calculation from stated inputs). The last category is "
        "never presented as data. Where sources conflict - most visibly on market size - the report gives the "
        "range and explains the definitional cause rather than choosing the most quotable number."))
    s.append(P(
        "No primary data were collected: there were no interviews, no site visits, no BMS data access and no "
        "vendor quotes. That is a material limitation for a question whose answer depends on pack-level history. "
        "It is why the report emphasises verification and contract design as the practical levers."))

    s.append(Paragraph("1.3 Note on the commissioning brief", h2))
    s.append(P(
        "The brief's narrative description field contained an object placeholder rather than the structured "
        "Scope, Deliverables and Acceptance text normally carried in that field. The title, summary, skills, "
        "experience level, document type, language and delivery terms were therefore used as the scope statement. "
        "Appendix C maps every element of that statement, plus the deliverables named in the accepted proposal, "
        "to the section that satisfies it, so the compliance position is auditable rather than assumed."))

    s += TBL(
        "Table 2. Evidence tiers and how each is used",
        ["Tier", "Examples", "Used for", "Weight in conclusions"],
        [
            ["Primary law and standards", "EU 2023/1542; UL 1974, 1973, 9540, 9540A; NFPA 855; transport rules", "What is required, by whom, and from when", "Decisive for compliance; not for cost"],
            ["Peer-reviewed ageing work", "Severson et al. 2019; ageing datasets; pathway studies", "Mechanisms, prediction error, recycling versus reuse economics", "High for technical claims"],
            ["Agency and national-lab work", "DOE/OSTI cost model; DOT LCOS study; incident reports", "System cost, LCOS, failure lessons", "High for economics and safety; model-dependent"],
            ["Third-party forecasts", "Market-research houses", "Direction, scale and divergence", "Low as fact; useful as a range"],
        ],
        [32 * mm, 48 * mm, 48 * mm, 42 * mm], font=7.7)
    s.append(Spacer(1, 2 * mm))
    s.append(P(
        "Two evidence cautions apply throughout. First, market estimates frequently mix revenue, installed capacity "
        "and project value, and some extrapolate from very small bases; a 45% CAGR on a $255m base is not "
        "interchangeable with a 25% CAGR on a larger base. Second, standards editions change, and a standard's "
        "scope statement matters more than its number: UL 1974 is a repurposing-process standard, not a "
        "performance certification of the repurposed battery."))
    s.append(PageBreak())
    return s


def sec2():
    s = [Paragraph("2. Technical feasibility", h1)]
    s.append(P(
        "The technical question is not whether a used pack can be made to power something. It is whether a "
        "repurposed pack can be characterised, certified, integrated and operated for a stationary duty cycle "
        "with a predictable safety record. On that narrower question the answer is yes for moderate-duty "
        "applications, with conditions that are engineering and information problems rather than fundamental "
        "chemistry problems."))

    s.append(Paragraph("2.1 Definitions and what changes at end of first life", h2))
    s.append(P(
        "The EU regulation distinguishes preparation for re-use, preparation for repurposing, repurposing and "
        "remanufacturing; repurposing means using a battery, or part of one, for a purpose other than the one "
        "for which it was originally designed, so that it is no longer a waste battery [10]. The distinction "
        "matters commercially because the legal category, the required testing and the remaining warranty can "
        "change when the application changes. A pack that leaves a vehicle at 75% SoH is not the same product "
        "as a new 75% pack: its history, its cell mix and its balance-of-system compatibility are part of what "
        "is being sold."))
    s.append(P(
        "Second-life use also changes the duty. EV packs are designed for high power at low state of charge, "
        "high energy at moderate power, and a narrow temperature window with aggressive thermal management. "
        "Stationary storage is usually the opposite: daily or seasonal energy cycling, deeper state-of-charge "
        "windows, long idle periods, and a requirement to be available at a known time. Those differences can "
        "help - idle time reduces calendar cycling - or hurt, because stationary systems often cycle more "
        "predictably but more deeply than automotive duty cycles."))

    s.append(Paragraph("2.2 Chemistry, fade and thermal behaviour", h2))
    s.append(P(
        "LFP and NMC/NCA are not interchangeable as second-life feedstocks. LFP cells generally degrade more "
        "slowly in calendar time, tolerate higher state of charge and temperature better, and have lower thermal "
        "runaway energy per unit mass, which makes them attractive for stationary applications. NMC and NCA "
        "packs carry higher energy density and higher residual material value, but they fade faster under "
        "high-temperature or high-state-of-charge exposure, and the same modelling that values their cobalt and "
        "nickel also finds acquisition prices that can fall below zero for some first-life histories [16]. "
        "That negative capex is not a pricing insight alone; it is a signal that the pack's condition or "
        "removability makes disposal cheaper than transfer."))
    s.append(P(
        "The practical consequence is a matching problem: LFP suits energy-heavy, moderate-power stationary duty; "
        "NMC/NCA may suit higher-power or shorter-duration duty only where the pack history is well evidenced "
        "and the price reflects that risk. Chemistry also affects the certification path, because testing must "
        "use representative cells from the same model and manufacturer and must reflect the worst-case state of "
        "health rather than a convenient sample [4]."))

    s += TBL(
        "Table 3. Chemistry comparison for stationary second-life use",
        ["Attribute", "LFP", "NMC / NCA", "Consequence for repurposing"],
        [
            ["Typical fade behaviour", "Slower calendar fade, more tolerant of high SoC and temperature", "Faster fade under aggressive conditions; more history-sensitive", "LFP is the lower-uncertainty feedstock; NMC needs stronger screening"],
            ["Energy density", "Lower", "Higher", "NMC favours space- or weight-limited designs; stationary usually prefers cost and safety"],
            ["Thermal runaway energy", "Lower per unit mass", "Higher", "LFP reduces, but does not remove, propagation risk"],
            ["Residual material value", "Lower (lithium, iron, phosphate)", "Higher (cobalt, nickel, manganese)", "NMC can justify collection and transport; LFP often sits near recycling break-even"],
            ["Modelled acquisition cap", "About $3-70/kWh depending on history and application", "About -$37 to $65/kWh", "Negative caps mean some packs are a cost, not an asset [16]"],
            ["Best stationary fit", "Daily cycling, peak shaving, C&I, backup", "Shorter-duration or higher-power duty with strong screening", "Match duty to verified SoH and power, not to nameplate kWh alone"],
        ],
        [30 * mm, 42 * mm, 42 * mm, 56 * mm], font=7.5)

    s.append(Paragraph("2.3 End-of-life thresholds and the second-life window", h2))
    s.append(P(
        "Industry practice retires EV packs when maximum capacity falls to about 70-80% of rated value, typically "
        "after 10-20 years [18]. Those same packs still hold 70-80% of original capacity, which is why they are "
        "attractive for stationary applications with less demanding performance requirements. A 70% threshold "
        "is also used as the end-of-reference-life floor in EU technical-support work on industrial batteries, "
        "and stationary Li-ion cell design targets of about 6,000 full equivalent cycles are proposed for "
        "utility duty [19]."))
    s.append(P(
        "The thresholds are screening rules, not predictions. A pack at 78% SoH may have a different power "
        "capability, impedance and internal distribution of degradation from a pack at 78% measured elsewhere. "
        "Recent survey work explicitly warns that a single capacity threshold can hardly indicate real performance "
        "capability, and recommends combining SoH with power, impedance and abuse history [18]. The engineering "
        "task is therefore to convert a pack-level number into an application-level warranty: what energy, what "
        "power, for how many cycles, at what temperature, with what replacement policy."))
    s.append(Image(FIG1, width=165 * mm, height=165 * mm * 671 / 1562))
    s.append(Paragraph(
        "Figure 1. Illustrative capacity retention against the 80% EV threshold and the 70% second-life minimum. "
        "The fade line is illustrative and linear for clarity; real ageing is nonlinear, often with a knee, and "
        "depends on temperature, state of charge and charge rate. Source: author's construct from the thresholds "
        "in [18][19].", caption))

    s.append(Paragraph("2.4 Ageing mechanisms and operating levers", h2))
    s.append(P(
        "The dominant degradation pathways are solid-electrolyte-interphase growth, lithium plating during fast or "
        "low-temperature charging, transition-metal dissolution and cathode particle cracking, and electrolyte "
        "decomposition. Calendar aging accelerates at high state of charge and high temperature; cycle aging "
        "depends on depth, rate and temperature. The practical levers are therefore well known: keep the pack "
        "cooler, avoid chronic high state of charge, charge gently, and avoid deep discharge. For a repurposer, "
        "these levers are also business levers: a system that operates in a mild window will hold its assumed "
        "SoH longer, which is precisely the quantity the financing model depends on."))
    s.append(P(
        "Two complications are specific to second life. First, the pack's prior operating window is usually "
        "unknown, so the remaining life distribution is wide even when the measured capacity is similar. Second, "
        "the weakest cell or module can set the system limit, and a pack assembled from mixed histories can have "
        "a tail risk that the mean SoH hides. This is why grading must be conservative and why mixed-cell packs "
        "are harder to certify than single-model, single-history packs."))

    s.append(Paragraph("2.5 Testing, grading and the UL 1974 process", h2))
    s.append(P(
        "UL 1974, the Standard for Evaluation for Repurposing Batteries, addresses the process of sorting, "
        "grading and evaluating used batteries for a new application, including disassembly, testing and "
        "reassembly. It is a process and facility standard: it does not by itself certify a battery as grid-ready, "
        "and it does not cover remanufacturing that involves repair or replacement of parts [3][7]. For a "
        "stationary battery energy storage system, the standard expects the battery to be suitable for the intended "
        "end use, with cells from the same model and manufacturer, and testing to UL 1973 using samples "
        "representative of the worst-case state of health and actual repurposed cells [4]."))
    s.append(P(
        "The finished system then needs its own evaluation. UL 9540 covers the complete energy storage system, "
        "including power conversion, controls and integration, and applies the same core requirements to new and "
        "second-life systems. UL 9540A is a test method, not a pass/fail certification: it examines thermal "
        "runaway and fire propagation sequentially at cell, module, unit and installation levels, and its outputs "
        "inform fire-code compliance and suppression design [3][7]. NFPA 855, the dominant US installation "
        "standard, expects repurposing to be carried out by a UL 1974-compliant entity and requires reused "
        "equipment to be reconditioned, tested, placed in good working condition and approved, with approval "
        "typically involving listing to UL 9540 and UL 1973 [7]."))
    s.append(P(
        "The compliance consequence is a sequence, not a single certificate: facility and process (UL 1974), "
        "battery or module (UL 1973), system (UL 9540), propagation evidence (UL 9540A), and installation "
        "approval under the adopted fire code. A repurposer that has only the first step has performed triage, "
        "not achieved market acceptance. The same logic applies in the EU, where the regulation requires "
        "examination, performance testing, packing and shipment to follow adequate quality control and safety "
        "instructions, and where a harmonised safety-testing approach for second life is still described as "
        "to be developed [10][4]."))

    s.append(Paragraph("2.6 Application fit", h2))
    s.append(P(
        "Not every stationary duty is equally suitable. The table below separates applications by how much they "
        "depend on guaranteed energy, sustained power and cycle life. The pattern is consistent: the best second-life "
        "fit is a duty that is energy-rich, power-moderate and predictable, because the cost of a degraded pack is "
        "paid in usable energy and availability rather than in a single high-power event."))
    s += TBL(
        "Table 4. Fit of stationary applications to second-life packs",
        ["Application", "Typical duty", "SoH and power sensitivity", "Suitability and conditions"],
        [
            ["Peak shaving and demand management", "Moderate energy, occasional high power", "Moderate; inverter and derating matter more than pack SoH", "Strong fit; cycle life and response time are the design drivers"],
            ["Daily solar shifting (C&I or utility)", "High energy, moderate power, repeated daily cycles", "High; throughput and augmentation dominate", "Strong fit where new-pack cost is high; monitor augmentation and capacity warranty"],
            ["Grid ancillary services", "Fast, frequent, high-power pulses", "High power and response requirements", "Mixed fit; second-life may work for slower energy services but not for the fastest response products"],
            ["Backup and resilience", "Rare cycling, high energy, long idle", "Low cycle demand; high energy and reliability required", "Good fit if the site can accept a longer replacement interval and a lower state-of-health floor"],
            ["EV-charging support", "Bursty, high-power, variable", "High power and thermal load", "Limited fit unless the pack is new or the duty is derated; heat and duty cycle are unforgiving"],
            ["Data-centre and critical backup", "Very high availability requirement", "Very high; single-point failures matter", "Weak fit on reliability grounds alone; second-life may be acceptable only behind a robust monitoring and replacement regime"],
        ],
        [34 * mm, 36 * mm, 40 * mm, 60 * mm], font=7.5)

    s.append(Paragraph("2.7 Technical verdict and remaining uncertainty", h2))
    s.append(P(
        "The technology is feasible for the applications in the middle of Table 4, provided the pack is graded, "
        "tested and integrated to a defined standard and the system is monitored for the life of the asset. It is "
        "not feasible as a universal drop-in: high-power, high-duty and highest-availability applications retain "
        "a strong preference for new cells because the cost of a single unavailability event exceeds the capex "
        "saving. The largest technical uncertainty is not cell chemistry but information - the absence of reliable "
        "first-life history and of independent, comparable test data. That uncertainty can be managed with "
        "sampling, conservative derating, warranties and monitoring, but it cannot be designed away."))
    s.append(PageBreak())
    return s