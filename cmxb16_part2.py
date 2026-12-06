# -*- coding: utf-8 -*-
"""Report body, part 2: insurance, incentives, market, recommendations, annexes."""

from reportlab.platypus import Spacer, PageBreak
from cmxb16_lib import S, P, B, src, data_table, table_caption, callout, story_header


def part2():
    f = []

    # ------------------------------------------------------------------ 4
    f += story_header(
        "4. Insurance and risk transfer",
        "A USD 650 million market for launch and in-orbit asset risk is not yet a market for removal interaction risk.",
    )
    f.append(P(
        "<b>4.1 Size and structure of the market.</b> Aon's 2026 market report estimates premium income for risks "
        "attaching in 2025 at more than USD 650 million, an increase on prior years, driven by high-value GEO "
        "launches, launch-vehicle flight-only cover and a steady stream of in-orbit renewals. The report describes "
        "a market with a limited number of specialist underwriters and brokers, capacity concentrated in the London "
        "market and a small number of European and Japanese writers, and rates that have remained at elevated levels "
        "since 2023 [S19]. The premium base is small relative to the value of the objects insured, which is the first "
        "structural constraint: a market that writes USD 650 million a year cannot by itself absorb the tail losses "
        "of a collision between large objects, and it cannot fund a new line of business without a demonstrable loss "
        "history.", "body"))
    f.append(P(
        "<b>4.2 What is actually covered.</b> Commercial space cover is normally structured as four layers: "
        "pre-launch (manufacture and integration), launch (including the launch vehicle and the satellite through "
        "the first year in orbit, often quoted as launch plus one year), in-orbit (physical damage to the insured "
        "asset, including failure and sometimes third-party liability), and third-party liability (injury or damage "
        "to third parties, principally on the ground or to aircraft, under the strict-liability regime of the launching "
        "State). The layers have different insureds, different exclusions and different limits. In-orbit cover is "
        "property cover for the insured satellite; it is not, by itself, liability cover for damage the satellite "
        "causes to someone else. Third-party liability cover is the layer that matters for a debris-removal mission, "
        "because the servicer will be in close proximity to other objects and to the target itself.", "body"))
    f.append(P(
        "<b>4.3 Pricing after the 2023 loss cycle.</b> Aon reports that premium rates for launch and in-orbit risks "
        "more than doubled in some cases after the significant 2023 losses, with increased differentiation between "
        "risk types, and that rates remained elevated throughout 2024 and 2025 and were expected to persist into "
        "2026. The report publishes normalised launch-plus-one-year rates in a band from about 2 per cent to 3.5 per "
        "cent of insured value, with in-orbit rates around 2 per cent in its illustrative table, and notes that "
        "new-technology risks attract cautious deployment of capacity. The practical effect is that the cost of "
        "insuring a novel debris-removal mission is likely to be set by the absence of loss history, not by the "
        "physical risk alone, and that an insurer may price the mission as experimental rather than as operational.",
        "body"))
    f.append(P(
        "<b>4.4 The specific gaps for active debris removal.</b> Five issues recur in the policy and legal literature "
        "and in the design of UK RPO guidance. First, proximity: a servicer operating within metres of a non-cooperative "
        "target may breach collision-avoidance covenants or standard clauses that assume the insured object is the "
        "only thing moving. Second, consent and controlled impact: a capture or controlled de-orbit necessarily "
        "involves contact or controlled energy transfer with an object that was not designed for it, and standard "
        "wording may treat that as an excluded intentional act or as damage to property in the insured's care, "
        "custody or control. Third, ownership and liability: the target may be owned by a private operator, a state "
        "or a defunct operator, and the servicer's liability for damaging it depends on national law and contract, "
        "not on the space insurance policy. Fourth, cleanup: if a mission fragments the target or fails, the cost of "
        "removing the resulting debris is generally outside both property and third-party liability cover. Fifth, "
        "moral hazard and data: insurers need reliable manoeuvre, tracking and failure data to price and monitor "
        "risk, but operators have little incentive to share data that could expose a collision-avoidance lapse.",
        "body"))
    f.append(P(
        "<b>4.5 Why the gap is an incentive gap.</b> If an ADR mission cannot be insured at a rational price, the "
        "private operator must either self-insure, decline the mission, or accept a higher price that the anchor "
        "customer may not pay. If the liability regime is unclear, the insurer cannot price the tail and will load "
        "it. If the regulator has not defined how attribution works during a close encounter, the insurer faces "
        "forum risk. The result is not that risk is absent; it is that risk is unpriceable. That is the economic "
        "meaning of the insurance gap: it suppresses demand for a service whose physical risk may be manageable.",
        "body"))
    f.append(table_caption("Table 2. Space insurance lines and the ADR coverage gap"))
    f.append(data_table(
        ["Cover line", "Typical insured interest", "What it normally responds to", "ADR-specific gap"],
        [
            ["Pre-launch", "Manufacturer and launch provider", "Loss or damage before launch, including integration and transport",
             "Minimal; servicer integration is not the same as a payload launch"],
            ["Launch (L+1)", "Satellite owner and/or launch provider", "Loss of the insured asset during launch and through first-year on-orbit operations",
             "Does not cover the servicer's proximity operations or the target; a separate in-orbit/property policy is needed"],
            ["In-orbit property", "Satellite owner", "Physical damage to the insured satellite from listed perils, including some failure modes",
             "Usually excludes interaction with another object, controlled impact and damage caused by the insured's own proximity operations; exclusions vary"],
            ["Third-party liability", "Operator or launch provider", "Bodily injury and property damage to third parties, often subject to strict or fault-based national rules",
             "May not cover cleanup of debris, damage to the target itself, or loss of the target's service; limits are often far below asset values"],
            ["Disposal / removal performance", "Rarely written as standard", "Would respond to failure to achieve verified disposal within a defined period",
             "No standard product; would require a warranty, a parametric trigger and an independent verification agent"],
        ],
        widths=[0.95, 1.25, 2.15, 2.55],
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>4.6 Design implications for insurers and regulators.</b> A workable ADR insurance market needs four "
        "things: a defined mission architecture and standard contract terms; a shared data protocol for tracking, "
        "manoeuvre and failure; a liability allocation that distinguishes the servicer's fault from the target's "
        "condition and from third-party risk; and a reinsurance or state backstop for the tail. None of these is "
        "technically exotic. They are institutional products. The UK's time-limited zero-liability framework is an "
        "attempt to supply the third; an advance market commitment could supply the second; a disposal bond could "
        "supply the fourth. Insurers would then underwrite a defined risk rather than an undefined one.", "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 5
    f += story_header(
        "5. Economic incentives and public funding",
        "Direct costs, externalities, the procurement evidence base, and a draft incentive package.",
    )
    f.append(P(
        "<b>5.1 The funding reality.</b> There is no established private market for debris removal with repeat "
        "customers. Demand is publicly funded or publicly anchored. ESA's ClearSpace-1 was contracted for "
        "EUR 86 million in December 2020 with an industrial team led by the Swiss start-up ClearSpace SA; the "
        "target was a Vega Secondary Payload Adapter (VESPA) left in a roughly 664 km orbit. In November 2026 ESA "
        "awarded OHB a contract worth more than EUR 102 million as prime contractor, with ClearSpace providing "
        "navigation and capture solutions. The UK has committed GBP 60 million (about EUR 72 million) to UK Active "
        "Debris Removal, a mission to remove two defunct satellites from LEO by 2032, with ClearSpace UK as prime "
        "contractor and a planned 2029 launch from SaxaVord. ESA's Space Safety programme was increased by 30 per "
        "cent to EUR 955 million for 2025-2028, with an ADRIOS cornerstone covering active debris removal and "
        "in-orbit servicing, including the RISE and CAT missions [S15][S16][S17][S21].", "body"))
    f.append(P(
        "These are not commodity purchases. They are milestone-based, target-specific, multi-year contracts with "
        "technology development embedded in them. That structure is appropriate for a pre-commercial market, but "
        "it means the public sector is bearing both the development cost and much of the technical risk. The "
        "economic question is how to convert that demonstration funding into a service market without permanent "
        "subsidy.", "body"))
    f.append(table_caption("Table 3. Publicly funded ADR missions and contracts"))
    f.append(data_table(
        ["Mission / contract", "Client", "Value and year", "Target and scope", "Status note"],
        [
            ["ClearSpace-1 (original)", "ESA", "EUR 86m, Dec 2020",
             "Vega VESPA payload adapter, about 112 kg, roughly 664 km; rendezvous, capture and controlled re-entry",
             "First ESA-funded commercial ADR mission; later re-contracted"],
            ["ClearSpace-1 (prime)", "ESA", "More than EUR 102m, Nov 2026",
             "Same mission, with OHB as prime and ClearSpace for navigation and capture",
             "Contract award at Space Tech Expo Bremen; mission still in development"],
            ["UK Active Debris Removal (UK ADR)", "UK Space Agency / UK Government", "GBP 60m (about EUR 72m), 2025-26",
             "Two defunct satellites in LEO; capture and controlled de-orbit; launch planned 2029 from SaxaVord; target date by 2032",
             "ClearSpace UK prime, with UK industry partners"],
            ["CRD2 Phase I (ADRAS-J)", "JAXA", "Contract value not disclosed",
             "Non-cooperative Japanese H-2A upper stage, about 3 t; proximity operations to about 15 m; autonomous abort before capture",
             "Launched Feb 2024; operations completed; Phase II (ADRAS-J2) planned for FY2027 to attempt capture and removal"],
            ["Space Safety programme (ADRIOS)", "ESA member states", "EUR 955m for 2025-2028 (programme-wide)",
             "Includes ADRIOS cornerstone, RISE and CAT, technology development and mission preparation",
             "30 per cent increase over prior period; subscribed by member states"],
        ],
        widths=[1.15, 1.05, 1.25, 2.15, 1.55],
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>5.2 Cost benchmarks and what they measure.</b> NASA's 2023 cost and benefit study remains the most "
        "useful public basis for order-of-magnitude comparison. It estimates the ClearSpace-1 mission at about "
        "EUR 100 million, comprising about EUR 86 million from ESA and about EUR 14 million from ClearSpace plus "
        "margin, for a 112 kg adapter, or roughly USD 1 million per kilogram. It also estimates a five-year "
        "programme with one removal per year at about USD 540 million per removal, an ELSA-m-type mission at about "
        "USD 60 million to build and launch (a few hundred kilograms) and about USD 40,000 per kilogram if flown "
        "twice on 800 kg targets, and a 9,000 kg rocket-stage removal at roughly USD 10,000 to USD 60,000 per "
        "kilogram depending on architecture [S14].", "body"))
    f.append(P(
        "These figures are not a price list. They come from different years, different target masses and different "
        "assumptions about launch, operations and development. The correct use is as a bounded range: early removals "
        "of small, prepared or accessible objects are likely to cost several million to tens of millions of dollars; "
        "removal of large, tumbling, unprepared upper stages is likely to cost substantially more per object and "
        "may be more expensive per kilogram than a small target because of the operational difficulty. Any claim "
        "that removal will soon cost a few hundred dollars per kilogram should be treated as a long-run theoretical "
        "low end, not a near-term forecast.", "body"))
    f.append(table_caption("Table 4. Direct costs, externalities and who bears them"))
    f.append(data_table(
        ["Cost or benefit element", "Classification", "Illustrative treatment", "Borne by"],
        [
            ["Servicer development and build", "Direct cost", "Project capex; a large share of the EUR 100m-class ClearSpace-1 estimate",
             "Operator, with public co-funding in current contracts"],
            ["Launch", "Direct cost", "Separate launch contract; size and orbit drive cost",
             "Operator or mission integrator"],
            ["Propulsion, rendezvous and capture systems", "Direct cost", "Design, test and flight hardware; scales with proximity difficulty",
             "Operator"],
            ["Mission operations and navigation", "Direct cost", "Multi-month phasing, ground segment, collision avoidance",
             "Operator"],
            ["Insurance premium", "Direct cost to the insured; a transfer to the risk pool",
             "Market premium; does not reduce the underlying loss",
             "Insured operator, partially recovered from premiums"],
            ["Collision-avoidance propellant and downtime", "Direct operating cost, driven by an external risk",
             "Incremental propellant and lost payload time; the risk itself is an externality",
             "Operator, with insurance or constellation sharing"],
            ["Loss of a satellite to collision", "Direct private loss with an external cause",
             "Replacement or write-off; insurance may transfer part of it",
             "Satellite owner, insurer or third party"],
            ["Cleanup of debris created by a failed mission", "Externality (unless assigned by contract or law)",
             "No current compulsory allocation; could be funded by a bond or levy",
             "Public remediation fund, operator or other contributors, depending on design"],
            ["Increased collision risk from unremediated debris", "Externality",
             "Higher manoeuvre, insurance and operations costs across the shell; no single price",
             "All operators in the shell, especially those with least ability to avoid"],
            ["Loss of observation, navigation or communication service", "Externality and, for the affected operator, direct loss",
             "Service interruption, degraded capacity, contractual penalties",
             "Operator and its customers"],
            ["Re-entry casualty and ground-risk reduction", "Benefit, with a residual external risk",
             "Controlled re-entry reduces ground risk; residual casualty risk is very small but not zero",
             "Society, via regulated design and licensing"],
        ],
        widths=[1.75, 1.35, 2.15, 1.5],
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>5.3 Why the distinction changes policy.</b> If the only costs counted are direct mission costs, removal "
        "looks expensive and the case for subsidy is weak. If the social cost of the debris population includes "
        "reduced service availability, higher insurance loading and the risk of a cascading collision, removal can "
        "be economic even at a price above any single operator's direct cost. The error would be to assert a "
        "monetary externality without evidence. The defensible claim is directional and comparative: the private "
        "cost of removal excludes costs that are real, diffuse and borne by parties who are not customers. That is "
        "sufficient to justify public procurement and a levy, not to justify a precise benefit-cost ratio.",
        "body"))
    f.append(P(
        "<b>5.4 Draft incentive package.</b> The following is a design proposal, not a description of existing policy. "
        "It is deliberately sequenced so that each instrument reduces the risk that makes the next one uninsurable.",
        "body"))
    f.append(P(
        "<b>(a) Refundable disposal-performance bond.</b> Every licensed operator with a mission ending in LEO would "
        "post a bond, or provide an approved guarantee, scaled to the satellite's replacement value and the risk "
        "of its orbit. The bond is refundable on verified disposal within a defined period, and forfeited into a "
        "remediation fund if disposal is not achieved. The bond should be ring-fenced for debris removal, not "
        "absorbed into general revenue, and should be sized so that a forfeiture can pay for a credible removal "
        "or contribute to a shared pool. This converts an unmonetised end-of-life obligation into a priced, "
        "collateralised one. It is the cheapest instrument because it uses the operator's own balance sheet and "
        "does not require a new agency.", "body"))
    f.append(P(
        "<b>(b) Advance market commitment for verified removals.</b> A public buyer would commit to purchase a defined "
        "volume of removal services over a defined period at a fixed or declining per-kilogram price, with milestone "
        "payments for approach, capture, controlled separation and verified disposal. The commitment should be "
        "exercised through framework agreements and task orders, so that multiple providers can compete and the "
        "buyer is not locked into a single architecture. A five-year, one-removal-a-year programme at a publicly "
        "disclosed price would give a servicer a revenue forecast sufficient for project finance, which is the "
        "missing element today.", "body"))
    f.append(P(
        "<b>(c) Framework agreements by altitude shell.</b> Removal difficulty varies strongly with altitude, target "
        "mass, rotation and attitude. A portfolio organised by shell (for example roughly 550-600 km, 600-800 km "
        "and 800-1,000 km) allows the buyer to match technique to environment, to pool targets, and to avoid "
        "assuming that one architecture works everywhere. Task orders could include inspection-only, capture-only "
        "and full removal, with payment for verification data even where removal is not achieved. That reduces "
        "the cost of information and lets a servicer build a track record incrementally.", "body"))
    f.append(P(
        "<b>(d) Conditional liability shield and attribution protocol.</b> A liability shield for ADR missions should "
        "be conditional, not automatic. Conditions could include: independent tracking and conjunction assessment "
        "before capture; a pre-mission attribution plan; real-time data sharing during the encounter; a requirement "
        "to use collision-avoidance manoeuvres where a third-party object is predicted to intersect; and insurance "
        "or a bond covering residual loss. Within those conditions, the servicer's liability for damage to the target "
        "or for unavoidable third-party damage could be capped or reallocated, as the UK has done for pre-2030 RPO "
        "missions. Without a data protocol, a cap is an uninsurable promise; with one, it becomes a priced risk. "
        "The shield should be time-limited and reviewable, and should not shield gross negligence or wilful "
        "misconduct.", "body"))
    f.append(P(
        "<b>(e) Disposal warranty / insurance backstop.</b> An insurer or public backstop could cover the cost of "
        "remediating a mission that fails to achieve disposal, or the cost of removing debris created by the "
        "mission, subject to a deductible and exclusions. The product would be parametric: payment triggered by "
        "an independent verification that the target was not disposed of within a defined period, or by a certified "
        "fragmentation event attributable to the mission. This transfers the residual tail from the operator and "
        "from the public to a market that can price it, and it gives the operator a reason to invest in mission "
        "assurance beyond the minimum.", "body"))
    f.append(P(
        "<b>(f) Information and verification infrastructure.</b> A common data standard for target identification, "
        "conjunction assessment, manoeuvre logs and post-mission disposal evidence would reduce underwriting and "
        "enforcement costs. It could be developed by a standards body with government buy-in, and it should be "
        "mandatory for missions seeking the liability shield or the bond. Without it, every mission would require "
        " bespoke legal and insurance work, which is a fixed cost that small providers cannot bear.",
        "body"))
    f.append(table_caption("Table 5. Design parameters for the proposed incentive package"))
    f.append(data_table(
        ["Instrument", "Mechanism", "Payer / beneficiary", "Legal or institutional change needed", "Success metric"],
        [
            ["Disposal bond", "Refundable deposit scaled to mission value; forfeiture to remediation fund on failure",
             "Operator posts; fund and future beneficiaries benefit",
             "Licensing condition; approval regime for guarantees; ring-fencing rules",
             "Percentage of licensed LEO missions with a bond; verified disposal rate"],
            ["Advance market commitment", "Multi-year purchase obligation at a disclosed per-kg price, milestone payments",
             "Public buyer; servicer receives revenue",
             "Procurement authority, audit, contract law, dispute resolution",
             "Remove per year; average cost per kg; number of providers"],
            ["Framework agreements by shell", "Stand-off contracts with task orders for inspection, capture and removal",
             "Public buyer; multiple providers compete",
             "Standard contract and liability terms; technical standards",
             "Task orders per shell; share of missions using standard terms"],
            ["Conditional liability shield", "Capped or reallocated liability for documented ADR, with data and safety conditions",
             "Servicer and target owner benefit; society bears residual",
             "National licensing or statutory provision; international coordination; insurance wording",
             "Number of shielded missions; claims frequency and severity; data compliance"],
            ["Disposal warranty", "Parametric insurance or public backstop for failure to dispose or for mission-created debris",
             "Operator pays premium; fund/public recovers residual",
             "Insurer product; verification agent; reinsurance or state backstop",
             "Cover available at acceptable price; claims rate; cost of backstop"],
            ["Data and verification standard", "Common protocols for identification, conjunction, manoeuvre and disposal evidence",
             "All operators; regulators; insurers",
             "Standards-body process; procurement conditions; data-sharing rules",
             "Adoption rate; reduction in bespoke legal/insurance cost"],
        ],
        widths=[1.05, 1.55, 1.2, 1.65, 1.35],
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>5.5 Illustrative economics.</b> The following arithmetic is an estimate with explicit assumptions, not a "
        "measured benefit-cost result. Assume a servicer and mission cost of USD 10 million, a removal that reduces "
        "collision risk in a shell by a small but non-trivial amount, and an avoided loss of a 1,000 kg satellite "
        "valued at USD 30 million. If the probability of that collision would otherwise have been, say, 2 per cent "
        "over a decade, the expected avoided loss is about USD 600,000, which does not cover a USD 10 million "
        "mission. If the probability is 20 per cent, the expected avoided loss is about USD 6 million, still short. "
        "If the mission also prevents a cascade or preserves a constellation worth much more, the case strengthens. "
        "The point is that the benefit depends on a risk reduction that is not directly observable, and a single "
        "removal is unlikely to pay for itself by preventing one satellite loss. The case for public funding rests "
        "on portfolio risk reduction, market creation and the public-good character of a usable orbital environment, "
        "not on a simple per-mission payback.", "body"))
    f.append(P(
        "<b>5.6 Risks of the proposal.</b> A bond may be unaffordable for small operators and may favour large, "
        "well-capitalised players. An advance market commitment may overpay if costs fall faster than expected, or "
        "underpay if they do not. A liability shield may create moral hazard if the safety conditions are weakly "
        "enforced. A framework agreement may lock in an architecture and slow innovation. These risks argue for "
        "pilot-scale procurement, sunset clauses, competitive reallocation and independent verification, not for "
        "inaction.", "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 6
    f += story_header(
        "6. Market structure, technology and remaining gaps",
        "Who could deliver removal, how approaches differ, and what the market does not price.",
    )
    f.append(P(
        "<b>6.1 Market structure.</b> The ADR supply side is small and dominated by a few companies with either "
        "government contracts or a strong servicing heritage. Entry requires a spacecraft capable of rendezvous and "
        "proximity operations, a capture mechanism, propulsion, mission assurance, ground segment, and the "
        "regulatory approvals to operate near another object. Fixed costs are high, repeat demand is uncertain, and "
        "targets are heterogeneous, so economies of scale are unclear. A servicer that can remove one object may not "
        "be able to remove another without redesign. The result is a market with public anchor customers, a small "
        "number of qualified providers, and limited price competition. That is normal for a pre-market industry, "
        "but it means public procurement has disproportionate influence over which architectures survive.", "body"))
    f.append(P(
        "<b>6.2 A neutral comparison of approaches.</b> The table describes the main families of approach. It does "
        "not rank them. Suitability depends on the target's mass, area, rotation, attitude, attitude history, "
        "structural fragility and the orbital environment, as well as on the mission's cost and schedule objectives. "
        "Most near-term work is concentrated on inspection and close-proximity demonstration; full removal of large, "
        "non-cooperative objects remains at the demonstration or early development stage.", "body"))
    f.append(table_caption("Table 6. Technical approaches: characteristics, not a ranking"))
    f.append(data_table(
        ["Approach", "How it works", "Generally suited to", "Advantages", "Limits and open questions"],
        [
            ["Robotic arm capture", "Servicer docks with or grasps a structural interface or fixture",
             "Prepared or partially prepared objects; objects with a suitable hard point",
             "Precise control; well-developed manipulator heritage; allows controlled separation",
             "Requires a grasp point or suitable geometry; large or tumbling objects may lack one; contact risk"],
            ["Net capture", "Deploy a net around the target and retrieve it",
             "Large, uncooperative objects without a grasp point",
             "Can envelop a range of geometries; no single contact point required",
             "Deployment and containment near a tumbling target; net may damage fragile structure; requires high positioning accuracy"],
            ["Mechanically engaged capture (hook, harpoon, clamp)", "Engage a specific structure or penetration point",
             "Objects with accessible structures; some rocket bodies",
             "Can be compact; direct engagement",
             "Target geometry dependent; risk of puncturing or fragmenting; difficult on irregular or broken objects"],
            ["Tow and controlled de-orbit", "Capture and then move the target to a lower orbit or a disposal orbit",
             "Objects where a controlled de-orbit is feasible and the servicer has sufficient delta-v",
             "Combines removal with disposal; can be used for multiple targets with a reusable servicer",
             "Requires propulsion and time; large targets need substantial delta-v; tow dynamics are complex"],
            ["Drag augmentation / sail or balloon", "Increase drag to lower the orbit naturally",
             "Low-altitude objects (roughly below 600-700 km, depending on area and mass)",
             "Low propulsion cost; passive after deployment",
             "Slow; depends on solar activity and altitude; limited at higher altitudes; deployable hardware adds risk"],
            ["Electrodynamic or ion-beam towing", "Use electrodynamic tethers or a beam of charged particles to transfer momentum",
             "Specific orbital environments and target geometries under study",
             "Potentially high propellant efficiency; no physical contact in the ion-beam case",
             "Technology readiness is low; tether and beam interactions are not yet operationally demonstrated at scale; regulatory treatment of beams is unclear"],
            ["Ground-based or space-based laser disruption", "Use light pressure or ablation to alter orbit or break up material",
             "Research and defense-adjacent applications; not a near-term removal service",
             "No physical rendezvous; potentially scalable",
             "Fragmentation may create more debris; international law and safety concerns; low energy transfer per pass; not a solution for large objects"],
        ],
        widths=[1.15, 1.45, 1.35, 1.5, 1.7],
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>6.3 Remaining market gaps.</b> Seven gaps recur. <b>Demand:</b> no long-term offtake beyond a few "
        "government missions. <b>Finance:</b> removal is a multi-year, capital-intensive project with collateral "
        "targets and uncertain revenue; project finance requires a contracted cash flow. <b>Data:</b> target "
        "identification, attitude, mass and structural models are often poor, and SSA data are concentrated. "
        "<b>Standards:</b> no universal capture interface or clearance protocol; ESA's CAT demonstration is aimed "
        "at standardising a payload bay interface, but it is not yet a deployed standard. <b>Liability and "
        "insurance:</b> the gaps in section 3 and section 4. <b>Operations:</b> proximity operations near an "
        "uncooperative object require autonomy, fault detection and collision-avoidance capability that are still "
        "being demonstrated. <b>Workforce and supply chain:</b> qualified personnel and specialised components "
        "are limited. These gaps reinforce each other: without data and standards, insurance is expensive; without "
        "insurance, finance is harder; without finance, no repeat customer emerges.", "body"))
    f.append(P(
        "<b>6.4 Who bears the costs and benefits.</b> Constellation operators face the highest operational risk and "
        "may benefit most from a cleaner environment, but they also create much of the debris and may resist "
        "levies. Launchers and manufacturers bear development and mission risk. Insurers bear the tail and have an "
        "interest in data and standard terms. Governments bear public risk and the political cost of funding "
        "cleanup. Target owners, if they exist, may receive compensation or face liability depending on the regime; "
        "defunct owners may have no one to pay. The distributional question is therefore not only whether removal "
        "is efficient, but who is asked to pay. A levy on launch or on satellite operators, a bond at licensing, "
        "and public procurement are three different answers with different incidence.", "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 7
    f += story_header(
        "7. Recommendations and implementation",
        "Eight recommendations, a phased roadmap, and the metrics that would show whether the package works.",
    )
    f.append(P(
        "<b>7.1 Recommendations.</b>", "h2"))
    f += B([
        "<b>Make disposal a licensing condition with collateral.</b> Require a refundable disposal-performance bond or "
        "approved guarantee for all LEO missions, scaled to mission value and orbit risk, with verified disposal as "
        "the condition for release. This is the highest-leverage change because it uses existing licensing authority "
        "and creates a funded remediation pool.",
        "<b>Create anchor demand through an advance market commitment.</b> Publish a per-kilogram price and a multi-year "
        "volume commitment, exercised through competitive framework agreements. Start with one orbital shell and a "
        "small number of targets, with inspection and verification payments separable from removal payments.",
        "<b>Adopt a conditional liability shield for documented ADR.</b> Limit or reallocate liability for well-documented "
        "close-proximity missions, subject to pre-mission attribution plans, real-time data sharing, collision-avoidance "
        "duties and insurance. Make the shield time-limited and exclude gross negligence and wilful misconduct.",
        "<b>Build a disposal warranty or public backstop.</b> Insure the failure tail: payment triggered by independent "
        "verification that disposal was not achieved, or by a certified mission-attributable fragmentation event. Use "
        "a deductible and exclusions to preserve operator incentives.",
        "<b>Fund data, standards and verification.</b> Require a common data protocol for target identification, conjunction "
        "assessment, manoeuvre logs and disposal evidence. Fund an independent verification agent and publish results.",
        "<b>Organise procurement by altitude shell and target type.</b> Match architecture to environment; allow "
        "inspection-only and capture-only task orders; do not assume a single servicer or capture method.",
        "<b>Coordinate liability and insurance internationally.</b> Work through COPUOS and national regulators on a "
        "common attribution protocol and model contract terms, so that a mission is not repriced differently in every "
        "jurisdiction. Use the UK's time-limited RPO framework as a reference, not as a template for all cases.",
        "<b>Publish a public scorecard.</b> Track missions attempted, targets removed, cost per verified kilogram, "
        "disposal rate, insurance availability and claims. Transparency is a market-building tool: it reduces "
        "uncertainty for insurers and investors.",
    ], "bullet")
    f.append(P(
        "<b>7.2 Indicative roadmap.</b> The timeline is illustrative and assumes political commitment; it is not a "
        "forecast of procurement decisions.", "body"))
    f.append(table_caption("Table 7. Phased implementation"))
    f.append(data_table(
        ["Phase", "Actions", "Deliverables", "Decision point"],
        [
            ["0-12 months",
             "Define mission classes and data standard; issue bond and guarantee guidance; commission a pilot framework agreement; publish price methodology",
             "Licensing guidance; data specification; pilot contract; independent verification plan",
             "Whether the pilot has at least two qualified providers and an insurable risk profile"],
            ["12-36 months",
             "Execute a multi-mission pilot in one altitude shell; test conditional liability terms; introduce disposal warranty with a deductible; report claims and cost data",
             "Verified removals or inspection data; insurance quotations; claims experience; cost-per-kg distribution",
             "Whether costs fall and risk is insurable at a viable premium; whether to scale the commitment"],
            ["36-60 months",
             "Expand to additional shells and targets; formalise international model terms; consider a levy or bond revenue for remediation; integrate with space-traffic coordination",
             "Portfolio of service contracts; published cost and risk statistics; international coordination record",
             "Whether the market can sustain itself with limited public support; whether to extend the liability shield"],
        ],
        widths=[0.95, 2.35, 1.75, 1.9],
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>7.3 Metrics.</b> A useful scorecard would track: number of licensed LEO missions with a bond or guarantee; "
        "verified disposal rate within the contractual period; median and interquartile cost per verified kilogram "
        "by target class; number of providers and task orders; insurance premium and capacity available for ADR; "
        "claims frequency and severity; number of conjunction-avoidance manoeuvres per mission; and time from "
        "target identification to disposal. These metrics are deliberately operational: they test whether the "
        "incentive package changes behaviour, not whether a report was written.", "body"))
    f.append(P(
        "<b>7.4 What would falsify the approach.</b> The case weakens if removal costs do not decline with volume, "
        "if insurers continue to refuse cover even with a liability shield and data, if anchor customers do not "
        "exercise commitments, or if a small number of providers capture the contracts without reducing prices. "
        "Those are testable outcomes. They should be monitored and the package adjusted rather than defended.",
        "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 8
    f += story_header("8. Conclusion", None)
    f.append(P(
        "Private-sector debris removal has passed the demonstration stage for inspection and close-proximity "
        "operations and is entering early, publicly funded removal. The physical need is clear and growing: the "
        "catalogued and modelled population continues to rise, fragmentation adds objects faster than re-entry "
        "removes them, and the risk is concentrated in a few heavily used altitude bands. The commercial constraint "
        "is not primarily a lack of engineering ideas. It is the combination of a liability regime that treats the "
        "launching State, not the operator, as the unit of responsibility; an insurance market that writes asset "
        "risk but not interaction or cleanup risk; and a demand structure in which the only reliable buyer is a "
        "government or a public programme.", "body"))
    f.append(P(
        "The policy opportunity is to use the public sector's unique position as buyer, regulator and risk-bearer to "
        "reduce those frictions without subsidising every mission. A disposal bond makes end-of-life responsibility "
        "collateralised. An advance market commitment converts a demonstration contract into a revenue forecast. "
        "A conditional liability shield, backed by data and safety conditions, makes close-proximity work insurable. "
        "A disposal warranty addresses the residual tail. Together they would create a market in which private "
        "capital can price a defined service, and in which the externalities of the debris population are at least "
        "partially internalised.", "body"))
    f.append(P(
        "The claims in this report are deliberately bounded. The legal position is a summary of published texts and "
        "guidance, not a prediction of how a court or regulator would resolve a novel dispute. The cost figures are "
        "project estimates from different years and architectures. The incentive design is a proposal with identified "
        "risks. The strongest defensible conclusion is narrow: the technical capability is advancing, the legal and "
        "insurance frictions are identifiable and partly addressable, and the absence of anchor demand is the "
        "binding constraint on a private market. Addressing that constraint through credible, verifiable procurement "
        "is the most direct route to a private-sector debris-removal industry.", "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ Annex A
    f += story_header("Annex A. Source register", "Every figure in this report is traceable to one of the sources below.")
    f.append(table_caption("Table A1. Sources, years and use"))
    f.append(data_table(
        ["ID", "Source", "Year", "Use in this report", "URL"],
        [
            ["S1", "ESA, ESA Space Environment Report 2026", "2026", "Launch and payload activity; debris trends; Kessler syndrome statement; ClearSpace-1 reference",
             "https://www.esa.int/articles/esa-space-environment-report-2026"],
            ["S2", "ESA Space Debris Office, ESA's Annual Space Environment Report (reference epoch 1 February 2026)", "2026",
             "Size distribution: 68,450 objects >10 cm; 1.5 million 1-10 cm; 230 million 1 mm-1 cm; about 10.5 fragmentations per year; 2024 fragmentation increase",
             "https://www.sdo.esoc.esa.int/environment_report/Space_Environment_Report_latest.pdf"],
            ["S3", "UNOOSA, The Outer Space Treaty (1967), Arts. VI-IX", "1967",
             "State responsibility, authorisation and supervision, launching-State liability, registry jurisdiction, due regard and consultation",
             "https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/outerspacetreaty.html"],
            ["S4", "UNOOSA, Convention on International Liability for Damage Caused by Space Objects (1972), Arts. II-VIII",
             "1972", "Absolute and fault-based liability, joint and several liability, exoneration, exclusions, claims procedures",
             "https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/liability-convention.html"],
            ["S5", "NASA, NASA and US Government Orbital Debris Mitigation Policies (NTRS)", "2020",
             "IADC 2019 guidelines; 25-year rule and its role as a benchmark; national policy context",
             "https://ntrs.nasa.gov/api/citations/20200002258/downloads/20200002258.pdf"],
            ["S6", "FCC, Second Report and Order FCC 22-74, IB Dockets 22-271 and 18-313", "2022",
             "Five-year post-mission disposal rule for LEO space stations below 2,000 km; grandfathering",
             "https://docs.fcc.gov/public/attachments/FCC-22-74A1.pdf"],
            ["S7", "FCC, In re DISH Operating LLC, DA 23-888 (consent decree)", "2023",
             "First space debris enforcement action: USD 150,000 penalty and admission of liability for EchoStar-7 disposal at 122 km instead of 300 km",
             "https://docs.fcc.gov/public/attachments/DA-23-888A1.pdf"],
            ["S8", "51 U.S.C. 50911 (2024 edition), GovInfo", "2024",
             "US launch insurance and financial responsibility: USD 500 million and USD 100 million caps; waiver up to USD 1.5 billion; reciprocal waiver",
             "https://www.govinfo.gov/content/pkg/USCODE-2024-title51/html/USCODE-2024-title51-subtitleV.htm"],
            ["S9", "Space Industry Act 2018, ss. 34, 36 and 38 (as described in CAA and GOV.UK guidance)", "2018",
             "Strict liability, operator indemnity to the Government, insurance provision and licence liability limit",
             "https://www.gov.uk/government/publications/outer-space-act-1986-and-space-industry-act-2018-third-party-liabilities-and-insurance"],
            ["S10", "Civil Aviation Authority, CAP 2218: Guidance on insurance requirements and liabilities under the Space Industry Act 2018",
             "2025", "Modelled insurance requirement of about EUR 60 million for a standard mission; strict liability; indemnity and limits",
             "https://www.caa.co.uk/publication/download/18929"],
            ["S11", "UK Government, Third-party liability insurance requirements and limits of operator liability for activities licensed under the Outer Space Act 1986 and the Space Industry Act 2018",
             "2025", "EUR 60 million standard-mission requirement; low-risk waiver; public indemnity above the limit",
             "https://www.gov.uk/government/publications/outer-space-act-1986-and-space-industry-act-2018-third-party-liabilities-and-insurance"],
            ["S12", "UK Government, Technical framework on further detail on liability and insurance considerations for rendezvous and proximity operations missions",
             "2025", "Zero operator liability limit for RPO/ADR missions launched before end-2030; waivers during transfer, ADR and de-orbit; client-object limits",
             "https://www.gov.uk/government/publications/technical-framework-on-further-detail-on-liability-and-insurance-considerations-for-rendezvous-and-proximity-operations-missions/technical-framework-on-further-detail-on-liability-and-insurance-considerations-for-rendezvous-and-proximity-operations-missions"],
            ["S13", "Loi n° 2008-518 du 3 juin 2008 relative aux opérations spatiales, arts. 6, 13 and 16-17 (Legifrance)",
             "2008", "French operator liability: absolute on ground and in air, fault elsewhere; EUR 60 million limit; State substitution; insurance requirement",
             "https://www.legifrance.gouv.fr/loda/id/LEGISCTA000018939307"],
            ["S14", "NASA Office of Technology, Policy and Strategy, Cost and Benefit Analysis of Orbital Debris Remediation",
             "2023", "ClearSpace-1 about EUR 100 million and about USD 1 million/kg; five-year programme about USD 540 million per removal; ELSA-m-type about USD 60 million and about USD 40,000/kg; 9,000 kg stage estimates",
             "https://ntrs.nasa.gov/api/citations/20230002817/downloads/2023%20-%20OTPS%20-%20Cost%20and%20Benefit%20Analysis%20of%20Orbital%20Debris%20Remediation%20-%2020230308v2.pdf"],
            ["S15", "ESA, ESA purchases world-first debris removal mission from start-up", "2020",
             "EUR 86 million ClearSpace-1 contract; VESPA target; rendezvous, capture and re-entry",
             "https://www.esa.int/articles/esa-purchases-world-first-debris-removal-mission-from-start-up"],
            ["S16", "Via Satellite, ESA, OHB and ClearSpace move forward on active debris removal mission", "2026",
             "OHB prime contract worth more than EUR 102 million; ClearSpace navigation and capture role",
             "https://www.satellitetoday.com/technology/2026/11/18/esa-ohb-and-clearspace-move-forward-on-active-debris-removal-mission/"],
            ["S17", "ESA, Boost in funding expands Space Safety programme", "2025",
             "EUR 955 million for 2025-2028, a 30 per cent increase; ADRIOS cornerstone; RISE and CAT",
             "https://www.esa.int/articles/boost-in-funding-expands-space-safety-programme"],
            ["S18", "Astroscale, ADRAS-J Mission page (accessed December 2026)", "2026",
             "CRD2 Phase I; non-cooperative target; proximity operations; ADRAS-J2 follow-on",
             "https://www.astroscale.com/en/missions/adras-j"],
            ["S19", "Aon, Space Insurance Market Report, Q1 2026", "2026",
             "More than USD 650 million of 2025 premium; elevated rates after 2023 losses; normalised rate bands; new-technology caution",
             "https://assets.aon.com/-/media/files/aon/capabilities/risk-transfer/space-insurance-market-report---q1-2026.pdf"],
            ["S20", "OECD, Economic theory applied to space debris scenarios", "2022",
             "Direct versus external cost discussion; unresolved ADR ownership and liability questions; insurance product structure",
             "https://www.oecd-ilibrary.org/docserver/5570e155-en.pdf"],
            ["S21", "European Security Perspectives and Insights (ESPI), Insights Issue 75, October 2026",
             "2026", "UK GBP 60 million UK ADR commitment; two satellites by 2032; 2029 SaxaVord launch; Astroscale UK LEDA contract",
             "https://www.espi.eu/wp-content/uploads/2026/11/ESPI-Insights-Issue-October-2026.pdf"],
            ["S22", "ESA Space Debris Conference, paper on the Commercial Removal of Debris Demonstration (CRD2)", "2024",
             "ADRAS-J 15 m approach; autonomous abort before capture; Phase II capture point; cost-feasibility framing",
             "https://conference.sdo.esoc.esa.int/proceedings/sdc9/paper/121/SDC9-paper121.pdf"],
            ["S23", "ESA, ESA Space Environment Report 2025", "2025",
             "About 54,000 objects >10 cm and about 9,300 active payloads at the 2024 epoch; ESA's 2023 five-year standard for its own activities; 25-year comparison",
             "https://www.esa.int/articles/esa-space-environment-report-2025"],
        ],
        widths=[0.35, 1.75, 0.45, 2.35, 1.95],
    ))
    f.append(Spacer(1, 6))
    f.append(P(
        "<b>Note on sources.</b> Treaty and statutory texts are cited to the official instrument. Regulator guidance "
        "describes policy as published and may change; the UK RPO framework is expressly time-limited. Market data "
        "are broker and underwriter estimates and are not audited statistics. Cost studies are project-level and "
        "not directly comparable. Where this report uses a figure from a trade or policy-analysis source rather than "
        "a primary instrument, the source is named in the table and the figure is presented as reported.",
        "body"))
    return f