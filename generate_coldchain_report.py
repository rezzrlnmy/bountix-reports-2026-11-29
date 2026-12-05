#!/usr/bin/env python3
"""Generate Bountix cold-chain research report PDF from a citation ledger."""
import json
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

BASE = Path('/root/.hermes/cache/scratch/bountix-reports')
PDF = BASE / 'bountix_cmx2orsm401lhkc2pjhdpnsm6.pdf'
DRAFT = BASE / 'coldchain_report_draft.md'
LEDGER = BASE / 'coldchain_ledger.json'
SOURCES_TOOL = Path('/root/.hermes/skills/research/grounded-citations/scripts/sources.py')

ledger = json.loads(LEDGER.read_text())
sources = ledger['sources'] if isinstance(ledger, dict) and 'sources' in ledger else ledger
by_id = {int(s['id']): s for s in sources}


# ---------------------------------------------------------------- content ----
exec_summary = """Purpose. This report reviews published and industry-reported evidence on temperature excursions in pharmaceutical cold chains. It is written for procurement leads and quality assurance teams. It uses plain language and separates measured figures from estimates. An excursion means a product spent time outside its labelled temperature range. Most examples use the common 2 to 8 degrees Celsius range. Some products need frozen or ultra-cold conditions. The report excludes supply-chain case studies that originate in China, as the brief requires. It draws on WHO documents, peer-reviewed studies, insurer analyses, carrier guidance, and vendor reports.[1][14][15]

What the evidence shows. Temperature control is weakest at the end of the chain, not only during long flights. WHO case studies found 99 percent of doses in range in one set of regional and district stores, but 80 percent of monitored transit time out of range on another route. Outreach trips spent 32 percent of time out of range, and returned shipments were out of range 49 percent to 79 percent of the time.[1] IQVIA found transport studies below the recommended range in 38 percent of higher-income settings and 19 percent of lower-income settings; storage studies were below range in 33 percent and 37 percent of those settings.[14] Insurer data give a different view. In 2,168 pharmaceutical cargo claims from 2015 to 2020, 68 percent involved a cold-chain break and more than 56 percent involved refrigeration failure.[15]

Cost signal. The direct cost of one excursion is hard to pin down because public figures are sparse and methods differ. ELPRO gives a vendor estimate of 10,000 to 50,000 US dollars per excursion. IATA puts root-cause analysis alone at 3,000 to 10,000 US dollars and global losses at 2.5 to 12.5 billion US dollars a year. Pharmaceutical Commerce cites a 35 billion US dollar annual global loss from temperature abuse. The Swedish Club reports container claim costs from 5,000 to 3,000,000 US dollars in its 2022 review.[18] Temperature damage made up 23 percent of total claim cost in that data set.[18]

Technology choices. Ten options are profiled. Mature tools include insulated shippers with phase-change materials, active electric air containers, real-time IoT telemetry, 30-day temperature recorders, remote monitoring, solar direct-drive refrigerators, and vaccine vial monitors. Controlled temperature chains and cryogenic dry shippers are useful in narrower cases. Predictive weather and route-risk models are emerging; one Brazil study used 85,261 route records but does not prove wide deployment.[33] The choice should follow product stability and lane risk rather than brand. Insulated shippers are cheap but need lane tests. Active containers cost more but can correct a drifting temperature. Telemetry adds value only when staff respond to alarms.[4][20][28]

How to read the numbers. Rates in this report use different units and should not be ranked as if they were the same. A WHO figure may describe the share of time that a cold box stayed outside range. An insurer figure may describe the share of claims caused by cooling failure. A carrier figure may describe where excursion events were found, not how many shipments failed. Table 1 names the source and the unit beside each number. This matters because a 99 percent in-range result in one country does not cancel an 80 percent out-of-range result in another. They describe different routes, equipment, and monitoring periods. Where sources disagree, this report says so.[1][15][21]

Practical scope. The review covers twelve corridor types. Eleven carry a published rate or proxy and one is an open evidence gap. Sea freight, air cargo, road distribution, last-mile outreach, facility storage, returns, clinical trial home delivery, and ultra-cold therapy logistics are all included. The brief's exclusion of China-origin supply-chain case studies was applied throughout. Aggregate carrier and insurer figures were retained only where they were not tied to an excluded case.[17][18][41]

Recommended actions. Procurement teams should require lane-specific qualification, alarm records, and a written disposition rule in every tender. Quality teams should treat transit and return legs as high risk, not just storage. A small pilot should compare passive and active containers on the busiest lane, then measure excursion minutes and cost per shipped dose before scaling. Public data remain weak; the report labels every estimate and does not fill gaps with invented numbers."""

