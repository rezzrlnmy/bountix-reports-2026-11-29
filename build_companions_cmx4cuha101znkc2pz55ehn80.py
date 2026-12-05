#!/usr/bin/env python3
# Companion files for the Bountix EV report: honest workbook (no fabricated survey responses)
# and a 10-slide executive deck. No funds, credentials or fieldwork used.
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak

BASE = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx4cuha101znkc2pz55ehn80"
NAVY = colors.HexColor("#12263A"); TEAL = colors.HexColor("#0E6B6B")
LIGHT = colors.HexColor("#EAF0F4"); LINE = colors.HexColor("#B9C6CE")

wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Read me"
rows = [
 ["Field", "Value"],
 ["Report", "EV Charging Readiness and Consumer Adoption Gaps in Southeast Asian Metropolitan Markets, 2024-2028"],
 ["Bounty / order", "cmx4cuha101znkc2pz55ehn80"],
 ["Prepared", "3 December 2026"],
 ["Survey fieldwork", "NOT COMMISSIONED. No respondent-level data are included. The 'Survey instrument' sheet is a blank protocol, not a dataset."],
 ["Charger data", "Only named public figures are entered. Cells marked 'no reliable public figure identified' are evidence statements, not zeros."],
 ["Estimates", "Modelling inputs are labelled 'assumption'. Derived metrics are labelled 'author's calculation'."],
 ["Sources", "21 numbered public sources, 2015-2025, on the 'Assumptions & sources' sheet."],
 ["Use", "Screening and evidence trail only. Not investment advice."],
]
for r in rows: ws.append(r)
ws["A1"].font = Font(bold=True); ws.column_dimensions["A"].width = 24; ws.column_dimensions["B"].width = 110
for row in ws.iter_rows(min_row=2):
    row[1].alignment = Alignment(wrap_text=True, vertical="top")

ws2 = wb.create_sheet("Survey instrument")
instr = [
 ["QID", "Module", "Question", "Type", "Scale / options", "Notes"],
 ["S1", "Screening", "Do you own or lease a battery-electric or plug-in hybrid vehicle?", "Yes/No", "Yes, No", "Screen out No"],
 ["S2", "Screening", "Have you charged the vehicle in the past 90 days?", "Yes/No", "Yes, No", "Screen out No"],
 ["S3", "Vehicle", "How did you acquire the vehicle?", "Single choice", "Purchased, Leased, Fleet/company, Other", "Quota variable"],
 ["S4", "Vehicle", "Vehicle model and year (optional)", "Text", "-", "Anonymised"],
 ["S5", "Charging access", "Where do you charge most often? (multiple choice)", "Multi-select", "Home, Work, Public fast, Public slow, Other", "Access barrier"],
 ["S6", "Convenience", "Rate convenience of your current charging arrangement (1 = very difficult, 7 = very convenient)", "Scale", "1-7", "Primary outcome"],
 ["S7", "Convenience", "How often do you wait, travel beyond your usual route, or fail to charge?", "Single choice", "Never, Rarely, Sometimes, Often, Always", "Friction measure"],
 ["S8", "WTP", "Maximum monthly premium you would pay for guaranteed fast-charge access at your usual destinations", "Price ladder", "0, 50, 100, 150, 200, 300, 500 local currency units", "WTP; local currency per market"],
 ["S9", "Range anxiety", "How much does range uncertainty affect your purchase or lease decision?", "Scale", "1-5", "Barrier 1/2"],
 ["S10", "Information", "Where do you usually learn about charging?", "Multi-select", "Utility, Dealer, App, Social media, Other", "Comms"],
]
for r in instr: ws2.append(r)
for c in ws2[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="12263A")
for col, w in zip("ABCDEF", [8, 16, 70, 16, 46, 30]): ws2.column_dimensions[col].width = w

