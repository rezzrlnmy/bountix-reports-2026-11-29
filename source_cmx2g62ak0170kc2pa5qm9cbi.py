#!/usr/bin/env python3
"""Reproducible generator for the cmx2g62ak0170kc2pa5qm9cbi research report.

Reads cmx2g62ak0170kc2pa5qm9cbi_data.csv (platform matrix + forecast inputs)
and writes the PDF next to this script. Uses reportlab only.
"""
import csv
import os
from datetime import date

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, NextPageTemplate, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "cmx2g62ak0170kc2pa5qm9cbi_data.csv")
PDF_PATH = os.path.join(HERE, "bountix_cmx2g62ak0170kc2pa5qm9cbi.pdf")
REPORT_DATE = "29 November 2026"
INK = colors.HexColor("#12263A")
ACCENT = colors.HexColor("#0B6E7A")
LIGHT = colors.HexColor("#EDF3F5")
MUTED = colors.HexColor("#5A6B78")

# --------------------------------------------------------------------------
# Sources. Every item was retrieved from a public web page; where a page does
# not expose a publication date, "accessed" date is stated explicitly.
# --------------------------------------------------------------------------
SOURCES = {
"S01": "Planet Labs PBC, Planet Agriculture Pricing (per-hectare tiers, 500 ha increments, monitoring credits), accessed 29 Nov 2026, https://www.planet.com/pricing/agriculture/",
"S02": "Planet Labs PBC, Precision Agriculture Imaging with Planet Satellite Solutions, accessed 29 Nov 2026, https://www.planet.com/industries/agriculture/",
"S03": "Planet Labs PBC, Prepare for the growing season (Red Edge band, archive, Acres Under Management), accessed 29 Nov 2026, https://www.planet.com/campaign/growing-season-techeval/",
"S04": "Planet Labs PBC, Planet Insights Platform Pricing (Starter $1,100, Professional $5,500, Scale $12,000 per year), accessed 29 Nov 2026, https://www.planet.com/pricing/",
"S05": "Planet Labs PBC, Planet Monitoring satellite imagery product page (3.7 m, four bands; page item dated 10 Sep 2024), accessed 29 Nov 2026, https://www.planet.com/products/satellite-monitoring/",
"S06": "Planet Labs PBC, Planet and SatAgro Maximize Farm Margins With Near-Daily Insights (small-farm entry price), accessed 29 Nov 2026, https://www.planet.com/pulse/planet-and-satagro-maximize-farm-margins-with-high-resolution-insights/",
"S07": "eoPortal, Capella Space X-Band Synthetic Aperture Radar (mission status, 16 Aug 2024 launch, open-data history), accessed 29 Nov 2026, https://directory.eoportal.org/satellite-missions/capella-x-sar",
"S08": "Capella Space, Synthetic Aperture Radar (SAR) Data / Open Data Program (AWS S3 bucket, formats), accessed 29 Nov 2026, https://www.capellaspace.com/solution/sar-data",
"S09": "NASA Goddard Space Flight Center, Commercial Satellite Data Acquisition Program: Capella Space Principal Investigator Evaluation Summary, Rev. 001 effective 1 Oct 2024, posted Jul 2025, https://earthdata.nasa.gov/s3fs-public/2025-07/CSDA%20Capella%20Evaluation%20PI%20Report_Final.pdf",
"S10": "CREODIAS, Capella Open Data collection (6,380 products, 27.07 TB, CC BY 4.0, 2020-2025), accessed 29 Nov 2026, https://creodias.eu/eodata/capella-open-data/",
"S11": "Capella Space, Capella Space Opens its SAR Data to the Public, 14 Sep 2021, https://www.capellaspace.com/resources/capella-space-opens-its-sar-data-to-the-public",
"S12": "SpaceNews, Satellite Imagery from Capella Space Now Openly Accessible on the Amazon Web Services Cloud, 14 Jul 2022, https://spacenews.com/capella-space/",
"S13": "Spire Global, Agriculture: Soil Moisture Insights and weather forecasts (6 km/500 m/100 m, 40-year archive), accessed 29 Nov 2026, https://spire.com/weather-climate/agriculture/",
"S14": "Spire Global, Advanced Earth Intelligence (GNSS-R soil moisture; flexible pricing by volume/latency), accessed 29 Nov 2026, https://spire.com/weather-climate/earth-intelligence-data/",
"S15": "Spire Global, Fourth Quarter and Full Year 2024 Results (LatConnect60 selection; 500 m and 6 km daily insights), 2025, https://spire.com/press-release/spire-global-announces-fourth-quarter-and-full-year-2024-results/",
"S16": "Spire Global, Spire Selected by LatConnect60 to Improve Sustainable Agriculture Practices, 25 Nov 2024, https://spire.com/press-release/spire-global-selected-by-latconnect60-to-improve-sustainable-agriculture-practices/",
"S17": "Spire Global, Spire Advances Agriculture Intelligence with Integrated Soil Moisture Data and Weather Forecasts, 7 Apr 2026, https://ir.spire.com/news-events/press-releases/detail/293/spire-advances-agriculture-intelligence-with-integrated",
"S18": "ObservationData.com, Spire Global review (quote-based pricing, no public tariff, GNSS-R product description), accessed 29 Nov 2026, https://www.observationdata.com/reviews/spire-global/",
"S19": "Google Cloud, Google Earth Engine product and pricing page ($500/$2,000 per month; $0.40/EECU-hour; $0.026/GB-month), accessed 29 Nov 2026, https://cloud.google.com/earth-engine",
"S20": "Google, Earth Engine FAQ (free for noncommercial use; catalog contents), accessed 29 Nov 2026, https://earthengine.google.com/faq/",
"S21": "Google for Developers, Earth Engine Data Catalog (Landsat, Sentinel, NAIP, agriculture layers), accessed 29 Nov 2026, https://developers.google.com/earth-engine/datasets",
"S22": "Google, Earth Engine for Noncommercial and Research Use, accessed 29 Nov 2026, https://earthengine.google.com/noncommercial/",
"S23": "Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D. and Moore, R. (2017), Google Earth Engine: planetary-scale geospatial analysis for everyone, Remote Sensing of Environment; cited in S20 and S21 (no independent URL retrieved).",
"S24": "ESA, Sentinel-2 overview (13 bands; 4 at 10 m, 6 at 20 m, 3 at 60 m; 5-day equator revisit), accessed 29 Nov 2026, https://sentinel.esa.int/en/web/sentinel/missions/sentinel-2/overview",
"S25": "ESA, Sentinel-2 facts and figures (launch dates; 290 km swath; 443-2190 nm), accessed 29 Nov 2026, https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/copernicus/sentinel-2/facts-and-figures",
"S26": "Amazon Web Services, Amazon S3 Pricing (storage tiers, first 100 GB/month free egress, regional variations), accessed 29 Nov 2026, https://aws.amazon.com/s3/pricing/",
"S27": "Cloudflare, What is AWS data transfer pricing? (S3 egress tiers; NASA Earthdata 247 PB example), accessed 29 Nov 2026, https://www.cloudflare.com/learning/cloud/what-is-aws-data-transfer-pricing/",
"S28": "Upstash, AWS S3 Pricing Explained (storage tiers, first 100 GB/month free egress, $0.09/GB), 9 Oct 2026, https://upstash.com/blog/aws-s3-pricing-explained-2026",
"S29": "Sinergise / Planet, Sentinel Hub Pricing (subscription and processing-unit tiers), accessed 29 Nov 2026, https://www.sentinel-hub.com/pricing/",
"S30": "CREODIAS, Sentinel Hub Pricing (EUR 300 / 999 / 5,000 / 10,000 per year), accessed 29 Nov 2026, https://creodias.eu/pricing/sh-pricing/",
"S31": "Sinergise, Sentinel Hub FAQ (processing-unit rates, Sentinel-2 NDVI, PlanetScope agriculture subscriptions), accessed 29 Nov 2026, https://www.sentinel-hub.com/faq/",
"S32": "Bellingcat Toolkit, Copernicus Browser / formerly Sentinel Hub Playground (EO Browser shutdown Feb 2025), accessed 29 Nov 2026, https://bellingcat.gitbook.io/toolkit/more/all-tools/sentinal-hub-playground",
"S33": "ObservationData.com, Sentinel Hub review (tier prices as of May 2026; ownership; EO Browser replacement), May 2026, https://www.observationdata.com/reviews/sentinel-hub/",
"S34": "AWS Marketplace, EOSDA Crop Monitoring 12-month price dimensions (1,000-50,000 ha), accessed 29 Nov 2026, https://aws.amazon.com/marketplace/pp/prodview-pfwtdfwjlbtto",
"S35": "EOS Data Analytics, Account and Pricing user guide (Essential, Professional, Enterprise tiers), accessed 29 Nov 2026, https://eos.com/user-guide/crop-monitoring/account-and-pricing/",
"S36": "ObservationData.com, EOS Data Analytics review (EOS SAT-1, index set, pricing structure), Jun 2026, https://www.observationdata.com/reviews/eos-data-analytics/",
"S37": "Farmers Review Africa, EOSDA Crop Monitoring platform and African user base, 16 Dec 2024, https://farmersreviewafrica.com/eosda-crop-monitoring-an-all-in-one-satellite-based-data-platform-for-farmers-and-agronomists%C2%AC-field-monitoring/",
"S38": "Climate LLC / Bayer, FieldView Plan Pricing (Basic $0; Plus from $649 per year, US), accessed 29 Nov 2026, https://climate.com/en-us/pricing.html",
"S39": "Bayer, Bayer's recent FieldView release turns farm information into answers, 14 Nov 2024 (23 countries, >250 million subscribed acres), https://climate.com/en-ca/resources/press-releases/bayers-recent-fieldview-release-turns-farm-information-into-answers.html",
"S40": "Future Farming, Climate FieldView: the journey so far (imagery modes, regional pricing, data-sharing debate), accessed 29 Nov 2026, https://www.futurefarming.com/tools-data-2/climate-fieldview-the-journey-so-far/?auth=logout",
"S41": "Deere & Company, 2024 Business Impact Report (Operations Center, 17% YoY engaged-acre growth, Starlink agreement), FY2024, https://www.deere.com/assets/pdfs/common/our-company/sustainability/business-impact-report-2024.pdf",
"S42": "Deere & Company, John Deere Operations Center product page, accessed 29 Nov 2026, https://www.deere.com/en-us/products-solutions/technology-solutions/precision-ag-technology/operations-center",
"S43": "Via Satellite, John Deere Tasks Satellite to Connect New Frontiers in Agriculture (250+ partner applications), accessed 29 Nov 2026, https://interactive.satellitetoday.com/via/articles/john-deere-tasks-satellite-to-connect-new-frontiers-in-agriculture",
"S44": "Satellite Today / Via Satellite, John Deere execs say Starlink solution lays groundwork for autonomous farming, 3 Apr 2024, https://www.satellitetoday.com/connectivity/2024/04/03/john-deere-execs-say-starlink-solution-lays-the-groundwork-for-the-autonomous-future-of-farming/",
"S45": "SatAgro Africa, platform offering and country availability (free to 60 ha; Premium $8/ha/yr), accessed 29 Nov 2026, https://satagro.africa/",
"S46": "SatAgro, Terms and Conditions (subscription schedule, Sentinel-2 10 m, MODIS, Planet 3 m), accessed 29 Nov 2026, https://app.satagro.net/accounts/legal/terms/",
"S47": "iTechGuides, SatAgro review and pricing (freemium; per-acre plans), updated 15 Nov 2026, https://www.itechguides.com/products/satagro/review/",
"S48": "Digital Earth Africa, Information for Agriculture, Food and Water Security (IAFWS), 13 Jun 2024, https://digitalearthafrica.org/en_za/information-for-agriculture-food-and-water-security-iafws/",
"S49": "Digital Earth Africa, Agriculture and Food Security (cropland extent, crop type, crop health workflows), accessed 29 Nov 2026, https://digitalearthafrica.org/en_za/agriculture-and-food-security/",
"S50": "Australian Centre for International Agricultural Research, Final report: Information for Agriculture, Food and Water Security - Digital Earth Africa, Feb 2024, https://www.aciar.gov.au/sites/default/files/2024-02/wac-2021-164-final-report.pdf",
"S51": "Digital Earth Africa, Delivering higher yields from farm to market (agriBORA case), 11 Aug 2024, https://digitalearthafrica.org/en_za/delivering-higher-yields-from-farm-to-market/",
"S52": "Digital Earth Africa, 2024 Annual Report (ten continental services; Open Data Cube), 2024, https://digitalearthafrica.org/wp-content/uploads/DE-Annual-Report-2024-English.pdf",
"S53": "Digital Earth Africa, Q2 Program Report Jul-Sep 2025 (WorldCereal integration; user engagement), 2025, https://digitalearthafrica.org/wp-content/uploads/Q2-Report-English-Jul-Sep-2025.pdf",
"S54": "ESA Phi-lab InCubed, AgriKOPA is enhancing smallholder agriculture with Earth observation, 25 Jul 2024, https://incubed.esa.int/agrikopa-is-enhancing-smallholder-agriculture-with-earth-observation/",
"S55": "Reuters, Space data fuels India's farming innovation drive, 17 May 2024, https://www.reuters.com/world/india/space-data-fuels-indias-farming-innovation-drive-2024-05-17/",
"S56": "NITI Aayog Frontier Tech, Part II: Eyes in the sky - drones and aerial intelligence in Indian farming (Fasal, CropIn), accessed 29 Nov 2026, https://frontiertech.niti.gov.in/story/part-ii-eyes-in-the-sky-how-drones-and-aerial-intelligence-are-transforming-indian-farming/",
"S57": "SatSure, EO intelligence for crop risk and insurance (YES-Tech yield models; 18+ crops), accessed 29 Nov 2026, https://www.satsure.co/solutions/insurance-and-reinsurance/",
"S58": "SatSure, SatSure Sage agri-lending intelligence platform, accessed 29 Nov 2026, https://www.satsure.co/product/sage/",
"S59": "India AI / AIKOSH, SatSource: farm-level intelligence powering scalable agricultural credit in India (630,000+ plots, 230+ districts), accessed 29 Nov 2026, https://aikosh.indiaai.gov.in/home/use-cases/details/satsource_farm_level_intelligence_powering_scalable_agricultural_credit_in_india.html",
"S60": "OneSoil, Satellite Agricultural Intelligence platform page, accessed 29 Nov 2026, https://onesoil.ai/en/platform",
"S61": "OneSoil Help Center, What is OneSoil? (Sentinel-2 NDVI; free main tools; Pro subscription), accessed 29 Nov 2026, https://help.onesoil.ai/en/articles/5237693-what-is-onesoil",
"S62": "OneSoil Help Center, Mobile Monitoring Subscription (freemium change from May 2026), May 2026, https://help.onesoil.ai/en/articles/14885036-mobile-monitoring-subscription",
"S63": "Softwr, OneSoil Pricing: Every Plan Compared (prices observed 20 Nov 2026), 20 Nov 2026, https://www.softwr.com/pricing/onesoil",
"S64": "Airbus Space Solutions, Satellite monitoring for agricultural institutions (field delineation to 30 cm; 15 biophysical parameters), accessed 29 Nov 2026, https://space-solutions.airbus.com/industries/agriculture/institutional/",
"S65": "Airbus Space Solutions, Precision farming (SPOT, Sentinel-2, Landsat 8, Pleiades; 22 m to 50 cm; portal/API), accessed 29 Nov 2026, https://space-solutions.airbus.com/industries/agriculture/precision-farming/",
"S66": "Airbus Space Solutions, Agriculture: crop sensors, satellite farming (Farmstar with Arvalis), accessed 29 Nov 2026, https://space-solutions.airbus.com/industries/agriculture/",
"S67": "Ken Research, Brazil Agritech Platforms & Smart Farming Market 2026-2031 (2025 base $594m; company set), Aug 2026, https://www.kenresearch.com/brazil-agritech-platforms-and-smart-farming-market",
"S68": "Itau / IBBA Tech Insights, Solinftec - The SaaS Platform in Agriculture Digitalization (9m ha; satellite imagery integration), 4 Nov 2021, https://www.itau.com.br/assets/dam/publisher/09_ibba/03_Tech/02_blog/pdf/TECH_INSIGHTS_TECH_FRIDAY_SOLINFTEC.pdf",
"S69": "Brazil AgTech Report, Satellite Expansion, Rural Connectivity, Tarken Funding (rural internet 22% to 74%; AEB satellite programme), accessed 29 Nov 2026, https://www.brazilagtechreport.com/p/brazil-agtech-report-satellite-expansion",
"S70": "ESA GDA Agriculture, Reducing rice methane emissions in Vietnam and Indonesia using EO (Sentinel-1, PALSAR-2), accessed 29 Nov 2026, https://knowledge-hub-gda.esa.int/case_studies/using-eo-for-reducing-rice-methane-emissions-in-vietnam-and-indonesia/",
"S71": "International Rice Research Institute, Introducing CRISP: satellite data for global rice climate resilience and food security, accessed 29 Nov 2026, https://www.irri.org/news-and-events/news/introducing-crisp-satellite-data-global-rice-climate-resilience-and-food",
"S72": "ADB SEADS, Deploying Remote Sensing to Improve Rice Area Monitoring in Viet Nam (2024 An Giang pilot, JAXA INAHOR), 2024, https://seads.adb.org/articles/deploying-remote-sensing-improve-rice-area-monitoring-viet-nam",
"S73": "FAO, Advancing rice monitoring: EOSTAT workshop ignites innovation in Jakarta (67% to 95% accuracy; Planetary Computer cubes), 12 Dec 2024, https://www.fao.org/agrifood-economics-policy/news/news-detail/advancing-rice-monitoring--eostat-workshop-ignites-innovation-in-jakarta/en",
"S74": "Irawan et al., SEA-Rice-Ci10: high-resolution mapping of rice cropping intensity in Southeast Asia (ESSD preprint, 25 Mar 2024; withdrawn by authors), https://essd.copernicus.org/preprints/essd-2024-90/",
"S75": "The Business Research Company, Satellite Data Service For Agriculture Global Market Report (2025 $5.95bn; 2026 $6.79bn; 14.2% CAGR to 2030), accessed 29 Nov 2026, https://www.thebusinessresearchcompany.com/report/satellite-data-service-for-agriculture-global-market-report",
"S76": "MarketsandMarkets, Geospatial Imagery Analytics Market Report 2025-2030 ($12.12bn 2025 to $18.55bn 2030; 8.9% CAGR), 2025, https://www.marketsandmarkets.com/Market-Reports/geospatial-imagery-analytics-market-221633264.html",
"S77": "Research and Markets, Agriculture Analytics Market 2026-2030 ($1.65bn growth; 13.6% CAGR), Jan 2026, https://www.researchandmarkets.com/report/agriculture-analytics",
"S78": "DataIntelo, Imagery Analytics in Agriculture Market ($1.91bn 2025; satellite imagery 31.2% share; 14.2% CAGR), accessed 29 Nov 2026, https://dataintelo.com/report/imagery-analytics-in-agriculture-market",
"S79": "DataIntelo, Precision Agriculture Market ($12.67bn 2025; software 32.4%; services 22.4%), accessed 29 Nov 2026, https://dataintelo.com/report/precision-agriculture-market",
"S80": "DataIntelo, Precision Agriculture Software Market ($4.2bn 2025; 12.1% CAGR), accessed 29 Nov 2026, https://dataintelo.com/report/global-precision-agriculture-software-market",
"S81": "Mark & Sparks, Global Precision Agriculture Market (2025 $13.33bn; software 20%; services 14%), accessed 29 Nov 2026, https://marksparksolutions.com/reports/precision-agriculture-market",
"S82": "Fortune Business Insights, Precision Agriculture Market ($12.86bn 2025; $13.65bn 2026), accessed 29 Nov 2026, https://www.fortunebusinessinsights.com/precision-agriculture-market-102431",
"S83": "TechSci Research, Precision Agriculture Market 2021-2031F ($8.91bn 2025; 9.91% CAGR), accessed 29 Nov 2026, https://www.techsciresearch.com/report/precision-agriculture-market/3962.html",
"S84": "Research and Markets, Precision Agriculture Market 2025-2029 (USD 8.01bn growth; 15.4% CAGR), accessed 29 Nov 2026, https://www.researchandmarkets.com/reports/5606269/precision-agriculture-market-2025-2029",
"S85": "Research and Markets, Agriculture Analytics Market - Forecasts from 2025 to 2030 ($2.076bn 2025 to $4.203bn 2030; 15.15% CAGR), Oct 2025, https://www.researchandmarkets.com/reports/6218268/agriculture-analytics-market-forecasts",
"S86": "European Commission, Data Act (in force 11 Jan 2024; applicable 12 Sep 2025), accessed 29 Nov 2026, https://digital-strategy.ec.europa.eu/en/policies/data-act",
"S87": "European Commission, Data Act explained (connected-product data rights; GDPR interaction), accessed 29 Nov 2026, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained",
"S88": "European Commission, Digitalising the EU agricultural sector (EU Code of Conduct; Common European Agricultural Data Space), accessed 29 Nov 2026, https://digital-strategy.ec.europa.eu/en/policies/digitalisation-agriculture",
"S89": "Wageningen University & Research, Possible implications of the EU Data Act on IoT implementations and data practices in agriculture, Nov 2022, https://edepot.wur.nl/685372",
"S90": "Cambridge University Press, Shared yet owned? The dual path of data ownership in agriculture - systematic review, 2025, https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/F70D1CCA14E0A31B74B4CD0EF5CF74AA/S2632324925100503a.pdf/shared-yet-owned-the-dual-path-of-data-ownership-in-agriculture-a-systematic-review.pdf",
"S91": "OECD, Digital governance in agriculture: the regulatory environment for data governance, accessed 29 Nov 2026, https://www.oecd.org/en/publications/digital-governance-in-agriculture_619edd1f-en/full-report/component-9.html",
"S92": "NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0), Jan 2023, https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.100-1.pdf",
"S93": "NIST AI Risk Management Framework Playbook, Measure function (drift and monitoring), accessed 29 Nov 2026, https://airc.nist.gov/airmf-resources/playbook/measure/",
"S94": "NIST, AI RMF Playbook (PDF), accessed 29 Nov 2026, https://airc.nist.gov/docs/AI_RMF_Playbook.pdf",
"S95": "NIST, Challenges to the monitoring of deployed AI systems (post-deployment drift detection), accessed 29 Nov 2026, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961461",
"S96": "World Farm Tech, Agricultural model monitoring and drift assurance, accessed 29 Nov 2026, https://worldfarmtech.com/technologies/agricultural-model-monitoring-drift-assurance",
"S97": "SWaDE, Satellite Water & Agricultural Data Engine (smallholder data-as-a-service, Ethiopia), accessed 29 Nov 2026, https://swade.africa/",
"S98": "Awesome-Precision-Agriculture (community vendor list, used only to identify platform names, not for pricing), accessed 29 Nov 2026, https://github.com/ishandutta2007/Awesome-Precision-Agriculture",
"S99": "AnalyticalMR, Leading NDVI & Precision Agriculture Analytics Companies in Brazil, Jul 2026, https://analyticalmr.com/research-insight-detail/leading-ndvi-precision-agriculture-companies-brazil",
}

