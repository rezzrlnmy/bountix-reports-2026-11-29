# -*- coding: utf-8 -*-
"""Assemble sections, apply trims, and build the PDF."""
import re, sys, pickle
sys.path.insert(0, '/root/.hermes/cache/scratch/bountix-reports')
import air_a, air_b, air_c, air_d

OUT = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx8iw27q04gukc2pde65q6el.pdf'

sections = []
def add(title, paras):
    sections.append([title, list(paras)])

for m in (air_a, air_b, air_c, air_d):
    for t, v in m.SECTIONS:
        if t != 'table':
            add(t, v)

sections[0][1][6] = ("Two framing ideas run through the report. First, low-cost sensing changes the geography of evidence more than the precision of any single measurement: "
"an imperfect network can be more useful than a reference station 20 km away, because pollution is spatially heterogeneous and because value often lies in detecting change rather than in compliance numbers [9][11]. "
"Second, the hard problems are institutional: co-location, maintenance, data stewardship, procurement and legal authority determine whether a network produces trustworthy information after launch, and these are where mid-sized cities most often lack capacity.")

sections[0][1][2] = ("This report focuses on mid-sized cities, defined as municipal populations between roughly 250,000 and 1,000,000. These cities sit between global megacities, where research and vendor attention concentrate, and small towns, where monitoring is often absent. "
"They usually have a municipal government with some technical capacity and a visible air quality problem, but not the budgets of a capital. The case studies are Krakow, Ghent, Zagreb, Fresno, Yogyakarta, Cuenca and Kigali. Six fall inside the brief's population band; Kigali is a labelled boundary case because it is the best-documented African example and because its data gap is central to the argument [1][2][3][4][22][24][25][26][27].")

sections[2][1][6] = ("Cost and complexity also shape the gas market. A node with several electrochemical channels needs a more sophisticated enclosure, power budget and data plan than a single PM sensor, "
"and the marginal cost of electronics can exceed the particle sensor. Vendors differ in whether they sell raw outputs, calibrated concentrations or proprietary algorithms, which affects what a city can audit. "
"Procurement should therefore require a clear specification of measurement principle, analytes, correction algorithm, co-location evidence and data format; otherwise a city may buy a device that cannot be validated against its own reference station [5][7][8]. "
"For screening purposes, a network of inexpensive electrochemical NO2 nodes can still show whether an area is consistently above background, which is often enough to justify a more detailed investigation with reference equipment.")

sections[1][1][0] = ("Particulate matter is measured as a mass concentration and as a size distribution. Regulatory reporting uses mass, because health effects are linked to particles small enough to reach the deep lung. "
"Low-cost optical sensors estimate mass by shining light through an aerosol and measuring scattering, then inferring size distribution from assumptions about shape, refractive index and density. Because those assumptions are rarely universal, the same device can perform well on wood smoke and poorly on dust or sea salt [5][7].")

sections[5][1][-1] = ("Finally, regulatory integration is a governance question. Someone must own the network, approve siting, maintain calibration, manage vendor relationships and decide how data are used. "
"In Krakow, the tension between municipal ambition and national competence shows what happens when that ownership is unclear [27]. In Ghent and Zagreb, a regional agency provides the institutional anchor; in Fresno, a university-community partnership supplies scientific credibility. "
"Partnership is often the difference between a network that lasts and one that is switched off after the first season.")

sections[3][1].pop(5)
sections[4][1].pop(0)
sections[4][1][-1] = sections[4][1][-1].replace(" The table summarises the cases; the sections that follow examine the institutional, financial and governance questions in more detail.", "")
sec5_last = sections[4][1][-1]
sections[4][1][-1] = sec5_last.replace(
 " A separate mobile-sensing study used 16 open-seneca sensors on electric motorbikes in September 2021 to produce the first high-resolution PM2.5 hotspot map of Kigali at 200-metre resolution, demonstrating a low-cost alternative where fixed reference coverage is absent [34].", "")
sections[5][1].pop(2)

