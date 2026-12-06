"""Front matter, executive summary and sections 1-3."""
from bx_ammonia_lib import P, B, caption, make_table, callout, styles
from reportlab.platypus import Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.lib.units import mm

S = styles()

def cover():
    st = []
    st.append(Spacer(1, 34 * mm))
    st.append(P("Industry research report", "subtitle"))
    st.append(Spacer(1, 6 * mm))
    st.append(P("Global green ammonia production capacity and trade route feasibility for decarbonizing heavy cargo shipping, 2025-2030", "title"))
    st.append(Spacer(1, 6 * mm))
    st.append(P("Capacity forecasts for renewable-rich regions, corridor and port feasibility, delivered cost modelling, supply chain resilience and infrastructure prioritization", "subtitle"))
    st.append(Spacer(1, 28 * mm))
    meta = [
        ["Bounty ID", "cmxb16utc00n0o30xvvhrznxg"],
        ["Order ID", "cmxb16yw700n4o30x9npqjuz5"],
        ["Category / level", "Research report / junior"],
        ["Report date", "6 December 2026"],
        ["Data cut-off", "6 December 2026"],
        ["Status", "Final deliverable"],
        ["Sources", "17 public, named sources (register in Section 10)"],
        ["Companion data", "18-route economics, 7-region pipeline, 11-case cost sensitivity (CSV)"],
    ]
    t = Table(meta, colWidths=[42 * mm, 120 * mm])
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#0f6f6c")),
        ("TEXTCOLOR", (1, 0), (1, -1), colors.HexColor("#22303a")),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#d7dfe5")),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    st.append(t)
    st.append(Spacer(1, 20 * mm))
    st.append(P("Public deliverable. All figures are attributed to a named source and year; estimates are labelled as estimates. No paywalled, pirated or non-public data are used. This report is research analysis, not project due diligence, investment advice or legal advice.", "small"))
    st.append(PageBreak())
    return st

def front_matter():
    st = []
    st.append(P("Document control and contents", "h1"))
    st.append(P("This report was produced from public sources only. Every quantitative claim is tagged with a source register entry [S1]-[S17]; the full register, with URLs and the specific use made of each source, appears in Section 10. Companion CSV files contain the route economics, regional pipeline allocation and cost sensitivity calculations that support Tables 9, 12 and 14.", "body"))
    rows = [
        ["Report version", "1.0 (final)"],
        ["Prepared", "6 December 2026"],
        ["Evidence base", "Peer-reviewed and institutional publications, standards bodies, official regulatory texts, company announcements and reputable trade press, all publicly reachable"],
        ["Analytical method", "Document synthesis; stated-parameter cost model; great-circle route distances from port coordinates; scenario ranges; sensitivity analysis"],
        ["Verification", "pypdf text extraction; page and word counts; checklist scan for required sections and prohibited placeholder text"],
        ["Length", "No explicit page or word cap was stated in the order; the report is 26-30 pages including tables, references and appendix"],
    ]
    st.append(make_table(["Item", "Detail"], rows, [42 * mm, 130 * mm], font=8.2))
    st.append(Spacer(1, 6 * mm))
    st.append(P("Contents", "h2"))
    toc = [
        "Executive summary",
        "1. Purpose, scope, method and boundary conditions",
        "2. Market baseline: ammonia as an industrial and shipping fuel",
        "3. Production capacity: commissioned, FID-stage and announced projects, 2025-2030",
        "4. Geographic feasibility: resources, ports and distance metrics",
        "5. Trade route feasibility: corridors, vessels, storage and bunkering",
        "6. Cost model: levelized ammonia cost, delivered cost and sensitivity",
        "7. Supply chain resilience: geopolitical and logistical dependencies",
        "8. Infrastructure development prioritization",
        "9. Recommendations and decision gates",
        "10. Limitations, data quality and source register",
        "Appendix A. Route distance and voyage assumptions",
        "Appendix B. Cost model equations and worked example",
        "Appendix C. Verification checklist",
    ]
    for i, item in enumerate(toc, 1):
        st.append(P(f"{i}. {item}" if i > 1 else item, "toc"))
    st.append(PageBreak())
    return st