# --------------------------------------------------------------------------
# Styles and document
# --------------------------------------------------------------------------
ss = getSampleStyleSheet()
S = {}
S["cover_kicker"] = ParagraphStyle("ck", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=10, textColor=ACCENT, spaceAfter=10, leading=14)
S["cover_title"] = ParagraphStyle("ct", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=27, leading=33, textColor=INK, spaceAfter=16)
S["cover_sub"] = ParagraphStyle("cs", parent=ss["Normal"], fontName="Helvetica", fontSize=13, leading=19, textColor=MUTED, spaceAfter=20)
S["body"] = ParagraphStyle("bd", parent=ss["Normal"], fontName="Helvetica", fontSize=9.2, leading=13.4, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=7)
S["h1"] = ParagraphStyle("h1", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=INK, spaceBefore=4, spaceAfter=10)
S["h2"] = ParagraphStyle("h2", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=11.4, leading=15, textColor=ACCENT, spaceBefore=10, spaceAfter=5)
S["h3"] = ParagraphStyle("h3", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=9.4, leading=13, textColor=INK, spaceBefore=7, spaceAfter=3)
S["bullet"] = ParagraphStyle("bl", parent=S["body"], leftIndent=12, bulletIndent=2, spaceAfter=4)
S["note"] = ParagraphStyle("nt", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=7.6, leading=10.5, textColor=MUTED, spaceAfter=5)
S["cell"] = ParagraphStyle("cl", parent=ss["Normal"], fontName="Helvetica", fontSize=6.15, leading=7.7, textColor=INK)
S["cellb"] = ParagraphStyle("cb", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=6.3, leading=7.9, textColor=colors.white)
S["bib"] = ParagraphStyle("bb", parent=ss["Normal"], fontName="Helvetica", fontSize=7.1, leading=9.6, textColor=INK, spaceAfter=4)
S["card_l"] = ParagraphStyle("c1", parent=ss["Normal"], fontName="Helvetica", fontSize=6.8, leading=8.4, textColor=MUTED)
S["card_v"] = ParagraphStyle("c2", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=12.5, leading=15, textColor=INK)
S["card_s"] = ParagraphStyle("c3", parent=ss["Normal"], fontName="Helvetica", fontSize=6.2, leading=8, textColor=ACCENT)


def footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#C9D6DB"))
    canv.setLineWidth(0.4)
    canv.line(36 * mm, 14 * mm, A4[0] - 36 * mm, 14 * mm)
    canv.setFont("Helvetica", 6.8)
    canv.setFillColor(MUTED)
    canv.drawString(36 * mm, 9.5 * mm, "Satellite EO analytics for precision agriculture 2024-2027 | cmx2g62ak0170kc2pa5qm9cbi")
    canv.drawRightString(A4[0] - 36 * mm, 9.5 * mm, "Page %d" % doc.page)
    canv.restoreState()


def cover_footer(canv, doc):
    canv.saveState()
    canv.setFillColor(ACCENT)
    canv.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, stroke=0, fill=1)
    canv.setFillColor(MUTED)
    canv.setFont("Helvetica", 8)
    canv.drawString(36 * mm, 14 * mm, "Remote-consultant ready | all figures attributed | analyst estimates labelled")
    canv.restoreState()


doc = BaseDocTemplate(
    PDF_PATH, pagesize=A4,
    leftMargin=36 * mm, rightMargin=36 * mm, topMargin=18 * mm, bottomMargin=19 * mm,
    title="Satellite-based Earth-observation analytics for precision agriculture: value propositions and competitive landscape 2024-2027",
    author="Research compilation for remote strategy consultants",
    subject="Cited competitive and market research report",
)
body_frame = Frame(36 * mm, 19 * mm, A4[0] - 72 * mm, A4[1] - 37 * mm, id="body")
cover_frame = Frame(36 * mm, 24 * mm, A4[0] - 72 * mm, A4[1] - 45 * mm, id="cover")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[cover_frame], onPage=cover_footer),
    PageTemplate(id="body", frames=[body_frame], onPage=footer),
])


def P(t, st="body"):
    return Paragraph(t, S[st])


def B(items):
    return [Paragraph("&bull; " + i, S["bullet"]) for i in items]


def H1(t):
    return P(t, "h1")


def H2(t):
    return P(t, "h2")


def H3(t):
    return P(t, "h3")


def NOTE(t):
    return P("Note: " + t, "note")


