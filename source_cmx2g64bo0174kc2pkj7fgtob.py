#!/usr/bin/python3
"""Reproducible reportlab generator: cmx2g64bo0174kc2pkj7fgtob.

Inputs: companion CSV in the same directory. Output: PDF in the same directory.
Rebuild:  /usr/bin/python3 source_cmx2g64bo0174kc2pkj7fgtob.py
"""
import csv
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, KeepTogether, LongTable,
                                PageBreak, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(HERE, "bountix_cmx2g64bo0174kc2pkj7fgtob.pdf")
CSV = os.path.join(HERE, "cmx2g64bo0174kc2pkj7fgtob_data.csv")

NAVY = colors.HexColor("#12283F")
TEAL = colors.HexColor("#0E7C86")
AMBER = colors.HexColor("#E9A23B")
LIGHT = colors.HexColor("#EDF3F6")
GREY = colors.HexColor("#5B6B78")

SOURCES = [
 (1,"U.S. Bureau of Labor Statistics, Census of Fatal Occupational Injuries 2023 news release (2024)","https://www.bls.gov/news.release/archives/cfoi_12192024.htm"),
 (2,"HSE, Construction statistics in Great Britain 2026 (published 19 Nov 2026; provisional 2025/26)","https://www.hse.gov.uk/statistics/assets/docs/construction.pdf"),
 (3,"HSE, Costs to Great Britain of workplace injuries and new cases of work-related ill health, 2024/25","https://www.hse.gov.uk/statistics/cost.htm"),
 (4,"Safe Work Australia, Key Work Health and Safety Statistics Australia 2024","https://data.safeworkaustralia.gov.au/insights/key-whs-statistics-australia/2024"),
 (5,"EU-OSHA, Occupational safety and health in Europe: state and trends 2023","https://osha.europa.eu/sites/default/files/OSH_in_Europe_state_trends_report_2023_en.pdf"),
 (6,"EU-OSHA, Smart digital systems: comparative case study report (2024)","https://osha.europa.eu/sites/default/files/documents/Smart-digital-systems-improve-OSH-comparative-report_EN.pdf"),
 (7,"CPWR / Dodge Data & Analytics, Safety Management in the Construction Industry 2023 (n=298)","https://www.cpwr.com/wp-content/uploads/RR-Dodge_Safety_Management_SmartMarket_2023.pdf"),
 (8,"CPWR / Dodge Construction Network, Safety Management in the Construction Industry 2026; survey Oct-Dec 2025 (n=323)","https://www.cpwr.com/wp-content/uploads/RR-Dodge_Safety_Management_SmartMarket_2026.pdf"),
 (9,"CPWR Data Bulletin, November 2023 (2023 Safety Management survey)","https://www.cpwr.com/wp-content/uploads/DataBulletin-November2023.pdf"),
 (10,"Deloitte, State of Digital Adoption in Construction 2024 (933 businesses, six markets)","https://www.deloitte.com/content/dam/assets-zone1/au/en/docs/services/economics/state-of-digital-adoption-in-construction-2024.pdf"),
 (11,"Construction Dive, report on Dodge Data & Analytics / Triax / IRMI 2019 risk-management survey (135 contractors)","https://www.constructiondive.com/news/dodge-almost-three-quarters-of-contractors-turn-to-iot-for-risk-management/552875/"),
 (12,"AXA XL, Construction tech adoption trends / Tech Adoption Maturity Index 2023","https://axaxl.com/fast-fast-forward/articles/construction-tech-adoption-trends"),
 (13,"Scientific Reports 14, 28914 (2024), Internet of things for safety and efficiency in construction building site operations","https://www.nature.com/articles/s41598-024-78931-0"),
 (14,"Buildings 16(2), 347 (2026), Barriers, Enablers and Adoption Patterns of IoT and Wearable Devices in the Saudi Construction Industry (survey Dec 2024-Feb 2025, n=567)","https://www.mdpi.com/2075-5309/16/2/347"),
 (15,"Tabatabaee et al., Int. J. Environ. Res. Public Health 19(2), 868 (2022), IoT safety barriers, fuzzy Delphi with nine Hong Kong experts","https://pmc.ncbi.nlm.nih.gov/articles/PMC8775638/"),
 (16,"Fugate & Alzraiee, Results in Engineering 17 (2023), construction labour acceptance of wearable sensing devices","https://www.sciencedirect.com/science/article/pii/S2590123022005114"),
 (17,"NIOSH, Development and Testing of a Tag-based Backup Warning System for Construction Equipment (2007)","https://stacks.cdc.gov/view/cdc/226870"),
 (18,"Nnaji, Okpala & Awolusi, Professional Safety 65(4), 16-24 (2020), wearable sensing devices and 251 NIOSH FACE cases","https://aeasseincludes.assp.org/professionalsafety/pastissues/065/04/F1Nnaji_0420.pdf"),
 (19,"Zurich North America, Arrowsight camera-enabled coaching pilot and underwriting study (2025)","https://www.zurichna.com/media/news-releases/2025/zurich-selects-arrowsight-to-help-transform-construction-site-safety"),
 (20,"viAct, Singapore construction giant case study (2025, vendor-reported)","https://www.viact.ai/case-studies/singapore-construction-giant"),
 (21,"viAct, Saudi construction heat-stress case study (2025, vendor-reported)","https://www.viact.ai/case-studies/saudi-construction-leader-prevents-heat-stress-risks-with-viact-ai"),
 (22,"viAct, Construction safety ROI: what AI monitoring actually saves (2025-26, vendor-reported)","https://www.viact.ai/post/construction-safety-roi-what-ai-monitoring-actually-saves-in-hours-and-costs"),
 (23,"Radio Wave Propagation and WSN Deployment in Complex Utility Tunnel Environments, Sensors (2020)","https://pmc.ncbi.nlm.nih.gov/articles/PMC7727703/"),
 (24,"Scientific Reports (2025), role of digital technologies in enhancing construction project management (England)","https://www.nature.com/articles/s41598-025-31955-6"),
 (25,"OSHA, Heat Injury and Illness Prevention rulemaking page (proposed rule; hearing closed 2025)","https://www.osha.gov/heat-exposure/rulemaking"),
 (26,"U.S. Regulatory Information Service, RIN 1218-AD39, Unified Agenda entry (2026), OSHA heat standard timetable","https://www.reginfo.gov/public/do/eAgendaViewRule?RIN=1218-AD39&pubId=202510"),
 (27,"European Commission, AI Act regulatory framework and application timeline (updated 2026)","https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
 (28,"EUR-Lex, Regulation (EU) 2023/1230 (Machinery Regulation)","https://eur-lex.europa.eu/eli/reg/2023/1230/oj/eng"),
 (29,"EUR-Lex, Directive (EU) 2024/2831 (Platform Work Directive)","https://eur-lex.europa.eu/eli/dir/2024/2831/oj/eng"),
 (30,"OSHA news release, 4 Nov 2024, decline in trenching and fall fatalities","https://www.osha.gov/news/newsreleases/osha-national-news-release/20241104"),
 (31,"EU-OSHA, Smart headband for fatigue risk-monitoring case study (2024)","https://osha.europa.eu/sites/default/files/documents/Smart-headband-fatigue-risk-monitoring_case-study.pdf"),
 (32,"EU-OSHA, Smart digital systems: implementation guide for improving workers' safety and health (2024)","https://osha.europa.eu/sites/default/files/documents/Smart-digital-systems-implementation-guide_EN.pdf"),
 (33,"Sensors 25(2), 442 (2025), IMU sensor-based worker behaviour recognition and cyber-physical system","https://pmc.ncbi.nlm.nih.gov/articles/PMC11768975/"),
 (34,"Politeknik & Kolej Komuniti Journal of Engineering and Technology 10(1) (2025), IoT-enabled smart safety helmet prototype","https://app.mypolycc.edu.my/journal/PMJET/article/download/744/460/3465"),
 (35,"Journal of Design and Built Environment / UiTM (2025), survey of 274 Malaysian contractors on safety technology","https://journal.uitm.edu.my/ojs/index.php/JI/article/download/6133/4381"),
]

styles = getSampleStyleSheet()
def S(name, **kw):
    base = kw.pop("parent", styles["BodyText"])
    return ParagraphStyle(name, parent=base, **kw)

BODY = S("body", fontName="Helvetica", fontSize=9.1, leading=13.2, alignment=TA_JUSTIFY,
         spaceAfter=6, textColor=colors.HexColor("#1B2B38"))
SMALL = S("small", parent=BODY, fontSize=7.6, leading=9.8, spaceAfter=3)
TINY = S("tiny", parent=BODY, fontSize=6.4, leading=8.0, spaceAfter=0)
TH = S("th", parent=TINY, textColor=colors.white, fontName="Helvetica-Bold")
H1 = S("h1", fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=NAVY,
       spaceBefore=4, spaceAfter=10)
H2 = S("h2", fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=TEAL,
       spaceBefore=10, spaceAfter=5)
H3 = S("h3", fontName="Helvetica-Bold", fontSize=9.5, leading=12, textColor=NAVY,
       spaceBefore=7, spaceAfter=3)
BULLET = S("bullet", parent=BODY, leftIndent=11, bulletIndent=2, spaceAfter=4)
COVER_T = S("cover_t", fontName="Helvetica-Bold", fontSize=25, leading=30, textColor=NAVY, alignment=TA_LEFT)
COVER_S = S("cover_s", fontName="Helvetica", fontSize=13, leading=18, textColor=TEAL, alignment=TA_LEFT)
CAP = S("cap", parent=SMALL, textColor=GREY, fontName="Helvetica-Oblique")

def P(t, st=BODY): return Paragraph(t, st)
def B(t): return Paragraph(t, BULLET, bulletText="•")

def cell(t, st=TINY): return Paragraph(t, st)

def hline(color=TEAL, thick=1.1):
    t = Table([[""]], colWidths=[455], rowHeights=[thick])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),color)]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(GREY)
    canvas.drawString(20*mm, 12*mm, "Sensor-based construction safety adoption 2022-2025 | analyst estimate where marked")
    canvas.drawRightString(190*mm, 12*mm, "Page %d" % doc.page)
    canvas.setStrokeColor(colors.HexColor("#D7E0E5"))
    canvas.line(20*mm, 15*mm, 190*mm, 15*mm)
    canvas.restoreState()

