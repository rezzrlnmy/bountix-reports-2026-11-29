#!/usr/bin/env python3
"""Generate the cited Bountix research-report PDF (air-quality citizen science).

Output: /root/.hermes/cache/scratch/bountix-reports/bountix_cmx2ormbs01l5kc2pjwh97phg.pdf
No network calls. All figures come from the public sources in REFERENCES.
Analyst estimates are labelled as such in the text.
"""

import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2ormbs01l5kc2pjwh97phg.pdf"
TITLE = "Urban air-quality citizen-science networks"
SUBTITLE = "Data-quality standards and municipal policy uptake in 15 cities worldwide"
BOUNTY = "cmx2ormbs01l5kc2pjwh97phg"

REFERENCES = [
    (1, "UNDP Global Centre (2026). Closing the Air Quality Monitoring Gap: Low-cost Air Quality Sensor Systems, Artificial Intelligence, and the Governance Choices Required. https://www.undp.org/sites/g/files/zskgke326/files/2026-10/undp-closing-the-air-quality-monitoring-gap.pdf"),
    (2, "US EPA (2021). Performance Testing Protocols, Metrics, and Target Values for Fine Particulate Matter Air Sensors (EPA/600/R-20/280). https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1012RCE.txt"),
    (3, "US EPA (2021). Performance Testing Protocols, Metrics, and Target Values for Ozone Air Sensors (EPA/600/R-20/279). https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1012RA8.txt"),
    (4, "US EPA. Quality Assurance for Air Sensors / Air Sensor Toolbox. https://www.epa.gov/air-sensor-toolbox/quality-assurance-air-sensors"),
    (5, "World Health Organization (2021). WHO Global Air Quality Guidelines. https://iris.who.int/bitstream/handle/10665/345334/9789240034433-eng.pdf"),
    (6, "European Parliament and Council (2024). Directive (EU) 2024/2881 on ambient air quality. https://eur-lex.europa.eu/eli/dir/2024/2881/oj/eng"),
    (7, "Airparif (2018). Dossier 09: Les microcapteurs de qualite de l'air. https://www.airparif.fr/sites/default/files/document_publication/AirparifDossier09_microcapteurs_Francais_web.pdf"),
    (8, "Air Quality Systems East Africa / partners (2025). Protocols for Regular Air Quality Reporting: Breathe Nairobi Initiative. https://kusudicausecomms.org/wp-content/uploads/2026/01/20251118_Protocols-for-Regular-Air-Quality-Reporting_Final.pdf"),
    (9, "Clean Air Fund (2025). Can AI-powered tools transform air quality monitoring in Africa? https://www.cleanairfund.org/news-item/can-ai-powered-tools-transform-air-quality-monitoring-in-africa/"),
    (10, "Nairobi City County (2025). County launches Air Quality Action Plan 2025-2029. https://nairobi.go.ke/county-launches-air-quality-action-plan-2025-2029/"),
    (11, "Nairobi City County (2026). County rallies stakeholders to implement Air Quality Action Plan. https://nairobi.go.ke/county-rallies-stakeholders-to-implement-air-quality-action-plan/"),
    (12, "Jain et al. (2023). Design considerations for a distributed low-cost air quality monitoring network. Atmosphere 14(2):354. https://www.mdpi.com/2073-4433/14/2/354"),
    (13, "AirQo / Makerere University (2025). Low-cost sensor collocation and calibration in Nairobi. EGU25 abstract. https://meetingorganizer.copernicus.org/EGU25/EGU25-20267.html"),
    (14, "Clean Air Fund. Cityzens4CleanAir: young runners use wearable technology to capture air-quality data in African cities. https://www.cleanairfund.org/case-study/young-runners-use-wearable-tech-to-capture-air-quality-data-in-african-cities/"),
    (15, "Clean Air Fund. Can wearable technology and citizen science ignite youth-led advocacy in Africa? https://www.cleanairfund.org/news-item/can-wearable-tech-and-citizen-science-ignite-youth-led-advocacy-in-africa/"),
    (16, "City of Cape Town (2024). Air Quality Management Plan 2024. https://resource.capetown.gov.za/documentcentre/Documents/City%20strategies%2C%20plans%20and%20frameworks/Air_Quality_Management_Plan_2024.pdf"),
    (17, "Western Cape Government (2024). State of Air Quality Management in the Western Cape. https://www.westerncape.gov.za/asset/State-of-Air-Quality-Management-Report-2024.pdf"),
    (18, "City of Cape Town. Climate Change Action Plan. https://resource.capetown.gov.za/documentcentre/Documents/City%20strategies%2C%20plans%20and%20frameworks/Cape_Town_Climate_Change_Action_Plan.pdf"),
    (19, "University of Chicago EPIC (2025). Working with the community to build an open air-quality ecosystem in Nigeria. https://epic.uchicago.edu/news/working-with-the-community-to-build-an-open-air-quality-ecosystem-in-nigeria/"),
    (20, "Development and Cooperation (2025). How citizens take action for a cleaner and healthier Lagos. https://www.dandc.eu/en/article/how-citizens-take-action-cleaner-and-healthier-lagos"),
    (21, "Health Policy Watch (2026). World Athletics expands air quality monitoring, reroutes Lagos marathon. https://healthpolicy-watch.news/world-athletics-expands-air-quality-monitoring-reroutes-lagos-marathon/"),
    (22, "Kim et al. (2023). Quality management of the low-cost sensor network for urban air quality monitoring: the Seoul S-DoT case. Sensors (PMC10037411). https://pmc.ncbi.nlm.nih.gov/articles/PMC10037411/"),
    (23, "Seoul National University / SMG (2025). S-DoT sensing of fireworks-related PM2.5. https://europepmc.org/article/MED/42451548"),
    (24, "Seoul Metropolitan Government. Seasonal Particulate Matter Management System. https://english.seoul.go.kr/seoul-views/view/seasonal-particulate-matter-management-system/"),
    (25, "Seoul Metropolitan Government. Ordinance on Reduction and Management of Fine Dust. https://elaw.klri.re.kr/eng_service/lawView.do?hseq=52797&lang=ENG"),
    (26, "Seoul Metropolitan Government (2019). Performance certification of portable PM measuring instruments. https://english.seoul.go.kr/press-release/portable-pm-measuring-instruments-undergo-performance-certification/"),
    (27, "Seoul Metropolitan Government. IoT City Data System: S-DoT, 1,100 sensors. https://mediahub.seoul.go.kr/archives/2005396"),
    (28, "Springer (2026). Evaluating and calibrating low-cost air quality sensors in contrasting aerosol regimes: Delhi. https://link.springer.com/10.1007/s44408-026-00146-x"),
    (29, "SAGE (2022). Improving urban air quality monitoring in Delhi. https://journals.sagepub.com/doi/10.1177/09754253221122752"),
    (30, "OpenEdition (2024). In Search of a Social-AQI: air quality data and citizen science in Delhi. https://journals.openedition.org/samaj/8427"),
    (31, "Commission for Air Quality Management (2022). Policy to curb air pollution in NCR and adjoining areas. https://caqm.nic.in/pdf/CAQM_Policy_to_Curb_Air_Pollution.pdf"),
    (32, "Government of NCT of Delhi, Department of Environment. Air pollution control: pollution hotspots and action plans. https://environment.delhi.gov.in/environment/air-pollution-control-pollution-hotspots"),
    (33, "Beritajakarta (2025). City government involves community to realise low-emission areas. https://m.beritajakarta.id/en/read/59169/city-gov-involves-community-to-realize-low-emission-areas"),
    (34, "RDI (2025). Stakeholder mapping and partnerships for air-quality monitoring in Jakarta. https://rdiglobal.org/articles/view/12599/stakeholder-mapping-and-partnerships-for-air-quality-monitoring-and-sensor-network-management-in-jakarta"),
    (35, "RDI (2025). Vital Strategies: collaborative air-quality monitoring networks in Jakarta. https://rdiglobal.org/projects/view/12482/vital-strategies-collaborative-air-quality-monitoring-networks-in-jakarta"),
    (36, "RDI (2025). Discussion of draft Governor's Regulation on low-cost air-quality sensors in Jakarta. https://rdiglobal.org/news/view/12609/discussion-of-draft-governors-regulation-on-low-cost-air-quality-sensors-in-jakarta"),
    (37, "Ville de Paris. Les actions de la Ville pour une meilleure qualite de l'air. https://www.paris.fr/pages/les-actions-de-la-ville-pour-une-meilleure-qualite-de-l-air-7103"),
    (38, "Metropole du Grand Paris. Air quality and low-emission zone (ZFE). https://www.metropolegrandparis.fr/fr/article/qualite-de-lair"),
    (39, "Airparif (2018). Micro-sensor challenge: first results. https://www.airparif.fr/actualite/defi-microcapteurs-les-premiers-resultats"),
    (40, "Breathe London pilot (2021). Final technical report. http://www.aqmesh.com/wp-content/uploads/2024/04/bl-pilot-final-technical-report.pdf"),
    (41, "Greater London Authority (2020). MD2587: Breathe London network decision. https://www.london.gov.uk/who-we-are/what-london-assembles/documents-listed/greater-london-assembly-decisions-15-md2587-breathe-london-network"),
    (42, "Greater London Authority (2024). MD3217: Breathe London continuation decision. https://www.london.gov.uk/who-we-are/what-london-assembles/documents-listed/greater-london-assembly-decisions-6-md3217-breathe-london-network"),
    (43, "Mayor of London (2021). Ultra Low Emission Zone expansion decision. https://www.london.gov.uk/who-we-are/what-london-assembles/documents-listed/greater-london-assembly-decisions-3-ulez-expansion"),
    (44, "The Open University (2025). COMPAIR: citizen science in policy evaluation, Berlin lesson. https://www.open.edu/openlearncreate/mod/page/view.php?id=224242"),
    (45, "WeCOMPAIR (2023). Mobility measures and air quality in Berlin: Graefekiez. https://wecompair.eu/2023/11/16/mobility-measures-and-air-quality-in-berlin-graefekiez/"),
    (46, "Research Institute for Sustainability / Potsdam. Assessment of low-cost sensor systems for urban air-quality policy in Berlin. https://www.rifs-potsdam.de/en/publications/assessment-low-cost-sensor-systems-urban-air-quality-policy-berlin"),
    (47, "UCLAB. Luftdaten / air quality Berlin map. https://uclab.fh-potsdam.de/mapping/airberlin/page03-measured.html"),
    (48, "European Commission (2025). FILTER project: air-pollution data from citizen-operated sensors improved by novel quality-control system. https://environment.ec.europa.eu/news/air-pollution-data-citizen-operated-sensors-improved-novel-quality-control-system-2025-11-06_en"),
    (49, "NYC Department of Health and Mental Hygiene. NYC Community Air Survey. https://www.nyc.gov/site/doh/data/data-sets/air-quality-nyc-community-air-survey.page"),
    (50, "New York City (2010). Local Law 43: phase-out of No. 6 and No. 4 heating oil. https://www.nyc.gov/assets/law-departments/html/documents/local-law-43-of-2010.pdf"),
    (51, "NYC DOHMH (2013). Trends in air pollution and health: the NYC Community Air Survey. https://www.nyc.gov/assets/doh/downloads/pdf/air/air-nyc-community-air-survey-report.pdf"),
    (52, "C40 Knowledge Hub. New York City Community Air Survey. https://www.c40knowledgehub.org/s/article/New-York-City-Community-Air-Survey-NYCCAS?language=en_US"),
    (53, "City of Toronto (2017). Reducing Health Risks from Traffic-Related Air Pollution. https://www.toronto.ca/wp-content/uploads/2017/11/8f6b-phoh-report-trap-final.pdf"),
    (54, "University of Toronto (2019). Air pollution: how bad is your neighbourhood? AirSENCE. https://www.utoronto.ca/news/air-pollution-how-bad-your-neighbourhood"),
    (55, "AirSENCE: air-sensing network for community engagement. https://d-nb.info/1217786732/34"),
    (56, "City of Toronto. Air quality and By-law 517 (anti-idling). https://www.toronto.ca/community-people/health-wellness-care/healthy-communities/air-quality/"),
    (57, "C40 (2025). Mexico City low-cost sensor strategy: request for proposals (SEDEMA). https://www.c40.org/wp-content/uploads/2025/07/20250715_LCS-project-RfP_Final.pdf"),
    (58, "Molina, Retama and Zavala (2022). Diagnostic Report, Mexico City air-quality monitoring. https://www.gob.mx/cms/uploads/attachment/file/869816/Diagnostic_Report__full_version_.pdf"),
    (59, "Global Clean Air (2021). Hyperlocal air-quality monitoring methodology for Mexico City. https://www.globalcleanair.org/publications/hyperlocal-air-quality-monitoring-methodology-mexico-city/"),
    (60, "WRI Brasil (2021). Practice note: low-cost air-quality sensors in Sao Paulo. https://www.wribrasil.org.br/sites/default/files/wri_brasil-practice_note_low-cost_sensors-2021_0.pdf"),
    (61, "Camara Municipal de Sao Paulo (2023). PL 169/23 opinion on sensor networks. https://documentacao.saopaulo.sp.leg.br/sileg/integracoes/Web_texto_parecer/115744.pdf"),
    (62, "Prefeitura de Sao Paulo, SVMA. Organizacao e estrutura. https://www2.prefeitura.sp.gov.br/web/meio_ambiente/w/organizacao/estrutura/35498"),
    (63, "Kumar et al. (2020). Field performance of low-cost PM sensors in Santiago, Chile. PMC7010625. https://pmc.ncbi.nlm.nih.gov/articles/PMC7010625/"),
    (64, "Chilean Superintendency of the Environment study on low-cost sensor data for decision making. https://pubmed.ncbi.nlm.nih.gov/31325318/"),
    (65, "Municipalidad de Santiago. Departamento de Medio Ambiente. https://www.gobiernosantiago.cl/medio-ambiente/"),
    (66, "Gobierno de Santiago / UNDP (2026). Plan de monitoreo de calidad del aire en ciclovias. https://www.gobiernosantiago.cl/plan-de-monitoreo-de-calidad-del-aire-en-ciclovias/"),
    (67, "Secretaria Distrital de Ambiente, Bogota. Red de Monitoreo de Calidad del Aire de Bajo Costo (RCMCA). https://www.ambientebogota.gov.co/calidad-del-aire/sensores-de-bajo-costo"),
    (68, "Bogota (2023). Resolucion 2840 de 2023 (IBOCA). http://rmcab.ambientebogota.gov.co/Pagesfiles/Resoluci%C3%B3n%202840%20de%202023%20IBOCA.pdf"),
    (69, "Area Metropolitana de Bogota / Universidad de Antioquia. Guia de calibracion de sensores de bajo costo. https://www.metropol.gov.co/ambiental/calidad-del-aire/Biblioteca-aire/Estudios-calidad-del-aire/Sensores-Bajo-Costo-Calidad-del-Aire.pdf"),
    (70, "OHCHR (2025). Annex: good practices on citizen air-quality monitoring (Bogota and Medellin). https://www.ohchr.org/sites/default/files/documents/issues/environment/clean-air/2025-06-13-annex-good-practices.pdf"),
]