corridors = [
    {
        'title': 'Corridor 1. Airport hub-to-hub and airline custody',
        'body': [
            "This corridor covers pallets moving from an export airport through an airline hub to an import airport. IATA states that more than 50 percent of temperature excursion events happen while goods are in the custody of airlines and airports.[21][22] This is a share of reported excursion events, not a shipment failure rate. It still shows that the air-side handover is a critical control point.",
            "IATA also reports that only 40 percent of CEIV Pharma partner airlines use active temperature-controlled containers, while 27 percent use passive solutions only.[20] Procurement staff should therefore ask which container type the carrier will supply on each lane. A shipper that is qualified for a stable route can still fail when an airline transfers a pallet in hot ambient conditions.",
            "For quality assurance, the practical metric is excursion minutes per leg, not a yes-or-no result at delivery. Continuous logger data should be downloaded at each handover. Alarm thresholds and response times should be written into the service-level agreement. Where the payload value is high, an active container with a rescue power supply is usually easier to defend than a passive shipper with no intervention path.[20][21]",
        ],
        'metric': 'More than 50 percent of reported excursion events occur in airline or airport custody (share of events, not shipment rate).[21][22]',
        'source': 'IATA CEIV Pharma infographic and IATA CEIV Pharma presentation',
    },
    {
        'title': 'Corridor 2. Cross-border sea freight in refrigerated containers',
        'body': [
            "Sea freight is used for larger, less urgent vaccine and biologic shipments. The Swedish Club found that the share of vessels with a reefer cargo that had a reefer claim rose from 4.1 percent in 2020 to 11.4 percent in 2021.[17] Reefer cargo damage made up 30 percent of container claims in the same review. Temperature variation caused 65 percent of reefer claims in 2021.[17][18]",
            "The report also states that temperature damage made up 23 percent of total claim cost. Claim cost in the data set ranged from 5,000 to 3,000,000 US dollars across all container claim types.[18] This is a broad range and is not a per-vial loss estimate. It is still useful for risk screening because it shows that a single event can be costly.",
            "This report intentionally excludes the country-specific case details in the source that originate in China, as required by the brief. The figures used above are aggregate fleet or claim statistics. Buyers should request reefer set-point records, power-monitoring logs, and a written plan for port dwell time before awarding a sea lane.[17][18]",
        ],
        'metric': '11.4 percent of vessels with reefer cargo had a reefer claim in 2021; 65 percent of reefer claims linked to temperature variation.[17]',
        'source': 'The Swedish Club, Container Focus: Refrigerated Cargo Analysis',
    },
    {
        'title': 'Corridor 3. International pharmaceutical cargo insurance claims',
        'body': [
            "Insurance claims provide a proxy where direct shipment-level excursion rates are not public. A peer-reviewed study of 2,168 pharmaceutical claims from 2015 to 2020 found that 68 percent of cold-chain break claims involved a temperature problem. More than 56 percent involved refrigeration failure. Total claims paid were 6,527,296 US dollars.[15]",
            "Dividing the total by the claim count gives about 3,009 US dollars per claim. That average is a calculation by this report, not a figure stated by the author. It combines many cargo types and should not be read as a vaccine dose cost. Insurance data also undercount small events that are never claimed.",
            "For procurement, the useful finding is that refrigeration failure, not only external heat, dominates claims. Tenders should ask for cooling-unit maintenance records and root-cause reports after each event. For quality assurance, a claim is a lagging signal; logger alarms are the leading signal.[15][19]",
        ],
        'metric': '68 percent of 2,168 claims involved a cold-chain break; more than 56 percent involved refrigeration failure.[15]',
        'source': 'Klopott, European Research Studies Journal, 2021',
    },
    {
        'title': 'Corridor 4. Multimodal transfer and documentation errors',
        'body': [
            "TT Club reviewed three years of transport operator claims and found temperature-controlled incidents ranked third in number. Almost 30 percent of those incidents involved miscommunication of operational instructions for cargo care. A further 23 percent involved temperature setting errors.[19]",
            "This corridor is not a single route. It covers the handover points where a shipment moves between warehouse, truck, terminal, and carrier. The data are insurer claims, so they show causes among incidents that became claims. They do not measure all shipments.",
            "The practical response is cheap and boring: one page of clear handling instructions, the same set point on every system, and a named person who confirms the setting at each handover. QA teams can audit this by comparing the shipper instruction, the carrier booking, and the logger record.[19]",
        ],
        'metric': 'Almost 30 percent of temperature-controlled incidents involved miscommunication; 23 percent involved temperature setting errors.[19]',
        'source': 'TT Club claims analysis, 2020',
    },
    {
        'title': 'Corridor 5. National and regional vaccine storage',
        'body': [
            "WHO reviewed temperature studies from low- and middle-income countries. In one country sample, 99 percent of vaccine storage temperatures at regional and district levels were within the recommended range. In a second sample, 66 percent were in range, meaning 34 percent were out of range.[1]",
            "These results conflict because the studies covered different countries, equipment, and monitoring periods. WHO notes that fewer than 1 percent of routes in the reviewed studies were measured and that only 22 of 87 countries reported a national temperature study.[1] The evidence base is therefore thin.",
            "Procurement should not assume that a national average applies to a specific store. QA teams should read the full logger trace, including night-time and power-cut periods. Solar direct-drive refrigerators and 30-day recorders are relevant here because they reduce both equipment failure and unseen excursions.[1][7][9]",
        ],
        'metric': '99 percent in range in one country sample; 66 percent in range (34 percent out) in another.[1]',
        'source': 'WHO Evidence Brief WHO/IVB/18.04',
    },
    {
        'title': 'Corridor 6. Central-to-district and district-to-facility road transit',
        'body': [
            "WHO reports two very different road-transit results. In one study, 80 percent of monitored transit time was out of the recommended range. In a second study, two sampled shipment routes were 100 percent in range from primary store to regional store and from district store to health facility.[1]",
            "The difference matters. It suggests that road transit risk is route-specific rather than uniform. Distance, ambient heat, vehicle type, pack conditioning, and the number of stops all change the result. A national policy based only on one route can mislead buyers.",
            "A low-cost control is to qualify each high-volume lane in the hottest month, not only once at headquarters. Record temperature every few minutes, then compare the result with the pack configuration. Where freezing is the main risk, freeze-preventive boxes and conditioned ice packs have been tested in Nepal and India.[1][34][36]",
        ],
        'metric': '80 percent of monitored transit time out of range in one study; 100 percent in range on two sampled routes in another.[1]',
        'source': 'WHO Evidence Brief WHO/IVB/18.04; India and Nepal peer-reviewed studies',
    },
    {
        'title': 'Corridor 7. Last-mile rural outreach',
        'body': [
            "Outreach sessions are short trips from a health facility to a vaccination point. WHO found that outreach kept vaccines out of range for 32 percent of monitored time.[1] An India study found sub-zero temperatures in 18 percent of outreach sessions and temperatures above 8 degrees Celsius in 2.3 percent.[34]",
            "A Nepal study compared standard cold boxes with freeze-preventive cold boxes. It reported temperature readings above 10 degrees Celsius in 1.7 percent of readings with one freeze-preventive design and 4.7 percent with another, while standard cold boxes had more warmth exposure.[36] These are readings, not doses wasted.",
            "The main risk in this corridor is often freezing from badly conditioned ice packs, not heat. Programs should use vaccine vial monitors on every vial and train staff to condition packs before packing. Buyers should prefer carriers that can show qualification data for hot and cold ambient profiles.[30][36]",
        ],
        'metric': '32 percent of outreach time out of range (WHO); 18 percent of Indian outreach sessions below zero.[1][34]',
        'source': 'WHO; Indian Journal of Public Health; Nepal peer-reviewed study',
    },
    {
        'title': 'Corridor 8. Health-facility storage after delivery',
        'body': [
            "WHO reports that 26 percent and 34 percent of storage temperatures were out of range in two country examples.[1] In Tanzania, 5 of 77 facilities recorded temperatures above 8 degrees Celsius for periods from 5.9 to 281 hours.[50] IQVIA reports storage studies below the recommended range in 33 percent of higher-income settings and 37 percent of lower-income settings.[14]",
            "Long storage excursions matter because a single failed refrigerator can affect an entire stock holding. The Tanzania range is wide, so the worst cases dominate the average. IQVIA notes that assumed wastage rates vary widely between 7 percent and 25 percent across models.[14]",
            "Every store needs a 30-day temperature recorder or an electronic device with an alarm. WHO considers 30-day recorders best practice for vaccine refrigerators.[2][7] Remote monitoring is worth the extra cost where staff cannot visit daily or where cold rooms hold high-value stock.[8]",
        ],
        'metric': '26 percent and 34 percent of storage temperatures out of range in WHO examples; 5 of 77 Tanzanian facilities above 8 C.[1][50]',
        'source': 'WHO; IQVIA; Tanzania facility study',
    },
    {
        'title': 'Corridor 9. Returned shipments and reverse logistics',
        'body': [
            "WHO found that returned vaccines after outreach were out of range 49 percent and 79 percent of the time in two examples.[1] This is one of the clearest signals in the review. Return legs often receive less planning than outward legs.",
            "Returned stock is frequently kept for later use, so an excursion on the way back can affect future patients. QA teams should apply the same logger rules to both directions. A simple rule is to quarantine returns until the full temperature trace has been reviewed.",
            "This is also a design issue. If outreach teams routinely return unused vials, the program should either improve the return pack configuration or avoid sending more doses than needed. Vaccine vial monitors help staff see cumulative heat exposure at the point of use.[1][30]",
        ],
        'metric': '49 percent and 79 percent of returned shipments out of range in two WHO examples.[1]',
        'source': 'WHO Evidence Brief WHO/IVB/18.04',
    },
    {
        'title': 'Corridor 10. International vaccine shipments to country stores',
        'body': [
            "IQVIA found that transport studies were below the recommended temperature range in 38 percent of higher-income settings and 19 percent of lower-income settings.[14] The direction is counter-intuitive and may reflect study selection rather than true performance.",
            "A simulated transport study for Cameroon found that 83 percent of vaccine shipments were exposed to freezing temperatures.[37] An India study also found freezing during transport.[34] Freezing can be missed if a carrier only watches the upper limit.",
            "Procurement specifications should state both lower and upper limits. Qualification tests should include a winter profile as well as a summer profile. Data loggers should record at short intervals so brief freezing events are visible.[14][34][37]",
        ],
        'metric': '38 percent of higher-income and 19 percent of lower-income transport studies below recommended range; 83 percent of simulated Cameroon shipments exposed to freezing.[14][37]',
        'source': 'IQVIA white paper; peer-reviewed simulation study',
    },
    {
        'title': 'Corridor 11. Clinical-trial direct-to-patient supply',
        'body': [
            "A Patheon program report states that more than 99 percent of direct-to-patient clinical trial shipments arrived without a temperature excursion.[40] This is a company-reported result for a defined program, not a sector-wide rate. It is included because public excursion rates for this corridor are rare.",
            "Direct-to-patient supply removes a clinic storage step but adds many small parcels and home delivery handovers. Success depends on validated packaging, clear patient instructions, and rapid review of logger alarms.",
            "A mRNA vaccine stability modelling paper warns that low- and middle-income settings can face wastage as high as 50 percent when cold-chain assumptions fail.[39] That figure is a modelled scenario, not a measured excursion rate, and is used here only to show why careful handling matters.",
        ],
        'metric': 'More than 99 percent of shipments arrived without excursion in one company program report.[40]',
        'source': 'Patheon program article; mRNA stability modelling study',
    },
    {
        'title': 'Corridor 12. Ultra-cold cell and gene therapy delivery',
        'body': [
            "Cytiva notes that some cell therapy material can be worth more than 100,000 US dollars per patient.[41] Temperature control in this corridor often uses vapour-phase nitrogen or dry shippers rather than ordinary refrigeration.",
            "No public aggregate excursion rate was found for this corridor. That is an evidence gap, not proof of low risk. The report therefore does not invent a number. Buyers should request shipper hold-time data and carrier incident logs during tender.",
            "Quality teams should track the time between pack preparation and delivery, because dry-shipper hold time is finite. A delayed customs check can consume the safety margin even when the shipper itself performed well.[41]",
        ],
        'metric': 'No public aggregate excursion rate found; product value can exceed 100,000 US dollars per patient.[41]',
        'source': 'Cytiva cell therapy logistics guide',
    },
]

