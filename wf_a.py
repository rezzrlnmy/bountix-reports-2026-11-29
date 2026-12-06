# -*- coding: utf-8 -*-
"""Cover, executive summary and sections 1-2."""

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable

from wind_kit import (
    P, B, N, C, TBL, TILES, H1, H2, H3, NAVY, TEAL, SAND, GREY, LIGHT, INK, RULE,
    CONTENT_W, cover_title, cover_sub, kicker, cover_meta, toc, small, body, h1, h2, fig_bar,
)

SEV = {
    "Critical": ("#c0392b", colors.white),
    "High": ("#e67e22", colors.white),
    "Medium": ("#f1c40f", colors.HexColor("#1b2430")),
    "Low": ("#a9d18e", colors.HexColor("#1b2430")),
    "Data gap": ("#d5d8dc", colors.HexColor("#1b2430")),
}


def heat(caption, header, rows, widths, font=7.0):
    """Severity table with colour-coded cells. rows: list of (role, region, ci, om, note)."""
    data = [[Paragraph(h, ParagraphStyle(
        "hh", parent=body, fontSize=font, leading=font + 2.0, textColor=colors.white,
        alignment=0, spaceAfter=0,
    )) for h in header]]
    styles = []
    for r_i, row in enumerate(rows, start=1):
        line = []
        for c_i, cell in enumerate(row):
            if 2 <= c_i <= 3:
                bg, fg = SEV.get(cell, SEV["Data gap"])
                st = ParagraphStyle(
                    "hv", parent=body, fontSize=font - 0.4, leading=font + 1.8,
                    textColor=fg, fontName="Helvetica-Bold", alignment=1, spaceAfter=0,
                )
                styles.append(("BACKGROUND", (c_i, r_i), (c_i, r_i), colors.HexColor(bg)))
            else:
                st = ParagraphStyle(
                    "hc", parent=body, fontSize=font, leading=font + 2.0,
                    alignment=0, spaceAfter=0,
                )
                if c_i == 0:
                    st.fontName = "Helvetica-Bold"
            line.append(Paragraph(str(cell), st))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1)
    base = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            base.append(("BACKGROUND", (0, i), (1, i), colors.HexColor("#f4f7f8")))
    base += styles
    t.setStyle(TableStyle(base))
    return [Spacer(1, 5), Paragraph(caption, small), t, Spacer(1, 8)]


