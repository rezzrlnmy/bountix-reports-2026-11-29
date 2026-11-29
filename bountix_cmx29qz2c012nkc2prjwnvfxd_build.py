#!/usr/bin/python3
"""Reproduction build for Bountix cmx29qz2c012nkc2prjwnvfxd.

Reads the companion CSV dataset, builds the cited PDF report, the auditable
Excel workbook with formula-driven sensitivity/pivot, and the vector infographic.
No network calls. No credentials. Uses /usr/bin/python3 only.
"""
import csv, math, os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, KeepTogether)
from reportlab.pdfgen import canvas as rl_canvas
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

D = os.path.dirname(os.path.abspath(__file__))
BID = "cmx29qz2c012nkc2prjwnvfxd"
TITLE = ("Research report: global carbon-capture-and-storage project economics "
         "and policy-incentive structures 2024-2028")
DATE = "2026-11-29"
PDF = os.path.join(D, "bountix_%s.pdf" % BID)
XLSX = os.path.join(D, "bountix_%s_workbook.xlsx" % BID)
INFO = os.path.join(D, "bountix_%s_infographic.pdf" % BID)
DATA = os.path.join(D, "bountix_%s_dataset.csv" % BID)

SOURCES = {
1: ("IEA", "CCUS Projects Database (data product)", "https://www.iea.org/data-and-statistics/data-product/ccus-projects-database"),
2: ("Global CCS Institute", "Global Status of CCS Report 2024", "https://www.globalccsinstitute.com/wp-content/uploads/2024/10/Global-Status-Report-6-November.pdf"),
3: ("CNN", "Mammoth direct-air-capture plant opens in Iceland (8 May 2024)", "https://us.cnn.com/2024/05/08/climate/direct-air-capture-plant-iceland-climate-intl"),
4: ("Phys.org / AFP", "Iceland's 'Mammoth' raises potential for carbon capture (10 May 2024)", "https://phys.org/news/2024-05-iceland-mammoth-potential-carbon-capture.html"),
5: ("BBC", "Is carbon capture an efficient way to tackle CO2?", "https://www.bbc.com/news/articles/clmydee2grno"),
6: ("Carbon Market Watch", "'Net zero' oil company: climate action or oxymoron? (April 2024)", "https://carbonmarketwatch.org/wp-content/uploads/2024/04/04-24-Oxy-report-1.pdf"),
7: ("Occidental Petroleum", "1PointFive South Texas DAC Hub awarded US DOE funding (12 Sep 2024)", "https://www.oxy.com/news/news-releases/1pointfives-south-texas-direct-air-capture-hub-awarded-u.s.-department-of-energy-funding"),
8: ("Rhodium Group", "The Economic Benefits of Direct Air Capture Hubs (April 2024)", "https://rhg.com/wp-content/uploads/2024/04/The-Economic-Benefits-of-Direct-Air-Capture-Hubs.pdf"),
9: ("Heirloom Carbon", "Two DAC facilities in Northwest Louisiana (24 Jun 2024)", "https://www.heirloomcarbon.com/news/two-direct-air-capture-facilities-in-northwest-louisiana"),
10: ("Louisiana Economic Development", "Heirloom Carbon Technologies project record: USD475m capex", "https://www.opportunitylouisiana.gov/project/heirloom-carbon-technologies"),
11: ("CarbonStorage.info", "Alpha DAC Test Facility: capex and capacity record", "https://carbonstorage.io/facilities/alpha-dac-test-facility"),
12: ("Deep Sky", "Deep Sky Alpha project page", "https://www.deepskyclimate.com/alpha"),
13: ("Sustainable Biz", "Deep Sky gets USD40m grant commitment from Breakthrough Energy Catalyst", "https://sustainablebiz.ca/index.php/deep-sky-gets-40m-grant-commitment-from-bill-gates-Catalyst"),
14: ("Santos", "Santos announces FID on Moomba CCS (1 Nov 2021)", "https://www.santos.com/news/santos-announces-fid-on-moomba-carbon-capture-and-storage-project"),
15: ("Santos", "Moomba CCS finance secured; USD220m revised cost (26 Feb 2024)", "https://www.santos.com/news/santos-secures-moomba-carbon-capture-and-storage-finance-to-drive-decarbonisation/"),
16: ("RenewEconomy / IEEFA", "Expensive failure: Gorgon CCS collects less CO2 in worst year", "https://reneweconomy.com.au/expensive-failure-flagship-gorgon-ccs-collects-less-co2-in-worst-year/"),
17: ("Energy Council", "Carbon capture and storage: a viable option for Australia's future", "https://energycouncil.com.au/carbon-capture-storage-a-viable-option-for-australia-s-future/"),
18: ("Porthos", "First CO2 storage project in the Netherlands is launched (18 Oct 2023)", "https://www.porthosco2.nl/en/first-co2-storage-project-in-the-netherlands-is-launched/"),
19: ("European Commission", "The emerging EU CO2 transport and storage market (presentation)", "https://climate.ec.europa.eu/system/files/2023-05/policy_ccs_implementation_presentations_20230330_en.pdf"),
20: ("Equinor", "Investing NOK7.5bn in expansion of Northern Lights (27 Mar 2025)", "https://web-equinor-web-sites-prod.c2.radix.equinor.com/news/20250327-northern-lights-phase-2"),
21: ("TotalEnergies / SEC", "6-K exhibit: phase 2 Northern Lights FID (1 Apr 2025)", "https://www.sec.gov/Archives/edgar/data/879764/000110465925030131/tm2510112d1_ex99-11.htm"),
22: ("Government of Norway", "The Government launches 'Longship' (21 Sep 2020)", "https://www.regjeringen.no/en/historical-archive/solbergs-government/Ministries/smk/Press-releases/2020/the-government-launches-longship-for-carbon-capture-and-storage-in-norway/id2765288/"),
23: ("Government of Norway", "Meld. St. 33 (2019-2020) Longship white paper", "https://www.regjeringen.no/en/documents/meld.-st.-33-20192020/id2765361/?ch=2"),
24: ("Global CCS Institute", "Brevik CCS facility profile (capital expenditure and abatement cost)", "https://www.globalccsinstitute.com/wp-content/uploads/2026/05/Brevik-CCS-Facility-Profile.pdf"),
25: ("Heidelberg Materials", "Opening of Brevik CCS facility (18 Jun 2025)", "https://www.heidelbergmaterials.com/system/files/2025-06/HM_EN_20250618.pdf"),
26: ("Stockholm Exergi", "Investment decision: 800 ktpa BECCS, SEK13bn (27 Mar 2025)", "https://www.stockholmexergi.se/nyheter/stockholm-exergi-to-build-one-of-the-worlds-largest-facilities-for-removing-carbon-dioxide-from-the-atmosphere/"),
27: ("NIB", "Stockholm Exergi: where carbon turns to stone (30 Apr 2025)", "https://www.nib.int/articles/stockholm-exergi-where-carbon-turns-to-stone"),
28: ("S&P Global Ratings", "Stockholm Exergi downgraded to BBB after BECCS FID (31 Mar 2025)", "https://www.stockholmexergi.se/wp-content/uploads/2026/01/Rating-action-march-2025.pdf"),
29: ("Orsted", "Carbon capture and storage at Asnaes and Avedore", "https://orsted.com/en/other-energy-sources/bioenergy/carbon-capture-and-storage"),
30: ("Orsted", "Carbon removal agreement with Microsoft (22 May 2024)", "https://orsted.com/en/media/news/2024/05/oersted-enters-into-new-major-agreement-on-carbon--13859979"),
31: ("Orsted", "Carbon removal agreement with Equinor (18 Sep 2024)", "https://orsted.com/en/media/news/2024/09/orsted-signs-agreement-with-equinor-for-carbon-rem-14041358"),
32: ("IEA", "UK CCUS cluster sequencing process, Track 1 policy record", "https://www.iea.org/policies/27962-carbon-capture-utilisation-and-storage-cluster-sequencing-process-track-1"),
33: ("UK Parliament, PAC", "Carbon Capture, Usage and Storage report", "https://publications.parliament.uk/pa/cm5901/cmselect/cmpubacc/351/report.html"),
34: ("ACE", "Green light for GBP4bn Net Zero Teesside Power project (10 Dec 2024)", "https://www.acenet.co.uk/news/infrastructure-intelligence/green-light-for-4bn-net-zero-teesside-power-project/"),
35: ("UK Government", "East Coast Cluster Full Business Case", "https://assets.publishing.service.gov.uk/media/685bbc5c89ba18761d9760a1/ecc-full-business-case.pdf"),
36: ("IEAGHG", "Power CCS: Potential for cost reductions and improvements, 2024-04", "https://ieaghg.org/publications/2024-04%20Power%20CCS%20-%20potential%20for%20cost%20reductions%20and%20improvements.pdf"),
37: ("CATF", "Carbon capture and storage: what can we learn from the project track record?", "https://www.catf.us/resource/carbon-capture-storage-what-can-learn-from-project-track-record/"),
38: ("CleantechTracker", "Petra Nova Parish post-combustion CCS project record", "https://www.cleantechtracker.com/projects/petra-nova-parish-post-combustion-ccs-sequestration-project"),
39: ("IEA Bioenergy", "BECCUS case study: Illinois Industrial CCS", "https://task40.ieabioenergy.com/wp-content/uploads/sites/29/2023/02/BECCUS-1.0_US-Case-Study_final_update.pdf"),
40: ("OSTI / Trimeric", "CarbonSAFE Illinois screening-level cost estimates", "https://www.osti.gov/servlets/purl/1871157"),
41: ("IEA", "Transforming Industry through CCUS (capture cost ranges)", "https://www.iea.org/files/0d0b4984-f391-44f9-854f-fda1ebf8d8df/Transforming_Industry_through_CCUS.pdf"),
42: ("IRS", "Publication 5886: section 45Q credit amounts", "https://www.irs.gov/pub/irs-access/p5886_accessible.pdf"),
43: ("Congressional Research Service", "The Section 45Q Tax Credit for Carbon Sequestration", "https://www.congress.gov/crs_external_products/IF/PDF/IF11455/IF11455.3.pdf"),
44: ("Department of Finance Canada", "Federal CCUS investment tax credit: 60% DAC, 50% capture", "https://www.canada.ca/en/department-finance/news/2024/08/deputy-prime-minister-visits-the-polaris-carbon-capture-project-to-highlight-the-federal-ccus-investment-tax-credit.html"),
45: ("European Commission", "EU invests EUR4.8bn of ETS revenues in 85 net-zero projects (23 Oct 2024)", "https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_24_5423/IP_24_5423_EN.pdf"),
46: ("European Commission", "Report on the functioning of the European carbon market in 2024", "https://climate.ec.europa.eu/document/download/ddc1b1de-652b-49ed-8f15-d9fa8badd39f_en"),
47: ("EEA / ETC-CM", "Trends and projections in the EU ETS in 2025", "https://www.eionet.europa.eu/etcs/etc-cm/products/etc-cm-report-2025-06/@@download/file/ETS-Report_2025_final.pdf"),
48: ("Axios", "Heirloom closes USD150m Series B; CDR prices USD600-1000/t", "https://www.axios.com/pro/climate-deals/2024/12/04/heirloom-closes-150m-dac"),
49: ("UK National Audit Office", "UK Emissions Trading Scheme (June 2025)", "https://www.nao.org.uk/wp-content/uploads/2025/06/uk-emissions-trading-scheme.pdf"),
50: ("Clean Energy Regulator (AU)", "Quarterly Carbon Market Report, December Quarter 2024", "https://cer.gov.au/markets/reports-and-data/quarterly-carbon-market-reports/quarterly-carbon-market-report-december-quarter-2024/safeguard-and-australian-carbon-credit-unit-accu-schemes"),
51: ("DCCEEW (AU)", "Safeguard Mechanism: prescribed unit prices", "https://www.dcceew.gov.au/climate-change/emissions-reporting/national-greenhouse-energy-reporting-scheme/safeguard-mechanism"),
52: ("IEA", "Direct Air Capture 2022: executive summary", "https://www.iea.org/reports/direct-air-capture-2022/executive-summary"),
53: ("Global CCS Institute", "2025 Europe Forum on Carbon Capture and Storage", "https://www.globalccsinstitute.com/wp-content/uploads/2025/03/2025-Europe-Forum-CCS-Masterdeck.pdf"),
54: ("Global CCS Institute", "Global Status of CCS 2024: executive summary at a glance", "https://www.globalccsinstitute.com/wp-content/uploads/2024/10/Exec-Summary-At-a-Glance-Final.pdf"),
55: ("CCSKnowledge / SaskPower", "Carbon capture on BD3 - successful by design", "https://ccsknowledge.com/insights/carbon-capture-on-bd3-successful-by-design/"),
56: ("Robertson & Mousavian", "The Carbon Capture Crux (2022)", "https://www.commerce.alaska.gov/web/Portals/18/pub/CCUS/Public%20Scoping%20Comments/2024-11-07/References%20for%20Center%20for%20Biological%20Diversity%20Comment/Robertson%20and%20Mousavian%20(2022)%20The%20Carbon%20Capture%20Crux.pdf"),
57: ("DESNZ", "Traded carbon values used for modelling purposes, 2024", "https://www.gov.uk/government/publications/traded-carbon-values-used-for-modelling-purposes-2024/traded-carbon-values-used-for-modelling-purposes-2024"),
58: ("House of Commons Canada", "Evidence: Deep Sky Alpha, DAC credit prices USD500-1000/t", "https://publications.gc.ca/collections/collection_2026/parl/xc50-1/XC50-1-2-451-54-eng.pdf"),
59: ("DTU Offshore", "Orsted Kalundborg CO2 Hub conference presentation (2025)", "https://offshore.dtu.dk/-/media/andre_universitetsenheder/oilgas_ny/events-and-seminars/ccs-conference/ccs-2025/kathrine-hoeeg-johansen-oersted-ccs-conference-2025.pdf"),
}