def read_csv():
    with open(CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def heat_color(v):
    v = int(v)
    if v >= 55: return colors.HexColor("#1B8A6B")
    if v >= 45: return colors.HexColor("#7FB069")
    if v >= 35: return colors.HexColor("#F0C05A")
    if v >= 25: return colors.HexColor("#EF9A4A")
    return colors.HexColor("#DC6B63")

def build():
    rows = read_csv()
    idx = [r for r in rows if r["record_type"] == "index_cell"]
    cases = [r for r in rows if r["record_type"] == "case_study"]
    assert len(idx) == 27 and len(cases) >= 12, (len(idx), len(cases))

    doc = BaseDocTemplate(PDF, pagesize=A4,
                          leftMargin=20*mm, rightMargin=20*mm,
                          topMargin=18*mm, bottomMargin=20*mm,
                          title="Sensor-based construction safety adoption 2022-2025",
                          author="Junior analyst research report")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=footer)])
    E = []

    # ---------- Cover ----------
    E += [Spacer(1, 32*mm), P("RESEARCH REPORT", COVER_S), Spacer(1, 5*mm),
          P("Sensor-based safety in global construction", COVER_T),
          P("Adoption penetration, ROI evidence and barrier analysis, 2022-2025", COVER_T),
          Spacer(1, 8*mm), hline(), Spacer(1, 8*mm),
          P("Prepared for a remote research audience. Evidence cut-off for adoption statistics: 31 December 2025. Regulatory horizon: December 2026 - November 2028. Report compiled November 2026.", BODY),
          Spacer(1, 4*mm),
          P("All cited figures trace to the numbered source list in Appendix B. Derived index and heat-map values are labelled analyst estimates; weights and arithmetic are published in Appendix A. Vendor material is used as case evidence only and always alongside independent sources.", BODY),
          Spacer(1, 10*mm),
          P("Companion files: cmx2g64bo0174kc2pkj7fgtob_data.csv (inputs, index cells, case-study table); source_cmx2g64bo0174kc2pkj7fgtob.py (rebuild script).", SMALL),
          PageBreak()]

    # ---------- Executive summary ----------
    E += [P("1. Executive summary", H1),
          P("Construction remains a high-harm sector. In the United States, construction recorded 1,075 private-sector fatalities in 2023, the highest sector count; 421 (39%) were falls, slips and trips [1]. Great Britain's most recent HSE release reports 25 construction worker deaths in 2025/26p against a five-year average of 37, with falls from height making up 52% of deaths over that five-year period [2]. Australia recorded 45 construction fatalities in 2023 - 23% of all worker deaths, at a rate of 3.4 per 100,000 workers [4]. HSE's central estimate of the cost of workplace injury and new ill health in Britain was GBP 24.6bn in 2024/25, split GBP 6.9bn for injury and GBP 17.6bn for new ill-health cases [3]. Sensor-based safety systems therefore address a large, measurable loss pool.", BODY),
          P("Adoption is real but shallow and uneven. CPWR/Dodge's 2025 contractor survey found 40% total use of wearable sensors, yet only 7% reported frequent use and 82% of frequent users reported improving safety [8]. The 2023 survey measured 11% use of wearable sensors, with 55% of small firms, 31% of midsize firms and 13% of large firms using no emerging safety technology [7]. Deloitte's 2024 six-market survey found construction wearables at 37% current use and IoT/smart sensors at 35%, and reported that 79% and 78% respectively saw a positive ROI [10]. These are different populations and question wordings; they are not directly comparable, and this report does not pool them into a single global rate.", BODY),
          P("Evidence of benefit is strongest at process level and weaker at injury-rate level. EU-OSHA's 2024 comparative case study programme documented employer-reported reductions of 30-70% in posture-related risk, 40% in unsafe events and 80% in incidents over three months, plus a smart-headband programme reporting zero fatigue incidents across about 1.1m working hours [6,31]. Zurich's three-year New York pilot compared nine camera-coached projects with 12 comparable projects and reported more than 50% fewer workers' compensation claims [19]. Vendor case studies report larger effects but are company-reported and unaudited [20-22]. Peer-reviewed work is more cautious: a 251-case archival review judged 29% of fatalities potentially preventable with wearable alerts, a counterfactual rather than an observed reduction [18].", BODY),
          P("Five barriers dominate: cost amortisation under thin margins, connectivity in subterranean or remote sites, worker resistance and privacy concerns, integration with legacy systems, and misalignment between safety investment and insurance pricing [7,10,11,15,16,23,24]. Three enablers recur: firm-level digital strategy with training, regulatory/client/insurer pull, and interoperable, privacy-by-design data architecture [6,10,27,32].", BODY),
          P("Regulatory change over the next 24 months is likely to raise documentation and transparency requirements rather than mandate sensors. The EU AI Act's general rules and enforcement powers apply from 2 August 2026, high-risk Annex III rules from 2 December 2027 and product-embedded rules from 2 August 2028 [27]; the Machinery Regulation applies from 20 January 2027 [28]. The US federal heat standard remains at proposed-rule stage, with a supplemental proposal and final action targeted for late 2026 and 2027 [25,26]. These dates are policy facts; any effect on sensor uptake is an analyst forecast.", BODY),
          hline(), P("Reading rule: square brackets point to Appendix B. 'Analyst estimate' marks any number produced by this report's index arithmetic rather than measured by a cited study.", CAP)]

    # ---------- Scope and method ----------
    E += [PageBreak(), P("2. Scope, evidence rules and reproducibility", H1),
          P("2.1 Scope", H2),
          P("The review covers published adoption statistics for 2022-2025 from regulators, industry bodies, peer-reviewed studies and vendor white papers. It categorises sensors by type and function, constructs a weighted adoption index by region and firm size (SME fewer than 50 workers; mid 50-500; large more than 500), compiles 18 documented outcome cases, ranks five barriers and three enablers, and looks forward 24 months from the report date. Two anchor sources published in 2026 carry 2025 survey data [8,14] and are used only for that in-scope survey period; sources published after 2025 are otherwise used for regulatory context only.", BODY),
          P("2.2 Evidence rules", H2),
          B("Every numeric claim is attributed to a numbered source and year. No figure is carried without a source label."),
          B("Vendor material [20-22] is treated as company-reported case evidence. It never supplies a penetration rate, a barrier ranking or an index input on its own."),
          B("Where no representative survey exists, the cell is marked analyst estimate and assigned a confidence tier. Absence of data is not converted into a measured zero."),
          B("Survey percentages from different populations are kept separate. CPWR/Dodge [7,8], Deloitte [10] and the Saudi survey [14] ask different questions of different samples."),
          B("Counterfactual studies (for example [18]) are labelled as such; they are not measured incident reductions."),
          P("2.3 Reproducibility", H2),
          P("The companion CSV stores 27 index inputs and cells, 18 case-study rows, the three weights and the confidence tiers. The generator reads that CSV and rebuilds this PDF with reportlab 5.1.0. Verification uses pypdf 7.2.0 to confirm page count, extracted text and section headings. A junior analyst with the source list in Appendix B and the CSV can reproduce every derived number from the arithmetic in Appendix A.", BODY),
          P("2.4 Known limitations", H2),
          P("No global census of construction sensor adoption exists. Penetration anchors transfer survey evidence across regions with caution; Latin America and sub-Saharan Africa have no direct source and are assigned explicit analyst floors. Firm-size bands in the source surveys (for example CPWR/Dodge's fewer than 20 / 20-99 / more than 100 [8]) differ from the brief's bands; Appendix A states the mapping used. Case studies are predominantly large-firm deployments and therefore over-represent capacity to implement.", BODY)]

    # ---------- Injury burden ----------
    E += [PageBreak(), P("3. Why sensors enter the safety case", H1),
          P("3.1 Harm and cost baseline", H2),
          P("The United States recorded 5,283 fatal work injuries in 2023; construction accounted for 1,075, or about one fifth, and 421 of those construction deaths were falls, slips and trips [1]. The latest British release reports 25 construction worker deaths in 2025/26p against a five-year average of 37, with falls from height at 52% of deaths over that period [2]. Australia's 2024 statistics report 45 construction fatalities in 2023, 23% of all worker deaths, a rate of 3.4 per 100,000 workers, and 13 of the 29 national falls-from-height deaths occurring in construction [4]. These figures are context, not evidence of sensor effectiveness.", BODY),
          P("HSE estimates total costs of workplace injury and new ill health at GBP 24.6bn for 2024/25, split GBP 6.9bn injury and GBP 17.6bn ill health, with employers bearing GBP 4.6bn [3]. This is why a 1-2% reduction in incident cost can fund a monitoring system; it does not by itself demonstrate that a given system delivers that reduction.", BODY),
          P("3.2 Functions sensors actually perform", H2),
          P("Regulatory statistics show where the loss is concentrated; sensor deployments map to those loss modes through five functions: proximity and struck-by prevention; fall, posture and fatigue monitoring; environmental and heat exposure monitoring; equipment and structural condition monitoring; and compliance evidence and emergency response [6,13,17,18]. The taxonomy below separates device type from safety function because one device can serve several functions and one function can be served by several device types.", BODY)]

    # ---------- Taxonomy ----------
    E += [PageBreak(), P("4. Sensor taxonomy: type and function", H1),
          P("Table 1. Sensor classes used in this report. 'Maturity' is the analyst's reading of the cited evidence base, not a market-share claim.", CAP),
          Spacer(1, 3)]
    tax = [["Sensor class","Typical form","Primary safety function","Evidence anchor","Maturity"],
      ["Wearable proximity / RTLS","Tags, BLE beacons, smart vests","Worker-equipment separation, lone-worker alerts","[6,17,18]","Field-tested"],
      ["Biometric / fatigue","Headbands, armbands, wristbands, smart insoles","Fatigue, drowsiness, posture, physiological stress","[6,13,31]","Pilot to scaled"],
      ["Environmental","Gas, dust, heat, noise, humidity sensors","Exposure alerts, heat-stress management","[6,13,21]","Established in industry"],
      ["Vision / computer vision","CCTV analytics, 4D LiDAR, assisted reality","PPE compliance, edge detection, remote audit","[6,19,20,22]","Rapidly scaling"],
      ["Equipment / structural","Telematics, vibration, strain gauges, RFID","Predictive maintenance, struck-by and collapse warning","[13,23]","Established in heavy assets"],
      ["IMU / motion","Accelerometer-gyroscope nodes","Activity recognition, fall and unsafe-posture detection","[33,34]","Prototype to field"],
      ["Integration layer","APIs, gateways, dashboards, offline meshes","Data unification, analytics, alert routing","[6,13,15,24]","Constraining layer"]]
    t = LongTable([[cell(c, TH if i == 0 else TINY) for c in r] for i, r in enumerate(tax)],
                  colWidths=[92,108,133,63,49], repeatRows=1)
    t.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY), ("TEXTCOLOR",(0,0),(-1,0),colors.white),
      ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"), ("FONTSIZE",(0,0),(-1,0),6.4),
      ("VALIGN",(0,0),(-1,-1),"TOP"), ("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#B8C6CE")),
      ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
      ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    E += [t, Spacer(1, 6),
          P("The integration layer is included deliberately: it is the component most often cited as a barrier and the one least visible in product marketing [15,24]. Offline-capable mesh networking is a design requirement for tunnels, basements and remote sites where neither Wi-Fi nor GPRS is dependable [15,23].", BODY),
          P("Function-first specification is the practical consequence. A contractor should begin with the critical loss mode (falls, struck-by, heat) and then select a device class, rather than buying a device and searching for a use. EU-OSHA's implementation guide makes the same point through workplace-risk assessment and worker participation [32].", BODY)]

    # ---------- Adoption evidence ----------
    E += [PageBreak(), P("5. Adoption evidence, 2022-2025", H1),
          P("5.1 What the surveys measure", H2),
          P("CPWR/Dodge surveyed 298 US general and specialty contractors in May-June 2023. Wearable sensors had 11% total use (10% in 2021); among users, frequent use was 21% [7]. A CPWR bulletin reports that 62% of technology users worked for companies deploying the technology to improve safety [9]. The same survey found that 55% of small firms, 31% of midsize firms and 13% of large firms used no emerging safety technology [7].", BODY),
          P("The 2025 CPWR/Dodge survey (n=323, fielded October-December 2025, published 2026) recorded 40% total wearable-sensor use, 7% frequent use and 33% occasional or rare use; 82% of frequent users reported using wearables to improve safety, and only 3% of contractors used wearables to measure heat exposure [8]. The questionnaire changed between waves, so the move from 11% to 40% is a directional trend, not a like-for-like time series [8].", BODY),
          P("Deloitte's 2024 survey of 933 businesses across six markets reported 37% current use of construction wearables and 35% for IoT and smart sensors. Businesses with an organisation-wide digital strategy used on average 4.3 more technologies than those without one [10]. In the ROI chart, 79% of adopters reported a positive ROI for wearables and 78% for IoT and smart sensors [10]. Because this is a multi-market business survey rather than a construction-safety census, it is used in this report as an upper-bound anchor for high-income markets, not as a global rate.", BODY),
          P("5.2 Regional evidence", H2),
          B("United States: the strongest measured series, with 11% wearable use in 2023 and 40% total / 7% frequent use in 2025 [7,8]. Insurer-linked camera coaching provides the strongest quasi-comparative outcome study [19]."),
          B("Europe: ESENER 2019 data cited by EU-OSHA put basic OSH technology at 85-90% of establishments but high-tech systems at only 5-8%; 67% of large establishments discussed new technology in OSH planning versus 13% of micro-establishments [6]. EU-OSHA's 2024 cases show functioning deployments but are purposive, not representative [6]."),
          B("Australia and New Zealand: Deloitte's six-market survey includes the Australian market but does not publish a construction-only national penetration rate [10]. Safe Work Australia supplies injury context, not adoption data [4]."),
          B("Middle East: a 567-person Saudi survey (fielded December 2024-February 2025) found smart vests and helmets recognised by more than half of respondents, while fatigue, environmental and location-tracking systems remained rarely used; principal components grouped barriers into acceptance/support and technical/adoption dimensions [14]. Named deployments are vendor-reported [21,22]."),
          B("Developing Asia: a Pakistan PLS-SEM study (114 valid responses) identifies safety monitoring and environmental monitoring as strong correlates of integration intent [13]; a Malaysian survey of 274 contractors correlates technology use with fewer self-reported incidents [35]. Neither provides a penetration rate."),
          B("Latin America and sub-Saharan Africa: no representative 2022-25 source was located. The index assigns an explicit analyst floor and a very-low confidence tier rather than a fabricated rate."),
          P("5.3 Interpretation", H2),
          P("The consistent pattern across independent sources is breadth without depth: many contractors have tried a sensor, few use it frequently, and large firms lead. Vendor claims of step-change outcomes cluster in the same large-firm segment [20-22]. Any market-entry or policy conclusion must therefore distinguish trial use from routine, audited use.", BODY)]

    # ---------- Cross-source comparability and regional evidence notes ----------
    E += [PageBreak(), P("5.4 Cross-source comparability and what it permits", H2),
          P("Table 2a. The four principal adoption measures. Percentages are reproduced exactly as published; no pooling or re-basing has been applied.", CAP), Spacer(1, 3)]
    comp = [["Source","Population and field date","Question actually asked","Measure reported","Best use / caveat"],
      ["[7] CPWR/Dodge 2023","US general and specialty contractors, n=298, May-Jun 2023","Whether each named technology was used at all and, by users, how frequently","Wearable sensors 11% any use; 21% of users frequent; small/mid/large no emerging tech 55%/31%/13%","US benchmark; self-reported; firm-size bands fewer than 20 / 20-99 / 100+"],
      ["[8] CPWR/Dodge 2025 survey","US contractors, n=323, fielded Oct-Dec 2025, published 2026","Any use, frequency and the reason frequent users deploy a technology","Wearable sensors 40% any, 7% frequent, 33% occasional/rare; 82% of frequent users cite safety; 3% use wearables for heat","Current US benchmark; questionnaire changed after 2023, so no like-for-like series"],
      ["[10] Deloitte 2024","933 engineering and construction businesses in six markets, 2024","Whether the business is already using each technology","Construction wearables 37%; IoT and smart sensors 35%; positive ROI 79% and 78% of adopters respectively","Multi-market business survey, not a safety census; use as high-income upper anchor"],
      ["[14] Saudi IoT survey","567 construction respondents, Dec 2024-Feb 2025","Awareness, acceptance and barriers for smart devices","Smart vests/helmets recognised by more than half; advanced monitoring rare","No representative penetration rate; useful for barrier structure only"],
      ["[5,6] EU sources","EU establishments (ESENER 2019) and 2024 purposive case studies","Presence of basic versus high-tech OSH systems; documented deployments","Basic OSH technology 85-90%; high-tech 5-8%; nine named case deployments","2019 baseline for Europe; cases are not a random sample"]]
    comp_t = LongTable([[cell(c, TH if i == 0 else TINY) for c in r] for i, r in enumerate(comp)],
                       colWidths=[70,96,103,110,116], repeatRows=1)
    comp_t.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY),("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#AEBEC8")),
      ("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    E += [comp_t, Spacer(1, 8),
          P("The practical consequence is that 11% [7], 40% [8], 37%/35% [10] and 5-8% [5,6] cannot be averaged. They answer different questions. The heat-map in section 6 therefore uses a regional penetration anchor with an explicit confidence label rather than a fabricated pooled rate.", BODY),
          P("5.5 Regional evidence notes", H2),
          P("These notes explain the anchors behind the heat-map. Each is an analyst reading of the listed evidence, not a new measurement.", SMALL)]

    region_notes = [
      ("North America (US/Canada)", "The United States has the deepest evidence base: CPWR/Dodge measured 11% wearable use in 2023 and 40% total / 7% frequent use in 2025 [7,8]. The 2025 survey also shows that wearables lead other technologies when frequent users are asked whether they deploy them to improve safety (82%) [8]. Insurer-linked camera coaching adds a comparative outcome study [19]. Canada-specific penetration data were not located, so the anchor is driven by US surveys; confidence is medium."),
      ("UK & Ireland", "No 2022-25 survey measuring sensor penetration on UK construction sites was located. HSE provides the harm baseline [2,3] and EU-OSHA documents UK cases such as HAVS monitoring with about 140,000 users and remote-assisted-reality audits [6]. The ESENER 2019 high-tech figure of 5-8% is the only broad European baseline [5,6]. Anchor 20 and enablement 78 are analyst estimates; confidence low."),
      ("EU-27 (excl. UK)", "ESENER 2019 recorded high-tech OSH systems in only 5-8% of establishments, against 85-90% for basic digital technology, with 67% of large establishments discussing OSH technology versus 13% of micro firms [6]. EU-OSHA's nine case studies demonstrate working deployments in posture, fatigue, gas and control-centre applications [6,31]. The AI Act and Machinery Regulation add a formal compliance driver [27,28]. Anchor 25; confidence low-medium."),
      ("Australia and New Zealand", "Deloitte's 2024 survey includes the Australian market within a six-market sample and reports 37% current wearable and 35% IoT/smart-sensor use, but does not publish a construction-only national rate [10]. Safe Work Australia supplies the injury context [4]. The 36 anchor is a high-income-market transfer, not a measured Australian rate; confidence low-medium."),
      ("Middle East (GCC)", "A 567-respondent Saudi survey fielded in late 2024 and early 2025 found recognition of smart vests and helmets above half but low use of fatigue, environmental and location-tracking systems [14]. Vendor case studies report heat-stress outcomes in Saudi Arabia [21]. Anchor 18 reflects a large gap between awareness and deployment; confidence low."),
      ("East Asia (Singapore, Japan, Korea, Hong Kong)", "Named deployments and national safety strategies support a moderate enablement score [20,22], but no representative penetration survey was located. Deloitte's six-market sample includes Singapore, Japan and Hong Kong [10]; its results are business-level, not construction-safety-specific. Anchor 25; confidence low."),
      ("Developing Asia (Pakistan, Malaysia and comparable markets)", "A PLS-SEM study in Mirpur, Pakistan (114 valid responses) links environmental monitoring (0.380), safety monitoring (0.369), equipment management (0.343) and predictive analytics (0.222) to IoT integration intent [13]. A 274-contractor Malaysian survey correlates safety technology with fewer self-reported incidents [35]. Neither reports a penetration rate; anchor 12 is an analyst estimate with very low confidence."),
      ("Latin America", "No representative 2022-25 source was found for construction safety sensor adoption. An anchor of 8 and enablement of 30 are explicit analyst floors, not measured values. The heat-map cell should be read as 'evidence absent', not 'market proven small'."),
      ("Sub-Saharan Africa", "No representative source was found. Anchor 8 and enablement 25 are analyst floors. Primary survey work is required before any regional conclusion; confidence very low.")]
    for name, text in region_notes:
        E += [P(name, H3), P(text, BODY)]

    # ---------- Index and heat-map ----------
    E += [PageBreak(), P("6. Weighted adoption index and regional heat-map", H1),
          P("The index is a transparent analyst estimate on a 0-100 scale: Index = 0.55 x P + 0.30 x S + 0.15 x E. P is the regional penetration anchor, S the firm-size readiness score, and E the enablement score. Inputs, weights and arithmetic are listed in Appendix A and stored row-by-row in the companion CSV. Values are not measured adoption rates and must not be quoted as such.", BODY),
          P("Table 2. Analyst-estimated adoption index by region and firm size (0-100). Darker cells indicate higher estimated adoption.", CAP), Spacer(1, 3)]

    bykey = {(r["region"], r["firm_band"]): int(r["value"]) for r in idx}
    confs = {r["region"]: r["value"] for r in rows if r["record_type"]=="region_input" and r["metric"]=="confidence"}
    bands = ["SME (<50 workers)","Mid (50-500 workers)","Large (>500 workers)"]
    regions = list(confs)
    data = [["Region","SME","Mid","Large","Confidence"]]
    for r in regions:
        data.append([r] + [str(bykey[(r,b)]) for b in bands] + [confs[r]])
    hm = Table([[cell(c, TH if i == 0 else TINY) for c in row] for i, row in enumerate(data)],
               colWidths=[159,61,61,61,153], rowHeights=[18]+[21]*9, repeatRows=1)
    hm.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY), ("TEXTCOLOR",(0,0),(-1,0),colors.white),
      ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"), ("FONTSIZE",(0,0),(-1,0),6.5),
      ("GRID",(0,0),(-1,-1),0.4,colors.white), ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
      ("ALIGN",(1,1),(3,-1),"CENTER"),
      ("BACKGROUND",(0,1),(0,-1),LIGHT)] + [
      ("BACKGROUND",(j,i),(j,i),heat_color(bykey[(regions[i-1], bands[j-1])]))
      for i in range(1,len(regions)+1) for j in (1,2,3)]))
    E += [hm, Spacer(1, 6),
          P("Heat-map reading: the highest estimated cell is North America large firms; the lowest are Latin American and sub-Saharan African SMEs, where no primary survey was located. The index deliberately rewards firm size because the source evidence on no-technology use is strong [7]. It should be used to prioritise where to look for evidence, not to claim a measured market share.", BODY),
          P("6.1 Sensitivity", H2),
          P("Changing the P/S/E weights to 0.40/0.40/0.20 shifts cells by two to nine points (mean 6.5); large-firm cells rise most because the S score is higher. Dropping E and renormalising the other two weights shifts cells by up to eight points (mean 3.9), with the largest changes in low-enablement regions. The ranking of the three firm-size bands is invariant to any positive weights because S increases monotonically from SME to large. Exact arithmetic is in Appendix A; the CSV allows any alternative weighting to be recomputed.", BODY)]

    # ---------- Case studies ----------
    E += [PageBreak(), P("7. Documented ROI and incident-reduction cases", H1),
          P("Eighteen cases are listed in Table 3. 'Independent' means regulator, peer-reviewed or insurer research; 'vendor-reported' means a company case study used only as case evidence. Methodology notes state design and caveats. A positive result in a single case does not establish causality.", BODY),
          P("Table 3. Case-study table (continued on next pages). Source numbers refer to Appendix B.", CAP), Spacer(1, 3)]
    head = ["ID","Region / band","Sensor class","Reported outcome","Value","Yr","Src","Method note"]
    cdata = [[cell(x,TH) for x in head]]
    for n, c in enumerate(cases, 1):
        cid = "CS%02d" % n
        cdata.append([cell(cid,TINY), cell(c["region"]+"; "+c["firm_band"],TINY),
                      cell(c["sensor_class"],TINY), cell(c["metric"],TINY),
                      cell(c["value"]+" "+c["unit"],TINY), cell(c["year"],TINY),
                      cell(c["source_id"],TINY), cell(c["notes"],TINY)])
    ct = LongTable(cdata, colWidths=[25,76,72,96,64,22,25,75], repeatRows=1)
    ct.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY), ("TEXTCOLOR",(0,0),(-1,0),colors.white),
      ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"), ("FONTSIZE",(0,0),(-1,0),6.3),
      ("VALIGN",(0,0),(-1,-1),"TOP"), ("GRID",(0,0),(-1,-1),0.3,colors.HexColor("#AEBEC8")),
      ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    E += [ct, Spacer(1, 8),
          P("7.1 What the cases support", H2),
          P("Process metrics dominate. EU-OSHA's cases document changes in unsafe events, alarm rates and exposure management [6,31]; NIOSH's field test documents alarm precision, not crashes avoided [17]; the IMU and helmet studies document classification or detection performance [33,34]. Only the Zurich/Arrowsight underwriting study offers a comparative insurance outcome, and it is non-randomised and insurer-reported [19]. Vendor results [20-22] are directionally consistent with the independent evidence but are not independently audited.", BODY),
          P("7.2 ROI arithmetic that can be checked", H2),
          P("Deloitte's adopter survey reports 79% positive ROI for wearables and 78% for IoT/smart sensors [10]. That is a perception measure, not a net-present-value calculation. A defensible firm-level test is: annual avoided loss = (baseline incident cost x measured reduction) and payback = installed cost / annual avoided loss + operating cost. HSE's unit costs (GBP 10,000 per injury, GBP 25,900 per new ill-health case) can seed the baseline where local data are absent [3]. The report does not publish an invented aggregate payback period because no source supplies the inputs for one.", BODY)]

    # ---------- Case-by-case appraisal ----------
    E += [PageBreak(), P("7.3 Case-by-case appraisal", H2),
          P("Each appraisal restates what the cited design can and cannot support. Numbers are those in Table 3 and the companion CSV; no additional outcome figures are introduced here.", SMALL)]
    appraisals = [
      "EU-OSHA's ergonomics programme reported employer estimates of 30-70% reductions in risks and work-related injuries after wearable posture systems. The design combined desk research with short interviews at providers and user firms, so the effect is self-reported and has no untreated comparator [6].",
      "The event-recognition case reported a 40% decrease in unsafe events and an 80% reduction in incidents over three months. It is one of the strongest named outcome claims in the independent evidence set, but it remains a single-case interview study without control or exposure adjustment [6].",
      "The smart-headband programme reported a 68% reduction in fatigue alarm rate, 97.7% effective self-management after alerts, and zero fatigue incidents across 3.5 years and about 1.1 million working hours [6,31]. Alarm-rate change is a process measure; the zero-incident claim is based on provider records and is not a controlled comparison.",
      "Smart insoles used for lone-worker protection improved emergency response in the EU-OSHA case set. No quantified incident reduction was published; the evidence supports a functional benefit, not a rate [6].",
      "Hazardous-gas sensors replaced periodic exposure measurement with continuous monitoring in an EU-OSHA case. The change in measurement frequency is documented; the resulting exposure or illness effect is not quantified [6].",
      "The UK HAVS monitoring case reports about 140,000 workers using the system. It demonstrates deployment scale rather than a reduction in vibration-related disease [6].",
      "The smart-armband case describes sensor data reaching cloud analytics and real-time dashboards. EU-OSHA records acceptance and functionality, but no controlled safety outcome [6].",
      "The smart control centre has been standard company-wide practice since 2023 across more than 40 countries [6]. This is the clearest evidence of an organisation sustaining a digital safety system; it is not evidence that the system caused a reduction in injuries.",
      "Assisted-reality remote audits reduce the need for travel and allow specialist OSH assessment at distance [6]. The case report does not quantify audit cost or incident effects.",
      "NIOSH's instrumented field test on a grader and water truck measured 55 true and 54 nuisance alarms with three false alarms and two missed detections in 30 grader hours; the truck logged six true and six nuisance alarms with no false or missed detections in 10 hours [17]. Alarm burden is the transferable lesson; the study explicitly did not test crash reduction.",
      "The NIOSH FACE archival review judged 29% of 251 construction fatalities potentially preventable with real-time proximity or posture alerts [18]. This is a counterfactual expert judgement on narratives, not an observed intervention effect.",
      "Zurich's three-year New York underwriting study compared nine camera-coached projects with 12 without cameras during comparable high-risk phases and reported more than a 50% lower claims frequency [19]. Non-random project selection and insurer reporting are the main limitations; safety compliance rose from about 70% to 97-100% in the programme [19].",
      "The Singapore vendor case reports a tenfold safety score improvement and more than 7,000 working hours saved after deploying vision AI and IoT modules on existing CCTV [20]. Company-reported, with no independent audit or control site.",
      "The Saudi vendor case reports 63% fewer medical emergencies, 4,800 lost hours avoided and 95% heat-protocol compliance across more than 15,000 workers between May and September 2025 [21]. The figures are company-reported and seasonal confounding cannot be excluded.",
      "The Hong Kong LiDAR case reports more than 3,200 hours saved and a 60% reduction in rework [22]. The outcome is operational rather than an injury measure; it illustrates ROI channels beyond incident avoidance.",
      "The Pakistan PLS-SEM study (188 questionnaires, 114 valid) reports positive standardised paths for environmental monitoring 0.380, safety monitoring 0.369, equipment management 0.343 and predictive analytics 0.222 [13]. Associations in a cross-sectional developing-country sample are not causal effects.",
      "The Korean IMU prototype classified construction activities with accuracy above 90% using 50 trials per action at 15 Hz [33]. It establishes technical feasibility for automated activity recognition, not injury reduction.",
      "The Malaysian smart-helmet prototype integrates gas, temperature and light sensors and was tested in simulated conditions and on active sites [34]. Alert function is demonstrated; no incident-rate comparison was reported."]
    for n, (c, a) in enumerate(zip(cases, appraisals), 1):
        E += [P("CS%02d - %s" % (n, c["metric"]), H3), P(a, BODY)]

    # ---------- Barriers ----------
    E += [PageBreak(), P("8. Top five adoption barriers, ranked", H1),
          P("Ranking rule: number of independent sources supporting the barrier, weighted by the strength of the reported signal (survey share, factor loading or expert priority). The order is an analyst judgement; the evidence for each rank is cited. All five barriers named in the brief are retained even where the evidence is thin.", BODY)]
    barriers = [
      ("1","Cost amortisation and uncertain ROI",
       "42% of Deloitte respondents cited cost as a barrier and 22% lack of budget [10]; 90% of US contractors in the 2019 Dodge/Triax survey had no innovation budget and only 19% budgeted data analytics [11]; 55% of small firms used no emerging technology in 2023 [7]. Thin project margins and short-duration work prevent amortisation [24]."),
      ("2","Connectivity in subterranean and remote sites",
       "A fuzzy-Delphi study of Hong Kong experts ranks the need for an offline sensor network as a distinct barrier: underground or isolated sites lose Wi-Fi/GPRS and cannot upload data or receive commands [15]. EU-OSHA notes that mines and farms often lack permanent connectivity [6]. Tunnel measurements document severe attenuation and the need for purpose-designed LoRaWAN/ZigBee deployment [23]."),
      ("3","Worker resistance, privacy and alarm burden",
       "46% of surveyed US labour would not voluntarily use biometric wearables and 59% would not use location trackers [16]. Fuzzy Delphi ranks productivity reduction from wearables as the top barrier and identifies privacy and low reliance on new technology [15]. The Saudi PCA extracts a distinct worker-acceptance factor containing training, transparency and resistance items [14]. NIOSH's field test recorded 54 nuisance alarms against 55 true alarms on a grader, illustrating how alarm design can erode acceptance [17]."),
      ("4","Legacy data integration and interoperability",
       "Lack of integration between sensor systems and information modelling is an explicit barrier [15]. A 2025 study of English projects found retrofitting monitoring systems into older assets and incompatible data standards persistent obstacles [24]. The 2024 IoT SEM study lists interoperability, data integration and legacy systems among continuing constraints [13]. Deloitte's adoption data show that firms without a digital strategy deploy fewer technologies [10]."),
      ("5","Insurance misalignment",
       "In the 2019 Dodge/Triax survey, 67% of contractors named lower insurance premiums as the main appeal of risk-mitigation technology, yet budget gatekeepers required proof of ROI, privacy and internal capacity; only 19% budgeted analytics [11]. AXA XL's 2023 index found worker wearables among lagging technologies despite large loss exposure [12]. The 2025 Zurich/Arrowsight study shows the alignment beginning to appear in underwriting, but it remains a single insurer programme [19].")]
    for rank, title, text in barriers:
        E += [P("Rank %s - %s" % (rank, title), H3), P(text, BODY)]
    E += [Spacer(1,4), hline(),
          P("Why connectivity outranks insurance: connectivity and worker acceptance appear in independent, multi-method evidence including field measurement; insurance misalignment is well articulated but supported by fewer and less recent studies. This ordering would change if a multi-insurer pricing study became available.", CAP)]

    # ---------- Barrier evidence matrix ----------
    E += [PageBreak(), P("8.1 Barrier evidence matrix", H2),
          P("Table 5. Evidence behind the ranking. 'Independent' counts public-sector or peer-reviewed sources; vendor cases are excluded from the count.", CAP), Spacer(1, 3)]
    bmat = [["Rank / barrier","Independent sources","Strongest reported signal","Transferability","Main caveat"],
      ["1 Cost amortisation","[7,10,11,24]","42% cost and 42% skills barriers in a 933-business survey [10]; 90% with no innovation budget in 2019 [11]; 55% of small firms with no emerging tech in 2023 [7]","High across income groups","Cost is usually reported as a perception, not a measured payback gap"],
      ["2 Connectivity","[15,23,6]","Fuzzy Delphi identifies offline sensor networks as a distinct requirement [15]; tunnel attenuation measured in [23]","High for underground, mining, remote and high-rise work","Evidence is technical and engineering-led rather than survey-based"],
      ["3 Worker resistance","[14,15,16,17]","46% unwilling to use biometric and 59% location-tracking wearables [16]; nuisance alarms 54 vs 55 true alarms on a grader [17]","High, with local norms affecting privacy attitudes","Willingness surveys and alarm counts are proxies for actual refusal"],
      ["4 Legacy integration","[13,15,24,10]","Lack of integration explicitly ranked in Hong Kong expert study [15]; interoperability and legacy systems in [13,24]","High in firms with existing BIM and safety systems","Seldom quantified as a cost or delay percentage"],
      ["5 Insurance misalignment","[11,12,19]","67% cite premium reduction as the main appeal [11]; wearables lag in the 2023 insurer index [12]; one insurer now ties cameras to underwriting [19]","Medium; depends on national insurance design","Only one published comparative insurer programme"]]
    bmt = LongTable([[cell(c, TH if i == 0 else TINY) for c in r] for i, r in enumerate(bmat)],
                    colWidths=[92,68,138,90,107], repeatRows=1)
    bmt.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY),("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#AEBEC8")),
      ("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    E += [bmt, Spacer(1, 7),
          P("Sensitivity of the rank: insurance misalignment would rise if more insurers published comparative pricing studies; connectivity would fall in markets dominated by open, well-covered urban sites. The ordering is therefore a generalised evidence judgement, not a universal law [7,10,11,12,13,14,15,16,17,19,23,24].", BODY)]

    # ---------- Enablers ----------
    E += [PageBreak(), P("9. Top three enablers, ranked", H1)]
    enablers = [
      ("1","Firm digital strategy with training and champions",
       "Deloitte's 2024 survey found businesses with an organisation-wide digital strategy used on average 4.3 more technologies than those without; 42% cited digital-skills gaps and 42% cited cost as adoption barriers [10]. Technical training ranks among the highest-priority barriers in the Hong Kong fuzzy-Delphi study [15]; the Saudi PCA extracts a worker-acceptance factor with strong loadings for training design and transparency [14]. EU-OSHA's implementation guide recommended participative design, competence building and worker information from the outset [32]."),
      ("2","Regulatory, client and insurer pull",
       "EU-OSHA's smart control centre became standard company-wide practice across 40+ countries [6]; an EU regulatory timetable is fixed through 2028 [27,28]; OSHA's heat standard remains pending [25,26]. Insurers now commission comparative evidence [19], and 67% of contractors historically saw premium reduction as the strongest incentive [11]. Demand-side pull converts a pilot into a maintained system."),
      ("3","Interoperable, privacy-by-design data architecture",
       "The SEM study identifies data integration, APIs and common protocols as value drivers alongside security and privacy [13]; EU-OSHA's case programme shows that transparent data rules and worker involvement determine acceptance [6,32]. Fuzzy Delphi ranks standardisation and interoperability among the weaker but real constraints [15]. Practical design consequences are offline-first gateways [23], alert thresholds that minimise nuisance alarms [17], and role-based access to worker-level data [14,16].")]
    for rank, title, text in enablers:
        E += [P("Enabler %s - %s" % (rank, title), H3), P(text, BODY)]
    E += [Spacer(1,6), P("Interaction: enabler 1 is necessary but not sufficient. Without enabler 2 the business case remains voluntary; without enabler 3 the data cannot be trusted or acted on, and worker resistance returns [6,10,13,15].", BODY)]

    # ---------- Enabler sequencing ----------
    E += [PageBreak(), P("9.1 Sequencing and interaction", H2),
          P("The three enablers are not interchangeable. Strategy without an architecture leaves data trapped in device dashboards; architecture without worker involvement reproduces the resistance measured by [14,16]; regulation without training converts a requirement into paperwork. A practical sequence, inferred from the cited cases and surveys rather than tested as a package, is:", BODY),
          B("Step 1 - Define the loss mode and data owner before selecting hardware. EU-OSHA's implementation guide frames this as risk assessment plus worker participation [32]."),
          B("Step 2 - Pilot with a measurable process outcome: alarm precision, unsafe-event count or heat-alert response. NIOSH's alarm accounting is a usable template [17]."),
          B("Step 3 - Build the integration layer first, with offline operation and role-based access; the barrier evidence makes this the common failure point [15,23,24]."),
          B("Step 4 - Publish the worker-data rule and train supervisors; acceptance factors in [14] and willingness figures in [16] make this a design requirement, not a communications afterthought."),
          B("Step 5 - Convert the pilot into a maintained system only when a client, insurer or regulator supplies an external reason to continue [19,27]."),
          P("This sequence is an analyst synthesis. No cited study randomised the enablers, so the ordering is a hypothesis for a contractor to test, not a validated protocol.", CAP)]

    # ---------- Regulatory outlook ----------
    E += [PageBreak(), P("10. Regulatory outlook: next 24 months", H1),
          P("Horizon: December 2026 to November 2028. Dates below are published policy facts; the effect on adoption is analyst interpretation. No cited instrument mandates the purchase of a particular safety sensor.", BODY)]
    reg = [["Date","Instrument / jurisdiction","What is fixed","Implication for sensor deployment"],
      ["2 Dec 2026","EU Platform Work Directive 2024/2831 [29]","Member States transpose rules on algorithmic management and data use in platform work","Sets a transparency benchmark for algorithmic worker data; direct construction coverage limited"],
      ["20 Jan 2027","EU Machinery Regulation 2023/1230 [28]","Applies to machinery placed on the EU market, including safety components with learning behaviour","Machine-vision proximity systems may need updated conformity evidence"],
      ["2 Aug 2026 / 2 Dec 2027 / 2 Aug 2028","EU AI Act [27]","General rules and enforcement powers apply from Aug 2026; Annex III high-risk rules from Dec 2027; product-embedded high-risk rules from Aug 2028. AI literacy applies since Feb 2025; workplace deployers must inform workers and representatives","Computer-vision safety tools that infer worker behaviour may fall within high-risk use; documentation, logging, human oversight and worker notice become design requirements"],
      ["Late 2026 / 2027 (targets)","US federal heat standard, RIN 1218-AD39 [25,26]","NPRM published 30 Aug 2024; hearings and post-hearing comments closed 30 Oct 2025; Unified Agenda targets supplemental NPRM Dec 2026 and final action Oct 2027","Heat monitoring may become evidence of plan implementation; the standard does not require wearables; sensors used for heat are currently rare (3% in the 2025 contractor survey [8])"],
      ["Ongoing 2026-2028","US construction enforcement [30]","Trenching and fall fatality reductions reported after focused enforcement; falls remain the dominant construction fatality mode [1]","Investment case remains strongest for fall, struck-by and proximity monitoring"],
      ["Ongoing 2026-2028","EU-OSHA implementation guidance and national OSH systems [5,6,32]","Guidance on smart digital systems, worker participation and transparency; campaign priorities shift to mental health","Procurement questions increasingly ask how worker data are governed, not only whether a device works"]]
    rt = LongTable([[cell(c, TH if i == 0 else TINY) for c in r] for i, r in enumerate(reg)], colWidths=[78,112,142,163], repeatRows=1)
    rt.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),
      ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,0),6.3),
      ("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#AEBEC8")),("VALIGN",(0,0),(-1,-1),"TOP"),
      ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    E += [rt, Spacer(1,8),
          P("10.1 Analyst forecast", H2),
          P("Most likely: documentation burden rises before demand mandates arise. Vendors that can show data lineage, human oversight and worker notice will have an advantage in EU projects; US momentum is more likely to come from insurer underwriting and state heat rules than from a federal sensor mandate. Least likely by 2028: universal adoption. The 2025 US survey still showed only 7% frequent wearable use [8], and regulatory timelines do not by themselves create budgets [10,11].", BODY)]

    # ---------- Regulatory scenarios ----------
    E += [PageBreak(), P("10.2 Three scenarios to November 2028", H2),
          P("Table 6. Scenarios are analyst constructs. Probabilities are deliberately not assigned: the cited policy sources state dates, not adoption outcomes [25,26,27,28,29,30].", CAP), Spacer(1, 3)]
    scen = [["Scenario","Regulatory and market conditions","Plausible effect on adoption","Signals to watch"],
      ["A. Compliance pull","EU AI Act and Machinery obligations take effect as scheduled; US heat standard finalises in 2027; insurers expand comparative programmes","Documentation, worker notice and human oversight become procurement criteria; frequent use rises among large firms, smaller firms lag","EU harmonised standards; OSHA final rule text; insurer pricing circulars"],
      ["B. Voluntary drift","Federal heat rule slips beyond 2027; AI enforcement focuses on other sectors; insurers keep pilots local","Increases remain concentrated in large firms and high-value projects; the gap between any use and frequent use persists","CPWR/Dodge frequent-use share; Deloitte strategy and skills-gap figures"],
      ["C. backlash and retreat","Privacy disputes or alarm fatigue reduce acceptance; connectivity and integration costs remain high","Pilots stop after initial trial; worker-tracking features removed; process metrics replace injury-rate claims","Worker acceptance surveys [14,16]; nuisance-alarm ratios [17]; data-governance disputes"]]
    sct = LongTable([[cell(c, TH if i == 0 else TINY) for c in r] for i, r in enumerate(scen)],
                    colWidths=[92,152,130,121], repeatRows=1)
    sct.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY),("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#AEBEC8")),
      ("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    E += [sct, Spacer(1, 7),
          P("No scenario assumes a sensor mandate. The strongest documented policy lever in the sources is not a purchase requirement but a documentation and oversight requirement [27,28,32], plus insurer demand for evidence [19].", BODY)]

    # ---------- Conclusions ----------
    E += [PageBreak(), P("11. Conclusions and decision use", H1),
          P("For researchers: the literature supports process-level benefit and strong plausibility, but the injury-rate evidence base is small, skewed to large firms and often self-reported [6,18,19]. Report effect sizes with their designs attached.", BODY),
          P("For contractors: start from the critical loss mode, require frequent-use and alarm-quality metrics in any pilot, and budget integration and training as first-class costs. The CPWR/Dodge gap between 40% total use and 7% frequent use is the practical benchmark to beat [8].", BODY),
          P("For policymakers and insurers: the missing ingredient is comparable, audited outcome data. Insurer-linked comparative studies are the most promising route [19], provided their methods are published. The index in this report is a prioritisation tool, not evidence of a market rate.", BODY),
          P("For market entrants: do not treat the heat-map as a revenue forecast. Regions marked very-low confidence need primary survey work before any commitment.", BODY)]

    # ---------- Appendix A ----------
    E += [PageBreak(), P("Appendix A. Weighted index methodology", H1),
          P("A.1 Definition", H2),
          P("For region r and firm-size band s: Index(r,s) = round(0.55 x P(r) + 0.30 x S(s) + 0.15 x E(r)), on a 0-100 scale. P is the penetration anchor; S is firm-size readiness; E is the enablement score. Weights were chosen to keep measured survey evidence dominant, give structural size differences a material role, and prevent qualitative enablement from overriding data. They are analyst choices, not empirically estimated coefficients.", BODY),
          P("A.2 Inputs", H2),
          P("P: North America 40 [8]; UK and Ireland 20 [5,6]; EU-27 25 [5,6]; Australia/NZ 36 [10]; GCC 18 [14]; East Asia 25 [20,22]; developing Asia 12 [13,35]; Latin America 8 and sub-Saharan Africa 8 (no source; analyst floor). UK/EU/GCC/East Asia/developing Asia values are analyst translations of partial evidence, not measured rates.", BODY),
          P("S: SME 45, mid 69, large 87. Derived from CPWR/Dodge 2023 shares using no emerging technology - 55%, 31% and 13% respectively - as 100 minus the share [7]. The source's own bands (fewer than 20, 20-99, more than 100 employees) are mapped to the brief's bands (fewer than 50, 50-500, more than 500); this is an approximation and a limitation.", BODY),
          P("E: North America 80 [25,19]; UK 78 [2,6]; EU-27 85 [6,27,28,32]; Australia/NZ 75 [4,10]; GCC 60 [14,21]; East Asia 82 [20]; developing Asia 40 [13,35]; Latin America 30 and sub-Saharan Africa 25 (analyst judgement, no direct source). E scores regulatory/client/insurer pull on a 0-100 scale.", BODY),
          P("A.3 Worked example", H2),
          P("North America, large firms: 0.55 x 40 = 22.0; 0.30 x 87 = 26.1; 0.15 x 80 = 12.0; sum 60.1, rounded to 60. Developing Asia, SMEs: 0.55 x 12 = 6.6; 0.30 x 45 = 13.5; 0.15 x 40 = 6.0; sum 26.1, rounded to 26. All 27 cells are computed identically in the companion CSV; column 'notes' records P, S and E per cell.", BODY),
          P("A.4 Colour scale", H2),
          P("Heat-map colours: green 55-100, light green 45-54, yellow 35-44, orange 25-34, red below 25. Thresholds are analyst choices for readability.", BODY),
          P("A.5 Replication steps", H2),
          P("(1) Keep the CSV beside the generator. (2) Run /usr/bin/python3 source_cmx2g64bo0174kc2pkj7fgtob.py with reportlab 5.1.0. (3) Verify with pypdf 7.2.0: page count, extracted headings and the presence of '60' in the North America large-firm cell. (4) To test another weighting, edit weights in the CSV method rows and recompute index_cell values as in A.1.", BODY)]

    # ---------- Appendix B ----------
    E += [PageBreak(), P("Appendix B. Numbered source list", H1),
          P("All URLs were accessed during compilation in November 2026. Source types are stated in the title where relevant. Vendor sources (20-22) are used only as case evidence.", SMALL), Spacer(1,4)]
    sdata = [[cell(str(n),TINY), cell(t + "<br/><font color='#5B6B78'>" + u + "</font>", TINY)] for n,t,u in SOURCES]
    st = LongTable(sdata, colWidths=[20,475], repeatRows=1)
    st.setStyle(TableStyle([
      ("GRID",(0,0),(-1,-1),0.25,colors.HexColor("#C6D2D9")),
      ("VALIGN",(0,0),(-1,-1),"TOP"),
      ("ROWBACKGROUNDS",(0,0),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    E += [st, Spacer(1,8),
          P("Cross-reference map: injury burden [1-4]; taxonomy and case evidence [6,13,17,18,19,20,21,22,23,33,34]; adoption surveys [5,7,8,9,10,11,12,14,35]; barriers [7,10,11,13,14,15,16,17,23,24]; enablers [6,10,13,14,15,19,27,32]; regulatory outlook [25,26,27,28,29,30].", CAP)]

    # ---------- Appendix C and D ----------
    E += [PageBreak(), P("Appendix C. Annotated source register", H1),
          P("Evidence tier is an analyst classification of what each source can support. It is not a quality score for the publication itself. Vendor material is confined to case evidence.", SMALL), Spacer(1, 4)]
    tiers = {}
    for n in range(1, 36):
        if n in (1,2,3,4,5): tiers[n] = "public statistics; high for stated counts"
        elif n in (6,31,32): tiers[n] = "EU-OSHA case programme; medium-high, purposive"
        elif n in (7,8,9): tiers[n] = "industry contractor survey; medium, self-report"
        elif n == 10: tiers[n] = "consultancy business survey; medium, not safety-specific"
        elif n == 11: tiers[n] = "trade press reporting a 135-contractor survey; medium"
        elif n == 12: tiers[n] = "insurer maturity index; medium-low"
        elif n in (13,14,15,16,18,24,33,34,35): tiers[n] = "peer reviewed; medium, design-dependent"
        elif n == 17: tiers[n] = "NIOSH field measurement; high for alarm metrics"
        elif n == 19: tiers[n] = "insurer underwriting study; medium, non-randomised"
        elif n in (20,21,22): tiers[n] = "vendor case study; low, company-reported"
        elif n in (23,): tiers[n] = "peer reviewed propagation study; medium"
        elif n in (25,26): tiers[n] = "regulator docket; high for policy dates"
        elif n in (27,28,29): tiers[n] = "EU law / official register; high"
        elif n == 30: tiers[n] = "regulator news release; high"
        else: tiers[n] = "supporting source; medium"
    uses = {}
    for n in range(1,36):
        if n <= 4: uses[n] = "harm and cost baseline"
        elif n <= 6: uses[n] = "European adoption and cases"
        elif n <= 12: uses[n] = "adoption surveys and barriers"
        elif n <= 18: uses[n] = "case evidence and worker acceptance"
        elif n <= 24: uses[n] = "case outcomes and technical constraints"
        elif n <= 30: uses[n] = "regulatory outlook"
        else: uses[n] = "case details and implementation guidance"
    adata = [[cell("ID",TH), cell("Evidence tier and use",TH), cell("Named source",TH)]]
    for n, t, u in SOURCES:
        adata.append([cell(str(n),TINY),
                      cell(tiers[n] + "<br/><font color='#5B6B78'>" + uses[n] + "</font>", TINY),
                      cell(t, TINY)])
    at = LongTable(adata, colWidths=[20,175,300], repeatRows=1)
    at.setStyle(TableStyle([
      ("BACKGROUND",(0,0),(-1,0),NAVY),("GRID",(0,0),(-1,-1),0.25,colors.HexColor("#C6D2D9")),
      ("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
      ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
      ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    E += [at, Spacer(1, 8),
          P("Appendix D. Glossary and replication checklist", H1),
          P("Adoption / penetration: share of firms or businesses using a technology at all. It is not the share of workers wearing devices. Frequent use: share using a technology frequently or very frequently; this is consistently much lower than any use in [7,8]. Analyst estimate: a value produced by this report's arithmetic or judgement, never a measured penetration rate. Index: 0.55P + 0.30S + 0.15E, rounded. P: regional penetration anchor. S: firm-size readiness. E: enablement score. RTLS: real-time locating system. IMU: inertial measurement unit. HAVS: hand-arm vibration syndrome. FACE: NIOSH Fatality Assessment and Control Evaluation programme. ESENER: EU-OSHA Enterprise Survey on New and Emerging Risks. TAMI: AXA XL Tech Adoption Maturity Index. BIM: building information modelling.", BODY),
          P("Checklist for reproduction", H2),
          B("Confirm reportlab 5.1.0 and pypdf 7.2.0 with /usr/bin/python3."),
          B("Place the CSV beside source_cmx2g64bo0174kc2pkj7fgtob.py; the generator reads only that CSV and its own SOURCES list."),
          B("Run the generator; it asserts 27 index cells and at least 12 cases before writing the PDF."),
          B("Verify page count, extracted headings, the weighted-index worked example and the presence of all 35 source URLs with pypdf."),
          B("To test an alternative weighting, change the three method_input rows and the 27 index_cell values in the CSV, then rerun."),
          P("No Bountix submission, credential use or external state change is part of this workflow.", CAP)]

    doc.build(E)
    print("built", PDF, "sources", len(SOURCES), "cases", len(cases), "index cells", len(idx))

if __name__ == "__main__":
    build()