def cover_story():
    s = []
    cover_band_sub = ParagraphStyle(
        "cover_band_sub", parent=cover_sub, fontSize=10.2, leading=14,
        textColor=colors.HexColor("#b9cfd4"),
    )
    band_inner = [
        Paragraph("BOUNTIX RESEARCH REPORT&nbsp;&nbsp;|&nbsp;&nbsp;BOUNTY cmxawvzr900kuo30xyyukcylx", kicker),
        Paragraph("Global workforce readiness gaps in offshore wind construction", cover_title),
        Spacer(1, 4),
        Paragraph("Technical skill shortages and training pipeline effectiveness across major offshore wind markets", cover_sub),
        Spacer(1, 6),
        Paragraph("What the installed base requires, where the gaps are by region and project phase, "
                  "whether training supply can meet demand, and what employers, workers and governments should do first",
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
        [[Paragraph("<b>Prepared for</b><br/>Bountix research report (bounty cmxawvzr900kuo30xyyukcylx)<br/>"
                   "Experience level: junior<br/>Language: English", cover_meta),
          Paragraph("<b>Evidence base</b><br/>22 public sources, 2019-2026<br/>"
                   "Global plus eight national or regional read-outs<br/>"
                   "Citation style: bracketed numbers matching Annex A", cover_meta),
          Paragraph("<b>Date and status</b><br/>6 December 2026<br/>Final research report<br/>"
                   "Deliverable: self-contained PDF", cover_meta)]],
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
        "Offshore wind is a maritime construction business wearing an energy label. The 92.5 GW installed "
        "at the end of 2025 was delivered by a workforce that is already claimed as tight in several "
        "markets, and the next decade's 25 GW a year in Europe assumes a larger, more specialised crew "
        "than the training systems currently evidence. This report maps the technical roles that are "
        "short, separates construction-phase bottlenecks from the longer operational and maintenance "
        "demand they create, and assesses the main training pathways on accreditation, curriculum, "
        "capacity and the availability of employment-outcome data. Its central finding is that the binding "
        "constraint is rarely the absence of any training. It is the combination of scarce specialist "
        "credential holders, slow provider capacity, fragmented certification requirements, and "
        "immobility rules that keep qualified people in one market or flag. Employers that plan only for "
        "the installation campaign will miss the operational cliff; training providers that sell generic "
        "safety modules will miss the high-voltage and marine-crane specialisms that carry the risk; "
        "governments that treat skills as a by-product of permitting will miss the five-year lag between "
        "enrolment and deployable competence.",
    ))
    s.append(Spacer(1, 6))

    s += TILES([
        ("Installed offshore wind, end-2025", "92.5 GW", "GWEC; 8 GW added in 2024, 9.3 GW in 2025"),
        ("Wind technicians needed by 2030", "628,000", "GWO and GWEC Global Wind Workforce Outlook; 493,000 in 2026"),
        ("UK offshore wind workforce, 2025", "39,898", "RenewableUK; 55,071 across onshore and offshore"),
        ("Estimated UK gap by 2030", "about 38,000", "RenewableUK; up to 57,000 under a larger build scenario"),
    ])
    s.append(Spacer(1, 4))

    s.append(Paragraph("Contents", h1))
    s.append(HRFlowable(width="100%", thickness=1.2, color=TEAL, spaceBefore=1, spaceAfter=7))
    contents_left = (
        "Executive summary<br/>"
        "1. Scope, method and evidence base<br/>"
        "2. Market and demand context<br/>"
        "3. Skills gap analysis and heat map<br/>"
        "4. Training pipeline effectiveness<br/>"
        "5. Safety requirements and safety performance<br/>"
        "6. Migration and permitting constraints<br/>"
        "7. Equipment and logistics constraints<br/>"
        "8. Employer and worker implications<br/>"
        "9. Risk and mitigation register<br/>"
        "10. Recommendations and conclusion<br/>"
        "Annex A. Source register<br/>"
        "Annex B. Glossary and method notes"
    )
    contents_right = (
        "Figures and tables<br/>"
        "Table 1. Headline indicators<br/>"
        "Table 2. Demand and supply indicators<br/>"
        "Table 3. Evidence grading<br/>"
        "Table 4. High-demand roles<br/>"
        "Table 5. Construction-phase gap heat map, 2026-2028<br/>"
        "Table 6. Operational gap heat map, 2030-2035<br/>"
        "Table 7. Regional read-outs<br/>"
        "Table 8. Training pathway comparison<br/>"
        "Table 9. Accreditation and outcome evidence<br/>"
        "Table 10. Safety entry requirements<br/>"
        "Table 11. Migration and permitting constraints<br/>"
        "Table 12. Equipment and logistics constraints<br/>"
        "Table 13. Risk and mitigation register<br/>"
        "Table 14. Recommendations by actor<br/>"
        "Annex A. Source register<br/>"
        "Annex B. Glossary"
    )
    toc_tbl = Table([[Paragraph(contents_left, toc), Paragraph(contents_right, toc)]],
                   colWidths=[CONTENT_W / 2.0] * 2)
    toc_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    s.append(toc_tbl)
    s.append(PageBreak())
    return s