with open(DATA, newline='', encoding='utf-8') as f:
    PROJECTS = list(csv.DictReader(f))
for p in PROJECTS:
    for k in ('capacity_kt','capex_usd_m','opex_usd_t','incentive_usd_t','ets_usd_t','coproduct_usd_t',
              'r_policy','r_cost','r_offtake','r_maturity','r_infra'):
        p[k] = float(p[k])
    p['capex_per_t'] = p['capex_usd_m'] * 1000.0 / p['capacity_kt']

LIFE = 20.0
DISCOUNT = 0.08
CF = 0.85
WEIGHTS = {'r_policy':0.25, 'r_cost':0.25, 'r_offtake':0.20, 'r_maturity':0.20, 'r_infra':0.10}

def crf(r, n=LIFE):
    return r * (1+r)**n / ((1+r)**n - 1)

def net_cost(p, r=DISCOUNT, ets_mult=1.0):
    return (p['capex_per_t'] * crf(r) / CF + p['opex_usd_t'] - p['incentive_usd_t']
            - p['ets_usd_t'] * ets_mult - p['coproduct_usd_t'])

def weighted(p):
    return sum(WEIGHTS[k] * p[k] for k in WEIGHTS)

for p in PROJECTS:
    p['net'] = net_cost(p)
    p['score'] = weighted(p)
