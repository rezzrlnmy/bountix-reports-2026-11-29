"""Sections 6-9, city-profile appendix and bibliography."""
from common import P, B, caption, data_table, H1, H2, H3, Body, Small, ProfileHead, ProfileMeta, Spacer
from reportlab.platypus import PageBreak, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors as _c

_REF = ParagraphStyle("RefX", parent=Small, fontSize=6.1, leading=8.0, textColor=_c.HexColor("#222222"))

F = []

F.append(PageBreak())
F.append(P("6. Cross-regional comparison", H1))
F.append(P(
    "The northern and southern groups differ in emphasis more than in kind. Northern cases more often describe a "
    "cross-domain data layer that is expected to serve several services at once: Rotterdam's platform and twin, "
    "Utrecht's open platform tied to a V2G ecosystem, and Eindhoven's planning twins [1][2][3][5]. Southern cases "
    "more often anchor deployment in a single asset or funding stream: a 5G bus [9], a metering contract [11], a "
    "water-system twin [14], or a multi-pillar strategy with a published budget [8]. This reflects procurement "
    "and finance structures as much as technological choice.", Body))
F.append(P(
    "Two differences are more substantive. First, incumbent utility leverage is more visible in the southern "
    "cases as a contract term, and in the northern cases as a structural ownership position; the Malmö analysis "
    "shows that either arrangement can produce a durable private role in municipal planning [15]. Second, "
    "public commitment is more often quantified in the south (Zaragoza's EUR 70 million) and more often described "
    "in terms of capability-building in the north, where project funding dominates. The absence of published "
    "totals elsewhere is an evidence gap, not evidence of low spending.", Body))
F.append(P(
    "A third pattern concerns sequencing. Southern cases frequently move from a funded demonstration to a wider "
    "service or to a strategy document; northern cases more often build the institutional layer first and let "
    "applications follow. Both sequences have risks. Demonstration-first can produce pilot optimism without "
    "operating capacity; platform-first can produce an expensive data layer with few services. The cases do not "
    "allow a verdict on which sequence is superior, and this report does not claim one.", Body))
F.append(P("7. Evidence, limitations and how to read this report", H1))
F.append(P(
    "This is a desk study of public documents retrieved in December 2026, with no interviews, site visits or "
    "technical audits. Several sources are advocacy or vendor material: utility and technology-provider reporting "
    "describes deployments in favourable terms, and municipal strategies present commitments as progress. The "
    "peer-reviewed source analyses governance but does not provide a technology inventory [15].", Body))
F.append(P(
    "No figure here should be used for financial modelling. The only quantified budget is Zaragoza's published "
    "EUR 70 million envelope [8]; all other cost references are funding instruments, not amounts. Population "
    "figures screened the eight cases and are not findings; they were chosen for documentation quality, so they "
    "cannot support frequency claims about European cities.", Body))

F.append(P("8. Recommendations", H1))
F.append(P(
    "For mid-sized cities planning new deployments, six recommendations follow from the comparison.", Body))
F.append(P(
    "1. Treat data governance as the first workstream, not the last. Publish what data exists, who operates it, "
    "who may use it and how long it is retained, before commissioning new sensing [1][3][6]. Cities that "
    "sequenced integration after sensing reported integration as the bottleneck.", Body))
F.append(P(
    "2. Separate the platform owner from the service owner where possible, and make the separation explicit in "
    "contracts. The Malmö case shows that a utility's control of the data layer can become a precondition for "
    "municipal planning decisions [15][16]. Procurement documents should name data stewardship responsibilities, "
    "exit rights and the right to publish.", Body))
F.append(P(
    "4. Prefer deployments that can be evaluated against a stated service outcome. Seville's metering programme "
    "is defined by measurable consumption and leak-detection objectives [11]; Zaragoza's strategy defines annual "
    "evaluation criteria [8]. Both are more useful than technology counts.", Body))
F.append(P(
    "5. Build engagement into decision points, not consultation stages. Board seats, community managers and "
    "permit consultation are meaningful only if they can change an outcome [2][6][15]. Cities should publish "
    "which decisions were influenced by public input.", Body))

F.append(P("9. Conclusion", H1))
F.append(P(
    "Mid-sized cities in northwestern and southern Europe are deploying smart infrastructure, but the pattern is "
    "less a regional divide than a set of governance arrangements shaped by who owns the data and who controls "
    "the planning process. Platform-level integration is the common aspiration; incumbency, budget durability and "
    "the conversion of projects into institutions are the varying constraints. The furthest-ahead cities are not "
    "those with the most sensors but those with a named owner, an identifiable operating model and a plan to "
    "sustain the arrangement beyond its funding cycle.", Body))