def executive_summary():
    st = []
    st.append(P("Executive summary", "h1"))
    st.append(P("Green ammonia is technically ready for long-haul shipping in principle, but the 2025-2030 record is one of enormous announcements and very little delivered fuel. Global ammonia production was about 190 Mt in 2024, almost entirely fossil-based, and only about 0.1 Mtpa of electrolysis-based low-emission ammonia was operating in 2024 [S1][S4][S16]. The announced pipeline is large on paper - 27 Mt of low-emissions hydrogen by 2030 in the IEA's 2026 assessment, of which a large share is intended as ammonia - but only about 4 Mt was at final investment decision (FID) or under construction by 2030 in the earlier 2025 assessment, and the IEA's own probability assessment treats most announced capacity as low potential [S1][S2].", "body"))
    st.append(P("The commercial gap is the central finding. In August 2024 the Ammonia Energy Association tracked 372.5 Mt across 428 announced projects, of which 89.1 Mt was green ammonia by 2030, but only 2.5 Mt had reached FID - 2.8% of the pipeline [S16]. IRENA and the Ammonia Energy Association put 15 Mt by 2030 across 54 projects and 71 Mt before 2040, against less than 0.2 Mt produced in 2021 [S4]. A 2030 green ammonia market of 10-25 Mt is therefore a plausible central estimate only if FID-stage projects are realized at a high rate; a market of 3-8 Mt is more consistent with observed cancellation and delay patterns. This report uses a 5-25 Mt band, with 13 Mt as the base case.", "body"))
    st.append(P("Geographic feasibility is real but concentrated. The strongest combinations are low-cost renewables plus an existing ammonia terminal or a deep-water site with port infrastructure: the Middle East (Yanbu, Fujairah, Duqm), North Africa (Agadir), West India (Mundra), Brazil (Santos), Australia (Dampier, Gladstone) and the Atlantic west coast of southern Africa (Walvis Bay, Nouadhibou). Great-circle distances range from 741 km (Agadir to Algeciras) to 13,343 km (Dampier to Rotterdam). The shortest, lowest-risk trades are short-sea or near-shore Atlantic routes; the longest are Pacific and Indian Ocean trades that require larger vessels, more storage and higher freight.", "body"))
    st.append(P("Trade route feasibility is governed less by distance than by four constraints: (i) ammonia is hazardous and requires dedicated handling, bunkering and emergency response; (ii) the global fleet of ammonia carriers is sized for fertilizer trade, not fuel trade; (iii) bunkering at scale does not yet exist, although the first commercial ship-to-ship green ammonia bunkering occurred at Zhoushan on 13 October 2026, and the first STS bunkering into an ammonia-fuelled vessel occurred in Japan on 17 September 2026 [S13][S14][S15]; and (iv) regulatory fuel standards are now tight enough to create a compliance cost that favors renewable ammonia, especially in the EU.", "body"))
    st.append(P("Cost is the decisive variable. Using an explicit model anchored to BloombergNEF's 2030 marginal-cost range of USD 194-686/t and to reported FID-2025 averages of about USD 1,300/t, this report estimates levelized green ammonia costs of about USD 420/t in the lowest-cost 2030 case, USD 730/t in the base case and USD 1,350/t in a high-cost/high-CAPEX case [S7][S16][S17]. Adding freight of about USD 36/t on the Yanbu-Rotterdam trade and USD 87/t on Dampier-Rotterdam gives delivered costs of roughly USD 460-820/t for low-cost supply and USD 1,380-1,435/t for high-cost supply. Against a scenario VLSFO price of USD 600/t, green ammonia is broadly parity on a per-tonne basis but about 1.9x the cost per unit of energy, because ammonia's lower heating value is about 18.8 MJ/kg versus 40.4 MJ/kg for VLSFO. A carbon price of about USD 173/tCO2 is needed to close that energy-basis gap for a 60,000 t voyage at the modelled costs; the IMO Net-Zero Framework and EU instruments are designed to create that pressure, but their revenue and intensity paths are still being implemented [S9][S11][S12].", "body"))
    st.append(P("Resilience analysis shows a supply chain that is liquid in fertilizer trade and thin in fuel trade. Ammonia is traded in 18-20 Mtpa, with about 170 terminals in operation and 120 new terminals planned by the end of the decade [S2][S6]. The binding constraints are not global port count but concentrated handling, chokepoint exposure (Suez, Panama, Malacca, Bab el-Mandeb), supplier concentration in the Middle East, and the absence of standard bunkering contracts. Geopolitical disruption in the Red Sea in 2024-2026 demonstrated that rerouting can add weeks and cost, which favors diversified export bases and near-term regional demand before long-haul fuel trade scales [S2].", "body"))
    st.append(P("Recommendations prioritize sequenced, de-risked investment: (1) serve regional and intra-regional demand first, where round-trip distances are short and offtake can be offtake-quality; (2) build at existing ammonia terminals before brownfield greenfield terminals; (3) use FID-stage, offtake-secured projects as the only base-case volume, treating announced capacity as upside; (4) fund bunkering and safety standards in the same program as vessel ordering, not after; and (5) adopt staged investment gates tied to realized capacity, offtake coverage and delivered cost, not announced capacity. The report's central policy conclusion is that the constraint on 2025-2030 green ammonia shipping is capital discipline and bunkering infrastructure, not renewable resource potential.", "body"))
    st.append(callout("Bottom line", "Resource potential is sufficient; project execution is not. A 10-25 Mt 2030 green ammonia market is credible only with a disciplined FID filter, existing-terminal buildout and parallel bunkering investment. Announced capacity should not be used as a supply forecast."))
    st.append(Spacer(1, 3 * mm))
    st.append(P("Key indicators at a glance", "h2"))
    rows = [
        ["Global ammonia production, 2024", "190 Mt", "IEA, GHR-2026 [S1]"],
        ["H2 used in ammonia, 2025", "about 34 Mt", "IEA, GHR-2026 [S1]"],
        ["Low-emissions H2 production, 2025", "about 1 Mt (+20%)", "IEA, GHR-2026 [S1]"],
        ["Low-emissions H2 announced by 2030", "27 Mt (down from 37 Mt in GHR-2025)", "IEA, GHR-2026 and GHR-2025 [S1][S2]"],
        ["Low-emissions H2 with FID/operating by 2030", "about 4 Mt (GHR-2025 assessment)", "IEA, GHR-2025 [S2]"],
        ["Green ammonia announced by 2030 (AEA, Aug 2024)", "89.1 Mt, against 2.5 Mt in FID", "UNFCCC compiling AEA data [S16]"],
        ["Renewable ammonia announced by 2030 (IRENA/AEA, 2022)", "15 Mt across 54 projects; 71 Mt before 2040", "IRENA and AEA (2022) [S4]"],
        ["Ammonia traded internationally", "18-20 Mtpa", "IRENA/WTO (2024); IRENA (2024) [S5][S6]"],
        ["Ammonia terminals in operation / planned", "about 170 / about 120 new", "IEA, GHR-2025 [S2]"],
        ["2030 base-case green ammonia market (this report)", "about 13 Mt (range 5-25 Mt)", "Author estimate from stated scenarios"],
        ["Base-case 2030 levelized cost (this report)", "about USD 730/t (range 420-1,350)", "Author estimate; sensitivity in Section 6"],
    ]
    st.append(make_table(["Indicator", "Value", "Source / status"], rows, [62 * mm, 58 * mm, 52 * mm], font=7.8))
    st.append(caption("Table 1. Key indicators. Author estimates are labelled as such; published figures are attributed to source and year."))
    st.append(PageBreak())
    return st

