#!/usr/bin/python3
"""Generate the cited Bountix short-term rental research report PDF."""
import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether, NextPageTemplate,
                                PageBreak, CondPageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2orogt01l9kc2pi7wl1gw7.pdf"
from extras import EXTRA, TIMELINE
CITE_KEYS = [
 ["barcelona_cities", "paris_spatial"],
 ["bei2023", "sardo", "france_reg", "ishf"],
 ["ishf", "amsterdam_thesis", "airbnb_amsterdam"],
 ["berlin_bse", "berlin_ifss", "berlin_court"],
 ["lisbon_antipode", "lisbon_case", "portugal_ishf"],
 ["london_clf", "london_councils", "eu_ia"],
 ["nyc_ose", "nyc_fy25"],
 ["la_attorney", "la_hd", "la_planning"],
 ["toronto_update", "toronto_fees", "toronto_2025"],
 ["vancouver_rr", "vancouver_ph", "bc_act"],
 ["mexico_garrigues", "mexico_iba"],
 ["saopaulo"],
 ["buenosaires_reg", "buenosaires_law", "buenosaires_uab"],
 ["bogota_idt", "bogota_news", "muro"],
 ["dubai_det"],
 ["israel_law"],
 ["capetown_bylaw", "capetown_faq", "capetown_groundup"],
 ["kenya_psra", "nairobi_mca", "nairobi_knight"],
 ["nsw_faq", "sydney_sub", "brisbane_bench"],
 ["auckland_rates", "qldc_infometrics", "brisbane_bench"],
]

def fix_extra(txt, i):
    return re.sub(r"\s*((?:\[\d+\])|(?:<<\w+>>))+$", lambda m: c(*CITE_KEYS[i]), txt)

FONT = 11.2
LEAD = 22.4