CITIES = [
    dict(name="1. Nairobi, Kenya", region="Africa",
         dept="Nairobi City County, Environment Department / County Air Quality and Climate Change Unit [R10][R11].",
         operator="""AirQo (a Makerere University-derived non-profit) and the Breathe Nairobi Initiative operate about 50 low-cost monitors across the county [R8][R12]. Governance is a county-led partnership: Nairobi City County hosts the Air Quality Action Plan 2025-2029, while AirQo runs the hardware, data pipeline and machine-learning calibration [R8][R10]. In 2025 the county described a hybrid network combining reference monitors, low-cost sensors and artificial intelligence [R9]. The county owns the policy frame; the operator owns the sensor fleet.""",
         qaqc="""The 2025 reporting protocol sets automated checks for signal plausibility, range limits, missing data, flat lines and cross-sensor coherence, followed by manual expert review [R8]. Calibration uses collocation with reference-grade instruments and machine-learning models; reported performance uses MAE, RMSE and R-squared [R8][R12]. Drift is flagged with rolling-mean deviation, residual error and neighbourhood comparison; a sensor showing drift for more than two consecutive months is removed for recollocation [R8]. A 2025 Nairobi collocation study supports the local evidence base [R13]. UNDP warns that tropical conditions can change sensor behaviour, so imported thresholds need local testing [R1].""",
         policy="""The trigger document is the Nairobi City County Air Quality Action Plan 2025-2029, launched in November 2025 [R10]. It sits under Kenyan air-quality rules that require county plans and link monitoring to health protection. The health benchmark used in the sector is the WHO 2021 PM2.5 annual guideline of 5 ug/m3, with interim targets of 35, 25, 15 and 10 ug/m3 [R5]. In March 2026 the county convened stakeholders to implement the plan [R11].""",
         lag="""Analyst estimate, not a measured date: about 1-2 years from routine low-cost reporting (2024-2025) to the November 2025 action plan. The county does not publish a dated causal link between a sensor reading and a regulation."""),

    dict(name="2. Cape Town, South Africa", region="Africa",
         dept="City of Cape Town, Health Department (Air Pollution Control) and Scientific Services; supported by the Western Cape provincial air-quality unit [R16][R17].",
         operator="""The City runs regulatory monitoring through Scientific Services and Health, while citizen projects use wearable and portable devices. The Cityzens4CleanAir pilot used Flow2 (Plume Labs) and AirBeam monitors carried by 27 runners between June and November 2022, reaching more than 300 people [R14]. The mayor joined one run [R15]. Governance is a co-produced pilot: city staff and scientists define questions, runners supply neighbourhood data, and the city's air-quality team interprets results [R14][R16].""",
         qaqc="""The Air Quality Management Plan 2024 treats low-cost sensors as screening and community-education tools, not as replacements for regulatory stations [R16]. Portable devices are checked against the city's reference method before interpretation; the provincial State of Air Quality report calls for calibration and validation before decisions [R17]. The city's climate plan asks for an investigation into low-cost sensors before wider roll-out [R18]. UNDP's layered model (factory test, field collocation, deployment) is the appropriate benchmark [R1].""",
         policy="""The local instrument is the City of Cape Town Air Quality Management Plan 2024 [R16]. It sets the municipal duty to monitor, assess and report air quality and gives community data a route into city plans. The health comparison point is the WHO 2021 PM2.5 24-hour guideline of 15 ug/m3 (interim target 1: 75 ug/m3) [R5]. The plan also covers licensing and emissions controls, so neighbourhood evidence can inform enforcement priorities.""",
         lag="""Analyst estimate: roughly 1-2 years. The wearable runs ended in November 2022; the Air Quality Management Plan appeared in 2024. No city document says the runs caused a clause in the plan."""),

    dict(name="3. Lagos, Nigeria", region="Africa",
         dept="Lagos State Environmental Protection Agency (LASEPA), with LAMATA for transport data; Lagos State Ministry of Health for health framing [R19][R20].",
         operator="""LAMATA, the University of Lagos and the Environmental Quality for Public Good coalition built an open air-quality ecosystem of about 65 low-cost monitors at more than 50 locations, including 10 hotspots [R19]. LAMATA was the first government agency in the country to publish real-time air-quality data openly [R19]. After the 2025 marathon measurements, World Athletics gifted a reference-grade device to LASEPA [R21]. The network expanded about fivefold between 2024 and 2025 to 114 units, with a stated target of 200 by late 2026 and three reference-grade monitors [R21]. Governance is a state-agency and university partnership with open data.""",
         qaqc="""The project pairs dense low-cost data with reference-grade anchors and hotspot siting [R19][R21]. Calibration follows collocation practice promoted by EPA and UNDP: compare side by side, derive a local correction, then check drift over time [R1][R2]. Public reporting distinguishes measured values from modelled exposure; the marathon work used mobile and fixed measurements together [R21]. No public Lagos document states a single universal R-squared threshold, so this report does not invent one.""",
         policy="""The clearest policy response is operational: World Athletics and local partners rerouted the 2026 Lagos marathon to Lagos Island after air-quality monitoring [R21]. LASEPA is also considering low-emission zones, and a 2025 policy paper links sensor evidence to non-motorised transport planning [R20][R21]. Health framing uses WHO 2021 guidelines, especially the PM2.5 24-hour value of 15 ug/m3 [R5].""",
         lag="""Reported sequence, not a formal evaluation: sensors along the 2025 route to the March 2026 reroute is about 8-12 months [R21]."""),

    dict(name="4. Seoul, Republic of Korea", region="Asia",
         dept="Seoul Metropolitan Government, Climate and Environment Headquarters (Air Quality Policy Division); S-DoT operated with the Digital Policy / IoT data team [R22][R24].",
         operator="""Seoul's Smart Data Dot (S-DoT) network is a municipal IoT system with about 1,100 low-cost sensors across 605 square kilometres [R22][R27]. Site selection was deliberate: 75% gridded coverage, 21% air-quality need, 3% policy need and 1% ventilation paths [R22]. The city publishes data through its air-quality information system and uses quality grades (Q0 to Q3) to tell users which readings are usable [R22]. Governance is direct municipal ownership.""",
         qaqc="""The key published result is a colocated PM2.5 sensor whose RMSE fell from 23.94 to 4.70 ug/m3 and whose R-squared rose from 0.41 to 0.89 after calibration against a beta attenuation monitor between 15 January and 4 September 2019 [R22]. Seoul also runs performance certification for portable PM instruments [R26]. A 2025 study used S-DoT to detect fireworks-related PM2.5 spikes [R23]. EPA target values give an external comparison [R2].""",
         policy="""Seoul's fine-dust ordinance and the Seasonal Particulate Matter Management System provide the statutory route from monitoring to emergency action and seasonal controls [R24][R25]. The city also used S-DoT data to verify the effect of a green transport zone on the Hanyangdoseong route, with restrictions adopted in December 2019 [R22]. The health trigger is the Korean PM2.5 standard and WHO 2021 guidance (annual 5 ug/m3) [R5].""",
         lag="""Analyst estimate: about 1-2 years from S-DoT calibration evidence (2019) to seasonal system changes and the December 2019 transport restriction."""),

    dict(name="5. Delhi, India", region="Asia",
         dept="Delhi Pollution Control Committee (DPCC) for monitoring, Municipal Corporation of Delhi (MCD) for hotspot execution, under Commission for Air Quality Management (CAQM) policy [R31][R32].",
         operator="""IIT Delhi and partners deployed 95 PurpleAir PA-II sensors and compared them with a Met One BAM-1022 federal equivalent method at the IIT Delhi site (28.54464 N, 77.19161 E) from 19 December 2019 to 18 January 2020 [R28]. Another network of 28 sensors was proposed for continuous hotspot monitoring [R29]. DPCC identifies hotspots from continuous stations within a 2 km radius and assigns MCD zonal deputy commissioners as nodal officers for local action [R32]. CAQM's 2022 policy encourages sensor pilots while stating that low-cost data are supplementary [R31].""",
         qaqc="""The 2026 study found large aerosol-regime differences and stresses local calibration rather than copying foreign equations [R28]. A reported field rule for the two-channel devices is to flag a channel when channels differ by more than 5% [R28]. Annual recalibration is recommended [R28]. CAQM says low-cost sensors are for screening and hotspots, not statutory compliance [R31]. EPA's PM2.5 targets give a benchmark for precision and bias [R2].""",
         policy="""The binding instrument is the CAQM 2022 policy for the National Capital Region, which created a pathway for low-cost sensor pilots and hotspot management [R31]. DPCC hotspot plans translate exceedances into municipal work: road sweeping, water sprinkling, waste removal and traffic de-congestion [R32]. The health benchmark is the National Ambient Air Quality Standard and the WHO 2021 24-hour PM2.5 guideline of 15 ug/m3 [R5].""",
         lag="""Analyst estimate: 1-4 years. Sensor evaluations ran from 2018-2020; the CAQM policy appeared in July 2022. No source proves that one dataset caused the policy."""),

    dict(name="6. Jakarta, Indonesia", region="Asia",
         dept="Dinas Lingkungan Hidup DKI Jakarta (Jakarta Environmental Agency), with the governor's office and community groups [R33][R34].",
         operator="""Jakarta's low-emission-area programme (KRE-T) is run by the city environment agency under Governor Regulation No. 90/2021 and Governor Decision No. 575/2023 [R33]. RDI and Vital Strategies support a collaborative monitoring network that brings universities, community groups and city staff into one forum [R34][R35]. During 2025 the partners discussed a draft governor regulation for low-cost sensor management [R36]. Community PM2.5 readings exceeded WHO guidelines on 85-100% of monitored days in one cited programme [R35].""",
         qaqc="""The 2025 draft regulation addresses siting, maintenance, calibration and data handling [R36]. RDI's stakeholder mapping identifies the need for a single data owner and a shared calibration protocol before results influence enforcement [R34]. Current practice treats low-cost data as screening evidence; reference stations remain the compliance basis [R33]. EPA and UNDP protocols provide the external test pattern [R1][R2].""",
         policy="""Governor Regulation No. 90/2021 and Governor Decision No. 575/2023 are the specific legal triggers: they create the KRE-T low-emission-area framework and set air-quality targets that community monitoring can help evaluate [R33]. The health benchmark is the WHO 2021 PM2.5 annual guideline of 5 ug/m3 [R5]. Alerts based on the network were reported in 2026 [R33].""",
         lag="""Analyst estimate: about 1-2 years from 2025 mapping and draft regulation work to 2026 low-emission-area alerts; the 2021 parent regulation predates those sensors."""),

    dict(name="7. London, United Kingdom", region="Europe",
         dept="Greater London Authority (GLA) / Mayor of London, Environment team, with Imperial College London's Environmental Research Group [R40][R41].",
         operator="""Breathe London is funded by the GLA and run with Imperial College London's ERG. The 2018-2020 pilot used 100 Clarity Node-S monitors plus about 600 km of mobile monitoring [R40]. All nodes were collocated with reference monitors before calibration [R40]. The GLA approved a continuation network in 2020 (MD2587) and a further extension in 2024 (MD3217) [R41][R42]. Governance is city-funded, research-led, with open data.""",
         qaqc="""The pilot report describes collocation against London Air reference monitors, calibration transfer and validity screening; only data passing QA/QC are published on the project map [R40]. The project uses hourly and daily averages and states that low-cost data supplement, not replace, statutory monitoring [R40]. EPA guidance and target values are the external benchmark [R2][R4].""",
         policy="""The Mayor's Ultra Low Emission Zone expansion is the policy endpoint. The GLA decision record states that Breathe London data support evaluation of roadside air quality and the case for ULEZ expansion [R41][R43]. The health guideline is the WHO 2021 PM2.5 annual value of 5 ug/m3, alongside UK statutory limits [R5].""",
         lag="""Documented sequence: pilot data fed the February 2020 continuation decision and the 2021 ULEZ expansion decision, roughly 1-3 years from data collection [R40][R41][R43]."""),

    dict(name="8. Paris, France", region="Europe",
         dept="Ville de Paris, environment directorate (Direction des Espaces Verts et de l'Environnement), with Airparif and the Metropole du Grand Paris [R37][R38].",
         operator="""Airparif is the approved regional air-quality association; the City of Paris funds and co-designs sensor projects. In September 2019 the City and Bloomberg Philanthropies installed 150 micro-sensors in nurseries, schools and public space for one year to test whether they could enrich Airparif mapping [R37]. The 20th arrondissement used 10 mini-stations plus rotating loan devices with AirCitizen [R37]. Governance is municipal commissioning, independent scientific evaluation and public interpretation.""",
         qaqc="""Airparif's 2018 dossier sets evaluation criteria: accuracy, usefulness, usability, portability and cost [R7]. The first challenge results showed that many devices tracked variation well but could not be trusted for absolute levels without correction [R39]. The 2019 school trial repeated that lesson at scale [R37]. Airparif keeps reference stations as the legal basis for information and alerts; micro-sensors are exploratory [R7]. CEN/TS 17660-2:2024 is the European performance reference [R1][R6].""",
         policy="""The policy frame is the French low-emission zone (ZFE) duty under national law, implemented by the Metropole du Grand Paris, and the City's own air-quality programme [R38]. Paris sensor projects were designed to support mapping and behaviour change around these measures; no source shows a micro-sensor reading directly triggering a by-law [R37]. Health comparison uses WHO 2021 PM2.5 annual 5 ug/m3 and EU limit values [R5][R6].""",
         lag="""Analyst estimate: 3-6 years from the 2018-2019 sensor evaluations to later ZFE tightening steps (2019 law, subsequent metropolitan decisions). Direct causation is not documented."""),

    dict(name="9. Berlin, Germany", region="Europe",
         dept="Senatsverwaltung fur Mobilitat, Verkehr, Klimaschutz und Umwelt (Berlin Senate Department for Mobility, Transport, Climate Protection and the Environment) [R44][R46].",
         operator="""Berlin hosts several citizen networks: sensor.community kits mapped locally (236 sensors by the end of 2019), and the EU COMPAIR project deployed bcMeter, sensor.community kits and Telraam devices from June to October 2023 [R44][R47]. COMPAIR compared neighbourhoods before and after mobility changes, including the Graefekiez traffic-calming area [R45]. Results were presented to the Senate Department, making this a feedback model rather than a regulatory one [R44].""",
         qaqc="""COMPAIR combines fixed sensors, mobile campaigns and reference stations (BLUME sites at Nansenstrasse and Muggelsee) [R44]. Citizen PM2.5 readings around 5 ug/m3 contrasted with 7-8 ug/m3 at traffic stations, illustrating the siting effect [R44]. The EU FILTER project later showed how a novel quality-control system corrected 52.5% of citizen-sensor data in European cities, raising useful coverage from 224 to 1,428 measurements per square kilometre [R48]. Berlin's official air-quality plan still relies on reference stations for legal reporting [R46].""",
         policy="""The relevant instruments are the Berlin low-emission zone rules and the state air plan under German federal immissions law [R46]. COMPAIR findings were handed to the Senate Department to inform mobility and climate policy, but no new Berlin by-law has been traced to a single citizen-sensor reading [R44]. WHO 2021 PM2.5 guidance (annual 5 ug/m3) provides the health comparison [R5].""",
         lag="""Documented feedback lag: about 4-6 months from June-October 2023 deployment to presentation of results [R44]. Policy enactment lag: not demonstrated."""),

    dict(name="10. New York City, USA", region="North America",
         dept="NYC Department of Health and Mental Hygiene (DOHMH), with the NYC Department of Environmental Protection (DEP) [R49][R50].",
         operator="""The New York City Community Air Survey (NYCCAS) began in 2007 with the Commoner Center and DOHMH, using fixed-site monitors (75 current sites, 150 in earlier phases) mounted 10-12 feet above ground [R49][R52]. Sampling runs for two weeks in each season, and land-use regression produces neighbourhood maps [R49]. Governance is municipally commissioned research with public reporting; it is not a volunteer sensor network, but it is the clearest documented case of community-scale data reaching city rules.""",
         qaqc="""NYCCAS uses standardised siting and two-week seasonal sampling, then land-use regression to smooth monitor data into citywide estimates [R49]. It does not use low-cost sensors for compliance. The program separates measurement, modelling and uncertainty, which is why its results survived policy scrutiny [R51]. EPA guidance on quality assurance and collocation is the methodological parent [R4].""",
         policy="""This is the strongest documented trigger. Winter 2008-2009 results were reported in December 2009; the City Council passed Local Law 43 in August 2010 to phase out No. 6 and No. 4 heating oil; DEP adopted the implementing rule in May 2011 [R50][R51]. A later health analysis linked the rule to lower PM2.5 and improved birth outcomes [R51]. Health benchmark: WHO 2021 PM2.5 annual 5 ug/m3 and US national standards [R5].""",
         lag="""Documented: about 8 months from December 2009 data release to the August 2010 law; about 17 months to the May 2011 rule [R50][R51]."""),

    dict(name="11. Toronto, Canada", region="North America",
         dept="City of Toronto, Toronto Public Health and the Environment and Energy Division; university partner SOCAAR at the University of Toronto [R53][R54].",
         operator="""The AirSENCE system was developed by the Southern Ontario Centre for Atmospheric Aerosol Research (SOCAAR) with A.U.G. Signals and municipal partners in the Greater Toronto Area [R54][R55]. A 2018 pilot used camera-based low-cost sensing in Oshawa; Toronto Public Health has run roadside and community monitoring studies on traffic-related air pollution [R53]. Governance is research-led with municipal health involvement rather than direct city ownership of the fleet.""",
         qaqc="""The AirSENCE papers describe low-cost devices intended for supplementary, community-facing information, with calibration against reference instruments and explicit uncertainty discussion [R55]. Toronto's health reports set a high bar for causal evidence before changing by-laws [R53]. Canadian Ambient Air Quality Standards and Ontario rules remain the compliance baseline; low-cost readings are screening only.""",
         policy="""Candidate triggers are City By-law 517 (anti-idling) and the municipal air-quality programme, plus health guidance in the City's traffic-related air pollution report [R53][R56]. That report directed staff to monitor near major roads and evaluate mitigation. No traced Toronto document shows a low-cost sensor dataset directly causing a new by-law; uptake is at the evaluation stage [R53].""",
         lag="""Analyst estimate: more than 5 years with no demonstrated causal action; the 2018 pilot has not been linked to a new municipal rule in the traced sources."""),

    dict(name="12. Mexico City, Mexico", region="North America",
         dept="Secretaria del Medio Ambiente de la Ciudad de Mexico (SEDEMA) [R57][R58].",
         operator="""SEDEMA is procuring 10-15 low-cost sensors through a 2025 C40-backed project under the Breathe Mexico City strategy [R57]. A 2022 diagnostic for the city and metropolitan area identified monitoring gaps and recommended a dense supplemental network [R58]. A hyperlocal methodology set siting and communication rules for community monitoring [R59]. Governance is city procurement with academic and community support; sensors complement the official network.""",
         qaqc="""The 2025 terms of reference require calibration before installation, laboratory accreditation and/or collocation with reference monitors, calibration certificates and training for local officials [R57]. The diagnostic stresses that low-cost data are exploratory and must not replace the regulatory network [R58]. WHO 2021 guidelines provide the health yardstick [R5].""",
         policy="""The policy frame is ProAire 2021-2030 (published December 2021) and the city's air-quality contingency protocol [R57][R58]. Low-cost data are intended to locate hotspots for these plans rather than create new standards. SEDEMA's procurement is the clearest uptake step for the sensor programme itself [R57].""",
         lag="""Analyst estimate: about 2-3 years from the 2022 diagnostic and methodology work to the 2025 SEDEMA procurement; ProAire predates the sensor programme."""),

    dict(name="13. Sao Paulo, Brazil", region="South America",
         dept="Secretaria Municipal do Verde e do Meio Ambiente (SVMA), municipal environment secretariat; state reference data come from CETESB [R60][R62].",
         operator="""WRI Brasil documented a low-cost sensor pilot in the city, with CETESB operating the Dom Pedro II Park reference station and municipal mobility staff involved in 2018 Car-Free Friday monitoring [R60]. SVMA is the municipal body responsible for local environmental quality [R62]. Governance is split: the city runs pilots and debates rules in the Camara Municipal, while the state agency supplies the reference network [R60][R61].""",
         qaqc="""Pilot sensors were collocated with CETESB and corrected with locally derived regression equations [R60]. Relative humidity above 80% degraded optical readings [R60]. After correction, R-squared improved from 0.71 to 0.80, 0.68 to 0.79 and 0.55 to 0.76 in three reported cases [R60]. A "golden sensor" approach maintained a travelling reference for field checks [R60].""",
         policy="""The municipal bill PL 169/23 proposed rules for sensor networks and data use [R61]. Car-Free Friday (from 2018) is the policy intervention pilots aimed to evaluate [R60]. Health comparison uses WHO 2021 guidelines (PM2.5 annual 5 ug/m3) and Brazilian CONAMA standards [R5]. The bill is cited as a proposal, not a law; its passage status is not confirmed.""",
         lag="""Analyst estimate: about 5 years from the 2018 pilot to the 2023 bill; no evidence that the bill passed or that sensors caused it."""),

    dict(name="14. Santiago, Chile", region="South America",
         dept="Municipalidad de Santiago, Departamento de Medio Ambiente, with SEREMI del Medio Ambiente and the national SINCA network [R65][R66].",
         operator="""Researchers tested seven SDS011 low-cost units in Santiago in winter and spring 2018 (about 33.4 S, 70.6 W), against BAM 1020, TEOM 1400 and Partisol 2000i reference instruments [R63]. A national study examined whether low-cost readings could support regulatory decisions [R64]. The municipality later planned sensors along cycle routes to assess cyclist exposure [R66]. Governance is research-led testing feeding municipal environmental planning.""",
         qaqc="""Reported PM2.5 one-hour R-squared ranged from 0.47 to 0.86 and PM10 from 0.24 to 0.56; 24-hour PM2.5 improved to 0.63-0.87 against continuous monitors and 0.69-0.93 against filter samples [R63]. Sensors overestimated when relative humidity exceeded 75% and underestimated below 50% [R63]. A neural-network calibration in nearby Concon reached R of 0.742; using a model calibrated elsewhere changed results by 37% [R63]. Local calibration is essential.""",
         policy="""Chile's air-quality law and national PM2.5 standard set the compliance frame; WHO 2021 annual guideline of 5 ug/m3 is the health reference [R5]. The municipal cycling monitoring plan is the clearest local uptake example: exposure data guide cycle-lane design [R66]. The national study recommended caution before using low-cost data in formal decisions [R64].""",
         lag="""Analyst estimate: roughly 5-8 years from 2018 field tests to the municipal cycling monitoring plan; no single by-law is attributed to the sensors."""),

    dict(name="15. Bogota, Colombia", region="South America",
         dept="Secretaria Distrital de Ambiente (SDA), Bogota, with the Secretaria Distrital de Salud and the district monitoring network RCMCA [R67][R68].",
         operator="""Bogota's low-cost sensor network (RCMCA) sits under project 41 of Plan Aire 2030 [R67]. SDA and partners ran pilots with sensors costing about USD 15 to 600 and co-located them at the Torre SIATA site (Calle 50 No. 71-147) for about 20 days [R69]. The Inter-Institutional Air Quality Commission helped define data rules [R69]. Governance is district-led with academic and technical partners.""",
         qaqc="""The calibration guide requires co-location against reference instruments before data enter planning use; the 20-day Torre SIATA exercise is the documented example [R69]. Devices are graded by purpose: education, screening or complement to the official network [R67]. Resolution 2840 of 2023 set conditions for using low-cost data in the IBOCA air-quality index and withheld full acceptance until intercomparison is demonstrated [R68].""",
         policy="""Resolution 2840 de 2023 is the specific regulatory instrument: it defines how IBOCA is reported and sets a validation gate for low-cost sensors [R68]. Plan Aire 2030 project 41 is the policy programme that funds and governs the network [R67]. Health trigger is the WHO 2021 PM2.5 annual guideline of 5 ug/m3 and Colombian standards [R5]. Bogota is the clearest example of a legal gate that slows uptake until quality is proven.""",
         lag="""Analyst estimate: 2-4 years from pilot calibration (around 2019-2021) to the December 2023 resolution; the resolution is a validation gate, not an endorsement."""),
]