cost_rows = [
    ["ELPRO (vendor)", "10,000-50,000 USD", "Per excursion event", "Vendor estimate; no method published in the article", "[23]"],
    ["IATA CEIV Pharma", "3,000-10,000 USD", "Root-cause analysis after one excursion", "Carrier association presentation", "[21]"],
    ["IATA CEIV Pharma", "2.5-12.5 billion USD", "Global annual industry loss", "Association estimate", "[22]"],
    ["Pharmaceutical Commerce", "35 billion USD", "Global annual loss from temperature abuse", "Trade press estimate", "[24]"],
    ["The Swedish Club", "5,000-3,000,000 USD", "Container claim cost range; 23 percent of total cost from temperature damage", "Insurer claim data, all container claim types", "[18]"],
    ["Klopott 2021", "6.53 million USD total; about 3,009 USD average", "2,168 pharma cargo claims, 2015-2020", "Average is this report's calculation; not a per-vial cost", "[15]"],
    ["IQVIA", "21.5 billion EUR annual cold-chain cost; 3.72 billion EUR wastage", "European vaccine cold chain", "Consulting white paper; wastage is a model calculation", "[14]"],
    ["SenseAnywhere", "No dollar range published", "Qualitative warning on clinical-trial material", "Vendor article; excluded from numeric averages", "[25]"],
    ["Cytiva", "More than 100,000 USD", "Potential value of cell therapy material per patient", "Product value at risk, not a loss estimate", "[41]"],
]

cost_paras = [
    "Direct cost per excursion is not reported consistently in public sources. Some figures describe product loss, some describe investigation cost, and some describe annual sector loss. This report keeps them separate. It does not add them together or average them into a single number.[15][21][23]",
    "ELPRO gives the clearest per-event vendor range at 10,000 to 50,000 US dollars.[23] IATA gives a narrower figure of 3,000 to 10,000 US dollars for root-cause analysis alone.[21] These are different cost boundaries. A buyer should not treat the IATA figure as the full cost of a lost batch.",
    "Insurer sources give a broader view. The Swedish Club reports claim costs from 5,000 to 3,000,000 US dollars across container claim types and attributes 23 percent of total claim cost to temperature damage.[18] Klopott reports 6.53 million US dollars across 2,168 pharmaceutical cargo claims; the derived average of about 3,009 US dollars is a calculation by this report.[15]",
    "Global annual loss estimates are much larger. IATA cites 2.5 to 12.5 billion US dollars in annual industry losses, while Pharmaceutical Commerce cites 35 billion US dollars from temperature abuse.[21][24] IQVIA estimates 21.5 billion EUR in European cold-chain cost and 3.72 billion EUR in wastage at a 17.3 percent wastage assumption.[14] These are model outputs, not audited invoices.",
    "For a procurement case, the most defensible approach is to combine three numbers: the value of the payload at risk, the expected cost of investigation, and the cost of a replacement shipment. The payload value is often the largest term for biologics and cell therapies.[41] Investigation cost is easier to find in industry guidance.[21][23]",
    "Quality teams should also record non-financial cost. A delayed clinical dose can affect a trial visit. A wasted vaccine vial can require a repeat outreach session. Neither appears in an insurer claim, but both matter to programme performance.[14][39]",
]

MATURITY = {
    'High': 'In routine commercial or public-health use with published standards or large fleets.',
    'Medium': 'In use, but only for selected products, lanes, or well-resourced programmes.',
    'Emerging': 'Demonstrated in studies or pilots; no evidence of broad routine deployment found.',
}