F.append(P(
    "The evidence supports claims about arrangements, not measured outcomes; a follow-up study would need budget, "
    "procurement and interview data.", Body))

F.append(P("Appendix A. City profiles", H1))
F.append(P(
    "Each profile follows one template: setting, deployment, governance and funding, engagement and evidence "
    "notes. 'Not documented' means no publicly retrievable statement was found, not that the activity is absent.", Small))
F.append(Spacer(1, 4))

_first = [True]

def profile(title, meta, blocks):
    head = [] if _first[0] else [PageBreak()]
    _first[0] = False
    return head + [KeepTogether([P(title, ProfileHead), P(meta, ProfileMeta)] + [P(b, Body) for b in blocks])]

F += profile(
    "A1. Rotterdam, Netherlands (northwestern Europe)",
    "City-proper population within the brief's band; port, service and digital-economy economy; long-standing "
    "smart-city programme.",
    ["<b>Deployment.</b> An Open Urban Platform explored from 2018 aimed at a 'digital example city' by 2025; "
     "14 smart lampposts installed in the Heart of South from October 2019, remotely monitored, with energy data "
     "fed into the 3D model [1]. By late 2025 the programme was described as an ecosystem of shared applications "
     "rather than isolated pilots [2].",
     "<b>Governance and funding.</b> A governance board with municipal, private, academic, chamber and citizen "
     "representatives; private partners include an automotive manufacturer, a housing organisation and the emergency "
     "response organisation. Funded through a municipal programme with a research-project lineage [1][2].",
     "<b>Engagement.</b> Citizen seats on the governance board; engagement framed as necessary because residents "
     "are treated as owners of much of the data [1][2].",
     "<b>Evidence notes.</b> Strong on platform design and governance; little on operating cost or service outcomes. "
     "The 2019 lamppost installation is a discrete, dated deployment."])

F += profile(
    "A2. Utrecht, Netherlands (northwestern Europe)",
    "Mid-sized university city; strong grid and mobility research base.",
    ["<b>Deployment.</b> A district platform with open data supported re-planning of Kanaleneiland-Zuid towards a "
     "near-zero-energy district, and the municipality with LomboXnet and Stedin is investing in a citywide "
     "bidirectional vehicle-to-grid ecosystem linking vehicles, charging and grid management [3].",
     "<b>Governance and funding.</b> Municipal initiative with utility and network-operator participation; EU "
     "lighthouse-project funding plus municipal and utility co-investment [3].",
     "<b>Engagement.</b> Co-creation with residents and businesses in district re-planning; the public material "
     "describes participation but does not specify decision rights [3].",
     "<b>Evidence notes.</b> The programme documentation is project-focused and dated; it does not report "
     "city-wide platform scope or operating costs."])

F += profile(
    "A3. Eindhoven, Netherlands (northwestern Europe)",
    "Mid-sized technology city in a regional innovation cluster.",
    ["<b>Deployment.</b> A Digital City Program using digital twins and virtual reality as planning decision "
     "support, with International Hub XL in Eindhoven and Brainport Smart District in Helmond as showcases [4].",
     "<b>Governance and funding.</b> Structured as an innovation partnership among two municipalities, a university, "
     "a regional development agency and a research institute, with the aim of producing replicable models and "
     "validating solutions in living labs [4].",
     "<b>Engagement.</b> The programme states that residents play an important role in developing their own living "
     "environment [4].",
     "<b>Evidence notes.</b> The review covers a regional programme rather than a single municipal deployment; "
     "deployment status of individual showcases was not verifiable from public documents."])

F += profile(
    "A4. Malmö, Sweden (northwestern Europe)",
    "Mid-sized municipality adjacent to a larger metropolitan region; strong district heating ownership.",
    ["<b>Deployment.</b> A smart district heating platform in Hyllie manages heat loads using building thermal mass "
     "as storage and predictive control, and has been scaled across Malmö and used as a benchmark for heat "
     "distribution [15][16].",
     "<b>Governance and funding.</b> A 2011 Climate Contract among the city, the heating incumbent and the water "
     "utility set district goals; the contract required developers to contact the incumbent before building permits "
     "were approved. The incumbent owns the infrastructure and received demonstration funding [15][16].",
     "<b>Engagement.</b> The contract was built as a co-creation process with building developers, and utility "
     "accounts describe most customers as positive [15][16].",
     "<b>Evidence notes.</b> Peer-reviewed analysis is the strongest governance evidence in this report, but it "
     "is critical rather than promotional and does not quantify energy savings from the platform."])