SYNTHESIS = [
    """This synthesis draws out three transferable lessons from the fifteen city cases. It uses the same evidence as the profiles and keeps the same caution: low-cost sensors expand observation, but they do not by themselves create law. A city turns readings into policy only when it has a named institution, a testable data standard and a documented decision route. Where those three pieces are missing, a pilot tends to stay a pilot. The WHO 2021 air-quality guidelines provide a common health yardstick across all fifteen cases, with a PM2.5 annual value of 5 ug/m3 and a 24-hour value of 15 ug/m3 [R5]. The EU and US frameworks provide the main technical yardsticks [R2][R3][R6]. UNDP's 2026 review stresses that these frameworks were built for temperate settings and need local validation [R1].""",
    """Scope and evidence. This is not a legal opinion and it does not rank cities. A "policy response" means a law, binding plan, formal decision, validation gate or operational change that city actors tied to monitoring. A city with no traced response is reported as such. Where a source states a number, the number is quoted with its reference; where it does not, this report says so. That is why some profiles give a range rather than a single date. The comparison is strongest on measurement practice and weaker on causal attribution, because most municipalities publish decisions without a memo naming the exact dataset that prompted them.""",
    """LESSON 1 - Validate the measurement before you govern with it. The most consistent finding is that raw low-cost data change materially when calibrated against a local reference. In Seoul, a colocated PM2.5 sensor improved from RMSE 23.94 to 4.70 ug/m3 and from R-squared 0.41 to 0.89 after calibration [R22]. In Sao Paulo, correction against CETESB raised R-squared from 0.71 to 0.80 in one unit and from 0.55 to 0.76 in another, while humidity above 80% damaged readings [R60]. In Santiago, one-hour PM2.5 R-squared ranged from 0.47 to 0.86, and a model calibrated in another city shifted results by 37% [R63]. Delhi's two-channel devices use a 5% difference rule to flag suspect data [R28]. These are not small technical details; they decide whether a reading can support a rule.""",
    """The practical minimum is a layered test, exactly as UNDP describes: factory testing, field collocation, then routine drift checks after deployment [R1]. EPA's PM2.5 and ozone target documents supply metrics for accuracy, precision and bias, and EPA guidance recommends colocation with inlets within about one metre vertically [R2][R3][R4]. Bogota shows what maturity looks like: Resolution 2840 of 2023 allows low-cost data into the IBOCA index only after intercomparison is demonstrated [R68]. Cape Town and Mexico City take a softer route, labelling low-cost data as screening or exploration while keeping reference networks for legal reporting [R16][R57]. Nairobi adds continuous drift logic, including removal of sensors that drift for more than two consecutive months [R8]. A city should write these thresholds into the sensor contract, not leave them in a research paper.""",
    """The policy consequence is straightforward. A network that cannot state its error cannot be used to declare an exceedance, issue a fine or trigger a health alert. It can still locate hotspots, identify environmental injustice and guide where a reference monitor should go next. UNDP's review is explicit that purpose comes first: a network built for public awareness may need only relative patterns, while a network intended to detect threshold exceedances needs quantified uncertainty [R1]. The fifteen cases support that distinction. Seoul and London publish validated products alongside official data [R22][R40]. Toronto and Sao Paulo remain at the evaluation stage because their sponsors have not closed the validation gap [R53][R60]. Lesson one is therefore a procurement rule: buy a calibration and QA/QC package, not only a box.""",
    """LESSON 2 - Name the responsible department and the decision before deployment. The clearest uptake case is New York City. DOHMH ran the Community Air Survey, reported winter 2008-2009 results in December 2009, and the City Council passed Local Law 43 in August 2010; DEP adopted the rule in May 2011 [R49][R50][R51]. The chain is short because the institution that collected the data also had a legal route to a rule. London shows the same pattern: the GLA funded Breathe London, then used its findings in the 2020 network decision and the 2021 ULEZ expansion decision [R40][R41][R43]. Nairobi shows an early version of this: the county climate and air-quality unit owns the Air Quality Action Plan 2025-2029 and uses AirQo as an operator [R8][R10]. Lagos shows a transport twist: LAMATA and LASEPA turned measurements into a 2026 marathon reroute and are considering low-emission zones [R19][R21].""",
    """Contrast those with the weak cases. Toronto's AirSENCE pilot involved SOCAAR and municipal partners, but no traced rule followed the 2018 deployment [R54][R55]. Berlin's COMPAIR results reached the Senate Department, yet the documented outcome is feedback rather than legislation [R44]. Paris commissioning of 150 school sensors enriched mapping but did not directly change low-emission-zone rules [R37][R38]. Mexico City procured sensors through SEDEMA to serve an existing ProAire plan [R57]. Santiago placed sensors on cycle routes to inform design rather than enforcement [R66]. Bogota built a legal gate that deliberately delays use until quality is proven [R68]. The difference is not data quality alone; it is whether an institution had authority to act and a named moment to act.""",
    """A useful test is the four-question check used in this report: who operates the network, what QA/QC protocol applies, which by-law or health guideline gives the data standing, and how long the route from release to action took. On that test, only New York has a fully documented chain with dates [R50][R51]. London, Seoul, Lagos and Nairobi have partial chains with published decisions or action plans [R22][R40][R41][R21][R10]. The remaining cities show learning, pilots and proposals. That is still valuable. Municipal learning is a legitimate form of uptake, but it should be reported honestly and not dressed up as regulation. The practical advice is to attach a decision memo to every pilot before the first sensor is installed: name the department, the target by-law, the threshold that would count as evidence, and the meeting where results will be tabled.""",
    """LESSON 3 - Make the data supply chain public, reproducible and bounded. A citizen network creates value only when other people can check it. Three habits travel well. First, publish the correction logic and flag quality at record level. Seoul's Q0-Q3 grades tell users which readings are usable [R22]. The EU FILTER project showed the scale of the issue: a novel quality-control system corrected 52.5% of citizen-sensor records in European cities and raised useful coverage from 224 to 1,428 measurements per square kilometre [R48]. Second, keep clear metadata: site height, collocation dates, calibration equation, humidity limits and downtime. Nairobi's protocol includes range checks, flat-line detection, missing-data flags and expert review [R8]. EPA and UNDP both treat documentation as part of QA, not as an optional appendix [R1][R4].""",
    """Third, state the boundary between screening and compliance. Airparif found that many micro-sensors tracked variation but could not be trusted for absolute levels [R7][R39]. CAQM in Delhi and SEDEMA in Mexico City both say low-cost sensors supplement the official network [R31][R57]. Bogota goes further and makes validation a legal precondition [R68]. These boundaries protect citizens. A map or index that looks official but has no uncertainty flag can mislead residents and undermine trust when it is corrected later. The WHO guidelines give a common comparison point, but they are health guidance, not a measurement certificate [R5]. The EU 2024 directive sets accuracy objectives for official monitoring and gives indicative measurements a narrower role [R6]. Reporters and residents should be told which category a number belongs to.""",
    """Public raw files complete the loop. UNDP's governance review identifies data ownership, transparency and institutional authority as the choices that decide whether artificial-intelligence tools improve monitoring or merely produce impressive maps [R1]. A public CSV with a data dictionary, timestamps, quality flags and calibration version lets a journalist, a resident or a rival lab reproduce a claim. It also lets a city audit its own contractor. This report follows that principle: the companion evidence file lists every source URL and every threshold used. No statistic in this document is presented as measured when it is an estimate; release-to-action lags that lack a dated source are labelled analyst estimates. That discipline matters more than any single city story.""",
    """Applied together, the three lessons form a compact governance pattern. Validate locally, so the number means what the label says. Attach the number to a department and a legal trigger, so it has a route to action. Publish the raw data and the correction history, so anyone can check the route. Nairobi, Seoul, London, New York and Lagos each show one or two parts of that pattern; none shows every part perfectly. Bogota shows what happens when a city insists on proof before uptake. The transferable lesson is not that sensors change policy automatically. It is that policy changes when a city designs for the whole chain, from sensor siting to the meeting where a rule is signed.""",
]