# ---------------------------------------------------------------- sources
# key: (full citation, URL). Numbering is derived from this order.
SOURCES = [
 ("barcelona_cities", "Gyódi, K. et al. (2025). 'Barcelona as a case study for the effectiveness of short-term rental market regulations.' Cities, 162, 105915.", "https://researchportal.ulisboa.pt/en/publications/barcelona-as-a-case-study-for-the-effectiveness-of-short-term-ren/"),
 ("bei2023", "Bei, G. & Celata, F. (2023). 'Challenges and effects of short-term rentals regulation: A counterfactual assessment of European cities.' Annals of Tourism Research, 103605.", "https://www.sciencedirect.com/science/article/pii/S0160738323000786"),
 ("sardo", "Sardo, A. (2025). 'Contract, property, and the market: regulating short-term rentals in comparative perspective.' European Review of Contract Law, 21(3).", "https://researchonline.lse.ac.uk/id/eprint/130151/1/ERCL-21-3-10.1515_ercl-2025-2009.pdf"),
 ("ishf", "O-HB, ISHF contributors (2025). Short-Term Rentals: Measuring Impact and Shaping Policies. International Social Housing Festival report.", "https://www.ohb.cat/wp-content/uploads/2025/10/ISHF-2025-Report-1.pdf"),
 ("paris_spatial", "Authors of 'The spatial effect of short-term rental regulations: The comparison between Barcelona and Paris.' Cities (2025).", "https://www.sciencedirect.com/science/article/pii/S0264275124008175"),
 ("france_reg", "Dejean, S., Robertson, C. & Suire, R. (2025). 'Licence to chill? How enforcement of mandatory registration shapes short-term rental markets in France.' Regional Studies, 59(1).", "https://hal.science/hal-05222973/document"),
 ("toronto_update", "City of Toronto (2024). Short-Term Rental By-law Implementation Update. Planning and Housing Committee.", "https://www.toronto.ca/legdocs/mmis/2024/ph/bgrd/backgroundfile-244524.pdf"),
 ("toronto_fees", "City of Toronto. Short-Term Rental Operators/Hosts: registration and fine schedule.", "https://www.toronto.ca/community-people/housing-shelter/rental-housing-rights-information/short-term-rentals/short-term-rental-operators-hosts/"),
 ("toronto_2025", "City of Toronto (2026). Rental Standards Services, Year in Review 2025.", "https://www.toronto.ca/wp-content/uploads/2026/06/98ee-Rental-Standards-Services-Year-in-Review-2025-r.pdf"),
 ("vancouver_rr", "City of Vancouver (2024). Short Term Rental Regulations, Referral Report RTS 16187, 23 July 2024.", "https://council.vancouver.ca/20240723/documents/rr1.pdf"),
 ("vancouver_ph", "City of Vancouver (2024). Short-Term Rental Regulations, Public Hearing presentation, 24 September 2024.", "https://council.vancouver.ca/20240924/documents/phea5presentation.pdf"),
 ("bc_act", "Government of British Columbia (2024). Short-Term Rental Accommodations Act, local government briefing.", "https://www2.gov.bc.ca/assets/gov/housing-and-tenancy/tools-for-government/short-term-rentals/str_-_local_government_presentation_may_2024.pdf"),
 ("nyc_ose", "New York City Office of Special Enforcement (2025). 'New Report Sheds Fresh Light on How Local Law 18 ... Have Eliminated Tens of Thousands of Illegal Rentals.'", "https://www.nyc.gov/site/specialenforcement/news/new-report-sheds-fresh-light-on-how-local-law-18.page"),
 ("nyc_fy25", "New York City Office of Special Enforcement. FY25 Short-Term Rental Registration Report (Excel workbook).", "https://www.nyc.gov/assets/specialenforcement/downloads/excel/Short_Term_Rental_Registration_Report_FY25.xlsx"),
 ("la_attorney", "Los Angeles City Attorney (2024). Report No. R24-0600, Home Sharing Ordinance Enforcement, Council File 14-1635-S10.", "https://cityclerk.lacity.org/onlinedocs/2014/14-1635-s10_rpt_atty_11-26-24.pdf"),
 ("la_hd", "Los Angeles Housing Department (2024). HSO and RHO Enforcement Supplemental report.", "https://cityclerk.lacity.org/onlinedocs/2014/14-1635-s10_rpt_LAHD_11-27-24.pdf"),
 ("la_planning", "Los Angeles City Planning. Home-Sharing Ordinance, frequently asked questions and key provisions.", "https://planning.lacity.gov/odocument/7cdafb3f-7e2c-422f-a749-d279c9e2a9fb/FAQ_HSO_Amendment.pdf"),
 ("mexico_garrigues", "Garrigues (2025). 'Mexico: Current Overview of Short-Term Rental Regulation', 12 May 2025.", "https://www.garrigues.com/en_GB/new/mexico-current-overview-short-term-rental-regulation"),
 ("mexico_iba", "International Bar Association (2025). 'Global forces, local responses: rethinking tourism regulation and urban sustainability in Mexico City.'", "https://www.ibanet.org/global-forces-local-responses-sustainability-in-mexico-city"),
 ("saopaulo", "Colomb, C. & Souza, M. (2025). 'Regulation of platforms: distortions in urban planning and zoning in São Paulo.' Cadernos Metrópole, 27(64).", "https://www.scielo.br/j/cm/a/BP7V3C49H7JzpSWm89bCmrt/?lang=en"),
 ("buenosaires_reg", "Buenos Aires City Tourism Office. Registro de Alquileres Temporarios Turísticos (official registry page).", "https://turismo.buenosaires.gob.ar/es/alquileres-temporarios"),
 ("buenosaires_law", "Buenos Aires City Law 6.255/2020, Regulación de la Actividad de Alquiler Temporario Turístico, Official Gazette.", "https://boletinoficialpdf.buenosaires.gob.ar/util/imagen.php?idn=501695&idf=1"),
 ("buenosaires_uab", "Universitat Autònoma de Barcelona. 'Gentrification, short-term rentals, and housing rights: Legal intricacies and policy limitations in Buenos Aires and Barcelona.'", "https://portalrecerca.uab.cat/en/publications/gentrification-short-term-rentals-and-housing-rights-legal-intric/"),
 ("bogota_idt", "Instituto Distrital de Turismo, Bogotá (2024). La Vivienda Turística: Dinámicas y Propuestas de Regulación.", "https://www.idt.gov.co/sites/default/files/2024-04/Documento_Congreso.pdf"),
 ("bogota_news", "Instituto Distrital de Turismo, Bogotá (2024). 'Bogotá presenta propuestas para regular la vivienda turística en la propiedad horizontal.'", "https://www.idt.gov.co/index.php/noticias/bogota-presenta-propuestas-para-regular-la-vivienda-turistica-en-la-propiedad-horizontal"),
 ("dubai_det", "Dubai Department of Economy and Tourism. Leasing Out Holiday Homes User Guide (Decree 41/2013 and Executive Council Resolution 49/2014).", "https://www.dubaidet.gov.ae/en/our-services/for-consumers-and-students/-/media/det-sme-cr-release-1-new-media-files/pdfs/guest-accommodation/leasing-out-holiday-homes-user-guide-en.pdf"),
 ("israel_law", "IsraelLaw.info (2025). 'Short-Term Rental of Israeli Property: Legal Rules for Airbnb & Vacation Rentals.'", "https://israellaw.info/articles/short-term-rental-israel-airbnb"),
 ("kenya_psra", "Private Security Regulatory Authority, Kenya (January 2024). Press release: mandatory registration and safety regulations in short-term accommodation rentals.", "https://www.psra.go.ke/wp-content/uploads/2024/01/PRESS-RELEASE-MANDATORY-REGISTRATION-AND-ENFORCEMENT-OF-SAFETY-REGULATIONS-IN-SHORT-TERM-ACCOMMODATION-RENTALS.pdf"),
 ("nairobi_mca", "Nation Africa (11 September 2024). 'Why Nairobi MCAs want county to have say in regulation of short-term rentals.'", "https://nation.africa/kenya/counties/nairobi/why-nairobi-mcas-want-county-to-have-say-in-regulation-of-short-term-rentals--4757424"),
 ("nairobi_knight", "Khusoko (2025), reporting Knight Frank, Africa Horizons 2025/26: short-term rentals and Nairobi housing policy.", "https://khusoko.com/2025/07/17/short-term-rentals-challenge-nairobis-housing-policy-framework/"),
 ("capetown_bylaw", "City of Cape Town. Draft Short-Term Letting By-law (2026), official draft text.", "https://web1.capetown.gov.za/web1/newsandnotices/site-media/documents/Draft-Short-Term-Letting-By-law.pdf"),
 ("capetown_faq", "City of Cape Town. Short-Term Letting in the City of Cape Town, frequently asked questions.", "https://web1.capetown.gov.za/web1/newsandnotices/site-media/documents/CCT-short-term-letting-FAQs.pdf"),
 ("capetown_groundup", "GroundUp. 'Cape Town Airbnb hosts could pay triple rates.'", "https://groundup.org.za/article/new-by-law-puts-the-brakes-on-airbnb-in-cape-town/"),
 ("nsw_faq", "NSW Department of Planning and Environment (2024). Short-term rental accommodation framework, frequently asked questions.", "https://planning.nsw.gov.au/sites/default/files/2024-09/faq-short-term-rental-accommodation.pdf"),
 ("sydney_sub", "City of Sydney (March 2024). Submission to the discussion paper on short and long-term rental accommodation.", "https://www.cityofsydney.nsw.gov.au/-/media/corporate/files/publications/city-of-sydney-submissions/discussion-paper-short-long-term-rental-accommodation/city-of-sydney-submission---short-term-rental-discussion-paper.pdf?download=true"),
 ("brisbane_bench", "Brisbane City Council (June 2024). Short-Stay Accommodation Taskforce Report, international benchmarking appendix.", "https://www.brisbane.qld.gov.au/content/dam/brisbanecitycouncil/corpwebsite/about-council/documents/short-stay-accommodation-taskforce-report.pdf.coredownload.pdf"),
 ("auckland_rates", "Auckland Council. Rating of providers of online accommodation properties, 2025/2026 rates.", "https://www.aucklandcouncil.govt.nz/en/property-rates-valuations/accommodation-provider-targeted-rate.html"),
 ("qldc_infometrics", "Queenstown Lakes District Council briefing, referencing Heyes & Stroombergen (2024), The effects of short-term rental accommodation on local housing markets (report for Airbnb).", "https://www.qldc.govt.nz/media/fszjmfiq/item-2-short-term-letting-update.pdf"),
 ("lisbon_antipode", "Bei, G. & Cocola-Gant, A. (2025). 'Entitlement by Registration: Regulated Deregulation and the Formalisation of Short-Term Rentals in Lisbon.' Antipode.", "https://iris.uniroma1.it/retrieve/404b3fbe-9c82-49ba-ab91-b8c6cdde1375/Bei_Entitlement-Registration_2025.pdf"),
 ("lisbon_case", "Authors of 'Understanding Short-Term Rental Regulation: A Case Study of Lisbon (Portugal)', Housing Critical.", "https://www.housing-critical.com/data/USR_057_DEFAULT/Understanding_Short_Term_Rental_Regulation_A_Case_Study_of_Lisbon__Portugal_(1).pdf"),
 ("portugal_ishf", "Portuguese housing observatory contribution, Short-Term Rentals: Measuring Impact and Shaping Policies (ISHF, 2025).", "https://www.portaldahabitacao.pt/documents/20126/58203/ISHF+2025+-+Report.pdf/b6546d6b-43ab-8be6-cc35-0a8c5b65e982?version=1.0&t=1761316736312&download=true"),
 ("airbnb_amsterdam", "Airbnb (2025). 'New analysis shows stringent STR regulations have failed to improve the housing situation in Amsterdam and Barcelona' (industry source).", "https://news.airbnb.com/new-analysis-shows-stringent-str-regulations-have-failed-to-improve-the-housing-situation-in-amsterdam-and-barcelona"),
 ("amsterdam_thesis", "Politecnico di Torino thesis (2025). The impact of short-term rental regulations: the 30-night cap in Amsterdam.", "https://webthesis.biblio.polito.it/34170/1/tesi.pdf"),
 ("eu_ia", "European Commission, impact assessment documentation for EU rules on data collection and sharing for short-term accommodation.", "http://publications.europa.eu/resource/cellar/186a2a08-ac5e-11f1-b9e5-01aa75ed71a1.0001.03/DOC_1"),
 ("eu_reg", "European Parliament and Council (2024). Regulation (EU) 2024/1028 on data collection and sharing relating to short-term accommodation rental services.", "https://eur-lex.europa.eu/eli/reg/2024/1028/oj/eng"),
 ("muro", "Muro, M. (2025). Presentation to the European Parliament Special Committee on the Housing Crisis.", "https://www.europarl.europa.eu/cmsdata/299604/Marian%20Muro%20Presentation.pdf"),
 ("oxford_eu", "Oxford Economics (December 2024). Harnessing the Short-Term Rental Advantage in Europe (report commissioned by Airbnb).", "https://news.airbnb.com/wp-content/uploads/sites/4/2024/12/Harnessing-the-Short-Term-Rental-Advantage-in-Europe-Oxford-Economics-December-2024-web.pdf"),
 ("london_clf", "Central London Forward (2025). Short Term Lets in Central London, report.", "https://centrallondonforward.gov.uk/wp-content/uploads/Short-Term-Lets-in-London-Report.pdf"),
 ("london_councils", "London Councils (2024). 'Boroughs share short-term let concerns.'", "https://www.londoncouncils.gov.uk/news-and-press-releases/2024/boroughs-share-short-term-let-concerns"),
 ("berlin_bse", "Berlin School of Economics and DIW researchers. 'Airbnb's presence increases asked rents, but not by much.'", "https://berlinschoolofeconomics.de/insight/airbnbs-presence-increases-asked-rents-but-not-by-much-1"),
 ("berlin_court", "Berlin legal database (2025). Court decision on the Zweckentfremdungsverbot-Gesetz and short-term letting.", "https://gesetze.berlin.de/bsbe/document/NJRE001615809"),
 ("berlin_ifss", "Berliner Mieterverein (2025). IFSS study: Befristet, möbliert und teuer – Geschäftsmodelle am ‚Grauen Wohnungsmarkt'.", "https://www.berliner-mieterverein.de/uploads/2025/10/IFSS-Studie-Kurzzeitvermietungen-291025.pdf"),
]
SIDX = {k: i + 1 for i, (k, _, _) in enumerate(SOURCES)}

