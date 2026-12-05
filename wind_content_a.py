# -*- coding: utf-8 -*-
"""Cover, contents, executive summary, sections 1-2."""

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable

from wind_kit import (
    P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, LIGHT, INK, RULE,
    CONTENT_W, cover_title, cover_sub, kicker, cover_meta, toc, small, body, h1, h2, fig_bar,
)


def cover_story():
    s = []
    cover_band_sub = ParagraphStyle(
        "cover_band_sub", parent=cover_sub, fontSize=9.8, leading=13.5,
        textColor=colors.HexColor("#b9cfd4"),
    )
    band_inner = [
        Paragraph("BOUNTIX RESEARCH REPORT&nbsp;&nbsp;|&nbsp;&nbsp;BOUNTY cmxafqh4e00bqo30xrpfjuviy", kicker),
        Paragraph("Offshore wind leases and marine conservation zones", cover_title),
        Spacer(1, 4),
        Paragraph("Policy trade-offs and spatial planning solutions globally", cover_sub),
        Spacer(1, 6),
        Paragraph("Why siting decisions collide with biodiversity mandates, what the evidence says about "
                  "assessment and mitigation, and how exclusion-first planning can reconcile the two",
                  cover_band_sub),
    ]
    band = Table([[band_inner]], colWidths=[CONTENT_W])
    band.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 16),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
    ]))
    s.append(band)
    s.append(Spacer(1, 10))

    meta = Table(
        [[Paragraph("<b>Prepared for</b><br/>Bountix research report (bounty cmxafqh4e00bqo30xrpfjuviy)<br/>"
                   "Experience level: junior<br/>Language: English", cover_meta),
          Paragraph("<b>Evidence base</b><br/>44 public sources, 2008-2026, weighted to 2021-2026<br/>"
                   "4 case jurisdictions (Belgium, United Kingdom, United States, Germany) plus EU and global policy<br/>"
                   "Citation style: bracketed numbers matching Annex B", cover_meta),
          Paragraph("<b>Date and status</b><br/>5 December 2026<br/>Final research report<br/>"
                   "Deliverable: self-contained PDF plus the Annex A dataset", cover_meta)]],
        colWidths=[CONTENT_W / 3.0] * 3,
    )
    meta.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    s.append(meta)
    s.append(Spacer(1, 9))

    s.append(C(
        "Abstract",
        "Nations are scaling offshore wind faster than they are mapping what else the sea does. "
        "This report examines the collision between lease grants for wind energy and the designation "
        "of marine conservation zones. It does so through a mechanism-based typology of seven conflict "
        "types, a policy-gap analysis of the instruments that allocate and constrain sea space, a review "
        "of how environmental impact assessment performs on cumulative and in-combination effects, and "
        "four cases that show both what works and what does not. The central finding is that most conflicts "
        "are not failures of siting technology but of sequencing: conservation designations often arrive "
        "after lease screening, and assessments are built around single projects rather than around the "
        "sea basin those projects will occupy. The report therefore recommends exclusion-first spatial "
        "planning, acceleration rules that carry independent assessment and operating conditions, and "
        "adaptive management tied to monitoring. Shallow-water and deep-water contexts are treated "
        "separately because their impact pathways, cost curves and consenting assumptions differ.",
    ))
    s.append(Spacer(1, 6))

    s += TILES([
        ("Installed offshore wind, end-2025", "92.5 GW", "GWEC; IRENA reports 91.1 GW on its own counting"),
        ("Ocean protected and conserved", "9.6%", "2025, against a 30% target for 2030"),
        ("Share of ocean in implemented MPAs", "5.7%", "Protected Planet Report 2024; 21% of designated area not yet implemented"),
        ("EU permit target in acceleration areas", "12 months", "RED III Article 16a; from February 2026 designation deadline"),
    ])
    s.append(Spacer(1, 4))

    s.append(Paragraph("Contents", h1))
    s.append(HRFlowable(width="100%", thickness=1.2, color=TEAL, spaceBefore=1, spaceAfter=7))
    contents_left = (
        "Executive summary<br/>"
        "1. Scope, method and evidence base<br/>"
        "2. The conflict landscape<br/>"
        "3. The policy architecture<br/>"
        "4. Assessment protocols and cumulative effects<br/>"
        "5. Case studies<br/>"
        "6. Shallow water and deep water<br/>"
        "7. Planning interventions that work<br/>"
        "8. Policy gap analysis<br/>"
        "9. Recommendations<br/>"
        "10. Limitations and research agenda<br/>"
        "Annex A. Legislative instrument coverage dataset<br/>"
        "Annex B. Source list<br/>"
        "Annex C. Glossary"
    )
    contents_right = (
        "Figures and tables<br/>"
        "Table 1. Headline indicators<br/>"
        "Table 2. Definitions and the test applied<br/>"
        "Table 3. Evidence grading<br/>"
        "Table 4. Conflict typologies<br/>"
        "Table 5. Hotspot matrix<br/>"
        "Table 6. Instrument map<br/>"
        "Table 7. Assessment stage vs detection<br/>"
        "Table 8. Case-study evidence<br/>"
        "Table 9. Shallow vs deep water<br/>"
        "Table 10. Four-gate planning sequence<br/>"
        "Table 11. Intervention matrix<br/>"
        "Table 12. Policy gaps<br/>"
        "Table 13. Recommendation portfolio<br/>"
        "Annex A dataset (22 rows)<br/>"
        "Figure 1. Global capacity 2016-2025<br/>"
        "Figure 2. Protection coverage against target"
    )
    toc_table = Table(
        [[Paragraph(contents_left, toc), Paragraph(contents_right, toc)]],
        colWidths=[CONTENT_W / 2.0, CONTENT_W / 2.0],
    )
    toc_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    s.append(toc_table)
    s.append(Spacer(1, 10))

    s.append(C(
        "How to read this report, and what it does not claim",
        "Figures are attributed to a named source and accessed on 5 December 2026. Where a number is "
        "modelled or derived rather than published, the basis is stated in the sentence or table note. "
        "This is a policy and planning analysis, not legal advice and not a site-specific environmental "
        "assessment. It does not estimate project costs, generation, or the ecological effect of any named "
        "development. Country descriptions are simplifications of federal, devolved and regional systems "
        "that in practice interact; the report flags where a simplification could mislead.",
        width=CONTENT_W,
    ))
    s.append(PageBreak())
    return s