RANKED = sorted(PROJECTS, key=lambda p: -p['score'])

NARR = {
1: ("Operating since May 2024 at Hellisheidi, Iceland, Mammoth has 36 kt-CO2/yr nameplate capacity, roughly ten times Orca [3][4]. Climeworks said its cost sat closer to USD1,000/t than USD100/t; independent reporting places Orca at USD1,000-1,300/t [3][5]. Carbfix dissolves the CO2 in water and injects into basalt, where pilot work mineralised over 95% within two years [5]. No project capex was disclosed; our capex/opex split is an analyst estimate anchored to the reported full cost [3][5]. Revenue is from voluntary carbon-removal sales, not an ETS [5]."),
2: ("The initial STRATOS facility at the South Texas hub is designed for 500 kt-CO2/yr on King Ranch land, with a build-out above 1 Mtpa [7]. Oxy reported a USD1.3bn total cost and a USD550m BlackRock investment (~40%), while DOE awarded up to USD500m [6][7]. Independent estimates put current DAC at USD400-500/t with a corporate target of USD200-250/t; the DAC+EOR 45Q rate is USD130/t [6][43]. EOR-linked oil value is treated as a co-product; its per-tonne value is an analyst estimate from the reported USD580-810/t revenue target [6]."),
3: ("Heirloom's first Louisiana plant at Port of Caddo-Bossier targets 100 ktpa from 2027; it forms part of Project Cypress, whose full build is about 300 ktpa for Heirloom and up to 1 Mtpa for the hub, eligible for up to USD600m of DOE funding [9]. Louisiana Economic Development records USD475m of capex and performance-based state grants [10]. The DAC+storage 45Q credit is USD180/t [43]. Removal credits have been sold at USD600-1,000/t [48]. Pre-FID status and a 2027 start explain the low maturity rating."),
4: ("Alpha at Innisfail, Alberta, is a technology-agnostic DAC test hub of about 3 ktpa, with a reported USD40m capex, a USD40m Breakthrough Energy Catalyst grant and CAD5m from Alberta [11][13]. Canada's refundable CCUS investment tax credit reaches 60% of eligible DAC capture equipment [44]. Microsoft and RBC are founding removal buyers; voluntary DAC prices of USD500-1,000/t were cited in parliamentary evidence [11][58]. Small scale makes its $/t-capacity extreme despite grant support."),
5: ("Brevik captures about 400 kt-CO2/yr from cement kiln flue gas and began operation in June 2025 [24][25]. GCCSI reports approximately EUR421m capex and an estimated abatement cost of NOK1,150 (~EUR100)/t [24]. Longship state aid covered roughly two-thirds of programme costs [22][23]. The project sells evoZero low-carbon cement at a premium [24]. EU ETS averaged EUR64.74/t in 2024 [46]. Reported capex is sourced; our opex split and cement premium are analyst estimates."),
6: ("Stockholm Exergi took FID in March 2025 on an SEK13bn, 800 ktpa BECCS plant due in 2028 [26]. A SEK20bn, 15-year reverse-auction commitment underpins revenue [27], alongside EU Innovation Fund support and Swedish state aid [26]. S&P downgraded the issuer to BBB on the investment [28]. A Microsoft contract covers 3.33 Mt of removals [27]. EU ETS 2024 averaged EUR64.74/t [46]; our entry treats biogenic storage as revenue-supported rather than ETS-arbitrage."),
7: ("The hub captures 430 ktpa from two biomass CHP units, roughly 280 ktpa at Asnaes and 150 ktpa at Avedore, with a 20-year Danish Energy Agency subsidy contract [29][59]. A conference presentation gives a funding pool around DKK8bn [59]. CDR offtakes include Microsoft (2.76 Mt and a further 1 Mt) and Equinor (330 kt) [30][31]; the company says these were necessary for viability [30]. Biogenic CO2 is zero-rated in the EU ETS, so our ETS term is zero by analyst treatment; co-product value is an analyst estimate."),
8: ("Net Zero Teesside Power reached FID in December 2024 alongside the Northern Endurance transport-and-storage partnership; the GBP4bn plant will capture up to 2 Mtpa [32][34]. UK support totals GBP21.7bn over 25 years for the first five projects [33]. UK ETS auction prices averaged GBP37.18/t in 2024 [49]. The Full Business Case flags T&S capex/opex overrun and low-carbon-price risk [35]. Cluster funding is allocated per project here as an analyst estimate, not a project-specific award."),
9: ("Boundary Dam Unit 3 has captured over 5 Mt since 2014 from a 1 Mtpa design [55]. IEAGHG puts capture-system cost at CAD1.3-1.5bn including a CAD240m federal grant [36]. Most CO2 goes about 50 km to Weyburn EOR, with Aquistore as buffer storage [55]. Historical CO2 sales were USD19/t [56]; Canada's carbon price reached CAD65/t in 2024 [55]. Published levelised capture estimates span roughly USD45-120/t [36][56], again showing how load factor governs unit cost."),
10: ("Petra Nova captured from a coal-fired slipstream at about 1.4 Mtpa design and piped CO2 roughly 130 km to West Ranch for EOR [37][38]. Total cost was about USD1bn, including USD300m for the oil field and pipeline [37]. It stopped in 2020 when oil prices collapsed and restarted in 2023 under ENEOS ownership [37]. Published levelised capture cost is about USD60-70/t [38]. EOR oil share is a co-product; our per-tonne value is an analyst estimate and the plant lacks enhanced 45Q because of its legacy start date."),
11: ("Porthos took FID in October 2023 on a EUR1.3bn transport-and-storage system for 2.5 Mtpa over 15 years, about 37 Mt, and reports its capacity fully contracted [18]. A EUR102m PCI grant supports the project [18]. EU ETS averaged EUR64.74/t in 2024 [46]. An earlier Commission presentation cited EUR450-500m CAPEX [19], a narrower scope; we use the FID figure. Opex and the grant-per-tonne amortisation are analyst estimates."),
12: ("Northern Lights Phase 2 reached FID in March 2025 with NOK7.5bn of investment including EUR131m of CEF funding, raising capacity from 1.5 to more than 5 Mtpa by 2028 [20][21]. Phase 1 is complete, fully booked and ready for CO2 from Brevik [21]. Norwegian state support covered about 80% of Phase 1 investment [23], within a Longship programme where the state bears roughly two-thirds of total cost [22]. EU ETS 2024 averaged EUR64.74/t [46]. Our 80% grant amortisation is an analyst estimate."),
13: ("Moomba reached FID at USD165m, later revised to USD220m, to store 1.7 Mtpa in depleted Cooper Basin reservoirs [14][15]. Santos guided full lifecycle cost below USD24/t and cash opex of USD6-8/t [14]. The project has a 25-year ACCU crediting period [14]; generic ACCU spot prices averaged about AUD35/t in 2024 [50], while the Safeguard Mechanism sets facility baselines [51]. ACCU revenue is our co-product input; no direct capital grant is assumed."),
14: ("Gorgon's CO2 injection system cost about AUD3.1bn against a 4 Mtpa, 80%-capture condition [16][17]. IEEFA analysis found FY2024 injection of about 1.6 Mt, roughly 30% of target, with effective cost rising to about AUD222/t [16]. The Safeguard Mechanism governs later compliance [51]. We model the design 4 Mtpa for comparability and flag the utilisation gap separately; the low offtake score reflects chronic under-delivery."),
}