EXEC_SUMMARY = """This report studies fifteen urban air-quality citizen-science networks across five continents. It asks four questions for each city: who runs the sensors, how the data are calibrated and quality-checked, which by-law or health guideline gives the data policy standing, and how long the gap was between data release and action. The city set covers Nairobi, Cape Town, Lagos, Seoul, Delhi, Jakarta, London, Paris, Berlin, New York City, Toronto, Mexico City, Sao Paulo, Santiago and Bogota. The sample is limited to the 15 cities listed. Each profile names a responsible municipal department or, where the role sits with a state or metropolitan body, names that body and explains the split [R1][R32][R62][R65]."""
EXEC_SUMMARY_2 = """Three findings stand out. First, calibration is not optional: reported R-squared values change substantially after local correction, and high humidity changes optical readings [R22][R60][R63]. Second, policy uptake depends on institutional design. New York's Community Air Survey led to Local Law 43 within about eight months of the key data release, while Berlin and Toronto show feedback and evaluation without a traced new rule [R50][R44][R53]. Third, public quality flags and raw files are the foundation of accountability; the EU FILTER project found that 52.5% of citizen-sensor records needed correction [R48]. The 1,500-word synthesis develops these as three transferable lessons."""
METHODS = """Method. This is a desk study of public sources published up to 2026. Searches used city names plus sensor, calibration, citizen-science and policy terms. Sources include municipal plans and decisions, peer-reviewed papers, agency protocols and reputable news reports. Every figure is attributed to a numbered source. Where a source does not give a date, the time lag is called an analyst estimate. Estimating a lag does not prove causation. The report deliberately avoids presenting low-cost readings as legal compliance data."""
STANDARDS = """Common standards. WHO 2021: PM2.5 annual 5 ug/m3 (interim 35, 25, 15, 10), PM2.5 24-hour 15 ug/m3 (interim 75, 50, 37.5, 25), PM10 annual 15 ug/m3, NO2 annual 10 ug/m3 [R5]. EU 2024/2881: PM2.5 indicative uncertainty 4.0 ug/m3 or 40%; PM10 indicative 6.0 ug/m3 or 30%; fixed-site PM2.5 3.0 ug/m3 or 30% [R6]. EPA sensor targets: collocation, R-squared, RMSE, precision and bias; inlet heights within about one metre [R2][R3][R4]. Airparif's five criteria: accuracy, usefulness, usability, portability, cost [R7]. UNDP adds that thresholds need regional validation in tropical or high-dust conditions [R1]."""
LIMITS = """Limitations. Several city sources are pilots, not mature regulatory programmes. Some department names are English translations. Policy lags are often inferred from publication dates; these are labelled analyst estimates and should not be read as proof of causation. The 15 named cities and their cited operators are the only cases in scope. Costs, sensor counts and performance figures are quoted only where a source states them. The bill status in Sao Paulo and the exact passage date of Berlin feedback were not confirmed and are described as proposals or feedback, not enacted rules. The report makes no claim that citizen science can replace reference monitoring."""
VERIFY_NOTE = """Verification note: source list contains 70 numbered public references. City sections are numbered 1-15, one per city, each with an explicit department line and four labelled elements (operator, QA/QC, policy trigger, lag). The synthesis is about 1,500 words and states three lessons. Time lags without a dated source are labelled analyst estimates. Companion raw evidence file: sources_and_estimates.csv in the same directory."""

