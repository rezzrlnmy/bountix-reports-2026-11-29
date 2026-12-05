"""Front matter, executive summary, sections 1 and 2."""
from common import P, B, caption, data_table, Title, Subtitle, H1, H2, Body, Small, Spacer
from reportlab.platypus import PageBreak, Spacer

F = []

F.append(P("Smart-city infrastructure deployment in mid-sized cities", Title))
F.append(P("Deployment patterns, governance models and funding routes in northwestern and southern Europe", Subtitle))
F.append(P(
    "A comparative case-study report on eight municipalities, based on 17 public documents retrieved "
    "in December 2026. The report distinguishes documented deployments from analyst interpretation and "
    "labels every estimate as such.", Small))

F.append(Spacer(1, 6))
F.append(data_table([
    ["Item", "Detail"],
    ["Brief reference", "cmx4h6bg0021ykc2p8zmek1pu (research report, junior level)"],
    ["Municipalities profiled", "8: Rotterdam, Utrecht, Eindhoven, Malmö, Bologna, Zaragoza, Seville, Porto"],
    ["Regions", "Northwestern Europe (Netherlands, Sweden); Southern Europe (Italy, Spain, Portugal)"],
    ["Sources", "17 public documents: municipal and EU official documents, one peer-reviewed article, "
                "utility and technology-provider reporting, regional development programmes"],
    ["Evidence rule", "Every figure is attributed to a named source. Analytical judgements are identified "
                      "as analyst assessment. Estimates are labelled 'estimate'."],
    ["Structure", "Executive summary, seven analytical sections, city-profile appendix, bibliography"],
    ["Date", "3 December 2026"],
], [4.0 * 28.35, 13.1 * 28.35]))
F.append(Spacer(1, 4))

F.append(P("Executive summary", H1))
F.append(P(
    "Mid-sized European cities are not waiting for megacity-level budgets before adopting smart-city "
    "technology. Across the eight municipalities profiled here, deployment has moved from isolated "
    "demonstrations towards named platforms, standards-based data models and, in a few cases, contractual "
    "obligations placed on private infrastructure.", Body))
F.append(P(
    "The comparison suggests three patterns rather than two regional ones. First, the binding constraint is "
    "rarely sensing hardware; it is data governance and the authority to operate a shared platform. Utrecht's "
    "open data platform, Bologna's data lake and Rotterdam's Open Urban Platform all present integration and "
    "stewardship as the harder problem than installation. Second, governance models cluster into three forms: "
    "city-led platforms with an explicit multi-stakeholder board (Rotterdam); public-private contracts in which "
    "an incumbent utility holds structural leverage (Malmö); and externally funded demonstration programmes "
    "that are later absorbed into municipal strategy (Utrecht and Bologna under EU research funding; Zaragoza, "
    "whose 2024-2030 ZityVerse strategy carries a published budget of EUR 70 million).", Body))
F.append(P(
    "Third, the southern cases are more visibly project- and procurement-driven. Zaragoza's connected 5G bus, "
    "Seville's NB-IoT metering roll-out and Porto's water-system digital twin each rest on a discrete asset, "
    "contract or funding stream, while the northern cases more often describe cross-domain platforms. This is a "
    "difference in emphasis and financing path, not in ambition, and the report is careful not to read it as one.", Body))
F.append(P(
    "Four cross-cutting conclusions follow. Data-platform maturity is a better predictor of visible service "
    "delivery than sensor count. Incumbent utility positions are the strongest single determinant of who controls "
    "urban data, and the Malmö case shows how quickly that position becomes a planning precondition. Published "
    "investment totals are scarce: only Zaragoza states an envelope, which limits comparative cost analysis. "
    "Finally, community engagement is documented far more often as procedure than as demonstrated power-sharing.", Body))

F.append(PageBreak())
F.append(P("1. Introduction, scope and method", H1))

F.append(P("1.1 Why mid-sized cities", H2))
F.append(P(
    "The smart-city literature is written largely about megacities, where capital, procurement scale and "
    "technical staff make large integrated deployments tractable. OECD and UN-Habitat (2022) treat intermediary "
    "cities as a distinct policy category instead. Their review notes that such cities face persistent constraints "
    "in data, financing, governance and administrative capacity, and that they are increasingly significant "
    "sources of emissions rather than passive consumers of others' infrastructure [17]. That framing matters for this "
    "report: a mid-sized municipality is not a smaller version of a capital, and its deployment logic is shaped "
    "by what it can staff, procure and sustain.", Body))

F.append(P("1.2 City selection", H2))
F.append(P(
    "Eight municipalities were selected: Rotterdam, Utrecht and Eindhoven in the Netherlands; Malmö in Sweden; "
    "Bologna in Italy; Zaragoza and Seville in Spain; and Porto in Portugal. This gives four northwestern and "
    "four southern cases across five countries, with at least one city per country group carrying a documented "
    "platform, a documented sector project and a documented governance arrangement. Selection required at least "
    "one verifiable, publicly documented deployment in one of the four technology areas named in the brief "
    "(IoT sensing, intelligent transport, digital civic services, energy management) and an identifiable funding "
    "or governance route. Cities for which only promotional material was available were excluded.", Body))

