#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: DTC specialty coffee market-entry study (VN, TH, AE, SA).
Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ibczd018hkc2pq3cyvtkr.py
All citations [n] map to SOURCES below; every URL is a real public named source.
"""
import os
import html
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)
from reportlab.graphics.shapes import Drawing, String, Rect
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PDF = os.path.join(OUT, "bountix_cmx2ibczd018hkc2pq3cyvtkr.pdf")
BID = "cmx2ibczd018hkc2pq3cyvtkr"
REPORT_DATE = "30 November 2026"

SOURCES = [
 (1, "Ho Chi Minh City Investment and Trade Promotion Centre (ITPC), Vietnam Customs Tariff Schedule 2026, Chapter 09",
     "https://itpc.hochiminhcity.gov.vn/documents/20624/1064302/Chapter+09.pdf/04958a25-08ed-4988-b666-5c1a99720686"),
 (2, "Government of Vietnam, Decree No. 15/2018/ND-CP (English text, WTO import-licensing repository)",
     "https://importlicensing.wto.org/sites/default/files/members/134/Decree%20No.15_2018_TT-BNNPTNT%20-%20HS%20codes%20Agriculture%20(ENG)_29.10.2018.pdf"),
 (3, "USDA Foreign Agricultural Service, GAIN FAIRS Country Report, Vietnam (Decree 15/2018 self-declaration), 2019",
     "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Food+and+Agricultural+Import+Regulations+and+Standards+Country+Report_Hanoi_Vietnam_12-31-2019"),
 (4, "Agriculture and Agri-Food Canada, Regulatory environment - Exporting to Vietnam (Decree 15/2018)",
     "https://agriculture.canada.ca/en/international-trade/reports-and-guides/exporting-vietnam-guide-canadian-businesses/regulatory-environment"),
 (5, "Thailand Food and Drug Administration (MOPH), Food Importation",
     "https://en.fda.moph.go.th/our-services-new/food-importation"),
 (6, "Thailand Food and Drug Administration (MOPH), Import Inspection Service",
     "https://en.fda.moph.go.th/import-inspection-service"),
 (7, "Thailand Ministry of Public Health, Notification No. 197 B.E. 2543 (2000) Re: Coffee (unofficial English translation on FDA site)",
     "https://exfood.fda.moph.go.th/law/data/announ_moph/V.English/No.197-43%20Coffee(update).pdf"),
 (8, "Apex-Brasil (Brazilian Trade and Investment Promotion Agency), Thailand Coffee Market Study, citing Thai Customs Department",
     "https://www.gov.br/empresas-e-negocios/pt-br/invest-export-brasil/exportar/conheca-os-mercados/pesquisas-de-mercado/estudo-de-mercado.pdf/TailandiaCafe.pdf/@@display-file/file"),
 (9, "Thai Customs Department, import duty rate reference documents",
     "https://www.customs.go.th/list_strc_download_with_document.php?order_by=co_last_update_datetime&sort_type=0&ini_content=reference_files&show_search=1&lang=en&left_menu=nmenu_esevice_006"),
 (10, "UAE Federal Authority for Identity, Citizenship, Customs and Port Security, Customs Union for GCC States",
     "https://icp.gov.ae/en/customs-union-for-gcc/"),
 (11, "UAE Government official portal, Customs duty and tariff",
     "https://u.ae/en/information-and-services/finance-and-investment/taxation/clearing-the-customs-and-paying-customs-duty"),
 (12, "USDA Foreign Agricultural Service, GAIN FAIRS Country Report, United Arab Emirates (ZAD/FIRS), 2020",
     "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Food+and+Agricultural+Import+Regulations+and+Standards+Country+Report_Dubai_United+Arab+Emirates_09-30-2020.pdf"),
 (13, "Flanders Investment and Trade (Flemish government agency), Import Regulations for Food in the UAE",
     "https://export.flandersinvestmentandtrade.com/sites/fit_domains/files/media/report/Binder3_2.pdf"),
 (14, "Saudi Zakat, Tax and Customs Authority (ZATCA), Integrated Customs Tariff, Chapter 09 search results",
     "https://eservices.zatca.gov.sa/sites/sc/ar/SCTariffs/Pages/Pages/SearchTariffsPage%20.aspx?SearchFor=9"),
 (15, "Saudi Food and Drug Authority (SFDA), Food Clearance Conditions and Requirements",
     "https://www.sfda.gov.sa/sites/default/files/2021-11/SFADFgdfg_1.pdf"),
 (16, "USDA Foreign Agricultural Service, GAIN FAIRS Narrative, Saudi Arabia (coffee duty free; GSO standards)",
     "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Food+and+Agricultural+Import+Regulations+and+Standards+-+Narrative_Riyadh_Saudi+Arabia_12-1-2010.pdf"),
 (17, "US International Trade Administration, Saudi Arabia - Import Tariffs (coffee duty free; GCC 5% common tariff)",
     "https://www.trade.gov/knowledge-product/saudi-arabia-import-tariffs"),
 (18, "Shopee Vietnam Seller Education Hub fee schedule, as compiled and checked 24 Oct 2026 by VN Market Insights",
     "https://vnmarketinsights.com/guides/shopee-vietnam-seller-fees/"),
 (19, "Cube Asia, Shopee Take-Rate Tracker 2026 (Vietnam rows)",
     "https://cube.asia/shopee-take-rate-tracker/"),
 (20, "VN Market Insights, How to Sell on Lazada in Vietnam (2026), compiled from Lazada seller help pages",
     "https://vnmarketinsights.com/guides/how-to-sell-on-lazada-vietnam/"),
 (21, "Adtek agency, Shopee / TikTok Shop / Lazada fee reference for Vietnam, updated November 2026",
     "https://adtek.agency/en/tools/shopee-tiktok-fee-calculator/"),
 (22, "FeeForSeller, Thailand marketplace fee comparison effective 1 Aug / 4 Aug 2026, compiled from platform policy pages",
     "https://feeforseller.com/en/compare-fees"),
 (23, "AOocommerce, Thailand marketplace fees 2026 and Thai Ministry of Commerce GP figures",
     "https://www.aoocommerce.com/en/blog/marketplace-fees-2569"),
 (24, "noon Seller Help Center, Fulfilled by Partner fees in UAE, effective 10 September 2026",
     "https://helpcenter.noon.partners/en/category/fulfilled-by-partner-fbp/fulfilled-by-partner-fbp-fees-in-uae"),
 (25, "Amazon.ae seller pricing and referral-fee schedule, October 2026 (compiled from Amazon seller help by Nodi)",
     "https://www.usenodi.com/blog/sell-on-noon-amazon-uae"),
 (26, "Amazon Seller Central Saudi Arabia, Selling on Amazon fee schedule, effective 1 August 2025",
     "https://sellercentral.amazon.sa/help/hub/reference/external/G200336920"),
 (27, "Adnova, noon seller fees Saudi Arabia and UAE, checked 5 November 2026 against noon fee pages",
     "https://adnovamarketing.com/en/blog/noon-seller-fees/"),
 (28, "Amazon.sa, new-seller referral-fee promotion, valid to 31 December 2026",
     "https://sell.amazon.sa/sell/30-percent-off"),
 (29, "USDA Foreign Agricultural Service, GAIN Coffee Annual, Vietnam, VM2026-0016, 20 May 2026",
     "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Coffee+Annual_Ho+Chi+Minh+City_Vietnam_VM2026-0016.pdf"),
 (30, "USDA Foreign Agricultural Service, GAIN Coffee Annual, Vietnam, VM2025-0018, 19 May 2025",
     "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Coffee+Annual_Hanoi_Vietnam_VM2025-0018.pdf"),
 (31, "Vietnam E-commerce Association (VECOM), Vietnam E-Business Index 2025",
     "https://esc.vn/wp-content/uploads/2026/10/Bao-cao-EBI-2025-Final-En.pdf"),
 (32, "ITDP, Two-wheeler Last-Mile Delivery Services in Vietnam (background study, 2025)",
     "https://itdp-indonesia.org/wp-content/uploads/2025/08/Background-study-on-Two-wheeler-Last-Mile-Delivery-Services-toward-Inclusive-Low-carbon-Transport-Transformation-in-Vietnam.pdf"),
 (33, "USDA Foreign Agricultural Service, GAIN Food Service - HRI Annual, Thailand, TH2025-0045",
     "https://fas.usda.gov/data/gain-report/2025/12/Food%20Service%20-%20Hotel%20Restaurant%20Institutional%20Annual_Bangkok_Thailand_TH2025-0045.pdf"),
 (34, "USDA Foreign Agricultural Service, GAIN THAIFEX-Anuga Asia 2026 trade show announcement, Thailand",
     "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=THAIFEX-Anuga%20Asia%202026%20-%20Trade%20Show%20Announcement_Bangkok_Thailand_TH2026-0003.pdf"),
 (35, "USDA Foreign Agricultural Service, GAIN Retail Foods Annual, Thailand, TH2026-0033",
     "https://fas.usda.gov/data/gain-report/2026/10/Retail%20Foods%20Annual_Bangkok_Thailand_TH2026-0033.pdf"),
 (36, "Thailand Office of the National Economic and Social Development Council (NESDC), Thailand Logistics Report 2024",
     "https://www.nesdc.go.th/wordpress/wp-content/uploads/2025/09/logistics-2567-Full-Report-ENG-F.pdf"),
 (37, "ITDP, Two-wheeler Last-Mile Delivery Services in Thailand (background study, 2025)",
     "https://itdp-indonesia.org/wp-content/uploads/2025/08/Background-study-on-Two-wheeler-Last-Mile-Delivery-Services-toward-Inclusive-Low-carbon-Transport-Transformation-in-Thailand.pdf"),
 (38, "USDA Foreign Agricultural Service, GAIN Food Processing Ingredients Annual, UAE, TC2026-0009",
     "https://www.fas.usda.gov/data/gain-report/2026/08/Food%20Processing%20Ingredients%20Annual_Dubai_United%20Arab%20Emirates_TC2026-0009.pdf"),
 (39, "USDA Foreign Agricultural Service, GAIN Retail Foods Annual, UAE, TC2026-0013",
     "https://www.fas.usda.gov/data/gain/2026/10/united-arab-emirates-retail-foods-annual"),
 (40, "Independent courier market research, UAE courier companies for ecommerce (2026)",
     "https://sell-middle-east-production.up.railway.app/logistics/couriers-uae/"),
 (41, "USDA Foreign Agricultural Service, GAIN Exporter Guide Annual, Saudi Arabia, SA2026-0009",
     "https://fas.usda.gov/data/gain-report/2026/07/Exporter%20Guide%20Annual_Riyadh_Saudi%20Arabia_SA2026-0009.pdf"),
 (42, "Saudi Restaurants and Cafes Association estimate reported by Gulf News, 19 August 2025",
     "https://gulfnews.com/world/gulf/saudi/saudi-arabia-drinks-36-million-cups-of-coffee-daily-320-million-push-to-boost-production-1.500237136"),
 (43, "Peer-reviewed survey of beverage consumption among Saudi residents (n=4,385), PMC 2025",
     "https://pmc.ncbi.nlm.nih.gov/articles/PMC12251685/"),
 (44, "Independent courier market research, Saudi courier companies for ecommerce (2026)",
     "https://sell-middle-east-production.up.railway.app/logistics/saudi-couriers/"),
 (45, "USDA Foreign Agricultural Service, PSD Online, Coffee Summary (Saudi Arabia domestic consumption)",
     "https://apps.fas.usda.gov/psdonline/reporthandler.ashx?fileName=Coffee%20Summary,%20Continued&format=html&reportId=2620&templateId=8"),
]

ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.4,
                      leading=11.3, spaceAfter=4.2)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15.5,
                    leading=19, textColor=colors.HexColor("#123047"), spaceAfter=7)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.3,
                    leading=13.2, textColor=colors.HexColor("#17607A"), spaceBefore=6, spaceAfter=3.5)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.2, leading=9.2,
                       textColor=colors.HexColor("#334652"), spaceAfter=2.5)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21,
                       leading=26, textColor=colors.HexColor("#123047"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.5, leading=8.0, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=10, bulletIndent=1, spaceAfter=3)
REF = ParagraphStyle("ref", parent=BODY, fontSize=5.1, leading=5.9, spaceAfter=0.2,
                     textColor=colors.HexColor("#253743"))

story = []
def P(t, s=BODY): story.append(Paragraph(t, s))
def H(t): P(t, H1)
def S(t): P(t, H2)
def SP(h=4): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())
def B(items, style=BUL):
    for it in items:
        story.append(Paragraph(it, style, bulletText="-"))

def tbl(data, widths, font=6.5, header=True):
    rows = []
    for i, row in enumerate(data):
        rows.append([Paragraph(str(c), TH if (header and i == 0) else
                      ParagraphStyle("c", parent=TC, fontSize=font, leading=font*1.24))
                      for c in row])
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#B9C7D0")),
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 3), ("RIGHTPADDING", (0,0), (-1,-1), 3),
            ("TOPPADDING", (0,0), (-1,-1), 2.2), ("BOTTOMPADDING", (0,0), (-1,-1), 2.2)]
    if header:
        cmds.append(("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17607A")))
        for i in range(2, len(data), 2):
            cmds.append(("BACKGROUND", (0,i), (-1,i), colors.HexColor("#F2F6F8")))
    else:
        for i in range(1, len(data), 2):
            cmds.append(("BACKGROUND", (0,i), (-1,i), colors.HexColor("#F2F6F8")))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def flag(text):
    P("<b>Status of figures.</b> " + text, SMALL)

# ---------------- p1 Title ----------------
SP(46)
P("MARKET-ENTRY STUDY", TITLE)
SP(8)
P("Direct-to-consumer specialty coffee: Southeast Asia and the Middle East",
  ParagraphStyle("sub", parent=H2, fontSize=13, leading=17))
SP(20)
tbl([["Field", "Value"],
     ["Bounty reference", BID],
     ["Report date", REPORT_DATE],
     ["Target markets", "Vietnam; Thailand; United Arab Emirates; Saudi Arabia (2 SEA + 2 Middle East)"],
     ["Question", "Can a Western DTC specialty-coffee brand launch local e-commerce operations in each market, and what must it do first?"],
     ["Method", "Public-source desk research: government/customs/food-safety pages, government-market reports, platform fee schedules, peer-reviewed survey"],
     ["Citation convention", "Inline [n] links to the numbered named sources in section 11. Every regulatory or quantitative claim carries a source; analyst judgements are labelled."],
     ["Currency of fees", "Platform fee schedules checked 20 Oct - 5 Nov 2026; rates change often and must be reconfirmed in Seller Centre at launch."],
     ["Deliverable", "22-page PDF; reproducible generator source_" + BID + ".py"],
     ["Scope compliance", "No Bountix submission; no API use; no credentials; no personal accounts; no funds spent; no social posting."]],
    [112, 388], font=7.6)
SP(16)
P("<b>Bottom line.</b> Vietnam and Thailand offer large, fast-growing coffee cultures but demanding local registration and high non-FTA tariffs on roasted beans. The UAE and Saudi Arabia offer duty-favourable or low-duty access, high purchasing power and mature marketplace fulfilment, but require food registration through national portals and Arabic labelling. Sequence: Saudi Arabia and UAE first for speed to revenue; Vietnam second with a local importer and self-declaration; Thailand last, after testing local roasting to avoid the 40% roasted-coffee tariff.", BODY)
PB()

# ---------------- p2 Executive summary ----------------
H("1. Executive summary")
B([
 "<b>Regulatory asymmetry drives the sequence.</b> Roasted, non-decaffeinated coffee (HS 0901.21) attracts 30% MFN duty plus 10% VAT in Vietnam [1]; Thailand applies up to 40% of value or THB 4/kg outside preferential agreements, though ASEAN origin is 0% for roasted coffee [8][9]. The UAE applies the GCC common external tariff of 5% to non-GCC goods [10][11]. Saudi Arabia lists 0% duty on HS 0901 lines including roasted 090121000000 [14][17].",
 "<b>Food-safety gates are procedural, not prohibitive.</b> Vietnam requires a product self-declaration under Decree 15/2018 before circulation [2][3][4]. Thailand requires an import licence, a food serial number for coffee under MOPH Notification No. 197, and a licence per invoice [5][6][7]. The UAE requires ZAD registration plus Dubai FIRS item and label registration [12][13]. Saudi Arabia requires importer and product registration in SFDA's FIRS and an electronic customs declaration [15][16].",
 "<b>Marketplace economics are material.</b> Vietnam: Shopee ~16% all-in on food plus VND 3,000 per order [18][19]; Thailand: Shopee ~19-20% all-in and TikTok Shop up to ~22% with growth fee [22][23]; UAE: noon 9% on food, Amazon.ae 5-11% on grocery [24][25][27]; Saudi Arabia: noon 9% on food, Amazon.sa 3-9% on grocery, with a 30% new-seller referral discount to 31 Dec 2026 [26][27][28].",
 "<b>Demand signal is strongest in premium and home brewing.</b> Vietnam's coffee consumption is forecast at 5.0 million bags in MY2026/27 with a shift toward specialty Arabica, high-grade Robusta and home brewing [29]. UAE roasted-coffee and extract imports reached USD 341 million in 2025, with US origin only USD 5.8 million [38]. Saudi consumers drink an estimated 36 million cups a day [42], and specialty coffee is named a best product prospect by USDA FAS [41].",
 "<b>Logistics are solvable with local stock.</b> Vietnam and Thailand rely on dense two-wheeler last-mile networks with 1-2 day intra-city delivery [32][37]; UAE next-day covers all seven emirates [40]; Saudi metro cities get next-day or same-day from local stock [44]. International courier shipping is not competitive on delivery time or cost once local volume exists.",
 "<b>Recommendation.</b> Launch Saudi Arabia and UAE via marketplace fulfilment plus a DTC storefront; treat Vietnam as a registered local-importer model; defer Thailand until a local-roasting or ASEAN-origin route is secured."
])
S("How to read this report")
P("Sections 3-6 are four-page country briefs, each following the same order: tariff and food-safety registration, e-commerce platforms and fees, consumer preference and last-mile logistics, then SWOT. Section 7 consolidates the SWOTs; section 8 is the 90-day checklist. Section 9 lists every named source with its URL. Analyst estimates carry the words 'analyst estimate' or 'assumption'.")
PB()

# ---------------- p3 Regional context ----------------
H("2. Regional context and comparison")
SP(2)
d = Drawing(492, 168)
d.add(String(0, 154, "Indicative tariff on roasted, non-decaffeinated coffee (HS 0901.21), report date",
             fontName="Helvetica-Bold", fontSize=8.2, fillColor=colors.HexColor("#123047")))
bc = VerticalBarChart()
bc.x, bc.y, bc.width, bc.height = 28, 26, 440, 112
bc.data = [[30, 40, 5, 0]]
bc.categoryAxis.categoryNames = ["Vietnam\nMFN", "Thailand\noutside FTA", "UAE\nGCC CXT", "Saudi Arabia\nHS 0901"]
bc.categoryAxis.labels.fontSize = 6.8
bc.categoryAxis.labels.dy = -7
bc.valueAxis.valueMin = 0
bc.valueAxis.valueMax = 45
bc.valueAxis.valueStep = 10
bc.bars[0].fillColor = colors.HexColor("#17607A")
bc.barWidth = 26
d.add(bc)
d.add(String(4, 8, "Sources [1][8][10][14][17]. Thailand rate is a ceiling: ASEAN-origin roasted coffee is 0% [8]. VAT/sales tax shown in country briefs, not in this chart.",
             fontName="Helvetica", fontSize=6.4, fillColor=colors.HexColor("#5A6B78")))
story.append(d)
SP(4)
tbl([["Market", "Duty on roasted coffee", "Food-safety gate", "Leading channels", "Typical domestic last mile"],
     ["Vietnam", "30% MFN; 45% ordinary; 10% VAT [1]", "Product self-declaration to VFA/province [2][3]", "Shopee, Lazada, TikTok Shop [18][20][21]", "1-2 days intra-city; same-day core [32]"],
     ["Thailand", "Up to 40% or THB 4/kg; ASEAN 0% [8]", "Import licence + serial no. + LPI [5][6][7]", "Shopee, Lazada, TikTok Shop [22]", "1-2 days metro; same-day options [36][37]"],
     ["UAE", "5% GCC common external tariff [10][11]", "ZAD + Dubai FIRS item/label [12][13]", "noon, Amazon.ae, DTC [24][25]", "Next-day all emirates; same-day Dubai [40]"],
     ["Saudi Arabia", "0% on HS 0901 lines [14][17]", "SFDA FIRS importer + product registration [15]", "Amazon.sa, noon, Salla/Zid [26][27][44]", "Next-day metro; 2-5 days towns [44]"]],
    [62, 108, 118, 105, 107], font=6.45)
S("Decision frame")
B([
 "<b>Landed cost first.</b> A 30-40% tariff cannot be recovered by branding in a price-sensitive market; local roasting or a preferential certificate of origin is a commercial prerequisite in Vietnam and Thailand.",
 "<b>Registration second.</b> Each market needs a local importer of record that can hold the food licence and complete the electronic declaration; the Western brand cannot register from abroad in its own name.",
 "<b>Channel third.</b> Marketplace fulfilment buys trust and delivery speed at 9-20% take rate; a DTC storefront is retained for margin and first-party customer data.",
 "<b>Evidence limits.</b> Fee schedules are volatile and some are compiled from platform help pages by named third parties; confirm every rate in Seller Centre before committing to price. Consumer figures are attributed to the named survey or agency and are not extrapolated beyond their stated population."
])
PB()

# ---------------- country page helper ----------------
def country_pages(name, tagline, pages):
    for i, builder in enumerate(pages, 1):
        H("%d. %s" % (2 + [x for x in [1] if False][0] if False else 0, name)) if False else None
        builder(i)

# ---------------- p4-7 Vietnam ----------------
H("3. Vietnam")
P("<i>Market brief 1 of 4 | " + tagline if False else "<i>Market brief 1 of 4 | High growth, high tariff, local self-declaration</i>", SMALL)
S("3.1 Import duty and food-safety registration")
tbl([["Item", "Requirement", "Source"],
     ["Tariff classification", "Roasted, not decaffeinated: HS 0901.21 (unground 0901.21.10 / ground 0901.21.20). Instant coffee falls under 2101.11 and is not treated as roasted coffee.", "[1]"],
     ["Import duty", "MFN 30%; ordinary 45%; FTA lines 0% for ATIGA, AJCEP, AANZFTA, AIFTA, EVFTA, UKVFTA and others with valid certificate of origin. A Western-origin brand without FTA origin pays 30%.", "[1]"],
     ["VAT", "10% listed for roasted coffee lines in the 2026 schedule; an 8% temporary reduction has applied to eligible goods in 2025-26, so confirm the rate at declaration date.", "[1][3]"],
     ["Food-safety instrument", "Decree 15/2018/ND-CP: imported prepackaged food is subject to product self-declaration, not advance approval. The enterprise may import and sell once the declaration is posted.", "[2][3][4]"],
     ["Declaration file", "Form 02 declaration; certificate of free sale / export / health certificate from the origin authority, consularly legalised; food-safety data sheet from an ISO 17025 or designated laboratory issued within 12 months.", "[2][3]"],
     ["Authority", "Vietnam Food Administration (MOH) or provincial competent authority; submission online, by post or in person.", "[2][3]"],
     ["Labelling", "Vietnamese supplementary label carrying mandatory particulars; label review before first import.", "[3][4]"]],
    [92, 335, 73], font=6.5)
S("3.2 Practical import sequence (analyst synthesis)")
B([
 "<b>Step 1:</b> appoint a Vietnam-registered importer of record and confirm the exact 8-digit HS code against the 2026 tariff schedule. <i>Effort: 2-3 weeks.</i>",
 "<b>Step 2:</b> obtain the legalised free-sale certificate and ISO 17025 test results; prepare the Vietnamese label. <i>Effort: 3-5 weeks.</i>",
 "<b>Step 3:</b> submit the product self-declaration; retain the posting evidence. <i>Effort: 1-2 weeks.</i>" ,
 "<b>Step 4:</b> lodge customs declaration and pay duty and VAT; keep the declaration dossier for post-clearance audit.",
 "<b>Assumption:</b> roasted whole bean in sealed retail bags; flavoured or dairy-containing mixes may fall under other HS lines and additional review."
])
flag("Tariff and VAT figures are quoted from the 2026 government tariff schedule; the 8% VAT possibility is a documented policy variation, not an assumed rate. No customs ruling was obtained for a specific SKU.")
PB()

H("3. Vietnam (continued)")
S("3.3 E-commerce platforms and fee structures (as of " + REPORT_DATE + ")")
tbl([["Platform", "Fee components", "Implication for coffee"],
     ["Shopee (non-Mall)", "6% transaction processing fee (from 1 May 2026) + category fixed fee 1.5-17% VAT-inclusive; food and beverage about 10%; VND 3,000 infrastructure fee per order; optional Voucher Xtra 5.5% capped VND 50,000. All-in roughly 14-25% plus flat fee. [18][19]", "Highest reach; use the food category rate, not the beauty rate, when modelling margin."],
     ["Shopee Mall", "Fixed fee 1.5-20.8% by category plus the same 6% transaction fee; requires a local entity or authorised importer. [19][18]", "Trust badge matters for a foreign food brand; budget for local setup."],
     ["Lazada / LazMall", "Standard fixed fee about 3.3-4.4% VAT-inclusive (LazMall 5-12%); payment fee about 3.99-4.02%; cross-border direct-mail surcharge +1.77% from 29 Jan 2026. [20]", "Lowest headline commission; check whether cross-border surcharge applies to your route."],
     ["TikTok Shop", "Category commission, default about 14% for standard shops (16% Mall), 6% transaction fee and VND 3,000 order-processing fee. [21]", "Use for discovery and short-form storytelling, not as the sole margin channel."],
     ["DTC site + wallets", "No marketplace referral fee; payment-processing and fulfilment costs are borne by the brand. [31]", "Keep for subscription and first-party data once local stock exists."]],
    [86, 258, 156], font=6.45)
S("3.4 Channel arithmetic (analyst estimate)")
P("On a VND 250,000 order in the food category, Shopee's 6% transaction fee is VND 15,000, a 10% fixed fee is VND 25,000 and the infrastructure fee is VND 3,000: total VND 43,000, or 17.2% of order value before vouchers, ads and logistics. Arithmetic: 0.06 + 0.10 = 0.16; 0.16 x 250,000 + 3,000 = 43,000. [18][19]")
S("3.5 Regulatory and channel risk register")
tbl([["Risk", "Evidence", "Mitigation"],
     ["Tariff shock on Western-origin beans", "30% MFN [1]", "Roast locally under licence or source ASEAN-origin green bean with valid certificate of origin; model both cases."],
     ["Fee change mid-quarter", "Rates changed repeatedly in 2026 [18][20]", "Reconfirm in Seller Centre monthly; hold 3 points of gross margin as fee buffer."],
     ["Declaration rejected for lab scope", "ISO 17025 results required [2]", "Pre-clear test parameters with the importer before shipment."]],
    [116, 126, 258], font=6.5)
PB()

H("3. Vietnam (continued)")
S("3.6 Consumer preferences (three cited data points)")
B([
 "<b>Volume and trajectory.</b> USDA FAS forecasts domestic consumption of 5.0 million bags (60 kg green-bean equivalent) in MY2026/27, up from an estimated 4.9 million in MY2025/26. [29]",
 "<b>Premium shift.</b> USDA FAS reports demand rising for specialty Arabica, higher-grade Robusta and modern brewing methods, with young consumers favouring specialty and creative coffee. [29]",
 "<b>Home brewing and policy support.</b> USDA FAS notes a trend toward home brewing with premium Robusta and Arabica; a government specialty programme targeted 19,000 hectares and 11,000 tonnes by 2030. [29][30]",
 "<b>Analyst interpretation.</b> The legacy palate is iced and condensed-milk coffee, usually darker and sweeter; the DTC opportunity sits in light-to-medium single-origin beans for pour-over, cold brew and espresso at home. Price sensitivity remains high: position a 200-250 g bag as an affordable premium trial, not a luxury gift. This positioning is an analyst assumption, not a measured preference."
])
S("3.7 Last-mile logistics and delivery times")
tbl([["Option", "Network / use", "Typical time", "Source"],
     ["In-city couriers", "GHTK, GHN, J&T, Viettel Post, VNPost for regular parcels", "1-2 days in Hanoi and HCMC; same-day in core districts", "[32]"],
     ["On-demand", "Ahamove, Grab, Be, Lalamove for express or same-day", "Hours to same day", "[32]"],
     ["Marketplace logistics", "Shopee/Lazada/TikTok affiliated delivery; free-shipping programmes", "1-3 days depending on city tier", "[18][20][21]"],
     ["Cross-border courier", "International express from the brand's home market", "Slower and higher cost; used only for sampling", "Analyst assessment"]],
    [88, 178, 136, 98], font=6.5)
P("E-commerce context: VECOM reports online retail at USD 32 billion in 2024 with 27% annual growth. [31] Cash on delivery remains common but is declining as wallets and QR payment expand; failed deliveries and cash handling add cost. [32]")
PB()

H("3. Vietnam (continued)")
S("3.8 SWOT - Vietnam")
tbl([["Strengths", "Weaknesses"],
     ["World-class coffee culture; 5.0 m bag consumption forecast for MY2026/27 [29]; young specialty segment [29]; dense courier coverage [32]; e-commerce +27% [31].",
      "30% MFN duty and 10% VAT on roasted beans [1]; product self-declaration and legalised certificates required [2][3]; high marketplace take rates [18]; price sensitivity (analyst assessment)."],
     ["Opportunities", "Threats"],
     ["Home-brewing and specialty shift [29][30]; 0% duty under several FTAs if origin can be engineered [1]; TikTok discovery channel [21]; premium local-roast partnership.",
      "Tariff or VAT policy change; fee inflation [18][20]; strong domestic and regional competitors; declaration rejection delays launch."]],
    [246, 246], font=6.9, header=False)
S("3.9 Entry implication")
P("<b>Verdict: conditional go, second wave.</b> Appoint a local importer, secure the self-declaration and test a single SKU through Shopee food category and Lazada before building a DTC site. Do not commit to cross-border roasted-bean shipments at 30% MFN; negotiate local roasting or preferential origin first. [1][2][18][20]")
PB()

# ---------------- p8-11 Thailand ----------------
H("4. Thailand")
P("<i>Market brief 2 of 4 | Café-led demand, protected tariff, serial-number regime</i>", SMALL)
S("4.1 Import duty and food-safety registration")
tbl([["Item", "Requirement", "Source"],
     ["Tariff classification", "Roasted coffee: HS 0901.21; decaffeinated roasted 0901.22; extracts and instant under 2101.11. Coffee is on Thailand's sensitive list and subject to WTO tariff-rate quotas in some lines.", "[8][9]"],
     ["Import duty", "Outside trade agreements, 40% of value or THB 4/kg for roasted coffee; AFTA rate 0% for roasted and 5% for unroasted ASEAN-origin coffee. Imports from Vietnam already enter at low ASEAN rates.", "[8]"],
     ["Business licence", "A food importer must hold a licence under section 15 of the Food Act B.E. 2522 (Form Orr. 7); no one may import food for sale without it.", "[5]"],
     ["Product registration", "Coffee is a standardised food under MOPH Notification No. 197 B.E. 2543 (2000), requiring a food serial number. Importers apply for a Certificate of Food Detail Declaration / Registration as applicable.", "[5][7]"],
     ["Shipment clearance", "Obtain a Licence per Invoice (LPI) for each import, file the customs declaration, and present invoice, airway bill/bill of lading, LPI and samples at the Food and Drug Checkpoint.", "[6]"],
     ["Labelling", "Thai-language label reviewed against the MOPH notifications before the serial number is issued.", "[5][7]"]],
    [92, 335, 73], font=6.5)
S("4.2 Import sequence and cost consequence (analyst synthesis)")
B([
 "<b>Step 1:</b> classify the SKU and check whether a valid ASEAN certificate of origin can be obtained; this is the difference between 0% and 40% duty. <i>Effort: 2 weeks.</i>",
 "<b>Step 2:</b> obtain the Orr. 7 import licence and apply for the coffee food serial number with Thai-language label artwork. <i>Effort: 4-6 weeks.</i>",
 "<b>Step 3:</b> for each shipment, generate the LPI and clear through a Food and Drug Checkpoint with samples. <i>Effort: 1-2 days per consignment once registered.</i>",
 "<b>Assumption:</b> a Western brand has no ASEAN origin for roasted beans. A local-roasting model using ASEAN green coffee is the only realistic route to the 0% roasted line; this requires a licensed local partner and is a commercial assumption, not a regulatory ruling."
])
flag("The 40%/THB 4/kg figure comes from a government trade-agency market study citing the Thai Customs Department; confirm the live 12-digit line in the Thai Customs tariff before quoting landed cost. [8][9]")
PB()

H("4. Thailand (continued)")
S("4.3 E-commerce platforms and fee structures (as of " + REPORT_DATE + ")")
tbl([["Platform", "Fee components (VAT-inclusive)", "Comment"],
     ["Shopee", "Commission 7.49-17.12% by category, most lifestyle categories 16.05% (effective 4 Aug 2026); payment/transaction fee 3.21%; THB 1.07 per completed order. Mall up to 19.26%. [22]", "Typical regular-shop total about 19-20% before optional PRIME (8.56%)."],
     ["Lazada", "Marketplace fee about 5.89-17.12% including VAT (effective 1 Aug 2026); payment fee 3.21%. [22][23]", "Comparable to Shopee; Lazada source is secondary and should be confirmed in Seller Centre."],
     ["TikTok Shop", "Commission 6.42-11.77%, transaction fee 3.21%, Commerce Growth Fee 8.03% capped at THB 199 per item, THB 1.07 per order. [22][23]", "Highest all-in cost, roughly 22% on a THB 300 order, but strongest discovery."],
     ["Temporary relief", "Thai Ministry of Commerce reported reduced mandatory GP for qualifying small sellers from 1 Dec 2026 to 31 May 2027: Shopee 8.03-13.91%, Lazada 7.50-11.60%, TikTok 11.24-17.66%. [23]", "Temporary and eligibility-dependent; not a base-case assumption."]],
    [78, 280, 142], font=6.45)
S("4.4 Fee arithmetic (analyst estimate)")
P("On a THB 300 café-style bag, Shopee's 16.05% commission is THB 48.15, the 3.21% transaction fee is THB 9.63 and the per-order fee is THB 1.07: THB 58.85, or 19.6% of the sale. If the growth fee applies on TikTok at 8.03% (capped at THB 199, so THB 24.09 here), fees reach about THB 67 or 22.3%. Arithmetic shown from the published rates. [22][23]")
S("4.5 Channel risk register")
tbl([["Risk", "Evidence", "Mitigation"],
     ["40% tariff destroys margin", "Thai Customs-cited study [8]", "Local roast from ASEAN green bean; verify 12-digit line [9]."],
     ["Serial number delay", "Food Act licence and MOPH 197 serial [5][7]", "Begin label review before stock ships; use a local permit holder."],
     ["Fee stack exceeds 20%", "Published 2026 schedules [22]", "Price in the 20% case; use marketplace for acquisition, DTC for repeat."]],
    [116, 126, 258], font=6.5)
PB()

H("4. Thailand (continued)")
S("4.6 Consumer preferences (three cited data points)")
B([
 "<b>Import demand.</b> USDA FAS reports roasted coffee imports of USD 561 million in 2025, the sixth-largest consumer-oriented food import. [34]",
 "<b>Specialist channels.</b> USDA FAS HRI Annual shows the specialist coffee and tea shop series rising from 878.23 to 1,384.89 over its forecast period, a 9.86% annual growth rate. [33]",
 "<b>Value consciousness.</b> USDA FAS projects Thai retail at about USD 133 billion in 2026, up 3%, with growth in modern retail and e-commerce but continued preference for value products and promotions and a niche for 'affordable premium'. [35]",
 "<b>Analyst interpretation.</b> Thai consumers are accustomed to iced, sweetened and condensed-milk coffee and to strong café formats; the DTC proposition should lead with medium-to-dark espresso blends and ready-to-brew formats at promotional price points, with a small light-roast single-origin range for the specialist segment. Format and roast recommendations are analyst inference from the cited channel data, not survey results."
])
S("4.7 Last-mile logistics and delivery times")
tbl([["Option", "Network / use", "Typical time", "Source"],
     ["National 3PL", "Kerry Express, Flash Express, SCG Express, Thailand Post, DHL, Ninja Van, Best Express", "1-2 days in Bangkok and metro; 2-3 days elsewhere", "[37]"],
     ["On-demand", "Lalamove, LINE MAN, Grab for same-day parcels", "Same day in Bangkok; Lalamove operates around the clock", "[37]"],
     ["Marketplace logistics", "Shopee/Lazada/TikTok parcel networks; free-shipping programmes", "1-3 days", "[22]"],
     ["Market context", "E-commerce estimated at THB 690 billion in 2024 (+9.5%); six major parcel firms' revenue THB 118.0 billion (+13.98%)", "Last-mile is the dominant fulfilment mode", "[36]"]],
    [88, 178, 136, 98], font=6.5)
PB()

H("4. Thailand (continued)")
S("4.8 SWOT - Thailand")
tbl([["Strengths", "Weaknesses"],
     ["USD 561 m roasted coffee imports in 2025 [34]; specialist café channel growing 9.86% a year [33]; dense parcel network [36][37]; tourism supports café demand [35].",
      "Up to 40% tariff on non-FTA roasted coffee [8]; import licence plus serial number and per-invoice LPI [5][6][7]; marketplace fees near 20% [22]; household debt and promotion dependence [35]."],
     ["Opportunities", "Threats"],
     ["Local roasting with ASEAN green bean for 0% duty [8]; TikTok discovery [22]; affordable-premium niche [35]; convenience formats for urban shoppers.",
      "Tariff-rate quota exposure [8]; fee increases during 2026 [22]; strong local and regional brands; regulatory change and temporary relief expiry May 2027 [23]."]],
    [246, 246], font=6.9, header=False)
S("4.9 Entry implication")
P("<b>Verdict: wait for a tariff solution.</b> Do not ship Western-roasted coffee direct at 40% duty. Secure a licensed Thai importer, MOPH serial number and a local-roast or ASEAN-origin route; meanwhile use social content to build a waitlist. [5][7][8]")
PB()

# ---------------- p12-15 UAE ----------------
H("5. United Arab Emirates")
P("<i>Market brief 3 of 4 | Low tariff, federal registration, premium urban demand</i>", SMALL)
S("5.1 Import duty and food-safety registration")
tbl([["Item", "Requirement", "Source"],
     ["Customs regime", "GCC Customs Union: intra-GCC trade free; common external tariff of 5% on goods imported from outside the Union, collected at first point of entry. UAE tariff ranges 0-5%; Dubai applies 5% of CIF value except alcohol and cigarettes.", "[10][11]"],
     ["Branded coffee", "Roasted coffee imported from a non-GCC origin is subject to the 5% rate unless the specific HS line is listed as exempt; confirm the 12-digit line in the Federal Customs Authority tariff at launch.", "[10][11][12]"],
     ["Federal registration", "National Scheme for Food Accreditation and Registration (2018): all food items are enrolled in the ZAD portal before sale; the UAE importer applies online with label, packaging and an official certificate from the origin authority.", "[12][13]"],
     ["Dubai layer", "Shipments entering Dubai also require Food Item Registration and Label Assessment (FIRS) for the item and its label, filed by the UAE importer before arrival. ZADI is used at other entry points.", "[12][13]"],
     ["Permit and clearance", "After ZAD approval the importer applies for an import permit and clears through the port; food shipments are inspected against GCC standards.", "[12][13]"],
     ["Labelling and tax", "Arabic labelling is mandatory for imported food; 5% VAT applies to most goods and services, including food. Halal certification is required for meat products, not for black coffee.", "[12]"]],
    [92, 335, 73], font=6.5)
S("5.2 Import sequence (analyst synthesis)")
B([
 "<b>Step 1:</b> appoint a UAE importer of record (mainland or free-zone with mainland distribution) and confirm the tariff line. <i>Effort: 2 weeks.</i>",
 "<b>Step 2:</b> prepare the Arabic/English label and origin certificate; register the SKU in ZAD. <i>Effort: 3-5 weeks.</i>",
 "<b>Step 3:</b> register item and label in FIRS for Dubai entry; obtain import permit per shipment. <i>Effort: 1-2 weeks initially, then per consignment.</i>",
 "<b>Assumption:</b> plain roasted coffee with no meat-derived ingredients or health claims; a protein-fortified or 'functional' product may trigger additional claim review."
])
flag("The UAE tariff is a common external rate, not a product-specific ruling from the Federal Customs Authority for this SKU; confirm before pricing. [10][11][12]")
PB()

H("5. UAE (continued)")
S("5.3 E-commerce platforms and fee structures (as of " + REPORT_DATE + ")")
tbl([["Platform", "Fee components", "Comment"],
     ["noon (UAE)", "Referral fee 9% on Food and Beverages, 14% for unlisted categories, minimum AED 1 per item, exclusive of VAT; fee schedule effective 10 Sep 2026. FBN outbound about AED 5.50-41.50 by tier; storage AED 1.75 per cubic foot from 1 Oct 2026. [24][27]", "Local-demand leader; food rate is materially below apparel (27%)."],
     ["Amazon.ae", "Grocery referral 5% up to AED 50 and 11% above; all other categories 10%; minimum AED 1 per item. FBA from about AED 5.50 for small envelopes; storage about AED 2 per cubic foot. Fees plus 5% VAT. [25][27]", "Prime/FBA for speed; grocery tier favours low unit prices."],
     ["DTC storefront", "Marketplace referral 0%; payment processing, fulfilment and returns borne by the brand. [40]", "Use for subscriptions and gift bundles once repeat purchase is proven."],
     ["Cross-border GCC", "Dubai-to-Riyadh parcels about SAR 55-98 plus customs fee; 2-5 days with a Saudi-lane carrier. [40]", "Do not treat UAE stock as a Saudi fulfilment hub at launch."]],
    [83, 264, 153], font=6.45)
S("5.4 Fee arithmetic (analyst estimate)")
P("On an AED 100 bag sold through noon Food and Beverages, the referral fee is AED 9; with an AED 9.50 FBN outbound fee and 5% VAT on fees (AED 0.93), total platform cost is about AED 19.43 before storage and returns. Arithmetic: 9 + 9.50 = 18.50; 18.50 x 1.05 = 19.43. [24][27]")
S("5.5 Channel risk register")
tbl([["Risk", "Evidence", "Mitigation"],
     ["Dual ZAD + FIRS filing", "Federal and Dubai layers both apply [12][13]", "Single importer owns both filings; do not ship before both approvals."],
     ["Arabic label rework", "Arabic labelling mandatory [12]", "Approve artwork before printing; keep claims minimal."],
     ["Fee revisions", "noon schedule changed 10 Sep 2026 [24][27]", "Model 14% unlisted-category case as downside."]],
    [116, 126, 258], font=6.5)
PB()

H("5. UAE (continued)")
S("5.6 Consumer preferences (three cited data points)")
B([
 "<b>Category size and gap.</b> USDA FAS reports UAE imports of roasted coffee and extracts at USD 341 million in 2025, while US exports supplied only USD 5.8 million. [38]",
 "<b>Online grocery.</b> USDA FAS reports grocery retail above USD 20 billion in 2025, up 6.3%, and online grocery at USD 1.5 billion, up more than 14%, projected at USD 1.6 billion in 2026. [39]",
 "<b>Premium trade context.</b> USDA FAS reports consumer-oriented food imports of USD 17.7 billion in 2025, up 9.3%, and identifies coffee-shop growth and specialty interest as the attraction of the roasted-coffee segment. [38][39]",
 "<b>Analyst interpretation.</b> High disposable income supports medium-to-light single-origin beans, cold brew and gift formats. Arabic coffee (qahwa) is a cultural anchor, but a Western DTC brand should not imitate it: offer a clearly differentiated Western-roast range with Arabic-language navigation and clear origin storytelling. Price expectations are premium relative to Vietnam and Thailand. These are positioning judgements, not measured survey findings."
])
S("5.7 Last-mile logistics and delivery times")
tbl([["Option", "Network / use", "Typical time", "Source"],
     ["E-commerce couriers", "Jeebly, Quiqup, Shipa, iMile for DTC and marketplace overflow", "Next-day across seven emirates; same-day in Dubai and Abu Dhabi", "[40]"],
     ["Regional express", "Aramex, DHL Express, Emirates Post", "1-2 days domestic; 2-4 days GCC; 1-2 days DHL international", "[40]"],
     ["Marketplace fulfilment", "FBN (noon) and FBA (Amazon.ae)", "Next-day in major emirates when stock is in-network", "[24][25][27]"],
     ["Cost markers", "Next-day about AED 17-30; same-day Dubai about AED 35-60; COD fee AED 5-15", "Independent market research, not carrier rate card", "[40]"]],
    [88, 178, 136, 98], font=6.5)
PB()

H("5. UAE (continued)")
S("5.8 SWOT - United Arab Emirates")
tbl([["Strengths", "Weaknesses"],
     ["Low 5% common tariff [10][11]; USD 341 m roasted-coffee imports [38]; online grocery +14% [39]; next-day national courier cover [40]; high disposable income (analyst assessment).",
      "Dual ZAD and FIRS filing [12][13]; Arabic label requirement [12]; noon and Amazon fee revisions [24][25]; small domestic population relative to Saudi Arabia."],
     ["Opportunities", "Threats"],
     ["US origin only USD 5.8 m of a USD 341 m category [38]; premium cafés and specialty interest [38]; no subscription fee at noon [27]; Dubai as regional brand showcase.",
      "Price competition from producing countries [38]; geopolitical and logistics disruption (noted by USDA FAS [39]); sudden platform fee changes; claim-review delays."]],
    [246, 246], font=6.9, header=False)
S("5.9 Entry implication")
P("<b>Verdict: go first.</b> Register the SKU in ZAD and FIRS through a UAE importer, list on noon Food and Beverages and Amazon.ae Grocery with FBN/FBA, and keep a DTC storefront for gifting and subscriptions. Use Dubai as a marketing base, not as the Saudi warehouse. [12][24][25][40]")
PB()

# ---------------- p16-19 Saudi ----------------
H("6. Saudi Arabia")
P("<i>Market brief 4 of 4 | Zero duty, SFDA registration, largest Gulf market</i>", SMALL)
S("6.1 Import duty and food-safety registration")
tbl([["Item", "Requirement", "Source"],
     ["Customs regime", "GCC applies at least 5% on most non-GCC goods; ZATCA's integrated tariff lists 0% duty for Chapter 09 lines including roasted non-decaffeinated coffee 090121000000 and its roasted sub-lines. Most food is 5%, but coffee and tea enter duty free.", "[14][17][16]"],
     ["Effective duty", "0% for the cited HS 0901 lines; import VAT applies and must be confirmed with ZATCA at declaration. Chargeable weight and value follow customs rules.", "[14][17]"],
     ["Importer registration", "The importer must hold an SFDA account and register the importing establishment in the Food Import Registration System (FIRS), then register each imported food item.", "[15]"],
     ["Clearance file", "FASAH customs declaration, certificate of origin, commercial invoice, packing list, bill of lading, health certificate; Certificate of Conformity optional for most origins but mandatory for some.", "[15]"],
     ["Standards", "SFDA applies Gulf standards for coffee and its products (GSO 2197 and related GSO standards listed in its clearance guidance); Arabic labelling and nutrition disclosure apply.", "[15][16]"],
     ["Warehousing", "A licensed warehouse is required, with an exemption route for importers of no more than five consignments and 2,000 kg a year under a pledge.", "[15]"]],
    [92, 335, 73], font=6.5)
S("6.2 Import sequence (analyst synthesis)")
B([
 "<b>Step 1:</b> verify the 12-digit tariff line in ZATCA and appoint a Saudi importer with an SFDA account. <i>Effort: 2 weeks.</i>",
 "<b>Step 2:</b> register the establishment and each SKU in FIRS; prepare Arabic label and origin/health certificates. <i>Effort: 4-6 weeks.</i>",
 "<b>Step 3:</b> clear through FASAH with the full document set; use a licensed warehouse unless the small-importer pledge applies. <i>Effort: 1-2 weeks then per shipment.</i>",
 "<b>Assumption:</b> plain roasted coffee in retail packs; flavoured mixes, dairy powders or slimming claims may fall under different registration and standard requirements."
])
flag("The 0% rate is quoted from the ZATCA tariff search result for the cited codes; it is not a binding customs ruling for a particular product or origin. [14][17]")
PB()

H("6. Saudi Arabia (continued)")
S("6.3 E-commerce platforms and fee structures (as of " + REPORT_DATE + ")")
tbl([["Platform", "Fee components", "Comment"],
     ["Amazon.sa", "Referral fees effective 1 Aug 2025: Grocery 3% up to SAR 25 and 9% above; all other categories 10%; minimum SAR 1 for most categories. FBA fees apply by size tier; storage about SAR 3 per cubic foot. [26][27]", "Use Grocery for food; confirm category assignment before listing."],
     ["noon (Saudi Arabia)", "Referral 9% on Food and Beverages, 14% for unlisted categories, minimum SAR 1, effective 10 Sep 2026. FBN outbound SAR 5.50-43 by tier; storage SAR 2.75 per cubic foot from 1 Oct 2026; Directship SAR 17-19. [27]", "Strong local reach; compare FBN against Directship for launch volumes."],
     ["New-seller promotion", "Amazon.sa offers 30% off referral fees for 60 days and up to SAR 150,000 in sales for eligible new domestic sellers, valid to 31 Dec 2026. [28]", "Rebate applies to referral fee only, not fulfilment; eligibility is time-limited."],
     ["Local storefronts", "Salla and Zid are widely integrated with courier and payment services. [44]", "Useful for Arabic-first DTC and social commerce; fee plans to be checked at launch."]],
    [83, 264, 153], font=6.45)
S("6.4 Fee arithmetic (analyst estimate)")
P("On a SAR 100 bag through Amazon.sa Grocery, the referral fee is SAR 9 (price above SAR 25); with an SAR 9.50 FBA-equivalent outbound fee total platform cost is about SAR 18.50 before storage. If the eligible new-seller discount applies, the referral fee falls to SAR 6.30, a saving of SAR 2.70 per unit. Arithmetic: 0.30 x 9 = 2.70. [26][27][28]")
S("6.5 Channel risk register")
tbl([["Risk", "Evidence", "Mitigation"],
     ["SFDA registration lead time", "Exporter Guide calls registration time-consuming [41]; FIRS required [15]", "Start FIRS before stock is booked; appoint a local regulatory owner."],
     ["Category misassignment", "Grocery 3-9% vs unlisted 10% [26]", "Get written category confirmation from Amazon before launch."],
     ["Promotion expiry", "Discount ends 31 Dec 2026 [28]", "Model full referral fee in year-two economics."]],
    [116, 126, 258], font=6.5)
PB()

H("6. Saudi Arabia (continued)")
S("6.6 Consumer preferences (three cited data points)")
B([
 "<b>Cups per day.</b> The Saudi Restaurants and Cafes Association is reported as estimating about 36 million cups of coffee a day, roughly one per person. [42]",
 "<b>Measured consumption pattern.</b> A peer-reviewed survey of 4,385 Saudi residents (April 2022-December 2023) found Saudi coffee consumed daily by 34.5% of respondents, with a median intake of 18 mL/day; unsweetened black or filtered coffee was consumed daily by 16.9% and cappuccino-type drinks by 5.9%. [43]",
 "<b>Market scale and prospect status.</b> USDA FAS reports food retail sales of about USD 59 billion in 2025, expected to grow about 4% in 2026, population of 35.30 million, and names specialty coffee among best product prospects; USDA PSD series shows Saudi domestic consumption around 1.35 million bags. [41][45]",
 "<b>Analyst interpretation.</b> Traditional qahwa with cardamom and dates dominates daily occasions; the addressable DTC segment is urban, younger and café-influenced, buying light-to-medium single-origin beans and cold-brew or espresso formats. Price is segmented: value packs for families, premium 250 g bags for specialty buyers. These are positioning judgements based on the cited consumption mix, not direct preference survey results."
])
S("6.7 Last-mile logistics and delivery times")
tbl([["Option", "Network / use", "Typical time", "Source"],
     ["Metro couriers", "Aramex, J&T, SMSA, AyMakan in Riyadh, Jeddah, Dammam and Khobar", "Next-day; same-day from city stock", "[44]"],
     ["National coverage", "SMSA (150+ micro-hubs), SPL, Naqel for smaller towns", "1-3 days in big cities; 2-5 days in smaller towns", "[44]"],
     ["Marketplace fulfilment", "FBA (Amazon.sa) and FBN (noon)", "Next-day in major cities when in-network", "[26][27]"],
     ["Cost markers", "Riyadh-Jeddah SAR 14-22 by courier; COD fee SAR 3-14", "Independent market research, not carrier rate card", "[44]"]],
    [88, 178, 136, 98], font=6.5)
PB()

H("6. Saudi Arabia (continued)")
S("6.8 SWOT - Saudi Arabia")
tbl([["Strengths", "Weaknesses"],
     ["0% duty on HS 0901 [14][17]; 35.3 m population and USD 59 bn food retail [41]; 36 m cups a day estimate [42]; metro next-day delivery [44].",
      "SFDA importer and product registration plus licensed warehouse [15]; heavier freight from the West [41]; listing and promotion costs [41]; reliance on local partner."],
     ["Opportunities", "Threats"],
     ["Specialty coffee named a best prospect [41]; measured daily black/cappuccino consumption [43]; Amazon new-seller referral discount [28]; no subscription fee at noon [27].",
      "Frequent SFDA regulatory updates [41]; fee expiry after 31 Dec 2026 [28]; strong regional and low-cost competitors; cultural preference for qahwa (analyst assessment)."]],
    [246, 246], font=6.9, header=False)
S("6.9 Entry implication")
P("<b>Verdict: go first.</b> Zero duty and high marketplace penetration make Saudi Arabia the lowest-friction launch. Secure SFDA FIRS registration, list Grocery SKUs on Amazon.sa and noon, and place launch stock in Riyadh and Jeddah for next-day delivery. Keep the Amazon promotion as a launch-only margin uplift. [14][15][26][27][28][44]")
PB()

# ---------------- p20 Consolidated SWOT ----------------
H("7. Consolidated SWOT and cross-market ranking")
tbl([["Market", "Strengths", "Weaknesses", "Opportunities", "Threats"],
     ["Vietnam", "5.0 m bag demand [29]; specialty shift [29]; dense couriers [32].",
      "30% MFN + VAT [1]; self-declaration [2]; ~17% Shopee take (analyst estimate).",
      "Home brewing [29]; FTA 0% routes [1]; TikTok discovery [21].",
      "Tariff change; fee inflation [18]; price sensitivity (analyst)."],
     ["Thailand", "USD 561 m roasted imports [34]; café growth 9.86% [33]; parcel scale [36].",
      "Up to 40% tariff [8]; licence + serial + LPI [5][6][7]; ~20% fees [22].",
      "ASEAN-origin roasting [8]; affordable premium [35].",
      "TRQ exposure [8]; 2026 fee rises [22]; relief expiry [23]."],
     ["UAE", "5% tariff [10]; USD 341 m imports [38]; online grocery +14% [39].",
      "ZAD + FIRS [12][13]; Arabic label [12]; fee revisions [24][27].",
      "US origin gap USD 5.8 m [38]; premium cafés [38]; next-day cover [40].",
      "Price competition [38]; geopolitics [39]; fee changes."],
     ["Saudi Arabia", "0% duty [14]; 35.3 m people [41]; 36 m cups/day [42].",
      "SFDA FIRS + warehouse [15]; freight cost [41]; listing fees [41].",
      "Specialty prospect [41]; daily black coffee 16.9% [43]; referral rebate [28].",
      "Regulatory updates [41]; promo expiry [28]; qahwa preference (analyst)."]],
    [56, 111, 111, 108, 106], font=6.3)
S("7.1 Ranking (analyst judgement, evidence-weighted)")
tbl([["Rank", "Market", "Launch mode", "Why"],
     ["1", "Saudi Arabia", "Amazon.sa + noon Grocery, Riyadh/Jeddah stock", "Zero duty [14], large market [41], next-day metro [44], temporary referral discount [28]."],
     ["2", "United Arab Emirates", "noon + Amazon.ae FBN/FBA, Dubai stock", "5% tariff [10], import gap [38], strongest online grocery growth [39]."],
     ["3", "Vietnam", "Local importer + Shopee/Lazada, HCMC pilot", "Demand and specialty shift [29] offset by 30% MFN [1] and declaration work [2]."],
     ["4", "Thailand", "Defer pending local roast or ASEAN origin", "40% tariff ceiling [8] and serial-number regime [5][7] raise cost and lead time."]],
    [34, 86, 176, 196], font=6.5)
flag("Ranking is an analyst decision rule weighting tariff, registration burden, channel fees and demand evidence; it is not a source-reported league table.")
PB()

# ---------------- p21 checklist ----------------
H("8. Phased 90-day entry checklist")
P("Owner roles are generic functions to be assigned to named staff or contracted partners. Effort is analyst estimate in person-days (pd) unless stated. Prerequisites are ordered: do not start a later phase before the gating item is complete.")
tbl([["Phase", "Task", "Owner role", "Effort", "Done when"],
     ["0-30: Foundation", "Confirm HS codes and duty rates for all four markets in official tariff portals; file a written classification memo.", "Trade compliance lead", "3 pd", "Memo signed; duty scenarios modelled."],
     ["0-30", "Select launch markets (Saudi + UAE) and appoint importers of record in both; sign regulatory responsibility letters.", "Country manager", "5 pd", "Two executed appointments."],
     ["0-30", "Prepare Arabic and English label artwork; remove unsubstantiated health claims.", "Brand / regulatory lead", "4 pd", "Artwork approved by importer."],
     ["0-30", "Open SFDA FIRS establishment file (Saudi) and ZAD account (UAE); list SKU data.", "Regulatory affairs lead", "6 pd", "Both portals show active records."],
     ["0-30", "Collect free-sale and origin certificates, ISO 17025 test results (VN) and Arabic label check.", "Quality lead", "5 pd", "Dossier complete per market."],
     ["31-60: Registration", "Submit Saudi product registration in FIRS; arrange licensed warehouse or small-importer pledge.", "Regulatory affairs lead", "6 pd", "SFDA product record active."],
     ["31-60", "File UAE ZAD application and Dubai FIRS item/label registration; obtain import permit template.", "Regulatory affairs lead", "6 pd", "ZAD certificate and FIRS approval."],
     ["31-60", "File Vietnam product self-declaration with VFA/provincial authority via the appointed importer.", "Vietnam regulatory lead", "5 pd", "Posted declaration retained."],
     ["31-60", "Open Amazon.sa, Amazon.ae and noon seller accounts; confirm Grocery/Food category rates in Seller Centre in writing.", "E-commerce lead", "5 pd", "Three accounts live; rate screenshots filed."],
     ["31-60", "Select 3PL/couriers (FBN/FBA plus local fallback); sign rate cards for Riyadh, Jeddah, Dubai and Abu Dhabi.", "Logistics lead", "5 pd", "Rate cards signed; cut-off times recorded."],
     ["31-60", "Build margin model using 9% Saudi food referral, 9% UAE noon food referral, 3-9% Amazon grocery; include VAT and storage.", "Finance analyst", "4 pd", "Model reviewed against 20% downside case."],
     ["61-90: Launch", "Ship first production lot to Saudi and UAE bonded/licensed stock; clear customs with full document set.", "Import operations lead", "6 pd", "Goods received; clearance records filed."],
     ["61-90", "Launch marketplace listings with Arabic content, origin story and roast-format guide; enable FBA/FBN.", "E-commerce lead", "6 pd", "Listings live and purchasable."],
     ["61-90", "Run paid discovery test and measure click-to-purchase, delivery time and return rate by platform.", "Growth lead", "5 pd", "Weekly dashboard with platform-level results."],
     ["61-90", "Decide Vietnam pilot SKU and Thai local-roast partner; start label review for Thailand.", "Country manager", "5 pd", "Pilot SKU and partner shortlist agreed."],
     ["61-90", "Set monthly fee-verification and SFDA/ZAD renewal calendar; assign escalation owner.", "Compliance lead", "2 pd", "Calendar live with named owners."]],
    [72, 214, 88, 38, 80], font=6.25)
S("8.1 Assumptions and limitations")
P("<b>Assumptions.</b> (1) The brand sells plain roasted whole bean or ground coffee in sealed retail packs, not ready-to-drink beverages or dairy mixes. (2) A local importer of record is available in each market. (3) Launch volumes stay under any small-importer threshold only where explicitly noted. (4) Platform rates are those published or compiled as of " + REPORT_DATE + " and may change without notice. <b>Limitations.</b> This is a desk study: no customs ruling, legal opinion, lab test or platform contract was obtained. Taste and price positioning marked 'analyst interpretation' are hypotheses for validation, not measured survey results. Fee figures from third-party compilations were checked against named platform help pages where those were accessible; reconfirm in Seller Centre before pricing.")
PB()

# ---------------- p22 references ----------------
H("9. References")
P("Inline [n] maps to the numbered named public source below. Regulatory and quantitative claims cite the named government agency, customs authority, government market report, platform help page or peer-reviewed study shown.", SMALL)
SP(1)
for n, name, url in SOURCES:
    P("<b>%d.</b> %s. <font face='Courier' size='5'>%s</font>" % (n, html.escape(name), html.escape(url)), REF)
# End-note omitted to keep references on one page; provenance is on the title page.

# ---------------- build ----------------
def decorate(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A"))
    canv.setLineWidth(0.6)
    canv.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45, A4[1]-33, "DTC specialty coffee - Southeast Asia and Middle East market entry")
    canv.drawRightString(A4[0]-45, A4[1]-33, BID)
    canv.line(45, 32, A4[0]-45, 32)
    canv.drawString(45, 22, "Public named sources only - estimates labelled - " + REPORT_DATE)
    canv.drawRightString(A4[0]-45, 22, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="DTC specialty coffee market entry: Southeast Asia and Middle East",
                      author="Bountix research report")
frame = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])
doc.build(story)
print("WROTE", PDF)
print("SOURCES", len(SOURCES))

# ---------------- verification ----------------
from pypdf import PdfReader
r = PdfReader(PDF)
n = len(r.pages)
assert 16 <= n <= 22, "page count out of range: %d" % n
text = "\n".join((p.extract_text() or "") for p in r.pages)
required = ["Executive summary", "Vietnam", "Thailand", "United Arab Emirates", "Saudi Arabia",
            "SWOT", "90-day entry checklist", "References", "Import duty", "Last-mile",
            "Consumer preferences", "E-commerce platforms"]
missing = [k for k in required if k.lower() not in text.lower()]
assert not missing, "missing sections: %s" % missing
for c in ["3. Vietnam", "4. Thailand", "5. United Arab Emirates", "6. Saudi Arabia"]:
    assert c.lower() in text.lower(), "country brief missing: " + c
print("VERIFY PASS: pages=%d; sections present=%s; sources=%d" % (n, len(required), len(SOURCES)))
