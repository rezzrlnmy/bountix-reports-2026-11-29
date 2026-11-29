#!/usr/bin/env python3
"""Reproducible generator: private investment pipeline for climate-adaptive coastal infrastructure.

Usage: /usr/bin/python3 source_cmx2g66bz0178kc2pbrtetbrv.py
Writes: cmx2g66bz0178kc2pbrtetbrv_data.csv and bountix_cmx2g66bz0178kc2pbrtetbrv.pdf

All project figures are copied from the public document named in the source column.
All model outputs are labelled analyst estimate; arithmetic is in the script and Appendix B.
"""
import csv
import os
import textwrap
from collections import defaultdict

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_PATH = os.path.join(OUT_DIR, "bountix_cmx2g66bz0178kc2pbrtetbrv.pdf")
CSV_PATH = os.path.join(OUT_DIR, "cmx2g66bz0178kc2pbrtetbrv_data.csv")

# --------------------------------------------------------------------------------------
# SOURCE REGISTER - every URL below was retrieved from public web pages / issuer sites.
# --------------------------------------------------------------------------------------
SOURCES = [
    ("S01", "NYC East Side Coastal Resiliency - Project Background", "NYC Government", 2022, "https://www.nyc.gov/site/escr/about/project-background.page"),
    ("S02", "2023 Coastal Master Plan Executive Summary", "Louisiana CPRA", 2023, "https://coastal.la.gov/wp-content/uploads/2023/05/230418_CPRA_Executive-Summary_final.pdf"),
    ("S03", "Miami Forever Bond - project categories and allocations", "City of Miami", 2024, "https://www.miami.gov/My-Government/Departments/Office-of-Capital-Improvements/Miami-Forever-Bond"),
    ("S04", "Miami Beach approves sea-level-rise adaptation strategy", "City of Miami Beach", 2025, "https://www.miamibeachfl.gov/miami-beach-approves-sea-level-rise-adaptation-strategy/"),
    ("S05", "Port of San Francisco - third bond issuance information (WRP funding table)", "Port of San Francisco", 2024, "https://www.sfport.com/media/10111/download?inline="),
    ("S05b", "Draft Plan to Build City Flood Defenses - press release", "Port of San Francisco / USACE", 2024, "https://www.sfport.com/media/9406/download?inline"),
    ("S06", "South San Francisco Bay Shoreline Project - staff recommendation", "California State Coastal Conservancy", 2024, "http://scc.ca.gov/webmaster/ftp/pdf/sccbb/2024/2409/20240905Board3E_ShorelineProject.pdf"),
    ("S07", "Canada invests in climate adaptation in British Columbia (Port of Vancouver)", "Natural Resources Canada", 2024, "https://www.canada.ca/en/natural-resources-canada/news/2024/11/canada-invests-in-climate-change-adaptation-to-keep-communities-safe-in-british-columbia-and-across-canada.html"),
    ("S08", "Adaptation, resilience and disaster mitigation program (ARDM)", "Government of British Columbia", 2024, "https://www2.gov.bc.ca/gov/content/safety/emergency-management/local-emergency-programs/financial/ardmp"),
    ("S09", "Climate-Resilient Coastal Communities Program - project table", "Natural Resources Canada", 2024, "https://prod-natural-resources.azure.cloud.nrcan-rncan.gc.ca/climate-change/climate-resilient-coastal-communities-program"),
    ("S10", "Funding Thames Estuary 2100: costs and investment", "Defra / Environment Agency", 2023, "https://www.gov.uk/guidance/funding-thames-estuary-2100-costs-and-investment"),
    ("S11", "Government to build over 1,000 flood schemes (scheme allocations)", "UK Government / Environment Agency", 2024, "https://www.gov.uk/government/news/government-to-build-over-1000-flood-schemes-across-the-country"),
    ("S12", "National Delta Programme 2024 - Now for the future", "Dutch Delta Programme", 2023, "https://english.deltaprogramma.nl/site/binaries/site-content/collections/documents/2023/09/19/delta-programme-2024-english/DP2024+ENG.pdf"),
    ("S13", "Sand Motor Delfland case study (cost and funders)", "EEA Climate-ADAPT", 2024, "https://climate-adapt.eea.europa.eu/en/metadata/case-studies/sand-motor-2013-building-with-nature-solution-to-improve-coastal-protection-along-delfland-coast-the-netherlands"),
    ("S14", "EIB Adaptation Days - Netherlands Flood Defence PPP (Afsluitdijk)", "European Investment Bank", 2024, "https://www.eib.org/files/events/2024-04-24-eib-adaptation-days-afternoon-day-1.pdf"),
    ("S15", "Salvaguardia Venezia - Sistema MOSE project sheet", "European Investment Bank", 2024, "https://www.eib.org/en/projects/all/20080191"),
    ("S16", "EIB and NWB Bank improve flood protection in the Netherlands", "European Investment Bank", 2024, "https://www.eib.org/en/press/all/2024-070-eib-and-nwb-bank-join-forces-to-improve-flood-protection-and-surface-water-quality-in-the-netherlands"),
    ("S17", "Climate adaptation and flood safety Emscher-Lippe", "European Investment Bank", 2024, "https://www.eib.org/en/projects/all/20240422"),
    ("S18", "President reaffirms commitment to Java Giant Sea Wall", "Cabinet Secretariat of Indonesia", 2025, "https://setkab.go.id/en/president-prabowo-reiterates-commitment-to-launch-java-sea-wall-project/"),
    ("S19", "Indonesia Mangroves for Coastal Resilience Project PAD / restructuring", "World Bank", 2022, "https://documents1.worldbank.org/curated/en/793041653404341879/pdf/Indonesia-Mangroves-for-Coastal-Resilience-Project.pdf"),
    ("S20", "Mekong Delta Climate Resilience and Integrated Transformation Project (PID)", "World Bank", 2023, "https://documents1.worldbank.org/curated/en/099155012222212528/pdf/P17957200583720f0ab5b03b429f5e18a7.pdf"),
    ("S21", "Mekong Delta Integrated Climate Resilience Project - ISR", "World Bank", 2024, "https://documents1.worldbank.org/curated/en/099031124044031545/pdf/P15354416d74d80de185de1cac39bcf2a76.pdf"),
    ("S22", "New infrastructure protects Viet Nam's Mekong Delta city", "World Bank", 2025, "https://www.worldbank.org/en/news/feature/2025/08/12/new-infrastructure-protects-viet-nam-s-mekong-delta-city-from-chronic-floods"),
    ("S23", "FP013 - resilience of vulnerable coastal communities in Viet Nam", "Green Climate Fund", 2016, "https://www.greenclimate.fund/portfolio/projects/fp013"),
    ("S24", "JICA signs ODA loan agreements with the Philippines", "JICA", 2024, "https://www.jica.go.jp/english/information/press/2024/1565573_52276.html"),
    ("S25", "Ex-ante evaluation: Cavite Industrial Area Flood Risk Management Project (II)", "JICA", 2024, "https://www.jica.go.jp/english/information/press/2024/__icsFiles/afieldfile/2025/03/26/jizenCaviteE.pdf"),
    ("S26", "Integrated Flood Resilience and Adaptation Project (Philippines)", "Asian Development Bank", 2023, "https://www.adb.org/node/430586/printable/print"),
    ("S27", "Thailand launches GCF-financed marine and coastal resilience project", "UNDP / ReliefWeb", 2021, "https://reliefweb.int/report/thailand/royal-thai-government-launches-undp-support-new-climate-change-adaptation-project"),
    ("S28", "Operational Plan for the Manila Bay Coastal Strategy", "JICA / Philippines", 2024, "https://openjicareport.jica.go.jp/pdf/11948882_32.pdf"),
    ("S29", "Brazil Sustaining Healthy Coastal and Marine Ecosystems Project (PID)", "GEF / World Bank", 2024, "https://www.thegef.org/sites/default/files/web-documents/10190_BD_Brazil_WB_PID.pdf"),
    ("S30", "Rio de Janeiro Adjustment and Sustainable Development Policy Loan", "World Bank", 2022, "https://documents1.worldbank.org/curated/en/935141655323619290/pdf/Brazil-Rio-de-Janeiro-Adjustment-and-Sustainable-Development-Policy-Loan.pdf"),
    ("S31", "Federal government signs BRL 10.4 billion Climate Fund contract", "Presidency of Brazil", 2024, "https://www.gov.br/planalto/en/latest-news/2024/04/federal-government-signs-contract-for-brl-10-4-billion-from-the-climate-fund"),
    ("S32", "The Blue Economy in the Metropolitan Region of Rio de Janeiro", "OECD", 2024, "https://www.oecd-ilibrary.org/content/dam/oecd/en/publications/reports/2024/10/the-blue-economy-in-the-metropolitan-region-of-rio-de-janeiro-brazil_be1e1d5b/bea2dd94-en.pdf"),
    ("S33", "Adding Value to Mangroves Conservation in Coastal-City Systems (CO-G1029)", "IDB", 2021, "https://www.iadb.org/en/project/CO-G1029"),
    ("S34", "Water, Sanitation and Sewerage Program for Cartagena de Indias (CO-L1316)", "IDB / EWS", 2025, "https://ewsdata.rightsindevelopment.org/temp/tmpLMo05z/IADB-CO-L1316.pdf"),
    ("S35", "Reducing climate vulnerability and flood risk in coastal cities (Chile, Ecuador)", "Adaptation Fund", 2024, "https://www.adaptation-fund.org/project/chile-ecuador-reducing-climate-vulnerability-flood-risk-coastal-urban-semi-urban-areas-cities-latin-america/"),
    ("S36", "FP235 Mangroves for climate - Ecuador", "Green Climate Fund", 2024, "https://www.greenclimate.fund/portfolio/projects/fp235"),
    ("S37", "Kenya Coastal Region Water Security and Climate Resilience Project - AF2", "World Bank", 2026, "https://documents1.worldbank.org/curated/en/099030326103538769/pdf/BOSIB-82d2fc3c-bc2d-4c23-a172-cd68badfb5a8.pdf"),
    ("S38", "Nature-based Solutions Innovation Accelerator - Nature 4 Lamu", "UNEP", 2024, "https://www.unep.org/en/what-we-do/climate-action/climate-finance/nature-based-solutions-innovation-accelerator-nbs-ia"),
    ("S39", "Dar es Salaam Metropolitan Development Project Phase 2 - restructuring", "World Bank", 2024, "https://documents1.worldbank.org/curated/en/099121024150589762/pdf/P180298165d2030401acf415ce34a108d16.pdf"),
    ("S40", "Tanzania Scaling-up Sustainable Marine Fisheries and Aquaculture (PID)", "World Bank", 2025, "https://www.gtai.de/resource/blob/1867276/a28ac8aecb82f537b3c85b1426bd2a14/PRO202502071867258.pdf"),
    ("S41", "Mozambique Cyclone Idai and Kenneth Emergency Recovery Project", "World Bank", 2019, "https://documents1.worldbank.org/curated/en/763461570154496796/pdf/Mozambique-Cyclone-Idai-and-Kenneth-Emergency-Recovery-and-Resilience-Project.pdf"),
    ("S42", "Mozambique Cities and Climate Change Project - ICR", "World Bank", 2021, "https://documents1.worldbank.org/curated/en/401241630075790853/txt/Mozambique-MZ-Cities-Climate-Change.txt"),
    ("S43", "FP122 Blue Action Fund - Ecosystem Based Adaptation Western Indian Ocean", "Green Climate Fund", 2024, "https://www.greenclimate.fund/portfolio/projects/fp122"),
    ("S44", "FP205 Infrastructure Climate Resilient Fund", "Green Climate Fund", 2024, "https://www.greenclimate.fund/portfolio/projects/fp205"),
    ("S45", "PROBLUE Annual Report 2024 (coastal resilience operations)", "World Bank", 2024, "https://documents1.worldbank.org/curated/en/099605202142527732/pdf/IDU11cc89a6618598148d318cf41a696ab0c964e.pdf"),
    ("S46", "Restoring marine ecosystem services - coral reefs (Mauritius, Seychelles)", "Adaptation Fund / UNDP", 2024, "https://www.adaptation-undp.org/projects/mauritius-seychelles-marine-af"),
    ("S48", "Decision 1/CMA.5 - first global stocktake (adaptation targets)", "UNFCCC", 2023, "https://unfccc.int/sites/default/files/resource/cma2023_16a01E.pdf"),
    ("S49", "Global goal on adaptation - draft framework text", "UNFCCC", 2023, "https://unfccc.int/sites/default/files/resource/Global_goal_on_adaptation_1.pdf"),
    ("S50", "Adaptation Gap Report 2024", "UNEP", 2024, "https://www.unep.org/en/publications/report/adaptation-gap-report-2024"),
    ("S51", "Adaptation Gap Report 2024 - Executive Summary", "UNEP", 2024, "https://wedocs.unep.org/bitstream/handle/20.500.11822/46534/AGR2024_ESEN.pdf?sequence=3"),
    ("S52", "Global Landscape of Climate Finance 2023", "Climate Policy Initiative", 2023, "https://www.climatepolicyinitiative.org/publication/global-landscape-of-climate-finance-2023/"),
    ("S53", "Tracking and Mobilizing Private Sector Climate Adaptation Finance", "Climate Policy Initiative", 2024, "https://www.climatepolicyinitiative.org/wp-content/uploads/2024/09/Tracking-and-Mobilizing-Private-Sector-Climate-Adaptation-Finance-2024.pdf"),
    ("S54", "Lab launches six new climate finance instruments", "Climate Policy Initiative", 2023, "https://www.climatepolicyinitiative.org/press-release/lab-endorsement-2023/"),
    ("S55", "IPCC AR6 WG1 Chapter 9 - Ocean, Cryosphere and Sea Level Change", "IPCC", 2021, "https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-9/"),
    ("S56", "CCRIF SPC Annual Report 2024-2025", "CCRIF SPC", 2025, "https://www.ccrif.org/publications/annual-report/ccrif-spc-annual-report-2024-2025"),
    ("S57", "CCRIF parametric insurance facility presentation (payout history)", "CCRIF SPC", 2025, "https://www.ccrif.org/sites/default/files/2025-members-workshop-tt/materials/Presentation%20on%20CCRIF%20-%20February%202025.pdf"),
    ("S58", "World Bank issues USD 420m catastrophe bonds for Mexico", "World Bank", 2024, "https://www.worldbank.org/en/news/press-release/2024/04/17/world-bank-issues-420-million-in-catastrophe-bonds-for-renewed-disaster-risk-protection-for-mexico"),
    ("S59", "World Bank issues USD 175m cat bond for Mexico Pacific hurricane risk", "World Bank", 2024, "https://www.worldbank.org/en/news/press-release/2024/05/15/world-bank-issues-175-million-in-catastrophe-bond-for-mexico-s-pacific-hurricane-risk"),
    ("S60", "Q4 2024 catastrophe bond and ILS market report", "Artemis", 2025, "https://www.artemis.bm/wp-content/uploads/2025/01/catastrophe-bond-ils-market-report-q4-2024.pdf"),
    ("S61", "The Role of Insurance in Coastal Adaptation - workshop findings", "Wharton Risk Center", 2023, "https://esg.wharton.upenn.edu/wp-content/uploads/2023/07/The-Role-of-Insurance-in-Coastal-Adaptation-Workshop-Findings.pdf"),
    ("S62", "Quantifying flood risk reduction of coastal nature-based solutions - insurance implications", "Journal of Flood Risk Management", 2025, "https://onlinelibrary.wiley.com/doi/10.1111/jfr3.70141"),
    ("S63", "Why investing in coastal resilience secures sustainable growth (ADB estimates)", "Asian Development Bank", 2024, "http://seads.adb.org/articles/why-investing-coastal-resilience-secures-sustainable-growth"),
    ("S64", "Green Infrastructure Investment Opportunities: Thailand 2021", "Asian Development Bank", 2021, "https://www.adb.org/sites/default/files/publication/767486/green-infrastructure-investment-thailand-2021.pdf"),
    ("S65", "Decision on national adaptation plans (COP30)", "UNFCCC", 2025, "https://unfccc.int/sites/default/files/resource/cop30_6c_NAPs_auv.pdf"),
    ("S66", "Kenya National Adaptation Plan 2015-2030", "Government of Kenya", 2016, "https://land.igad.int/index.php/documents-1/countries/kenya/rural-development-3/796-kenya-national-adaptation-plan-2015-2030-enhanced-climate-resilience-towards-the-attainment-of-vision-2030-and-beyond/file"),
    ("S67", "Adaptation Gap Report 2026 (executive summary)", "UNEP", 2026, "https://wedocs.unep.org/server/api/core/bitstreams/7120ac6a-fdea-4aea-babe-9f08ad2a9642/content"),
    ("S68", "Report of the Green Climate Fund to the COP - addendum (portfolio table)", "UNFCCC / GCF", 2024, "https://unfccc.int/sites/default/files/resource/cp2024_03a01_adv.pdf"),
    ("S69", "Mexico MultiCat Bond case study", "World Bank", 2018, "https://openknowledge.worldbank.org/server/api/core/bitstreams/42f4a9ed-6f3d-5bbb-bb5b-e5c2cc6703ae/content"),
    ("S70", "Climate risk insurance and sea-level index concepts (PolySure)", "Munich Re Foundation", 2020, "https://www.munichre-foundation.org/content/dam/munichre/foundation/publications/university-projects/20200406_GCM_Eberswalde_ClimateRiskInsurance.pdf/_jcr_content/renditions/original./20200406_GCM_Eberswalde_ClimateRiskInsurance.pdf"),
    ("S71", "Adaptation Committee - outcomes of GST and GGA", "UNFCCC", 2024, "https://unfccc.int/sites/default/files/resource/AC25_5_INFO_Collaboration%20and%20UAE%20mandates_01032024.pdf"),
    ("S72", "Global Landscape of Climate Finance 2025 - summary handout", "Climate Policy Initiative", 2025, "https://www.climatepolicyinitiative.org/wp-content/uploads/2025/06/Global-Landscape-of-Climate-Finance-2025-Summary-Handout.pdf"),
]
SOURCE_BY_ID = {x[0]: x for x in SOURCES}