ws3 = wb.create_sheet("Charger geography")
geo = [
 ["City", "Country", "Metric", "Value", "Period", "Source key", "City-level?", "Data status"],
 ["Bangkok", "Thailand", "Public charging points (national)", "11,467 (5,685 AC / 5,782 DC)", "Dec 2024", "EVAT/RB 2025", "No", "National figure; no city count identified"],
 ["Bangkok", "Thailand", "Public charging outlets (national)", "10,846 outlets at 3,175 locations", "Aug 2024", "ADB 2025", "No", "National figure"],
 ["Jakarta", "Indonesia", "Public fast-slow charging stations (city)", "532 SPKLU, 300 fast", "22 Jul 2025", "KatadataOTO 2025", "Yes", "Utility disclosure"],
 ["Jakarta", "Indonesia", "Public charging (national)", "3,233 SPKLU + 9,956 SPLU", "2024", "PLN/Katadata 2025", "No", "National figure"],
 ["Manila", "Philippines", "Public charging stations (national)", "912", "31 Mar 2025", "DOE 2025", "No", "National; NCR concentration stated"],
 ["Manila", "Philippines", "Active charging points (national)", "992 (450 AC / 60 DC / 482 BSS)", "Aug 2025", "CarGuide 2025", "No", "National; BSS included"],
 ["Ho Chi Minh City", "Vietnam", "Captive charging ports (national)", "150,000 (VinFast)", "2024", "RoW 2024", "No", "Captive; not public-neutral"],
 ["Ho Chi Minh City", "Vietnam", "Public stations (national)", "2,500-3,000", "2024", "GTJA 2025", "No", "National; brand-dominated"],
 ["Kuala Lumpur", "Malaysia", "Public charging stations (city)", "675", "Jun 2024", "MIDA 2024b", "Yes", "MITI state/territory count"],
 ["Kuala Lumpur", "Malaysia", "Public charging stations (national)", "3,354 (956 DC / 2,398 AC)", "Oct 2024", "MIDA 2024c", "No", "National"],
 ["Singapore", "Singapore", "Charging points (national)", "19,000 (2024); 24,000+ (30 Sep 2025)", "2024-2025", "LTA 2025", "No", "National registry"],
 ["Hanoi", "Vietnam", "Public charging (national)", "150,000 captive ports; 2,500-3,000 public stations", "2024", "RoW 2024; GTJA 2025", "No", "National; no city split"],
 ["Phnom Penh", "Cambodia", "Public charging stations (national)", "21 stations, 27 fast machines", "Early 2024", "Kiripost 2025", "No", "National; 18 locations Jun 2024"],
 ["Davao City", "Philippines", "Public charging (national)", "912 stations; 992 active points", "2025", "DOE 2025; CarGuide 2025", "No", "National; no city count identified"],
 ["Yogyakarta", "Indonesia", "Public charging (national)", "3,233 SPKLU + 9,956 SPLU", "2024", "PLN/Katadata 2025", "No", "National; no city count identified"],
 ["All ten", "Region", "Regional EV sales share", "9% (2024); 25% by 2030 (STEPS)", "2024/2030", "IEA 2025", "No", "Regional"],
]
for r in geo: ws3.append(r)
for c in ws3[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="12263A")
for col, w in zip("ABCDEFGH", [18, 14, 42, 42, 16, 20, 12, 44]): ws3.column_dimensions[col].width = w
for row in ws3.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")