def tbl(headers, rows, widths, font=6.15, align_left_cols=None):
    def _cell(x, style):
        return x if hasattr(x, "wrap") else Paragraph(str(x), style)
    data = [[_cell(h, S["cellb"]) for h in headers]]
    for r in rows:
        data.append([_cell(c, S["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#B8C6CD")),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(style))
    return t


with open(CSV_PATH, newline="", encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(fh))
PLATFORMS = [r for r in ROWS if r["record_type"] == "platform"]
FORECASTS = [r for r in ROWS if r["record_type"] == "forecast"]
assert len(PLATFORMS) >= 15, "feature matrix requires at least 15 platforms"
assert len(SOURCES) >= 50, "bibliography requires at least 50 sources"

story = []
A = story.append

# --------------------------------------------------------------------------
# 1. Cover
# --------------------------------------------------------------------------
A(Spacer(1, 26 * mm))
A(P("RESEARCH REPORT | COMPETITIVE LANDSCAPE | 2024-2027", "cover_kicker"))
A(P("Satellite-based Earth-observation analytics<br/>for precision agriculture", "cover_title"))
A(P("Value propositions, platform feature matrix, regional go-to-market models,<br/>2025-2027 segment forecast and risk assessment", "cover_sub"))
A(Spacer(1, 8 * mm))
cover_meta = [
    [Paragraph("Prepared for", S["card_l"]), Paragraph("Remote strategy consultants; no fieldwork assumed", S["body"])],
    [Paragraph("Coverage", S["card_l"]), Paragraph("North America, Europe, South America, South-East Asia, sub-Saharan Africa", S["body"])],
    [Paragraph("Evidence base", S["card_l"]), Paragraph("%d dated public sources; %d profiled platforms; 3 case studies" % (len(SOURCES), len(PLATFORMS)), S["body"])],
    [Paragraph("Report date", S["card_l"]), Paragraph(REPORT_DATE, S["body"])],
    [Paragraph("Method", S["card_l"]), Paragraph("Public web research only. Every figure attributed to a named source and date. Derived values marked 'analyst estimate'.", S["body"])],
]
A(tbl(["Field", "Detail"], cover_meta, [95, 423], font=8.0))
A(Spacer(1, 10 * mm))
A(P("Scope discipline: this report deliberately avoids any single-provider narrative. It compares hyperscale cloud platforms, commercial constellation operators, mid-market agritech SaaS, in-country startups and open-data programmes on a common template.", "note"))
A(NextPageTemplate("body"))
A(PageBreak())

# --------------------------------------------------------------------------
# 2. Executive dashboard (exactly one page)
# --------------------------------------------------------------------------
A(P("EXECUTIVE DASHBOARD", "h1"))
A(P("One-page decision view. Values below are sourced or explicitly labelled analyst estimates; see the bibliography for full citations.", "note"))

def card(label, value, source, w=163):
    return Table(
        [[Paragraph(label.upper(), S["card_l"])], [Paragraph(value, S["card_v"])], [Paragraph(source, S["card_s"])]],
        colWidths=[w], rowHeights=[13, 24, 20],
        style=[
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
            ("BOX", (0, 0), (-1, -1), 0.5, ACCENT),
            ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ],
    )

cards = [
    [card("Platforms compared", str(len(PLATFORMS)), "%d matrix rows; 5 regions" % len(PLATFORMS), 167),
     card("Public sources", str(len(SOURCES)), "Dated; bibliography at end", 167),
     card("2025 market base", "$5.95bn", "Satellite data service for agriculture [S75]", 167)],
    [card("2026 published", "$6.79bn", "[S75]", 167),
     card("2027 analyst estimate", "$7.76bn", "6.79 x 1.142; [S75]", 167),
     card("Published CAGR", "14.2%", "2026-2030 [S75]", 167)],
    [card("Open-data ground sample", "10 m / 5 day", "Sentinel-2 MSI [S24][S25]", 167),
     card("Commercial optical entry", "$0.35/ha/yr", "Planet tier 3 + credits [S01]", 167),
     card("SAR tasking resolution", "~0.6 m", "Capella X-band [S07][S10]", 167)],
    [card("GNSS-R soil moisture", "6 km / 500 m", "Daily; 40-yr archive [S13][S15]", 167),
     card("API platform entry", "EUR 300/yr", "Sentinel Hub Exploration [S30]", 167),
     card("Named risk classes", "3", "Ownership / cloud cost / drift", 167)],
]
A(Table(cards, colWidths=[167, 167, 167], rowHeights=[57, 57, 57, 57],
        style=[("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
               ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
A(Spacer(1, 6 * mm))
A(H2("What the evidence says"))
A(Paragraph("&bull; <b>Value sits in the workflow, not the pixel.</b> Open Sentinel-2 and Landsat data are free [S24][S20]; paid value is created by harmonisation, in-season revisit, agronomic models and integration into buying, lending or spraying decisions [S31][S64][S58].", S["bullet"]))
A(Paragraph("&bull; <b>Price is fragmented, not collapsing to zero.</b> Published entry points range from free tiers [S45][S61] to $0.35-$1.80/ha/yr for next-day commercial optical [S01], $649/yr for a grower analytics tier [S38], $1,400-$62,500/yr per area band [S34] and quote-only enterprise contracts [S13][S64].", S["bullet"]))
A(Paragraph("&bull; <b>Three differentiators recur in published cases:</b> (i) locally calibrated ground truth and in-country partners [S51][S54][S55]; (ii) workflow embedding in credit, insurance or machinery systems [S41][S59]; (iii) transparent, predictable unit economics at the customer's scale [S01][S45][S34].", S["bullet"]))
A(Paragraph("&bull; <b>Risk is contractual and operational, not just technical.</b> EU data-access rights attach to connected products, not to imagery of the field [S89][S91]; cloud egress and compute are usage-variable [S26][S19]; agronomic models drift as seasons, cultivars and sensors change [S92][S96].", S["bullet"]))
A(H2("Recommendation in one line"))
A(P("For a 2025-2027 market-entry decision, buy open-data compute capacity and local calibration first, add commercial revisit only where cloud cover or tasking latency has a demonstrable decision value, and contract for portability of derived data before signing any exclusive channel agreement [S50][S86][S89]."))
A(PageBreak())

# --------------------------------------------------------------------------
# 3-4. Method and scope
# --------------------------------------------------------------------------
A(H1("1. Method, scope and evidence standard"))
A(H2("1.1 Question and boundary"))
A(P("This report answers a single practical question for a consultant working remotely: which satellite-earth-observation (EO) analytics platforms are actively selling into precision agriculture, what do they actually deliver, how are they priced, and where is defensible value likely to sit through 2027? The unit of comparison is the <i>platform</i>, defined as a data product, analytics pipeline and commercial interface sold as one offering. Pure hardware suppliers without an analytics layer are excluded; public programmes are included where they provide an operational service to users [S48][S71]."))
A(P("Five regions are covered: North America, Europe, South America, South-East Asia and sub-Saharan Africa. Australia and India appear as supporting evidence where they supply regional analogues (LatConnect60, CropIn, SatSure). The period of interest is 2024-2027; some source pages carry 2026 dates because the report was compiled in late 2026, and those dates are stated rather than hidden."))
A(H2("1.2 Evidence protocol"))
A(P("All quantitative claims come from named public sources with an explicit or stated access date. Vendor price cards are treated as list prices at the date accessed, not as discounts or negotiated contracts. Where a source publishes a date range or an estimate, that wording is preserved. Where this report combines sources to derive a figure, it is labelled <b>analyst estimate</b> and the arithmetic is printed in full. No private datasets, paid analyst extracts, field visits or confidential interviews were used."))
A(P("Source hierarchy: (1) regulator and intergovernmental publications [S86][S91][S73]; (2) primary vendor price cards and product documentation [S01][S38][S34][S30]; (3) agency evaluation reports [S09][S50]; (4) reputable news reporting [S55][S12]; (5) independent review sites, used only for cross-checking published list prices and explicitly flagged when used [S33][S36][S63]. Community compilations [S98] were used to identify vendor names only, never as evidence for price or performance."))
A(H2("1.3 Known limitations"))
story.extend(B([
    "Price opacity: enterprise EO contracts and most insurance/lender integrations are quote-only [S13][S64][S57]. The matrix records 'quote' rather than guessing a number.",
    "Definitional drift: 'agriculture analytics market' means different things across research firms. The forecast uses one anchor series and shows alternative published anchors rather than blending them [S75][S78][S85].",
    "Resolution and revisit are sensor-level facts, not delivered product performance; atmospheric correction, cloud cover and tasking queues can change effective observations [S09][S24].",
    "Case studies are documented outcomes, not controlled trials. Where a source reports a yield or accuracy improvement, the reporting organisation and baseline are named [S73][S55].",
]))
A(Spacer(1, 4 * mm))
A(P("Reading guide: section 2 explains value creation; section 3 describes the sensor and ML stack; section 4 is the feature matrix; section 5 compares go-to-market; section 6 covers five regions; section 7 extracts retention differentiators; section 8 presents three case studies; section 9 forecasts; section 10 risks; section 11 is a consultant playbook; the bibliography closes the report."))
A(PageBreak())
A(H1("2. Where the value proposition actually sits"))
A(H2("2.1 Four value pools"))
A(P("The economics of EO agriculture are best read as four stacked value pools, each with a different buyer and a different proof requirement. <b>Observation supply</b> is the raw revisit and archive business: near-daily optical at field scale [S01][S05], taskable high-resolution optical, X-band SAR [S07][S10], and GNSS reflectometry moisture [S13]. Its proof is availability and latency. <b>Analytics</b> converts radiance into agronomic variables: NDVI and red-edge indices [S24][S03], 15 biophysical parameters including leaf-area index and chlorophyll [S64], soil-moisture regression from SAR [S09], crop typing and yield models [S57][S58]. Its proof is calibration against ground truth."))
A(P("<b>Decision integration</b> puts those variables into a workflow: variable-rate prescriptions [S46], credit scoring [S59], claims validation [S57], or combine speed control [S44]. Its proof is a changed operational decision. <b>Assurance and audit</b> records what was observed and why a recommendation was made - increasingly relevant for sustainability reporting and subsidy compliance [S64][S88]. Its proof is traceability. The strategic mistake is to treat all four as one product: vendors that sell only observation compete on price per square kilometre, while vendors embedded in decisions compete on switching cost."))
A(H2("2.2 The unit-economics ladder"))
ladder = [
    ["Open pixels", "Free + own compute", "Sentinel-2 10 m / 5-day; Landsat archive", "High skill, no licence fee", "[S24][S20]"],
    ["Processed open data", "EUR 300-10,000/yr", "Sentinel/Landsat cubes and statistical APIs", "Lower engineering, shared infrastructure", "[S30][S29]"],
    ["Near-daily optical", "$0.35-1.80/ha/yr + credits", "PlanetScope monitoring; 2-year archive", "Cloud-gap reduction, field-scale timeliness", "[S01][S03]"],
    ["Grower SaaS", "$0-$649+/yr", "Field health imagery, yield analysis, prescriptions", "Zero-integration user experience", "[S38][S45]"],
    ["Area-band subscriptions", "$1,400-$62,500/yr", "EOSDA 1,000-50,000 ha bands", "Agronomic support across many fields", "[S34][S35]"],
    ["Enterprise / API", "Quote only", "Spire, Airbus, SatSure, Agrotools", "Custom SLA, licensing and workflow embedding", "[S13][S64][S57][S67]"],
]
A(tbl(["Rung", "Published price basis", "Representative offer", "Buyer pays for", "Source"], ladder, [80, 92, 150, 145, 51]))
A(Spacer(1, 3 * mm))
A(NOTE("Prices are list or published figures at the source dates; they are not comparable on a common unit without adjusting for area, archive depth, support and licensing. The table is a ladder of commercial forms, not a price ranking."))
A(H2("2.3 What buyers say they are buying"))
A(P("Vendor material consistently frames the purchase as risk reduction rather than imagery: Planet emphasises crop health and input efficiency [S02], Spire emphasises water stress before visible canopy damage [S17], Airbus emphasises prescriptions and compliance [S65], and SatSure emphasises faster credit and claim decisions [S58]. Public programmes are blunter: Digital Earth Africa's consultations found that free open data is 'necessary but not sufficient' for agricultural use, with awareness, resolution and financial sustainability named as constraints [S50]. That gap between data availability and usable decisions is the central commercial opportunity of the 2024-2027 window."))
A(PageBreak())

# --------------------------------------------------------------------------
# 5. Sensor and pipeline primer
# --------------------------------------------------------------------------
A(H1("3. Sensor and analytics primer for non-specialists"))
A(H2("3.1 What each sensor actually contributes"))
A(P("Optical multispectral sensors measure reflected sunlight in bands that vegetation interacts with. Sentinel-2 samples 13 bands, four at 10 m, six at 20 m and three at 60 m, with a five-day equatorial revisit from the two-satellite constellation and 290 km swath; Sentinel-2C launched on 5 September 2024 [S24][S25]. Red-edge bands support chlorophyll-sensitive indices that saturate less quickly than NDVI in dense canopies [S03][S24]. Commercial optical constellations trade spectral breadth for revisit and resolution: PlanetScope monitoring is 3-3.7 m with near-daily capture, while taskable SkySat reaches 0.5 m [S01][S05]. Airbus blends SPOT 6/7, Pleiades, Sentinel-2, Landsat 8 and Vision-1 from 22 m to 50 cm [S65]."))
A(P("Synthetic-aperture radar is an active microwave measurement: it sees through cloud and is sensitive to structure and moisture. Capella's X-band SAR delivers imagery around 0.6 m in spotlight and stripmap modes, with SLC, GEO, GEC, SICD, SIDD and CPHD products; a 6,380-scene, 27 TB open archive is licensed CC BY 4.0 [S07][S10]. NASA's 2024 evaluation found fine spatial resolution useful for soil-moisture regression over agricultural plots and clear backscatter change through growing seasons, while flagging georeferencing and ordering limitations [S09]. Sentinel-1 C-band supplies free radar time series widely used for rice inundation mapping [S70][S73]."))
A(P("GNSS reflectometry (GNSS-R) measures navigation signals bounced off the surface. Spire reports daily global soil moisture at 6 km, 500 m and 100 m tiers, a 40-year reconstructed archive, sub-24-hour latency and forecasts extending six weeks (a 2026 release extends site-specific outlooks to 45 days) [S13][S17]. It is a water-stress and risk input, not a substitute for field imagery. Thermal and meteorological data complete the stack: CHIRPS rainfall is used in yield prediction in Kenya [S51], and growing-degree-day calculations from MODIS and ERA5 are used in Earth Engine [S19]."))
A(H2("3.2 Analytics pipeline, step by step"))
pipeline = [
    ["1. Acquisition", "Tasked or monitoring imagery; archive selection", "Latency, cloud cover, licensing region", "[S01][S10]"],
    ["2. Harmonisation", "Radiometric/atmospheric correction, cross-sensor normalisation", "Comparability across seasons and sensors", "[S05][S65]"],
    ["3. Index generation", "NDVI, NDRE, NDWI, LAI, chlorophyll, fCover", "Agronomic meaning; saturation behaviour", "[S24][S64]"],
    ["4. Time-series modelling", "Phenology, anomaly, crop type, yield regression/ensemble", "Ground-truth calibration and regional transfer", "[S57][S73]"],
    ["5. Decision layer", "Prescription maps, scouting lists, credit or claim scores", "Changing an operational decision", "[S46][S59][S41]"],
    ["6. Monitoring", "Drift checks, ground-truth refresh, version control", "Sustained accuracy after year one", "[S92][S96]"],
]
A(tbl(["Stage", "Typical operation", "Failure mode to check", "Illustrative source"], pipeline, [95, 190, 165, 68]))
A(Spacer(1, 3 * mm))
A(P("A practical implication for a remote consultant: ask for the stage-3 definition and the stage-4 validation separately. A vendor can truthfully say 'NDVI available' while having no locally validated yield model, and can truthfully say 'AI yield forecast' while relying on a model calibrated in a different agroecology [S09][S50][S57]."))
A(PageBreak())

# --------------------------------------------------------------------------
# 6. Feature matrix (four pages: two sensor/commercial, two capability/GTM)
# --------------------------------------------------------------------------
A(H1("4. Comparative feature matrix"))
A(P("Twenty-three active platforms and programmes are profiled on a common template. 'Yes' means the capability is documented in the cited source; 'No' means the source describes a different primary capability; 'via partner' means the capability is delivered by an integration rather than natively. Absence of a public price is recorded as 'quote', never estimated.", "note"))

def matrix_chunk(rows, start, end):
    out = []
    data = []
    for r in rows[start:end]:
        data.append([
            r["platform"], r["region"], r["sensor_summary"],
            r["spatial_resolution"] + "; " + r["revisit"],
            r["pricing_tier"] + ": " + r["price_detail"],
            r["target_segment"], r["source_ids"],
        ])
    out.append(tbl(["Platform", "Region", "Sensor / constellation", "Resolution / revisit", "Pricing tier and published detail", "Target customer", "Refs"],
                   data, [72, 52, 100, 69, 143, 61, 31]))
    return out

for chunk in matrix_chunk(PLATFORMS, 0, 11):
    A(chunk)
A(Spacer(1, 3 * mm))
A(P("Read-across: only four of the first eleven entries sell primarily to a cloud/developer buyer; the remainder sell an agronomic or risk decision. That distribution is itself evidence against a single-provider view of the market.", "note"))
A(PageBreak())
for chunk in matrix_chunk(PLATFORMS, 11, len(PLATFORMS)):
    A(chunk)
A(Spacer(1, 3 * mm))
A(P("Public programmes (Digital Earth Africa, FAO-EOSTAT, CRISP) are not commercial competitors in the narrow sense; they are included because they set the free-data baseline that commercial vendors must price against [S49][S73][S71]."))
A(PageBreak())

def capability_chunk(rows, start, end):
    data = []
    for r in rows[start:end]:
        data.append([
            r["platform"], r["ndvi"], r["chlorophyll"], r["water_stress"],
            r["yield_model"], r["gtm"], r["source_ids"],
        ])
    return tbl(["Platform", "NDVI / vegetation", "Chlorophyll / red-edge", "Water stress", "Yield modelling", "Go-to-market", "Refs"],
               data, [72, 76, 70, 76, 88, 116, 30])

A(H2("4.1 Capability and route-to-market view"))
A(capability_chunk(PLATFORMS, 0, 11))
A(PageBreak())
A(capability_chunk(PLATFORMS, 11, len(PLATFORMS)))
A(PageBreak())

# --------------------------------------------------------------------------
# 7. Go-to-market comparison
# --------------------------------------------------------------------------
A(H1("5. Go-to-market strategies compared"))
gtm = [
    ["Direct SaaS", "Grower / advisor self-serve; annual per-ha or per-seat", "EOSDA, OneSoil, FieldView, SatAgro", "Fast trial, transparent price", "Support burden across languages and crops [S34][S45][S38]"],
    ["API / developer licensing", "Processing units, EECUs or custom contracts", "Sentinel Hub, Earth Engine, Spire, Planet", "Embeds in customer product; high switching cost once integrated", "Usage volatility; developer skill required [S29][S19][S14]"],
    ["OEM / equipment embedded", "Bundled with machinery connectivity and dealer service", "John Deere Operations Center", "Distribution at scale; 250+ partner apps", "Vendor lock-in and data-portability scrutiny [S41][S43][S88]"],
    ["In-country partnership", "Local agribusiness, lender or government as channel", "agriBORA/AgriKOPA, SatSure, FAO-EOSTAT, CropIn", "Ground truth, local language, trust", "Long sales cycles; donor dependency [S51][S59][S73][S55]"],
    ["Open data + capacity building", "Free data, sandbox, training, policy uptake", "Digital Earth Africa, Copernicus Browser, CRISP", "Market-making; no licence fee", "Financial sustainability; low awareness [S50][S32][S71]"],
    ["Marketplace listing", "Cloud marketplace procurement", "EOSDA on AWS; Capella open data on AWS", "Fits existing enterprise procurement", "Egress and compute costs remain separate [S34][S26]"],
]
A(tbl(["Model", "Mechanism", "Examples", "Strength", "Weakness / evidence"], gtm, [85, 112, 118, 110, 93]))
A(H2("5.1 Channel implications"))
A(P("The most durable pattern in the sources is hybridisation. Planet sells direct agriculture subscriptions and also supplies imagery inside SatAgro and Solinftec [S01][S06][S68]; Spire sells API data to LatConnect60 rather than only to end growers [S16]; Digital Earth Africa provides data and sandbox capacity that agriBORA commercialises through local merchants and lenders [S51]. A new entrant should therefore treat 'channel' as a design choice at the data layer, not a late-stage sales decision."))
A(P("Procurement path matters as much as price. A cloud marketplace listing can shorten enterprise purchasing [S34], while an OEM bundle can reach hundreds of thousands of machines without a separate field sales force [S41]. Conversely, public-sector programmes reach smallholders through ministries and intermediaries because farmers rarely buy satellite analytics directly [S50][S73]."))
A(PageBreak())

# --------------------------------------------------------------------------
# 8. Regional dynamics (five pages)
# --------------------------------------------------------------------------
A(H1("6. Regional dynamics"))
A(H2("6.1 North America - mature, platform-led, pricing visible"))
A(P("North America combines the deepest published price transparency and the strongest platform bundling. Planet publishes area-band prices from $1.80 down to $0.35 per hectare per year plus monitoring credits [S01]; Earth Engine publishes $500 and $2,000 monthly commercial tiers plus compute and storage rates [S19]; FieldView publishes a free Basic tier and Plus from $649 per year [S38]. Deere's FY2024 report describes a 17% year-on-year rise in engaged acres and an Operations Center with 250+ partner applications [S41][S43]. Spire and Capella add risk and radar data through API and open-data channels [S13][S08]. The competitive question is not imagery supply but who owns the workflow: machinery platforms, input brands and independent SaaS fight for the same agronomic decision."))
A(P("Implication: entry is expensive unless the product is embedded. A remote consultant should test for API access, data-export rights and partner-app economics before recommending a US-focused investment [S41][S88]."))
A(PageBreak())
A(H2("6.2 Europe - open-data baseline and compliance pull"))
A(P("Europe's Copernicus Sentinel missions set a free, high-quality baseline: 10 m optical, 13 bands and five-day revisit [S24][S25]. Sentinel Hub, a Slovenian-origin platform now within Planet, monetises processing through subscriptions from roughly EUR 300 to EUR 10,000 per year and processing units [S29][S30][S33]. Airbus sells higher-resolution and biophysical analytics into institutions and advisory services, with 15 crop parameters including chlorophyll and LAI [S64][S65]. Copernicus Browser replaced EO Browser for free visualisation after February 2025 [S32]. Demand is supported by policy: the EU Data Act applies from September 2025 and the Common European Agricultural Data Space is intended to improve trustworthy sharing [S86][S88]."))
A(P("Implication: European buyers will ask about compliance, provenance and portability earlier than yield uplift alone. Free data puts a ceiling on undifferentiated index products [S50][S89]."))
A(PageBreak())
A(H2("6.3 South America - scale, commodity risk and local analytics"))
A(P("Brazil is the region's clearest testbed. Ken Research sizes the country's agritech platforms and smart-farming market at $594m in 2025 and $763m in 2027, with 2024 growth of 15.3% (analyst report, published Aug 2026) [S67]. Solinftec reports more than nine million hectares under its platform and uses Planet imagery alongside machine and IoT data [S68]. Agrotools reports monitoring over 200 million hectares for geospatial compliance, credit and supply-chain use [S67]. A 2024 sector brief notes rural internet connectivity rising from 22% in 2015 to 74% in 2024 and a Brazilian Space Agency push on agricultural satellite applications [S69]. Embrapa and Cyan Analytics appear as research and specialist analytics actors [S99]."))
A(P("Implication: the buyer is often a large commodity operation or lender, not a smallholder. Value concentrates in traceability, input efficiency and ESG evidence [S67][S99]."))
A(PageBreak())
A(H2("6.4 South-East Asia - rice systems and public statistics"))
A(P("South-East Asian demand is dominated by rice, monsoon cloud and small plots. ESA/World Bank work used Sentinel-1 and PALSAR-2 radar to classify paddy inundation and estimate methane emissions in Indonesia and Vietnam [S70]. The CRISP consortium processes multi-temporal Sentinel-1 and Sentinel-2 to generate seasonal rice maps for governments and private users [S71]. An ADB-backed 2024 pilot in An Giang province, Vietnam combined JAXA INAHOR, Sentinel data and field surveys [S72]. In Indonesia, FAO and BPS improved rice-mapping accuracy from 67% to 95% in test areas using regularised Sentinel cubes and machine-learning survey quality control, scaling from one province to ten during 2024 [S73]. A 2024 ESSD preprint (withdrawn by its authors) mapped rice cropping intensity across Southeast Asia at 10 m for 2020-21 [S74]."))
A(P("Implication: radar and public-sector procurement matter more than consumer SaaS. Cloud-penetrating observations are a functional requirement, not a nice-to-have [S70][S73]."))
A(PageBreak())
A(H2("6.5 Sub-Saharan Africa - open infrastructure, intermediary-led distribution"))
A(P("Africa illustrates the difference between data supply and service delivery. Digital Earth Africa describes itself as the only EO platform offering free, open data and products for the whole continent and the world's largest Open Data Cube implementation, with ten continental services including cropland extent, NDVI climatologies and water observations [S52]. An ACIAR-funded consultation across six countries engaged about 200 people from roughly 145 organisations and concluded that open EO data is necessary but insufficient; awareness, perceived resolution and financial sustainability were recurring constraints [S50]. agriBORA moved off its own data cube onto Digital Earth Africa in 2022, combining Sentinel imagery with CHIRPS rainfall for yield prediction, crop monitoring and farmer credit scores [S51]. ESA InCubed co-funded the AgriKOPA extension of that model in 2024 [S54]. SatAgro lists eleven African markets and an $8/ha/year premium tier including 3 m imagery [S45]. SWaDE and EOSDA both report smallholder-directed services [S97][S37]."))
A(P("Implication: the winning route is through aggregators - merchants, lenders, cooperatives and ministries - with local calibration. Direct farmer subscription is the exception [S50][S51][S97]."))
A(PageBreak())

# --------------------------------------------------------------------------
# 9. Retention differentiators
# --------------------------------------------------------------------------
A(H1("7. Three differentiators correlated with retention beyond year one"))
A(P("Retention evidence in the public domain is uneven: firms rarely publish churn. The following three differentiators are therefore inferred from documented renewal-relevant behaviours - repeat use, embedded workflow, and published customer dependency - rather than from disclosed retention curves. They are labelled as analyst interpretation where appropriate."))
A(H2("7.1 Local ground truth and in-country calibration"))
A(P("Agronomic models degrade when transferred between agroecologies. NASA's Capella evaluation found that fine-resolution SAR supported soil-moisture regression at agricultural-plot scale but that georeferencing and ordering friction limited operational use [S09]. FAO's Indonesia programme improved mapping accuracy from 67% to 95% only after combining Sentinel cubes, ground-survey quality control and local training [S73]. AgriBORA's value came from blending Sentinel and CHIRPS with merchant relationships and county-level partnerships [S51][S54]. CropIn's reported farmer benefit in Andhra Pradesh came through sowing and irrigation advice delivered via Syngenta, not from imagery alone [S55]. <b>Analyst interpretation:</b> a locally calibrated model plus a partner who can collect ground truth is the strongest year-two retention signal."))
A(H2("7.2 Embedding in a decision system of record"))
A(P("John Deere's Operations Center is the clearest embedded case: a cloud farm-management system with 250+ partner applications and a FY2024 reported 17% increase in engaged acres [S41][S43]. SatSure's SatSource reports 630,000+ farm plots across 230+ districts integrated by banks into credit workflows via API [S59]. FieldView stores machine and field data and adds imagery, prescriptions and reports in one subscription [S38][S39]. Once a dataset, a seasonal history or a credit score lives inside such a system, switching requires recreating years of records [S40]. <b>Analyst interpretation:</b> integration depth predicts renewal better than index count."))
A(H2("7.3 Predictable unit economics at the buyer's scale"))
A(P("Planet's tiered per-hectare pricing and explicit monitoring-credit disclosure let a buyer model cost before contracting [S01][S04]. SatAgro publishes a free 60 ha tier and an $8/ha/year premium tier [S45]. EOSDA publishes seven annual area bands from $1,400 to $62,500 [S34]. By contrast, Spire, Airbus and SatSure publish no tariff [S18][S64][S57], which raises evaluation friction even when the technical fit is good. <b>Analyst interpretation:</b> price clarity correlates with pilot-to-paid conversion; in enterprise segments, clarity means a transparent formula even if the final number is quoted."))
evidence = [
    ["Differentiator", "Observable evidence", "What a consultant should ask for", "Sources"],
    ["Local calibration", "67% to 95% accuracy in Indonesian test areas; 200-person, 145- organisation consultation", "Validation by agroecology and season; ground-truth ownership", "[S73][S50]"],
    ["Workflow embedding", "250+ partner apps; 630,000+ plots in lending APIs; 17% engaged-acre growth", "Export format, API rights, historical record portability", "[S43][S59][S41]"],
    ["Unit-economics clarity", "Published $/ha bands and free tiers versus quote-only enterprise", "Full cost model including credits, egress and support", "[S01][S45][S34][S18]"],
]
A(Spacer(1, 3 * mm))
A(tbl(evidence[0], evidence[1:], [95, 175, 160, 88]))
A(PageBreak())

# --------------------------------------------------------------------------
# 10. Three case studies
# --------------------------------------------------------------------------
A(H1("8. Three detailed case studies"))
A(P("Cases were selected for geographic and commercial variety: an African smallholder finance intermediary, an Indian agribusiness-to-farmer channel, and a public statistics programme in South-East Asia. Each follows the same structure so a consultant can compare them without fieldwork.", "note"))

A(H2("Case A - agriBORA / AgriKOPA, Kenya: EO as credit infrastructure for smallholders"))
A(H3("Context and buyer"))
A(P("agriBORA is a Kenyan-German agri-fintech working with small farming businesses. Its platform digitises transactions between smallholders and agri-merchants and provides crop life-cycle monitoring, yield estimation, sales intelligence and automated extension services [S51]. The buyer is not the farmer: it is the financial-service provider and the agri-merchant who need confidence in a farmer's likely performance [S54]."))
A(H3("Data and pipeline"))
A(P("The company initially built a small in-house data cube, then moved entirely to Digital Earth Africa data in 2022 because maintaining its own cube was expensive and time-consuming [S51]. The stack combines Sentinel optical imagery at roughly ten-day revisit with CHIRPS rainfall in yield-prediction models, plus a sandbox compute environment and training from Digital Earth Africa [S51][S50]. In 2024 ESA Phi-lab's InCubed programme co-funded AgriKOPA, which adds a per-farmer score used by financial-service providers to lend with more confidence [S54]."))
A(H3("Value and evidence"))
A(P("The published outcome is a change in financial decision-making: EO-derived scores let lenders assess smallholders without physical inspection, and merchants gain crop-life-cycle visibility [S54]. The case does not publish a yield uplift or a default-rate change; those numbers should not be assumed. Its credible evidence is the documented migration away from self-managed infrastructure and the partner network - ESA, the Kenya National Federation of Farmers and county governments [S51]."))
A(H3("Retention signal and transferability"))
A(P("The durable asset is the score plus the intermediary relationships, not the imagery. Africa's broader consultation evidence says smallholders are best reached through governments, NGOs and intermediaries [S50]. Transfer requires local crop calendars, merchant participation and a lender willing to act on the score [S97][S37]."))
A(H3("Caveats"))
A(P("Donor co-funding lowers early cost but creates a sustainability question explicitly named in the ACIAR review [S50]. Ten-day Sentinel revisit can miss short stress events; higher-revisit commercial data would change the cost base [S24][S01]."))
A(PageBreak())
A(H2("Case B - CropIn with Syngenta, India: satellite advice delivered through an input channel"))
A(H3("Context and buyer"))
A(P("Reuters reported in May 2024 on Lokeswara Reddy, a farmer in Andhra Pradesh using satellite information processed by CropIn and supplied through Syngenta. The reported result was improved sowing recommendations, weather alerts, and irrigation and pesticide strategies, with net profit per acre rising from roughly INR 5,000-10,000 to about INR 20,000 [S55]. The buyer is an agribusiness or input brand that distributes advisory services to farmers; CropIn is the enterprise software layer."))
A(H3("Data and pipeline"))
A(P("CropIn, founded in 2010, combines satellite imagery, market intelligence and AI-driven crop analytics in its SmartFarm platform [S55][S56]. It signed an AWS agreement to process satellite data for food-security use [S55]. NITI Aayog describes modular, pay-as-you-go digital solutions and satellite-based advisories for Punjab wheat and maize farmers [S56]. The platform's documented work with the World Bank and government digitised over 30,000 plots across 244 villages and 77 crop varieties in a 2019 company analysis [S55]."))
A(H3("Value and evidence"))
A(P("The channel effect is central: the farmer receives advice through Syngenta rather than purchasing an EO product. That matches the NITI Aayog observation that low-cost sensors, mobile delivery and vernacular advisories drive measurable returns [S56]. Private-markets commentary on Indian agriculture SaaS frames the real commercial question as pilot-to-paid conversion, deployment cost and renewal of enterprise acreage rather than area under observation; that framing is consistent with the enterprise-contract model described in the Reuters and NITI Aayog sources [S55][S56]."))
A(H3("Retention signal and transferability"))
A(P("Embedded distribution and multi-season plot history create switching cost [S55][S56]. Transferability is strongest where an input brand or cooperative already has a trusted last-mile relationship; weaker where the platform must build that relationship itself [S50]."))
A(H3("Caveats"))
A(P("The profit figure is a single farmer reported by a news outlet, not a controlled sample [S55]. Vendor-scale claims in secondary sources vary; this report does not adopt them as market-size facts."))
A(PageBreak())
A(H2("Case C - FAO-EOSTAT and BPS, Indonesia: EO enters official rice statistics"))
A(H3("Context and buyer"))
A(P("Indonesia's 'One Rice Data Initiative' brought FAO, Statistics Indonesia (BPS) and ESCAP together in a December 2024 workshop in Jakarta. The buyer is government: a statistics office needing timely rice area and production estimates at lower field-survey cost [S73]."))
A(H3("Data and pipeline"))
A(P("The technical cooperation created regularised Sentinel-1 and Sentinel-2 data cubes on Microsoft Planetary Computer, applied machine learning to quality-control field surveys, and integrated three analytical modules into BPS's operational workflow [S73]. Capacity building let BPS implement EO methods itself; mapping accuracy in test areas rose from 67% to 95%. BPS scaled from one province in July 2024 to ten by December 2024 [S73]. FAO also secured one-year access to COSMO-SkyMed high-resolution X-band radar data in September 2024, and new methods included yield modelling and cost-benefit analysis [S73]."))
A(H3("Value and evidence"))
A(P("This is the clearest published example of measurable operational change: an accuracy figure, a named methodology and a documented scale-up within a single year [S73]. Adjacent evidence supports the approach: a 2024 ADB pilot in An Giang, Vietnam validated satellite rice-area maps against official statistics [S72], and a 2024 ESSD preprint (subsequently withdrawn by its authors) mapped rice cropping intensity across Southeast Asia at 10 m from Sentinel-1 and Sentinel-2 for 2020-21 [S74]."))
A(H3("Retention signal and transferability"))
A(P("Retention is institutional: once modules sit in the official workflow and staff are trained, the method persists [S73]. The Digital Earth Africa experience warns that free data alone does not create capability; training and co-design are required [S50]."))
A(H3("Caveats"))
A(P("Accuracy was reported in test areas, not nationally [S73]. High-resolution radar access was time-limited [S73]. Cost-benefit results were introduced as a methodology, not published as a verified saving in the source consulted."))
A(PageBreak())

# --------------------------------------------------------------------------
# 11. Market forecast
# --------------------------------------------------------------------------
A(H1("9. 2025-2027 market-size forecast by segment"))
A(H2("9.1 Anchor and arithmetic"))
A(P("This report uses the satellite-data-service-for-agriculture series published by The Business Research Company as its anchor: $5.95bn in 2025, $6.79bn in 2026, and a 14.2% CAGR to $11.53bn in 2030 [S75]. The 2025 and 2026 values are published figures. The 2027 figure below is an <b>analyst estimate</b> calculated as 6.79 x 1.142 = 7.756, rounded to $7.76bn. This is a straight-line CAGR application, not a published 2027 observation."))
A(H2("9.2 Segment split (analyst estimate)"))
A(P("The anchor series does not publish the four segments used here. The split is therefore an analyst estimate with fixed shares held constant across the three years: data and API licensing 32%, grower SaaS 28%, enterprise risk/trade/insurance 25%, public and donor-funded services 15%. The shares are chosen to be consistent with published structural indicators: satellite imagery is 31.2% of the imagery-analytics type mix [S78], software/cloud platforms are 32.4% of the wider precision-agriculture market [S79], and a separate source puts software at 20% and services at 14% [S81]. These indicators are not interchangeable; they are triangulation points, not inputs to a regression."))
fc_rows = []
segments = [
    ("Data and API licensing", 0.32, "1.90", "2.17", "2.48"),
    ("Grower SaaS subscriptions", 0.28, "1.67", "1.90", "2.17"),
    ("Enterprise risk / trade / insurance", 0.25, "1.49", "1.70", "1.94"),
    ("Public and donor-funded services", 0.15, "0.89", "1.02", "1.16"),
]
for name, share, a, b, c in segments:
    fc_rows.append([name, "%.0f%%" % (share * 100), a, b, c, "analyst estimate; share x anchor total"])
fc_rows.append(["TOTAL", "100%", "5.95", "6.79", "7.76", "2025/26 published [S75]; 2027E derived"])
A(tbl(["Segment", "Share", "2025 $bn", "2026 $bn", "2027E $bn", "Status"], fc_rows, [145, 44, 57, 57, 62, 153]))
A(Spacer(1, 3 * mm))
A(NOTE("Column totals may differ by $0.01bn because of rounding. '2027E' is an analyst estimate. Public and donor-funded activity is included as economic activity, not as vendor revenue."))
A(H2("9.3 Cross-check against alternative published anchors"))
cross = [
    ["Geospatial imagery analytics (all sectors)", "$12.12bn 2025; $18.55bn 2030; 8.9% CAGR", "[S76]"],
    ["Agriculture analytics", "$2.076bn 2025; $4.203bn 2030; 15.15% CAGR", "[S85]"],
    ["Agriculture analytics (different scope)", "$1.65bn growth 2025-2030; 13.6% CAGR", "[S77]"],
    ["Imagery analytics in agriculture", "$1.91bn 2025; $2.2bn 2026F; 14.2% CAGR", "[S78]"],
    ["Precision agriculture software", "$4.2bn 2025; $4.7bn 2026F; 12.1% CAGR", "[S80]"],
    ["Precision agriculture (all offerings)", "$12.67bn / $12.86bn / $13.33bn 2025 estimates", "[S79][S82][S81]"],
    ["Brazil agritech platforms (country)", "$594m 2025; $674m 2026; $763m 2027", "[S67]"],
]
A(tbl(["Published series", "Reported size / growth", "Source"], cross, [180, 235, 103]))
A(P("The dispersion is a finding, not a data-error to be averaged away. A $1.91bn imagery-analytics series [S78] and a $5.95bn satellite-data-service series [S75] differ because they count different deliverables. A consultant should state which definition a client's budget sits in before quoting any growth rate."))
A(PageBreak())
A(H2("9.4 Scenario sensitivity (analyst estimate)"))
A(P("The $7.76bn 2027 base case assumes the published 14.2% CAGR persists for one additional year. Two transparent sensitivity cases bound the estimate. <b>Low case:</b> growth slows to 8.9%, the rate published for the broader geospatial imagery analytics market [S76]; 6.79 x 1.089 = $7.39bn. <b>High case:</b> growth holds at 15.4%, the rate published for precision agriculture 2024-2029 [S84]; 6.79 x 1.154 = $7.84bn. The resulting 2027 range is $7.39-$7.84bn. All three figures are analyst estimates derived from published rates; none is a published 2027 observation."))
sens = [
    ["Low", "8.9% [S76]", "6.79 x 1.089 = 7.39", "Slower enterprise budget growth; open-data substitution"],
    ["Base", "14.2% [S75]", "6.79 x 1.142 = 7.76", "Anchor series CAGR persists"],
    ["High", "15.4% [S84]", "6.79 x 1.154 = 7.84", "Precision-ag software and services pull-through"],
]
A(tbl(["Case", "Applied rate", "Arithmetic ($bn)", "Assumption"], sens, [60, 90, 145, 223]))
A(H2("9.5 What the forecast does not say"))
story.extend(B([
    "It does not assume a single provider captures the growth. The anchor report itself lists more than twenty named companies across constellations, analytics and software [S75], and this report profiles 23 platforms plus programmes.",
    "It does not treat smallholder adoption as a direct revenue engine. African and Indian evidence points to intermediary-funded models [S50][S55][S97].",
    "It does not convert published accuracy gains into market share. Accuracy is a product-quality signal, not a revenue series [S73].",
]))
A(H2("9.6 Geographic emphasis"))
A(P("The anchor report names North America as the largest 2025 region and Asia-Pacific as the fastest-growing [S75]. Independent country evidence is consistent with the direction: Brazil's platform market is forecast to reach $763m by 2027 [S67], while Indonesia's public rice programme scaled from one to ten provinces in 2024 [S73]. The remaining regions are better understood as different purchasing models than as different technology stacks."))
A(PageBreak())

# --------------------------------------------------------------------------
# 12. Risks
# --------------------------------------------------------------------------
A(H1("10. Risk assessment"))
A(H2("10.1 Data ownership and regulation"))
A(P("The EU Data Act entered into force on 11 January 2024 and has applied since 12 September 2025 [S86][S87]. It gives users of connected products - including agricultural machinery - rights to access data they co-generate, and introduces cloud-switching rules [S91]. Critically for EO analytics, the rights attach to a product a user owns, rents or leases. Wageningen research notes that satellite imagery is treated as complementary rather than 'farm data' in the Commission's classification and that a farmer cannot invoke the data-access right over an image of their field because they do not own the satellite [S89]. A systematic review adds that no legal framework explicitly grants ownership of non-personal agricultural data; the Data Act supplies access and portability rights, not ownership [S90]."))
A(P("Practical consequence: a platform's contractual licence to derived indices, ground-truth labels and historical field records matters more than the abstract question of 'who owns the image'. GDPR still governs personal data linkable to an identifiable farmer [S91], and the EU agricultural data code and Common European Agricultural Data Space shape voluntary sharing [S88]. Mitigation for a consultant: require export of raw observations, derived indices, model versions and training labels; check territorial licence restrictions; and confirm whether region-specific Planet data clauses apply [S29][S89]."))
A(PageBreak())
A(H2("10.2 Cloud-cost volatility"))
A(P("EO analytics is storage- and egress-intensive. AWS S3 Standard is published at $0.023 per GB-month for the first 50 TB in US East, with internet data transfer out at $0.09 per GB after an aggregated 100 GB free allowance; regional rates differ [S26][S28]. Cloudflare's explainer records the same $0.09/GB tier and notes that NASA's Earth Science Data and Information System expected to hold 247 PB by 2025 and obtained special egress pricing [S27]. Earth Engine adds $0.40 per EECU-hour for compute and $0.026 per GB-month for storage on top of $500 or $2,000 monthly platform plans [S19]. Sentinel Hub meters processing units and charges separately for commercial data [S29][S31]."))
A(P("The risk is not the unit price; it is the mismatch between a fixed per-hectare SaaS price and variable compute/egress consumption [S01][S26]. A 50,000-hectare monitoring contract priced as a flat annual band can become unprofitable if customers stream full-resolution archives rather than summary indices [S34][S31]. Mitigation: budget at the 90th percentile of processing units, cache derived products regionally, prefer in-cloud computation, and write egress assumptions into the contract [S27][S19]."))
A(PageBreak())
A(H2("10.3 Model drift and data cascades"))
A(P("Agronomic models face a moving target: new cultivars, changed planting dates, extreme weather, sensor replacement and changed management practice. NIST's AI RMF requires monitoring, testing and recalibration in operation and notes that datasets can become stale or detached from their deployment context [S92]. The NIST playbook asks explicitly how much distributional or model drift is acceptable and recommends comparing production metrics with pre-deployment baselines, using hypothesis tests or domain expertise and alerting on anomalies [S93][S94]. NIST's monitoring workshop paper identifies detection of data-only distributional change as an initial challenge [S95]. Agricultural commentary adds that a changed input distribution may reflect a legitimate new season or sensor fault rather than model degradation, and warns against compressing all change into one drift score [S96]."))
A(P("Evidence from the cases reinforces the point: Indonesia's accuracy gain came with survey quality control and training [S73], and NASA's SAR evaluation found good backscatter behaviour but georeferencing and tasking frictions [S09]. Mitigation: version every model, sensor configuration and threshold; keep a per-agroecology validation set; schedule pre-season recalibration; and require a human agronomist review when predictions cross a defined confidence boundary [S92][S96]."))
A(H2("10.4 Cross-cutting risk register"))
risks = [
    ["Risk", "Trigger to monitor", "Likely impact", "Mitigation / source"],
    ["Licence territoriality", "Region-restricted Planet data clauses", "Product cannot be resold in target market", "Audit licence per country [S29]"],
    ["Lock-in", "Historical records held inside OEM platform", "High switching cost for grower", "Export contract [S41][S88]"],
    ["Cloud bill shock", "PU/EECU/egress consumption above plan", "Margin erosion on flat SaaS price", "Usage caps and caching [S19][S26]"],
    ["Silent accuracy loss", "New cultivar or sensor version", "Wrong scouting or credit decision", "Seasonal validation [S92][S96]"],
    ["Donor dependency", "Programme funding ends", "Service continuity fails", "Local revenue model [S50]"],
]
A(tbl(["Risk", "Trigger to monitor", "Likely impact", "Mitigation / source"], risks, [88, 133, 145, 152]))
A(PageBreak())

# --------------------------------------------------------------------------
# 13. Consultant playbook
# --------------------------------------------------------------------------
A(H1("11. Remote consultant playbook"))
A(H2("11.1 Eight questions to ask any vendor"))
questions = [
    "Which sensor and which processing level produce this field value, and what is the effective observation frequency after cloud masking? [S24][S09]",
    "Which agroecologies and seasons were used to validate the yield or stress model, and what was the held-out error? [S73][S92]",
    "Can I export raw indices, derived products, model version and training labels in a documented format? [S89][S90]",
    "What is the all-in annual cost at my area, including credits, processing units, storage and egress? [S01][S19][S26]",
    "Which territories are licensed for resale, and do they differ by sensor or archive? [S29]",
    "Who owns the customer relationship in an in-country partnership, and what happens at contract end? [S51][S55]",
    "What is the fallback when the recommended action conflicts with a local agronomist's observation? [S96]",
    "What evidence exists of year-two renewal, and is it disclosed or inferred? [S41][S59]",
]
story.extend(B(questions))
A(H2("11.2 A four-week remote assessment plan"))
plan = [
    ["Week 1", "Define buyer, decision and unit of value", "One-page buyer map; target decision; cost ceiling", "Public price cards [S01][S34][S38]"],
    ["Week 2", "Shortlist by sensor fit and territory", "Six-platform shortlist across at least three providers", "Sensor docs [S24][S07][S13]"],
    ["Week 3", "Run a desk validation", "Compare index definitions, validation regions, API and export terms", "Agency reports [S09][S50][S73]"],
    ["Week 4", "Model cost and risk", "All-in cost sheet; drift and portability register; go/no-go", "Cloud rates [S19][S26][S29]"],
]
A(tbl(["Phase", "Activity", "Deliverable", "Evidence base"], plan, [58, 160, 165, 135]))
A(H2("11.3 Decision rules"))
story.extend(B([
    "If cloud cover is the binding constraint, shortlist radar or GNSS-R sources before adding optical revisit [S70][S13][S09].",
    "If the buyer is a lender or insurer, prioritise model validation, audit trail and API embedding over consumer UX [S57][S59].",
    "If the buyer is a smallholder cooperative, prioritise intermediary channels and local calibration over per-hectare price [S50][S51].",
    "If the product is a flat-fee SaaS, model compute and egress at high percentiles before committing [S26][S19].",
]))
A(H2("11.4 What would change this report"))
A(P("Three developments would materially alter the conclusions: a published, audited 2027 market observation replacing the derived estimate; a regulatory ruling that extends connected-product data rights to imagery-derived field records; or a step-change in published commercial revisit pricing that erodes the open-data advantage. None is assumed here."))
A(PageBreak())

# --------------------------------------------------------------------------
# 14. Bibliography
# --------------------------------------------------------------------------
A(H1("12. Bibliography"))
A(P("%d public sources. Dates are publication dates where shown; otherwise the access date is stated. Sources cited as independent reviews are labelled by title. No private or paywalled material was used." % len(SOURCES), "note"))
items = []
for sid in sorted(SOURCES, key=lambda x: int(x[1:])):
    items.append(Paragraph("[%s] %s" % (sid, SOURCES[sid]), S["bib"]))
for i in range(0, len(items), 14):
    for it in items[i:i + 14]:
        A(it)
    if i + 14 < len(items):
        A(PageBreak())

doc.build(story)
print("Wrote", PDF_PATH)