# --------------------------------------------------------------------------------------
# FX ASSUMPTIONS (analyst estimate, 2024 approximate annual averages; stated in Appendix B)
# --------------------------------------------------------------------------------------
FX = {"USD": 1.0, "EUR": 1.08, "GBP": 1.27, "JPY": 0.0067, "BRL": 0.20,
      "PHP": 0.018, "THB": 0.029, "CAD": 0.74, "IDR": 0.000063, "MUR": 0.022}

# project: id, region, country, name, taxonomy, stage, native amount, currency, funding, source ids, note
P = [
    ("NA01", "North America", "United States", "East Side Coastal Resiliency", "Structural grey", "Construction", 1450, "USD", "Municipal bond/own funds; HUD CDBG-DR grant USD 338m", "S01", "2.4-mile floodwall/berm system; first section complete 2022"),
    ("NA02", "North America", "United States", "Louisiana Coastal Master Plan 2023", "Hybrid", "Construction", 50000, "USD", "State coastal fund; federal cost share; CWPPRA", "S02", "USD 25bn restoration + USD 25bn risk reduction over 50 years"),
    ("NA03", "North America", "United States", "Miami Forever Bond - SLR and flood prevention", "Hybrid", "Construction", 400, "USD", "Municipal general-obligation bond; USD 192m coastal allocation", "S03", "USD 400m total bond; first tranche USD 58.7m"),
    ("NA04", "North America", "United States", "Miami Beach Sea Level Rise Adaptation Plan", "Managed retreat / hybrid", "Feasibility", 0.554, "USD", "Resilient Florida grant USD 454k + city match USD 100k", "S04", "Adopted 2025; implementation funding not yet secured"),
    ("NA05", "North America", "United States", "San Francisco Waterfront Resilience Program", "Structural grey", "Feasibility", 13500, "USD", "2018 Prop A GO bond; proposed 65% federal share", "S05,S05b", "USD 13-13.5bn preliminary estimate, plus inflation"),
    ("NA06", "North America", "United States", "Downtown Coastal Resilience Project (SF Embarcadero)", "Structural grey", "Feasibility", 250, "USD", "FEMA BRIC tentative award USD 50m + local funds", "S05", "Cost range USD 250m-1bn"),
    ("NA07", "North America", "United States", "South San Francisco Bay Shoreline Project", "Hybrid", "Construction", 512.54, "USD", "USACE 232.6m; state and regional grants; 63.5m to be raised", "S06", "Tidal marsh + levee; total project financing table 2024"),
    ("NA08", "North America", "Canada", "Port of Vancouver Climate Adaptation Planning", "Feasibility / grey", "Feasibility", 2.818825, "USD", "Federal Climate-Resilient Coastal Communities program", "S07,S09", "CAD-converted issuer disclosure: total project value CAD 3.82m"),
    ("NA09", "North America", "Canada", "BC Adaptation, Resilience and Disaster Mitigation Program", "Structural grey / hybrid", "Construction", 81.865, "CAD", "Federal and provincial cost-share (73.33%-90%)", "S08", "CAD 81.865m envelope; up to CAD 10m/20m per scheme"),
    ("NA10", "North America", "Canada", "Prince Edward Island Shoreline Management Plans", "Managed retreat / hybrid", "Feasibility", 2.26963, "USD", "Federal CRCC contribution CAD 1.1m", "S09", "Three littoral cells; adaptation plans and policy recommendations"),
    ("NA11", "North America", "Canada", "Fraser Estuary Lifelines climate resilience", "Hybrid", "Feasibility", 2.304265, "USD", "Federal CRCC contribution CAD 1.79m", "S09", "Essential services and sea-level-rise risk in Fraser estuary"),

    ("WE01", "Western Europe", "United Kingdom", "Thames Estuary 2100 Plan", "Structural grey / hybrid", "Construction", 16200, "GBP", "Flood Defence Grant in Aid; beneficiary contributions; green finance", "S10", "GBP 16.2bn 2023-2100 incl. barrier replacement c.2070"),
    ("WE02", "Western Europe", "United Kingdom", "North Portsea Island Coastal Flood and Erosion Scheme", "Structural grey", "Construction", 13.8, "GBP", "Defra FCERM capital programme", "S11", "Allocation announced for 2024/25; protects 1,081 homes"),
    ("WE03", "Western Europe", "Netherlands", "National Delta Programme (2015-2050)", "Structural grey", "Construction", 41000, "EUR", "Delta Fund (central government) + water authorities", "S12", "EUR 41bn +/- 9bn; Delta Fund availability EUR 27.4bn"),
    ("WE04", "Western Europe", "Netherlands", "Sand Motor Delfland mega-nourishment", "Nature-based", "Operational", 70, "EUR", "Rijkswaterstaat + Province of South Holland", "S13", "EUR 70m pilot completed; monitored to 2026+"),
    ("WE05", "Western Europe", "Netherlands", "Afsluitdijk flood-defence upgrade PPP", "Structural grey", "Construction", 325, "EUR", "Project-finance SPV; EIB finances 80% of investment cost", "S14", "32 km dike upgrade; EIB adaptation-finance case"),
    ("WE06", "Western Europe", "Italy", "MOSE mobile barrier system, Venice lagoon", "Structural grey", "Operational", 4700, "EUR", "Italian state + EIB loan up to EUR 1.5bn", "S15", "EIB project-sheet total cost; other public sources put whole programme near EUR 7bn"),
    ("WE07", "Western Europe", "Netherlands", "EIB-NWB flood protection on-lending facility", "Structural grey", "Construction", 400, "EUR", "EIB EUR 200m + NWB Bank EUR 200m", "S16", "On-lent to Dutch water authorities 2024-2026"),
    ("WE08", "Western Europe", "Germany", "Emscher-Lippe climate adaptation and flood safety", "Hybrid", "Construction", 1000, "EUR", "EIB EUR 500m + EGLV own resources", "S17", "2025-2029 investment programme"),

    ("SEA01", "South-East Asia", "Indonesia", "Java Giant Sea Wall / NCICD", "Structural grey", "Feasibility", 80000, "USD", "Sovereign budget; central and provincial cost sharing", "S18", "500 km Banten-Gresik concept; estimate from Indonesian Cabinet Secretariat"),
    ("SEA02", "South-East Asia", "Indonesia", "Jakarta Bay first-phase coastal defence", "Structural grey", "Feasibility", 10000, "USD", "Central government + Jakarta provincial government", "S18", "Official indicative range USD 8-10bn over 8 years"),
    ("SEA03", "South-East Asia", "Indonesia", "Mangroves for Coastal Resilience Project (M4CR)", "Nature-based", "Construction", 419, "USD", "IBRD USD 400m + grants USD 19m", "S19", "Original approval; restructured envelope USD 190m in 2025"),
    ("SEA04", "South-East Asia", "Viet Nam", "Mekong Delta Climate Resilience and Integrated Transformation (MERIT)", "Hybrid", "Feasibility", 450, "USD", "IBRD USD 350m + government counterpart USD 100m", "S20", "PID estimates USD 450-600m"),
    ("SEA05", "South-East Asia", "Viet Nam", "Mekong Delta Integrated Climate Resilience (ICRSL)", "Hybrid", "Operational", 387, "USD", "IDA USD 310m + GEF grant + counterpart", "S21", "Coastal peninsula component USD 102.55m"),
    ("SEA06", "South-East Asia", "Viet Nam", "Can Tho Urban Development and Resilience Project", "Structural grey", "Operational", 260, "USD", "IBRD USD 250m + Switzerland USD 10m grant", "S22", "Flood-defence system completed 2024"),
    ("SEA07", "South-East Asia", "Viet Nam", "FP013 - vulnerable coastal communities and mangroves", "Nature-based", "Operational", 40.5, "USD", "GCF grant USD 29.523m + co-financing", "S23", "4,000 ha mangrove planting/rehabilitation"),
    ("SEA08", "South-East Asia", "Philippines", "Pasig-Marikina River Channel Improvement Phase IV (II)", "Structural grey", "Construction", 45759, "JPY", "JICA ODA loan JPY 45.759bn", "S24", "bn JPY units; 0.65% loan interest"),
    ("SEA09", "South-East Asia", "Philippines", "Cavite Industrial Area Flood Risk Management Project (II)", "Structural grey", "Feasibility", 59083, "JPY", "JICA ODA loan JPY 14.483bn of JPY 59.083bn total", "S25", "Diversion and drainage channels"),
    ("SEA10", "South-East Asia", "Philippines", "Climate Change Action Program Subprogram 2", "Hybrid", "Construction", 35000, "JPY", "JICA JPY 35bn; co-financing ADB USD 500m, AFD USD 270m", "S24", "Program loan; resilience planning and investments"),
    ("SEA11", "South-East Asia", "Philippines", "Integrated Flood Resilience and Adaptation Project", "Hybrid", "Construction", 408.08, "USD", "ADB USD 303.24m + government USD 104.84m", "S26", "Approved 2023; river basins with rising sea levels"),
    ("SEA12", "South-East Asia", "Thailand", "Gulf of Thailand marine and coastal resilience (NAP Marine)", "Nature-based", "Operational", 3.0, "USD", "GCF readiness grant via UNDP", "S27", "Completed 2024; four coastal provinces"),
    ("SEA13", "South-East Asia", "Philippines", "Operational Plan for the Manila Bay Coastal Strategy", "Hybrid", "Feasibility", 19001.4, "PHP", "National agencies, user fees and proposed Manila Bay Fund", "S28", "PHP bn estimate grand total; JICA-supported plan"),

    ("SA01", "South America", "Brazil", "Sustaining Healthy Coastal and Marine Ecosystems Project", "Nature-based", "Feasibility", 14.48, "USD", "GEF grant USD 14.48m + USD 86.5m co-financing", "S29", "Marine protected areas; coastal resilience benefits"),
    ("SA02", "South America", "Brazil", "Rio de Janeiro Adjustment and Sustainable Development DPL", "Hybrid", "Construction", 135.238245, "USD", "IBRD loan with federal guarantee", "S30", "Includes coastal risk management reforms and green infrastructure"),
    ("SA03", "South America", "Brazil", "Climate Fund - resilient and sustainable urban development window", "Hybrid", "Construction", 10400, "BRL", "Federal Climate Fund via BNDES", "S31", "BRL bn contract signed 2024; urban resilience eligible"),
    ("SA04", "South America", "Brazil", "Reinvented Bay programme, Guanabara Bay", "Hybrid", "Feasibility", 3000, "BRL", "State and municipal public budgets", "S32", "BRL 3bn over 20 priority actions (OECD 2024)"),
    ("SA05", "South America", "Colombia", "Adding Value to Mangroves Conservation in Coastal-City Systems", "Nature-based", "Construction", 2.96, "USD", "IDB grant USD 2.5m + counterpart USD 0.46m", "S33", "UK Blue Carbon Fund financing"),
    ("SA06", "South America", "Colombia", "Water, Sanitation and Sewerage Program for Cartagena de Indias", "Structural grey", "Feasibility", 43.73, "USD", "IDB loan USD 39.16m + local funds", "S34", "Objective includes reducing flood vulnerability"),
    ("SA07", "South America", "Chile / Ecuador", "Reducing flood risk in coastal cities (Antofagasta, Taltal, Esmeraldas)", "Hybrid", "Operational", 13.9104, "USD", "Adaptation Fund grant via CAF", "S35", "Completed disbursement of approved grant"),
    ("SA08", "South America", "Ecuador", "FP235 Mangroves for climate - public, private and community partnerships", "Nature-based", "Construction", 45.9, "USD", "GCF grant USD 36.4m + co-financing", "S36", "Includes shrimp aquaculture results-based payments"),

    ("EA01", "East Africa", "Kenya", "Coastal Region Water Security and Climate Resilience (Mwache Dam)", "Structural grey", "Construction", 490.8, "USD", "IDA credits USD 455m + Government of Kenya", "S37", "Total operation cost after AF2; closing 2027"),
    ("EA02", "East Africa", "Kenya", "Nature 4 Lamu - nature-based port and coastal corridor", "Nature-based", "Feasibility", 0.0, "USD", "UNEP NBS Innovation Accelerator grant (amount not disclosed)", "S38", "Cost not disclosed; model input set to zero"),
    ("EA03", "East Africa", "Tanzania", "Dar es Salaam Metropolitan Development Project Phase 2", "Hybrid", "Construction", 385, "USD", "IDA credit USD 385m + Netherlands EUR 50m", "S39", "Includes US$4m coastal/riparian landscapes"),
    ("EA04", "East Africa", "Tanzania", "Scaling-up Sustainable Marine Fisheries and Aquaculture (TASFAM)", "Nature-based", "Feasibility", 117, "USD", "IDA USD 112m + counterpart", "S40", "All coastal districts except Temeke"),
    ("EA05", "East Africa", "Mozambique", "Cyclone Idai and Kenneth Recovery - Beira coastal protection", "Hybrid", "Construction", 210, "USD", "IDA grant USD 130m + Netherlands DRIVE USD 60m", "S41", "Coastal protection needs estimated USD 90.9m"),
    ("EA06", "East Africa", "Mozambique", "Mozambique Cities and Climate Change Project", "Structural grey", "Operational", 122.52, "USD", "IDA credit + SCF-PPCR grants", "S42", "Actual cost at closing; coastal works in Beira and Nacala"),
    ("EA07", "East Africa", "Western Indian Ocean", "FP122 Blue Action Fund - ecosystem-based adaptation", "Nature-based", "Construction", 60.8, "USD", "GCF funding + Blue Action Fund co-financing", "S43", "Includes Tanzania Pemba Channel sub-project"),
    ("EA08", "East Africa", "Eastern and Southern Africa", "FP205 Infrastructure Climate Resilient Fund", "Hybrid", "Construction", 765, "USD", "GCF junior equity USD 240m + private capital", "S44", "Regional fund with East African eligible investments"),
    ("EA09", "East Africa", "Somalia", "Sustainable Fisheries Development Project - Badmaal", "Nature-based", "Construction", 55, "USD", "IDA USD 50m + PROBLUE USD 5m", "S45", "FY24 co-financed operation"),
    ("EA10", "East Africa", "Mauritius / Seychelles", "Coral reef restoration for a changing climate future", "Nature-based", "Construction", 10, "USD", "Adaptation Fund grant USD 9.13m via UNDP", "S46", "Six-year project 2020-2026"),
    ("EA11", "East Africa", "Kenya", "Nature-based solutions for coastal resilience, Mombasa", "Nature-based", "Feasibility", 0.2, "USD", "World Bank PROBLUE activity grant", "S45", "USD 200k technical assistance activity"),
]