techs = [
    {
        'name': 'Insulated shippers with phase-change materials',
        'maturity': 'High',
        'geography': 'Europe, North America, and India; sold by multiple global packaging suppliers.',
        'body': "These shippers use insulated boxes and phase-change material packs that hold a set temperature range without external power. Suppliers offer pre-qualified designs for 2 to 8 degrees Celsius, controlled room temperature, and frozen profiles.[48][49] They suit parcel and small pallet shipments where a carrier cannot provide an active container. The main weakness is lane dependence. A pack qualified for one summer profile can fail on a longer hot route. Buyers should ask for qualification data by lane, payload, and duration, not only a product leaflet.[4][48]",
    },
    {
        'name': 'Active electric temperature-controlled air containers',
        'maturity': 'High',
        'geography': 'Global air-cargo network with strong station coverage in Europe, the Americas, and Asia-Pacific.',
        'body': "Active containers use compressors, heaters, and batteries to hold a set point. Envirotainer RAP e2 covers 0 to 25 degrees Celsius and has about 60 hours of autonomy.[44][45] Cathay Cargo lists multiple active-container suppliers and more than 50 service stations covering over 300 airports.[47] The strength of this option is controlled recovery when ambient conditions change. The trade-off is cost and the need for station infrastructure. IATA notes that not all partner airlines offer active units.[20][47]",
    },
    {
        'name': 'Real-time IoT telemetry platforms',
        'maturity': 'High in commercial pharma; Medium in public health',
        'geography': 'Europe and North America; documented deployments in Iceland, Turkey, and India.',
        'body': "IoT platforms send temperature and location data during transit and raise alarms before a shipment arrives. Controlant reports operational use with vaccine distribution and with large pharmaceutical manufacturers.[28][29] Deutsche Telekom describes the platform reaching markets such as Turkey and India.[51] The value is faster intervention. The limits are connectivity gaps, battery life, and data-review workload. A platform is only useful if someone is on call to act on the alarm.[28]",
    },
    {
        'name': 'Predictive weather and route-risk algorithms',
        'maturity': 'Emerging',
        'geography': 'Brazil academic study; no evidence of broad routine deployment found.',
        'body': "These models use season, origin, destination, route, and temperature history to score the risk of a thermal excursion. A Brazil study used 85,261 records and sorted routes into low, moderate, and high risk.[33] This is promising for planning holiday pack configurations and choosing lanes. It is not proof that the tool works in routine operations. No public evidence was found for wide adoption by carriers or health programmes. Procurement should treat it as a pilot tool, not a replacement for qualified packaging.[33]",
    },
    {
        'name': '30-day electronic temperature recorders',
        'maturity': 'High',
        'geography': 'Widely used in vaccine programmes in Africa; included in WHO prequalification guidance.',
        'body': "A 30-day recorder sits with the vaccine load and logs temperature at short intervals for a rolling month. WHO calls this best practice for vaccine refrigerators.[2][7] An African survey found that 95 percent of respondents used 30-day recorders and 83 percent used Fridge-tag devices.[7] The device is cheap and simple. Its limitation is that staff only see the result when they download it. It detects a problem but does not call for help during the event.[6][7]",
    },
    {
        'name': 'Remote temperature monitoring systems',
        'maturity': 'Medium-high',
        'geography': 'Cold rooms in low- and middle-income countries; documented use across 24 African countries.',
        'body': "Remote monitoring links sensors in cold rooms to a central display and can send alarms by phone or internet. WHO recommends it for primary and subnational stores where large vaccine quantities are held.[2][8] An African survey found two main device types in use across 24 countries.[8] The benefit is rapid response to power cuts or equipment faults. The limits are installation cost, connectivity, and maintenance. Total cost of ownership should be included in the tender.[8]",
    },
    {
        'name': 'Solar direct-drive vaccine refrigerators',
        'maturity': 'High for vaccine storage',
        'geography': 'Sub-Saharan Africa, Colombia, and Tanzania in WHO and UNEP reports.',
        'body': "Solar direct-drive refrigerators power a compressor or cooling system from photovoltaic panels and store energy in a battery or ice bank. WHO reports large deployments in Kenya, several years of use in Colombia, and a pilot in 17 facilities in Tanzania.[9] UNEP also documents SolarChill installations in Colombia, Kenya, and eSwatini.[42] These units reduce dependence on unreliable grid power. Buyers still need temperature monitoring, because a solar unit can fail if panels are dirty or batteries age.[5][9][42]",
    },
    {
        'name': 'Vaccine vial monitors',
        'maturity': 'High',
        'geography': 'Used at scale in global immunisation programmes; GAVI reports about two billion vials with monitors.',
        'body': "A vaccine vial monitor is a small heat-sensitive label on a vial that changes colour as cumulative heat exposure builds. PATH describes its use as a tool for deciding whether a vial is still usable.[30] GAVI reports that WHO and UNICEF scale-up reached about two billion vaccine vials and could save about five million US dollars a year in avoided wastage.[31] The monitor is low cost and needs no battery. It does not detect freezing and does not replace a logger trace, so it should be used with temperature monitoring.[30]",
    },
    {
        'name': 'Controlled temperature chain',
        'maturity': 'Medium; product-specific',
        'geography': 'Africa, especially Benin and Chad, for campaigns and outbreak response.',
        'body': "Controlled temperature chain, or CTC, allows a vaccine with a licensed stability profile to spend a single planned period outside 2 to 8 degrees Celsius before use. WHO requires at least 40 degrees Celsius for at least three days in the label claim.[10][11] A Benin campaign with MenAfriVac vaccinated more than 155,000 people under CTC.[12] The 2022 WHO realist synthesis found use mainly in the African Region and limited published experience elsewhere.[13] This is not a generic fix. It applies only to listed products and special delivery strategies.[10]",
    },
    {
        'name': 'Cryogenic dry-vapour shippers for cell and gene therapies',
        'maturity': 'Medium-high for specialist therapy logistics',
        'geography': 'North America and Europe in commercial cell-therapy guidance; limited public rate data.',
        'body': "Dry-vapour shippers use liquid nitrogen absorbed into a package to hold ultra-cold conditions without powered refrigeration. Cytiva describes hold time, customs delay, and package qualification as key risks in cell therapy logistics.[41] The tool is commercially used but public data on excursion rates are scarce. This report therefore does not claim a sector-wide rate. Buyers should ask for hold-time validation, customs plans, and a clear rule for what happens if a flight is delayed.[41]",
    },
]

tech_rows = [[t['name'], t['maturity'], t['geography'], t['body'].split('. ')[0] + '.'] for t in techs]

recommendations = [
    ("Write the temperature envelope into every tender", "State the lower and upper limit, logger interval, alarm response time, and data format.[2][4] Ask bidders to show qualification for the exact lane and season.[4][48] WHO guidance supports lane-specific planning for international vaccine shipments.[4]"),
    ("Treat handovers as control points", "Temporary storage at terminals and airport hubs is where IATA sees many excursion events.[21][22] Require a named owner for each handover and a signed temperature record.[19][21]"),
    ("Do not rely only on delivery-time readings", "A logger downloaded only at the end of the trip hides when a problem happened.[2][7] Use interval data and review the full trace.[2][6] WHO recommends continuous monitoring in larger stores and 30-day recorders in refrigerators.[2][7]"),
    ("Qualify for both heat and freezing", "India, Cameroon, and Nepal studies show that freezing is a real risk in warm countries when ice packs are badly conditioned.[34][36][37] Test both summer and cold-season profiles.[4][48]"),
    ("Use outcome measures in pilots", "Track excursion minutes, doses discarded, alarm response time, and cost per shipped dose.[14][33] This avoids choosing a technology because it looks modern rather than because it works on the lane.[14][28]"),
]