F += profile(
    "A5. Bologna, Italy (southern Europe)",
    "Mid-sized university and manufacturing city with an established open-data tradition.",
    ["<b>Deployment.</b> A city digital twin built around a data lake, with use cases for tram-route optimisation "
     "and building-stock energy analysis; the design emphasises visible data provenance and reuse [6].",
     "<b>Governance and funding.</b> A municipal initiative with a designated community manager; earlier EU "
     "research (iCity, 2012-2015) tested open-data infrastructure and co-creation with third parties on "
     "municipal networks [6][7].",
     "<b>Engagement.</b> The community manager supports citizen and stakeholder involvement; openness is treated "
     "as a condition of reuse [6].",
     "<b>Evidence notes.</b> EU project material describes the platform's architecture and intended uses; "
     "operational uptake and costs were not documented in the sources reviewed."])

F += profile(
    "A6. Zaragoza, Spain (southern Europe)",
    "Mid-sized industrial and service city; published multi-year digital strategy.",
    ["<b>Deployment.</b> The ZityVerse strategy (2024-2030) covers data and AI, user efficiency and cybersecurity, "
     "the physical city and governance, and describes a sensor data lake, an API catalogue and the IDEZAR platform "
     "[8]. Digital twins, mixed reality and tokenised services appear as goals rather than confirmed deployments.",
     "<b>Governance and funding.</b> A central municipal digital transformation function owns delivery, targets "
     "and annual evaluation; the strategy publishes a EUR 70 million envelope and evaluation criteria [8]. A "
     "separate transport demonstrator, the connected 5G bus, sits within Spain's Sustainable Automotive Technology "
     "Plan and EU recovery funding [9][10].",
     "<b>Engagement.</b> Participation and co-creation are listed as pillars and a 15-minute city is presented as "
     "already realised, but no engagement mechanism or target is specified [8].",
     "<b>Evidence notes.</b> The strategy is the clearest statement of intent and budget in the set; the bus "
     "project has documented commissioning, while the platform's operational scope is not quantified."])

F += profile(
    "A7. Seville, Spain (southern Europe)",
    "Mid-sized southern European city with a large water utility and an active IoT ecosystem.",
    ["<b>Deployment.</b> A central platform unifies data from several public services, with EUR 19 million in EU "
     "funding cited for integration; NB-IoT metering reports consumption hourly, supports anomaly detection and "
     "leak management, and targets 90 litres per person per day and around 20 percent annual savings [11][12]. "
     "Pilots extend to parking, irrigation, waste, energy and air quality [12].",
     "<b>Governance and funding.</b> Municipal platform ownership with a technology partner; the water utility "
     "operates metering infrastructure under a multi-year contract [11][12].",
     "<b>Engagement.</b> Not documented. The sources describe connectivity, reporting and leak detection rather "
     "than customer participation in data use [11][12].",
     "<b>Evidence notes.</b> Utility and provider material is detailed on technical scope and silent on governance "
     "and public involvement."])

F += profile(
    "A8. Porto, Portugal (southern Europe)",
    "Mid-sized port city with a university-led innovation ecosystem and a major water utility.",
    ["<b>Deployment.</b> An urban data platform supports telemetry, KPI reporting and monitoring in social housing, "
     "with energy audits used to calibrate a 3D energy model for planning [13]. Separately, the water utility's "
     "digital twin integrates 22 data-source types, forecasts performance up to three days ahead and simulates "
     "pipe breaks or valve closures [14].",
     "<b>Governance and funding.</b> Municipal and utility partnership with EU project coordination; research and "
     "utility partners build the models, and the utility invests in water-system digitalisation [13][14].",
     "<b>Engagement.</b> Energy audits in social housing act as both technical input and contact point with "
     "residents; broader participation is not described [13].",
     "<b>Evidence notes.</b> Project documentation covers architecture and intended use; service-level outcomes "
     "and costs are not reported."])

F.append(PageBreak())
F.append(P("Bibliography", H1))
F.append(P(
    "Sources were retrieved in December 2026. Numbered references correspond to the citations used in the text. "
    "All are public documents; no paywalled material was relied upon beyond publicly accessible versions.", Small))