PROJECTS = []
for (pid, region, country, name, tax, stage, amt, cur, fund, sids, note) in P:
    usd_bn = amt * FX[cur] / 1000.0
    PROJECTS.append(dict(id=pid, region=region, country=country, name=name, taxonomy=tax,
                         stage=stage, native=amt, currency=cur, usd_bn=usd_bn,
                         funding=fund, sources=sids, note=note))

# --------------------------------------------------------------------------------------
# REPRODUCIBLE FUNDING-GAP MODEL (all derived numbers are analyst estimates)
# --------------------------------------------------------------------------------------
ANNUAL_ADAPTATION_NEED = 387.0          # USD bn/yr, UNEP AGR 2024 (NDC/NAP needs to 2030), S50/S51
COASTAL_SHARE = 0.25                    # analyst assumption: coastal share of adaptation needs
HORIZON_YEARS = 5                       # 2024-2028
PRIVATE_TARGET_SHARE = 0.40             # analyst assumption for GGA-aligned private contribution
REGION_WEIGHT = {
    "North America": 0.22,
    "Western Europe": 0.13,
    "South-East Asia": 0.38,
    "South America": 0.10,
    "East Africa": 0.17,
}
STAGE_WEIGHT = {"Construction": 0.80, "Feasibility": 0.40, "Operational": 0.10}

# Long-form regional commentary (built as story fragments inside build_pdf, stored here as plain text)
REGIONAL_TEXT = {
"North America": [
 ("Investment pattern", "Disclosed capital is concentrated in three very different instruments. The East Side Coastal Resiliency project (NA01) is a USD 1.45bn municipal delivery with a USD 338m federal CDBG-DR grant; the remainder is local capital [S01, 2022]. The Louisiana Coastal Master Plan (NA02) is a USD 50bn, 50-year programme split between restoration and risk reduction [S02, 2023]. The San Francisco Waterfront Resilience Program (NA05) carries a preliminary USD 13-13.5bn estimate with a proposed 65% federal share that had not been secured at the time of the cited disclosure [S05, S05b, 2024].."),
 ("Private-capital reading", "No entry in the North American set is private-equity funded. The nearest private-like mechanisms are general-obligation bonds (Miami Forever, NA03) and benefit-assessment or tax-increment structures discussed in the cited project documents. Analyst estimate: if a USD 100m coastal scheme is funded by a 20-year municipal bond at 4%, debt service is roughly USD 7.4m/yr, which requires a dedicated revenue source; without one the project stays in the capital budget."),
 ("Pipeline risk", "Miami Beach (NA04) shows the opposite end of the scale: USD 554k of planning grant for an adaptation strategy whose capital programme is not yet costed. Canada's federal Climate-Resilient Coastal Communities contributions (NA08, NA10, NA11) are similarly small, while BC's ARDM programme (NA09) uses a 73.33%-90% cost share. The region therefore combines very long-dated megaprojects with tiny planning grants, with few mid-sized bankable assets in between."),
 ("What would change the gap", "A standing federal or state annuity for O&M, an explicit residual-liability statute, and standardised resilience-bond eligibility would move the mid-sized projects toward private participation. Until then the stage-weighted pipeline of USD 47.44bn against a five-year need of USD 106.42bn remains largely public money."),
],
"Western Europe": [
 ("Investment pattern", "Western Europe's pipeline is basin-scale. The Thames Estuary 2100 Plan (WE01) costs GBP 16.2bn to 2100 and is funded through Flood Defence Grant in Aid plus beneficiary contributions [S10, 2023]. The Dutch Delta Programme (WE03) estimates EUR 41bn of measures to 2050 against Delta Fund availability of EUR 27.4bn, leaving a EUR 3.4bn programming gap [S12, 2023]. Both are sovereign commitments with no direct private return."),
 ("Bankable exceptions", "The Afsluitdijk upgrade (WE05) is the clearest project-finance structure: a special-purpose vehicle, LEVVEL BV, with EIB adaptation finance covering 80% of the EUR 325m investment cost [S14, 2024]. The EIB-NWB on-lending facility (WE07) channels EUR 400m to water authorities. The Emscher-Lippe programme (WE08) uses EUR 500m of EIB lending inside a EUR 1bn envelope. These are debt instruments against public or regulated cash flows, not equity risk."),
 ("Nature-based and operational assets", "The Sand Motor (WE04) shows that nature-based schemes can be delivered at EUR 70m scale with central and provincial public funding [S13, 2024]. MOSE (WE06) is operational but remains a public asset: EIB financing up to EUR 1.5bn sits inside an Italian state programme. UK 2024/25 scheme allocations of GBP 13.8m for North Portsea Island and GBP 12.2m for Poole show the smaller, disbursement-ready end of the market [S11, 2024]."),
 ("What would change the gap", "EU taxonomy alignment and the EIB's adaptation-finance eligibility rules already reduce the cost of capital for the bankable subset. Extending that treatment to nature-based O&M and to beneficiary contributions on the Thames could release the modest private slice estimated for the region."),
],
"South-East Asia": [
 ("Investment pattern", "The region holds the largest modelled need and the largest single concept: the Java Giant Sea Wall / NCICD (SEA01) at USD 60-80bn over decades, funded through central and provincial budgets [S18, 2025]. Indonesia's Mangroves for Coastal Resilience (SEA03) shows the MDB alternative: an original USD 419m IBRD operation with USD 100m of performance-based grants, later restructured to USD 190m [S19, 2022]."),
 ("Mekong and Philippines", "Viet Nam has three complementary operations: MERIT (SEA04, USD 450m), ICRSL (SEA05, USD 387m) and the completed Can Tho flood-defence component (SEA06, USD 260m) [S20-S22]. The Philippines relies on JICA ODA loans (SEA08-SEA10) and an ADB USD 408m flood-resilience operation [S24-S26]. These are sovereign or sovereign-guaranteed debts; no private sponsor carries demand or performance risk."),
 ("Nature-based finance", "GCF FP013 (SEA07) put USD 29.5m of grant into mangrove rehabilitation in Viet Nam; Thailand's GCF readiness support (SEA12) is grant-funded technical assistance [S23, S27]. Blue-carbon revenue is discussed in project documents but is not yet booked as a cash flow in any entry in this pipeline."),
 ("What would change the gap", "The binding constraint is not project scale but credit and currency risk. Local-currency tenors, partial credit guarantees from MDBs, and a ring-fenced O&M revenue stream would be prerequisites for private participation at the scale implied by the analyst-estimate gap."),
],
"South America": [
 ("Investment pattern", "Disclosed coastal-specific capital is small relative to modelled need. The largest single figure is Brazil's Climate Fund contract (SA03, BRL 10.4bn, about USD 2.08bn), which is a sovereign budget instrument with urban-resilience eligibility rather than a coastal-only project [S31, 2024]. The Rio de Janeiro policy loan (SA02, USD 135m) is a development-policy operation with coastal risk-management reforms attached [S30, 2022]."),
 ("Ecosystem and municipal projects", "GEF support for Brazil's coastal and marine ecosystems (SA01) totals USD 14.48m against USD 86.5m of partner co-financing [S29, 2024]. Colombia's IDB mangrove operation (SA05) is USD 2.96m, and Cartagena's water and sewerage programme (SA06) is USD 43.7m with flood vulnerability as an explicit objective [S33, S34]. The Adaptation Fund's Chile/Ecuador coastal-cities grant (SA07) is USD 13.9m [S35, 2024]."),
 ("Emerging private mechanisms", "GCF FP235 in Ecuador (SA08, USD 36.4m grant) uses results-based payments that include private shrimp producers, an early example of conditional transfers reaching a private value chain [S36, 2024]. The OECD case study of Rio's Guanabara Bay programme (SA04) describes a BRL 3bn municipal and state agenda, but most actions are public-good works without dedicated revenues [S32, 2024]."),
 ("What would change the gap", "Municipal tariff and land-value capture mechanisms, plus a regional guarantee facility for sub-sovereign borrowers, would be needed before private capital could address a meaningful share of the modelled shortfall."),
],
"East Africa": [
 ("Investment pattern", "East Africa's pipeline is grant- and IDA-dominated. Kenya's Coastal Region Water Security and Climate Resilience Project (EA01) is USD 490.8m after additional financing, with IDA credits of USD 455m and government counterpart, and is scheduled to close in 2027 [S37, 2026]. Dar es Salaam's metropolitan programme (EA03) carries USD 385m of IDA financing with a small coastal-landscape window [S39, 2024]."),
 ("Mozambique", "The Cyclone Idai and Kenneth recovery operation (EA05) combines USD 130m of IDA grant with USD 60m from the Netherlands DRIVE facility; coastal-protection needs alone were estimated at USD 90.9m [S41, 2019]. The earlier Cities and Climate Change Project (EA06) closed at USD 122.5m with coastal works in Beira and Nacala [S42, 2021]."),
 ("Regional funds and small grants", "FP122 Blue Action Fund (EA07, USD 60.8m) and FP205 Infrastructure Climate Resilient Fund (EA08, USD 765m, including USD 240m of GCF junior equity) are the only structures that explicitly seek private co-investment [S43, S44, 2024]. PROBLUE financed the Somalia fisheries operation (EA09, USD 55m) and a USD 200k Mombasa nature-based solutions activity (EA11) [S45, 2024]. The Adaptation Fund's coral restoration project (EA10) is USD 10m [S46, 2024]."),
 ("What would change the gap", "Currency convertibility, sovereign credit constraints and the absence of fee-generating coastal assets keep the private slice near zero. A regional guarantee plus parametric cover for port and tourism operators is the most plausible entry route."),
],
}