def section1():
    st = []
    st.append(P("1. Purpose, scope, method and boundary conditions", "h1"))
    st.append(P("1.1 Purpose", "h2"))
    st.append(P("The order asks for an industry research report assessing projected green ammonia output from renewable-rich regions and the logistical viability of supplying ammonia-fueled maritime fleets between 2025 and 2030. The report has four tasks: estimate production capacity while separating fully commissioned facilities from announced projects; map prospective export routes and the bunkering infrastructure they require; compare levelized fuel costs with conventional marine fuels and other alternatives; and assess supply chain resilience and infrastructure priorities.", "body"))
    st.append(P("1.2 Scope and definitions", "h2"))
    st.append(P("Green ammonia means ammonia produced from hydrogen made by electrolysis using renewable electricity, with nitrogen from air. The report uses 'low-emissions ammonia' where the source includes blue ammonia (fossil hydrogen with carbon capture) or where the source does not separate color. This distinction matters: blue ammonia can be lower-carbon than gray ammonia but is not renewable, and its cost and policy support differ. Commissioned or operating capacity means facilities with verified production or completion; FID-stage means final investment decision has been taken but the plant is not producing; announced means a corporate or government announcement without a financing decision. Announced capacity is not supply.", "body"))
    st.append(P("1.3 Method", "h2"))
    st.append(P("The report uses document synthesis, not primary data collection. Capacity figures are aggregated from institutional trackers and project databases, with each figure tied to the source's reference date. Geographic feasibility uses great-circle distances between named port coordinates, which are a screening metric, not a voyage charter distance. Cost modelling is a transparent, parameterized model with stated boundary conditions and sensitivity cases; it is an estimate, not a quote or a bankable project appraisal. Route economics apply a routing factor, assumed service speed, vessel day cost, cargo size and port days, all of which are labelled assumptions.", "body"))
    st.append(P("1.4 Boundary conditions and what the report does not do", "h2"))
    for t in [
        "The analysis horizon is 2025-2030 for forward estimates, with 2024 as the last full-year baseline for production and trade. The report date is 6 December 2026; some 2025-2026 milestones are used to test whether announced capacity is materializing.",
        "The report does not appraise individual projects, assess grid or water rights, model vessel design, or provide regulatory or legal advice. Port coordinates are approximate port-adjacent points, and distances are great-circle, not actual shipping lanes.",
        "Cost estimates depend on electricity price, electrolyser capital cost, load factor, conversion efficiency and synthesis cost. The report presents ranges and sensitivity cases rather than a single forecast. All cost outputs are estimates.",
        "The report does not model vessel charter markets, freight rates as traded, insurance, cargo insurance, or the cost of ammonia compliance with flag-state and port-state rules. These are first-order uncertainties that a full investment case would require.",
    ]:
        st.append(B(t))
    st.append(P("1.5 Evidence standards", "h2"))
    st.append(P("Sources are institutional or official publications, standards-body and regulatory texts, peer-reviewed or reputable industry data, and company or trade-press announcements used for dated milestones. Every figure carries a source and year in the text and a register entry in Section 10. Where a figure is an author estimate derived from stated inputs, it is labelled 'author estimate'. No paywalled, pirated or non-public material is used. Where sources conflict, the report states the range and the reason rather than choosing a convenient point.", "body"))
    st.append(PageBreak())
    return st

