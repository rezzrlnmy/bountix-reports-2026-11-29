"""Sections 3-5: technology, governance and funding, engagement."""
from common import P, B, caption, data_table, H1, H2, H3, Body, Small, Spacer
from reportlab.platypus import PageBreak, Spacer

F = []

F.append(PageBreak())
F.append(P("3. Technological deployment patterns", H1))

F.append(P("3.1 Data platforms, twins and the integration problem", H2))
F.append(P(
    "The most consistent finding is that the differentiating investment is not sensing but integration. "
    "Rotterdam began exploring an Open Urban Platform in 2018 with the ambition of becoming a 'digital example "
    "city' by 2025; the first smart lampposts were installed in the Heart of South in October 2019, remotely "
    "controlled, with their energy data fed into the 3D city model [1]. By 2025 the programme had moved from "
    "pilots towards what its lead manager describes as an ecosystem of applications in which outputs are shared "
    "across services rather than delivered as isolated schemes, supported by a governance board with municipal, "
    "private, academic, chamber and citizen representatives [2].", Body))
F.append(P(
    "Utrecht's route runs through district transformation and energy infrastructure. A district-wide platform "
    "with open data was used to re-plan Kanaleneiland-Zuid towards a near-zero-energy district, and the municipality "
    "with LomboXnet and Stedin is investing in a citywide bidirectional vehicle-to-grid ecosystem linking electric "
    "vehicles, charging and grid management [3][4]. The demonstrable contribution is therefore not a single sensor "
    "network but an interoperability layer that lets energy, mobility and building data meet.", Body))
F.append(P(
    "Bologna is building a city digital twin around a data lake, with use cases framed around transport (optimising "
    "a tram route) and energy (analysing the building stock) [6]. Its stated design principle is openness: "
    "academics, developers and citizens should be able to see where data comes from, and the platform is intended "
    "to support reuse across administrations. Zaragoza's ZityVerse strategy (2024-2030) is the most explicitly "
    "institutionalised of the eight: a central digital transformation function, a sensor data lake, an API catalogue "
    "and the IDEZAR platform, organised under four pillars including user efficiency and cybersecurity [8]. "
    "Importantly, the strategy also lists digital twins, mixed reality and tokenised services as goals for the "
    "period; these are forward-looking elements, not evidence of completed deployment, and the report treats them "
    "as such.", Body))
F.append(P(
    "Porto shows the same split between water and energy. An urban data platform supports telemetry, KPI reporting "
    "and monitoring in social housing, with energy audits used to calibrate a 3D energy model for planning [13]. "
    "Separately, the water utility's digital twin integrates data from 22 source types, forecasts system performance "
    "up to three days ahead and simulates pipe breaks or valve closures [14]. Seville has converged on a central "
    "platform that unifies data from several public services, with EUR 19 million in EU funding cited for the "
    "integration work, and has extended it through pilots in parking, irrigation, waste, energy and air quality [12].", Body))

F.append(P("3.2 Intelligent transport", H2))
F.append(P(
    "Transport is the area where southern cases show the most concrete, asset-level delivery. Zaragoza's Digizity "
    "project built a 12-metre electric Irizar ie tram bus, up to 74 passengers, tested on line 40 with 5G and "
    "Wi-Fi 6 connectivity, as part of a larger effort that had tested more than 50 products, systems and "
    "subsystems; the project sits within Spain's Sustainable Automotive Technology Plan and EU recovery funding [9]. "
    "A technology centre reported that passenger commissioning began in a later phase [10].", Body))
F.append(P(
    "Utrecht's mobility work is less vehicle-specific and more systemic: shared bidirectional electric vehicles "
    "integrated with charging and grid management, and monitoring that distinguishes use from misuse of charging "
    "infrastructure [3]. Eindhoven's Digital City Program uses digital twins and virtual reality as planning "
    "decision support, with showcases including International Hub XL in Eindhoven and Brainport Smart District in "
    "Helmond, and is explicitly structured as a partnership rather than a municipal project [5].", Body))