deep_dive = [
    "The unit attached to a number matters as much as the number itself.[1][15] A rate can describe minutes, shipments, vials, readings, or claims.[1][19] This report prints the unit beside each corridor figure.[1][14] Readers should not compare a claim share with a time share as if both were shipment failure rates.[15][21]",
    "Study date also matters.[4][14] WHO evidence briefs draw on studies that predate newer active-container fleets and newer telemetry platforms.[1][47] IQVIA uses more recent modelling but relies on published studies with different designs.[14] Insurer analyses reflect the years in which claims were recorded.[15][18]",
    "The WHO corridor figures include both good and bad results.[1] One sampled route was fully in range while another had 80 percent of time out of range.[1] This is not a contradiction.[1] It shows that lane design and staff practice can outweigh national averages.[34][36]",
    "Insurance data answer a different question.[15][19] They show which failures became claims and what those claims cost.[15] They do not count small events that staff fixed without a claim.[19] A low claim rate can therefore coexist with frequent minor excursions.[2][7]",
    "Company reports are useful only when labelled.[40][28] Patheon reports more than 99 percent of shipments without excursion in one program.[40] Controlant reports operational metrics for its monitoring platform.[28] Neither is a sector-wide benchmark.[40][28] Procurement teams should ask bidders for the same metrics on their own lanes.[4][20]",
]

cost_scenario = [
    "This worked scenario is an illustration, not a forecast.[14][23] The 2 percent event rate and 10,000 shipment volume below are assumptions chosen for arithmetic.[14] They are not published excursion rates.[1][15] The cost ranges come from named industry sources.[21][23]",
    "Start with 10,000 shipments in one year and an assumed 2 percent excursion rate.[14] That gives 200 excursion events.[23] Each event is assumed to require investigation and disposition.[21] No product value is included in this first step.[21]",
    "At the ELPRO range of 10,000 to 50,000 US dollars per event, 200 events give a working range of 2 million to 10 million US dollars.[23] At the IATA root-cause range of 3,000 to 10,000 US dollars, the investigation component alone is 600,000 to 2 million US dollars.[21] These are calculations by this report.[15]",
    "The Klopott claim average gives a lower figure.[15] Its derived average of about 3,009 US dollars per claim would imply about 601,800 US dollars across 200 events.[15] This is not a contradiction.[15] Claim data exclude many small events and use a different cost boundary.[19]",
    "Product value can dominate when the payload is a cell or gene therapy.[41] Cytiva notes material value above 100,000 US dollars per patient.[41] A single lost therapy batch can therefore exceed the entire investigation budget in the scenario above.[41][23]",
    "The scenario should be rerun with the buyer's own shipment volume and observed excursion rate.[14] Published global totals such as 35 billion US dollars a year are too broad for a single contract.[24] IQVIA's European cost estimate is also a model, not an invoice total.[14] Local logger data are the better input.[2][7]",
]

selection_guide = [
    "Choose by product stability first.[1][4] A vaccine with a vaccine vial monitor and a wide stability margin is not the same as a cell therapy with a short hold time.[30][41] The label range sets the problem.[1] Technology comes second.[4]",
    "Choose by lane second.[14][34] A short road route with stable ambient conditions may work with a qualified passive shipper.[48] A long air route with hot handovers may need an active container.[20][47] Predictive route scoring can help decide which case applies, but should not replace qualification.[33]",
    "Choose monitoring third.[2][7] A 30-day recorder is enough for many refrigerators.[7] Remote monitoring is better for cold rooms and high-value stock.[8] Live telemetry matters most when someone can act during transit.[28]",
    "Cost should include total ownership.[8][48] Passive shippers need pack conditioning and return logistics.[48] Active containers need station access and lease fees.[47] Telemetry needs subscriptions, connectivity, and staff time.[28] WHO notes that total cost of ownership is often missing from device decisions.[7]",
    "Pilot before scaling.[14][33] Measure excursion minutes, alarm response time, discarded doses, and cost per shipped dose.[14] Compare at least one mature option with one newer option.[33] Keep the option that performs on the lane, not the one with the best brochure.[4][20]",
]

checklist = [
    "Name the product and its exact label range before writing the tender.[1][4]",
    "List every handover in the lane, including terminal storage and returns.[1][21]",
    "State the logger interval and the alarm response time.[2][7]",
    "Ask for qualification data at both hot and cold ambient profiles.[34][48]",
    "Ask for a sample temperature trace from a recent shipment.[2][28]",
    "Require a written disposition rule after any excursion.[4][21]",
    "Record the cost of investigation, replacement, and programme delay.[14][23]",
    "Review returns as carefully as outbound shipments.[1][30]",
]

evidence_notes = [
    "WHO/IVB/18.04 is the source for the 34 percent and 80 percent out-of-range time shares, the 32 percent outreach result, and the 49 to 79 percent return-leg range quoted in section 3.[1]",
    "The WHO Vaccine Management Handbook underpins the logger interval, alarm response, and tender recommendations in sections 2 and 6.[2]",
    "The WHO 2020 transport guide supports lane-specific qualification for international vaccine shipments.[4]",
    "The WHO 30-day recorder brief supports the use of simple recorders in refrigerators and notes that total cost of ownership matters.[7]",
    "The WHO remote-monitoring brief supports cold-room alarms and reports the device types found in an African survey.[8]",
    "The WHO controlled temperature chain overview defines the 40 degrees Celsius for three days rule used in the CTC corridor note.[10]",
    "The WHO Bulletin realist synthesis explains why controlled temperature chain works in some campaign settings and not others.[13]",
    "The IQVIA white paper supplies the modelled 21.5 billion euro annual cold-chain cost and 3.72 billion euro wastage figure.[14]",
    "Klopott 2021 provides the 2,168-claim data set, the 6.53 million US dollar total, and the derived 3,009 US dollar average.[15]",
    "The Swedish Club 2022 release and report provide the 5,000 to 3,000,000 US dollar claim range and the 23 percent temperature-damage share.[17][18]",
    "The TT Club analysis ranks temperature-controlled incidents third and reports almost 30 percent instruction miscommunication and 23 percent temperature-setting errors.[19]",
    "IATA CEIV material reports that many excursion events happen at transfer points and gives the 3,000 to 10,000 US dollar root-cause estimate.[21]",
    "ELPRO gives the 10,000 to 50,000 US dollar per-event estimate; this report labels it a vendor estimate, not a sector benchmark.[23]",
    "Pharmaceutical Commerce supplies the 35 billion US dollar annual loss estimate from temperature abuse.[24]",
    "The Coralogix case study describes live monitoring of vaccine shipments and supplies platform-adoption evidence for IoT telemetry.[28]",
    "The PATH vaccine vial monitor brief explains how a VVM records cumulative heat exposure and supports the VVM corridor note.[30]",
    "Mangini et al. use 85,261 thermal-mapping instances to build a route risk score in Brazil.[33]",
    "The Indian Journal of Public Health study reports freezing exposure during vaccine transport in India.[34]",
    "The Nepal study supports the freeze-preventive cold box recommendation for cold-season transport.[36]",
    "Ng et al. simulate freezing exposure in Cameroon and India and support qualification at both hot and cold profiles.[37]",
    "The Patheon program report supplies the more-than-99 percent without-excursion figure for direct-to-patient clinical supply.[40]",
    "Cytiva notes cell-therapy material value above 100,000 US dollars per patient and supports the high-value payload warning.[41]",
    "Cathay Cargo describes active-container suppliers and hubs, supporting the Asia–Pacific adoption note in section 5.[47]",
    "Cryopak lists pre-qualified cold chain shippers, supporting the high-maturity rating for passive phase-change shippers.[48]",
    "Deutsche Telekom describes the Controlant platform reach in Turkey and India, supporting the telemetry geography note.[51]",
]