ws4 = wb.create_sheet("Assumptions & sources")
src = [
 ["#", "Source", "Year", "URL", "Use in report"],
 [1, "IEA, Global EV Outlook 2025", 2025, "https://www.iea.org/reports/global-ev-outlook-2025", "Regional context, targets, charging stock"],
 [2, "ADB, Accelerating Thailand's E-Mobility Transition 2025-2035", 2025, "https://www.adb.org/sites/default/files/publication/1109271/thailand-e-mobility-transition-2025-2035.pdf", "Thailand outlet base"],
 [3, "Y. Laoonual, EV in ASEAN and Thailand, UNESCAP", 2024, "https://www.unescap.org/sites/default/d8files/2024-12/EV%20in%20ASEAN%20and%20Thailand%20by%20Prof%20Yossapong%20Laoonual,%20KMUTT.pdf", "Country targets"],
 [4, "Roland Berger / EVAT, EV Charging Index 2025 (Thailand)", 2025, "https://www.rolandberger.com/en/insights/publications/study/ev-charging-index-2025-expert-insight-from-thailand", "Thailand Dec 2024 points"],
 [5, "MIDA, 2,214 chargers installed (20 Mar 2024)", 2024, "https://www.mida.gov.my/mida-news/miti-maintains-10000-ev-chargers-target-by-2025-2214-installed-so-far/", "Malaysia Q1 2024"],
 [6, "MIDA, 2,585 units (25 Jun 2024)", 2024, "https://www.mida.gov.my/mida-news/2585-ev-charging-units-installed-as-of-june-25-2024-miti/", "Malaysia; Kuala Lumpur 675"],
 [7, "MIDA, Powering the Future (Oct 2024)", 2024, "https://www.mida.gov.my/powering-the-future-accelerating-malaysias-ev-charging-revolution-for-sustainable-mobility/", "Malaysia 3,354 stations"],
 [8, "DOE Philippines, 912 stations (1 Apr 2025)", 2025, "https://doe.gov.ph/press-releases/ph-expands-ev-charging-infrastructure-stronger-regulations-and-public-consultation", "Philippines 912; CREVI"],
 [9, "CarGuide.PH, State of the Philippine EV Industry (28 Aug 2025)", 2025, "https://www.carguide.ph/2025/08/the-state-of-philippine-ev-industry-as.html", "992 active points; DC/BSS mix"],
 [10, "DOTr Philippines, UNESCAP event document (2025)", 2025, "https://www.unescap.org/sites/default/d8files/event-documents/Session2.3_DoTR_Mr.Zion_.pdf", "533 AC / 89 DC / 482 BSS; 40,656 EVs"],
 [11, "LTA, Land Transport Statistics 2024/2025", 2025, "https://www.lta.gov.sg/content/dam/ltagov/who_we_are/statistics_and_publications/report/pdf/LTA_SR2425.pdf", "Singapore 19,000 / 24,000"],
 [12, "LTA / PowerEVeryMove", 2025, "https://www.powereverymove.gov.sg/", "One-third of new registrations EV"],
 [13, "PLN data via Katadata, EV infrastructure 2024", 2025, "https://databoks.katadata.co.id/en/transportation-logistics/statistics/67ad5a23516d4/number-of-electric-vehicle-infrastructure-in-2024", "3,233 SPKLU + 9,956 SPLU"],
 [14, "KatadataOTO, Jakarta 532 SPKLU (22 Jul 2025)", 2025, "https://auto.katadata.co.id/car/to-encourage-electric-vehicle-use-jakarta-to-add-more-ev-charging-stations-19672", "Jakarta city count"],
 [15, "Rest of World, Vietnam charging network (5 Dec 2024)", 2024, "https://restofworld.org/2024/vietnam-ev-charging-network-expansion-landowners/", "150,000 captive ports"],
 [16, "GTJA/AVIT, Vietnam auto and consumer trends (Aug 2025)", 2025, "https://gtht.com.vn/wp-content/uploads/2025/08/EN-GTJASVN-RS_VIETNAM-AUTO-AND-MOTOR-SECTOR_POLICY-AND-CONSUMER-TREND-LEVERAGE_AUG-2025.pdf", "97,000 sales; 2,500-3,000 public stations"],
 [17, "Kiripost, Building Cambodia's EV ecosystem", 2025, "https://kiripost.com/stories/building-cambodias-electric-vehicle-ecosystem", "21 stations / 27 fast machines"],
 [18, "Cambodia Tribune, 2,253 EVs in 2024", 2025, "https://cambodiatribune.com/mpwt-registers-2253-evs-in-2024-marking-a-620-percent-increase/", "2,253 registrations; +620%"],
 [19, "Vietstock, 1,614 EVs as of Jun 2024", 2024, "https://en.vietstock.vn/2024/07/cambodia-registers-1614-electric-vehicles-as-of-june-2024-114-571248.htm", "18 locations; 1,614 EVs"],
 [20, "VnEconomy, potential of Vietnam's EV market", 2025, "https://en.vneconomy.vn/potential-of-electric-vehicle-market-in-vietnam.htm", "8,000 / 37,800 / ~90,000 units"],
 [21, "ASEAN Energy, PLN 299% increase (2025)", 2025, "https://aseanenergy.org/news-clipping/plns-ev-charging-stations-increased-by-299-percent-in-2024/", "299% growth; 1,229 in 2024"],
]
for r in src: ws4.append(r)
for c in ws4[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="12263A")
for col, w in zip("ABCDE", [6, 60, 8, 80, 50]): ws4.column_dimensions[col].width = w
for row in ws4.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")