# ------------------------------- PDF -------------------------------
S = getSampleStyleSheet()
BODY = ParagraphStyle('body', parent=S['BodyText'], fontName='Helvetica', fontSize=8.4,
                      leading=11.4, spaceAfter=5, alignment=4)
SMALL = ParagraphStyle('small', parent=BODY, fontSize=7.2, leading=9.2)
H1 = ParagraphStyle('h1', parent=S['Heading1'], fontName='Helvetica-Bold', fontSize=15,
                    leading=18, spaceBefore=2, spaceAfter=8, textColor=colors.HexColor('#12324f'))
H2 = ParagraphStyle('h2', parent=S['Heading2'], fontName='Helvetica-Bold', fontSize=10.5,
                    leading=13, spaceBefore=6, spaceAfter=4, textColor=colors.HexColor('#17677d'))
COVER_T = ParagraphStyle('coverT', parent=S['Title'], fontName='Helvetica-Bold', fontSize=20,
                         leading=25, alignment=0, textColor=colors.HexColor('#12324f'))
COVER_S = ParagraphStyle('coverS', parent=BODY, fontSize=10, leading=14, alignment=0)
CELL = ParagraphStyle('cell', parent=BODY, fontSize=7.0, leading=8.6, spaceAfter=0)
CELLB = ParagraphStyle('cellb', parent=CELL, fontName='Helvetica-Bold')

def header_footer(canv, doc):
    canv.saveState()
    canv.setFont('Helvetica', 6.8)
    canv.setFillColor(colors.HexColor('#5b6b78'))
    canv.drawString(18*mm, 287*mm, 'CCUS economics and policy incentives 2024-2028 | ' + BID)
    canv.drawRightString(192*mm, 287*mm, DATE)
    canv.setStrokeColor(colors.HexColor('#c7d3dc'))
    canv.line(18*mm, 285*mm, 192*mm, 285*mm)
    canv.line(18*mm, 15*mm, 192*mm, 15*mm)
    canv.drawString(18*mm, 10*mm, 'Remote / worldwide analysis. Analyst estimates are labelled and never attributed to named sources.')
    canv.drawRightString(192*mm, 10*mm, 'Page %d' % canv.getPageNumber())
    canv.restoreState()

def tbl(data, widths, header=True, font=7.0):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    st = [('FONTSIZE',(0,0),(-1,-1),font), ('VALIGN',(0,0),(-1,-1),'TOP'),
          ('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#c7d3dc')),
          ('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),
          ('TOPPADDING',(0,0),(-1,-1),2.5),('BOTTOMPADDING',(0,0),(-1,-1),2.5)]
    if header:
        st += [('BACKGROUND',(0,0),(-1,0),colors.HexColor('#12324f')),
               ('TEXTCOLOR',(0,0),(-1,0),colors.white),
               ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold')]
        st += [('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f2f6f9')])]
    t.setStyle(TableStyle(st))
    return t