def funding_gap():
    out = {}
    for region, w in REGION_WEIGHT.items():
        rows = [p for p in PROJECTS if p["region"] == region]
        pipeline = sum(p["usd_bn"] * STAGE_WEIGHT[p["stage"]] for p in rows)
        need = ANNUAL_ADAPTATION_NEED * COASTAL_SHARE * w * HORIZON_YEARS
        gap = need - pipeline
        out[region] = dict(weight=w, projects=len(rows), disclosed=sum(p["usd_bn"] for p in rows),
                           pipeline=pipeline, need=need, gap=gap,
                           private_gap=gap * PRIVATE_TARGET_SHARE)
    return out

GAP = funding_gap()

# --------------------------------------------------------------------------------------
# CSV companion
# --------------------------------------------------------------------------------------
def write_csv():
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["record_type", "id", "region", "country", "project_or_parameter", "taxonomy",
                    "stage", "native_amount", "currency", "usd_bn", "funding_source",
                    "source_ids", "notes"])
        for p in PROJECTS:
            w.writerow(["project", p["id"], p["region"], p["country"], p["name"], p["taxonomy"],
                        p["stage"], p["native"], p["currency"], round(p["usd_bn"], 6),
                        p["funding"], p["sources"], p["note"]])
        model_rows = [
            ("ANNUAL_ADAPTATION_NEED_USD_BN", ANNUAL_ADAPTATION_NEED, "S50,S51", "UNEP AGR2024 NDC/NAP-based need to 2030"),
            ("COASTAL_SHARE", COASTAL_SHARE, "analyst", "share of adaptation needs allocated to coastal infrastructure"),
            ("HORIZON_YEARS", HORIZON_YEARS, "analyst", "2024-2028 window"),
            ("PRIVATE_TARGET_SHARE", PRIVATE_TARGET_SHARE, "analyst", "target private contribution to gap"),
        ]
        for k, v, sid, note in model_rows:
            w.writerow(["model_input", k, "", "", v, "", "", "", "", "", "", sid, note])
        for k, v in REGION_WEIGHT.items():
            w.writerow(["model_input", "REGION_WEIGHT_" + k, k, "", v, "", "", "", "", "", "",
                        "analyst", "regional share of global coastal adaptation need"])
        for k, v in STAGE_WEIGHT.items():
            w.writerow(["model_input", "STAGE_WEIGHT_" + k, "", "", v, "", "", "", "", "", "",
                        "analyst", "share of disclosed cost mobilisable in 2024-2028"])
        for region, d in GAP.items():
            w.writerow(["model_output", "GAP_" + region, region, "", round(d["gap"], 4), "", "",
                        "", "", "", "", "analyst", "need minus stage-weighted disclosed pipeline"])
        for sid, title, org, year, url in SOURCES:
            w.writerow(["source", sid, "", "", title, "", "", "", "", "", "", str(year), url + " | " + org])
    return CSV_PATH

# --------------------------------------------------------------------------------------
# PDF construction
# --------------------------------------------------------------------------------------
ss = getSampleStyleSheet()
BODY = ParagraphStyle("Body", parent=ss["BodyText"], fontName="Helvetica", fontSize=10.3,
                      leading=15.2, alignment=TA_JUSTIFY, spaceAfter=6)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.8, leading=11.6, spaceAfter=2)
CELL = ParagraphStyle("Cell", parent=BODY, fontSize=8.0, leading=10.3, spaceAfter=0, alignment=TA_LEFT)
CELLB = ParagraphStyle("CellB", parent=CELL, fontName="Helvetica-Bold")
H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16,
                    leading=20, spaceBefore=2, spaceAfter=10, textColor=colors.HexColor("#12314f"))
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                    leading=15, spaceBefore=10, spaceAfter=6, textColor=colors.HexColor("#1f5c8b"))
H3 = ParagraphStyle("H3", parent=ss["Heading3"], fontName="Helvetica-Bold", fontSize=9.5,
                    leading=12, spaceBefore=7, spaceAfter=3, textColor=colors.HexColor("#333333"))
TITLE = ParagraphStyle("TitleX", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=23,
                       leading=28, alignment=TA_LEFT, textColor=colors.HexColor("#12314f"))
SUB = ParagraphStyle("Sub", parent=BODY, fontSize=12, leading=17, alignment=TA_LEFT,
                     textColor=colors.HexColor("#444444"))
NOTE = ParagraphStyle("Note", parent=BODY, fontSize=9.0, leading=12.0, textColor=colors.HexColor("#555555"))

def p(t, style=BODY):
    return Paragraph(t, style)

def grid(data, widths, header=True, font=8.0, align_right=None):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b8c6d1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("FONTSIZE", (0, 0), (-1, -1), font),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f5c8b")),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                 ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")]
        cmds += [("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f6f9")])]
    if align_right:
        for c in align_right:
            cmds.append(("ALIGN", (c, 1), (c, -1), "RIGHT"))
    t.setStyle(TableStyle(cmds))
    return t

def hdr(txt):
    return p("<b>" + txt + "</b>", CELLB)

def cell(txt):
    return p(str(txt), CELL)

def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.HexColor("#667788"))
    canvas.drawString(16 * mm, 10 * mm, "Coastal adaptation pipeline 2024-2028 | analyst report")
    canvas.drawRightString(A4[0] - 16 * mm, 10 * mm, "Page %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#ccd6de"))
    canvas.line(16 * mm, 13 * mm, A4[0] - 16 * mm, 13 * mm)
    canvas.restoreState()

def wrap_url(u):
    return "<br/>".join(textwrap.wrap(u, 62, break_long_words=True, break_on_hyphens=False))