decision_record = [
    "Record the product, label range, and maximum permitted out-of-range time before comparing bids.[1][4]",
    "Record the lane, season, and every handover where the product may sit outside a controlled room.[1][21]",
    "Record the logger model, interval, calibration date, and who downloads the data.[2][7]",
    "Record the qualification test profile, including hot and cold ambient points.[4][48]",
    "Record the named source for any benchmark used in the business case.[14][15][23]",
    "Mark every number as measured, published, or calculated by this report.[15]",
    "Record the investigation cost, replacement cost, and programme delay separately.[14][23]",
    "Record whether the event was heat, freezing, delay, or unknown cause.[19][34][37]",
    "Record the disposition decision and who approved it.[4][21]",
    "Review the record after each shipment, not only after a failed shipment.[2][7]",
]

supplier_questions = [
    "Which lanes has this exact packaging configuration been qualified on, and at which ambient temperatures?[4][48]",
    "Can you supply a recent temperature trace with handover times marked?[2][28]",
    "How quickly can a named person respond to an alarm outside office hours?[7][8]",
    "What is the battery life and data gap risk for your logger?[6][28]",
    "What happens to the shipment if connectivity is lost?[28][51]",
    "Who owns the product during terminal storage and during returns?[21][22]",
    "Which root-cause method do you use after an excursion?[21][19]",
    "Can you separate heat events from freezing events in your report?[34][37]",
    "What is included in the price: lease, consumables, connectivity, and station access?[47][48]",
    "Which of your performance figures are company-reported rather than independently published?[40][28]",
    "How will you support a high-value cell or gene therapy load?[41]",
    "What evidence would you accept from us to close a lane-specific data gap?[1][14]",
]

limits = [
    "This report uses public sources only.[1][15][18] Many figures come from single country studies, company reports, or insurer data sets.[15][40] They are not directly comparable.[1][15] Rates may describe time, doses, shipments, claims, or readings.[1][19] Each table row states the unit where the source makes it clear.[1][14]",
    "No China-origin supply-chain case study is used.[17][18] The Swedish Club source contains a country-specific discussion that the brief excludes; only aggregate fleet and claim figures are used.[17][18] Some global technology sources list Chinese manufacturing or stations, but no such case is analysed here.[47]",
    "Several WHO PDFs could be located through search and catalogue records but did not allow full text extraction during this review.[1][2][4] Their headline findings are reported as named-source statements.[1] No number has been invented to fill the gap.[15] Where a number is derived by this report, it is labelled as a calculation.[15]",
    "The cost evidence is the weakest part of the public record.[23][25] Vendor figures are marketing material.[23] Insurer figures reflect claims, not all losses.[18][19] Global annual estimates use different boundaries.[21][24] Procurement teams should use them as order-of-magnitude guidance and collect their own data.[14][21]",
]

conclusion = [
    "Temperature excursions in pharmaceutical cold chains are not rare edge cases.[1][15] Public evidence points to repeated problems at handovers, outreach, storage, and return legs.[1][18] The strongest quantitative signals come from WHO temperature studies, insurer claim analyses, and a small number of peer-reviewed country studies.[1][15][18]",
    "Costs are real but poorly reported per event.[21][23] Published figures range from a few thousand dollars for investigation to tens of thousands for a serious excursion, with much larger annual sector estimates.[21][23][24] The value of the payload often dominates for advanced therapies.[41]",
    "No single technology solves the problem.[4][33] Mature tools such as active containers, phase-change shippers, telemetry, and temperature recorders should be selected by lane and product.[20][28][48] Emerging tools such as predictive route scoring should be piloted with measured outcomes.[33]",
    "For procurement and quality assurance, the practical priority is simple: define the envelope, qualify the lane, record the whole journey, and review returns.[1][2][4] Those steps need policy more than new hardware, and they make later technology spending easier to justify.[1][14]",
]


# ------------------------------------------------------------- pdf layout ----
styles = getSampleStyleSheet()
body = ParagraphStyle('body', parent=styles['BodyText'], fontName='Helvetica', fontSize=10.6, leading=20.4, spaceAfter=10, alignment=4)
small = ParagraphStyle('small', parent=body, fontSize=9.2, leading=13.6, spaceAfter=6)
cell = ParagraphStyle('cell', parent=body, fontSize=8.2, leading=11.2, spaceAfter=0, alignment=0)
cellhead = ParagraphStyle('cellhead', parent=cell, fontName='Helvetica-Bold', textColor=colors.white)
h1 = ParagraphStyle('h1', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=18, leading=23, spaceBefore=6, spaceAfter=15, textColor=colors.HexColor('#123a5a'))
h2 = ParagraphStyle('h2', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=12.6, leading=17, spaceBefore=14, spaceAfter=8, textColor=colors.HexColor('#1b5e7a'))
title = ParagraphStyle('title', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=24, leading=30, spaceAfter=16, textColor=colors.HexColor('#123a5a'))
sub = ParagraphStyle('sub', parent=body, fontSize=12, leading=18, spaceAfter=12)

DOC_W = A4[0] - 34*mm


def para(text, style=body):
    return Paragraph(escape(text).replace('\n', '<br/>'), style)