def exec_summary_story():
    s = []
    s += H1("Executive summary", "The constraint has moved from turbines to sea space")
    s.append(P(
        "Global offshore wind reached 92.5 GW at the end of 2025, with 9.3 GW added in the year, a 16% "
        "increase on 2024 and the third-highest installation year on record [3]. Capacity is still small "
        "in energy terms: 7.1% of all wind capacity and about 1.8% of renewable power capacity [3][5]. "
        "That gap is why the policy debate has shifted. The resource is abundant; the sea space, the "
        "consent process and the ecological evidence are not. A lease that looks approvable today can be "
        "frozen tomorrow by a designation, a consultation, a court ruling, or a cumulative-effects finding "
        "made years later at the next farm. The central question for planners is therefore sequencing as "
        "much as technology."
    ))
    s.append(P(
        "The evidence base is uneven. Peers-reviewed studies are strongest on physical effects and weakest "
        "on regional cumulative outcomes; policy texts are precise about procedures but thin about "
        "outcomes; industry data are good on installed capacity and weak on consent timelines. The report "
        "grades evidence accordingly and marks where a claim rests on a single source or on official "
        "assertion rather than measured outcome."
    ))

    s.append(H2("Six findings"))
    s.append(N(1, "<b>The conservation floor is far below the energy target, and the gap is spatial.</b> "
                "About 9.6% of the ocean is inside protected or conserved areas, up from 8.4% in 2024, "
                "against a 30% target for 2030 [11][12]. Meeting the target would require roughly "
                "78.3 million km2 more marine and coastal protection, an area larger than the Indian Ocean "
                "[11]. Only 5.7% of the ocean is in marine protected areas that are implemented or "
                "actively managed, and 21% of designated area is not yet implemented [11]. Less than 11% "
                "of all protected marine area lies beyond national jurisdiction, even though the high "
                "seas cover about 61% of the ocean [11]. Offshore wind is concentrated in exactly the "
                "waters where this arithmetic is tightest: the North Sea, the Irish Sea, the Taiwan Strait "
                "and the US Northeast Atlantic."))
    s.append(N(2, "<b>Most disputes are about cumulative and procedural space, not a single turbine.</b> "
                "The report separates seven mechanisms: hard exclusion, adjacency and in-combination "
                "effects, species-specific disturbance, fisheries and livelihood conflict, cumulative "
                "effects, legal and procedural conflict, and floating-specific impacts [30][31][34]. "
                "Only the first is usually a clean no. The rest are negotiable in principle and difficult "
                "in practice because they depend on data that no single project generates."))
    s.append(N(3, "<b>Policy is bifurcating: speed rules are expanding faster than assurance rules.</b> "
                "The EU's Renewable Energy Directive (III) requires member states to designate renewable "
                "acceleration areas by 21 February 2026, excludes Natura 2000 sites and major migratory "
                "routes from those areas, and sets a 12-month permit target [13][20]. But Article 16f "
                "presumes that renewable projects serve the overriding public interest until climate "
                "neutrality, and acceleration rules can exempt projects from environmental impact "
                "assessment and appropriate assessment [13][21][22]. The 2022 emergency regulation "
                "lapsed in June 2025, and Germany's proposed offshore wind amendments would remove "
                "environmental impact assessment and species-protection screening from designated areas "
                "[21][22]. The United Kingdom targets up to 50 GW by 2030, including 5 GW of floating "
                "wind, inside a regime where highly protected marine areas are treated as effectively "
                "no-development and habitat regulations require compensatory mitigation for damage to "
                "designated sites [23][24][25][26]."))
    s.append(N(4, "<b>Environmental impact assessment captures direct effects and under-delivers on "
                "cumulative ones.</b> Project assessments are good at baseline, surveying, collision risk "
                "and construction disturbance. They are weaker at sea-basin scale, at effects that emerge "
                "only when several farms, cables, shipping and fishing interact, and at operational "
                "conditions that change over a 25-30 year asset [30][31][37]. The Belgian experience "
                "inside a Natura 2000 site shows that co-location is possible with design conditions; "
                "the Berwick Bank appraisal shows how in-combination effects are handled, or not, in a "
                "designated marine protected area [27][39]. Cape Wind shows the cost of a process that "
                "ran for roughly fifteen years without a permit; Vineyard Wind shows a mitigation-led "
                "path that still consumed most of a decade [6][7][29]."))
    s.append(N(5, "<b>Depth changes the problem, not only the cost.</b> Fixed-bottom foundations dominate "
                "shallow water, typically to about 50-60 m, where installation is mature and seabed "
                "disturbance is localised. Floating foundations unlock deeper sites; the International "
                "Energy Agency has estimated that about 80% of the offshore wind resource lies in water "
                "deeper than 60 m [31]. Floating adds mooring and anchor footprint, dynamic cables, "
                "new installation and decommissioning risks, and it sits outside several mitigation "
                "regimes built around fixed-bottom projects: the US fisheries guidance explicitly does "
                "not cover floating foundations [6]."))
    s.append(N(6, "<b>The highest-leverage interventions are spatial and procedural, not compensatory.</b> "
                "Binding exclusion before screening, acceleration rules that carry independent assessment "
                "and operating conditions, basin-scale cumulative assessment, real-time monitoring with "
                "authority to change operations, and benefit-sharing that gives fishing communities a "
                "stake in the lease all reduce the probability of a late, expensive reversal. Compensation "
                "is a last resort, not a substitute for avoidance."))

    s.append(Spacer(1, 4))
    s.append(C(
        "Recommendation in one line",
        "Adopt exclusion-first planning: define and legally bind the areas that cannot host wind before any "
        "project is screened, then use acceleration only where an independent cumulative assessment and "
        "enforceable operating conditions are attached to the lease. Treat every application as the first "
        "phase of a basin-scale case, not as the whole case.",
        width=CONTENT_W,
    ))

    s.append(H2("Headline indicators"))
    s += TBL(
        "Table 1. Headline indicators used in this report. All values are published or official statistics; "
        "derived figures are marked as such.",
        ["Indicator", "Value", "Reference year", "Source"],
        [
            ["Global offshore wind capacity, grid-connected", "92.5 GW", "2025", "GWEC [3]"],
            ["Global offshore wind additions", "9.3 GW (+16% year on year)", "2025", "GWEC [3]"],
            ["Offshore wind share of total wind capacity", "7.1%", "2025", "GWEC [3]"],
            ["Offshore wind capacity (IRENA accounting)", "91,141 MW", "2025", "IRENA [4]"],
            ["Offshore wind capacity, Europe", "38,343 MW", "2025", "IRENA [4]"],
            ["Offshore wind capacity, Asia", "52,626 MW", "2025", "IRENA [4]"],
            ["Offshore wind capacity, China", "47,390 MW", "2025", "IRENA [4]"],
            ["Offshore wind capacity, European Union", "21,599 MW", "2025", "IRENA [4]"],
            ["Offshore wind capacity, United States", "171 MW", "2025", "IRENA [4]"],
            ["Ocean protected and conserved", "9.6%", "2025", "Protected Planet [12]"],
            ["Ocean protected and conserved", "8.4%", "2024", "Protected Planet Report 2024 [11]"],
            ["Ocean in implemented or actively managed MPAs", "5.7%", "2024", "Protected Planet Report 2024 [11]"],
            ["Additional marine protection needed for 30% by 2030", "78.3 million km2 (21.6%)", "2024", "Protected Planet Report 2024 [11]"],
            ["High-seas share of all protected marine area", "under 11%", "2024", "Protected Planet Report 2024 [11]"],
            ["UK offshore wind ambition, 2030", "up to 50 GW (5 GW floating)", "2022 strategy", "UK Government [26]"],
            ["UK clean power offshore wind range", "43-50 GW", "to 2030", "UK SI 2026 [25]"],
            ["EU permit target in acceleration areas", "12 months", "main rule", "RED III, Art. 16a [13]"],
            ["Renewable acceleration area mapping deadline", "21 February 2026", "transposition", "RED III [13]"],
        ],
        [58 * mm, 52 * mm, 30 * mm, 40 * mm],
        font=7.1,
    )
    s.append(P(
        "Two capacity figures appear for the same year: GWEC reports 92.5 GW and IRENA 91.1 GW. The gap "
        "is counting and revision, not error. GWEC counts grid-connected capacity in its market tracking; "
        "IRENA compiles national statistics and revises them. Both are used because they answer different "
        "questions: GWEC for market momentum, IRENA for a comparable national series [3][4].",
        small,
    ))
    s.append(PageBreak())
    return s