def exec_summary_story():
    s = []
    s += H1("Executive summary", "The bottleneck is specialised credential supply, not total training spend")
    s.append(P(
        "Offshore wind reached 92.5 GW at the end of 2025, with 9.3 GW added in the year and 8 GW the "
        "year before. The sector is still only 7.1% of global wind capacity, yet it concentrates a "
        "disproportionate share of the most skilled work: the Global Wind Workforce Outlook estimates "
        "that offshore may be about 10% of installed capacity but as much as 25% of technician demand "
        "by 2030. That asymmetry is the report's organizing fact. A market can add capacity quickly and "
        "still fail to build the crews that installation requires, because the scarce inputs are not "
        "generic labour but people holding particular combinations of sea survival, high-voltage authorisation, "
        "crane competence and marine engineering experience."
    ))
    s.append(P(
        "The demand estimate is not a headcount of every person who touches a project. GWO and GWEC model "
        "technicians in construction and installation (C&amp;I) and operations and maintenance (O&amp;M), using "
        "deployment and fleet data plus industry interview evidence. The same report puts global wind "
        "technician need at 493,000 in 2026 and 628,000 by 2030. The earlier 2022-2026 edition put the "
        "2026 figure at 568,800, a 33% rise on 426,700 in 2021. The two series are not directly "
        "comparable: they differ in year, scope and method, and the report treats them as evidence of "
        "direction and scale rather than a single continuous line. The practical reading is that several "
        "hundred thousand technicians are required within five years, and that the offshore segment "
        "grows faster than the whole."
    ))

    s.append(H2("Six findings"))
    s.append(N(1, "<b>The shortage is concentrated in a few high-leverage roles.</b> "
                "Marine crane operators, high-voltage cable technicians and jointers, turbine assembly "
                "specialists, blade technicians, pre-assembly technicians and field engineers recur across "
                "industry and government assessments. In Europe, WindEurope's workforce work identifies "
                "7,000 blade technicians, 6,500 field engineers and 5,000 pre-assembly technicians as "
                "acute pre-2030 gaps. In the United Kingdom, RenewableUK estimates a shortfall of "
                "nearly 38,000 workers by 2030, of which about 34,000 is offshore, against a 52 GW build "
                "scenario that widens the gap to 57,000. These are not evenly spread: they cluster where "
                "large turbines, HVDC export and offshore grid construction are scheduled."))
    s.append(N(2, "<b>Construction and operation are different labour markets with different lead times.</b> "
                "C&amp;I demand spikes with installation campaigns and is sensitive to vessel, cable and port "
                "availability. O&amp;M demand is steadier, longer-lived and more local: a 25-30 year asset "
                "needs a stable, certified, often shore-based workforce. A programme that trains only for "
                "the installation window creates a cliff. A programme that trains only for routine O&amp;M "
                "cannot staff the build. The heat maps in Section 3 separate the two explicitly, and the "
                "difference in severity is the point: several roles are critical for construction and only "
                "moderate for operations, while data, remote-monitoring and HV-operations roles are the "
                "reverse."))
    s.append(N(3, "<b>Training supply has scale, but not necessarily the right specialisms.</b> "
                "GWO reports 636 training providers, more than 600 centres, 55 countries, 140,544 "
                "technicians and 603,575 courses in 2025. That is a real global delivery base. It is "
                "not evidence that every market can produce a certified HV cable jointer or a crane "
                "operator on site this year. GWO's own earlier work estimated that 450,000 technicians "
                "needed industry-standard training between 2022 and 2026, and that only 28% of the "
                "estimated workforce held at least one valid Basic Safety Training certificate at the "
                "end of 2021. Provider growth and instructor certification are slower than enrolment demand."))
    s.append(N(4, "<b>Credential fragmentation raises cost and raises the bar for mobility.</b> "
                "GWO standards are widely recognised, but national add-ons remain: medical fitness, "
                "seafarer certification, statutory safety inductions, utility-specific switching authorisation, "
                "and employer competency records. OPITO's new HV qualifications, credit-rated on the "
                "Scottish Credit and Qualifications Framework at levels 7 and 8, take roughly 280 guided "
                "learning hours and 6-18 months depending on prior experience. The Irish action plan "
                "identifies HV and HVAC/HVDC electrical provision as a medium-risk shortfall, with about "
                "390 FTE of demand between 2024 and 2040. Fragmentation is not automatically bad: "
                "it can reflect genuinely different work. It becomes a barrier when the same competence "
                "is certified three ways and none is portable."))
    s.append(N(5, "<b>Safety performance is improving slowly and is sensitive to inexperience.</b> "
                "The G+ Global Offshore Wind Health and Safety Organisation reported a total recordable "
                "injury rate of 2.93 in 2024, up 7% on 2023, a lost-time injury frequency of 1.27, up "
                "19%, one fatality, 99 lost-time injuries and 245 high-potential incidents from 1,967 "
                "reports. Development sites recorded the largest year-on-year injury increase, about 75%. "
                "New entrants, unfamiliar installation methods and compressed schedules are the common "
                "threads in the serious events. Training capacity is therefore not a soft issue: it is a "
                "control on the exposure of people to work that cannot be automated away."))
    s.append(N(6, "<b>Mobility and permitting rules can override training supply.</b> "
                "A qualified technician in one jurisdiction may need a visa, a work permit, a crew "
                "nationality approval, a medical recomputation or a local registration before the first "
                "shift. The United States caps H-2B temporary non-agricultural visas at 66,000 a year, "
                "with 141,298 people in H-2B status or issued visas in FY2025 including supplemental "
                "allocations; the Congressional Research Service has documented pressure to restrict "
                "foreign crew in US offshore energy. In Europe, posted-worker and local-content rules "
                "shape who can staff a wind farm. These constraints are rarely the main story in a "
                "skills report, but they determine whether a trained person can be deployed to the project "
                "that needs them."))

    s.append(Spacer(1, 4))
    s.append(C(
        "Recommendation in one line",
        "Fund specialisms, not just modules: build accredited HV, crane, blade and pre-assembly pathways "
        "with published intake, completion and placement data; treat them as multi-year capital, not "
        "annual training spend; and require workforce plans, including mobility and retention, in every "
        "major offshore project before financial close.",
        width=CONTENT_W,
    ))

    s.append(H2("Headline indicators"))
    s += TBL(
        "Table 1. Headline indicators used in this report. Published figures are attributed in Annex A; "
        "derived and analyst-assessed values are labelled as such.",
        ["Indicator", "Value", "Reference", "Source"],
        [
            ["Global offshore wind capacity, grid-connected", "92.5 GW", "end-2025", "GWEC [5]"],
            ["Global offshore wind additions", "9.3 GW (2025); 8.0 GW (2024)", "2024-2025", "GWEC [5]"],
            ["Offshore share of global wind capacity", "7.1%", "end-2025", "GWEC [5]"],
            ["Global wind technicians required", "493,000 (2026); 628,000 (2030)", "2026-2030", "GWO/GWEC [1]"],
            ["Global wind technicians required, prior edition", "568,800 (2026); 426,700 (2021)", "2021-2026", "GWO/GWEC [2]"],
            ["Technicians needing GWO training, 2022-2026", "about 450,000", "2022-2026", "GWO/GWEC [2]"],
            ["Workforce holding at least one GWO BST certificate", "119,000, or 28% of estimated workforce", "end-2021", "GWO/GWEC [2]"],
            ["Offshore share of capacity vs technician demand", "about 10% vs as much as 25%", "2030", "GWO/GWEC [1]"],
            ["GWO training providers / centres / countries", "636 / more than 600 / 55", "2025", "GWO [3]"],
            ["GWO courses and technicians in 2025", "603,575 courses; 140,544 technicians", "2025", "GWO [3]"],
            ["GWO records by standard, 2025", "BST 447,372; BTT 45,677; ART 76,001; EFA 11,405", "2025", "GWO [3]"],
            ["Global offshore wind capacity per GW over a project lifetime", "17,500 FTE; 8,700 direct", "lifetime", "GWEC [4]"],
            ["UK wind workforce, 2025", "55,071 (39,898 offshore)", "2025", "RenewableUK [8]"],
            ["UK wind shortfall by 2030, baseline / large-build", "about 38,000 / 57,000", "2030", "RenewableUK [8]"],
            ["European wind employment, 2024 / 2030", "442,800 / 607,000", "2024 / 2030", "WindEurope [7]"],
            ["Offshore direct / indirect jobs in Europe, 2024", "49,400 / 46,600", "2024", "WindEurope [7]"],
            ["HV technicians needed by 2030, global estimate", "125,000", "2030", "OPITO [12]"],
            ["US offshore wind capacity, end-2024", "174 MW", "end-2024", "GWEC [5]"],
            ["US offshore technician demand, average", "about 4,000 per year", "2025-2035", "GWO/GWEC [1]"],
            ["Global suitable installation-vessel shortfall, Europe", "about 40%", "2026", "UK supply-chain study [17]"],
            ["G+ total recordable injury rate / lost-time frequency", "2.93 / 1.27", "2024", "G+ [18]"],
        ],
        [64 * mm, 52 * mm, 28 * mm, 40 * mm],
        font=6.9,
    )
    s.append(P(
        "The report uses a consistent rule: a named source for every number, a reference year, and a "
        "label where the number is modelled, extrapolated or assessed by the author. Where sources "
        "disagree, the disagreement is shown rather than averaged. The two global technician forecasts "
        "in Table 1 are the clearest example. They are not a contradiction to be resolved by choosing "
        "one; they bracket the uncertainty that a project-level workforce plan should carry.",
        small,
    ))
    s.append(PageBreak())
    return s