F.append(Spacer(1, 4))

REFS = [
 "[1] Bagheri, S. (2021). Digital City Rotterdam: Open Urban Platform (teaching case). Rotterdam School of Management, Erasmus University. https://ecda.eur.nl/wp-content/uploads/2021/10/Urban-platform-teaching-case-final_.pdf",
 "[2] RSM Discovery (2025, 19 December). Reimagining the digital city: Rotterdam's digital twin is a human-centred future. Rotterdam School of Management. https://www.rsm.nl/discovery/2025/reimagining-the-digital-city/",
 "[3] IRIS Smart Cities (2020). Smart City folder: IRIS Utrecht (project document). https://iris-utrecht.nl/wp-content/uploads/sites/312/2020/06/Smart-City-folder-IRIS-Utrecht.pdf",
 "[4] IRIS Smart Cities (2020). Launch of T.t.4 activities on city innovation platform and information services: Utrecht (Deliverable 5.6, Horizon 2020 grant 774199). https://irissmartcities.eu/wp-content/uploads/2022/01/d5.6_launch_of_t.t.4_activities_on_city_innovation_platform_and_information_services_utrecht.pdf",
 "[5] Urban Development Initiative, Brainport Eindhoven (n.d.). Digital City Program (programme document). https://brainporteindhoven.com/fileadmin/UDI_Digital_City.pdf",
 "[6] Interoperable Europe Portal, European Commission (n.d.). Bologna's digital twin: enhancing decisions and citizen engagement. https://interoperable-europe.ec.europa.eu/collection/public-sector-tech-watch/bolognas-digital-twin-enhancing-decisions-and-citizen-engagement",
 "[7] CORDIS, European Commission (2023). Linked Open Apps Ecosystem to open up innovation in smart cities (iCity), Grant Agreement 297363 (project 2012-2015; archived 2023). https://cordis.europa.eu/project/id/297363",
 "[8] City of Zaragoza (2024). Digital Transformation Strategy ZityVerse 2024-2030. Zaragoza City Council. https://www.zaragoza.es/contenidos/publicaciones/ZITIVERSE_estrategiadigital_zaragoza_EN.pdf",
 "[9] Vodafone (n.d.). Vodafone connects Europe's first smart and connected bus to 5G. https://www.vodafone.com/news/newsroom/technology/vodafone-connects-europe-first-smart-connected-bus-5g",
 "[10] Tecnalia (n.d.). The smart, connected, and efficient bus: Digizity. https://www.tecnalia.com/en/news/the-smart-connected-and-efficient-bus-digizity",
 "[11] Telefonica Tech (2023). Telefonica Tech to connect more than 300,000 water meters for EMASESA, Seville. https://telefonica.com/en/wp-content/uploads/sites/5/2023/10/telefonica-tech-connect-300000-water-meters-EMASESA-.pdf",
 "[12] Vodafone IoT (n.d.). Transforming Sevilla into a data-driven smart city. https://iot.vodafone.com/transforming-sevilla-into-a-data-driven-smart-city",
 "[13] ASCEND project (n.d.). Porto: urban data platform, energy modelling and social-housing monitoring. https://www.ascend-project.eu/cities/porto",
 "[14] Technology Record (2023). Issue 30, p. 171: Porto digital twin and H2PORTO platform. https://www.technologyrecord.com/digital/magazine/issue30/169/",
 "[15] Envall, F. and Rohracher, H. (2025). Experimenting to remain the same: the politics of smart grid pilot projects in the Swedish energy transition. Environmental Innovation and Societal Transitions, 57, 101037. https://doi.org/10.1016/j.eist.2025.101037",
 "[16] Malmö stad (2023). Climate smart Hyllie. Municipality of Malmö. https://malmo.se/Welcome-to-Malmo/Sustainable-Malmo/Sustainable-Urban-Development/Hyllie/Climate-smart-Hyllie.html",
 "[17] OECD and UN-Habitat (2022). Intermediary Cities and Climate Change: An Opportunity for Sustainable Development. OECD Publishing, Paris. https://doi.org/10.1787/23508323-en",
]

for _r in REFS:
    F.append(P(_r, _REF))
F.append(Spacer(1, 6))
F.append(P(
    "Note: undated documents are treated as current if revised after 2019; the archived iCity record [7] is "
    "historical context only.", Small))