def c(*keys):
    return "".join("[" + str(SIDX[k]) + "]" for k in keys)

# ---------------------------------------------------------------- content
EXEC = [
"""This report compares short-term rental (STR) rules in twenty cities and national markets between 2022 and 2025. It asks a practical question: which regulatory design choices are most often found alongside better reported community outcomes? “Community outcomes” here means more homes staying in the long-term rental pool, slower growth in listed rents, fewer nuisance complaints, and clear visitor revenue that can be taxed and audited. The twenty profiles cover Europe, North America, Latin America, the Middle East, Sub-Saharan Africa and Oceania. Jurisdictions governed by Chinese regulatory frameworks are outside scope. Every figure below is attributed to a named public source; figures described as estimates or projections are labelled as such."""
,
"""The first design choice is platform-enforced registration with a visible registration number. A rule on paper is weak if a booking site can ignore it. Barcelona shows the difference. Researchers studying Airbnb supply from 2015 to 2023 found that licensing alone did not slow the market; sustained inspection and a data-sharing agreement with the platform did. Their counterfactual estimate is that Barcelona would have held about 20,000 entire-home listings without that enforcement, against roughly 10,700 actually measured. A separate sixteen-city European study estimated that regulated cities reduced entire-apartment listings by 28.8 per cent, with a further 7.7 percentage-point effect where night caps were applied.""" + c("barcelona_cities", "bei2023") + """
New York City ties registration to the booking transaction itself. Its Office of Special Enforcement reported about 3,000 active registrations in 2025, down from more than 38,000 active listings on one site at the start of 2023, and more than 550 applications refused for rent-regulated units.""" + c("nyc_ose") + """
In France, a staggered difference-in-differences study estimated that enforced registration removed about 20 per cent of active listings in regulated cities, although booked nights did not fall.""" + c("france_reg") + """
The pattern is consistent: the strongest measured supply effects appear where the platform checks the number before a booking can be made."""
,
"""The second choice is a host-residency rule combined with a clear annual night cap. A principal-residence rule keeps occasional home-sharing by residents legal while making whole-home commercial letting harder. Toronto limits registration to a principal residence and 180 nights a year. The city's 2024 implementation report quoted commissioned research estimating that its rules kept between 3,320 and 5,100 homes in the long-term market; that is an estimate, not a census count.""" + c("toronto_update") + """
Vancouver requires a business licence and principal residence; a city-commissioned 2020 analysis estimated 510 units returned to the long-term market by the end of 2019.""" + c("vancouver_rr") + """
Amsterdam allows 30 nights a year in an entire home; Paris applies 90 nights for a primary residence from January 2025 after national law doubled the maximum fine.""" + c("ishf", "sardo") + """
The sixteen-city European study found that night caps added a measurable reduction in entire-home listings beyond registration alone.""" + c("bei2023") + """
However, supply reduction is not the same as affordability. Airbnb's own analysis of Amsterdam and Barcelona reported that listings fell while long-term rents kept rising, and a Barcelona observation found licences up only 2.2 per cent between 2014 and 2023 while average rents rose 72 per cent.""" + c("airbnb_amsterdam", "muro") + """
These are industry-commissioned figures and should be read as a counterweight, not a neutral verdict."""
,
"""The third choice is fiscal parity: tax and rate rules that treat commercial short stays like business activity and use the money to pay for enforcement. Toronto's Municipal Accommodation Tax on short-term rentals grew from CAD 2.44 million in 2021 to CAD 8.60 million in 2023, and the city proposed a CAD 375 annual operator fee plus a CAD 1.50 nightly company fee to close a program shortfall.""" + c("toronto_update") + """
Auckland moves properties let more than 28 nights a year onto a graduated business-rate scale, reaching full business rates above 180 nights.""" + c("auckland_rates") + """
Dubai collects a Tourism Dirham of AED 10 or AED 15 per room per night depending on class, with fines for late payment. Cape Town's draft by-law aims to reclassify properties let 183 days or more for commercial rates.""" + c("dubai_det", "capetown_faq") + """
Fiscal tools have the clearest audit trail; they do not by themselves prove a rent effect. A New Zealand study commissioned by Airbnb estimated that short-term rentals added about NZ$11 to weekly rents in Queenstown Lakes between 2018 and 2023, against NZ$101 attributed to population growth.""" + c("qldc_infometrics") + """
Cities with weaker tax and data tools - São Paulo, Nairobi, Tel Aviv - report enforcement gaps rather than measured housing gains."""
,
"""A fourth point affects how these three choices should be read together. A rule that is easy to check is also easier to evaluate. New York and Toronto publish registration counts, denial reasons and fine totals; Barcelona and Berlin publish inspection or listing data; Amsterdam's 30-night cap is visible in platform calendars. That visibility lets researchers test a claim. In contrast, Mexico City's 2024 registry was still incomplete in 2025, Nairobi's county by-law was a motion rather than law, and Tel Aviv had no single sector statute. In those markets the public debate rests on estimates from consultancies or platform data, not on official series. The practical lesson for a junior analyst is simple: before comparing outcomes, check whether the enforcing body publishes its own numbers. If it does not, say that the impact assessment is weak instead of treating an absence of evidence as evidence of success or failure.""" + c("nyc_ose", "toronto_update", "mexico_garrigues", "nairobi_mca", "israel_law"),
"""Taken together, the evidence supports a cautious ranking. Platform-enforced registration with visible numbers has the broadest measured effect on supply. Principal-residence rules plus night caps add a further effect, but only where inspection capacity exists. Fiscal parity tools improve revenue and compliance incentives, with the weakest direct evidence on rents. Three caveats matter for junior researchers. First, estimates are not counts: counterfactual studies model a world that did not happen. Second, sources disagree by design: city reports tend to emphasise housing protection, while platform-commissioned work emphasises limited rent effects. Third, tourism revenue is real but unevenly distributed; Bogotá's tourism institute reported an industry projection of more than US$650 million in 2024 for short stays in the city, while also recording rent increases tied to tourist housing concentration.""" + c("bogota_idt") + """
The practical conclusion is not “regulate more”. It is “make the rule checkable, fund the check, and publish the result”. Where cities did that - New York, Toronto, Barcelona, Vancouver - they at least produced evidence that could be tested. Where they did not, the debate stayed anecdotal."""
]