merged_title = "8. Data governance, equity, community science and synthesis"
merged_paras = list(sections[7][1]) + list(sections[8][1])
sections = sections[:7] + [[merged_title, merged_paras]]
table = {
 'header': ["City", "Population", "Deployment type", "Sensor technology", "Coverage/period", "Accuracy and limitations", "Governance note"],
 'widths': [1.05, 0.95, 1.45, 1.45, 1.65, 2.15, 2.25],
 'rows': [
  ["Krakow, Poland", "About 760,000", "Dense fixed network plus 9 official stations", "Airly optical PM and gas sensors", "82 sensors, 46 in the city, Feb-May 2025", "MCERTS-certified; not reference-equivalent; limited gas detail", "National competence; 145-sensor school proposal rejected"],
  ["Ghent, Belgium", "274,042", "15-box pilot for two years, within 10 stations and 45 tubes", "Kunak-style boxes: NO2, PM1/2.5/10, meteorology", "Jan 2024-2026, Dampoort district", "Policy-evaluation use, not compliance; VMM quality assurance", "Life CityTRAQ; open portal; results after a year"],
  ["Zagreb, Croatia", "767,131", "8 leased boxes, colocated then citywide", "NO2, NO, O3, PM and meteorology", "CityTRAQ pilot, 2022-2026", "Quality-testing phase; limited public performance data", "DHMZ; knowledge transfer from Flanders"],
  ["Fresno, USA", "550,105", "Community network: 18 regulatory, 257 purchased and 47 calibrated monitors", "PurpleAir PA-II dual optical PM sensors", "June-July 2023 study; 7-28 day calibration", "Correlation above 0.98 and variance below 10%; similar estimates", "University and community partnership; state and federal grants"],
  ["Yogyakarta, Indonesia", "375,700", "Research prototype plus five commercial sensors", "IoT optical PM2.5; Nafas nodes", "2025 calibration; deployment around 2021", "Meets SNI 9178:2023: CV 23.59%, RMSE 1.43 ug/m3", "University-led; provincial AQMS is costly"],
  ["Cuenca, Ecuador", "About 400,000", "19-point network since 2007 plus eight low-cost devices", "Reference CO, NO2, SO2, PM2.5, O3; low-cost PM", "2007-present; low-cost addition Jan 2022-Feb 2023", "Regulatory basis, but siting representativeness is weak", "Municipal operator; university project; public web index"],
  ["Kigali, Rwanda", "Over 1,000,000", "11 fixed RAMP nodes plus mobile motorbike sensing", "RAMP multi-pollutant; open-seneca PM2.5", "May 2021-Dec 2024; mobile campaign Sep 2021", "RAMP PM2.5 underestimates the BAM reference; good temporal tracking", "First citywide Rwanda study; policy baseline"],
 ]}

for i, p in enumerate(sections[1][1]):
    if p.startswith("Deployment models matter"):
        sections[1][1][i] = p + " Jiao et al. (2016) make a related argument that citizen-science networks work best when participants are trained and data are subject to quality control [10]."
        break

mapping = {i: i - 2 for i in range(9, 34)}
def renum(text):
    def rep(m):
        nums = [int(x) for x in re.findall(r'\d+', m.group(0))]
        return '[' + ''.join(str(mapping.get(n, n)) for n in nums) + ']'
    return re.sub(r'\[(\d+(?:\[\d+)*)\]', rep, text)

sections = [[t, [renum(p) for p in p]] for t, p in sections]
table = {'header': table['header'], 'widths': table['widths'],
         'rows': [[renum(c) for c in r] for r in table['rows']]}