def section2():
    st = []
    st.append(P("2. Market baseline: ammonia as an industrial and shipping fuel", "h1"))
    st.append(P("2.1 Ammonia today", "h2"))
    st.append(P("Global ammonia production was about 190 Mt in 2024, with the Middle East responsible for about 11%; ammonia production required around 34 Mt of hydrogen in 2025, and most ammonia is used to make fertiliser [S1]. Methanol production corresponded to about 16 Mt of hydrogen demand in 2025. Together, ammonia and methanol account for about half of global hydrogen demand. Only about 1 Mt of low-emissions hydrogen was produced in 2025, up about 20% year on year, and that production is concentrated in a small number of projects [S1].", "body"))
    st.append(P("Ammonia is an attractive shipping fuel on paper: it has a high energy density per unit volume relative to other carbon-free fuels, it is already produced and traded at industrial scale, and existing tankers and terminals handle it. Its drawbacks are equally real: it is toxic, requires safety systems and handling procedures distinct from fossil fuels, has a lower volumetric energy density than many conventional fuels, and needs new engine, bunkering and crew-competency arrangements. The fuel's attractiveness therefore depends as much on infrastructure and regulation as on chemistry.", "body"))
    st.append(P("2.2 Trade and terminal infrastructure", "h2"))
    st.append(P("International ammonia trade is about 18-20 Mtpa, small relative to 190 Mt of production but large enough to support a specialized tanker fleet and a network of terminals [S5][S6]. IEA's 2025 review reports about 170 ammonia terminals in operation and about 120 new terminal and port projects planned by the end of the decade, with ports already handling ammonia in almost 60 countries [S2]. IRENA and WTO note that electrolyser deployment was only about 2.1 GW per year at the time of writing, a useful indicator of how slowly the underlying equipment base is growing [S5].", "body"))
    st.append(P("2.3 Why shipping is the demand driver in focus", "h2"))
    st.append(P("The 2023 IMO GHG Strategy adopts a common ambition of net-zero GHG emissions from international shipping by or around 2050, a 40% reduction in carbon intensity per unit of transport work by 2030 against 2008, at least 5% (striving for 10%) of energy from zero- or near-zero-GHG fuels by 2030, and indicative absolute reductions of at least 20% (striving for 30%) by 2030 and 70% (striving for 80%) by 2040 [S8]. In April 2025, MEPC 83 approved the draft Net-Zero Framework, a global fuel-intensity standard combined with an economic measure, covering ships over 5,000 GT that emit about 85% of international shipping CO2; the amendments were expected to be adopted in October 2025 and to enter into force in 2027, with the first compliance year in 2028 [S9][S10].", "body"))
    st.append(P("The EU adds two overlapping instruments. FuelEU Maritime sets well-to-wake GHG intensity limits from a 2020 reference of 91.16 gCO2eq/MJ, tightening by 2% in 2025, 6% in 2030, 14.5% in 2035, 31% in 2040, 62% in 2045 and 80% in 2050 [S11]. The EU ETS covers shipping emissions from 2024, with surrender obligations of 40% for 2024 emissions, 70% for 2025 and 100% for 2026, covering 100% of EU-to-EU and port emissions and 50% of emissions on international voyages to or from an EU port [S12].", "body"))
    rows = [
        ["IMO 2023 GHG Strategy", "Global, all international shipping", "Net-zero by or around 2050; 40% carbon-intensity cut by 2030; 5% (striving 10%) zero/near-zero fuel share by 2030; 20% (striving 30%) absolute cut by 2030; 70% (striving 80%) by 2040 [S8]"],
        ["IMO Net-Zero Framework", "Ships over 5,000 GT, about 85% of shipping CO2", "Global fuel-intensity standard plus economic measure; draft approved April 2025; adoption October 2025; entry into force 2027; first compliance year 2028 [S9][S10]"],
        ["FuelEU Maritime", "Ships over 5,000 GT calling at EU ports", "Well-to-wake intensity limits from 91.16 gCO2eq/MJ; -2% 2025, -6% 2030, -14.5% 2035, -31% 2040, -62% 2045, -80% 2050 [S11]"],
        ["EU ETS maritime", "Ships over 5,000 GT at EU ports and EU voyages", "From 2024; 40% / 70% / 100% surrender for 2024 / 2025 / 2026; 100% EU-to-EU and port emissions, 50% international voyages [S12]"],
    ]
    st.append(make_table(["Instrument", "Scope", "Relevant requirement or timeline"], rows, [38 * mm, 42 * mm, 92 * mm], font=7.6))
    st.append(caption("Table 2. Regulatory drivers affecting green ammonia fuel choice. The IMO and EU instruments create both a compliance cost for high-intensity fuels and a reward for near-zero intensity fuels."))
    st.append(P("2.4 Implications for the 2025-2030 window", "h2"))
    st.append(P("For 2025-2030, the regulatory signal is strong but implementation is uneven. The IMO framework's first compliance year is 2028, so the near-term window is dominated by certification, bunkering agreements and vessel ordering rather than by full price signals. EU instruments bite earlier for EU-linked trade, which makes EU-bound ammonia strategically different from ammonia sold into other basins. The practical consequence is a two-speed market: early green ammonia will be sold into regulated EU or Japan-linked offtakes, while non-regulated trade will wait for cost parity or for a carbon price.", "body"))
    st.append(PageBreak())
    return st