PROFILES = [
 dict(city="Barcelona", country="Spain", region="Europe",
  instrument="Municipal licence under the Special Urban Plan for Tourist Accommodation (PEUAT, 2017), plus city inspection rules and the Catalan tourism tax.",
  body="Barcelona City Council Housing Department / Office for the Protection of Housing; 35 municipal inspectors are reported in a comparative study.",
  rules="No general annual night cap. Zoning zones limit or freeze new licences. Licence number must appear in listings. Fines and licence withdrawal apply; the city also uses platform data-sharing agreements.",
  impact="A 2025 Cities study of 2015-2023 supply concluded that licensing alone was not enough: enforcement and continuous control were decisive. Its counterfactual estimate puts Airbnb listings at about 20,000 in a laissez-faire case versus about 10,700 observed. The Barcelona housing observatory reported 10,327 legal tourist apartments, about 1.5 per cent of conventional dwellings, and 868 illegal listings still detected on Airbnb in February 2025.",
  read="Strong inspection plus platform data is associated with a smaller whole-home market. Rent relief is not established: a European Parliament briefing reported licences up 2.2 per cent from 2014 to 2023 while average rents rose 72 per cent.",
  src=["barcelona_cities", "ishf", "paris_spatial", "muro"]),
 dict(city="Paris", country="France", region="Europe",
  instrument="National Decree 2017-678, the 2018 ELAN law registration duty, and Law 2024-1039 (Loi Le Meur, 19 November 2024).",
  body="City of Paris inspection service (about 70 inspectors, per a comparative study), with platform obligations to display registration numbers and block non-compliant listings.",
  rules="From 1 January 2025, primary residences may be let up to 90 nights a year (previously 120). Secondary homes need change-of-use authorisation and a business registration. The maximum fine doubled to EUR 100,000.",
  impact="A Regional Studies paper using 2019-2023 data and a staggered difference-in-differences design estimated that enforced registration cut active listings by about 20 per cent in regulated French cities, with booked nights unchanged. A Cities comparison found Paris used a residence obligation but no zoning cap, unlike Barcelona.",
  read="Registration enforcement shrank advertised supply and concentrated activity among licensed hosts. The effect on rents is mixed in the cited work; short stay demand was resilient.",
  src=["france_reg", "sardo", "paris_spatial", "london_clf"]),
 dict(city="Amsterdam", country="Netherlands", region="Europe",
  instrument="Municipal short-stay rules under the General Local Ordinance, with a 30-night annual cap for an entire home and district bed-and-breakfast permits.",
  body="City of Amsterdam Housing Department and municipal enforcement teams; the city can ask Airbnb to block a calendar once the cap is reached.",
  rules="Maximum 30 nights a year for an entire home, minimum stay of 7 nights, maximum four guests. Bed-and-breakfast activity needs a permit with district quotas. Reported fines range from EUR 1,500 to EUR 18,000 per breach; other cited figures reach EUR 21,750.",
  impact="A 2025 university thesis using difference-in-differences found fewer available nights and higher nightly prices after the 30-night rule. Airbnb's own 2025 analysis reported a 54 per cent fall in its Amsterdam listings between 2019 and 2024 while long-term rents rose 34 per cent, against 13 per cent nationally. That is an industry estimate.",
  read="Supply fell; affordability did not visibly improve. The cited sources disagree about cause, so treat the rent figures as contested.",
  src=["ishf", "amsterdam_thesis", "airbnb_amsterdam", "eu_ia"]),
 dict(city="Berlin", country="Germany", region="Europe",
  instrument="Law on the Prohibition of Misuse of Housing (Zweckentfremdungsverbot-Gesetz, 2013, updated 2018 and later), administered by borough offices.",
  body="District (Bezirksamt) housing offices. A 2025 tenants' union study reported roughly 8 to 11 full-time equivalent posts across the districts it examined.",
  rules="Residential use for short stays needs a permit; up to 90 days a year may be authorised. Hosts must display a registration number. Enforcement relies on borough inspections and neighbour reports.",
  impact="Berlin School of Economics and DIW researchers found both the 2016 law and the 2018 registration amendment reduced Airbnb listings, especially entire homes; they estimated each nearby entire home raised asked rent by at least seven cents per square metre per month. A tenants' union study reported at least 2,321 illegal holiday flats found in 2018-2022 but only 336 returned to the housing market. A 2025 court decision rejected a challenge to borough return orders.",
  read="Rules exist and courts back them, but the cited studies describe an enforcement gap. Small staff numbers limit measured housing gains.",
  src=["berlin_bse", "berlin_ifss", "berlin_court", "sardo"]),
 dict(city="Lisbon", country="Portugal", region="Europe",
  instrument="National legal regime for local accommodation (Law 62/2018 and subsequent amendments), plus the 2019 Municipal Regulation on Local Accommodation (RMAL).",
  body="Lisbon City Council with the national tourism authority; municipalities supervise registration and inspections under the national framework.",
  rules="Registration is mandatory. RMAL sets absolute containment zones (more than 20 STR units per 100 households) and relative zones (10 to 20 per 100) where new registrations are blocked. A 2023 reform added five-year titles and a tax; a 2024 reform removed both.",
  impact="A 2025 Antipode study reported 19,188 registered STR properties as of September 2024, about 73 per cent of the city's visitor accommodation capacity, and argued that registration legalised rather than reduced the stock. A housing case study reported a EUR 2 per night tourist tax from 1 January 2019, capped at seven nights per person per stay.",
  read="Zoning contained new licences but did not remove existing ones. This is the clearest cited example of registration creating an asset rather than shrinking supply.",
  src=["lisbon_antipode", "lisbon_case", "portugal_ishf"]),
 dict(city="London", country="United Kingdom", region="Europe",
  instrument="Section 25 of the Greater London Council (General Powers) Act 1973, as amended by section 44 of the Deregulation Act 2015; borough planning enforcement.",
  body="London borough planning authorities; national government has legislated for a registration scheme in the Levelling Up and Regeneration Act 2023 but had not implemented it in the cited period.",
  rules="Up to 90 nights a year without planning permission; more than 90 nights requires permission. There is no operative host register in the period studied. Enforcement is by complaint-led planning action.",
  impact="A 2025 Central London Forward report found that in 2024 more than half of short-term lets were rented for over 90 nights. London Councils reported in 2024 that at least 11 per cent of lets appeared to exceed the limit in 2022 data, with very few prosecutions because proving 91 nights is resource intensive.",
  read="The cap is poorly monitored. The cited reports link this to pressure on housing supply and call for a devolved licensing scheme.",
  src=["london_clf", "london_councils", "eu_ia"]),
 dict(city="New York City", country="United States", region="North America",
  instrument="Local Law 18 of 2022 (Short-Term Rental Registration Law), amending the administrative code and backed by the older hotel dwellings rules.",
  body="Mayor's Office of Special Enforcement (OSE), a multi-agency team with law, building, fire and sheriff staff.",
  rules="Hosts must register and be permanent occupants; rent-regulated units and listed prohibited buildings cannot host. Booking sites must confirm a registration number before processing a transaction. Fines and revocations apply.",
  impact="OSE reported about 3,000 active registrations in 2025, versus more than 38,000 active listings on one platform at the start of 2023; more than 4,300 applications were found non-compliant and over 550 were refused for rent-regulated units. The Prohibited Buildings List exceeded 21,000 entries. City figures are administrative counts, not independent rent estimates.",
  read="The transaction-level check is the strongest cited enforcement mechanism. It demonstrates compliance capacity, not a measured rent fall.",
  src=["nyc_ose", "nyc_fy25"]),
 dict(city="Los Angeles", country="United States", region="North America",
  instrument="Home-Sharing Ordinance, adopted 11 December 2018 by amendment to the Los Angeles Municipal Code (section 12.22.A.32).",
  body="Los Angeles Housing Department, Department of Building and Safety, police and City Attorney, using the Administrative Citation Enforcement programme.",
  rules="Only a primary residence may be shared; rent-stabilised and covenant-restricted units are barred. A city registration number must appear in every listing. The ordinary advertising fine is USD 500 a day, or twice the nightly rate; higher scaled fines are available.",
  impact="A November 2024 City Attorney report said USD 500 fines were often treated as a cost of doing business and recommended higher fines and platform verification before booking. A parallel Housing Department report recorded about 300 administrative citations referred for enforcement by 2 October 2024.",
  read="Enforcement reports identify weak deterrence as the main problem. The city itself expected limited housing-stock effects from a narrower rent-stabilised amendment.",
  src=["la_attorney", "la_hd", "la_planning"]),
 dict(city="Toronto", country="Canada", region="North America",
  instrument="Municipal Code Chapter 547 (Licensing and Registration of Short-Term Rentals) plus zoning provisions and the Municipal Accommodation Tax.",
  body="Municipal Licensing and Standards, now within Rental Standards Services; bylaw enforcement officers investigate complaints.",
  rules="Principal residence only; 180 nights a year in total. Operator registration and platform licensing are required. Ticket fines run from CAD 300 to CAD 1,000; court fines can reach CAD 100,000 plus CAD 10,000 per continuing day.",
  impact="The 2024 implementation report quoted commissioned research estimating that the rules kept between 3,320 and 5,100 homes in the long-term market. It also recorded 1,226 registrations revoked by the end of 2023. MAT revenue from short-term rentals rose from CAD 2.44 million in 2021 to CAD 8.60 million in 2023. A 2025 review reported more than 2,800 inspections.",
  read="Toronto has the clearest published administrative evidence of the twenty cases: rules, funding and measured enforcement activity in the same source.",
  src=["toronto_update", "toronto_fees", "toronto_2025"]),
 dict(city="Vancouver", country="Canada", region="North America",
  instrument="Zoning and Development By-law and Licence By-law (2018), aligned in 2024 with the provincial Short-Term Rental Accommodations Act.",
  body="Chief Licence Inspector and city bylaw officers; the province runs a separate compliance unit.",
  rules="A business licence is required and the unit must be the host's principal residence. Municipal ticket fines rose from CAD 1,000 to CAD 3,000 per infraction per day in 2023. The province limits STRs to a principal residence plus one secondary suite from May 2024.",
  impact="A city-commissioned 2020 analysis estimated 510 units returned to the long-term market from program start to end of 2019. A 2024 public hearing report recorded 97 licence suspensions, 53 tickets and 287 provincial takedown requests in the period since May 2024.",
  read="Vancouver combines a strict residency rule with visible enforcement counts; the housing return figure is an estimate, not a direct count.",
  src=["vancouver_rr", "vancouver_ph", "bc_act"]),
 dict(city="Mexico City", country="Mexico", region="North America",
  instrument="Amendments to the Mexico City Tourism Law (April and October 2024), the Housing Law and the Law for Integral Reconstruction.",
  body="Mexico City Ministry of Tourism (Sectur), which operates the Host Registry and Technology Platform Registry.",
  rules="Hosts and platforms must register; occupancy is capped at 50 per cent of the year, and hosts report occupancy twice a year. Social and affordable housing cannot be used. Renewal is refused above the cap.",
  impact="A 2025 legal review notes that registries and technical guidance were still not fully operational by mid-2025, and that federal courts had found obligations unenforceable without implementation mechanisms. The Bar association commentary calls the reforms partly symbolic. No city-published outcome assessment was found in the reviewed sources.",
  read="Well-designed caps on paper can fail without working registries. Mexico City is a cautionary case rather than a positive outcome case.",
  src=["mexico_garrigues", "mexico_iba"]),
 dict(city="São Paulo", country="Brazil", region="Latin America",
  instrument="No dedicated municipal STR statute. Relevant rules are the federal Tenancy Law 8,245/1991, the General Tourism Law 11,771/2008 as amended by Law 14,978/2024, and São Paulo Zoning Law amendment 18,081/2024.",
  body="Municipal planning and licensing bodies, the Ministry of Tourism registry (Cadastur), condominium associations and courts; no single housing-enforcement unit identified in the cited paper.",
  rules="Bill 232/2017, which would have created a bed-and-breakfast licence and platform data access, was shelved in 2021. Lodging businesses need registration and service tax, but individual hosts are not separately licensed.",
  impact="A 2025 Cadernos Metrópole article documented four planning distortions: use of STRs along transit investment axes, misuse of mixed-use incentives, conversion of residential buildings to lodging, and use of social housing units. It found no systematised municipal data on STR numbers.",
  read="The published impact assessment is qualitative. Absence of data is itself an identified policy failure.",
  src=["saopaulo"]),
 dict(city="Buenos Aires", country="Argentina", region="Latin America",
  instrument="City Law 6.255/2020 regulating temporary tourist rental, implemented by Resolution 138-ENTUR/2020 and later amendments.",
  body="Ente de Turismo of the City of Buenos Aires, which runs the free digital property registry and can order listings without a number removed.",
  rules="Every residential unit offered for temporary tourist rental must be registered. Sanctions run from warning to suspension and deletion from the register; operating unregistered carries a fine of 700 to 1,000 fixed units under the law.",
  impact="A Universitat Autònoma de Barcelona study comparing Buenos Aires with Barcelona found both cities struggled to control tourist housing and that real-estate actors used loopholes. No city-published quantitative impact assessment was located in the reviewed sources.",
  read="Registration exists, but the cited comparative research reports weak practical control rather than measured community gains.",
  src=["buenosaires_reg", "buenosaires_law", "buenosaires_uab"]),
 dict(city="Bogotá", country="Colombia", region="Latin America",
  instrument="National tourism rules (Law 300/1996, Decree 2119/2018) and the National Tourism Registry; local proposals developed by the Bogotá District Tourism Institute.",
  body="Ministry of Commerce, Industry and Tourism; Superintendence of Industry and Commerce; Bogotá District Tourism Institute provides local analysis and proposals.",
  rules="Tourist housing must register in the National Tourism Registry. District proposals seek condominium rules, tax parity with hotels and limits on permitted rental days. No adopted city night cap was documented in the cited 2024 material.",
  impact="The district institute's 2024 paper cited a 2022 study showing rapid growth from 2016 to 2021, with average increases of 204.9 per cent in Suba, 178.3 per cent in Teusaquillo and 143.3 per cent in Engativá. It reported 6,882 registered tourist dwellings in the city and an ASOHOST industry projection of over US$650 million in 2024 short-stay sales. Rent increases were correlated with supply in Chapinero, Usaquén and Suba.",
  read="The city has a published impact document but limited adopted local controls. Revenue figures are industry projections, not audited receipts.",
  src=["bogota_idt", "bogota_news"]),
 dict(city="Dubai", country="United Arab Emirates", region="Middle East",
  instrument="Decree 41/2013 regulating holiday-home leasing, Executive Council Resolution 49/2014 on fees and fines, and Administrative Decision 1/2020 on executive rules.",
  body="Dubai Department of Economy and Tourism (DET), formerly DTCM, which issues licences and per-unit permits through the Holiday Homes system.",
  rules="A licence and a permit for each unit are mandatory. Tourism Dirham is AED 10 (Standard) or AED 15 (Deluxe) per room per night. Operating without a licence carries an AED 5,000 fine; operating under suspension carries AED 20,000.",
  impact="DET's published user guide lists fine schedules, smart-lock requirements and complaint handling by building management. It is an enforcement guide rather than an impact assessment; no city-published housing-impact study was found in the reviewed sources.",
  read="Dubai regulates quality and tourism revenue, not housing conversion. Community outcomes are framed as building-level amenity and safety.",
  src=["dubai_det"]),
 dict(city="Tel Aviv-Yafo", country="Israel", region="Middle East",
  instrument="No single national STR law. Planning and Building Law sections 204 and 212, the Income Tax Ordinance, Business Licensing Law 5728-1968 and municipal arnona (business-rate) classification apply.",
  body="Tel Aviv-Yafo municipality urban enforcement inspectors and the Israel Tax Authority; courts issue injunctions in change-of-use cases.",
  rules="More than 90 days of short letting requires a business licence. Short stays under 30 days are treated as business income for tax. A separate municipal rate for apartments let short-term for over three months was introduced in 2019.",
  impact="A 2025 legal review reports intensified municipal enforcement since 2022 and injunctions where change-of-use permission was absent. It found no national registry and no sector statute. A market-data source estimated that none of 4,719 listed units held a short-term rental licence; that is a platform-data estimate, not an official count.",
  read="Fragmented law produces enforcement by injunction. No published city impact assessment was found in the reviewed sources.",
  src=["israel_law"]),
 dict(city="Cape Town", country="South Africa", region="Sub-Saharan Africa",
  instrument="City Rates Policy plus the Draft Short-Term Letting By-law published for public comment in 2026.",
  body="City of Cape Town authorised officials, with compliance notices, criminal prosecution and civil interdicts; booking platforms are named in the draft.",
  rules="Registration of short-term letting properties, platform data sharing and a displayed city registration number. Properties let 183 days or more a year are to be moved to commercial property rates. Offences can attract a fine or up to six months' imprisonment.",
  impact="The city's Inner City Local Spatial Development Framework states that 70 per cent of city-centre residential units are used for commercial short-term accommodation. The draft by-law's own Frequently Asked Questions note significant trade-offs in early evidence. The by-law was a draft in the cited material, not yet in force.",
  read="The main tool is rates classification, not a night cap. The 70 per cent figure is a city planning document figure, not a live housing survey.",
  src=["capetown_bylaw", "capetown_faq", "capetown_groundup"]),
 dict(city="Nairobi", country="Kenya", region="Sub-Saharan Africa",
  instrument="Tourism Act licensing, county Single Business Permits, and a January 2024 mandatory registration and safety directive; a county assembly motion for a dedicated by-law followed in September 2024.",
  body="Tourism Regulatory Authority with National Government Administrative Officers for inspections; Nairobi City County for business permits; Private Security Regulatory Authority for safety rules.",
  rules="Operators must register with the Tourism Regulatory Authority; guards must log visitor identity, and CCTV is required. Inspections began on 5 February 2024. A Nairobi county motion called for local licensing rules, but no dedicated county framework was found in the reviewed sources.",
  impact="Knight Frank's Africa Horizons 2025/26 was reported as estimating that 15 per cent of Nairobi housing units had moved to short-term rentals, with rents up 10 per cent over two years. Those are private-sector estimates. The national directive was driven by safety incidents, not a housing-impact study.",
  read="Safety and registration dominate policy. Housing impact is estimated by a consultancy rather than measured by government.",
  src=["kenya_psra", "nairobi_mca", "nairobi_knight"]),
 dict(city="Sydney", country="Australia", region="Oceania",
  instrument="New South Wales State Environmental Planning Policy (Housing) exempt-development pathway, mandatory STRA Code of Conduct, and City of Sydney planning controls.",
  body="NSW Department of Planning and Environment and Department of Customer Service (Fair Trading); local councils investigate registration and planning breaches.",
  rules="Non-hosted stays are capped at 180 days a year in Greater Sydney. Hosted stays have no state night cap. A two-strike rule can place hosts or guests on an exclusion register for five years. The City of Sydney argued in 2024 that the existing cap could not be enforced.",
  impact="The City's March 2024 submission found non-compliance with the Code of Conduct was common and said it knew of no entity placed on the Exclusion Register. A Brisbane council benchmarking report confirmed the 180-day Greater Sydney cap and noted that Byron Shire moved to 60 days from September 2024.",
  read="Sydney has a cap with weak enforcement evidence. The documented community issue is amenity complaints as much as housing supply.",
  src=["nsw_faq", "sydney_sub", "brisbane_bench"]),
 dict(city="Auckland", country="New Zealand", region="Oceania",
  instrument="Auckland Unitary Plan planning rules plus the council's rating framework for online accommodation providers; no dedicated city licence or night cap in the reviewed period.",
  body="Auckland Council rates and planning teams; national rules on building and tax apply separately.",
  rules="Properties let more than 28 nights in a rating year move off full residential rates: 29-135 nights is rated 75 per cent residential and 25 per cent business, 136-180 is 50/50, and more than 180 is fully business-rated. Certain zones restrict or prohibit short stays.",
  impact="The council's published rating schedule is the main local instrument. A 2024 econometric study commissioned by Airbnb and discussed in a Queenstown Lakes council briefing estimated that short-term rentals added about NZ$11 to weekly rents in Queenstown Lakes between 2018 and 2023, against NZ$101 attributed to population growth.",
  read="Auckland uses price signals rather than permission. The cited housing-impact estimate covers a different district and should not be read as an Auckland result.",
  src=["auckland_rates", "qldc_infometrics", "brisbane_bench"]),
]