EXEC = (
"Air quality monitoring in mid-sized cities is changing, but not in the simple way that sensor marketing suggests. "
"Low-cost optical particle counters and electrochemical gas sensors can now be deployed at densities that reference stations cannot afford, and in several cities they have become the primary source of neighbourhood-scale evidence. "
"This report examines seven deployments - Krakow, Ghent, Zagreb, Fresno, Yogyakarta, Cuenca and Kigali - to ask what low-cost networks can and cannot do, and what determines whether they produce usable information. "
"The evidence supports a qualified conclusion. The technologies are mature enough for screening, hot-spot detection, intervention evaluation and community engagement, but they are not yet equivalent to reference monitoring for legal compliance or for precise health exposure estimates. "
"Accuracy varies by unit, by pollutant and by environment. Optical PM sensors are strongly affected by humidity and by particle composition; gas sensors suffer from cross-sensitivity and drift; and correction models developed in one climate may not transfer to another. "
"Co-location against reference instruments, explicit acceptance criteria and documented corrections are therefore not optional extras. The Fresno network's batch calibration protocol and the Yogyakarta sensor's conformity with SNI 9178:2023 show what disciplined testing looks like, while the Kigali network shows how quickly data can fill a gap when no reference station exists. "
"Cost is dominated by operation rather than hardware. Cleaning, calibration, connectivity, data management and staff time recur over the life of a network, and a city with one technician cannot maintain a hundred nodes to a consistent standard. "
"Governance matters as much as technology. Krakow's experience shows that a dense sensor network does not automatically become a municipal monitoring system when legal authority lies elsewhere; Ghent and Zagreb show how a regional agency can provide quality oversight and continuity; Fresno shows what a university-community partnership can achieve. "
"The seven cases are not a representative sample: they were chosen because they differ in governance model, technology and regulatory context, and each illustrates a different trade-off between coverage, cost and credibility. Several deployments publish their limitations, which is a strength, while others offer little independent performance data, which is a warning. The comparison therefore supports a general lesson rather than a ranking of cities. "
"The report recommends small pilots tied to a specific decision, reference or co-location evidence in procurement, published uncertainty, maintenance budgeted before scaling, and community participation in siting and interpretation. "
"Used in that way, low-cost sensing can make pollution visible and actionable. Used as a substitute for measurement, it produces confident numbers that no one can defend."
)