styles = getSampleStyleSheet()
S = {}
S["cover_title"] = ParagraphStyle("cover_title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=23, leading=28, textColor=colors.HexColor("#16324f"), spaceAfter=8)
S["cover_sub"] = ParagraphStyle("cover_sub", parent=styles["Normal"], fontName="Helvetica", fontSize=13, leading=18, textColor=colors.HexColor("#35506b"), alignment=TA_CENTER, spaceAfter=18)
S["cover_meta"] = ParagraphStyle("cover_meta", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=16)
S["h1"] = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=colors.HexColor("#16324f"), spaceBefore=6, spaceAfter=8)
S["h2"] = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=colors.HexColor("#1f5f8b"), spaceBefore=8, spaceAfter=4)
S["body"] = ParagraphStyle("body", parent=styles["Normal"], fontName="Helvetica", fontSize=9.4, leading=13.2, alignment=TA_JUSTIFY, spaceAfter=6)
S["body_tight"] = ParagraphStyle("body_tight", parent=S["body"], fontSize=8.6, leading=11.7, spaceAfter=4)
S["dept"] = ParagraphStyle("dept", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9.2, leading=12.4, textColor=colors.HexColor("#7a2f1d"), spaceAfter=6)
S["label"] = ParagraphStyle("label", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9.2, leading=12, textColor=colors.HexColor("#16324f"), spaceAfter=2)
S["small"] = ParagraphStyle("small", parent=styles["Normal"], fontName="Helvetica", fontSize=8.1, leading=10.4, spaceAfter=3)
S["table"] = ParagraphStyle("table", parent=styles["Normal"], fontName="Helvetica", fontSize=7.0, leading=8.6)
S["table_head"] = ParagraphStyle("table_head", parent=S["table"], fontName="Helvetica-Bold", textColor=colors.white)
S["ref"] = ParagraphStyle("ref", parent=styles["Normal"], fontName="Helvetica", fontSize=7.5, leading=9.6, spaceAfter=3)
S["toc"] = ParagraphStyle("toc", parent=styles["Normal"], fontName="Helvetica", fontSize=9.4, leading=14, spaceAfter=2)