def section1_story():
    s = []
    s += H1("1", "Scope, method and evidence base")

    s.append(H2("1.1 Questions and scope"))
    s.append(P(
        "The brief asks for a global analysis of how offshore wind lease decisions collide with marine "
        "conservation zones, and for what that implies for policy. Four questions organise the report. "
        "First, what kinds of conflict actually occur, and which are structural rather than project-specific? "
        "Second, how do the main legal and policy instruments allocate sea space and set biodiversity "
        "thresholds, and where do they fail? Third, how effective are environmental impact assessment and "
        "related assessment protocols for direct, cumulative and in-combination effects? Fourth, which "
        "spatial planning and management interventions are supported by evidence, and what should "
        "policymakers and developers do first?"
    ))
    s.append(P(
        "The scope is global in policy coverage but case-weighted toward the North Sea, the Irish Sea, "
        "the US Northeast Atlantic, the Baltic and the Taiwan Strait, because that is where lease volume, "
        "designation density and litigation intersect. The evidence window runs from 2008, when the "
        "marine spatial planning directive and several regional strategies took effect, to 2026, with "
        "priority given to 2021-2026. Older sources are used only for institutions, case history and "
        "legal architecture, never for current statistics."
    ))

    s.append(H2("1.2 Definitions used consistently"))
    s += TBL(
        "Table 2. Definitions and the test applied to each term.",
        ["Term", "Working definition in this report", "Why the definition matters"],
        [
            ["Lease", "A transferable or statutory grant of ocean space for energy generation, with conditions attached. In the US it is a BOEM renewable energy lease under 30 CFR Part 585; in the UK an area lease under the Offshore Renewable Energy Act 2015 or a seabed lease with consent [23][24][28].", "A lease is not a consent. Conflicts often emerge after the lease because designation, fisheries or protected-area duties are decided later."],
            ["Designated area", "Any area bounded by a legal designation for conservation or environmental protection: Natura 2000, SPA, SAC, marine protected area, marine conservation zone, highly protected marine area, critical habitat, or a national equivalent [16][23][29].", "Designation strength varies. A site of special scientific interest and a no-take marine reserve are not the same constraint, and policy text often blurs them."],
            ["Renewable acceleration area", "An area designated under EU law as of low environmental sensitivity where permitting is expedited; must exclude Natura 2000 and national nature-protection areas and major bird and marine mammal migratory routes [13][20].", "The acceleration area is the key EU instrument for reconciling speed and protection. Its design determines whether speed comes at the cost of assurance."],
            ["OECM", "Other effective area-based conservation measure: an area that is not protected but delivers in-situ conservation outcomes [20].", "OECMs can make co-location count as conservation, but only if governance and outcomes are credible."],
            ["Cumulative impact", "The combined effects of an action and other past, present or reasonably foreseeable actions, assessed together rather than one by one [15][30].", "Cumulative effects are where single-project assessment most often fails and where planning intervention is most needed."],
            ["In-combination effect", "The interaction between effects of several developments, which may be additive, synergistic or offset by other changes.", "In-combination assessment is the operational test for whether a network of farms behaves like the sum of its parts."],
            ["Shallow water", "In this report, seabed-accessible fixed-bottom development, roughly 0-50 m, with an extended practical band to about 60 m for larger turbines and varied foundations [31].", "Depth is a regulatory and engineering construct, not an ecological one. It determines foundation type, installation method, cost and the relevant impact pathway."],
            ["Deep water", "Generally more than 60 m, where floating or advanced fixed-bottom concepts are required [31][35].", "Deep-water projects change mooring, cable, installation, O&M and decommissioning assumptions, and often fall outside fixed-bottom mitigation guidance."],
            ["Biodiversity threshold", "The legal or policy test that must be met: integrity of a site, no adverse effect on populations, good environmental status, no significant effect, or no net loss [13][15][16][17][29].", "A threshold is not a target. Confusing a minimum legal test with a conservation goal is a common source of policy failure."],
        ],
        [33 * mm, 78 * mm, 69 * mm],
        font=7.0,
    )

    s.append(H2("1.3 Method and evidence grading"))
    s.append(P(
        "The report is a structured narrative review, not a systematic review or a meta-analysis. It "
        "combines three source families: primary legal and policy texts (directives, statutes, guidance, "
        "strategies); peer-reviewed and institutional research; and project-level monitoring or "
        "appraisal documents. Sources were selected for relevance to lease decision-making, geographic "
        "coverage and recency, with a preference for documents published or updated after 2021. Where "
        "sources conflict, the report says so and explains the difference rather than averaging them."
    ))
    s.append(P(
        "Evidence is graded in Table 3. Grading informs how strongly a finding is worded, not whether it "
        "is true. A well-reasoned legal analysis of a new instrument can be more decision-relevant than "
        "a small monitoring study, but it cannot tell us what happened in the water."
    ))
    s += TBL(
        "Table 3. Evidence grading and use.",
        ["Grade", "Source type", "What it supports", "What it cannot support"],
        [
            ["A", "Binding law, regulation, statutory instrument, official strategy", "What is legally required, permitted or prohibited; institutional duties", "Whether compliance is achieved in practice"],
            ["B", "Peer-reviewed research, systematic reviews, independent appraisal", "Mechanisms, observed effects, relative performance", "Global generalisation without contextualisation"],
            ["C", "Monitoring reports, agency datasets, project documentation", "Site-scale conditions, capacity, timelines, operational data", "Long-term or cumulative outcomes"],
            ["D", "NGO or industry analysis, expert synthesis, news", "Risk, interpretation, emerging practice", "Quantitative claims without corroboration"],
        ],
        [18 * mm, 62 * mm, 58 * mm, 42 * mm],
        font=7.2,
    )
    s.append(P(
        "The conflict typology in Section 2 is mechanism-based: each type is defined by the causal chain "
        "from a lease or plan to a conservation outcome, not by the sector involved. That allows the same "
        "mechanism to appear in different jurisdictions with different law, which is what makes the "
        "comparison useful. The report does not build a cost-benefit model, does not estimate the carbon "
        "or biodiversity value of individual sites, and does not rank projects."
    ))
    s.append(fig_bar(
        "Figure 1. Global offshore wind capacity, 2016-2025 (GW).",
        ["2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
        [[14.4, 18.8, 23.6, 28.3, 34.3, 54.3, 62.5, 74.5, 82.8, 91.1]],
        [TEAL],
        "GW",
        height=58 * mm,
    ))
    s.append(P(
        "The jump from 34.3 GW in 2020 to 54.3 GW in 2021 reflects the deployment of large Chinese "
        "projects and the entry of several European markets at scale; the slower 2022-2025 growth "
        "reflects supply-chain and consenting constraints as much as resource limits [4][3]. Capacity "
        "growth is therefore not a smooth trend line, and neither is the pressure on sea space.",
        small,
    ))

    s.append(H2("1.4 Limitations"))
    s.append(B(
        "<b>Language and access.</b> The review is dominated by English-language sources. Some of the "
        "most consequential planning documents are in Dutch, German, Chinese, Korean, Japanese, Polish "
        "and Danish. Their substance is described here only where a reliable English summary or "
        "official English text was available."
    ))
    s.append(B(
        "<b>Outcome data.</b> Consent timelines and monitoring results are poorly standardised. Reported "
        "years often include planning, not just consent, and vary by jurisdiction. The report uses "
        "ranges and describes processes rather than pretending to precise durations."
    ))
    s.append(B(
        "<b>Spatial data.</b> The report does not perform a geographic overlay of lease areas and "
        "designations. It therefore cannot state how many megawatts sit inside a particular protected "
        "area. Where that matters, the report names the mechanism and the decision-maker, not a figure."
    ))
    s.append(B(
        "<b>Valuation.</b> No attempt is made to monetise ecosystem services or to compare the cost of "
        "conservation with the cost of energy. Such comparisons are possible in principle and are not "
        "made here because the inputs are too uncertain to support a defensible number."
    ))
    s.append(PageBreak())
    return s


def section2_story():
    s = []
    s += H1("2", "The conflict landscape")

    s.append(H2("2.1 Why a lease and a conservation zone meet"))
    s.append(P(
        "A marine space can carry an energy plan, a conservation designation and several other uses at "
        "the same time. Conflict arises when those layers are established at different times by different "
        "actors with different clocks. Energy planning is driven by auction schedules and supply chains. "
        "Conservation designation is driven by statutory deadlines, scientific assessment and political "
        "approval. Fisheries and navigation adapt continuously. When a lease is screened before the "
        "conservation layer is final, the lease may be granted for an area that later becomes ineligible, "
        "or for an area whose cumulative effects were never assessed against the final network."
    ))
    s.append(P(
        "Scale mismatch compounds the problem. A project assessment is usually built around a lease "
        "boundary of tens to hundreds of square kilometres. The ecological unit may be a migration route, "
        "a nursery area, a population of whales or seabirds, or a basin-scale sediment and noise regime. "
        "The policy unit may be a 30-by-30 target for the entire ocean. Three mismatches are common: "
        "project versus population, local versus cumulative, and designated versus effective. A protected "
        "area that is designated but not managed is not equivalent to one that is."
    ))

    s.append(H2("2.2 A mechanism-based typology"))
    s.append(P(
        "The seven types below are not mutually exclusive. A single project can trigger several. The "
        "useful distinction is that each type has a different planning lever: exclusion, design change, "
        "timing, compensation, assessment, procedure, or a new technology standard. Table 4 sets them out."
    ))
    s += TBL(
        "Table 4. Conflict typologies, mechanisms and planning levers.",
        ["Type", "Mechanism", "Where it is most visible", "Planning lever"],
        [
            ["T1. Hard exclusion", "The area is designated in a way that development is prohibited or would defeat the conservation purpose (highly protected marine area, no-take zone, critical habitat with absolute restrictions).", "UK highly protected marine areas; some national no-take zones; parts of the US Northeast and Pacific [23][24][29].", "Exclusion by rule. Do not screen and then refuse; bind the area out before leasing."],
            ["T2. Adjacency and in-combination", "The lease is outside the boundary but its effects combine with other developments or existing pressures inside or near a designated area.", "Berwick Bank and the Firth of Forth Banks Complex; North Sea aggregations; offshore wind and oil and gas infrastructure [27][30].", "Network assessment and condition-setting, not project-by-project refusal."],
            ["T3. Species-specific disturbance", "Collision risk, underwater noise, displacement, habitat loss or altered food supply affects a protected species or population.", "Seabirds in the North Sea and Baltic; cetaceans in the North Sea and US Atlantic; benthic communities after installation [31][34][37].", "Design and operating conditions: layout, curtailment, soft-start, seasonal restrictions, real-time monitoring."],
            ["T4. Fisheries and livelihood conflict", "Spatial displacement, gear conflict, safety risk or lost income affects fishing communities, sometimes compensated after the fact.", "US Atlantic and Pacific; Taiwan; European North Sea and Irish Sea; global south coastal fisheries [6][34].", "Early co-design, compensation standards, benefit-sharing, and siting that avoids active fishing grounds where feasible."],
            ["T5. Cumulative and regional effects", "Multiple farms, cables, sediment extraction, shipping and other energy infrastructure alter a basin-scale regime that no single assessment covers.", "North Sea, Baltic, Irish Sea, US Northeast; any region with auction packages rather than single projects [30][31].", "Plan-level cumulative assessment, regional monitoring, and caps or conditions on packages."],
            ["T6. Legal and procedural conflict", "Acceleration or exemption rules are challenged, or the absence of assessment becomes the litigation ground. Delay is itself a conflict.", "Cape Wind; EU acceleration areas; German draft amendments; US federal reviews [13][21][22][29].", "Procedural robustness: independent review, complete baselines, published reasoning, staged decisions."],
            ["T7. Floating and deep-water specific", "Mooring anchors, dynamic cables, vessel traffic and installation methods create impact pathways absent from fixed-bottom frameworks.", "Pilot and commercial floating projects in Europe, Japan, Korea and the US [35][36].", "Technology-specific standards, monitoring and, where evidence is thin, staged deployment."],
        ],
        [30 * mm, 58 * mm, 50 * mm, 42 * mm],
        font=6.9,
    )
    s.append(P(
        "T1 is the only type that should usually end the discussion. The others are governance problems: "
        "they can be managed, but only with data and authority that are often located outside the "
        "project consent. A development that is assessed in isolation will therefore tend to win a local "
        "argument and lose a regional one.",
        small,
    ))

    s.append(H2("2.3 Where conflicts concentrate"))
    s.append(P(
        "The hotspot matrix in Table 5 is analytical, not a census. It identifies regions where lease "
        "volume, designation density, multi-use pressure and institutional complexity combine. The "
        "pattern is that conflicts are most severe not where protected areas are largest, but where "
        "designation, planning and leasing are happening at the same time."
    ))
    s += TBL(
        "Table 5. Hotspot matrix: dominant conflicts, conservation constraints and governance.",
        ["Region", "Dominant conflict", "Conservation constraint", "Governance and evidence status"],
        [
            ["North Sea (UK, Netherlands, Germany, Belgium, Denmark)", "Cumulative in-combination; fisheries; seabird and cetacean disturbance; acceleration-area expansion", "Natura 2000, MSFD good status, MCZs and MPAs, highly protected areas [16][17][23]", "Mature; strong monitoring, but project-by-project assessment dominates. Evidence grade B."],
            ["Irish Sea and Welsh waters", "Navigation and fishing displacement; MCA and MCZ designation; slurry and cable works", "MCZs, SACs, SPAs, Ramsar [23]", "Consent-intensive; limited cumulative assessment. Grade C/D."],
            ["Baltic Sea (Germany, Poland, Denmark)", "Seabird and harbour porpoise disturbance; salinity and sediment sensitivity; acceleration proposals", "Natura 2000, national MPAs, MSFD [13][16][17]", "Draft rules would remove assessment in some designated areas. Grade A for policy, B for effect."],
            ["US Northeast Atlantic (BOEM region)", "Right whale and fisheries conflict; litigation; cable and vessel risk; floating transition", "ESA critical habitat, NBRA, EFH, NEPA/ESA duties [29][6]", "Long reviews, mitigation guidance now explicit, floating gaps. Grade B/C."],
            ["Taiwan Strait and Taiwan offshore zones", "Fisheries displacement and livelihood; spatial competition with shipping and fishing; community consent", "Marine protected areas, fishing grounds, local marine plans", "Benefit-sharing and zone-based planning; implementation data limited. Grade C."],
            ["China (Bohai, Yellow Sea, East China Sea)", "Rapid deployment; ecological sensitivity; cumulative effects at basin scale; data transparency", "Coastal wetlands, MPAs, fisheries management, international migratory routes", "Fast build-out, limited public environmental data. Grade C/D."],
            ["Global South and small island states", "Land tenure and ocean tenure, limited monitoring capacity, debt and energy access pressures, biodiversity importance", "Territorial sea, MPAs, customary marine tenure", "Capacity-constrained; risk of exclusion from lease markets. Grade D."],
        ],
        [40 * mm, 48 * mm, 45 * mm, 47 * mm],
        font=6.9,
    )

    s.append(H2("2.4 The conservation floor: 30 by 30 in practice"))
    s.append(P(
        "The Kunming-Montreal Global Biodiversity Framework, adopted in 2022, commits parties to conserving "
        "at least 30% of land and inland waters and of marine and coastal areas by 2030, with 10% under "
        "strict protection, through ecologically representative, well-connected and equitably governed "
        "systems [10]. The target is a coverage and quality goal, not a licence to count any polygon. "
        "The Protected Planet data show how far short current coverage falls: 9.6% of the ocean in 2025, "
        "up from 8.4% in 2024, with only 5.7% of the ocean in implemented or actively managed marine "
        "protected areas [11][12]."
    ))
    s.append(P(
        "The gap is not only about new designations. The Protected Planet Report 2024 found that 21% of "
        "designated marine area was not yet implemented, and that 69% of the protected ocean was actively "
        "managed. That is a management failure as much as a design failure. It matters directly for "
        "offshore wind because a developer facing a designation will ask what the area is for. If the "
        "answer is a boundary with no management plan, the designation provides weaker protection than "
        "its legal status suggests, and the planning argument becomes about risk allocation rather than "
        "conservation outcomes."
    ))
    s.append(P(
        "Spatial justice is part of the same arithmetic. Less than 11% of protected marine area lies in "
        "areas beyond national jurisdiction, although the high seas cover about 61% of the ocean [11]. "
        "The BBNJ Agreement, which entered into force on 17 January 2026, provides a mechanism for "
        "high-seas marine protected areas and environmental impact assessment, but its operational "
        "institutions take time and its effect on lease conflicts is indirect: it changes the legal "
        "environment beyond national waters, not the decision process inside an exclusive economic zone "
        "[8][9]."
    ))

    s.append(H2("2.5 What the typology implies for planning"))
    s.append(B(
        "<b>Sequence matters more than intensity.</b> A process that designates before it leases can "
        "avoid T1 and shrink T2. A process that leases first and designates later creates a political "
        "property right that protects the project from its own impact assessment."
    ))
    s.append(B(
        "<b>Networks, not sites, are the unit of assessment.</b> If three farms and two cable routes "
        "change a nursery area, three separate positive findings do not add up to a positive finding."
    ))
    s.append(B(
        "<b>Data asymmetries are the hidden conflict.</b> Developers can commission surveys; conservation "
        "bodies and fishing communities often cannot. The party with the better dataset usually wins the "
        "technical argument, which is why open baselines and independent monitoring are planning tools, "
        "not administrative overhead."
    ))
    s.append(PageBreak())
    return s