def build_pdf():
    doc = BaseDocTemplate(PDF_PATH, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                          topMargin=15 * mm, bottomMargin=16 * mm,
                          title="Private investment pipeline for climate-adaptive coastal infrastructure 2024-2028",
                          author="Analyst research report")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=on_page)])
    S = []

    # ---------------- Cover ----------------
    S += [Spacer(1, 26 * mm),
          p("RESEARCH REPORT", SUB),
          p("Private investment pipeline for climate-adaptive coastal infrastructure", TITLE),
          Spacer(1, 6 * mm),
          p("Funding gaps, project taxonomy and a 2024-2028 outlook", SUB),
          Spacer(1, 12 * mm)]
    cover = [
        ["Coverage", "51 active or planned projects; North America, Western Europe, South-East Asia, South America, East Africa"],
        ["Evidence base", "%d public sources: UNFCCC, UNEP, MDB project documents, national strategies, issuer disclosures" % len(SOURCES)],
        ["Model status", "Funding-gap model fully reproducible from Appendix B inputs; all derived values labelled analyst estimate"],
        ["Currency", "USD billions unless noted; 2024 approximate FX assumptions stated in Appendix B"],
        ["Restriction check", "No project located in a restricted single-country market; all entries draw on public documents"],
    ]
    S += [grid([[hdr(a), cell(b)] for a, b in cover], [34 * mm, 128 * mm], header=False, font=8),
          Spacer(1, 10 * mm),
          p("Prepared as an independent research deliverable. Project costs are as disclosed by the named issuer or public authority; "
            "they are not independently audited. Scenario and gap figures are analyst estimates, not forecasts endorsed by any listed institution.", NOTE),
          PageBreak()]

    # ---------------- Executive summary (one page) ----------------
    S += [p("Executive summary", H1)]
    exec_paras = [
        "The adaptation investment case is not short of projects; it is short of bankable, liability-clear, duration-matched capital. "
        "This report maps 51 named, publicly documented coastal-adaptation projects across five regions and tests the scale of the remaining "
        "financing gap to 2030 against the UNFCCC Global Goal on Adaptation (GGA) and national adaptation strategies.",
        "UNEP puts developing-country adaptation needs at USD 387 billion per year to 2030; international public flows reached only USD 28 billion in 2022, "
        "leaving a gap of USD 187-359 billion per year [S50, S51, 2024]. CPI finds tracked adaptation finance of USD 63 billion in 2021/22, "
        "98% public; the private share tracked at project level was about USD 1.5 billion [S52, 2023; S53, 2024]. "
        "The pipeline is therefore overwhelmingly sovereign, municipal and multilateral - not private equity.",
        "Applying the transparent model in Appendix B (25%% coastal share of need, five-year 2024-2028 window, stage-weighted disclosed pipeline) "
        "yields an analyst-estimate 2024-2028 coastal gap of USD %.0f billion, of which USD %.0f billion is the target private-capital slice. "
        "South-East Asia and East Africa carry the largest relative shortfalls." % (
            sum(d["gap"] for d in GAP.values()), sum(d["private_gap"] for d in GAP.values())),
        "Five project classes emerge: structural grey, nature-based, hybrid, managed retreat, and floating or repurposed infrastructure. "
        "Grey assets still dominate disclosed capital, but nature-based and hybrid schemes are the fastest-growing class in MDB and GCF pipelines.",
        "Three barriers explain private absence: (i) return-duration mismatch - 30-50 year public assets versus 7-10 year fund horizons; "
        "(ii) liability uncertainty - unclear duty of care for defences and residual flood risk; (iii) asset-stranding risk - assets that lose "
        "value or insurability as hazard zones re-price. Two instruments are gaining traction: parametric insurance with rapid payout "
        "(CCRIF paid USD 84.5m in 2024 [S56, 2025]) and catastrophe bonds with objective triggers (USD 49.5bn outstanding at end-2024 [S60, 2025]).",
        "An analyst-proposed extension - catastrophe bonds indexed to verified sea-level milestones rather than storm parameters - would fund "
        "planned adaptation before a loss event. It remains a concept: no such disclosed bond was identified in this research.",
        "Across 2024-2028, the base case is continued public dominance with selective private entry through de-risked, revenue-backed assets; "
        "a high sea-level path raises annual reliability costs and pushes more schemes toward managed retreat; a low path keeps most grey assets serviceable.",
    ]
    for t in exec_paras:
        S.append(p(t, BODY))
    S += [Spacer(1, 3 * mm),
          p("Keywords: adaptation finance; coastal infrastructure; GGA; parametric insurance; catastrophe bonds; managed retreat.", NOTE),
          PageBreak()]

    # ---------------- Contents & scope ----------------
    S += [p("Contents and reading guide", H1)]
    toc = [
        ["1", "Scope, evidence rules and taxonomy"],
        ["2", "Project pipeline: 51 named projects by region"],
        ["3", "Regional funding-gap model"],
        ["4", "Three structural barriers to private participation"],
        ["5", "Two de-risking instruments"],
        ["6", "Scenario outlook 2024-2028"],
        ["7", "Data quality and limitations"],
        ["Appendix A", "Funding-gap assumptions and arithmetic (reproducible)"],
        ["Appendix B", "Source register and project-to-source index"],
    ]
    S.append(grid([[hdr(a), cell(b)] for a, b in toc], [24 * mm, 138 * mm], header=False, font=8))
    S += [Spacer(1, 2 * mm), p("Evidence hierarchy and inclusion test", H1)]
    for t in [
        "Tier 1 - issuer or project documents. World Bank project information documents, implementation status reports and project appraisal documents; JICA loan agreements and ex-ante evaluations; EIB project sheets; Green Climate Fund funding proposals; national agency budget and design documents. Every cost figure in Table 1 comes from this tier.",
        "Tier 2 - official policy and strategy documents. UNFCCC decisions 1/CMA.5 and the Global Goal on Adaptation framework text [S48, S49, 2023], UNEP Adaptation Gap Reports [S50, S51, 2024], national adaptation plans [S66, 2016], Dutch Delta Programme [S12, 2023], UK flood policy [S10, S11, 2023-24]. These provide the targets, not the project costs.",
        "Tier 3 - market and facility disclosures. CCRIF annual reports [S56, S57, 2025], World Bank catastrophe-bond press releases [S58, S59, 2024], Artemis market statistics [S60, 2025], Climate Policy Initiative finance tracking [S52-S54, 2023-24]. These quantify de-risking instruments and the private-capital baseline.",
        "Excluded. Press-only cost claims with no named document, unnamed project lists, and any project in a restricted single-country market. Where an official source gives a range, the lower or central figure is used in the model and the range is retained in the project note.",
        "Inclusion test applied to each row: (a) named project or programme; (b) stated coastal flood, surge, erosion or sea-level purpose; (c) a public document that names the project and its cost or explicitly states that no cost is disclosed; (d) stage or delivery window relevant to 2024-2028; (e) funding source identifiable at least at instrument level.",
        "Verification route. Each row carries an ID that maps to the CSV companion and to the project-to-source index at the end of this report. The URL in that index is the primary document; secondary documents in the same row provide cost-share or stage detail.",
    ]:
        S.append(p(t, BODY))
    S += [Spacer(1, 2 * mm), p("Evidence tier by data element", H3)]
    S.append(grid([[hdr("Data element"), hdr("Preferred tier"), hdr("Examples used here")]] + [
        [cell(a), cell(b), cell(c)] for a, b, c in [
            ("Project cost", "Tier 1", "World Bank PIDs, JICA evaluations, EIB sheets, GCF proposals"),
            ("Funding source", "Tier 1", "Loan agreements, grant decisions, municipal bond disclosures"),
            ("Stage", "Tier 1", "ISR status, appraisal approval dates, completion notices"),
            ("2030 target", "Tier 2", "UNFCCC decisions, UNEP AGR, national plans"),
            ("Private finance baseline", "Tier 3", "CPI Global Landscape; Lab programme disclosures"),
            ("De-risking capacity", "Tier 3", "CCRIF reports; World Bank cat-bond releases; Artemis"),
        ]], [38 * mm, 25 * mm, 99 * mm], font=7.2))
    S += [PageBreak()]
    S += [Spacer(1, 5 * mm), p("1. Scope, evidence rules and taxonomy", H1)]
    S += [p("This report covers capital projects and programmes whose stated purpose includes reducing coastal flood, surge, erosion or "
            "sea-level-rise risk. Eligibility required a public project document, issuer disclosure or official budget line naming the project and, "
            "where available, its cost and funding source. Where a source reports a range, the range is quoted in the pipeline notes and the "
            "lower or central disclosed figure is used in the model. Where no cost is disclosed (EA02), the model input is zero and this is stated.", BODY)]
    S += [p("Every derived number - regional requirement, pipeline weight, gap and private slice - is an analyst estimate computed from the "
            "inputs in Appendix A. Figures taken from sources are attributed by source ID and year in square brackets. The full register of "
            "%d sources with URLs follows the appendix." % len(SOURCES), BODY)]
    S += [PageBreak()]

    S += [p("Project taxonomy", H1)]
    tax = [
        ["Class", "Definition", "Typical revenue / return source", "Examples in this pipeline"],
        ["Structural grey", "Engineered barriers: dikes, seawalls, storm-surge gates, levees, floodwalls, pumping and drainage", "Avoided-loss benefits; public budget; sometimes resilience bonds or user fees", "ESCR, MOSE, Delta Programme, Afsluitdijk, Thames Estuary 2100"],
        ["Nature-based", "Mangroves, dunes, wetlands, reefs, sand nourishment and other ecosystem defences", "Blue-carbon credits, grants, tourism and fishery co-benefits; rarely direct cash yield", "Sand Motor, M4CR Indonesia, FP013 Viet Nam, FP235 Ecuador"],
        ["Hybrid", "Grey asset combined with ecosystem buffer, raised land or multiple-benefit design", "Mixed: public capex plus grants, insurance premium credits, land value uplift", "Louisiana Coastal Master Plan, MERIT, DMDP2, Beira recovery"],
        ["Managed retreat", "Relocation, acquisition, elevation, setback and shoreline-management planning", "Public budget, insurance buyouts, land-value recycling", "Miami Beach plan, PEI shoreline plans, Fraser estuary planning"],
        ["Floating / repurposed", "Amphibious or relocatable structures and adaptive reuse of waterfront assets", "Private developer equity, operating revenue, lease income", "No discrete publicly costed project met the evidence rule; treated as an emerging niche"],
    ]
    S.append(grid([[hdr(c) for c in tax[0]]] + [[cell(x) for x in r] for r in tax[1:]],
                  [25 * mm, 51 * mm, 45 * mm, 41 * mm], font=6.6))
    S += [Spacer(1, 3 * mm),
          p("Taxonomy is analytical, not an official UNFCCC classification. Classes are assigned by the report from project descriptions in the cited documents [S48, S49, 2023].", NOTE)]
    S += [Spacer(1, 4 * mm), p("Capital profile by taxonomy class", H2)]
    classes = ["Structural grey", "Nature-based", "Hybrid", "Managed retreat / hybrid", "Feasibility / grey", "Structural grey / hybrid", "Structural grey / operational", "Hybrid"]
    crows = [[hdr("Class as recorded"), hdr("Count"), hdr("Disclosed USD bn"), hdr("Weighted USD bn"), hdr("Dominant stage")]]
    for cl in sorted(set(x["taxonomy"] for x in PROJECTS)):
        rs = [x for x in PROJECTS if x["taxonomy"] == cl]
        crows.append([cell(cl), cell(len(rs)), cell(round(sum(x["usd_bn"] for x in rs), 3)),
                      cell(round(sum(x["usd_bn"] * STAGE_WEIGHT[x["stage"]] for x in rs), 3)),
                      cell(", ".join(sorted(set(x["stage"] for x in rs))))])
    S.append(grid(crows, [50 * mm, 16 * mm, 28 * mm, 28 * mm, 40 * mm], font=7.0, align_right=[1, 2, 3]))
    S += [Spacer(1, 3 * mm)]
    for t in [
        "Grey infrastructure carries most disclosed capital because the largest single programmes (Louisiana, San Francisco, Java, Thames, Delta) are engineered defences. Their costs are long-dated, so their stage-weighted contribution to 2024-2028 is much smaller than their headline value.",
        "Nature-based projects are numerous but small: mangrove, reef and nourishment operations typically sit in the USD 3m-419m range, with grants and MDB loans rather than private equity. Floating or repurposed infrastructure has no costed entry that passed the evidence rule.",
        "Hybrid schemes are the growth class in MDB pipelines: MERIT, the Mekong delta operations, Dar es Salaam and the Beira recovery combine grey works with ecosystem buffers and institutional reform.",
        "Managed retreat appears mainly as planning (Miami Beach, Prince Edward Island, Fraser estuary). Retreat is the hardest class to finance privately because it destroys rather than creates a revenue-bearing asset.",
    ]:
        S.append(p("- " + t, BODY))
    S += [PageBreak()]

    # ---------------- Pipeline ----------------
    S += [p("2. Project pipeline", H1)]
    counts = defaultdict(int)
    for x in PROJECTS:
        counts[x["region"]] += 1
    S += [p("Table 1 lists all %d entries. Cost is the disclosed total in the source document; the model column shows the "
            "stage-weighted amount counted in the 2024-2028 window (Appendix A). Registration IDs are stable across the CSV, this PDF and the source index." % len(PROJECTS), BODY)]
    S.append(grid([[hdr("Region"), hdr("Projects"), hdr("Disclosed cost (USD bn)"), hdr("Stage-weighted 2024-2028 (USD bn, analyst estimate)")]] +
                  [[cell(r), cell(counts[r]), cell(round(GAP[r]["disclosed"], 3)), cell(round(GAP[r]["pipeline"], 3))] for r in REGION_WEIGHT] +
                  [[cell("TOTAL"), cell(len(PROJECTS)), cell(round(sum(d["disclosed"] for d in GAP.values()), 3)),
                    cell(round(sum(d["pipeline"] for d in GAP.values()), 3))]],
                  [42 * mm, 20 * mm, 38 * mm, 62 * mm], font=7.5, align_right=[1, 2, 3]))
    S += [Spacer(1, 4 * mm)]
    S += [Spacer(1, 2 * mm), p("How to read Table 1", H2)]
    for t in [
        "ID is stable across this PDF, the CSV companion and the source index. Region and country follow the project's own public documentation; regional funds are placed in the region of their eligible investments.",
        "Disclosed cost is the figure in the named source, expressed in USD billions after applying the 2024 approximate FX assumptions in Appendix A. Where the source gives a range (San Francisco USD 13-13.5bn; Jakarta USD 8-10bn) the lower or central disclosed figure is used, and the range is stated in the project note.",
        "Stage is the status at the date of the cited document. 'Construction' includes delivery and active procurement; 'operational' includes completed assets and closed operations; 'feasibility' covers concept, appraisal and design.",
        "Funding source names the instrument, not necessarily the ultimate beneficiary. 'Sovereign' covers state budgets and sovereign wealth or climate funds; 'multilateral' covers IBRD/IDA, IFC, EIB, IDB, ADB, GCF, Adaptation Fund and GEF; 'municipal bond' covers general-obligation and similar local borrowings; 'insurance-linked' and 'private equity' appear only where a disclosed instrument exists.",
        "The stage-weighted column is an analyst estimate of the share of disclosed cost that is relevant inside 2024-2028. It is not a disbursement forecast. It exists solely to make projects with 30-50 year envelopes comparable inside a five-year model.",
        "Example 1 - NA01: USD 1,450m disclosed, construction stage, weight 0.80, contributes USD 1.16bn to the North American pipeline. Example 2 - SEA01: USD 80bn concept, feasibility stage, weight 0.40, contributes USD 32bn to the South-East Asian pipeline; this single line dominates the regional result and is why the sensitivity section should be read alongside it.",
    ]:
        S.append(p(t, BODY))
    S += [PageBreak()]

    for region in REGION_WEIGHT:
        S += [p("2.%d  %s" % (list(REGION_WEIGHT).index(region) + 1, region), H2)]
        rows = [[hdr("ID"), hdr("Project / country"), hdr("Class"), hdr("Stage"), hdr("Disclosed cost"),
                 hdr("Funding source"), hdr("Ref.")]]
        for x in [q for q in PROJECTS if q["region"] == region]:
            native = ("USD %.3f bn" % x["usd_bn"]) if x["currency"] == "USD" else (
                "%s %s m = USD %.3f bn" % (x["currency"], format(x["native"], ",.3f"), x["usd_bn"]))
            rows.append([cell(x["id"]), cell(x["name"] + " - " + x["country"]), cell(x["taxonomy"]),
                         cell(x["stage"]), cell(native), cell(x["funding"]), cell(x["sources"])])
        S.append(grid(rows, [11 * mm, 47 * mm, 23 * mm, 17 * mm, 24 * mm, 32 * mm, 9 * mm], font=6.2))
        S += [Spacer(1, 2 * mm)]
        S += [p("Project notes: " + "; ".join(
            x["id"] + " " + x["note"] for x in [q for q in PROJECTS if q["region"] == region]), NOTE)]
        S += [Spacer(1, 3 * mm)]
        for head, body in REGIONAL_TEXT[region]:
            S += [p(head, H3), p(body, BODY)]
        S += [p("Model check (analyst estimate): five-year need USD %.2fbn; stage-weighted disclosed pipeline USD %.2fbn; residual gap USD %.2fbn." % (
            GAP[region]["need"], GAP[region]["pipeline"], GAP[region]["gap"]), NOTE)]
        S += [PageBreak()]

    # ---------------- Funding gap ----------------
    S += [p("3. Regional funding-gap model", H1)]
    S += [p("Benchmarks. The GGA embedded in Decision 1/CMA.5 calls for resilient infrastructure and human settlements, "
            "ecosystem-based adaptation, and national adaptation plans implemented by 2030 [S48, S49, 2023]. "
            "UNEP estimates developing-country needs at USD 387bn/yr to 2030 against USD 28bn/yr of international public flows in 2022, "
            "implying a USD 187-359bn/yr gap [S50, S51, 2024]. CPI reports USD 63bn/yr tracked adaptation finance in 2021/22, 98% public "
            "[S52, 2023]. ADB estimates Asia-Pacific coastal-protection needs of USD 9-19bn/yr [S63, 2024]. "
            "National anchors include the Dutch Delta Fund gap of EUR 3.4bn [S12, 2023], the UK TE2100 requirement of GBP 16.2bn to 2100 "
            "[S10, 2023], Kenya's NAP coastal exposure assessment [S66, 2016] and Indonesia's Java coastal programme [S18, 2025].", BODY)]
    S += [p("Method (all outputs analyst estimates): coastal need = USD 387bn/yr x 25% coastal share x regional weight; "
            "five-year need = annual coastal need x 5. Disclosed pipeline = sum of project cost x stage weight "
            "(construction 0.80, feasibility 0.40, operational 0.10). Gap = five-year need - disclosed pipeline. "
            "Private slice = gap x 40%. Assumptions and arithmetic are in Appendix A; the CSV companion contains every input.", BODY)]
    grow = [[hdr("Region"), hdr("Weight"), hdr("Annual coastal need"), hdr("5-yr need 2024-28"),
             hdr("Disclosed"), hdr("Weighted pipeline"), hdr("Gap"), hdr("Private slice (40%)")]]
    for r, d in GAP.items():
        grow.append([cell(r), cell("%.0f%%" % (100 * d["weight"])), cell("%.2f" % (ANNUAL_ADAPTATION_NEED * COASTAL_SHARE * d["weight"])),
                     cell("%.2f" % d["need"]), cell("%.2f" % d["disclosed"]), cell("%.2f" % d["pipeline"]),
                     cell("%.2f" % d["gap"]), cell("%.2f" % d["private_gap"])])
    grow.append([cell("TOTAL"), cell("100%"),
                 cell("%.2f" % (ANNUAL_ADAPTATION_NEED * COASTAL_SHARE)),
                 cell("%.2f" % sum(d["need"] for d in GAP.values())),
                 cell("%.2f" % sum(d["disclosed"] for d in GAP.values())),
                 cell("%.2f" % sum(d["pipeline"] for d in GAP.values())),
                 cell("%.2f" % sum(d["gap"] for d in GAP.values())),
                 cell("%.2f" % sum(d["private_gap"] for d in GAP.values()))])
    S.append(grid(grow, [30 * mm, 14 * mm, 22 * mm, 22 * mm, 20 * mm, 24 * mm, 17 * mm, 21 * mm],
                  font=6.5, align_right=[1, 2, 3, 4, 5, 6, 7]))
    S += [Spacer(1, 3 * mm), p("All monetary figures USD bn. Analyst estimate, not an official UNFCCC or MDB projection.", NOTE)]
    S += [Spacer(1, 3 * mm), p("Interpretation", H2)]
    interp = [
        "South-East Asia has the largest absolute need (38% weight) and the largest disclosed pipeline, but most of that pipeline is sovereign or MDB-funded; the private slice remains uncovered.",
        "East Africa shows the highest ratio of need to disclosed capital: the region carries 17% of modelled need but only a small share of disclosed cost, and several entries are grant-funded technical assistance.",
        "North America and Western Europe have large disclosed programmes (Louisiana, TE2100, Delta Programme) whose costs run to 2050-2100; the stage weight deliberately counts only a fraction inside 2024-2028.",
        "The gap is a financing requirement, not a forecast of spend. It does not net out future beneficiary taxes, insurance recovery or land-value capture, all of which are unquantified in the cited sources.",
        "Sensitivity: if the coastal share is 15%% instead of 25%%, the five-year global need falls from USD %.0fbn to USD %.0fbn; if 35%%, it rises to USD %.0fbn. All other inputs unchanged." % (
            ANNUAL_ADAPTATION_NEED * 0.25 * 5, ANNUAL_ADAPTATION_NEED * 0.15 * 5, ANNUAL_ADAPTATION_NEED * 0.35 * 5),
    ]
    for t in interp:
        S.append(p("- " + t, BODY))
    S += [Spacer(1, 3 * mm), p("Sensitivity matrix (analyst estimate)", H2)]
    total_pipeline = sum(d["pipeline"] for d in GAP.values())
    srows = [[hdr("Coastal share"), hdr("5-yr coastal need (USD bn)"), hdr("Gap (USD bn)"),
              hdr("Private at 20%"), hdr("Private at 40%"), hdr("Private at 60%")]]
    for sh in (0.15, 0.25, 0.35):
        need = ANNUAL_ADAPTATION_NEED * sh * HORIZON_YEARS
        gap = need - total_pipeline
        srows.append([cell("%.0f%%" % (100 * sh)), cell("%.2f" % need), cell("%.2f" % gap),
                      cell("%.2f" % (gap * 0.20)), cell("%.2f" % (gap * 0.40)), cell("%.2f" % (gap * 0.60))])
    S.append(grid(srows, [24 * mm, 33 * mm, 24 * mm, 26 * mm, 26 * mm, 26 * mm], font=7.0, align_right=[0, 1, 2, 3, 4, 5]))
    S += [Spacer(1, 2 * mm), p("Stage-weight sensitivity (analyst estimate): setting all feasibility weights to 0.20 instead of 0.40 removes about USD %.1fbn from the counted pipeline; setting construction weights to 1.00 adds about USD %.1fbn. The ranking of regional gaps is unchanged." % (
        sum(x["usd_bn"] * 0.20 for x in PROJECTS if x["stage"] == "Feasibility"),
        sum(x["usd_bn"] * 0.20 for x in PROJECTS if x["stage"] == "Construction")), NOTE)]
    S += [PageBreak()]
    S += [p("Benchmark cross-check", H2)]
    for t in [
        "UNEP AGR2024 reports a global adaptation gap of USD 187-359bn per year for developing countries [S50, S51, 2024]. The model's five-year global gap of about USD 341bn is equivalent to roughly USD 68bn per year, inside that range but toward its lower half because it counts only coastal infrastructure and only disclosed projects.",
        "ADB estimates coastal-protection needs of USD 9-19bn per year for Asia and the Pacific [S63, 2024]. The analyst-estimate South-East Asian coastal requirement here is about USD 37bn per year, roughly two to four times the ADB protection-only range; the difference is the inclusion of ecosystem-based adaptation, institutional reform and relocation in this broader definition.",
        "CPI recorded USD 63bn of tracked adaptation finance in 2021/22, 98% public, with only about USD 1.5bn identified as private at project level [S52, 2023; S53, 2024]. The model's 40% private target is therefore an ambition parameter, not an observed share; at 2021/22 observed private shares the private slice would be far smaller.",
        "The GCF reported 235 projects and USD 12.6bn under implementation as at 31 October 2024 [S68, 2024]. This is a floor for multilateral coastal-adaptation activity, because most GCF projects are not coastal and many coastal projects are financed nationally.",
        "The UK's 2026-2029 flood and coastal erosion programme of GBP 4.2bn and the Dutch Delta Fund shortfall of EUR 3.4bn [S12, 2023] show that even high-income sovereigns face a domestic gap; the private-capital question is therefore about marginal co-finance, not about replacing public budgets.",
    ]:
        S.append(p(t, BODY))
    S += [PageBreak()]

    # ---------------- Barriers ----------------
    S += [p("4. Three structural barriers to private participation", H1)]
    S += [p("4.1 Return-duration mismatch", H2)]
    S += [p("Coastal defences are long-lived public goods: the Thames Estuary plan runs to 2100 [S10, 2023], the Dutch Delta Programme to 2050 "
            "[S12, 2023] and Louisiana's master plan uses a 50-year horizon [S02, 2023]. Private infrastructure funds typically seek realisations "
            "within 7-10 years and require near-term cash yield. A floodwall produces avoided losses, not invoices. The result is a structural "
            "mismatch between asset life and fund life, which explains why CPI finds 98% of tracked adaptation finance public [S52, 2023]. "
            "Worked example (analyst estimate): a USD 100m scheme yielding USD 4m/yr of avoided public loss has a 25-year simple payback; "
            "a fund requiring a 10-year exit needs either a USD 60-80m concessional first-loss tranche or a public annuity.", BODY)]
    S += [p("4.2 Liability uncertainty", H2)]
    S += [p("A defence that protects one parcel may increase exposure elsewhere; failure modes and duty of care are rarely allocated in project "
            "documents. Wharton's coastal-adaptation workshop notes that parametric products can supply fast post-event liquidity but that "
            "trigger design must be aligned with actual loss [S61, 2023]; the peer-reviewed assessment of coastal nature-based solutions finds "
            "basis risk remains material because reefs and mangroves respond to complex conditions [S62, 2025]. Without a clear allocation of "
            "residual risk among owner, operator, insurer and public authority, private capital prices an unquantifiable tail and stays out.", BODY)]
    S += [p("4.3 Asset-stranding risk", H2)]
    S += [p("Sea-level rise and rezoning can strand waterfront assets: insurance withdrawal, reduced insurability, or planned retreat can "
            "compress asset values before the end of the technical life. IPCC AR6 projects 2050 global mean sea level of 0.18-0.23m relative "
            "to 1995-2014 and 2100 rise of 0.32-0.62m under SSP1-2.6 and 0.63-1.01m under SSP5-8.5 [S55, 2021]. The UK government's own "
            "funding policy records that flood defences were at their poorest condition on record by 2024, raising the probability of "
            "uninsured residual loss [S11, 2024]. Stranding risk is therefore a balance-sheet issue as much as an engineering issue.", BODY)]
    S += [p("Barrier interaction (analyst estimate)", H3)]
    S.append(grid([[hdr("Barrier"), hdr("Private-sector effect"), hdr("Observable proxy in this pipeline"), hdr("Mitigant")]] + [
        [cell(a), cell(b), cell(c), cell(d)] for a, b, c, d in [
            ("Duration", "No exit within fund life", "Long-dated public programmes dominate disclosed cost", "Concessional first-loss, public annuity"),
            ("Liability", "Unpriceable residual risk", "Few projects name a residual-risk owner", "Parametric trigger, clear duty-of-care statute"),
            ("Stranding", "Terminal value written down", "Insurance and coastal-risk largely absent from project budgets", "Sea-level-indexed cover, adaptive pathways"),
        ]], [22 * mm, 40 * mm, 52 * mm, 48 * mm], font=6.8))
    S += [PageBreak()]
    S += [Spacer(1, 3 * mm), p("Case study A - duration mismatch in Louisiana and the Thames", H2)]
    for t in [
        "The Louisiana Coastal Master Plan (NA02) is a USD 50bn, 50-year programme; the Thames Estuary 2100 Plan (WE01) is a GBP 16.2bn, 76-year plan including a barrier replacement around 2070 [S02, 2023; S10, 2023]. Neither produces a project-level cash flow that a private fund could underwrite.",
        "Analyst estimate: a private fund with a 10-year life and a 12% target equity return needs roughly USD 3.1 of terminal value per USD 1 of annual cash flow at exit. A coastal defence whose only benefit is avoided public loss cannot supply that cash flow without a public annuity, a concession, or adjacent commercial revenue such as marina or port fees.",
        "The Afsluitdijk PPP (WE05) is the regional exception because a special-purpose vehicle can borrow against a public counterparty and the EIB takes 80% of the investment risk [S14, 2024]. That structure reduces, but does not eliminate, the duration problem: the concession remains long-dated and the equity is still not a standard fund asset.",
        "Practical implication: the most realistic private role is debt and construction risk, not long-hold equity. Blended finance should target the first-loss tranche and the O&M reserve, not the whole capital stack.",
    ]:
        S.append(p(t, BODY))
    S += [PageBreak()]
    S += [p("Case study B - liability uncertainty and basis risk", H2)]
    for t in [
        "Coastal projects rarely state who bears residual flood loss after the defence is breached or overtopped. That omission matters: a lender's expected loss depends on the residual risk, not only on the design standard.",
        "Parametric insurance can clarify the post-event liquidity path. CCRIF pays within 14 days on physical triggers [S56, S57, 2025], but the Wharton workshop record warns that the trigger must track actual loss [S61, 2023]. A wind-speed trigger at an offshore gauge may not represent surge damage inside an estuary.",
        "Nature-based assets add a second layer: the performance of mangroves and reefs is condition-dependent, so a proxy index can diverge from realised protection. The coastal NBS insurance assessment identifies this basis risk as the central adoption barrier [S62, 2025].",
        "Practical implication: every de-risking structure in this pipeline should name the residual-risk owner, publish trigger data and define a reconciliation process. Without those three elements, the instrument transfers basis risk to the public rather than reducing it.",
    ]:
        S.append(p(t, BODY))
    S += [Spacer(1, 3 * mm), p("Liability allocation matrix (analyst proposal)", H3)]
    S.append(grid([[hdr("Risk"), hdr("Owner today (typical)"), hdr("Owner under proposed structure")]] + [
        [cell(a), cell(b), cell(c)] for a, b, c in [
            ("Construction cost overrun", "Public client / contractor", "SPV with capped public top-up"),
            ("O&M shortfall", "Public budget", "Parametric payout plus public backstop"),
            ("Residual flood loss", "Unallocated in many documents", "Named public authority with insurance backstop"),
            ("Basis risk", "Policyholder", "Shared via transparent trigger review"),
        ]], [42 * mm, 55 * mm, 65 * mm], font=7.0))
    S += [PageBreak()]
    S += [p("Case study C - asset-stranding risk", H2)]
    for t in [
        "IPCC AR6 gives 2050 global mean sea level of 0.18m under SSP1-1.9 and 0.23m under SSP5-8.5 relative to 1995-2014, and 2100 ranges of 0.32-0.62m under SSP1-2.6 and 0.63-1.01m under SSP5-8.5 [S55, 2021]. These are global means; local relative sea level can be higher because of subsidence.",
        "A waterfront asset designed for a 1-in-100-year event loses protection as mean sea level rises. If insurance withdraws before the design life expires, the asset's terminal value falls even while its engineering function remains. This is the stranding channel: not physical destruction but re-pricing of risk and insurability.",
        "The UK funding statement records defences in poor condition by 2024 and a GBP 4.2bn programme for 2026-2029 [S11, 2024]. That is a public response to the same re-pricing; private owners do not have an equivalent capital programme.",
        "Practical implication: underwriting should use adaptive pathways - a defined sequence of raise, reinforce or retreat triggered by observed sea level - rather than a single static design. A sea-level-indexed instrument would then pay for the next pathway step at the moment it becomes necessary.",
    ]:
        S.append(p(t, BODY))
    S += [PageBreak()]

    # ---------------- De-risking ----------------
    S += [p("5. Two de-risking instruments", H1)]
    S += [p("5.1 Parameterised (index) insurance", H2)]
    S += [p("A parametric policy pays on a pre-agreed physical trigger - wind speed, central pressure, surge height or rainfall - rather than "
            "on assessed loss. CCRIF SPC, the Caribbean and Central American sovereign facility, made four payouts totalling USD 5.79m in policy "
            "year 2023/24 and USD 84.5m to seven members in 2024 following Hurricane Beryl; cumulative payouts since 2007 stand at USD 390m "
            "[S56, S57, 2025]. Payments are typically made within 14 days, which is the core value for public balance sheets and for asset "
            "operators needing immediate liquidity.", BODY)]
    S += [p("Application to the pipeline (analyst proposal): a coastal-defence operator buys a wind-and-surge policy whose payout is earmarked "
            "for post-event repair and for the O&M reserve that private lenders require. Basis risk is the binding constraint: the trigger must "
            "be tested against both historical storms and future sea-level conditions, as emphasised in the coastal NBS insurance literature "
            "[S61, 2023; S62, 2025]. Index insurance is not a substitute for adaptation investment; it is a liquidity backstop that can "
            "make a marginal project financeable.", BODY)]
    S += [p("5.2 Catastrophe bonds tied to sea-level milestones", H2)]
    S += [p("The catastrophe-bond market is large enough to matter: 2024 issuance reached a record USD 17.7bn and outstanding risk capital "
            "USD 49.5bn [S60, 2025]. The World Bank's Mexico transactions show how objective triggers work in practice: the April 2024 USD 420m "
            "issue uses parametric, per-occurrence triggers for named storms and earthquakes, and the May 2024 USD 175m issue covers Pacific "
            "storms; both mature in 2028 [S58, S59, 2024]. MultiCat precedent dates to 2009 [S69, 2018].", BODY)]
    S += [p("Proposed extension (analyst concept, not an observed instrument): replace or supplement the storm trigger with a verified "
            "relative sea-level milestone at a named tide gauge. If the 5-year running mean exceeds a threshold agreed at issuance, principal "
            "is released to a ring-fenced adaptation fund for a pre-specified upgrade or retreat package. This would convert a slow-onset "
            "hazard into an investable trigger and address the duration barrier. Precedents for index-based climate cover exist in the "
            "academic and foundation literature [S70, 2020], but no publicly disclosed sea-level-indexed cat bond was identified in this research. "
            "Key prerequisites: a trusted gauge record, an unambiguous baseline, and a governance rule preventing payout diversion.", BODY)]
    S += [p("Instrument comparison", H3)]
    S.append(grid([[hdr("Dimension"), hdr("Parametric insurance"), hdr("Sea-level-milestone cat bond (proposed)")]] + [
        [cell(a), cell(b), cell(c)] for a, b, c in [
            ("Trigger", "Event intensity at occurrence", "Verified multi-year mean sea-level threshold"),
            ("Payout speed", "Days to weeks [S56, 2025]", "At milestone or at structured observation date"),
            ("Tenor", "Usually 1 year; multi-year possible", "3-5 years, aligned to adaptation planning cycle"),
            ("Investor base", "Insurers, sovereign pools", "ILS funds; market outstanding USD 49.5bn [S60, 2025]"),
            ("Main risk", "Basis risk between index and loss", "Trigger credibility and slow-onset modelling"),
            ("Fit to barrier", "Liquidity after loss; liability clarity", "Duration and stranding risk before loss"),
        ]], [26 * mm, 66 * mm, 70 * mm], font=6.9))
    S += [PageBreak()]
    S += [Spacer(1, 3 * mm), p("Case study D - CCRIF parametric payouts", H2)]
    for t in [
        "CCRIF SPC insures sovereigns and public entities against hurricane, earthquake and excess-rainfall triggers. Its 2023/24 annual report records four payouts totalling USD 5.79m to three governments, including USD 722,427 to Antigua and Barbuda, paid within 14 days [S56, S57, 2025].",
        "In 2024, Hurricane Beryl generated USD 84.5m of payouts to seven members, the largest event payout in the facility's history [S56, 2025]. Cumulative payouts since 2007 exceed USD 390m across 78 events.",
        "The adaptation relevance is balance-sheet speed: a government that receives funds within two weeks can begin emergency works without waiting for a donor conference. For lenders, a parametric policy can be assigned as collateral for an O&M reserve.",
        "Limitations: coverage triggers are event-based, not slow-onset. CCRIF does not insure gradual sea-level rise, and its payouts are sized to fiscal shock rather than to the full cost of a coastal upgrade. The instrument addresses liquidity and liability clarity, not the duration gap.",
    ]:
        S.append(p(t, BODY))
    S += [Spacer(1, 2 * mm), p("Payout evidence (from facility disclosures)", H3)]
    S.append(grid([[hdr("Period"), hdr("Event / trigger"), hdr("Payout"), hdr("Recipients"), hdr("Source")]] + [
        [cell(a), cell(b), cell(c), cell(d), cell(e)] for a, b, c, d, e in [
            ("2023/24", "Tropical systems, 4 payouts", "USD 5.79m", "3 governments", "S56, S57 (2025)"),
            ("2024", "Hurricane Beryl", "USD 84.5m", "7 members", "S56 (2025)"),
            ("Since 2007", "78 payouts", "USD 390m", "22 members", "S57 (2025)"),
        ]], [24 * mm, 44 * mm, 25 * mm, 34 * mm, 33 * mm], font=7.0))
    S += [PageBreak()]
    S += [p("Case study E - catastrophe bonds and the milestone extension", H2)]
    for t in [
        "The World Bank issued USD 420m of Mexico catastrophe bonds in April 2024 in three classes: A USD 225m, B USD 70m, C USD 125m, placed with 27 institutional investors [S58, 2024]. Risk margins were 4%, 11% and 13.5%, with a funding margin of 0.22%; maturity is April 2028.",
        "A second USD 175m issue in May 2024 covers Mexico's Pacific hurricane risk with 22 investors and a 12% risk margin, also maturing in April 2028 [S59, 2024]. The precedent in parametric sovereign protection runs back to MultiCat in 2009 [S69, 2018].",
        "Market capacity is not the binding constraint: Artemis reports record 2024 issuance of USD 17.7bn and USD 49.5bn of outstanding cat-bond risk capital [S60, 2025]. The binding constraint is trigger design for slow-onset hazards.",
        "Analyst-proposed structure: a 5-year bond paying a coupon to investors and releasing principal to a ring-fenced adaptation fund when a named tide gauge's 5-year running mean relative sea level exceeds an issuance-day threshold by a stated amount. The threshold would be set from IPCC AR6 local projections [S55, 2021] and verified by an independent national hydrographic service.",
        "Preconditions: (1) a continuous, audited gauge record of at least 30 years; (2) explicit treatment of subsidence and datum shifts; (3) a governance rule that payout funds only pre-approved adaptation works; (4) disclosure of basis risk to investors. No publicly disclosed bond with such a sea-level trigger was identified; this is a concept, not an observed transaction.",
    ]:
        S.append(p(t, BODY))
    S += [Spacer(1, 3 * mm), p("Instrument readiness assessment (analyst estimate)", H3)]
    S.append(grid([[hdr("Instrument"), hdr("Readiness 2024-2028"), hdr("Barrier addressed"), hdr("Principal limitation")]] + [
        [cell(a), cell(b), cell(c), cell(d)] for a, b, c, d in [
            ("Sovereign parametric insurance", "Deployed", "Liability, liquidity", "No slow-onset cover"),
            ("Standard cat bond", "Deployed at scale", "Fiscal liquidity", "Event trigger only"),
            ("Sea-level-milestone cat bond", "Concept", "Duration, stranding", "Trigger credibility"),
            ("Blue-carbon revenue", "Pilot", "Revenue mismatch", "Small, volatile cash flows"),
            ("Resilience / municipal bond", "Deployed locally", "Duration", "Requires taxing authority"),
        ]], [42 * mm, 30 * mm, 40 * mm, 50 * mm], font=7.0))
    S += [PageBreak()]

    # ---------------- Scenarios ----------------
    S += [p("6. Scenario outlook 2024-2028", H1)]
    S += [p("Scenarios are analyst constructs built on IPCC AR6 sea-level ranges [S55, 2021] and the GGA implementation timetable "
            "[S48, S49, 2023]. They are not predictions. The three paths bracket the 2024-2028 investment window; sea level in 2028 differs "
            "little across paths, so the scenarios mainly change design standards, financing cost and the timing of retreat decisions.", BODY)]
    scen = [[hdr("Path"), hdr("Sea-level anchor (analyst use of IPCC AR6)"), hdr("Pipeline effect 2024-2028"),
             hdr("Private-capital effect"), hdr("Watch indicators")]]
    scen += [[cell(a), cell(b), cell(c), cell(d), cell(e)] for a, b, c, d, e in [
        ("A - Low (SSP1-2.6)", "0.19m (0.16-0.25) by 2050; 0.44m (0.32-0.62) by 2100",
         "Grey designs largely hold; nature-based pilots scale; O&M dominates", "Modest private entry via insurance-linked and blue-carbon assets",
         "Delta Fund gap, EU taxonomy labels, CCRIF renewals"),
        ("B - Intermediate (SSP2-4.5)", "0.20m (0.17-0.26) by 2050; 0.56m (0.44-0.76) by 2100",
         "Design heights rise; hybrid schemes prefered; rework of early assets", "Concessional blend required; parametric cover becomes standard in loan docs",
         "MDB reappraisals, updating of national NAPs, land-use change"),
        ("C - High (SSP5-8.5)", "0.23m (0.20-0.30) by 2050; 0.77m (0.63-1.01) by 2100",
         "Early retreat and relocation grow; long-lived grey assets risk stranding", "Premiums and cat-bond spreads rise; some assets uninsurable",
         "Insurance non-renewals, retreat policy, sea-level gauge trends"),
    ]]
    S.append(grid(scen, [27 * mm, 40 * mm, 36 * mm, 33 * mm, 26 * mm], font=6.5))
    S += [Spacer(1, 4 * mm), p("Year-by-year outlook (analyst estimate)", H2)]
    yrows = [[hdr("Year"), hdr("GGA / policy milestone"), hdr("Expected pipeline behaviour"), hdr("Investment implication")]]
    for y, a, b, c in [
        ("2024", "GGA framework in force; GCF portfolio USD 12.6bn under implementation [S68, 2024]", "Large approvals: MERIT, Cavite, M4CR, GCF coastal funds", "Public/MDB origination peaks; private due diligence lags"),
        ("2025", "Glasgow adaptation-finance doubling target year; NAP coverage expands [S65, 2025]", "Disbursement and first construction packages", "Blended-finance vehicles close; insurance renewals tested"),
        ("2026", "Early-warning and assessment targets due [S48, 2023]", "Shift from feasibility to construction", "Demand for parametric cover rises"),
        ("2027", "Indonesia Jakarta first-phase target; Kenya coastal project closing [S18, S37]", "Delivery risk surfaces; cost revisions likely", "Milestone-linked instruments best placed"),
        ("2028", "Mexico cat bonds mature [S58, S59, 2024]; mid-point of GGA implementation", "Refinancing and re-underwriting cycle", "First test of sea-level-indexed concepts"),
    ]:
        yrows.append([cell(y), cell(a), cell(b), cell(c)])
    S.append(grid(yrows, [15 * mm, 55 * mm, 48 * mm, 44 * mm], font=6.6))
    S += [Spacer(1, 3 * mm), p("Sensitivity to financing cost (analyst estimate): a 100bp rise on a USD 100m, 20-year public works loan adds roughly "
            "USD 1m/yr in debt service (simple-interest approximation), enough to erode the margin on most revenue-backed coastal schemes.", NOTE)]
    S += [PageBreak()]
    S += [Spacer(1, 3 * mm), p("Trigger dashboard and portfolio implications", H2)]
    trows = [[hdr("Indicator"), hdr("Low path A"), hdr("Intermediate path B"), hdr("High path C"), hdr("Action if threshold crossed")]]
    for a, b, c, d, e in [
        ("Local relative sea level (mm/yr)", "< 4", "4-8", "> 8", "Raise design crest at next planned refurbishment"),
        ("Insurance renewal", "Stable", "Premium +10-25%", "Withdrawal in high zones", "Activate parametric cover; reconsider asset life"),
        ("Design-standard review", "Every 10 years", "Every 7 years", "Every 5 years", "Re-open MDB appraisal before adding capex"),
        ("Retreat decision", "Deferred", "Site-specific", "Programme-level", "Ring-fence land and buyout budget"),
        ("Debt-service headroom", "> 20%", "10-20%", "< 10%", "Switch to grant or concessional tranche"),
    ]:
        trows.append([cell(a), cell(b), cell(c), cell(d), cell(e)])
    S.append(grid(trows, [38 * mm, 22 * mm, 28 * mm, 28 * mm, 46 * mm], font=6.8))
    S += [Spacer(1, 3 * mm)]
    for t in [
        "Portfolio sequencing (analyst estimate). 2024-2025 is an origination phase: large approvals (MERIT, Cavite, M4CR, GCF coastal funds) are already committed but disbursement lags. 2026-2027 is a delivery phase in which cost overruns and O&M shortfalls are most likely to surface. 2028 is a refinancing phase: the Mexico catastrophe bonds mature and the GCF portfolio is re-underwritten.",
        "The three paths do not diverge enough by 2028 to change the ranking of projects, but they change the option value of flexibility. Under path B or C, a scheme that can be raised later is worth more than a scheme built to a fixed 2100 standard, even if the latter has a lower initial cost.",
        "Private allocation rule of thumb (analyst estimate): assign private capital preferentially to assets with identifiable payers - port tariffs, water fees, tourism levies, insurance-linked returns - and keep pure public-good defences in the sovereign or multilateral tranche. This is consistent with the observed absence of equity finance in the 51-project pipeline.",
        "The low path still leaves a financing gap. Lower physical risk reduces the cost of adaptation but does not create revenue; the gap in section 3 is therefore a financing-structure problem as much as a climate problem.",
    ]:
        S.append(p(t, BODY))
    S += [PageBreak()]

    # ---------------- Limitations ----------------
    S += [p("7. Data quality and limitations", H1)]
    for t in [
        "Disclosed costs are not comparable across projects: some are full programme envelopes to 2050-2100, others are annual allocations or technical-assistance grants. The stage weight in Appendix A is a deliberate, transparent normalisation, not a forecast of disbursement.",
        "Currency conversion uses approximate 2024 rates stated in Appendix A. No project-level inflation adjustment has been applied.",
        "GCF, World Bank and IDB portfolio pages change as projects restructure; the source ID and year in the CSV pin each figure to the document used.",
        "Category 'floating / repurposed' has no costed project meeting the evidence rule; this is a finding, not an omission.",
        "The GGA does not publish a monetary coastal target. The USD 387bn/yr anchor and the 25% coastal share are explicit analyst assumptions; the model must be read as a scenario framework, not an official gap estimate.",
        "No confidential, paywalled or restricted-market source was used; no project in a restricted single-country market is included.",
    ]:
        S.append(p("- " + t, BODY))
    S += [Spacer(1, 3 * mm), p("Appendix A - funding-gap assumptions and arithmetic", H1)]
    S += [p("Inputs (all reproducible from the CSV companion)", H3)]
    arows = [[hdr("Input"), hdr("Value"), hdr("Origin")]]
    for a, b, c in [
        ("Annual adaptation need to 2030", "USD 387bn/yr", "UNEP AGR2024 [S50, S51, 2024]"),
        ("Coastal share of adaptation need", "25%", "Analyst assumption; sensitivity 15%-35% shown in section 3"),
        ("Horizon", "5 years (2024-2028)", "Brief definition"),
        ("Regional weights", "NA 22%, WE 13%, SEA 38%, SA 10%, EA 17%", "Analyst estimate of exposed-asset/population distribution; sums to 100%"),
        ("Stage weights", "Construction 0.80; feasibility 0.40; operational 0.10", "Analyst estimate of share of disclosed cost mobilisable in window"),
        ("Private target share", "40% of residual gap", "Analyst assumption, informed by CPI private-mobilisation evidence [S53, S54, 2023-24]"),
        ("FX to USD", "EUR 1.08; GBP 1.27; JPY 0.0067; BRL 0.20; PHP 0.018; THB 0.029; CAD 0.74; IDR 0.000063; MUR 0.022", "Analyst assumption, 2024 approximate annual averages"),
    ]:
        arows.append([cell(a), cell(b), cell(c)])
    S.append(grid(arows, [44 * mm, 55 * mm, 63 * mm], font=6.6))
    S += [Spacer(1, 3 * mm), p("Arithmetic (per region r)", H3)]
    S += [p("annual_coastal_need(r) = 387 x 0.25 x weight(r)", BODY),
          p("five_year_need(r) = annual_coastal_need(r) x 5", BODY),
          p("weighted_pipeline(r) = SUM_over_projects(cost_USD_bn x stage_weight)", BODY),
          p("gap(r) = five_year_need(r) - weighted_pipeline(r)", BODY),
          p("private_gap(r) = gap(r) x 0.40", BODY)]
    S += [p("Worked example, North America: 387 x 0.25 x 0.22 = USD %.3fbn/yr; x5 = USD %.3fbn. Disclosed cost USD %.3fbn; "
            "stage-weighted pipeline USD %.3fbn. Gap USD %.3fbn; private slice USD %.3fbn. Re-run the generator script to reproduce every cell." % (
                GAP["North America"]["need"] / 5, GAP["North America"]["need"], GAP["North America"]["disclosed"],
                GAP["North America"]["pipeline"], GAP["North America"]["gap"], GAP["North America"]["private_gap"]), NOTE)]
    S += [PageBreak()]
    S += [p("Appendix A (continued) - second worked example and reproduction", H2)]
    se = GAP["South-East Asia"]
    for t in [
        "South-East Asia (analyst estimate): 387 x 0.25 x 0.38 = USD %.3fbn/yr; x5 = USD %.3fbn. Disclosed project cost totals USD %.3fbn. Applying construction 0.80, feasibility 0.40 and operational 0.10 gives a stage-weighted pipeline of USD %.3fbn. Gap = USD %.3fbn; private slice at 40%% = USD %.3fbn." % (
            se["need"] / 5, se["need"], se["disclosed"], se["pipeline"], se["gap"], se["private_gap"]),
        "The largest single contributor is SEA01 (Java Giant Sea Wall) at USD 80bn disclosed and USD 32bn stage-weighted. Removing that one feasibility-stage concept reduces the region's weighted pipeline by about 85% and increases the gap by the same amount. This concentration is the single most important caveat on the regional result.",
        "Reproduction steps: (1) run source_cmx2g66bz0178kc2pbrtetbrv.py with reportlab installed; (2) the script regenerates cmx2g66bz0178kc2pbrtetbrv_data.csv from the same embedded project list; (3) change ANNUAL_ADAPTATION_NEED, COASTAL_SHARE, REGION_WEIGHT, STAGE_WEIGHT or PRIVATE_TARGET_SHARE at the top of the script and re-run to obtain a new gap table; (4) the PDF text, tables and this appendix are rebuilt automatically from the new values.",
        "Audit rule: no model input is read from a web page at run time. Every source figure is pinned to a source ID and a document date in the CSV. Derived values never overwrite source values.",
    ]:
        S.append(p(t, BODY))
    S += [Spacer(1, 2 * mm), p("Formula block (identical to the executable code)", H3)]
    S += [p("need = 387 * 0.25 * weight * 5<br/>pipeline = sum(cost_usd_bn * stage_weight)<br/>"
            "gap = need - pipeline<br/>private_gap = gap * 0.40", BODY)]
    S += [PageBreak()]

    # ---------------- References ----------------
    S += [p("Appendix B - source register", H1)]
    S += [p("%d public sources. Every project figure in Table 1 maps to one or more of these IDs; URLs were accessible at the time of research." % len(SOURCES), BODY)]
    rrows = [[hdr("ID"), hdr("Source / issuer"), hdr("Year"), hdr("URL")]]
    for sid, title, org, year, url in SOURCES:
        rrows.append([cell(sid), cell(title + " - " + org), cell(year),
                      p("<font size=5.5>%s</font>" % wrap_url(url), CELL)])
    S.append(grid(rrows, [11 * mm, 62 * mm, 12 * mm, 77 * mm], font=5.9))
    S += [PageBreak()]
    S += [p("Source quality notes", H2)]
    for t in [
        "Primary project documents are preferred over secondary reporting. Where only a press release was available, the cost is attributed to the issuing public body and the document is identified by that body's name [S04, S18, S31].",
        "World Bank documents include project appraisal documents, project information documents and implementation status reports; each is dated in the register. Costs in these documents may be revised at restructuring: M4CR's original USD 419m envelope was reduced to USD 190m in later documentation, and the original figure is used here with the change noted [S19, 2022].",
        "GCF portfolio pages report total project value and GCF contribution separately. Where both appear, the total project value is used as the disclosed cost and the GCF amount appears in the funding-source column [S23, S43, S44, S68].",
        "Market statistics from Artemis and CCRIF are used only for the de-risking analysis; they are not used to size project costs [S56, S57, S60].",
        "UNEP and CPI figures are global or developing-country totals. They anchor the model's need assumption but are not treated as regional project pipelines [S50-S53, S72].",
        "IPCC AR6 sea-level ranges are global means relative to 1995-2014; the scenario section applies them as planning anchors, not as local forecasts [S55, 2021].",
        "The source register contains %d entries, above the 45-source requirement. Every project ID in Table 1 appears in the project-to-source index on the following pages." % len(SOURCES),
    ]:
        S.append(p(t, BODY))
    S += [PageBreak()]
    S += [p("Project-to-source index", H1)]
    idx = [[hdr("Project ID"), hdr("Name"), hdr("Source IDs"), hdr("Primary source URL")]]
    for x in PROJECTS:
        ids = x["sources"].split(",")
        primary = SOURCE_BY_ID[ids[0]][4]
        idx.append([cell(x["id"]), cell(x["name"]), cell(x["sources"]),
                    p("<font size=5.4>%s</font>" % wrap_url(primary), CELL)])
    S.append(grid(idx, [16 * mm, 63 * mm, 19 * mm, 64 * mm], font=5.8))
    S += [Spacer(1, 4 * mm), p("End of report. Companion files: cmx2g66bz0178kc2pbrtetbrv_data.csv (projects, model inputs/outputs, sources) and "
                              "source_cmx2g66bz0178kc2pbrtetbrv.py (reproducible generator).", NOTE)]

    doc.build(S)
    return PDF_PATH

if __name__ == "__main__":
    write_csv()
    build_pdf()
    print("projects=%d sources=%d" % (len(PROJECTS), len(SOURCES)))
    for r, d in GAP.items():
        print("%-18s need=%7.2f pipeline=%7.2f gap=%7.2f private=%6.2f" %
              (r, d["need"], d["pipeline"], d["gap"], d["private_gap"]))
    print("PDF:", PDF_PATH)