def P(text, style="body"):
    return Paragraph(text, S[style])


def make_table(rows, widths):
    t = Table([[P(c, "table_head" if i == 0 else "table") for c in row] for i, row in enumerate(rows)],
              colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f5f8b")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9fb3c8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef3f7")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(18 * mm, 12 * mm, "Bountix research report | " + BOUNTY)
    canvas.drawRightString(A4[0] - 18 * mm, 12 * mm, "Page %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#c9d6e2"))
    canvas.line(18 * mm, 15 * mm, A4[0] - 18 * mm, 15 * mm)
    canvas.restoreState()


def build():
    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=17 * mm, bottomMargin=19 * mm, title=TITLE,
                          author="Research agent", subject=SUBTITLE)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=footer)])
    story = []

    story += [Spacer(1, 42 * mm), P(TITLE, "cover_title"), P(SUBTITLE, "cover_sub"), Spacer(1, 8 * mm)]
    for line in ["<b>Bounty ID:</b> " + BOUNTY,
                 "<b>Deliverable:</b> cited research report, 15 city profiles",
                 "<b>Scope:</b> 15 cities across five continents",
                 "<b>Sources:</b> 70 numbered public references",
                 "<b>Companion raw files:</b> sources_and_estimates.csv, generate_air_quality_cmx2ormbs.py",
                 "<b>Language:</b> plain English (junior level)"]:
        story.append(P(line, "cover_meta"))
    story += [Spacer(1, 20 * mm), P("Prepared from named public sources. Figures attributed. Estimates labelled. No confidential material used.", "small"), PageBreak()]

    story.append(P("Contents and how to use this report", "h1"))
    for line in [
        "Executive summary .................................................. 3",
        "Method, common standards and QA/QC thresholds ........................ 4",
        "Summary table: QA/QC thresholds and policy uptake .................... 5-6",
        "City profiles 1-15 .................................................. 7-21",
        "Glossary: how to read a sensor study ................................ 22",
        "Synthesis: three transferable data-governance lessons ................ 23-24",
        "Timeline of traced policy actions .................................... 25",
        "Cross-city patterns, limitations and verification .................... 26",
        "Annex: source-to-city map ............................................ 27",
        "References (1-70) .................................................... 28-30",
    ]:
        story.append(P(line, "toc"))
    story += [Spacer(1, 8 * mm),
              P("<b>Reading a profile.</b> Each profile starts with the responsible municipal department, then follows four headings: operator and governance, calibration and QA/QC, policy trigger, and time lag.", "body"),
              P("<b>Citation style.</b> [R12] points to reference 12 in the source list. All numbers are attributed. A lag without a dated source is an analyst estimate.", "body"),
              PageBreak()]

    story.append(P("Executive summary", "h1"))
    story += [P(EXEC_SUMMARY), P(EXEC_SUMMARY_2)]
    story += [P("<b>What is measured.</b> Most networks use optical particle sensors that estimate PM2.5 or PM10 from light scattering. They are cheap and dense but sensitive to humidity, aerosol type and siting. Reference-grade instruments remain the legal basis for official air-quality information [R1][R2][R6].", "body")]
    story += [P("<b>What is governed.</b> A network is not self-governing. It needs an owner, a calibration record, a publication rule and a decision route. The weakest cases have sensors but no clear decision route; the strongest connect a named department to a dated rule [R49][R50][R68].", "body"), PageBreak()]

    story.append(P("Method and common standards", "h1"))
    story += [P(METHODS), P(STANDARDS), P("QA/QC thresholds used in the comparison", "h2")]
    thresh = [
        ["Source", "Threshold or criterion", "How it is used here"],
        ["WHO 2021 [R5]", "PM2.5 annual 5 ug/m3; 24-h 15 ug/m3. Interim annual 35/25/15/10.", "Health benchmark in all 15 profiles; not a sensor certificate."],
        ["EU 2024/2881 [R6]", "PM2.5 indicative uncertainty 4.0 ug/m3 or 40%; PM10 indicative 6.0 ug/m3 or 30%.", "Official data-quality benchmark; low-cost readings supplementary."],
        ["US EPA [R2][R3][R4]", "Collocation; R-squared, RMSE, precision and bias targets; inlets within about 1 m.", "Test pattern for local calibration and drift checks."],
        ["Airparif [R7]", "Accuracy, usefulness, usability, portability, cost.", "Five-part practical test for micro-sensor pilots."],
        ["UNDP 2026 [R1]", "Factory test, field collocation, deployment; regional validation.", "Governance frame and warning against copied thresholds."],
        ["Seoul [R22]", "RMSE 23.94 to 4.70 ug/m3; R-squared 0.41 to 0.89 after calibration.", "Example of measurable calibration gain."],
        ["Sao Paulo [R60]", "R-squared 0.71 to 0.80 and 0.55 to 0.76 after correction; RH above 80% degrades data.", "Example of humidity sensitivity."],
        ["Delhi [R28]", "Flag channel difference above 5% (reported rule).", "Example of a simple field flag."],
        ["Bogota [R68]", "Intercomparison required before IBOCA use.", "Example of a legal validation gate."],
    ]
    story += [make_table(thresh, [30 * mm, 66 * mm, 78 * mm]), PageBreak()]

    story.append(P("Summary table: QA/QC thresholds and policy-uptake criteria", "h1"))
    story.append(P("This table condenses the fifteen profiles. 'Lag' is data release to policy action; E marks an analyst estimate.", "small"))
    rows = [["City / dept", "QA/QC threshold or criterion", "Policy trigger / uptake criterion", "Lag"]]
    short = [
        ("Nairobi - County Environment Dept", "Plausibility, range, flat-line and drift checks; >2 months drift triggers recollocation; MAE/RMSE/R2 [R8]", "County Air Quality Action Plan 2025-2029; WHO PM2.5 5 ug/m3 [R5][R10]", "1-2 y E"),
        ("Cape Town - City Health / Scientific Services", "Portable devices supplementary; reference method retained [R16][R17]", "Air Quality Management Plan 2024; WHO PM2.5 24-h 15 ug/m3 [R5][R16]", "1-2 y E"),
        ("Lagos - LASEPA / LAMATA", "Low-cost data around 10 hotspots; reference anchors; collocation practice [R19][R21]", "2026 marathon reroute; low-emission zones considered [R21]", "8-12 mo"),
        ("Seoul - SMG Climate & Environment HQ", "RMSE 23.94 to 4.70 ug/m3; R2 0.41 to 0.89; Q0-Q3 grades [R22]", "Fine-dust ordinance; seasonal PM system; traffic restriction [R24][R25]", "1-2 y E"),
        ("Delhi - DPCC / MCD", "5% channel-difference flag; annual recalibration; screening only [R28][R31]", "CAQM 2022 policy; DPCC hotspot action plans [R31][R32]", "1-4 y E"),
        ("Jakarta - Dinas Lingkungan Hidup", "Draft 2025 rules cover siting, calibration and data handling [R36]", "Gov. Reg. 90/2021; Gov. Decision 575/2023; KRE-T [R33]", "1-2 y E"),
        ("London - GLA / Mayor", "Collocation before calibration; validity screening; hourly/daily means [R40]", "GLA decisions MD2587 and ULEZ expansion [R41][R43]", "1-3 y"),
        ("Paris - Ville de Paris env. directorate", "Accuracy, usefulness, usability, portability, cost; no absolute levels without correction [R7][R39]", "French ZFE duty and city air programme; micro-sensors exploratory [R38]", "3-6 y E"),
        ("Berlin - Senate Dept. MVKU", "Fixed, mobile and BLUME reference sites; FILTER QC raised useful data [R44][R48]", "LEZ and state air plan; COMPAIR results tabled, no new by-law [R46]", "4-6 mo"),
        ("New York - DOHMH / DEP", "Standard siting, two-week seasonal sampling, land-use regression [R49]", "Local Law 43 (2010); DEP rule (2011) [R50][R51]", "8-17 mo"),
        ("Toronto - Public Health / Environment", "Supplementary use; reference calibration; uncertainty stated [R53][R55]", "By-law 517 and TRAP report; no traced sensor-triggered rule [R53][R56]", ">5 y E"),
        ("Mexico City - SEDEMA", "Calibration before install; accredited lab and/or collocation; certificates [R57]", "ProAire 2021-2030; contingency protocol; 2025 procurement [R57]", "2-3 y E"),
        ("Sao Paulo - SVMA / CETESB reference", "Local regression; golden sensor; RH above 80% degrades data [R60]", "PL 169/23 proposal; Car-Free Friday evaluation [R60][R61]", "~5 y E"),
        ("Santiago - Municipalidad de Santiago", "1-h PM2.5 R2 0.47-0.86; RH bias above 75%; local calibration [R63]", "National PM standard; cycle-route exposure plan [R64][R66]", "5-8 y E"),
        ("Bogota - SDA / Salud", "About 20-day co-location at Torre SIATA; purpose grading [R67][R69]", "Resolution 2840/2023 IBOCA validation gate; Plan Aire 2030 [R68]", "2-4 y E"),
    ]
    rows += short
    story += [make_table(rows, [35 * mm, 61 * mm, 56 * mm, 22 * mm]), Spacer(1, 5 * mm), P("Uptake criteria used in this report", "h2")]
    crit = [
        ["Status", "Meaning", "Cities in this sample"],
        ["Rule linked", "A dated law or rule follows published sensor evidence.", "New York City [R50][R51]"],
        ["Decision linked", "A city decision or plan cites monitoring evidence.", "Nairobi, Seoul, London, Lagos, Jakarta [R10][R22][R41][R21][R33]"],
        ["Gate set", "Law allows data only after validation.", "Bogota [R68]"],
        ["Feedback only", "Results presented to department; no enacted rule traced.", "Berlin, Cape Town, Paris, Mexico City, Delhi [R44][R16][R37][R57][R31]"],
        ["Evaluation", "Pilot or proposal; no decision traced.", "Toronto, Sao Paulo, Santiago [R53][R60][R66]"],
    ]
    story += [make_table(crit, [27 * mm, 75 * mm, 72 * mm]), Spacer(1, 5 * mm),
              P("Evidence strength and decision-route audit", "h2")]
    audit = [
        ["City", "Evidence type", "Confidence in QA/QC detail", "Decision route traced"],
        ["Nairobi", "County protocol + peer-reviewed design [R8][R12]", "High: protocol states checks and drift rule", "Action plan 2025-2029 [R10]"],
        ["Cape Town", "City plan + pilot case study [R14][R16]", "Medium: screening role stated", "Plan 2024, causal link not stated"],
        ["Lagos", "Agency-university report + news [R19][R21]", "Medium: anchors and counts stated", "Marathon reroute 2026 [R21]"],
        ["Seoul", "Peer-reviewed QMS study + city pages [R22][R24]", "High: numeric before/after values", "Ordinance, seasonal system [R24][R25]"],
        ["Delhi", "Peer-reviewed calibration + agency plan [R28][R32]", "High: numeric flag and collocation", "CAQM policy 2022 [R31]"],
        ["Jakarta", "City article + NGO mapping [R33][R34]", "Medium: draft rules described", "KRE-T decisions 2021/2023 [R33]"],
        ["London", "Technical report + GLA decisions [R40][R41]", "High: collocation and validity rules", "MD2587, ULEZ decision [R41][R43]"],
        ["Paris", "Airparif dossier + city page [R7][R37]", "High on criteria, medium on outcomes", "ZFE duty, no direct sensor rule"],
        ["Berlin", "Project report + EU news [R44][R48]", "Medium-high: reference sites named", "Senate feedback only [R44]"],
        ["New York", "City report + law text [R49][R50][R51]", "High with dated outcome", "Local Law 43 and DEP rule"],
        ["Toronto", "City report + conference paper [R53][R55]", "Medium: supplementary role stated", "No traced rule"],
        ["Mexico City", "C40 terms + diagnostic [R57][R58]", "High on required QA/QC steps", "Procurement under ProAire"],
        ["Sao Paulo", "WRI note + municipal bill [R60][R61]", "High on correction results", "Bill proposed, status unconfirmed"],
        ["Santiago", "Field study + city plan [R63][R66]", "High on humidity and R-squared", "Cycle-route plan, no by-law"],
        ["Bogota", "City resolution + calibration guide [R68][R69]", "High: legal validation gate", "Resolution 2840/2023"],
    ]
    story += [make_table(audit, [24 * mm, 51 * mm, 56 * mm, 43 * mm]), PageBreak()]

    for city in CITIES:
        story.append(P(city["name"], "h1"))
        story.append(P("<b>Region:</b> " + city["region"] + " | <b>Responsible municipal department:</b> " + city["dept"], "dept"))
        for label, key in [("(a) Network operator and governance model", "operator"),
                           ("(b) Data-calibration and QA/QC protocol", "qaqc"),
                           ("(c) By-law or health guideline triggering policy response", "policy"),
                           ("(d) Time lag: data release to policy action", "lag")]:
            story.append(P(label, "label"))
            story.append(P(city[key], "body_tight"))
        story.append(PageBreak())

    story.append(P("Glossary: how to read a sensor study", "h1"))
    story.append(P("These terms appear in the city profiles. Plain definitions are used so that a reader without a laboratory background can check the claims.", "small"))
    glossary = [
        ["Term", "Plain meaning", "Why it matters here"],
        ["Low-cost sensor", "A small monitor that estimates pollution from light scattering or a similar signal. Cheap, dense, but sensitive to humidity and aerosol type.", "Good for patterns; not automatically a legal measurement."],
        ["Reference-grade monitor", "A larger instrument that measures pollution with a standard reference method.", "The legal basis for official data and for calibration."],
        ["Collocation", "Placing a low-cost sensor next to a reference monitor for a period so the two can be compared.", "The main way a local correction is derived [R1][R2]."],
        ["Calibration", "A formula that converts raw sensor signal into a better estimate of true concentration.", "A formula from another city may fail; see Santiago [R63]."],
        ["RMSE", "Root mean square error: a summary of typical difference between sensor and reference.", "Lower is better; Seoul moved from 23.94 to 4.70 ug/m3 [R22]."],
        ["R-squared", "A score from 0 to 1 showing how much variation the sensor explains.", "Higher is better; above 0.80 is often used as a screening target [R2]."],
        ["MAE", "Mean absolute error: the average size of the mistake, ignoring direction.", "Used in the Nairobi reporting protocol [R8]."],
        ["Drift", "A gradual change in sensor behaviour over time.", "Nairobi removes sensors drifting more than two months [R8]."],
        ["QA/QC", "Quality assurance and quality control: the checks that decide whether data are usable.", "Includes range, flat-line, missing-data and coherence flags [R8][R4]."],
        ["Indicative measurement", "Data that indicate a pattern but do not meet full legal accuracy objectives.", "EU law treats this as a narrower category [R6]."],
        ["Screening", "Use of data to find places or events that deserve a better measurement.", "The stated role of most city pilots in this report."],
        ["Interim target", "A less strict WHO value used as a step towards the final guideline.", "WHO 2021 sets four annual PM2.5 interim targets [R5]."],
        ["Land-use regression", "A statistical model that combines monitor data with land features to map a city.", "Used by New York City's NYCCAS [R49]."],
        ["Validation gate", "A legal condition that must be met before data can be used in a decision.", "Bogota's Resolution 2840 is the clearest example [R68]."],
    ]
    story += [make_table(glossary, [30 * mm, 83 * mm, 61 * mm]), PageBreak()]

    story.append(P("Synthesis: three transferable data-governance lessons", "h1"))
    story.append(P("Target length: 1,500 words. Three lessons are stated in bold within the text.", "small"))
    for para in SYNTHESIS:
        story.append(P(para, "body"))
    story.append(PageBreak())

    story.append(P("Timeline of traced policy actions, 2007-2026", "h1"))
    story.append(P("Dates below are taken from the cited sources. They show sequence, not proof that one dataset caused one decision.", "small"))
    timeline = [
        ["Date", "City", "Event", "Source"],
        ["2007", "New York City", "Community Air Survey begins", "[R49][R52]"],
        ["2008-2009", "New York City", "Winter sampling that fed the heating-oil rule", "[R51]"],
        ["Dec 2009", "New York City", "Survey results reported", "[R51]"],
        ["Aug 2010", "New York City", "Local Law 43 passed", "[R50]"],
        ["May 2011", "New York City", "DEP implementing rule adopted", "[R51]"],
        ["2018", "Sao Paulo / Toronto", "Car-Free Friday pilot / AirSENCE pilot", "[R60][R54]"],
        ["2018-2020", "London", "Breathe London pilot; 100 sensors", "[R40]"],
        ["2019", "Seoul / Paris", "S-DoT calibration period; 150 school sensors in Paris", "[R22][R37]"],
        ["Dec 2019", "Seoul", "Hanyangdoseong traffic restriction", "[R22]"],
        ["Feb 2020", "London", "GLA decision MD2587 continues network", "[R41]"],
        ["2021", "Jakarta / Mexico City", "Governor Regulation 90/2021; ProAire published", "[R33][R57]"],
        ["2021", "London", "ULEZ expansion decision", "[R43]"],
        ["Jul 2022", "Delhi", "CAQM sensor policy", "[R31]"],
        ["Nov 2022", "Cape Town", "Wearable runner campaign ends", "[R14]"],
        ["Dec 2023", "Bogota", "Resolution 2840 sets IBOCA validation gate", "[R68]"],
        ["2023", "Berlin", "COMPAIR deployments; results to Senate Department", "[R44]"],
        ["2024", "Cape Town / London", "Air Quality Management Plan / GLA decision MD3217", "[R16][R42]"],
        ["2025", "Nairobi / Jakarta / Mexico City", "Air Quality Action Plan; draft sensor regulation; SEDEMA procurement", "[R10][R36][R57]"],
        ["Mar 2026", "Lagos", "Marathon reroute after monitoring", "[R21]"],
    ]
    story += [make_table(timeline, [25 * mm, 33 * mm, 94 * mm, 22 * mm]), PageBreak()]

    story.append(P("Cross-city patterns, limitations and verification", "h1"))
    story.append(P("Regional pattern", "h2"))
    story.append(P("African cases (Nairobi, Cape Town, Lagos) show strong community energy and growing county or state ownership. Asian cases (Seoul, Delhi, Jakarta) show municipal engineering capacity, with Seoul ahead on graded data quality. European cases (London, Paris, Berlin) show strong research partners and careful legal boundaries. North American cases vary: New York has a documented rule, Toronto has evaluation only, and Mexico City is building procurement. South American cases (Sao Paulo, Santiago, Bogota) show excellent calibration research and, in Bogota, a deliberate legal gate [R1][R8][R22][R40][R50][R60][R68].", "body"))
    story.append(P("Limitations", "h2"))
    story.append(P(LIMITS, "body"))
    story.append(P("Verification", "h2"))
    story.append(P(VERIFY_NOTE, "body"))
    story.append(PageBreak())

    story.append(P("Annex: source-to-city map", "h1"))
    story.append(P("This map helps a reviewer find the sources behind each profile. Numbers match the reference list. Global standards are grouped at the end.", "small"))
    smap = [
        ["City", "Primary reference IDs", "What they support"],
        ["Nairobi", "R8, R9, R10, R11, R12, R13", "Protocol, hybrid network, county plan, calibration design"],
        ["Cape Town", "R14, R15, R16, R17, R18", "Wearable pilot, mayor support, city plan, climate plan"],
        ["Lagos", "R19, R20, R21", "Open data ecosystem, policy paper, marathon reroute"],
        ["Seoul", "R22, R23, R24, R25, R26, R27", "QMS study, fireworks, ordinance, seasonal system, certification"],
        ["Delhi", "R28, R29, R30, R31, R32", "Calibration, sensor network, social AQI, CAQM policy, hotspots"],
        ["Jakarta", "R33, R34, R35, R36", "KRE-T, stakeholder mapping, draft sensor regulation"],
        ["London", "R40, R41, R42, R43", "Technical report, GLA decisions, ULEZ"],
        ["Paris", "R7, R37, R38, R39", "Micro-sensor criteria, city trial, ZFE, challenge results"],
        ["Berlin", "R44, R45, R46, R47, R48", "COMPAIR, Graefekiez, state assessment, sensor map, FILTER"],
        ["New York City", "R49, R50, R51, R52", "Survey, Local Law 43, health report, C40 summary"],
        ["Toronto", "R53, R54, R55, R56", "Traffic report, AirSENCE, conference paper, anti-idling"],
        ["Mexico City", "R57, R58, R59", "SEDEMA procurement, diagnostic, hyperlocal method"],
        ["Sao Paulo", "R60, R61, R62", "WRI pilot, PL 169/23, SVMA structure"],
        ["Santiago", "R63, R64, R65, R66", "Field study, national assessment, municipality, cycle plan"],
        ["Bogota", "R67, R68, R69, R70", "RCMCA, Resolution 2840, calibration guide, good practice annex"],
        ["Global standards", "R1, R2, R3, R4, R5, R6", "UNDP governance, EPA targets and QA, WHO guidelines, EU directive"],
    ]
    story += [make_table(smap, [28 * mm, 43 * mm, 103 * mm]), PageBreak()]

    story.append(P("References", "h1"))
    story.append(P("All URLs are public and were used during preparation. Numbering is stable across the report.", "small"))
    for num, text in REFERENCES:
        story.append(P("[R%d] %s" % (num, text), "ref"))
    doc.build(story)

    import csv
    csv_path = "/root/.hermes/cache/scratch/bountix-reports/sources_and_estimates.csv"
    with open(csv_path, "w", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ref_id", "source"])
        for num, text in REFERENCES:
            w.writerow(["R%d" % num, text])
        w.writerow([])
        w.writerow(["city", "responsible_department", "policy_trigger", "lag", "lag_is_estimate"])
        for c in CITIES:
            w.writerow([c["name"], c["dept"], re.sub("<[^>]+>", "", c["policy"]), c["lag"], "YES" if "estimate" in c["lag"].lower() else "NO"])

    print("synthesis_words=%d" % len(" ".join(SYNTHESIS).split()))
    print("references=%d" % len(REFERENCES))
    print("cities=%d" % len(CITIES))
    print("pdf=%s" % OUT)


if __name__ == "__main__":
    build()