def section1_story():
    s = []
    s += H1("1", "Scope, method and evidence base")
    s.append(H2("1.1 Questions and scope"))
    s.append(P(
        "The brief asks for a global analysis of the technical skill shortages affecting offshore wind "
        "project construction and an assessment of whether existing training programmes are aligned with "
        "industry labour demand. That translates into four operational questions. Which roles are scarce, "
        "in which markets and over what horizon? How large are the gaps relative to the installed base "
        "and the pipeline? Which training pathways provide the required competence, and what is known "
        "about their accreditation, capacity and employment outcomes? And what do the gaps imply for "
        "employers, workers and governments?"
    ))
    s.append(P(
        "The scope covers offshore wind construction and installation, including foundations, turbines, "
        "inter-array and export cables, substations and commissioning, and the early operations phase. "
        "It does not attempt a full employment census of manufacturing, port logistics or permanent O&amp;M "
        "service companies, although those appear where they explain a construction constraint. The "
        "geographic coverage is global for demand and eight national or regional read-outs: the United "
        "Kingdom, the European Union and North Sea states, the United States, India, Australia, and "
        "selected Asian and Latin American markets mentioned in the global outlooks. Evidence runs from "
        "2019 to 2026, with 2021-2026 given priority because the post-2020 fleet, the cost shock and "
        "the acceleration of large-turbine installation changed the role mix."
    ))
    s.append(P(
        "The report is a sector snapshot, not a market forecast. It does not price labour, model "
        "company-level hiring plans, or evaluate individual training providers commercially. Where a "
        "number is an industry estimate, a government projection or an analyst assessment, that is "
        "stated. The analysis is neutral and descriptive; recommendations are explicitly forward-looking "
        "and conditional on the evidence."
    ))

    s.append(H2("1.2 Evidence hierarchy and grading"))
    s.append(P(
        "Sources were selected for authority and proximity to the sector: industry-owned standards "
        "bodies and their annual reports; global wind associations; national government skills plans; "
        "health and safety organisations; and official statistical or legislative sources. Peer-reviewed "
        "literature was considered but is thin on project-level deployment data. The grading below is "
        "applied to claims, not to whole reports, because a single report can contain strong measured "
        "data and weak extrapolation in the same chapter."
    ))
    s += TBL(
        "Table 2. Evidence grading used in this report.",
        ["Grade", "Description", "How it is used"],
        [
            ["A", "Official statistics, legislative text, or a standards body's audited training-record data", "Headline figures; source-year stated"],
            ["B", "Industry association analysis with a documented method or a large primary survey", "Demand estimates, gap scenarios"],
            ["C", "Consultancy, trade-press or project report with partial methodology", "Corroboration and qualitative colour"],
            ["D", "Analyst judgement, synthesis or assumption", "Labelled estimate; not used as a standalone fact"],
            ["X", "Unsourced, commercial marketing or undated claim", "Excluded"],
        ],
        [16 * mm, 92 * mm, 76 * mm],
        font=7.4,
    )
    s.append(P(
        "Most figures in this report are grade A or B. The heat maps and program ratings are grade D by "
        "design: they are structured judgements that make the reasoning visible so a reader can challenge "
        "it. They are not publisher certifications. Where a source gives a range rather than a point, "
        "the range is preserved. Where sources conflict, both are shown and the conflict is explained "
        "in the text rather than smoothed into a false consensus.",
        small,
    ))

    s.append(H2("1.3 How the gaps are estimated"))
    s.append(P(
        "Three estimation routes are used. First, demand forecasting: the GWO/GWEC outlook converts "
        "installation and fleet growth into technician requirements by value-chain segment. It is the "
        "only publicly available series that covers both C&amp;I and O&amp;M globally, which is why it anchors "
        "the demand tables. Second, gap arithmetic: where a workforce plan gives an estimated current "
        "workforce and a projected requirement, the difference is reported as a shortfall, with the "
        "scenario attached. The UK case is the clearest: 39,898 offshore workers and a baseline gap of "
        "about 34,000 by 2030, widening to 57,000 under a 52 GW build. Third, role-level triage: "
        "where only occupation-level data exist, the report identifies roles named across multiple "
        "independent sources and treats repetition as evidence of salience, not of size."
    ))
    s.append(P(
        "Severity is defined before it is applied. Critical means the shortage is already constraining "
        "project schedules or contracting within about twelve months. High means a one-to-three-year "
        "constraint that requires intervention now. Medium means a three-to-five-year risk that can be "
        "managed with normal workforce planning. Low means not currently binding. These are analytical "
        "definitions, not official classifications. A role can be critical for construction and low for "
        "operations; that is precisely why the heat maps are split by phase.",
        small,
    ))

    s.append(H2("1.4 Limitations"))
    s.append(P(
        "The largest limitation is data scarcity at the level a project manager needs: company-level "
        "hiring, attrition, contract duration and training completion by role are rarely public. "
        "National aggregates can hide very different local labour markets. The global outlooks are "
        "modelled, not observed, and their country assumptions are not fully reproducible from the "
        "public summaries. Training providers are often reluctant to publish placement rates, so the "
        "outcome evidence in this report is thinner than the curriculum evidence. Migration data are "
        "administrative and lagged. Finally, the report is current to early December 2026; a market "
        "that changes with a single auction, a vessel order or a visa rule can move within a quarter."
    ))
    s.append(PageBreak())
    return s