wb.save(BASE + "_workbook.xlsx")
print("workbook written")

# 10-slide deck
DW, DH = landscape(A4)
doc = BaseDocTemplate(BASE + "_deck.pdf", pagesize=(DW, DH),
    leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=14*mm,
    title="EV charging readiness - executive summary", author="Bountix research desk")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="n")

def bg(canv, d):
    canv.saveState(); canv.setFillColor(NAVY); canv.rect(0, DH-22*mm, DW, 22*mm, stroke=0, fill=1)
    canv.setFillColor(colors.white); canv.setFont("Helvetica-Bold", 10)
    canv.drawString(18*mm, DH-14*mm, "BOUNTIX | EXECUTIVE SUMMARY | cmx4cuha101znkc2pz55ehn80")
    canv.setFontSize(8); canv.drawRightString(DW-18*mm, DH-14*mm, "Southeast Asian metro EV readiness, 2024-2028")
    canv.setStrokeColor(LINE); canv.line(18*mm, 12*mm, DW-18*mm, 12*mm)
    canv.setFont("Helvetica", 7.5); canv.setFillColor(colors.HexColor("#4A5A66"))
    canv.drawString(18*mm, 8*mm, "Public sources only; estimates and assumptions labelled. Not investment advice.")
    canv.drawRightString(DW-18*mm, 8*mm, "Slide %d of 10" % d.page)
    canv.restoreState()

doc.addPageTemplates([PageTemplate(id="d", frames=[frame], onPage=bg)])
st_t = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=NAVY)
st_s = ParagraphStyle("s", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#4A5A66"))
st_b = ParagraphStyle("b", fontName="Helvetica", fontSize=10.5, leading=14, alignment=4)
st_h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=14, leading=17, textColor=TEAL, spaceAfter=4)
S = []
def slide(title, subtitle, bullets, foot="", pagebreak=True):
    S.append(Paragraph(title, st_t)); S.append(Spacer(1, 2*mm)); S.append(Paragraph(subtitle, st_s)); S.append(Spacer(1, 3*mm))
    data = [[Paragraph("<b>%d.</b> %s" % (i+1, b), st_b)] for i, b in enumerate(bullets)]
    t = Table(data, colWidths=[doc.width])
    t.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0),
        ("TOPPADDING", (0,0), (-1,-1), 2.2), ("BOTTOMPADDING", (0,0), (-1,-1), 2.2)]))
    S.append(t)
    if foot: S.append(Spacer(1, 3*mm)); S.append(Paragraph(foot, ParagraphStyle("f", parent=st_s, fontSize=8)))
    if pagebreak: S.append(PageBreak())