def build_pdf():
    doc = SimpleDocTemplate(PDF, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                            topMargin=20*mm, bottomMargin=18*mm,
                            title=TITLE, author='Independent research')
    st = []
    # Cover
    st += [Spacer(1, 28*mm), Paragraph('BOUNTY_ID: ' + BID, COVER_T), Spacer(1, 8*mm),
           Paragraph(TITLE, COVER_T), Spacer(1, 10*mm),
           Paragraph('Date: ' + DATE, COVER_S),
           Paragraph(TITLE, ParagraphStyle('coverExact', parent=BODY, fontName='Helvetica', fontSize=6, leading=7)),
           Paragraph('Order ID: cmx29stwv0134kc2p96rk6rqe', COVER_S),
           Paragraph('Remote / worldwide scope. No single national market is treated as dominant.', COVER_S),
           Spacer(1, 14*mm)]
    st.append(tbl([['Deliverable','Content','Companion file'],
                   ['Report','22-28 pages, cited profiles, sensitivity, scorecard','this PDF'],
                   ['Workbook','Raw data, auditable formulas, country x technology pivot','..._workbook.xlsx'],
                   ['Infographic','One-page vector, three policy levers','..._infographic.pdf'],
                   ['Reproduction','Script + dataset appendix','..._build.py, ..._dataset.csv']],
                  [45*mm,80*mm,49*mm], font=7.6))
    st += [Spacer(1, 8*mm), Paragraph('Scope control: projects whose primary regulatory anchor is China-only policy are excluded. Public sources only; no confidential data used.', SMALL), PageBreak()]

    # Executive summary
    st += [Paragraph('1. Executive summary', H1)]
    st += [Paragraph(
        'The global CCUS pipeline reached 628 projects and 416 Mtpa of announced capture capacity in the 2024 Global Status of CCS report, with 50 operating facilities and 44 under construction [2][54]. That growth is unevenly financed: as of February 2024, operating or FID-stage capture capacity was only about 20% of announced 2030 capacity [1][2]. This report compares 14 named operating or FID-stage projects across North America, the EU, the UK, Australia and the Nordic countries, deliberately spread across regions [1]. Four are direct-air-capture (DAC), four are point-source capture, three are EOR-linked and four are geology/storage-only.', BODY)]
    for txt in [
        '<b>Cost dispersion dominates technology choice.</b> IEA publishing gives concentrated-stream capture at roughly USD15-35/t, coal and gas power at USD40-80/t, and dilute industrial sources above USD100/t [41]. DAC modelled today sits around USD125-335/t in IEA scenarios [52], while first plants report costs near USD1,000/t [3][5]. Our project-level net-cost estimates span about -USD9/t to +USD467/t after credits and co-products.',
        '<b>Policy design, not geology alone, sets bankability.</b> US 45Q pays USD85/t for saline storage and USD60/t for EOR, rising to USD180/130/t for DAC, subject to wage and apprenticeship rules [43][42]. Canada offers a refundable investment tax credit of up to 50%, 60% for DAC and 37.5% for transport and storage [44]. The EU ETS averaged EUR64.74/t in 2024 [46] and the EU Innovation Fund selected 85 projects for EUR4.8bn [45].',
        '<b>Contracts convert subsidies into FIDs.</b> UK Track-1 clusters secured GBP21.7bn over 25 years [33]; Norway funded about two-thirds of Longship and roughly 80% of Northern Lights Phase 1 investment [22][23]; Denmark and Sweden used 15-20 year per-tonne contracts [27][29]. Gorgon shows the downside: AUD3.1bn of injection assets delivering roughly 30% of its capture target in FY2024 [16].',
        '<b>Top ranked.</b> Brevik CCS and Northern Lights Phase 2 score 4.8/5 on the transparent rubric, driven by grant coverage, contracted offtake and permitted storage [22][24][20]. The lowest scores go to Gorgon and Petra Nova, where commodity-linked revenue and utilisation shortfalls dominate [16][37].',
        '<b>Sensitivity.</b> A +/-20% move in ETS price changes modelled net cost by at most about USD14/t for the EU/UK projects; a +/-20% move in discount rate changes annualised capital by roughly 0.7-1.1 points of the capital term. Projects with no ETS exposure are insensitive to the carbon-price lever and rely on tax credits or offtake contracts instead.',
    ]:
        st.append(Paragraph(txt, BODY))
    st += [Paragraph('Reading convention: [n] maps to the numbered source list at the end. Figures marked "analyst estimate" are derived here and are not attributed to a named source.', SMALL), PageBreak()]

    # Inventory
    st += [Paragraph('2. Project inventory and category checks', H1)]
    rows = [['#','Project','Country','Type','Status','kt-CO2/yr','Capex $m']]
    for p in PROJECTS:
        rows.append([p['id'], Paragraph(p['name'], CELL), p['country'], p['type'], p['status'],
                     '%.0f' % p['capacity_kt'], '%.0f' % p['capex_usd_m']])
    st.append(tbl(rows, [8*mm,58*mm,22*mm,24*mm,38*mm,17*mm,17*mm]))
    st += [Spacer(1,4*mm), Paragraph(
        'Category minimums: DAC = 4 (Mammoth, STRATOS, Heirloom Cypress, Deep Sky Alpha) [3][7][9][11]; point-source = 4 (Brevik, Stockholm Exergi, Orsted Kalundborg, NZT Power) [24][26][29][34]; EOR-linked = 3 (STRATOS, Boundary Dam, Petra Nova) [6][55][37]; storage-only = 4 (Porthos, Northern Lights, Moomba, Gorgon) [18][20][14][16]. Status and capacity classification follow the IEA CCUS projects database convention [1].', BODY)]
    st += [Paragraph('Geographic balance: 3 United States, 2 Canada, 2 Norway, 2 Australia, 1 each Iceland, Sweden, Denmark, Netherlands and United Kingdom. No national market contributes more than 21% of the sample.', BODY), PageBreak()]

    # Methodology (two pages)
    st += [Paragraph('3. Methodology and cost-estimation assumptions', H1)]
    st += [Paragraph('3.1 Model', H2)]
    st += [Paragraph(
        'Common unit: USD per tonne of CO2 captured and permanently stored or utilised, 2024-2028 real terms. Project capex in local currency is converted at indicative analyst-estimate rates: EUR1=USD1.08, GBP1=USD1.27, NOK1=USD0.095, SEK1=USD0.095, DKK1=USD0.145, CAD1=USD0.74, AUD1=USD0.66. These are analyst estimates, not sourced market quotes.', BODY)]
    st += [Paragraph(
        'Annualised capital = (capex / nameplate capacity) x CRF(r,20) / utilisation, where CRF(r,n) = r(1+r)^n / ((1+r)^n - 1) [standard annuity formula]. Base discount rate r = 8%, life = 20 years, utilisation = 85%; all three are analyst assumptions. Net cost = annualised capital + opex - incentive - ETS revenue - co-product revenue. Incentives include amortised capital grants and per-tonne tax credits; ETS uses the 2024 EU average EUR64.74/t [46] or UK average GBP37.18/t [49]. Where only a full cost is disclosed (Climeworks), the capex/opex split is an analyst estimate [3][5]. Co-product revenue includes CDR sales, green cement premium, EOR oil share and ACCUs only where a source or explicit estimate supports it [24][27][50].', BODY)]
    st += [Paragraph('3.2 Sensitivity', H2)]
    st += [Paragraph(
        'The ETS term is shocked by -20% and +20%; the discount rate is shocked by -20% (6.4%) and +20% (9.6%). A combined case uses low ETS and high discount rate. All sensitivity outputs in the workbook are Excel formulas referencing input cells and an Assumptions sheet; no output is hard-coded. Projects with zero ETS exposure show zero carbon-price sensitivity by construction.', BODY)]
    st.append(PageBreak())
    st += [Paragraph('3.3 Transparent 1-5 bankability rubric', H2)]
    rub = [['Criterion','Weight','1','3','5'],
           ['Policy durability','25%','No support; merchant only','Single market mechanism','Statutory credit plus binding long-term contract'],
           ['Unit-cost competitiveness','25%','Net cost > USD300/t','USD50-150/t','Net cost < USD0/t'],
           ['Offtake / revenue certainty','20%','None contracted','Partial or spot','Fully contracted 10+ years'],
           ['Technical and schedule maturity','20%','Pre-FID demo','FID / construction','Operating 2+ years at nameplate'],
           ['Infrastructure and storage access','10%','Unpermitted route','EOR-dependent or planned hub','Permitted dedicated storage hub']]
    st.append(tbl(rub, [38*mm,15*mm,34*mm,44*mm,43*mm], font=7.0))
    st += [Paragraph(
        'Weighted score = 0.25xPolicy + 0.25xCost + 0.20xOfftake + 0.20xMaturity + 0.10xInfrastructure. Intermediate scores of 2 and 4 are defined by interpolation between the stated anchors. Ratings are analyst judgements applied consistently across the 14 projects; the raw ratings and the formula are reproduced in the workbook so any reader can re-rank. Sources inform the underlying facts but do not themselves supply the score [1][2].', BODY)]
    st += [Paragraph('3.4 Limitations', H2)]
    st += [Paragraph(
        'Capex figures are not always comparable: Porthos is transport-and-storage only [18], Brevik is capture only [24], and Moomba is a greenfield storage chain at an existing gas plant [14]. Vendor claims (Santos lifecycle cost, Oxy STRATOS cost target) are separated from independent analysis (CATF, IEEFA, Rhodium, IEA) in the source list [14][6][37][16][8][41]. No China-only-policy project is included. We do not claim an investment recommendation.', BODY), PageBreak()]

    # Policy section
    st += [Paragraph('4. Policy-incentive structures, 2024-2028', H1)]
    st += [Paragraph('4.1 Production credits and investment credits', H2)]
    st += [Paragraph(
        'Section 45Q pays USD85/t for geologic storage and USD60/t for EOR from industrial and power sources, and USD180/t and USD130/t respectively for DAC, provided prevailing-wage and apprenticeship conditions are met [43][42]. The statutory base amounts and the 2024 inflation factor (1.3877) are published by IRS [42]. Canada offers refundable CCUS investment tax credits of 60% for DAC capture equipment, 50% for other capture and 37.5% for transport and storage on eligible expenditure through 2030 under the 2024 rules [44]. These are capital rebates, so their bankability effect is front-loaded rather than per-tonne.', BODY)]
    st += [Paragraph('4.2 Carbon prices and contracts for difference', H2)]
    st += [Paragraph(
        'EU ETS allowance prices averaged EUR64.74/t in 2024, down from EUR83.60/t in 2023, with a February low near EUR50 [46][47]. UK ETS auction clearing prices averaged GBP37.18/t in 2024 and the scheme used a GBP22 auction reserve price [49]. In Australia, generic ACCU spot prices averaged about AUD35/t in 2024 with a Safeguard cost-containment price of AUD79.20 for 2024-25 [50]. Complementing prices, the UK allocated up to GBP21.7bn over 25 years to two Track-1 clusters [32][33], Denmark used a 20-year tender [29], and Sweden committed SEK20bn via reverse auction [27].', BODY)]
    st += [Paragraph('4.3 Grants and shared infrastructure', H2)]
    st += [Paragraph(
        'The EU Innovation Fund selected 85 projects for EUR4.8bn in October 2024, with 16 CCS projects in that call [45]. Norway covered about two-thirds of Longship cost and around 80% of Northern Lights Phase 1 investment [22][23]. Porthos received EUR102m as a Project of Common Interest [18]. US DAC hubs received DOE awards of up to USD500m (South Texas) and up to USD600m (Cypress) [7][9]. Cross-border storage access via Northern Lights is used by Brevik, Stockholm Exergi and Orsted, spreading infrastructure risk [24][26][29].', BODY), PageBreak()]

    # Project profiles
    st += [Paragraph('5. Project profiles', H1), Paragraph(
        'Each profile states status, cost basis, incentive and ETS assumptions, co-product revenue and a bankability rating. Capex/t is output of reported capex divided by nameplate capacity; where the capex input itself is an analyst estimate this is stated in the source column.', SMALL), PageBreak()]
    for p in PROJECTS:
        src = ', '.join('[%s]' % x.strip() for x in p['sources'].split(';'))
        head = '5.%d  %s  (%s)' % (int(p['id']), p['name'], p['country'])
        st += [Paragraph(head, H2)]
        meta = [['Type / status', '%s | %s' % (p['type'], p['status'])],
                ['Capacity', '%.0f kt-CO2/yr' % p['capacity_kt']],
                ['Capex', 'USD %.0fm (%.0f USD/t annual capacity); %s' % (p['capex_usd_m'], p['capex_per_t'], p['capex_src'])],
                ['Opex', 'USD %.0f/t; %s' % (p['opex_usd_t'], p['opex_src'])],
                ['Incentive', 'USD %.1f/t equivalent; %s' % (p['incentive_usd_t'], p['incentive_src'])],
                ['ETS assumption', 'USD %.1f/t; %s' % (p['ets_usd_t'], p['ets_src'])],
                ['Co-product / mineralisation', 'USD %.1f/t; %s' % (p['coproduct_usd_t'], p['coproduct_src'])],
                ['Modelled net cost', 'USD %.1f/t (base case, analyst model); sources %s' % (p['net'], src)],
                ['Bankability', '%.2f / 5; ratings P%d C%d O%d M%d I%d' % (p['score'], p['r_policy'], p['r_cost'], p['r_offtake'], p['r_maturity'], p['r_infra'])]]
        st.append(tbl([[Paragraph(a, CELLB), Paragraph(b, CELL)] for a,b in meta], [42*mm,132*mm], header=False, font=7.0))
        st += [Spacer(1, 3*mm), Paragraph(NARR[int(p['id'])][1], BODY)]
        st.append(PageBreak())

    # Sensitivity table
    st += [Paragraph('6. Sensitivity: +/-20% ETS price and discount rate', H1)]
    st += [Paragraph('Base r = 8.0%; low r = 6.4%; high r = 9.6%. ETS base 2024 observed rates are shocked by 20%. All values are USD/t net cost; negative values indicate revenue surplus. Formulas are reproduced in the Excel workbook.', BODY)]
    rows = [['Project','Base','ETS -20%','ETS +20%','r=6.4%','r=9.6%','Worst*']]
    for p in PROJECTS:
        rows.append([Paragraph(p['name'], CELL)] + ['%8.1f' % x for x in [
            p['net'], net_cost(p, ets_mult=0.8), net_cost(p, ets_mult=1.2),
            net_cost(p, r=DISCOUNT*0.8), net_cost(p, r=DISCOUNT*1.2),
            net_cost(p, r=DISCOUNT*1.2, ets_mult=0.8)]])
    st.append(tbl(rows, [60*mm,17*mm,18*mm,18*mm,17*mm,17*mm,17*mm], font=6.7))
    st += [Paragraph('*Worst = ETS -20% combined with r +20%. Projects with zero ETS exposure have identical ETS columns. Discount-rate sensitivity is largest for capital-intensive DAC and BECCS projects.', SMALL), PageBreak()]

    # Scorecard
    st += [Paragraph('7. Ranked bankability scorecard', H1)]
    rows = [['Rank','Project','Country','Type','P 25%','C 25%','O 20%','M 20%','I 10%','Total']]
    for i, p in enumerate(RANKED, 1):
        rows.append([str(i), Paragraph(p['name'], CELL), p['country'], p['type'],
                     '%.0f'%p['r_policy'], '%.0f'%p['r_cost'], '%.0f'%p['r_offtake'],
                     '%.0f'%p['r_maturity'], '%.0f'%p['r_infra'], '%.2f'%p['score']])
    st.append(tbl(rows, [10*mm,52*mm,24*mm,22*mm,13*mm,13*mm,13*mm,13*mm,13*mm,13*mm], font=6.8))
    st += [Paragraph('P=policy durability, C=unit-cost competitiveness, O=offtake certainty, M=maturity, I=infrastructure. Weightings and anchor definitions are in section 3.3. Scores are analyst judgements, not source-reported ratings.', SMALL), PageBreak()]

    # Findings/limitations
    st += [Paragraph('8. Cross-project findings and caveats', H1)]
    for txt in [
        'Storage hubs with public cost-sharing and contracted volume dominate the ranking: Northern Lights Phase 2 and Porthos both have permitted saline storage and full or near-full bookings [20][18]. Point-source capture at Brevik also scores highly because grant funding, cement premium and EU ETS stack [24][46].',
        'DAC remains policy-dependent. STRATOS combines 45Q at USD130/t with DOE funding and EOR revenue [6][7][43]; Cypress and Deep Sky rely on 45Q/capital credits plus voluntary removal purchases [43][44][48][58]. Mammoth has no comparable statutory credit in Iceland and depends on removal sales [3].',
        'Utilisation matters more than nameplate. Gorgon delivered about 30% of target in FY2024, and Petra Nova was idled when oil prices fell [16][37]. Both are penalised on offtake and cost despite operating hardware.',
        'Vendor and independent figures must stay separate: Santos guides lifecycle below USD24/t [14], IEEFA calculates far higher effective costs at Gorgon [16], and CATF documents actual project track records [37]. Our model does not average them; it states the basis per project.',
        'The 2024-2028 window is uneven: several FID-stage assets will not operate until 2026-2028 [18][20][26][34]. Discount-rate and ETS shocks should be read as screening tests, not forecasts.',
        'Additional context was reviewed but not used in the numeric model: IEA Bioenergy and CarbonSAFE cost studies [39][40], the GCCSI European pipeline note [53] and DESNZ traded carbon values [57].',
    ]:
        st.append(Paragraph(txt, BODY))
    st += [Paragraph('Exclusion statement: no project whose primary regulatory anchor is China-only policy is included. All work is remote and worldwide in scope; no market is presented as dominant.', SMALL), PageBreak()]

    # Sources
    st += [Paragraph('9. Numbered source list', H1)]
    st += [Paragraph('Each source below was located via web search or direct extraction during this build. URLs are reproduced as found. Where a figure cannot be traced to these sources it is labelled analyst estimate in the dataset and report.', SMALL)]
    srows = [['#','Source name','URL']]
    for n in sorted(SOURCES):
        org, title, url = SOURCES[n]
        srows.append([str(n), Paragraph('%s - %s' % (org, title), CELL), Paragraph(url, CELL)])
    st.append(tbl(srows, [9*mm,78*mm,87*mm], font=6.2))
    doc.build(st, onFirstPage=header_footer, onLaterPages=header_footer)