F.append(P("3.3 Energy and water systems", H2))
F.append(P(
    "Utility systems dominate the energy evidence. In Malmö, a smart district heating platform in Hyllie manages "
    "heat loads using building thermal mass as storage and predictive control, and has been scaled across Malmö "
    "and used as a benchmark for heat-distribution smart grids [16]. Peer-reviewed analysis of the same case shows "
    "that the platform's main function was load flexibility and that the arrangement gave the energy incumbent a "
    "structural role in municipal planning, including consultation before building permits were approved [15]. "
    "Porto pairs a building and street-lighting energy twin with a water twin, while Seville's metering programme "
    "uses NB-IoT to report consumption hourly, detect anomalies and support leak management, with a target of "
    "reducing consumption to 90 litres per person per day and annual savings of around 20 percent [11].", Body))

F.append(PageBreak())
F.append(P("3.4 What the inventory shows", H2))
F.append(data_table([
    ["Technology area", "Cities with documented deployment", "Characteristic maturity", "Principal evidence"],
    ["Shared data platform / digital twin",
     "Rotterdam, Utrecht, Bologna, Zaragoza, Porto, Seville",
     "Integration and stewardship described as the main difficulty; twins used mainly for planning, forecasting and simulation",
     "[1][2][3][6][8][13][14]"],
    ["Intelligent transport",
     "Zaragoza, Utrecht, Eindhoven",
     "Project-anchored: single vehicles or districts, with scaling claims outlasting published documentation",
     "[5][9][10]"],
    ["Energy and water utility systems",
     "Malmö, Porto, Seville, Utrecht",
     "Incumbent utility owns the asset; the smart layer is a control and forecasting overlay",
     "[3][11][13][14][15][16]"],
    ["Digital civic services and open data",
     "Bologna, Zaragoza, Rotterdam",
     "Stated as policy pillars; operational openness varies and is rarely audited",
     "[1][2][6][8]"],
], [3.0 * 28.35, 4.0 * 28.35, 5.9 * 28.35, 3.6 * 28.35]))
F.append(caption(
    "Table 2. Technology deployment inventory by area. 'Documented deployment' means the activity appears in a "
    "publicly retrievable source; it is not a measure of city-wide coverage."))

F.append(PageBreak())
F.append(P("4. Governance and funding models", H1))

F.append(P("4.1 Four governance forms", H2))
F.append(P(
    "The cases do not separate cleanly into 'northern' and 'southern' models. They separate into four forms, and "
    "cities can move between them over time.", Body))
F.append(P(
    "The first is city-led platform governance with an explicit multi-stakeholder board. Rotterdam's digital twin "
    "work is described as run through a governance board with representatives from the municipality, private "
    "partners, academia, the Chamber of Commerce and citizens, with private partners including an automotive "
    "manufacturer, a housing organisation and the emergency response organisation [2]. This form buys legitimacy "
    "and capacity, but it also creates a standing negotiating forum that can slow decisions.", Body))
F.append(P(
    "The second is a public-private contract in which an incumbent utility holds structural leverage. In Malmö, "
    "the 2011 Climate Contract among the city, the district heating incumbent and the water utility set goals for "
    "Hyllie, and the arrangement required property developers to contact the incumbent before a building permit "
    "was approved so that buildings could be integrated into the smart grid [15][16]. The peer-reviewed analysis "
    "argues that this relocated what counted as sustainable building towards conformance with the platform's load-"
    "flexibility requirements, and that knowledge about the experiment circulated mainly within the incumbent's "
    "organisation [15]. That is a strong demonstration that governance form, not technology, determines who shapes "
    "urban outcomes.", Body))
F.append(P(
    "The third is a centralised municipal strategy function with a published budget and evaluation framework. "
    "Zaragoza places implementation with a regional ministry department responsible for digital transformation and "
    "transparency, with a EUR 70 million envelope, a 2024-2030 horizon and annual evaluation focused on "
    "relevance, pertinence, consistency, coherence, effectiveness and efficiency [8]. This form produces "
    "accountability and a clear owner; it depends heavily on the technical capacity of the central function.", Body))
F.append(P(
    "The fourth is a project consortium or innovation partnership. Bologna took part in iCity, an EU-funded project that tested open-data infrastructure and co-creation with "
    "third parties, including small firms and citizens, on top of municipal ICT networks [7]. Eindhoven's Digital City Program similarly operates as an innovation partnership among two "
    "municipalities, a university, a regional development agency and a research institute, with the explicit aim of "
    "producing replicable models [5]. These forms generate capability and networks but are time-limited by project "
    "cycles, and converting them into permanent municipal capacity is the unresolved step.", Body))