slide("Ten cities, one question", "Where is public charging investment sufficient, and where are private operators underperforming?", [
 "Bangkok, Jakarta, Manila, Ho Chi Minh City, Kuala Lumpur, Singapore, Hanoi, Phnom Penh, Davao City and Yogyakarta.",
 "Coverage: 2024-2028, with a Q1 2025 data cut-off and 2025 updates where published.",
 "Method: named public sources only; no primary fieldwork, no vendor-only claims.",
 "Deliverable: a 9-page desk report with a city matrix, three ranked barriers and two opportunity windows.",
 "Companion files: this deck and an evidence workbook (no fabricated survey responses).",
], "Report: bountix_cmx4cuha101znkc2pz55ehn80.pdf")

slide("The market is small, compounding and regionally uneven", "Southeast Asia reached a 9% electric-car sales share in 2024", [
 "Global electric-car sales exceeded 17 million in 2024, above a 20% share [IEA 2025].",
 "Regional EV sales grew nearly 50% to 9% of all car sales; Thailand was 13%, Vietnam near 22% [IEA 2025; GTJA 2025].",
 "Stated policies imply 25% by 2030, or one in four cars; all segments approach 30% [IEA 2025].",
 "Two- and three-wheelers are the larger near-term prize: 250,000 Vietnam sales, ~105,000 Indonesia, 25,000+ Philippines [IEA 2025].",
 "The gap is not total demand; it is the speed and location of charging build-out.",
], "Sources: IEA 2025; GTJA 2025")

slide("National targets vs published stock", "Ambition is expressed as a share; supply as a count", [
 "Thailand: 11,467 points at Dec 2024; 12,000 DC outlets targeted by 2030 [EVAT/RB 2025; IEA 2025].",
 "Indonesia: 3,233 SPKLU + 9,956 SPLU in 2024; 30,000 stations targeted by 2030 [PLN/Katadata 2025; IEA 2025].",
 "Malaysia: 3,354 stations at Oct 2024, 33.54% of the 10,000-point 2025 target [MIDA 2024c].",
 "Philippines: 912 stations at 31 Mar 2025 and 992 active points at Aug 2025, against 7,300 by 2028 [DOE 2025; CarGuide 2025].",
 "Singapore: 19,000 points in 2024, 24,000+ by 30 Sep 2025, against 60,000 by 2030 [LTA 2025].",
], "Table 1 in the report gives the full national comparison")

slide("City matrix: only three cities have published city-level counts", "Missing is not zero", [
 "Jakarta: 532 SPKLU, 300 fast (Jul 2025); national 3,233 SPKLU + 9,956 SPLU [KatadataOTO 2025; PLN/Katadata 2025].",
 "Kuala Lumpur: 675 stations (Jun 2024); national 3,354 (Oct 2024) [MIDA 2024b; MIDA 2024c].",
 "Singapore: 24,000+ points islandwide (Sep 2025); 19,000 in 2024 [LTA 2025].",
 "Bangkok, Manila, Ho Chi Minh City, Hanoi, Phnom Penh, Davao and Yogyakarta: no reliable city-level count in the sources reviewed.",
 "National figures apply to the metro but are not a city stock; the report says so in every such cell.",
], "Data status is as important as the number")

slide("Original synthesis: DC share, not charger count, is the binding constraint", "Total counts rank markets differently from fast-charge readiness", [
 "Thailand: 5,782 DC of 11,467 points = 50.4% [EVAT/RB 2025].",
 "Malaysia: 956 DC of 3,354 = 28.5% [MIDA 2024c].",
 "Philippines: 60 DC of 992 active points = 6.0%; 11.8% of AC plus DC points [CarGuide 2025].",
 "Cambodia: 27 fast machines at 21 stations; Vietnam: 2,500-3,000 public stations behind 150,000 captive ports [Kiripost 2025; RoW 2024].",
 "Author's calculation from cited inputs. Public fast charging is the scarce layer; total stalls can rise while it stays flat.",
], "Synthesis is the report's contribution, not a single source's claim")