# ---------------------------------------------------------------- helpers
def esc(t):
    return re.sub(r"<(?!/?b>)", "&lt;", t.replace("&", "&amp;"))

def cite_text(t):
    return re.sub(r"<<(\w+)>>", lambda m: c(m.group(1)), t)

ss = getSampleStyleSheet()
def style(name, **kw):
    base = dict(fontName="Helvetica", fontSize=FONT, leading=LEAD,
                textColor=colors.HexColor("#1b1b1b"), spaceAfter=7,
                alignment=TA_JUSTIFY)
    base.update(kw)
    return ParagraphStyle(name, **base)

S_TITLE = style("title", fontSize=23, leading=28, alignment=0, spaceAfter=12,
                textColor=colors.HexColor("#123047"))
S_SUB = style("sub", fontSize=12, leading=17, alignment=0, spaceAfter=10,
              textColor=colors.HexColor("#486276"))
S_H1 = style("h1", fontSize=15, leading=19, alignment=0, spaceBefore=10, spaceAfter=9,
             textColor=colors.HexColor("#123047"))
S_H2 = style("h2", fontSize=12, leading=16, alignment=0, spaceBefore=8, spaceAfter=6,
             textColor=colors.HexColor("#1d5c7a"))
S_BODY = style("body")
S_SMALL = style("small", fontSize=8.3, leading=11.2, spaceAfter=4)
S_TINY = style("tiny", fontSize=7.5, leading=9.6, spaceAfter=2)
S_CELL = style("cell", fontSize=7.4, leading=9.4, spaceAfter=0, alignment=0)
S_CELLB = style("cellb", fontSize=7.4, leading=9.4, spaceAfter=0, alignment=0,
                fontName="Helvetica-Bold", textColor=colors.white)
