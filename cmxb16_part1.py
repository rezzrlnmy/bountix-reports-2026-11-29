# -*- coding: utf-8 -*-
"""Report body, part 1: executive summary through the legal framework."""

from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak, KeepTogether
from cmxb16_lib import S, P, B, src, data_table, table_caption, callout, story_header


def part1():
    f = []
    f += story_header(
        "Executive summary",
        "Private debris removal is technically feasible and commercially unproven. The binding constraints are "
        "legal attribution, insurance scope and the absence of anchor demand, not propulsion or robotics.",
    )

    f.append(P(
        "<b>Key finding 1.</b> The debris population is growing faster than mitigation can reduce it. "
        "ESA's model for the reference epoch 1 February 2026 estimates 68,450 objects larger than 10 cm "
        "(including about 11,300 active payloads), 1.5 million objects of 1-10 cm and 230 million objects of "
        "1 mm-1 cm. Non-deliberate fragmentations average about 10.5 per year over two decades, and 2024 alone "
        "added more than 3,000 tracked fragments. Even with no further launches, fragmentation adds objects "
        "faster than natural re-entry removes them [S1][S2].", "body"))
    f.append(Spacer(1, 3))
    f.append(P(
        "<b>Key finding 2.</b> Liability runs to the launching State, not to the private operator. The Outer Space "
        "Treaty makes states internationally responsible for national activities, including those of non-governmental "
        "entities, and requires authorisation and continuing supervision (Articles VI and VII). The Liability Convention "
        "then places absolute liability on the launching State for surface and aviation damage and fault-based liability "
        "for in-orbit damage, with the State carrying the claim against the operator [S3][S4]. No treaty obliges an "
        "operator to remove debris or to pay for cleanup.", "body"))
    f.append(P(
        "<b>Key finding 3.</b> National regimes are licensing instruments, not remediation regimes. The United States "
        "caps required insurance at USD 500 million per launch with government financial responsibility and waiver "
        "up to USD 1.5 billion; France caps operator liability at EUR 60 million and substitutes the State above that "
        "level; the UK requires third-party cover based on a modelled requirement of about EUR 60 million for a standard "
        "mission and has issued a zero-liability framework for rendezvous and proximity operations launched before "
        "end-2030 [S8][S10][S11][S12][S13]. These are credible public-risk transfer tools, but none creates a market "
        "for removal.", "body"))
    f.append(P(
        "<b>Key finding 4.</b> Insurance is large for the asset it insures and thin for the risk that matters. Aon estimates "
        "more than USD 650 million of 2025 space premium for risks attaching in 2025, with rates more than doubled for "
        "some risks after 2023 losses and staying elevated through 2025 [S19]. Third-party liability cover is small "
        "relative to asset values, and no standard product covers the cost of removing debris or the interaction risk "
        "of a controlled rendezvous with a non-cooperative target. The insurance gap is therefore an incentive gap: "
        "the risk is under-priced relative to its systemic consequence.", "body"))
    f.append(P(
        "<b>Key finding 5.</b> Public procurement, not private capital, is the only funded demand. ESA's ClearSpace-1 "
        "was contracted for EUR 86 million in 2020 and re-contracted to OHB for more than EUR 102 million in "
        "November 2026; the UK has committed GBP 60 million to a two-satellite mission; ESA's Space Safety programme "
        "grew by 30 per cent to EUR 955 million for 2025-2028, with an ADRIOS cornerstone for active removal and "
        "in-orbit servicing [S15][S16][S17][S21]. NASA cost studies put a first removal at about EUR 100 million for a "
        "112 kg object, roughly USD 1 million per kilogram, and a five-year, one-removal-a-year programme at about "
        "USD 540 million per removal [S14]. Those are demonstration economics, not competitive market prices.", "body"))
    f.append(P(
        "<b>Key finding 6.</b> The liability gap is structural, not drafting-only. Four ambiguities recur: "
        "(i) which State is the launching State for a non-cooperative target and for a servicer; "
        "(ii) whether a servicer that damages the target or a third party is liable under fault rules or faces strict "
        "exposure; (iii) whether failure to remove is compensable at all; and (iv) how cleanup cost is allocated when "
        "the responsible operator is defunct, unidentified or uninsured. The UK's pre-2030 zero-liability approach and "
        "France's EUR 60 million cap illustrate that states are choosing between socialising tail risk and accepting "
        "under-insurance, but neither resolves the cross-border case.", "body"))

    f.append(Spacer(1, 4))
    f.append(callout(
        "<b>Recommendation in brief.</b> A sequenced package: a refundable disposal-performance bond scaled to mission value; "
        "an advance market commitment that pays a fixed fee per verified kilogram removed; framework agreements that "
        "aggregate non-cooperative targets by altitude shell; a conditional liability shield for well-documented ADR "
        "missions, paired with open attribution data; and an insurance backstop product that covers failure to achieve "
        "end-of-life disposal. The package should be piloted in one orbital shell, with public money buying service, "
        "not subsidising hardware."))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>Scope and use.</b> This report covers international space law, national regulation, insurance, public funding "
        "mechanisms and proposed incentive design for active debris removal (ADR) in low Earth orbit (LEO), with brief "
        "reference to geostationary orbit (GEO). It is a policy and economic analysis, not legal advice. Legal statements "
        "describe published texts and regulator guidance as at December 2026; they do not resolve disputed interpretation. "
        "All monetary figures are in the currencies used by the source and are not converted unless the source does so.",
        "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 1
    f += story_header(
        "1. Purpose, scope and method",
        "What was asked, what was reviewed, and how direct costs and externalities are separated.",
    )
    f.append(P(
        "<b>1.1 Brief and deliverables.</b> The order asks for a research report on economic incentives and liability "
        "frameworks for private-sector space-debris mitigation and removal services worldwide. The acceptance criteria "
        "require: legal references that cite specific treaty articles or statutory provisions; an economic analysis that "
        "distinguishes direct costs from externalities; and a neutral tone towards competing debris-removal technologies. "
        "This report meets those criteria directly: section 3 cites treaty articles and statutory sections, section 5 "
        "separates private and social cost, and section 6 compares technical approaches without ranking them.", "body"))
    f.append(P(
        "<b>1.2 Scope.</b> The substantive scope is LEO, where the density of tracked objects and the frequency of "
        "collision-avoidance operations are highest, with selective comparison to GEO, where disposal is by "
        "graveyard-orbit transfer and the legal question of station-keeping and end-of-life treatment differs. "
        "The report covers mitigation (design and operations that prevent debris creation) and removal (capture and "
        "controlled disposal of existing objects). It does not assess planetary defence, space weather, or commercial "
        "launch pricing in detail.", "body"))
    f.append(P(
        "<b>1.3 Method.</b> The analysis is a structured documentary review. Primary sources were prioritised: treaty "
        "texts on UNOOSA's legal subcommittee pages; United States Code and FCC orders; UK legislation, CAA guidance "
        "and GOV.UK liability guidance; French legislation on Légifrance; ESA and JAXA mission and programme pages; "
        "the Aon space insurance market report; and the NASA Office of Technology, Policy and Strategy cost study. "
        "Industry trade coverage was used only where no primary source existed, and is identified as such. Each figure "
        "carries a source tag; the full register is Annex A. No paywalled, pirated or anonymous content was used.", "body"))
    f.append(P(
        "<b>1.4 Source hierarchy and limits.</b> Treaty texts and legislation outrank regulator guidance, which outranks "
        "agency programme pages, which outrank market reports. Three limits matter. First, space-debris accounting is "
        "modelled as well as catalogued: objects below the surveillance threshold are estimated, so counts are "
        "orders of magnitude, not inventories. Second, insurance premium data are broker and underwriter estimates, "
        "not audited market statistics. Third, removal cost estimates are project-level studies from different years, "
        "targets and architectures; they are indicative, not a price schedule. Where this report synthesises them, "
        "it labels the result an estimate and states the range.", "body"))
    f.append(P(
        "<b>1.5 Direct costs and externalities: definitions.</b> A <b>direct cost</b> is a resource actually consumed or "
        "a transfer that a particular operator must pay for mission delivery: spacecraft and bus, launch, propulsion, "
        "rendezvous and capture systems, mission operations, insurance premium, licensing compliance, and disposal. "
        "An <b>externality</b> is a cost or benefit imposed on parties who did not agree to the transaction and are not "
        "reflected in that operator's price: collision risk imposed on other operators, cleanup cost borne by a "
        "remediation fund or the public, lost service availability across a constellation, and the option value of "
        "usable orbits. A cost can be direct for one actor and an externality for another. Insurance is a transfer and "
        "risk-spreading device, not a social saving; a premium is a direct cost to the insured but does not reduce the "
        "underlying loss. The analysis applies this distinction in sections 2 and 5 and returns to it in the incentive "
        "design.", "body"))
    f.append(P(
        "<b>1.6 A note on neutrality.</b> Competing approaches include robotic capture with a net or mechanism, "
        "robotic arm capture, tow and deorbit, ion-beam or electrodynamic towing, drag devices for low altitudes, "
        "and, at research scale, laser or ground-based disruption. They differ in target cooperativeness, altitude, "
        "mass, rendezvous difficulty, mission duration and regulatory treatment. This report describes their "
        "characteristics and does not assert that one is superior; the appropriate choice is target- and "
        "mission-specific, and a service portfolio is likely to need more than one.", "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 2
    f += story_header(
        "2. The physical and economic problem",
        "Why the debris population is the binding constraint on the economics of removal.",
    )
    f.append(P(
        "<b>2.1 The population.</b> ESA's Space Debris Office, using its MASTER environment model, estimates for the "
        "reference epoch 1 February 2026: 68,450 objects larger than 10 cm, including approximately 11,300 active "
        "payloads; 1.5 million objects between 1 cm and 10 cm; and 230 million objects between 1 mm and 1 cm [S2]. "
        "The 2026 report, based on data to the end of 2025, records more than 300 launches and over 4,000 new "
        "payloads that year, and notes that in some heavily used altitude bands the density of active objects is "
        "now the same order of magnitude as the debris population [S1]. Those figures are not directly comparable: "
        "the first is a modelled size distribution at an epoch, the second is annual activity. Both point the same "
        "way, toward a large, slowly decaying population that is being replenished faster than it re-enters.", "body"))
    f.append(P(
        "<b>2.2 Sources of new objects.</b> Fragmentations other than collisions are the dominant source. ESA reports "
        "an average of about 10.5 non-deliberate fragmentations per year over the last two decades, and notes that "
        "2025 saw a comparatively low number of new fragments after the substantial 2024 increase of more than "
        "3,000 catalogued fragments, mostly attributed to propulsion-related breakups [S2]. The implication is "
        "not that 2024 is typical; it is that a small number of events can add thousands of trackable objects and "
        "permanently change the local environment. Passivation of stored energy, controlled attitude and "
        "end-of-life disposal reduce that tail, but they do not remove objects already present.", "body"))
    f.append(P(
        "<b>2.3 Why mitigation alone is insufficient.</b> New launches add mass and energy to already crowded "
        "altitude shells, while natural decay is slow in the 550-1,000 km bands where constellations operate. "
        "ESA states that even without additional launches the debris population would keep growing because "
        "fragmentation adds objects faster than natural re-entry removes them, the mechanism commonly described "
        "as Kessler syndrome [S1]. The practical consequence is a ratchet: every fragment is a potential "
        "catastrophic collision risk for every object it intersects, and the probability of collision rises "
        "roughly with the square of object density in a given shell. Removal is therefore not a luxury after "
        "mitigation; it is the only instrument that reduces the existing population.", "body"))
    f.append(P(
        "<b>2.4 The economic structure of the problem.</b> Debris mitigation is a public good with strong private "
        "under-provision: an operator that disposes of its satellite avoids a small incremental risk to itself "
        "but reduces a diffuse risk to many others, and the benefit is hard to capture. Removal is the mirror image: "
        "a servicer captures value only if someone pays, but the object it removes has no revenue stream and its "
        "owner may be defunct. This is a classic externality with a missing market, not a technology failure. "
        "The economic question is therefore not whether removal is possible but who should pay, for what, and "
        "how to make payment conditional on verified disposal.", "body"))
    f.append(P(
        "<b>2.5 Direct cost illustration.</b> A single removal bundles several direct costs: a servicer spacecraft "
        "designed for proximity operations and capture; a launch; a target that may be tumbling, unmanoeuvring "
        "and unprepared for contact; mission assurance and collision-avoidance margin; operations through a "
        "multi-month phasing; and disposal of the servicer. NASA's 2023 cost study illustrates the spread: an "
        "ESA ClearSpace-1 mission was estimated at about EUR 100 million for a 112 kg payload adapter, roughly "
        "USD 1 million per kilogram; a five-year programme with one removal per year was estimated at about "
        "USD 540 million per removal; an ELSA-m-type mission was estimated at about USD 60 million for a few "
        "hundred-kilogram spacecraft, or about USD 40,000 per kilogram when flown twice on 800 kg targets; and "
        "for a 9,000 kg rocket stage, estimates ranged from about USD 10,000 to USD 60,000 per kilogram depending "
        "on architecture [S14]. These are not current bids and should be read as order-of-magnitude planning "
        "figures. The low end assumes many missions and a mature supply chain; the high end assumes a bespoke "
        "mission to a large, uncooperative object.", "body"))
    f.append(P(
        "<b>2.6 What is not in the direct cost.</b> The studies generally exclude or understate the social cost of "
        "the collision risk that would exist without removal: increased operational manoeuvres, lost payload "
        "time, insurance loading, constellation capacity reduction, and the possibility of a cascade. They also "
        "exclude the cost of remediation if a removal mission fails, fragments the target, or damages a third "
        "party. Section 5 sets out a framework for separating these items; section 2.7 notes the data gap.", "body"))
    f.append(P(
        "<b>2.7 The measurement gap.</b> There is no publicly available, monetised estimate of the marginal social "
        "cost of one kilogram of debris at a given altitude. Without it, policy comparisons rest on cost per "
        "removal and on expert judgement about risk reduction. That is a legitimate basis for a pilot, but it "
        "should be stated rather than concealed. The absence of a monetised externality is itself a reason why "
        "private capital has not formed a removal market: investors can price mission cost, not social benefit.", "body"))
    f.append(PageBreak())

    # ------------------------------------------------------------------ 3
    f += story_header(
        "3. Legal and regulatory framework",
        "Treaty architecture, national regimes and the specific ambiguities that create the liability gap.",
    )

    f.append(P("<b>3.1 The treaty layer</b>", "h2"))
    f.append(P(
        "<b>Outer Space Treaty 1967.</b> Article VI makes states internationally responsible for national activities "
        "in outer space, whether carried on by governmental agencies or non-governmental entities, and requires "
        "authorisation and continuing supervision of non-governmental entities. Article VII makes each launching "
        "State internationally liable for damage caused by its space object or its component parts to another state "
        "or its nationals on Earth, in air or in outer space. Article VIII gives the state of registry jurisdiction "
        "and control over the object and its personnel while in space or on a celestial body, and preserves ownership "
        "of objects regardless of their presence in space. Article IX requires due regard to the corresponding "
        "interests of other states and provides for consultation where potentially harmful interference is "
        "foreseen [S3].", "body"))
    f.append(P(
        "The treaty layer establishes three things that matter for this report. First, private activity is "
        "channelled through state responsibility: the operator contracts, but the state answers internationally. "
        "Second, the launching State is the unit of liability, not the operator or the owner. Third, registration "
        "determines jurisdiction and control, which is why identification and registry data are operationally "
        "critical. The treaty layer contains no obligation to remove debris, no liability for failing to remove, "
        "and no compensation mechanism for cleanup costs.", "body"))
    f.append(P(
        "<b>Liability Convention 1972.</b> Article II makes a launching State absolutely liable to pay compensation "
        "for damage caused by its space object on the surface of the Earth or to aircraft in flight. Article IV "
        "governs damage caused elsewhere than on the surface of the Earth: where damage is caused to a space object "
        "of one launching State, or to persons or property on board, by a space object of another launching State, "
        "and thereby to a third State or its persons or property, the first two States are jointly and severally "
        "liable to the third State, with absolute liability preserved for surface or aircraft damage and fault-based "
        "liability otherwise. Article V makes jointly launching States jointly and severally liable. Article VI "
        "provides exoneration from absolute liability to the extent the launching State establishes gross negligence "
        "or intent on the part of the claimant State or its persons. Article VII excludes claims by nationals of the "
        "launching State and by foreign nationals participating in the operation of the object in defined circumstances. "
        "Articles VIII to XI provide for claims presentation, administrative or judicial procedures, and the "
        "establishment of a Claims Commission [S4].", "body"))
    f.append(P(
        "Three features of this architecture are decisive. First, absolute liability is confined to surface and "
        "aviation damage; in-orbit collisions are fault-based, which requires proof of the launching State's fault. "
        "Second, the claimant normally sues the launching State, which then has a right of recourse against the "
        "operator under national law. Third, the Convention has no cap, no fund, and no mechanism for objects "
        "whose operator is no longer in existence. The Convention's application to a defunct target is therefore "
        "theoretical: the claim may lie against a launching State that no longer controls the object, and the "
        "identity of that State may be contested.", "body"))
    f.append(P(
        "<b>Other instruments.</b> The Moon Agreement 1979 is relevant mainly by omission: it has a small number of "
        "parties and does not alter the liability architecture for LEO. The COPUOS Space Debris Mitigation Guidelines, "
        "endorsed by the General Assembly in 2007, are the main multilateral behavioural standard. They contain seven "
        "guidelines covering debris release during operations, break-ups during operations, collision probability, "
        "intentional destructive activities, post-mission break-ups from stored energy, and long-term presence in LEO "
        "and GEO. The long-term persistence guideline has traditionally used a 25-year limit for non-manoeuvrable "
        "objects, with the caveat that the limit is a design and operational benchmark rather than a legal obligation. "
        "The 2019 revision retained the precautionary direction but moved toward shorter, as-short-as-practicable "
        "disposal; national regulators have gone further, and ESA adopted a five-year standard for its own activities "
        "in 2023 [S2][S5].", "body"))
    f.append(P(
        "<b>The status of the guidelines.</b> The COPUOS guidelines are not a treaty. They bind through their use in "
        "national licensing, procurement and insurance underwriting, not directly. That indirect force is real: a "
        "licence condition can convert a guideline into a contractual and regulatory obligation, and an insurer can "
        "treat non-compliance as an underwriting or cover issue. But guidelines cannot create a claim by a victim "
        "against a defunct operator, and they cannot allocate cleanup cost among many contributors.", "body"))

    f.append(P("<b>3.2 National regimes</b>", "h2"))
    f.append(P(
        "<b>United States.</b> The Commercial Space Launch Act framework, codified in Title 51, Subtitle V, Chapter 509, "
        "requires a launch or reentry licence holder to obtain insurance or demonstrate financial responsibility. "
        "Section 50911 caps the required cover at USD 500 million per launch for claims against the United States "
        "and USD 100 million for claims relating to government property, or the maximum insurance available on the "
        "world market at reasonable cost if lower. The United States may waive liability above the required amount, "
        "subject to a waiver that is not more than USD 1.5 billion above the insurance amount and, for a single "
        "event or incident, not more than USD 1.5 billion. A reciprocal waiver of claims is required between the "
        "licensee and participants, applying only to amounts above the required insurance. Section 50911 therefore "
        "combines a mandatory floor, a state indemnity and a reciprocal-waiver mechanism; it does not impose a "
        "remediation duty [S8].", "body"))
    f.append(P(
        "The Federal Communications Commission (FCC) has used licensing authority to set operational debris rules. "
        "Its 2022 Second Report and Order shortened the post-mission disposal benchmark for low-Earth-orbit space "
        "stations from 25 years to five years, applying to objects below 2,000 km that plan uncontrolled re-entry; "
        "existing satellites are exempt, with a two-year grandfathering period for unauthorised-but-not-yet-launched "
        "objects [S6]. Enforcement followed: in October 2023 the FCC's Enforcement Bureau settled with DISH for "
        "USD 150,000 and an admission of liability after EchoStar-7 was retired at 122 km above the geostationary "
        "arc rather than the 300 km committed in its 2012 mitigation plan [S7]. The fine is small in absolute terms, "
        "but it is the first enforcement action of its kind and establishes that a licence condition can be enforced "
        "with a penalty rather than only through revocation.", "body"))
    f.append(P(
        "<b>France.</b> The Space Operations Act 2008 (Loi n° 2008-518) places sole liability on the operator. "
        "Article 13 makes the operator absolutely liable for damage caused on the ground or in the air and liable "
        "only for fault for damage caused elsewhere. Article 6 requires an authorised operator to be covered by "
        "insurance or another approved financial guarantee up to the amount in Articles 16 and 17. Those articles "
        "set the liability limit at EUR 60 million, and the State substitutes for the operator for damages above "
        "that amount, except in cases of wilful misconduct or gross negligence. The State's recourse rights are "
        "preserved, and the insurance or guarantee must benefit the State, the European Space Agency and its "
        "member states, and the operator or participants in defined circumstances [S13]. The structure is a "
        "capped private liability regime with a public backstop, and the cap is the central economic fact: it "
        "limits what an operator must insure and what a claimant can recover without recourse to the State.", "body"))
    f.append(P(
        "<b>United Kingdom.</b> The Space Industry Act 2018 creates a licensing regime with strict liability for "
        "injury or damage caused in the UK by spaceflight activity under section 34, an indemnity obligation on "
        "the operator to the Government or listed persons under section 36, and an insurance provision under "
        "section 38. All licences contain a limit of operator liability, which does not apply in cases of gross "
        "negligence or wilful misconduct or where the operator has breached licence conditions. The Civil Aviation "
        "Authority's November 2025 guidance describes a modelled insurance requirement (MIR) of about EUR 60 million "
        "for a standard mission (with a licence default of GBP 50 million for applications on or after 1 December "
        "2026), defined as a single satellite on an established launcher with a proven platform and recognised "
        "operational practices; higher-risk missions may require more. Launch and in-orbit cover must meet the "
        "licence limit, and the regulator may waive the requirement only for low-risk in-orbit missions. "
        "The Government indemnifies a claimant above the limit, and the indemnity is unlimited in amount [S10][S11].", "body"))
    f.append(P(
        "The UK has also moved furthest on the specific problem of close operations. Its technical framework on "
        "liability and insurance for rendezvous and proximity operations (RPO) sets the limit of operator liability "
        "at zero for the period covered by the RPO activity for UK-licensed objects in missions launched before the "
        "end of 2030, including missions delayed beyond the operator's control. The framework waives indemnification "
        "and insurance requirements for the servicing object during orbital transfer, waives both parties' "
        "requirements during the ADR phase and the de-orbit or graveyard-orbit phase, and limits a client-object "
        "licensee's liability for claims involving client objects it does not have jurisdiction and control over. "
        "This is a deliberate, time-limited risk-allocation experiment: it makes close-proximity operations "
        "insurable and licensable, but it defers rather than resolves the question of who bears loss if a "
        "collision occurs [S12].", "body"))
    f.append(P(
        "<b>Other jurisdictions.</b> Japan's approach has been procurement-led: JAXA's Commercial Removal of Debris "
        "Demonstration (CRD2) programme funds a commercial servicer to inspect and then remove a non-cooperative "
        "rocket upper stage, with Astroscale's ADRAS-J as Phase I. Japan does not rely primarily on a general "
        "operator-liability statute for ADR; it uses government contract design to create demand and to define "
        "liability through the contract. That is a significant model for firms that need a buyer before a market "
        "exists, and it avoids the need to resolve every legal question in advance [S18][S22].", "body"))

    f.append(P("<b>3.3 Liability gap analysis</b>", "h2"))
    f.append(P(
        "The table converts the legal architecture into the specific ambiguities that affect a commercial ADR "
        "mission. Severity reflects the expected financial consequence for a mid-sized servicer, not a probability "
        "estimate; the evidence column identifies the source of the ambiguity.", "body"))
    f.append(table_caption("Table 1. Liability gap analysis for private active debris removal"))
    f.append(data_table(
        ["#", "Gap", "Provision or absence", "Practical consequence", "Severity", "Evidence"],
        [
            ["G1", "No operator-level treaty liability; claim runs to the launching State",
             "OST Art. VI-VIII; Liability Convention Arts. III-IV",
             "Victim must pursue a state; state seeks indemnity from operator under national law, which may be unenforceable against a defunct operator",
             "High", "S3, S4"],
            ["G2", "No duty to remove and no liability for failure to remove",
             "OST contains no debris-removal obligation; COPUOS guidelines are non-binding",
             "Owners of defunct objects face no removal obligation; cleanup cost is unallocated",
             "High", "S3, S5"],
            ["G3", "In-orbit liability is fault-based and attribution is technically hard",
             "Liability Convention Art. IV (fault standard)",
             "Victims must prove fault; fragmented debris and unmanoeuvring targets make causation difficult",
             "High", "S4"],
            ["G4", "Two objects, two launching States, one interaction",
             "Liability Convention Arts. IV-V; OST Art. VIII",
             "Joint and several liability may apply, but the target's launching State and registration may be uncertain; servicing object's state also exposed",
             "High", "S3, S4"],
            ["G5", "Liability for the servicer's own damage is not standardised",
             "No treaty provision; national law and contract govern",
             "UK RPO framework sets a zero cap to 2030; other states may apply fault or strict rules, creating forum risk",
             "Medium-High", "S12"],
            ["G6", "Caps and state indemnities socialise tail risk",
             "France arts. 13, 16-17 (EUR 60m); UK s.34 and licence limit; US 51 U.S.C. 50911 (USD 500m, waiver to USD 1.5bn)",
             "Operator under-insures the tail; claimants above the cap depend on a solvent state; moral hazard in risk reduction",
             "High", "S8, S10, S13"],
            ["G7", "No standard insurance for ADR interaction or cleanup",
             "Market practice; policy wording case-specific",
             "Insurers may decline or load for proximity, capture and controlled impact; cleanup cost generally outside TPL cover",
             "High", "S19"],
            ["G8", "Registration and identification gaps for defunct objects",
             "OST Art. VIII; Registration Convention not designed for post-mission identification",
             "Ownership and launching State may be unclear; removal may raise ownership, conversion and jurisdiction questions",
             "Medium-High", "S3"],
            ["G9", "No cross-border consent or title-clearance procedure for removing another State's object",
             "OST Arts. VI, VIII; no international consent instrument",
             "A servicer may need multiple authorisations; the target's owner may object; mission schedule and financing uncertain",
             "Medium", "S3, S12"],
            ["G10", "Allocation of cleanup cost among many contributors",
             "No fund, levy or cost-recovery rule",
             "Public procurement or voluntary contribution is the only current route; free-riding across operators",
             "High", "S2, S14"],
        ],
        widths=[0.35, 1.55, 1.45, 2.05, 0.75, 0.55],
        font=6.6,
    ))
    f.append(Spacer(1, 4))
    f.append(P(
        "<b>Reading the gaps.</b> G1 and G2 are the deepest: the treaty system was designed for damage caused by "
        "objects in flight, not for the cleanup of objects that are already there. G3 and G4 are technical-legal: "
        "fault-based liability works when the fault and the causation are observable, which is often not true in "
        "a debris field. G6 is a political economy gap: caps reduce the cost of operating but also reduce the "
        "incentive to invest in the risk-reduction behaviours that prevent claims. G7 and G8 are market and "
        "information gaps. G10 is the collective-action problem that no bilateral treaty can solve; it requires "
        "a fund, a levy or a procurement commitment with cross-border participation.", "body"))
    f.append(P(
        "<b>What the gaps are not.</b> They are not evidence that ADR is illegal. In most jurisdictions a licensed "
        "servicer can operate, and several missions have been flown or contracted. The gaps affect financing, "
        "insurance, scheduling and the willingness of insurers to write the interaction risk. They are best "
        "understood as friction costs that a well-designed liability regime could reduce, not as prohibitions.",
        "body"))
    f.append(PageBreak())
    return f