def section2_story():
    s = []
    s += H1("2", "Market and demand context")
    s.append(H2("2.1 The installed base and what it is doing to demand"))
    s.append(P(
        "Global offshore wind reached 92.5 GW at the end of 2025, up from 83.2 GW at the end of 2024. "
        "The sector added 9.3 GW in 2025 and 8 GW in 2024, the latter the fourth-highest year on record. "
        "Offshore remains about 7.1% of the 1,136 GW of global wind capacity, but it is the fastest-growing "
        "segment in most large markets and the one with the highest cost per megawatt of installation. "
        "Europe ended 2025 with 39 GW of offshore capacity and added only 2 GW, a reminder that consent "
        "and supply chains, not resource, are the binding constraints. The EU-27 accounts for 21.5 GW of "
        "that offshore total, while China has 47.4 GW and the United States 174 MW."
    ))
    s.append(P(
        "The demand implication is not linear with capacity. Construction and installation require a "
        "crew concentrated in a short window around each installation, whereas operation requires a "
        "smaller, longer-lived team spread across the asset life. GWO and GWEC therefore model two "
        "segments: C&amp;I, where turbine assembly, mechanical and electrical completion, and commissioning "
        "occur, and O&amp;M, where the long-life fleet is serviced. Their 2030 estimate is 628,000 technicians, "
        "up from 493,000 in 2026. Offshore is expected to be about 10% of capacity but up to 25% of "
        "technician demand, because offshore work is more intensive per megawatt: more vessels, more "
        "weather windows, more certification, more movement between sites."
    ))

    s.append(H2("2.2 Demand by segment and region"))
    s.append(P(
        "The global outlook's country commentary shows very different national shapes. The United States "
        "is described as having an offshore demand that averages around 4,000 technicians per year over "
        "the next decade as commercial projects advance, against onshore demand of 63,000-75,000. France "
        "is projected to need over 4,500 offshore workers at its 2025 peak, then a temporary decline in "
        "2026-2029 before rising again above 4,000 by 2034-2035. India's offshore demand is forecast "
        "to rise from about 4,754 technicians in 2023 to near 19,200 in 2032-2033, before easing to "
        "about 11,600 by 2035 as the market shifts toward O&amp;M. These are model outputs, not headcounts; they are useful for showing that the peak is campaign-driven and that later years need a "
               "different workforce. Cedefop's review of offshore renewable plant operators gives a longer-run European view: offshore wind "
                "employment could rise from about 110,000 in 2020 to around 350,000 by 2030, with a Rystad estimate of about 900,000 "
                "global jobs by 2030, and 17-32% of companies reporting skill gaps [21]. That is a wide range, but the direction is "
                "consistent: the operational fleet becomes a large employer in its own right, not just a maintenance tail to the build."
    ))
    s.append(P(
        "Europe's aggregate is more stable and more concerning in composition. WindEurope estimates 442,800 "
        "jobs in 2024, rising to 607,000 by 2030, with 288,000 direct and 319,000 indirect roles. "
        "Offshore supported 49,400 direct and 46,600 indirect jobs in 2024, about 20% of direct wind "
        "employment. The EU-27 needs 22 GW a year on average between 2025 and 2030 to reach 343 GW, "
        "and 30 GW a year for Europe to reach 439 GW. Those are installation rates that require a "
        "mature supply chain, not just turbines. The gap between announced auctions and completed "
        "construction is where workforce plans meet reality: a consented project with no crane, cable "
        "or crew is not a job."
    ))

    s.append(H2("2.3 Demand intensity per megawatt"))
    s.append(P(
        "GWEC's lifetime accounting gives a useful benchmark: each gigawatt of offshore wind development "
        "is associated with about 17,500 full-time-equivalent roles over the full project lifetime, "
        "including direct and indirect employment, of which about 8,700 are direct. This is a lifecycle "
        "average, not an annual requirement, and it mixes manufacturing, construction, operation and "
        "decommissioning. It is still valuable because it shows why a 1 GW project is not a 1 GW crew. "
        "The concentration of work in the first half of the asset life is the workforce-planning problem: "
        "the large majority of FTE roles are front-loaded, while the O&amp;M tail is long and narrower."
    ))
    s.append(P(
        "That front-loading interacts with training lead times. A technician who starts a HV course today "
        "may not be deployable for many months, and a crane operator may need not only certification but "
        "sea time, vessel familiarisation and a sponsor. If a project's installation window opens in "
        "2027, the relevant hiring decision is already being taken. Workforce planning is therefore a "
        "front-end activity, not a response to a vacancy. An earlier GWO/GWEC outlook estimated that at least 280,000 more trained "
        "workers would be needed to install 490 GW of new capacity, of which 172,000 were for offshore wind [22]. That earlier "
        "series is smaller than the 2025-2030 outlook because it covers a different deployment path, but it confirms the same "
        "structure: most of the requirement is C&amp;I, and the offshore share is significant."
    ))

    s.append(H2("2.4 What the market evidence does and does not show"))
    s.append(P(
        "The evidence shows a large and growing demand, a clear offshore premium in skill intensity, and "
        "widely reported shortages in specific roles. It does not show a single global shortfall number "
        "that can be applied to every project. The difference between 493,000 and 568,800 technicians in "
        "2026 is not a small revision; it reflects different scopes, years and assumptions. The honest "
        "conclusion is that the industry needs several hundred thousand technicians by 2030, that the "
        "offshore share of that need is disproportionately large, and that the binding constraints are "
        "likely to be specialist roles, training throughput, and the ability to move people to site."
    ))

    s += TBL(
        "Table 3. Demand and supply indicators. Values are published, modelled or analyst-assessed as noted.",
        ["Indicator", "Value", "Basis", "Source"],
        [
            ["Global offshore capacity", "92.5 GW (2025); 83.2 GW (2024)", "Observed, grid-connected", "GWEC [5]"],
            ["Global offshore additions", "9.3 GW (2025); 8.0 GW (2024)", "Observed", "GWEC [5]"],
            ["Global wind capacity", "1,136 GW (2024)", "Observed", "GWEC [6]"],
            ["Technicians required, 2026", "493,000", "Model", "GWO/GWEC [1]"],
            ["Technicians required, 2030", "628,000", "Model", "GWO/GWEC [1]"],
            ["Technicians required, 2026 (prior edition)", "568,800", "Model", "GWO/GWEC [2]"],
            ["Technicians required, 2021 (prior edition)", "426,700", "Observed estimate", "GWO/GWEC [2]"],
            ["GWO-trained technicians needed, 2022-2026", "about 450,000", "Model", "GWO/GWEC [2]"],
            ["Offshore share of 2030 technician demand", "as much as 25%", "Model", "GWO/GWEC [1]"],
            ["FTE roles per GW, full lifetime", "17,500 total; 8,700 direct", "Industry estimate", "GWEC [4]"],
            ["UK wind workforce", "55,071 (39,898 offshore)", "Survey extrapolation", "RenewableUK [8]"],
            ["European wind employment", "442,800 (2024); 607,000 (2030)", "Industry estimate", "WindEurope [7]"],
            ["European offshore direct / indirect jobs", "49,400 / 46,600 (2024)", "Industry estimate", "WindEurope [7]"],
            ["EU offshore capacity", "21.5 GW (2025)", "Observed", "WindEurope [9]"],
            ["US offshore capacity", "174 MW (2024)", "Observed", "GWEC [5]"],
            ["US offshore technician demand", "about 4,000 per year (2025-2035)", "Model", "GWO/GWEC [1]"],
            ["French offshore demand, peak", "over 4,500 workers (2025)", "Model", "GWO/GWEC [1]"],
            ["Global installation-vessel shortfall, Europe", "about 40% (2026)", "Industry assessment", "UK study [17]"],
        ],
        [62 * mm, 52 * mm, 42 * mm, 32 * mm],
        font=7.0,
    )
    s.append(P(
        "Two cautions follow. First, the demand series is a technician count, not a total labour-force "
        "count; it excludes procurement, manufacturing and much transport. Second, the regional figures "
        "are not additive to the global total in a simple way because countries overlap in the model's "
        "assumptions and because some are commentary rather than a full country dataset. The report uses "
        "them for shape and relative scale.",
        small,
    ))
    s.append(PageBreak())
    return s