S_NOTE = style("note", fontSize=8.8, leading=12.5, textColor=colors.HexColor("#555555"))

def P(t, s=S_BODY):
    return Paragraph(esc(cite_text(t)), s)

def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#123047"))
    canvas.rect(0, A4[1] - 62*mm, A4[0], 62*mm, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 13)
    canvas.drawString(40*mm, A4[1] - 30*mm, "BOUNTIX RESEARCH REPORT")
    canvas.setFont("Helvetica", 9)
    canvas.drawString(40*mm, A4[1] - 39*mm, "Regulation and community impact, 2022-2025")
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(40*mm, 14*mm, "Junior-level plain-English research report. All figures attributed; estimates labelled.")
    canvas.restoreState()

def normal_page(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#c8d6de"))
    canvas.setLineWidth(0.5)
    canvas.line(38*mm, A4[1] - 17*mm, A4[0] - 38*mm, A4[1] - 17*mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#667785"))
    canvas.drawString(38*mm, A4[1] - 14*mm, "Short-term rental regulation and community impact | 20 markets, 2022-2025")
    canvas.drawRightString(A4[0] - 38*mm, 12*mm, "Page %d" % doc.page)
    canvas.drawString(38*mm, 12*mm, "Cited public sources; see Reference list")
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=38*mm, rightMargin=38*mm,
                      topMargin=23*mm, bottomMargin=20*mm,
                      title="Short-term rental regulatory frameworks and community-impact outcomes, 2022-2025",
                      author="Bountix research report", subject="Comparative regulatory research")
frame_cover = Frame(38*mm, 20*mm, A4[0]-76*mm, A4[1]-100*mm, id="cover")
frame_body = Frame(38*mm, 20*mm, A4[0]-76*mm, A4[1]-43*mm, id="body")
doc.addPageTemplates([PageTemplate(id="cover", frames=[frame_cover], onPage=cover_page),
                      PageTemplate(id="body", frames=[frame_body], onPage=normal_page)])

story = []
story.append(P("Short-term rental regulation and community-impact outcomes across 20 global markets, 2022-2025", S_TITLE))
story.append(P("A cited comparative research report", S_SUB))
story.append(Spacer(1, 10))
meta = [
 ["Scope", "20 named cities, 6 world regions, 2022-2025"],
 ["Method", "Public statutes, municipal reports and peer-reviewed studies; every figure attributed"],
 ["Source base", "%d named public sources listed at the end" % len(SOURCES)],
 ["Exclusion", "Jurisdictions under Chinese regulatory frameworks are outside scope"],
 ["Evidence rule", "Estimates and projections are labelled; industry-funded work is identified"],
]
t = Table([[P(a, S_CELLB if False else style("mc", fontSize=8.5, leading=11.5, fontName="Helvetica-Bold")), P(b, style("mv", fontSize=8.5, leading=11.5))] for a, b in meta],
          colWidths=[32*mm, 124*mm])
t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"),
                       ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#eaf1f5")),
                       ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#c8d6de")),
                       ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
                       ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
story.append(t)
story.append(Spacer(1, 12))
story.append(P("Contents", S_H1))
story.append(P("1. Executive summary (about 1,000 words) - three design choices most correlated with positive community indicators.", S_SMALL))
story.append(P("2. Scope, method and evidence limits.", S_SMALL))
story.append(P("3. Comparative policy matrix - caps, taxes, residency and fines in all 20 markets.", S_SMALL))
story.append(P("4. What the evidence says: cross-market findings.", S_SMALL))
story.append(P("5. Twenty jurisdiction profiles, each with country, city, instrument, enforcement body and published impact assessment.", S_SMALL))
story.append(P("6. Reference list - %d named public sources." % len(SOURCES), S_SMALL))
story.append(NextPageTemplate("body"))
story.append(PageBreak())

story.append(P("Executive summary", S_H1))
for para in EXEC:
    story.append(P(para))
story.append(PageBreak())

story.append(P("Scope, method and evidence limits", S_H1))
story.append(P("This report uses a structured reading method. For each of the twenty markets I looked for four things: the legal instrument in force during 2022-2025, the body that enforces it, a published assessment of effects, and the main numbers that assessment reports. I used statutes and municipal documents where available, then peer-reviewed articles, then clearly labelled industry or consultancy work. Where I could not find a published impact assessment, I say so rather than filling the gap with a general claim."))
story.append(P("Jurisdictions are identified by both country and city. Europe is represented by Barcelona, Paris, Amsterdam, Berlin, Lisbon and London. North America by New York City, Los Angeles, Toronto, Vancouver and Mexico City. Latin America by São Paulo, Buenos Aires and Bogotá. The Middle East by Dubai and Tel Aviv-Yafo. Sub-Saharan Africa by Cape Town and Nairobi. Oceania by Sydney and Auckland. Mainland China, Hong Kong and Macao are excluded, as the brief requires. No jurisdiction governed by Chinese regulatory frameworks appears in the matrix."))
story.append(P("Three evidence limits matter. First, counts and estimates are different. A city's register count is an administrative count; a counterfactual study's figure is a modelled estimate. Second, sources have viewpoints. City reports tend to count housing protected; platform-commissioned reports tend to find weak rent effects. Third, dates matter. Some rules cited here were draft or newly implemented in the period, notably Cape Town's by-law and Mexico City's registries. I flag those cases in the profiles."))
story.append(P("Citation markers such as " + c("toronto_update") + " point to the numbered reference list. Currency figures keep the currency of the source; no conversion is attempted."))
story.append(PageBreak())

# ---------------------------------------------------------------- matrix
story.append(P("Comparative policy matrix", S_H1))
story.append(P("The table records the rule most often discussed in the cited sources. “None found” means the reviewed sources did not document the instrument; it does not prove no rule exists. Fines are maximum or headline figures as stated by the source.", S_NOTE))
matrix_rows = [
 ("Barcelona, Spain", "PEUAT licence (2017)", "No citywide night cap", "Catalan tourist tax", "No general rule", "Licence withdrawal; fines"),
 ("Paris, France", "Decree 2017-678; Loi Le Meur 2024", "90 nights, primary home", "Tourist tax; business tax above cap", "Yes, primary home", "Up to EUR 100,000"),
 ("Amsterdam, Netherlands", "Municipal short-stay ordinance", "30 nights, entire home", "Tourist tax; income tax", "Owner must live there", "Reported EUR 1,500-18,000"),
 ("Berlin, Germany", "Zweckentfremdungsverbot-Gesetz", "Permit; up to 90 days", "Normal income tax", "Owner-occupier exception", "Administrative fines; court orders"),
 ("Lisbon, Portugal", "Law 62/2018; RMAL 2019", "No night cap", "Tourist tax; 2023 STR tax repealed 2024", "No general rule", "Fines; registration refusal"),
 ("London, United Kingdom", "GLC Act 1973 s.25 as amended 2015", "90 nights before permission", "Council tax; income tax", "No general rule", "Planning enforcement"),
 ("New York City, United States", "Local Law 18 of 2022", "Host present; no whole-home let", "Occupancy and sales taxes", "Permanent occupant required", "Fines; registration revocation"),
 ("Los Angeles, United States", "Home-Sharing Ordinance 2018", "Primary residence only", "Transient occupancy tax", "Primary residence required", "USD 500/day; higher available"),
 ("Toronto, Canada", "Municipal Code Ch. 547 + zoning", "180 nights a year", "MAT; CAD 375 fee; CAD 1.50/night", "Principal residence required", "CAD 1,000 ticket; court CAD 100,000"),
 ("Vancouver, Canada", "Licence and Zoning By-laws 2018", "Under 90 consecutive days", "Business licence fees", "Principal residence required", "CAD 3,000/day"),
 ("Mexico City, Mexico", "Tourism Law amendments 2024", "50% of year", "Host and platform registry", "No general rule found", "Non-renewal; penalties"),
 ("São Paulo, Brazil", "Zoning Law 18,081/2024; federal laws", "No specific cap", "ISS service tax", "No general rule", "Condominium and court action"),
 ("Buenos Aires, Argentina", "City Law 6.255/2020", "No annual cap stated", "Tax registration", "Host registers the unit", "700-1,000 fixed units"),
 ("Bogotá, Colombia", "Law 300/1996; Decree 2119/2018", "No adopted city cap found", "RNT registration; tax parity proposed", "No general rule", "Registry sanctions"),
 ("Dubai, United Arab Emirates", "Decree 41/2013; DET rules", "No night cap", "AED 10/15 per room per night", "No general rule", "AED 5,000 unlicensed; AED 20,000"),
 ("Tel Aviv-Yafo, Israel", "Planning, tax and business licence law", "Licence above 90 days", "Business income tax; VAT", "No general rule", "Daily fines; injunctions"),
 ("Cape Town, South Africa", "Rates Policy; draft by-law 2026", "183-day rates threshold", "Commercial rates proposal", "No general rule", "Fine or 6 months (draft)"),
 ("Nairobi, Kenya", "Tourism Act; TRA directive 2024", "No cap found", "Single Business Permit; income tax", "No general rule", "Fines; revocation"),
 ("Sydney, Australia", "NSW Housing SEPP; STRA Code", "180 nights, non-hosted", "Normal income tax", "Hosted stays exempt", "Exclusion register; council action"),
 ("Auckland, New Zealand", "Unitary Plan; council rating", "No cap; 28-night rates trigger", "Graduated business rates", "No general rule", "Planning enforcement"),
]
head = [P(x, S_CELLB) for x in ["City, country", "Instrument", "Cap rule", "Tax or levy", "Host residency", "Enforcement fines"]]
data = [head]
for row in matrix_rows:
    data.append([P(row[0], style("c0", fontSize=7.4, leading=9.2, fontName="Helvetica-Bold"))] +
                [P(x, S_CELL) for x in row[1:]])
mt = Table(data, colWidths=[30*mm, 34*mm, 29*mm, 30*mm, 26*mm, 27*mm], repeatRows=1)
mt.setStyle(TableStyle([
 ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1d5c7a")),
 ("VALIGN", (0,0), (-1,-1), "TOP"),
 ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#b8c9d4")),
 ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f2f6f8")]),
 ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
 ("TOPPADDING", (0,0), (-1,-1), 3.5), ("BOTTOMPADDING", (0,0), (-1,-1), 3.5)]))
story.append(mt)
story.append(Spacer(1, 8))
story.append(P("Matrix sources: " + c("barcelona_cities", "sardo", "ishf", "toronto_update", "toronto_fees", "vancouver_rr", "bc_act", "nyc_ose", "la_attorney", "mexico_garrigues", "saopaulo", "buenosaires_law", "bogota_idt", "dubai_det", "israel_law", "capetown_bylaw", "nsw_faq", "auckland_rates") + " See individual profiles for the remaining sources.", S_NOTE))
story.append(PageBreak())

story.append(P("What the evidence says across markets", S_H1))
story.append(P("Three patterns recur. First, enforcement is a separate policy choice from the law itself. Barcelona's researchers concluded that licensing did not constrain supply until inspection and platform data sharing began." + c("barcelona_cities") + " Berlin's borough study found many illegal flats identified but few returned to housing." + c("berlin_ifss") + " London's reports describe a cap that is hard to prove in court." + c("london_clf") + " Second, residency rules narrow the commercial market without banning occasional hosting. Toronto and Vancouver both pair residency with a night or day limit and both publish enforcement counts." + c("toronto_update", "vancouver_ph") + " Third, money follows measurement. Toronto's accommodation tax revenue rose while its register grew; Auckland changes rates once booking nights pass a threshold." + c("toronto_update", "auckland_rates")))
story.append(P("The counter-evidence is important. European Parliament material on Barcelona found no simple link between licensed short-term rental numbers and rent trends at district level." + c("muro") + " Oxford Economics, in a report commissioned by Airbnb, argued that Paris rents and purchase prices kept rising after 2017 restrictions and that short-term rentals were a small share of stock." + c("oxford_eu") + " Airbnb's Amsterdam analysis reported the same pattern." + c("airbnb_amsterdam") + " These sources do not show regulation is useless; they show that housing supply and affordability have other drivers. A junior reading should keep supply effects and rent effects in separate columns."))
story.append(P("Data infrastructure is now a policy instrument in its own right. Regulation (EU) 2024/1028 requires monthly activity data per unit, tied to registration numbers, addresses and listing URLs." + c("eu_reg") + " The Commission's impact assessment documentation records why registration procedures were chosen." + c("eu_ia") + " Cities outside the EU that lacked comparable data - São Paulo, Nairobi, Tel Aviv - could describe concerns but could not publish measured effects."))
story.append(PageBreak())

story.append(P("Policy timeline and comparison by design", S_H1))
for para in TIMELINE:
    story.append(P(para))
story.append(PageBreak())

# ---------------------------------------------------------------- profiles
story.append(P("Jurisdiction profiles", S_H1))
story.append(P("Each profile names the country and city, the regulatory instrument, the enforcement body and the published impact assessment found in the reviewed sources. Profile order follows the regional grouping in the scope section.", S_NOTE))
story.append(Spacer(1, 4))

for i, p in enumerate(PROFILES, 1):
    block = []
    block.append(P("%d. %s, %s" % (i, p["city"], p["country"]), S_H2))
    facts = [
        ["Region", p["region"]],
        ["Instrument", p["instrument"]],
        ["Enforcement body", p["body"]],
    ]
    ft = Table([[P(a, style("fk", fontSize=7.6, leading=10, fontName="Helvetica-Bold")), P(b, style("fv", fontSize=7.6, leading=10))] for a, b in facts],
               colWidths=[27*mm, 129*mm])
    ft.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"),
                            ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#eef4f7")),
                            ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#ccd9e1")),
                            ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
                            ("TOPPADDING", (0,0), (-1,-1), 2.5), ("BOTTOMPADDING", (0,0), (-1,-1), 2.5)]))
    block.append(ft)
    block.append(Spacer(1, 6))
    block.append(P("<b>Rules and enforcement in practice.</b> " + p["rules"], S_BODY))
    block.append(P("<b>Context and policy debate.</b> " + fix_extra(EXTRA[i-1], i-1), S_BODY))
    block.append(P("<b>Published impact assessment.</b> " + p["impact"], S_BODY))
    block.append(P("<b>Community-impact reading.</b> " + p["read"], S_BODY))
    block.append(P("<b>Sources for this profile:</b> " + c(*p["src"]), S_SMALL))
    block.append(Spacer(1, 9))
    story.append(KeepTogether(block[:3]))
    story.extend(block[3:])