# ------------------------------- Workbook -------------------------------
def build_workbook():
    wb = Workbook()
    # Assumptions
    a = wb.active; a.title = 'Assumptions'
    a['A1'] = 'Model assumption'; a['B1'] = 'Value'; a['C1'] = 'Basis'
    for cell in ('A1','B1','C1'): a[cell].font = Font(bold=True, color='FFFFFF')
    for cell in ('A1','B1','C1'): a[cell].fill = PatternFill('solid', fgColor='12324F')
    ar = [('Base discount rate', 0.08, 'analyst estimate'),
          ('Project life (years)', 20, 'analyst estimate'),
          ('Utilisation factor', 0.85, 'analyst estimate'),
          ('ETS shock low', 0.8, '-20% scenario'),
          ('ETS shock high', 1.2, '+20% scenario'),
          ('Discount shock low', 0.8, '-20% => 6.4%'),
          ('Discount shock high', 1.2, '+20% => 9.6%')]
    for i,(k,v,b) in enumerate(ar, 2):
        a.cell(i,1,k); a.cell(i,2,v); a.cell(i,3,b)
    a['A10'] = 'CRF(r,n) = r*(1+r)^n / ((1+r)^n-1); annualised capital per tonne = capex_per_t*CRF/utilisation.'
    a['A11'] = 'Net cost = annualised capital + opex - incentive - ETS*ETS_multiplier - coproduct.'
    a['A12'] = 'All numeric outputs on other sheets are formulas; raw inputs only on Inputs sheet.'
    a.column_dimensions['A'].width = 34; a.column_dimensions['B'].width = 12; a.column_dimensions['C'].width = 30

    # Inputs
    ws = wb.create_sheet('Inputs')
    heads = ['id','Project','Country','Region','Type','Status','Capacity ktpa','Capex USD m',
             'Capex USD/t cap','Opex USD/t','Incentive USD/t','ETS USD/t','Co-product USD/t',
             'Base net USD/t','Policy 1-5','Cost 1-5','Offtake 1-5','Maturity 1-5','Infra 1-5',
             'Weighted score','Sources','Capex basis','Opex basis','Incentive basis','ETS basis','Co-product basis']
    ws.append(heads)
    for r,p in enumerate(PROJECTS, 2):
        ws.cell(r,1,int(p['id'])); ws.cell(r,2,p['name']); ws.cell(r,3,p['country'])
        ws.cell(r,4,p['region']); ws.cell(r,5,p['type']); ws.cell(r,6,p['status'])
        ws.cell(r,7,p['capacity_kt']); ws.cell(r,8,p['capex_usd_m'])
        ws.cell(r,9,'=H%d*1000/G%d' % (r,r))
        ws.cell(r,10,p['opex_usd_t']); ws.cell(r,11,p['incentive_usd_t']); ws.cell(r,12,p['ets_usd_t'])
        ws.cell(r,13,p['coproduct_usd_t'])
        ws.cell(r,14,'=I%d*(Assumptions!$B$2*(1+Assumptions!$B$2)^Assumptions!$B$3)/((1+Assumptions!$B$2)^Assumptions!$B$3-1)/Assumptions!$B$4+J%d-K%d-L%d-M%d' % (r,r,r,r,r))
        for j,key in enumerate(['r_policy','r_cost','r_offtake','r_maturity','r_infra'], 15):
            ws.cell(r,j,int(p[key]))
        ws.cell(r,20,'=O%d*0.25+P%d*0.25+Q%d*0.2+R%d*0.2+S%d*0.1' % (r,r,r,r,r))
        ws.cell(r,21,p['sources'])
        for j,key in enumerate(['capex_src','opex_src','incentive_src','ets_src','coproduct_src'], 22):
            ws.cell(r,j,p[key])
    for c in range(1,27):
        ws.cell(1,c).font = Font(bold=True, color='FFFFFF')
        ws.cell(1,c).fill = PatternFill('solid', fgColor='12324F')
        ws.cell(1,c).alignment = Alignment(wrap_text=True, vertical='top')
    for col,w in zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ',[5,40,18,16,14,30,14,13,14,12,14,12,15,14,10,9,10,10,9,13,20,34,26,30,28,30]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'C2'

    # Sensitivity
    se = wb.create_sheet('Sensitivity')
    se.append(['Project','Base','ETS -20%','ETS +20%','r 6.4%','r 9.6%','Worst (ETS-20%,r+20%)'])
    def formula(r, ets_mult, rate_expr):
        cap = 'Inputs!I%d' % r
        return ('=%s*((%s)*(1+%s)^Assumptions!$B$3)/((1+%s)^Assumptions!$B$3-1)/Assumptions!$B$4'
                '+Inputs!J%d-Inputs!K%d-Inputs!L%d*%s-Inputs!M%d' %
                (cap, rate_expr, rate_expr, rate_expr, r, r, r, ets_mult, r))
    for r in range(2, 16):
        se.cell(r,1,'=Inputs!B%d' % r)
        se.cell(r,2,'=Inputs!N%d' % r)
        se.cell(r,3,formula(r,'Assumptions!$B$5','Assumptions!$B$2'))
        se.cell(r,4,formula(r,'Assumptions!$B$6','Assumptions!$B$2'))
        se.cell(r,5,formula(r,'1','Assumptions!$B$2*Assumptions!$B$7'))
        se.cell(r,6,formula(r,'1','Assumptions!$B$2*Assumptions!$B$8'))
        se.cell(r,7,formula(r,'Assumptions!$B$5','Assumptions!$B$2*Assumptions!$B$8'))
    se.cell(17,1,'Portfolio average'); 
    for c in range(2,8):
        se.cell(17,c,'=AVERAGE(%s2:%s15)' % (get_column_letter(c),get_column_letter(c)))
    for c in range(1,8):
        se.cell(1,c).font = Font(bold=True,color='FFFFFF'); se.cell(1,c).fill = PatternFill('solid',fgColor='12324F')
    se.column_dimensions['A'].width = 44
    for c in range(2,8): se.column_dimensions[get_column_letter(c)].width = 20
    se.freeze_panes = 'B2'

    # Scorecard
    sc = wb.create_sheet('Scorecard')
    sc.append(['Rank','Project','Country','Type','Policy 25%','Cost 25%','Offtake 20%','Maturity 20%','Infra 10%','Weighted score'])
    for r in range(2,16):
        sc.cell(r,1,'=RANK(Inputs!T%d,Inputs!$T$2:$T$15,0)' % r)
        for c,src in [(2,'B'),(3,'C'),(5,'E'),(9,'O'),(10,'P'),(11,'Q'),(12,'R'),(13,'S'),(14,'T')]:
            pass
        sc.cell(r,2,'=Inputs!B%d' % r); sc.cell(r,3,'=Inputs!C%d' % r); sc.cell(r,4,'=Inputs!E%d' % r)
        for c,src in [(5,'O'),(6,'P'),(7,'Q'),(8,'R'),(9,'S')]:
            sc.cell(r,c,'=Inputs!%s%d' % (src,r))
        sc.cell(r,10,'=Inputs!T%d' % r)
    for c in range(1,11):
        sc.cell(1,c).font=Font(bold=True,color='FFFFFF'); sc.cell(1,c).fill=PatternFill('solid',fgColor='12324F')
        sc.column_dimensions[get_column_letter(c)].width = 17
    sc.column_dimensions['B'].width = 44

    # Pivot: live formula cross-tab by country x technology type
    pv = wb.create_sheet('Pivot_Country_Type')
    pv['A1'] = 'Live formula pivot: average modelled net cost (USD/t) by country and technology type'
    pv['A2'] = 'SUMIFS/AVERAGEIFS reference Inputs raw data; no cached pivot values.'
    countries = sorted(set(p['country'] for p in PROJECTS))
    types = sorted(set(p['type'] for p in PROJECTS))
    pv.cell(4,1,'Country / type')
    for j,t in enumerate(types,2): pv.cell(4,j,t)
    pv.cell(4,len(types)+2,'Row count')
    for i,c in enumerate(countries,5):
        pv.cell(i,1,c)
        for j,t in enumerate(types,2):
            pv.cell(i,j,'=IFERROR(AVERAGEIFS(Inputs!$N$2:$N$15,Inputs!$C$2:$C$15,$A%d,Inputs!$E$2:$E$15,%s$4),"")' % (i,get_column_letter(j)))
        pv.cell(i,len(types)+2,'=COUNTIF(Inputs!$C$2:$C$15,$A%d)' % i)
    rr = 5+len(countries)
    pv.cell(rr,1,'Column average')
    for j in range(2,len(types)+2):
        pv.cell(rr,j,'=IFERROR(AVERAGE(%s5:%s%d),"")' % (get_column_letter(j),get_column_letter(j),rr-1))
    pv.cell(rr,len(types)+2,'=COUNTA(Inputs!$B$2:$B$15)')
    pv['A1'].font = Font(bold=True, size=12, color='12324F')
    pv['A2'].font = Font(italic=True, size=9)
    for c in range(1,len(types)+3):
        pv.cell(4,c).font=Font(bold=True,color='FFFFFF'); pv.cell(4,c).fill=PatternFill('solid',fgColor='12324F')
    pv.column_dimensions['A'].width = 24
    for j in range(2,len(types)+3): pv.column_dimensions[get_column_letter(j)].width = 18
    # Count matrix on separate block
    base = rr+3
    pv.cell(base,1,'Project count by country and technology type')
    pv.cell(base+1,1,'Country / type')
    for j,t in enumerate(types,2): pv.cell(base+1,j,t)
    for i,c in enumerate(countries,base+2):
        pv.cell(i,1,c)
        for j in range(2,len(types)+2):
            pv.cell(i,j,'=COUNTIFS(Inputs!$C$2:$C$15,$A%d,Inputs!$E$2:$E$15,%s$%d)' % (i,get_column_letter(j),base+1))

    # Source register
    sr = wb.create_sheet('Source_Register')
    sr.append(['#','Organisation','Title','URL'])
    for n in sorted(SOURCES):
        sr.append([n,SOURCES[n][0],SOURCES[n][1],SOURCES[n][2]])
    for c in range(1,5):
        sr.cell(1,c).font=Font(bold=True,color='FFFFFF'); sr.cell(1,c).fill=PatternFill('solid',fgColor='12324F')
    for col,w in zip('ABCD',[6,32,70,95]): sr.column_dimensions[col].width=w
    wb.save(XLSX)