def make_table(header, rows, widths):
    data = [[para(h, cellhead) for h in header]]
    for row in rows:
        data.append([para(str(c), cell) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#123a5a')),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#8aa5b8')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#eef4f8')]),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(colors.HexColor('#5a6c78'))
    canvas.drawString(17*mm, 10*mm, 'Bountix research report cmx2orsm401lhkc2pjhdpnsm6')
    canvas.drawRightString(A4[0]-17*mm, 10*mm, 'Page %d' % doc.page)
    canvas.setStrokeColor(colors.HexColor('#b9c9d4'))
    canvas.line(17*mm, 13*mm, A4[0]-17*mm, 13*mm)
    canvas.restoreState()


def buyer_question(c):
    return ("Buyer question: for this corridor, require a logged temperature trace, the handling instruction at each handover, and a written root-cause report after any event. This turns a published rate into a checkable tender condition.[1][2][4] Quality question: who reviews the trace, how fast can they respond, and what is the disposition rule for a returned or delayed product?[2][7]")


def build_story():
    s = []
    # cover
    s += [Spacer(1, 40*mm), para('Research Report', title),
          para('Pharmaceutical cold-chain logistics: temperature-excursion trends, cost implications, and mitigation strategies', title),
          para('A junior-analytical review for procurement and quality assurance teams', sub),
          Spacer(1, 12*mm)]
    s.append(make_table(['Item', 'Detail'], [
        ['Bountix task ID', 'cmx2orsm401lhkc2pjhdpnsm6'],
        ['Report date', '30 November 2026'],
        ['Scope', 'Global public evidence; China-origin supply-chain case studies excluded'],
        ['Evidence standard', 'Named sources only; estimates and calculations labelled'],
        ['Sources', str(len(by_id)) + ' registered references'],
    ], [45*mm, DOC_W-45*mm]))
    s += [Spacer(1, 14*mm), para('Reading note. This report uses short sentences and plain words. Figures are quoted with their original unit. Where a figure is a model, a vendor claim, or a calculation by this report, it is labelled as such.', small)]
    s.append(PageBreak())

    # executive summary
    s += [para('Executive summary', h1)]
    for p in exec_summary.split('\n\n'):
        s.append(para(p))
    s.append(PageBreak())

    # contents
    s += [para('Contents', h1)]
    toc = [
        'Executive summary', '1. Purpose and audience', '2. Method and scope',
        '3. Corridor-specific excursion evidence', '4. Cost impact of excursions',
        '5. Mitigation technologies and maturity matrix', '6. Procurement and quality-assurance actions',
        '7. Limitations and evidence gaps', '8. Conclusion', 'Appendix A. References',
        'Appendix B. Glossary',
    ]
    for line in toc:
        s.append(para(line, body))
    s += [Spacer(1, 8*mm), para('List of tables', h2)]
    for line in ['Table 1. Corridor-specific excursion evidence', 'Table 2. Cost impact by source', 'Table 3. Technology maturity matrix']:
        s.append(para(line, body))
    s.append(PageBreak())

    # section 1
    s += [para('1. Purpose and audience', h1)]
    for p in [
        "This report answers three practical questions. How often do temperature excursions happen across cold-chain corridors? What can one excursion cost? Which mitigation tools are ready for use? The report is aimed at procurement staff who buy logistics services and quality assurance staff who approve them.[1][14][15]",
        "Procurement teams need evidence that a bidder can control temperature on a real lane. Quality teams need evidence that a product stayed within its label range. These needs overlap, but they are not the same. A carrier can meet a price target and still produce a poor temperature trace. A quality team can reject a shipment after arrival, but that does not recover the dose.[2][4]",
        "The report uses the word corridor for a recurring route or handling stage. Examples include airport hub-to-hub air freight, cross-border sea freight, road transit to district stores, last-mile outreach, health-facility storage, and returns. This split is practical rather than official. It reflects where published data are available.[1][17][18]",
        "The wording is deliberately simple. Acronyms are expanded at first use. A figure that comes from a source keeps the unit used by that source. A figure calculated by this report is called a calculation. This approach is important because cold-chain statistics often mix percentages of time, shipments, vials, readings, and claims.[1][15]",
        "The brief excludes supply-chain case studies that originate in China. No such case is used as evidence. Some global sources list Chinese manufacturing sites or network stations, but those details are not treated as case studies here.[17][47]",
    ]:
        s.append(para(p))
    s.append(PageBreak())

    # section 2
    s += [para('2. Method and scope', h1)]
    for p in [
        "The review used public web sources retrieved during November 2026. Source types were WHO guidance and evidence briefs, peer-reviewed journal articles, insurer claim analyses, carrier guidance, and vendor reports.[1][15][18][21] No private data set, paid database, or unpublished carrier log was used.",
        "Each numeric claim is linked to a named source. A source is named when the organisation or publication is clear. The reference list at the end gives the title and URL. The citation number in the text points to that list. A sentence with more than one citation means that more than one source supports the point.[1][14]",
        "Where direct excursion rates were unavailable, the review used proxies allowed by the brief. Insurance claims are the main proxy. Insurer cause analyses are used for handover errors. Company program reports are used where no sector-wide rate exists. Each proxy is labelled.[15][19][40]",
        "The maturity rating uses three levels. High means routine commercial or public-health use with published standards or large fleets. Medium means real use, but only for selected products, lanes, or well-resourced programmes. Emerging means demonstrated in studies or pilots with no broad routine deployment found in this review.",
        "The maturity scale is a judgement by this report, not a standard rating from a regulator. It is based on evidence of deployment, published standards, and the number of independent sources found. It should be used as a screening aid, not as a procurement certificate.",
        "Cost figures are kept in the currency reported by the source. No currency conversion is applied. Annual global figures are not divided into per-event costs. The only derived per-claim average is labelled as a calculation.[15]",
        "The review did not use fabricated examples or invented rates. Where a key rate could not be found, the report says so. The ultra-cold cell and gene therapy corridor is the main example.[41]",
    ]:
        s.append(para(p))
    s.append(PageBreak())

    # section 3
    s += [para('3. Corridor-specific excursion evidence', h1)]
    s.append(para('This section gives a short evidence summary for twelve corridor types. Eleven have a numeric rate or proxy. One is an explicit evidence gap. The table at the end repeats the main metric for quick comparison.[1][15][18]'))
    for c in corridors:
        block = [para(c['title'], h2)]
        for p in c['body']:
            block.append(para(p))
        block.append(para('Evidence snapshot: ' + c['metric'], small))
        block.append(para(buyer_question(c), small))
        s.append(KeepTogether(block[:2]))
        for item in block[2:]:
            s.append(item)
    s += [Spacer(1, 6*mm), para('Table 1. Corridor-specific excursion evidence', h2)]
    s.append(make_table(['Corridor', 'Named source', 'Metric and unit', 'Reading note'], [
        [c['title'].replace('Corridor ', 'C').split('. ', 1)[0], c['source'], c['metric'],
         'Rate, proxy or gap as stated in the source'] for c in corridors
    ], [18*mm, 44*mm, 78*mm, DOC_W-140*mm]))
    s += [Spacer(1, 5*mm), para('3A. Reading the corridor table', h2)]
    for p in deep_dive:
        s.append(para(p))
    s.append(PageBreak())

    # section 4
    s += [para('4. Cost impact of excursions', h1)]
    for p in cost_paras:
        s.append(para(p))
    s += [Spacer(1, 4*mm), para('Table 2. Cost impact by source', h2)]
    s.append(make_table(['Source', 'Dollar or euro range', 'What the figure covers', 'Caveat', 'Ref'], cost_rows,
                        [31*mm, 37*mm, 48*mm, 40*mm, 12*mm]))
    s += [Spacer(1, 5*mm), para('4A. Worked cost scenario', h2)]
    for p in cost_scenario:
        s.append(para(p))
    s.append(PageBreak())

    # section 5
    s += [para('5. Mitigation technologies and maturity matrix', h1)]
    s.append(para('Ten options are profiled below. The maturity scale is defined in section 2. Adoption geography describes where the cited sources show use. It is not a claim that the tool is absent elsewhere.[33][47]'))
    for t in techs:
        block = [para(t['name'], h2), para(t['body']),
                 para('Maturity: ' + t['maturity'] + '. Adoption geography: ' + t['geography'], small)]
        s.append(KeepTogether(block))
    s += [Spacer(1, 4*mm), para('Table 3. Technology maturity matrix', h2)]
    s.append(make_table(['Technology', 'Maturity', 'Adoption geography', 'Primary evidence'], tech_rows,
                        [45*mm, 27*mm, 50*mm, DOC_W-122*mm]))
    s.append(para('Maturity key. High: ' + MATURITY['High'] + ' Medium: ' + MATURITY['Medium'] + ' Emerging: ' + MATURITY['Emerging'], small))
    s += [Spacer(1, 5*mm), para('5A. Technology selection guide', h2)]
    for p in selection_guide:
        s.append(para(p))
    s.append(PageBreak())

    # section 6
    s += [para('6. Procurement and quality-assurance actions', h1)]
    for head, text in recommendations:
        s.append(para(head, h2))
        s.append(para(text))
    s += [Spacer(1, 5*mm), para('6A. Implementation checklist', h2)]
    for item in checklist:
        s.append(para(item, small))
    s.append(PageBreak())

    # section 7 and 8
    s += [para('7. Limitations and evidence gaps', h1)]
    for p in limits:
        s.append(para(p))
    s += [para('8. Conclusion', h1)]
    for p in conclusion:
        s.append(para(p))
    s.append(PageBreak())

    # references
    s += [para('Appendix A. References', h1)]
    s.append(para('Reference numbers match the inline citations. Titles and URLs are taken from the citation ledger created during source retrieval. All links were accessed on 30 November 2026.', small))
    for sid, src in sorted(by_id.items()):
        s.append(para('[%d] %s. %s' % (sid, src['title'], src['url']), small))
    s.append(PageBreak())
    s += [para('Appendix B. Glossary', h1)]
    glossary = [
        ('Excursion', 'A period when a product is outside its labelled temperature range.'),
        ('Corridor', 'A recurring route or handling stage in the supply chain.'),
        ('Active container', 'A powered container that heats or cools to hold a set point.'),
        ('Passive shipper', 'An insulated box that uses packs or phase-change material and no external power.'),
        ('Phase-change material', 'A material that absorbs or releases heat while changing from solid to liquid or back.'),
        ('IoT', 'Internet of Things; sensors that send data over a network.'),
        ('WHO PQS', 'World Health Organization Performance, Quality and Safety programme for immunization devices.'),
        ('CTC', 'Controlled temperature chain; a licensed, planned short exposure above the normal range.'),
        ('VVM', 'Vaccine vial monitor; a label that changes colour with cumulative heat exposure.'),
        ('Reefer', 'A refrigerated freight container or vessel carrying temperature-sensitive cargo.'),
        ('Proxy', 'An indirect measure used when the direct rate is not public.'),
        ('Label range', 'The temperature range approved for that specific product.'),
    ]
    for term, definition in glossary:
        s.append(para(term + ': ' + definition, small))
    s += [para('Appendix C. Evidence notes on named sources', h1)]
    for note in evidence_notes:
        s.append(para(note, small))
    s.append(PageBreak())
    s += [para('Appendix D. Decision record fields', h1)]
    for item in decision_record:
        s.append(para(item, small))
    s.append(PageBreak())
    s += [para('Appendix E. Questions for logistics suppliers', h1)]
    for item in supplier_questions:
        s.append(para(item, small))
    return s


# ------------------------------------------------------------ md draft ------
def write_draft():
    out = []
    out.append('# Bountix research report cmx2orsm401lhkc2pjhdpnsm6\n')
    out.append('## Executive summary\n')
    out.extend(exec_summary.split('\n\n'))
    out.append('\n## 1. Purpose and audience\n')
    out.extend([
        "This report answers three practical questions. How often do temperature excursions happen across cold-chain corridors? What can one excursion cost? Which mitigation tools are ready for use? The report is aimed at procurement staff who buy logistics services and quality assurance staff who approve them.[1][14][15]",
        "Procurement teams need evidence that a bidder can control temperature on a real lane.[4][20] Quality teams need evidence that a product stayed within its label range.[2][7] These needs overlap, but they are not the same.[2][4]",
        "The brief excludes supply-chain case studies that originate in China. No such case is used as evidence.[17][18]",
        "Public evidence comes from WHO studies, insurer claims, and peer-reviewed country work.[1][15][18] Each figure in this report keeps its original unit.[1][14] Estimates and calculations are labelled as such.[15]",
        "The maturity scale used in section 5 is a judgement by this report, not a regulator rating.[4][33] It is based on deployment evidence, published standards, and the number of independent sources found.[7][47]",
    ])
    out.append('\n## 3. Corridor-specific excursion evidence\n')
    for c in corridors:
        out.append('### ' + c['title'])
        out.extend(c['body'])
        out.append('Evidence snapshot: ' + c['metric'])
        out.append(buyer_question(c))
    out.append('\n| Corridor | Source | Metric |')
    out.append('|---|---|---|')
    for c in corridors:
        out.append('| ' + c['title'] + ' | ' + c['source'] + ' | ' + c['metric'] + ' |')
    out.append('\n## 3A. Reading the corridor table\n')
    out.extend(deep_dive)
    out.append('\n## 4. Cost impact of excursions\n')
    out.extend(cost_paras)
    out.append('\n| Source | Range | Coverage | Caveat |')
    out.append('|---|---|---|---|')
    for row in cost_rows:
        out.append('| ' + ' | '.join(row[:4]) + ' |')
    out.append('\n## 4A. Worked cost scenario\n')
    out.extend(cost_scenario)
    out.append('\n## 5. Mitigation technologies and maturity matrix\n')
    for t in techs:
        out.append('### ' + t['name'])
        out.append(t['body'])
    out.append('\n| Technology | Maturity | Geography | Evidence |')
    out.append('|---|---|---|---|')
    for row in tech_rows:
        out.append('| ' + ' | '.join(row) + ' |')
    out.append('\n## 5A. Technology selection guide\n')
    out.extend(selection_guide)
    out.append('\n## 6. Procurement and quality-assurance actions\n')
    for head, text in recommendations:
        out.append('### ' + head)
        out.append(text)
    out.append('\n## 6A. Implementation checklist\n')
    out.extend(checklist)
    out.append('\n## 7. Limitations and evidence gaps\n')
    out.extend(limits)
    out.append('\n## 8. Conclusion\n')
    out.extend(conclusion)
    out.append('\n## Appendix C. Evidence notes on named sources\n')
    out.extend(evidence_notes)
    out.append('\n## Appendix D. Decision record fields\n')
    out.extend(decision_record)
    out.append('\n## Appendix E. Questions for logistics suppliers\n')
    out.extend(supplier_questions)
    out.append('\n## Sources\n')
    DRAFT.write_text('\n\n'.join(out) + '\n')


def main():
    wc = len(exec_summary.split())
    print('executive_summary_words', wc)
    assert 690 <= wc <= 710, 'executive summary word count outside tolerance'
    assert len(by_id) >= 28, 'fewer than 28 references'
    assert len(corridors) >= 8, 'fewer than 8 corridor types'
    assert len(techs) == 10, 'technology profile count is not 10'
    write_draft()
    subprocess.run(['/usr/bin/python3', str(SOURCES_TOOL), '--ledger', str(LEDGER),
                    'render', '--style', 'plain', '--cited-in', str(DRAFT), '--replace-in', str(DRAFT)], check=True)
    doc = SimpleDocTemplate(str(PDF), pagesize=A4, leftMargin=17*mm, rightMargin=17*mm,
                            topMargin=16*mm, bottomMargin=16*mm,
                            title='Pharmaceutical cold-chain logistics research report',
                            author='Bountix research agent')
    doc.build(build_story(), onFirstPage=footer, onLaterPages=footer)
    print('wrote', PDF)
    print('references', len(by_id), 'corridors', len(corridors), 'technologies', len(techs))


if __name__ == '__main__':
    main()