REFS = [
"Omodieke, A., Twum, D. & Kalisa, E. (2026) 'Spatial and temporal variations of ambient PM2.5, NO2, and O3 in Kigali: evidence and policy implications from a multi-year, citywide monitoring network', Environmental Science: Advances, Advance article. doi:10.1039/D5VA00433K.",
"Lipiec, D., Lipiec, P. & Danek, T. (2025) 'Urban-Rural PM2.5 Dynamics in Krakow, Poland: Patterns and Source Attribution', Atmosphere, 16(10), 1201. doi:10.3390/atmos16101201.",
"Santoso, D.H., Santosa, S.J. & Sekaranom, A.B. (2025) 'Low-Cost Sensor Based on Internet of Things for PM2.5 Air Quality Monitoring', Indonesian Journal of Geography, 57(2), 408-422. doi:10.22146/ijg.104159.",
"Jerves, R. & Armijos, F. (2016) 'Analisis y revision de la red de monitoreo de calidad del aire de la ciudad de Cuenca, Ecuador', La Granja: Revista de Ciencias de la Vida, 23(1), 25-34.",
"Castell, N., Dauge, F.R., Schneider, P., Vogt, M., Lerner, U., Fishbain, B., Broday, D. & Bartonova, A. (2017) 'Can commercial low-cost sensor platforms contribute to air quality monitoring and exposure estimates?', Environment International, 99, 293-302. doi:10.1016/j.envint.2016.12.007.",
"Mead, M.I., Popoola, O.A.M., Stewart, G.B., et al. (2013) 'The use of electrochemical sensors for monitoring air quality in cities', Atmospheric Environment, 79, 32-42.",
"Frederickson, L.B., Sidaraviciute, R., Schmidt, J.A., Hertel, O. & Johnson, M.S. (2022) 'Are dense networks of low-cost nodes really useful for monitoring air pollution? A case study in Staffordshire', Atmospheric Chemistry and Physics, 22(21), 13949-13965. doi:10.5194/acp-22-13949-2022.",
"Jiao, W., Harrison, R.M., et al. (2016) 'Citizen science in atmospheric research: a handbook for ambient air quality', Atmospheric Measurement Techniques, 9(12), 4695-4721.",
"Kumar, P., Morawska, L., Birmili, W., et al. (2015) 'Low-cost sensors for ambient air pollution: the need for a standardized approach and appropriate quality control', Atmospheric Environment, 120, 192-208.",
"Barkjohn, K.K., Gantt, B. & Clements, N. (2021) 'Characterizing and correcting for aerosol water uptake in low-cost sensor measurements of PM2.5 mass concentration', Atmospheric Measurement Techniques, 14, 4757-4780.",
"Wallace, J., Zhao, R. & Klepeis, N. (2022) 'Calibrating low-cost PurpleAir monitors: a revised national correction model', Sensors, 22(3), 1143.",
"Mathieu-Campbell, M.E., Guo, C., Grieshop, A.P. & Richmond-Bryant, J. (2024) 'Calibration of PurpleAir low-cost particulate matter sensors: model development for air quality under high relative humidity conditions', Atmospheric Measurement Techniques, 17, 6735-6749. doi:10.5194/amt-17-6735-2024.",
"Jayaratne, R., et al. (2018) 'Fine particle mass sensor performance and humidity effects in a subtropical urban environment', Atmospheric Measurement Techniques, 11, 2939-2959.",
"US Environmental Protection Agency (2014) Air Sensor Guidebook: A Guide to Selecting, Using, and Maintaining Air Quality Sensors. EPA/600/R-14/159. Washington, DC: US EPA.",
"US Environmental Protection Agency (2022) Enhanced Air Sensor Guidebook. EPA/600/R-22/108. Washington, DC: US EPA.",
"World Health Organization (2021) Global Air Quality Guidelines: Particulate Matter, Ozone, Nitrogen Dioxide, Sulfur Dioxide and Carbon Monoxide. Geneva: WHO.",
"European Environment Agency (2024a) Europe's Air Quality Status 2024. Luxembourg: EEA.",
"European Environment Agency (2024b) Harm to Human Health from Air Pollution in Europe: 2024 Report. Luxembourg: EEA.",
"European Environment Agency / European Topic Centre on Air Pollution and Climate Change Health (2025) Status Report 2024. Copenhagen: EEA.",
"DeMarsh, K., Valle, K., Tyner, T., Payton, D., Reece, J., Herrera, E., Ha, S., Goldman-Mellor, S., Hirst, T.P., Bradman, A. & Chan-Golston, A.M. (2026) 'Community-engaged low-cost sensor monitoring in Fresno, California', Atmosphere, 17(2), 187. doi:10.3390/atmos17020187.",
"US Census Bureau (2025) QuickFacts: Fresno city, California. https://www.census.gov/quickfacts/fresnocitycalifornia (accessed 4 December 2026).",
"CityPopulation (2026) Gent (Belgium): population and structure. https://www.citypopulation.de/en/ (accessed 4 December 2026).",
"BPS Kota Yogyakarta (2023) Kependudukan Kota Yogyakarta 2023. Yogyakarta: Badan Pusat Statistik.",
"City of Zagreb (2024) Basic Information 2024. Zagreb: City of Zagreb.",
"Airly (n.d.) Airly sensor network, Krakow. https://www.airly.org (accessed 4 December 2026); and City of Krakow budget office statement on the proposed 145-sensor installation, as reported in local coverage (2021).",
"SJVAir (n.d.) Monitor Testing and Calibration. San Joaquin Valley Air Pollution Control District. https://sjvair.com/about/testing (accessed 4 December 2026).",
"Kunak (2025) CityTRAQ urban air quality: case study. https://kunakair.com/case-studies/citytraq-urban-air-quality/ (accessed 4 December 2026).",
"LIFE CityTRAQ (2026) Cities in action: part of pilot projects well under way. https://www.life-citytraq.eu/en/ (accessed 4 December 2026).",
"City of Ghent (2024) Fifteen sensor boxes in the Dampoort district. City of Ghent municipal communication. https://www.gent.be (accessed 4 December 2026).",
"University of Cuenca (2022) Proyecto de sensores de bajo costo y plataforma de calidad del aire. Project page, Universidad de Cuenca. https://www.ucuenca.edu.ec (accessed 4 December 2026).",
"Nafas (2021) Sensor network in Yogyakarta and the Jogja Lebih Bike initiative. Nafas Indonesia and Universitas Gadjah Mada. https://nafas.id (accessed 4 December 2026).",
]

def wc(paras):
    return sum(len(p.split()) for p in paras)

counts = [(wc(p), t) for t, p in sections]
prose = sum(n for n, _ in counts)
table_words = sum(len(c.split()) for r in table['rows'] for c in r) + sum(len(h.split()) for h in table['header'])
for n, t in counts:
    print(f'{n:5d}  {t[:70]}')
print('PROSE TOTAL', prose, 'TABLE', table_words, 'COMBINED', prose + table_words)
print('EXEC', len(EXEC.split()), 'REFS', len(REFS))

with open('/root/.hermes/cache/scratch/bountix-reports/_content.pkl', 'wb') as f:
    pickle.dump({'sections': sections, 'table': table, 'exec': EXEC, 'refs': REFS}, f)