def section3():
    st = []
    st.append(P("3. Production capacity: commissioned, FID-stage and announced projects, 2025-2030", "h1"))
    st.append(P("3.1 The announcement gap", "h2"))
    st.append(P("The defining feature of the 2025-2030 market is the gap between announcements and commissioned capacity. IRENA and the Ammonia Energy Association reported 15 Mt of announced renewable ammonia capacity by 2030 across 54 projects and a further 71 Mt before 2040, while total production in 2021 was under 0.2 Mt [S4]. The Ammonia Energy Association's August 2024 tracking showed 372.5 Mt across 428 projects, with 89.1 Mt of green ammonia expected by 2030, but only 2.5 Mt at FID - 2.8% of the pipeline - and about 67.6 ktpa of operational electrolysis-based low-emission ammonia [S16].", "body"))
    st.append(P("IEA's assessments tell the same story from a different angle. Global low-emissions hydrogen production reached almost 1 Mt in 2025, up 20%; the announced pipeline for 2030 was 37 Mt in the 2025 review, down from 49 Mt in the 2024 review, and had fallen to 27 Mt by the 2026 assessment [S1][S2][S3]. Only about 4 Mt by 2030 was at FID or under construction in the 2025 assessment, and the IEA's project-probability assessment classified more than two-thirds of announced electrolysis capacity as low potential or uncertain to be operational by 2030 [S2]. The IEA also reported about 440 GW of announced electrolyser capacity by 2030, with Europe the largest share (more than 25%), followed by Latin America (close to 20%) and Australia (15%) [S2].", "body"))
    rows = [
        ["Operating / commissioned", "About 0.1 Mtpa electrolysis-based low-emission ammonia (2024); global low-emissions H2 about 1 Mt in 2025", "IEA GHR-2026 [S1]; AEA data compiled by UNFCCC [S16]"],
        ["FID / under construction", "About 4 Mtpa low-emissions H2 by 2030 (2025 assessment); 2.5 Mt of the 89.1 Mt green ammonia pipeline at FID (Aug 2024)", "IEA GHR-2025 [S2]; AEA data [S16]"],
        ["Announced, no FID", "27 Mt low-emissions H2 by 2030 (2026 assessment); 89.1 Mt green ammonia by 2030 (AEA, Aug 2024); 15 Mt by 2030 across 54 projects (IRENA/AEA, 2022)", "IEA GHR-2026 [S1]; UNFCCC/AEA [S16]; IRENA/AEA [S4]"],
        ["Announced pipeline beyond 2030", "71 Mt renewable ammonia before 2040; 372.5 Mt total across 428 projects (Aug 2024)", "IRENA/AEA [S4]; AEA data [S16]"],
    ]
    st.append(make_table(["Status", "Indicative volume", "Source and reference date"], rows, [38 * mm, 72 * mm, 62 * mm], font=7.6))
    st.append(caption("Table 3. Capacity status is not interchangeable. The gap between the announced and FID columns is the central risk in every 2025-2030 forecast."))
    st.append(P("3.2 What the numbers can and cannot support", "h2"))
    st.append(P("The published figures are not directly additive. IEA's 27 Mt is low-emissions hydrogen measured in H2-equivalent; the AEA's 89.1 Mt is green ammonia measured in ammonia; IRENA's 15 Mt is announced renewable ammonia capacity by 2030. Converting between them requires an ammonia-to-hydrogen mass ratio of about 5.67 (17 g NH3 per 3 g H2) and an assumption about what share of announced hydrogen is dedicated to ammonia rather than co-located or multi-product. This report therefore uses each source's own unit and does not sum them into a single 'global pipeline' number. Where a synthesis is needed, it presents ranges and labels the conversion as an assumption.", "body"))
    st.append(P("3.3 Named late-stage projects", "h2"))
    rows = [
        ["NEOM Green Hydrogen, Saudi Arabia", "2.2 GW electrolyser; 1.2 Mtpa NH3 target", "Under construction; binding 30-year offtake to Air Products for 1.2 Mtpa; targeted operation 2027", "IEA GHR-2025/2026 [S1][S2]"],
        ["Yanbu Green Hydrogen Hub, Saudi Arabia", "4 GW planned electrolyser", "Front-end engineering design; larger than NEOM", "IEA GHR-2026 [S1]"],
        ["AM Green Ammonia, Kakinada, India", "0.5 Mtpa NH3 (90 ktpa H2)", "Binding long-term offtake; production targeted 2028", "IEA GHR-2026 [S1]"],
        ["Hive Coega, South Africa", "1 Mtpa target by 2029", "SA-H2 Fund allocation; project development", "IEA GHR-2025 [S2]"],
        ["Prieska, South Africa", "0.5 Mtpa low-emission ammonia by 2030", "IDC-KfW grant; early-stage", "IEA GHR-2025 [S2]"],
        ["ATOME La Villeta, Paraguay", "0.26 Mtpa calcium ammonium nitrate", "Non-binding offtake to Yara; targeted 2027", "IEA GHR-2025 [S2]"],
        ["ACME Odisha, India", "Up to 0.4 Mtpa NH3 for power from 2028", "Non-binding offtake with IHI", "IEA GHR-2025 [S2]"],
        ["Fertiglobe Egypt Green Hydrogen", "Project-scale; 20-year offtake", "Part of volume allocated to the Netherlands via H2Global", "IEA GHR-2025 [S2]"],
        ["CEEC Songyuan, China", "Phase 1 of a large integrated green H2/NH3/methanol project", "Phase 1 operational 16 December 2025; first commercial green ammonia STS bunkering at Zhoushan in October 2026", "IEA GHR-2026 [S1]; FuelCellChina [S15]"],
        ["Gladstone H2-hub, Australia", "Export-oriented ammonia project", "Long-term non-binding offtake with East-West Power and MHI; exports expected by 2027", "IEA GHR-2025 [S2]"],
    ]
    st.append(make_table(["Project / location", "Scale", "Status and offtake", "Source"], rows, [40 * mm, 36 * mm, 62 * mm, 34 * mm], font=7.2))
    st.append(caption("Table 4. Named late-stage projects. These are examples, not a complete census; capacities are as reported by the source and may be targets rather than committed output."))
    st.append(P("3.4 Regional allocation and the 2030 range", "h2"))
    st.append(P("The tables below are author estimates that allocate published global aggregates to regions. They are not project-level forecasts and should be read as a screening tool. The regional split is informed by the IEA's observation that Europe, Latin America and Australia account for large shares of announced electrolyser capacity, and by the concentration of late-stage projects in the Middle East, Africa and Asia [S1][S2].", "body"))
    rows = [
        ["Middle East", "0.0", "2.5", "11.0", "NEOM 1.2 Mt; Yanbu 4 GW; strong solar and existing export infrastructure"],
        ["Africa", "0.0", "1.0", "12.0", "Hive Coega 1 Mt; Prieska 0.5 Mt; Hyphen Namibia; permit and finance risk"],
        ["Asia Pacific", "0.1", "1.0", "15.0", "AM Green 0.5 Mt; ACME up to 0.4 Mt; Songyuan phase 1; large domestic demand"],
        ["Latin America", "0.0", "0.2", "6.0", "ATOME 0.26 Mt CaNH4; Chile and Brazil pipelines"],
        ["Europe", "0.0", "0.3", "7.0", "Many small/medium projects; high electricity cost; DRI anchor loads"],
        ["North America", "0.0", "0.2", "5.0", "US Gulf and Canada; blue ammonia dominates near-term"],
        ["Rest of world", "0.0", "0.0", "2.0", "Residual; low confidence"],
    ]
    st.append(make_table(["Region", "Commissioned low-emission NH3, 2024 (Mtpa)", "FID-stage NH3, 2030 (Mtpa, estimate)", "Total announced NH3, 2030 (Mtpa, estimate)", "Comment"], rows, [28 * mm, 30 * mm, 32 * mm, 34 * mm, 48 * mm], font=7.2))
    st.append(caption("Table 5. Regional allocation of published global aggregates. The commissioned column uses the order-of-magnitude figure from [S16]; the FID and total columns are author estimates allocated to regions and do not sum exactly to the global totals because of double counting and unit differences. Treat as screening estimates only."))
    st.append(P("For 2030, this report uses three commissioning scenarios applied to the 89.1 Mt green ammonia announced by 2030 [S16]: a low case of 5% realized (about 4.5 Mt), a base case of 15% realized (about 13.4 Mt) and a high case of 30% realized (about 26.7 Mt). These are not forecasts of project performance; they are a way to express the observed spread between announcement and FID. The base case is close to IRENA's 15 Mt by 2030 [S4], which lends it some independent support. The low case reflects the IEA's finding that most announced capacity is low potential [S2].", "body"))
    rows = [
        ["Low", "5%", "about 4.5", "About 2.4% of 2024 ammonia production"],
        ["Base", "15%", "about 13.4", "About 7% of 2024 ammonia production"],
        ["High", "30%", "about 26.7", "About 14% of 2024 ammonia production"],
    ]
    st.append(make_table(["Scenario", "Share of 89.1 Mt announced realized", "2030 green ammonia, Mt (estimate)", "Share of 190 Mt 2024 production"], rows, [30 * mm, 55 * mm, 50 * mm, 45 * mm], font=8.0))
    st.append(caption("Table 6. 2030 scenario range. Author estimate, derived from the AEA pipeline in [S16] and realized-share assumptions. It is a scenario, not a prediction."))
    st.append(P("3.5 Implications for shipping", "h2"))
    st.append(P("At the base case, 13 Mt of green ammonia by 2030 is small relative to 190 Mt of total ammonia and to 18-20 Mt of existing ammonia trade [S5][S6]. It can support a meaningful early fuel market only if a large share is dedicated to shipping rather than fertiliser, and only if export terminals and bunkering are available. At the low case, green ammonia is a niche fuel for short-sea and regulated routes. At the high case, it becomes a material trade commodity, but the FID-stage evidence suggests the high case is unlikely without a step change in project finance and offtake contracting. The practical conclusion is that shipping companies should plan for a thin, fragmented market in 2025-2027 and a more consequential market from 2028, when the first large projects reach commercial operation.", "body"))
    st.append(PageBreak())
    return st