F.append(P("1.3 Method and evidence rules", H2))
F.append(P(
    "This is desk research. Sources were retrieved in December 2026 and fall into four classes: (i) municipal and "
    "EU official documents, including strategy papers, project deliverables and EU project records; (ii) "
    "peer-reviewed research; (iii) reporting by utilities, technology providers and development agencies, used "
    "principally for deployment facts and contract structures; and (iv) regional or municipal programme "
    "documentation describing partnerships and timelines. Each factual claim is attributed to a numbered source "
    "in the bibliography. Where a source is advocacy or vendor material, that is stated at the point of use.", Body))
F.append(P(
    "Three rules were applied. No figure is presented without a source. Where sources disagree, both are reported. "
    "Where the public record describes an intention, the report says 'planned' or 'target' rather than "
    "'deployed'. No primary interviews, no statistical modelling and no cost-benefit estimates were undertaken, so "
    "the report makes no claim about return on investment.", Body))

F.append(P("1.4 Structure", H2))
F.append(PageBreak())
F.append(P("2. Selection and comparative framework", H1))

F.append(P("2.1 The eight cases", H2))
F.append(P(
    "Table 1 is a descriptive snapshot, not a scoring exercise. It records what each city has demonstrably done, "
    "the governance form that surrounds it and the main economic route by which it was funded or delivered. "
    "Entries are deliberately uneven in detail because source availability is uneven; the appendix states what "
    "is and is not documented for each city.", Body))

F.append(data_table([
    ["City", "Country / region", "Documented deployment", "Governance form", "Funding or economic route"],
    ["Rotterdam", "Netherlands / NW",
     "Open Urban Platform and 3D city twin; 14 smart lampposts installed in the Heart of South from October 2019, remotely monitored, with energy data fed into the 3D model",
     "City-led platform with a multi-stakeholder governance board including municipal, private, academic, chamber and citizen representatives",
     "Municipal programme with private partners; regional and EU research project lineage (RUGGEDISED)"],
    ["Utrecht", "Netherlands / NW",
     "Open urban data platform used for district transformation in Kanaleneiland-Zuid; citywide bidirectional vehicle-to-grid ecosystem; LoRa-based e-mobility monitoring",
     "Municipal initiative with grid operator and network-operator partners; EU lighthouse project",
     "EU research funding plus municipal and utility co-investment"],
    ["Eindhoven", "Netherlands / NW",
     "Digital City Program using digital twins and virtual reality for planning, with International Hub XL (Eindhoven) and Brainport Smart District (Helmond) as showcases",
     "Quadruple-helix innovation partnership: two municipalities, university, regional development agency and a research institute",
     "Regional innovation partnership; separate national semiconductor and digital-infrastructure investment programme"],
    ["Malmö", "Sweden / NW",
     "Smart district heating platform in Hyllie, using building thermal mass as storage and predictive load control; district extended beyond the demonstration",
     "Climate contract among the city, the district heating incumbent and the water utility, with planning consultation embedded in building permits",
     "Municipal and private infrastructure ownership; Swedish Energy Agency demonstration funding"],
    ["Bologna", "Italy / S",
     "City digital twin with a data lake; use cases for tram routing and building-stock energy analysis; open data marketplace since September 2020",
     "Municipal initiative with a designated community manager and an open, transparent data governance stance",
     "EU research funding for the twin platform; municipal procurement for the data marketplace"],
    ["Zaragoza", "Spain / S",
     "ZityVerse strategy 2024-2030 covering data and AI, user efficiency and cybersecurity, the physical city and governance; sensor data lake, API catalogue and IDEZAR platform",
     "Central municipal digital transformation function with a published strategy, targets and annual evaluation criteria",
     "Municipal budget envelope of EUR 70 million; EU mission participation; recovery and transport-funding streams for demonstrator projects"],
    ["Seville", "Spain / S",
     "Central smart-city platform for multiple public-service data streams; NB-IoT metering with a four-year rollout and AI-assisted leak detection; pilots across parking, irrigation, waste, energy and air quality",
     "Municipal platform ownership with a technology partner; water utility operates metering infrastructure",
     "EU funding for platform integration; utility investment and a multi-year metering contract"],
    ["Porto", "Portugal / S",
     "Urban data platform with telemetry and KPI functions; water-system digital twin using 22 data-source types with multi-day forecasting; energy twin for building and street-lighting demand",
     "Municipal and utility partnership; EU project coordination with research and utility partners",
     "EU and national research funding; utility investment in water-system digitalisation"],
], [1.7 * 28.35, 2.05 * 28.35, 5.55 * 28.35, 4.15 * 28.35, 4.55 * 28.35]))
F.append(caption(
    "Table 1. Selection snapshot of the eight municipalities. 'Documented' means the deployment appears in a "
    "publicly retrievable source; it does not imply city-wide coverage or sustained operation after the "
    "documented period. Sources: [1]-[17], as cited in the text and bibliography."))

F.append(P("2.2 Comparative dimensions", H2))
F.append(P(
    "Three dimensions structure the analysis. The first is technological integration level: standalone "
    "demonstration, shared platform, or simulation and twin. The second is governance form: city authority, "
    "public-private contract with an incumbent utility, or project consortium. The third is financing route: "
    "municipal budget, EU or recovery funding, and private or utility investment. These dimensions are not "
    "independent. A city with a platform-level data strategy tends to need a governance form that can allocate "
    "across departments, and that in turn tends to require a multi-year budget line rather than a project grant. "
    "Testing that expectation against the cases is the analytical purpose of Sections 3 to 6.", Body))