F.append(P("4.2 Funding routes and what they imply", H2))
F.append(P(
    "Four routes appear. Municipal budget lines give durability and are the only route with a published total in "
    "this set: Zaragoza's EUR 70 million [8]. EU research and demonstration funding builds capability and networks "
    "but is competitive and time-bound, as the iCity and lighthouse-project models show [7]. Recovery and "
    "transport funds can accelerate a single demonstrator: Zaragoza's bus work sits within the Sustainable "
    "Automotive Technology Plan and EU Next Generation funding [9]. Finally, utility or private investment funds "
    "infrastructure where the operator captures the value, as with district heating and water metering [11][15][16].", Body))
F.append(P(
    "The implication is that the published evidence systematically understates municipal spending, because only "
    "strategies that publish an envelope are visible in this review. Comparisons of cost per deployment across "
    "these cities would therefore be misleading, and no such comparison is offered.", Body))

F.append(PageBreak())
F.append(data_table([
    ["City", "Governance form", "Actor leverage and arrangements", "Funding route"],
    ["Rotterdam", "City-led platform with multi-stakeholder board",
     "Board includes municipal, private, academic, chamber and citizen seats; private data and expertise partners",
     "Municipal programme plus research project lineage"],
    ["Utrecht", "Municipal initiative with utility and network partners",
     "Grid and network operators participate in a citywide V2G and data ecosystem",
     "EU research funding with municipal and utility co-investment"],
    ["Eindhoven", "Quadruple-helix innovation partnership",
     "Two municipalities, university, regional agency and research institute co-design and co-fund showcases",
     "Regional innovation partnership"],
    ["Malmö", "Climate contract with incumbent utility; planning precondition",
     "Heating incumbent must be consulted before building permits; knowledge circulates largely within the firm",
     "Utility ownership plus demonstration funding"],
    ["Bologna", "Municipal initiative with community manager and open data stance",
     "Designated community manager coordinates stakeholders; data provenance intended to be visible",
     "EU research funding for the twin; municipal procurement"],
    ["Zaragoza", "Centralised municipal strategy function",
     "One ministry department owns delivery, targets and annual evaluation",
     "Municipal budget (EUR 70 million); EU mission; recovery and transport funds"],
    ["Seville", "Municipal platform with technology partner; utility operates metering",
     "Water utility owns metering infrastructure; platform provider integrates service streams",
     "EU platform funding plus utility investment and a multi-year metering contract"],
    ["Porto", "Municipal and utility partnership with EU project coordination",
     "Utility data feeds water and energy twins; research partners build models",
     "EU and national research funding plus utility investment"],
], [2.0 * 28.35, 3.6 * 28.35, 5.9 * 28.35, 5.0 * 28.35]))
F.append(caption(
    "Table 3. Governance forms and funding routes. Entries summarise the arrangement described in the cited "
    "source; they are not assessments of procurement compliance or value for money."))

F.append(PageBreak())
F.append(P("5. Community engagement and data governance", H1))
F.append(P(
    "Engagement is documented more often as a design principle than as an observed practice. The strongest "
    "evidence is at the level of platform governance: Rotterdam's board includes citizens as members [2], and "
    "its programme framing treats citizen engagement as necessary because residents are treated as owners of much "
    "of the data and as the recipients of services [1]. Bologna names a community manager whose role is to support "
    "citizen and stakeholder involvement in the twin's development, and treats transparency about data provenance "
    "as a condition of reuse [6].", Body))
F.append(P(
    "Utrecht's district work describes co-creation with residents and businesses in re-planning a neighbourhood, "
    "and Eindhoven's program states that residents play an important role in shaping Brainport Smart District [3][5]. "
    "Malmö's climate contract was built as a co-creation process with building developers, and the utility's own "
    "accounts describe most customers as positive about the arrangement [15][16]. Porto's work uses energy audits "
    "in social housing as both a technical input and a point of contact with residents [13].", Body))
F.append(P(
    "The evidentiary gap is at the other end. Seville's metering programme is described in terms of connectivity, "
    "reporting and leak detection, with no documented mechanism for customer input into data use or meter siting "
    "[11][12]. Zaragoza's strategy lists participation and co-creation among its pillars and presents a 15-minute "
    "city as already realised, but the public document does not specify engagement mechanisms or targets [8]. "
    "Where engagement is described, it is rarely tied to a decision the public could influence: a community "
    "manager, a board seat or a consultation step are procedural facts, not evidence of shared control.", Body))