slide("Three barriers, ranked by severity", "Fast charge, home access, total cost", [
 "1. Fast-charge scarcity and poor DC share: measurable, cross-cutting, fixable in 24-36 months with anchors.",
 "2. Home and workplace charging access: broad and structural; Singapore's grant was capped at 3,500 chargers [MOT 2025].",
 "3. Total cost of ownership and tariffs: policy support is uneven (Indonesia VAT, Malaysia exemptions, Singapore ARF floor); no verified cross-city tariff dataset.",
 "Severity scores are author judgement, used only to order the discussion.",
 "Ranking is sensitive to future utilisation, access and tariff data.",
], "Barrier table is Table 3 in the report")

slide("Window A: corridor fast-charge hubs, Thailand-Vietnam", "Five sites, 20 x 150 kW ports, anchor-led", [
 "Rationale: Thailand had 5,458 fast outlets at Aug 2024 and a 12,000 DC target; Vietnam has 150,000 captive ports and 2,500-3,000 public stations [ADB 2025; IEA 2025; RoW 2024; GTJA 2025].",
 "Assumptions: USD 70,000 per port + USD 150,000 per site; 12%/18%/24% utilisation; USD 0.40/kWh; 35 kWh per session; opex 28%.",
 "Year-3 revenue USD 235,200; cumulative 3-year EBITDA USD 381,024 against USD 2.15m capex; no 3-year payback.",
 "Implication: phase the build, secure anchor tenants and power first, treat phase one as a strategic option.",
 "Sensitivity: +/-5 percentage points of utilisation moves year-3 revenue by about USD 49,000.",
], "All model inputs are assumptions, not quotes or forecasts")

slide("Window B: e-2W/e-LCV slow charging and aggregation, Jakarta and Metro Manila", "100 sites, 200 AC points", [
 "Demand: ~105,000 electric two-wheeler sales in Indonesia and 25,000+ in the Philippines in 2024 [IEA 2025].",
 "Supply: Indonesia's SPKLU grew from 1,081 to 3,233 in 2024; Jakarta had 532 SPKLU by Jul 2025 [PLN/Katadata 2025; KatadataOTO 2025].",
 "Philippines: 482 battery-swapping stations show two-wheeler energy logistics are already institutionalised [CarGuide 2025; DOE 2025].",
 "Assumptions: USD 1,200 per point + USD 3,000 per site; 6,000 kWh per point per year; USD 0.16/kWh; opex 35%.",
 "Year-3 revenue USD 192,000; cumulative 3-year EBITDA USD 324,480 against USD 540,000 capex; simple payback about four years.",
], "All model inputs are assumptions; replace with utility quotes before committing")

slide("Risks, data gaps and the next step", "The largest risk is evidentiary", [
 "National registries, different units and different update cycles; city-level data absent for seven of ten cities.",
 "Unobservable: utilisation, uptime, session length, tariffs and utility reserve margin.",
 "Definitional: outlets, points, ports, stations and battery-swap machines are not interchangeable.",
 "Next step: a shared site-level evidence protocol, quarterly refresh, 90-day registry and utility-capacity study.",
 "Then re-run the barrier ranking and replace utilisation assumptions with measured data.",
], "A shared protocol is cheaper than an inaccurate build-out")

slide("Recommendations and acceptance", "Ten actions, five evidence standards", [
 "1. Buy evidence before building; 2. prioritise DC density on corridors; 3. use anchor tenants; 4. treat two-wheelers separately.",
 "5. Fix home/work access through building and tenure policy; 6. do not use national targets as city commitments.",
 "7. Field the 300-respondent survey before setting tariffs; 8. build a quarterly evidence dashboard.",
 "9. Keep vendor claims in proportion; 10. re-test the ranking within 12 months.",
 "Acceptance: ten cities profiled, survey methodology included, two-source windows, no single-vendor claims, estimates labelled.",
], "The full report contains the source list, assumption labels and acceptance checklist")

doc.build(S)
print("deck written")