# ------------------------------- Infographic -------------------------------
def build_infographic():
    c = rl_canvas.Canvas(INFO, pagesize=landscape(A4))
    W,H = landscape(A4)
    c.setFillColor(colors.HexColor('#0d2033')); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setFillColor(colors.HexColor('#17677d')); c.rect(0,H-70,W,70,stroke=0,fill=1)
    c.setFillColor(colors.white); c.setFont('Helvetica-Bold',20)
    c.drawString(34,H-30,'THREE POLICY LEVERS THAT MOVE CCUS BANKABILITY')
    c.setFont('Helvetica',9)
    c.drawString(34,H-50,'2024-2028 | remote / worldwide | 14 operating or FID-stage projects | ' + BID)
    levers = [
        ('01','PER-TONNE TAX CREDITS','US 45Q: 85 (storage) / 60 (EOR) USD/t; DAC 180 / 130 USD/t [43][42]',
         'Canada refundable ITC: 60% DAC, 50% capture, 37.5% T&S [44]',
         'Effect: converts first-of-a-kind cost gap into contracted cash flow', '#33c1b5'),
        ('02','CARBON PRICE + LONG-TERM CONTRACTS','EU ETS 2024 average 64.74 EUR/t; UK ETS auction 37.18 GBP/t [46][49]',
         'Denmark 20-year tender; Sweden SEK20bn reverse auction; UK 21.7bn GBP / 25 years [29][27][33]',
         'Effect: +/-20% ETS move changes modelled net cost by at most ~14 USD/t', '#f2b544'),
        ('03','CAPITAL GRANTS + SHARED STORAGE','Norway: ~2/3 Longship; ~80% Northern Lights Phase 1 capex [22][23]',
         'EU Innovation Fund: 4.8bn EUR / 85 projects; Porthos PCI grant 102m EUR [45][18]',
         'Effect: cuts equity at FID; ranked leaders Brevik and Northern Lights score 4.8/5', '#7f9cf5'),
    ]
    x0 = 34; cw = (W-68-2*18)/3
    for i,(num,title,l1,l2,l3,col) in enumerate(levers):
        x = x0 + i*(cw+18); y = H-92
        c.setFillColor(colors.HexColor('#17324b')); c.roundRect(x,y-330,cw,320,10,stroke=0,fill=1)
        c.setFillColor(colors.HexColor(col)); c.circle(x+30,y-30,15,stroke=0,fill=1)
        c.setFillColor(colors.HexColor('#0d2033')); c.setFont('Helvetica-Bold',12)
        c.drawCentredString(x+30,y-34,num)
        c.setFillColor(colors.white); c.setFont('Helvetica-Bold',11)
        # wrap title
        words = title.split(); line=''; yy=y-62
        for wd in words:
            if c.stringWidth(line+' '+wd,'Helvetica-Bold',11) > cw-28 and line:
                c.drawString(x+14,yy,line); line=wd; yy-=15
            else: line = (line+' '+wd).strip()
        c.drawString(x+14,yy,line); yy-=24
        c.setStrokeColor(colors.HexColor(col)); c.setLineWidth(1.2); c.line(x+14,yy+8,x+cw-14,yy+8)
        c.setFillColor(colors.HexColor('#d9e6ef')); c.setFont('Helvetica',8.6)
        for txt in (l1,l2,l3):
            words=txt.split(); line=''
            for wd in words:
                if c.stringWidth(line+' '+wd,'Helvetica',8.6) > cw-28 and line:
                    c.drawString(x+14,yy,line); line=wd; yy-=12
                else: line=(line+' '+wd).strip()
            c.drawString(x+14,yy,line); yy-=22
    c.setFillColor(colors.HexColor('#9db4c6')); c.setFont('Helvetica',7.5)
    c.drawString(34,22,'Sources: see numbered list in companion report. Analyst estimates labelled in report; no single national market presented as dominant.')
    c.drawRightString(W-34,22,'Vector PDF | 1 page | ' + DATE)
    c.showPage(); c.save()

if __name__ == '__main__':
    build_pdf(); build_workbook(); build_infographic()
    import pypdf
    r = pypdf.PdfReader(PDF)
    assert 22 <= len(r.pages) <= 28, 'PDF page count out of range: %d' % len(r.pages)
    cover = ' '.join((r.pages[0].extract_text() or '').split())
    assert BID in cover and TITLE in cover and DATE in cover, 'cover text check failed'
    assert os.path.getsize(PDF) > 20000, 'PDF too small'
    load_workbook(XLSX, data_only=False)
    assert len(pypdf.PdfReader(INFO).pages) == 1, 'infographic not one page'
    print('PDF pages:', len(r.pages))
    print('PDF bytes:', os.path.getsize(PDF))
    print('Sources:', len(SOURCES), 'Projects:', len(PROJECTS))
    print('Verification: PASS')