story.append(PageBreak())

# ---------------------------------------------------------------- references
story.append(P("Reference list", S_H1))
story.append(P("Numbered sources cited in this report. All are public and named; access date for this report is 30 November 2026. Where a source is industry-funded or a news report, that is stated in the citation and in the relevant profile.", S_NOTE))
refs = []
for i, (_, cit, url) in enumerate(SOURCES, 1):
    refs.append([P("[%d]" % i, style("rn", fontSize=8, leading=10.5, fontName="Helvetica-Bold")),
                 P(cit + " " + url, style("ref", fontSize=8, leading=10.5))])
rt = Table(refs, colWidths=[12*mm, 144*mm])
rt.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"),
                        ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#dbe4e9")),
                        ("ROWBACKGROUNDS", (0,0), (-1,-1), [colors.white, colors.HexColor("#f5f8fa")]),
                        ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
                        ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)]))
story.append(rt)
story.append(Spacer(1, 10))
story.append(P("End of report. No submission was made to any external bounty platform.", S_NOTE))

# ---------------------------------------------------------------- checks
words = len(" ".join(EXEC).split())
assert 950 <= words <= 1080, "executive summary word count %d" % words
assert len(SOURCES) >= 30
assert len(PROFILES) == 20
assert len(set(p["city"] for p in PROFILES)) == 20

doc.build(story)
print("built", OUT, "exec_words", words, "sources", len(SOURCES), "profiles", len(PROFILES))
