#!/usr/bin/python3
"""Build cited remote-work / CRE report + one-page exec summary."""
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, KeepTogether)
from reportlab.pdfgen import canvas
import os

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2t22b101ppkc2pkzdbxb9o"
TITLE = ("research report: impact of remote-first hiring policies on urban commercial "
         "real estate vacancy and repurposing trends in major global cities 2022–2026")

NAVY = colors.HexColor("#18314F")
TEAL = colors.HexColor("#0F6E7A")
LIGHT = colors.HexColor("#EEF3F6")
GREY = colors.HexColor("#5B6570")
LINE = colors.HexColor("#B8C4CC")

def ps(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9, leading=12.2, textColor=colors.black,
                alignment=TA_JUSTIFY, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
 'body':   ps('body'),
 'small':  ps('small', fontSize=7.6, leading=9.6, spaceAfter=2),
 'tiny':   ps('tiny', fontSize=6.7, leading=8.3, spaceAfter=1),
 'cell':   ps('cell', fontSize=7.1, leading=8.8, alignment=TA_LEFT, spaceAfter=0),
 'cellb':  ps('cellb', fontSize=7.1, leading=8.8, fontName='Helvetica-Bold', spaceAfter=0),
 'h1':     ps('h1', fontName='Helvetica-Bold', fontSize=15, leading=18, textColor=NAVY, spaceBefore=6, spaceAfter=9, alignment=TA_LEFT),
 'h2':     ps('h2', fontName='Helvetica-Bold', fontSize=10.6, leading=13.5, textColor=TEAL, spaceBefore=8, spaceAfter=5, alignment=TA_LEFT),
 'cap':    ps('cap', fontSize=7.6, leading=9.6, textColor=GREY, spaceAfter=6, alignment=TA_LEFT),
 'bullet': ps('bullet', fontSize=9, leading=12.2, leftIndent=12, firstLineIndent=-10, spaceAfter=4),
 'cover1': ps('cover1', fontName='Helvetica-Bold', fontSize=27, leading=32, textColor=NAVY, alignment=TA_LEFT, spaceAfter=14),
 'cover2': ps('cover2', fontSize=13, leading=17, textColor=colors.black, alignment=TA_LEFT, spaceAfter=10),
 'quote':  ps('quote', fontSize=8.6, leading=11.5, leftIndent=9, rightIndent=9, textColor=colors.HexColor("#143043"), spaceAfter=5),
}

def P(t, st='body'): return Paragraph(t, S[st])
def C(t, st='cell'): return Paragraph(str(t), S[st])

def tbl(data, widths, header=True, font=7.1, align_left_cols=None):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign='LEFT')
    cmds = [
        ('GRID', (0,0), (-1,-1), 0.4, LINE),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]
    if header:
        cmds += [('BACKGROUND', (0,0), (-1,0), NAVY),
                 ('TEXTCOLOR', (0,0), (-1,0), colors.white),
                 ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                 ('FONTSIZE', (0,0), (-1,0), 7.2)]
        for i in range(1, len(data)):
            if i % 2 == 0:
                cmds.append(('BACKGROUND', (0,i), (-1,i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t

def footer(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setStrokeColor(LINE)
    canvas_obj.setLineWidth(0.5)
    canvas_obj.line(0.65*inch, 0.62*inch, 7.85*inch, 0.62*inch)
    canvas_obj.setFont('Helvetica', 7)
    canvas_obj.setFillColor(GREY)
    canvas_obj.drawString(0.65*inch, 0.46*inch,
        "Remote-first hiring & urban office repurposing  |  Bountix " + BID)
    canvas_obj.drawRightString(7.85*inch, 0.46*inch, "Page %d" % doc.page)
    canvas_obj.restoreState()

# ---------------------------------------------------------------- source register
SRC = [
("S1","Cushman & Wakefield, Manhattan Office MarketBeat Q4 2024","https://assets.cushmanwakefield.com/-/media/cw/marketbeat-pdfs/2024/q4/us-reports/office/manhattan_americas_marketbeat_office_q4-2024.pdf"),
("S2","Cushman & Wakefield, Manhattan Office MarketBeat Q2 2026","https://content.cushmanwakefield.com/api/public/content/1e4a135e4d6345468f787d54edc876d9"),
("S3","NYC Comptroller, Office-to-Residential Conversions in NYC (Q1 2025 data)","https://comptroller.nyc.gov/reports/office-to-residential-conversions-in-nyc-economics-and-fiscal-estimates/"),
("S4","Commercial Observer (C&W conversion starts), Oct 2025","https://commercialobserver.com/2025/10/new-york-office-to-residential-conversions-report/"),
("S5","New York YIMBY, SoMA 25 Water Street completion target","https://newyorkyimby.com/2025/02/new-renderings-revealed-for-soma-office-to-residential-conversion-at-25-water-street-in-financial-district-manhattan.html"),
("S6","Gensler, Pearl House (160 Water Street) project page","https://www.gensler.com/projects/pearl-house-160-water-street"),
("S7","BNP Paribas Real Estate, Central London Office Market Update Q4 2024","https://www.realestate.bnpparibas.co.uk/sites/default/files/2025-02/CentralLondonMarketUpdateQ42024.pdf"),
("S8","BNP Paribas Real Estate, Central London Office Market Update Q4 2025","https://www.realestate.bnpparibas.co.uk/sites/default/files/2026-02/BNPPRECentralLondonOfficeMarketUpdateQ42025.pdf"),
("S9","Knight Frank, London New Homes Report 2024 (office conversions)","https://content.knightfrank.com/research/2909/documents/en/the-london-new-homes-report-2024-11608.pdf"),
("S10","Property Inside London, The Assemblies / 150 Minories, Apr 2025","https://www.propertyinsidelondon.com/2025/04/"),
("S11","Studio Egret West, Space Croydon (Apollo & Lunar House)","https://studioegretwest.com/places/space-croydon"),
("S12","BBC News, Barclays office attendance, 30 Jan 2025","https://www.bbc.co.uk/news/articles/ce8yn0d310zo"),
("S13","Startups.co.uk, 28 UK companies ordering RTO (updated Dec 2025)","https://startups.co.uk/news/companies-ordering-return-to-office/"),
("S14","CBRE, Japan Office MarketView Q4 2024","https://www.cbre.co.jp/insights/figures/japan-office-marketview-q4-2024"),
("S15","CBRE, Japan Office MarketView Q4 2025","https://www.cbre.com/insights/figures/japan-office-marketview-q4-2025"),
("S16","Gravy Japan, Minn Nihonbashi Suitengumae (opened July 2025)","https://www.gravyjapan.com/cases/apartment-style-hotel-minn-nihonbashi-suitengumae-opens"),
("S17","SQUEEZE Inc., SHIFT HOTEL SHIBUYA JINNAN release, 18 May 2026","https://squeeze-inc.co.jp/en/news/4269/"),
("S18","JIDIP, ICON PLACE Shibakoen renovation (Gensler)","https://interiors.jidipi.com/j00718859/en/icon-place-shibakoen-renovation"),
("S19","The Japan Times, telework / RTO coverage tag","https://www.japantimes.co.jp/tag/telework/?pgno=1"),
("S20","Eciffo, remote & hybrid work policies at 82 large companies","https://eciffo.org/qa/remote-work-policies/"),
("S21","CBRE Australia, Sydney CBD Office Figures Q4 2024","https://www.cbre.com.au/insights/figures/sydney-cbd-office-figures-q4-2024"),
("S22","CBRE Australia, Sydney CBD Office Figures Q4 2025","https://www.cbre.com.au/insights/figures/sydney-cbd-office-figures-q4-2025"),
("S23","Cbus Property, 111 & 121 Castlereagh Street","https://cbusproperty.com.au/property/121-castlereagh-street/"),
("S24","Commercial Real Estate Australia, Colliers office-conversion pipeline","https://www.commercialrealestate.com.au/news/office-to-residential-conversions-metro-office-market-colliers-1540242"),
("S25","The West Australian / WAtoday, CBRE 'great withdrawal' analysis, Sep 2025","https://www.watoday.com.au/national/nsw/a-200-million-redevelopment-transformed-this-office-block-into-homes-could-others-follow-suit-20250923-p5mxee.html"),
("S26","Hybrid Hero, Australia return-to-office tracker (May 2026)","https://hybridhero.com/global-office-by-region/australia/return-to-work-australia"),
("S27","Newmark Brasil, Sao Paulo Offices Market Report 4Q24","https://nmrk.imgix.net/uploads/fields/pdf-market-reports/4Q24-Sao-Paulo-Office-Report.pdf"),
("S28","Newmark Brasil, Sao Paulo Office Market Report 4Q25","https://nmrk.imgix.net/uploads/fields/pdf-market-reports/4-Q25-Sao-Paulo-Office-Market-Report.pdf"),
("S29","JLL, Sao Paulo office Q4 2025","https://www.jll.com/en-us/insights/market-dynamics/sao-paulo-office"),
("S30","Folha de S.Paulo, Requalifica Centro 21 approved projects, May 2025","https://www1.folha.uol.com.br/mercado/2025/05/sem-escritorios-novos-centro-de-sp-aposta-em-retrofit-e-sede-do-governo.shtml"),
("S31","SiiLA, Vila 11 Berrini retrofit (5,528 sq m; H2 2025)","https://siila.com.br/news/r-75-million-investment-retrofit-approach-villa-11-launches-multifamily-project-sao-paulo-brazil/7396/lang/en"),
("S32","Cushman & Wakefield Brazil, Retrofit Sao Paulo","https://www.cushmanwakefield.com/en/brazil/insights/retrofit-sao-paulo"),
("S33","Valor International, Brazilian banks' hybrid policies, 10 Mar 2025","https://valorinternational.globo.com/business/news/2025/03/10/banks-strengthen-hybrid-model-with-no-plans-for-full-office-return.ghtml"),
("S34","Troloppe Research, Lagos City Report H2 2024","https://troloppe.com/storage/reports/TPS_Lagos_City_Report_H2_2024.pdf"),
("S35","Troloppe Research, Lagos City Report H1 2025","https://troloppe.com/storage/reports/TPS_Lagos_City_Report_H1_2025.pdf"),
("S36","The Guardian Nigeria, office conversions / Unity House, 2 Jun 2025","https://guardian.ng/property/as-economy-wobbles-property-owners-convert-offices-to-apartments/"),
("S37","Knight Frank, Africa Offices Market Dashboard H2 2025","https://www.knightfrank.com/research/reports/africa/africa-office-market-dashboard-2261/contentassets/africa-office-market-dashboard-h2-2025-12699.pdf"),
("S38","CBRE, Toronto Downtown Office Figures Q4 2024","https://www.cbre.com.co/en/insights/figures/toronto-downtown-office-figures-q4-2024"),
("S39","CBRE, Canada Office Figures Q2 2026","https://www.cbre.ca/-/media/project/cbre/dotcom/americas/canada-emerald/insights/Figures/Office/Canada-Office-Figures-Q2-2026"),
("S40","Urban Land Institute, 1 St Clair West conversion (284,000 sf)","https://urbanland.uli.org/issues-trends/downtown-office-to-residential-conversions"),
("S41","RenX, Amexon e lofts at 250 Ferrand Drive, Apr 2025","https://renx.ca/amexon-converting-toronto-office-building-to-loft-style-residences"),
("S42","City of Toronto, Office Space Needs Study (background report, 2024)","https://www.toronto.ca/legdocs/mmis/2024/ph/bgrd/backgroundfile-250898.pdf"),
("S43","CBC News, Ontario public-service RTO, 14 Aug 2025","https://www.cbc.ca/news/canada/toronto/ontario-public-service-work-from-office-mandate-remote-1.7608742"),
("S44","Cushman & Wakefield Netherlands, office vacancy 2024 (9.3% Amsterdam)","https://www.cushmanwakefield.com/en/netherlands/news/2025/01/worsening-scarcity-of-offices-in-prime-locations"),
("S45","Knight Frank, Dutch Office Market Report 2025","https://content.knightfrank.com/research/233/documents/en/dutch-office-market-report-2025-12037.pdf"),
("S46","Cushman & Wakefield, Netherlands MarketBeat Offices Q4 2025","https://assets.cushmanwakefield.com/-/media/cw/marketbeat-pdfs/2025/q4/emea/netherlands-marketbeat-offices_q42025.pdf?rev=d3d0c45ee59f4694b315e02c0236f3b0"),
("S47","Aroundtown SA, 9M 2026 company presentation (Amsterdam market vacancy 9%, Q4 2025 chart)","https://www.aroundtown.de/aroundtown.de/Documents/PDFs/companypresentation.pdf"),
("S48","DutchNews.nl, ING / ABN AMRO office attendance guidance, Jun 2025","https://www.dutchnews.nl/2025/06/ing-and-abn-amro-want-staff-to-spend-more-time-at-the-office"),
("S49","Optoppen, Joan Muyskenweg office-to-housing project","https://www.optoppen.org/projects/joan-muyskenweg"),
("S50","Europe Real Estate, Westerpark West completion (former ING site), Oct 2026","https://europe-re.com/mvrdv-completes-westerpark-west-masterplan-delivering-921-homes-on-former-ing-office-site-in-amsterdam/74756"),
("S51","Cushman & Wakefield, Mumbai Office MarketBeat Q4 2024","https://uat-sitecore-www.cushmanwakefield.com/-/media/cw/marketbeat-pdfs/2024/q4/apac-and-gc/india---mumbai---office-q4-2024.pdf"),
("S52","Cushman & Wakefield, Mumbai Office MarketBeat Q4 2025","https://assets.cushmanwakefield.com/-/media/cw/marketbeat-pdfs/2025/q4/apac-and-gc/india---mumbai---office-q4-2025.pdf?rev=af91c04d1abb4ebb92d80552f361170e"),
("S53","Property Butler, Nariman Point residential supply pipeline 2026–2029 (trade source)","https://propertybutler.in/insights/nariman-point-residential-supply-pipeline-2026-2029"),
("S54","Storyboard18, Indian IT RTO policies, 2025","https://www.storyboard18.com/how-it-works/indias-it-giants-tighten-return-to-office-rules-amid-ai-disruption-87216.htm"),
("S55","Cushman & Wakefield, Bangkok Office MarketBeat Q4 2025","https://assets.cushmanwakefield.com/-/media/cw/marketbeat-pdfs/2025/q4/apac-and-gc/bangkok-office-mb-4q2025-final.pdf?rev=32a8ab648ef34e409f7d88d679e41b9b"),
("S56","Cushman & Wakefield Thailand, MarketBeat reports (Q4 2024 27.8% / Q1 2025 28.1%)","https://uat-sitecore-www.cushmanwakefield.com/en/thailand/insights/thailand-marketbeat"),
("S57","PR Newswire / Taiwan News, Pan Pacific Siam Bangkok office-to-hotel, 1 Oct 2024","https://www.taiwannews.com.tw/news/5945465"),
("S58","Real Estate Asia, JLL Bangkok Grade A vacancy Q4 2025 (27.6%)","https://realestateasia.com/commercial-office/news/bangkok-cbd-grade-office-vacancy-falls-lowest-level-q2-2024"),
("S59","JLL Bangkok workplace forum poll (76% allow 1–2 remote days), Oct 2025","https://itbrief.asia/story/thai-firms-reshape-offices-to-boost-hybrid-work-wellbeing"),
("S60","Buildremote, Fortune 500 companies requiring three days in office","https://buildremote.co/return-to-office/fortune-500-companies-requiring-3-days-in-the-office/"),
("S61","Hubble HQ, company workplace strategy tracker","https://hubblehq.com/blog/famous-companies-workplace-strategies"),
("S62","Axios, major employers back to office (Jan 2025)","https://www.axios.com/2025/01/01/back-to-work-office-companies"),
("S63","Fortune, companies standing by remote and hybrid work, 6 Mar 2025","https://fortune.com/2025/03/06/companies-with-remote-hybrid-work-options-spotify-nvidia-zillow-pintrest-microsoft/"),
("S64","CBRE, European Real Estate Market Outlook 2025 – office","https://www.cbre.com/insights/books/european-real-estate-market-outlook-2025/office"),
("S65","Business Insider, return-to-office mandate tracker","https://www.businessinsider.com/companies-requiring-return-to-office-rto-mandate"),
("S66","Banking Dive, Canadian bank four-day RTO, 24 Jul 2025","https://www.bankingdive.com/news/td-4-day-rto-office-october-november-executive-rbc-scotiabank-bmo-cibc-jpmorgan-bny-citi/753944/"),
("S67","CBRE, Canada Office Figures Q3 2025 (conversion activity)","https://www.cbre.com/insights/figures/canada-office-figures-q3-2025"),
("S68","UBP Headlines Feb 2025, office conversion / vacancy charts","https://www.ubp.com/files/live/sites/ubp/files/documents/investment/headlines/202502_Real_Estate.pdf"),
("S69","GRI Hub, Sao Paulo office-to-residential conversion opportunities, Dec 2025","https://news.griinstitute.org/pt/mercado-imobiliario/oportunidades-de-conversao-de-ativos-escritorios-para-residencial-em-sao-paulo"),
("S70","The Nation Thailand, Bangkok office vacancy 27% Q4 2024, flexible working","https://www.nationthailand.com/business/property/40046847"),
]

# ---------------------------------------------------------------- data
CITIES = [
 ("New York (Manhattan)","North America",
  "23.3% (Q4 2024)","19.3% (Q2 2026)","-4.0 pp",
  "C&W MarketBeat Q4 2024 [S1]; C&W MarketBeat Q2 2026 [S2]",
  "44 projects / 15.23m gsf (Q1 2025 register)",
  "5 named policies","High"),
 ("London (Central)","Europe",
  "9.71% (Q4 2024)","8.52% (Q4 2025)","-1.19 pp",
  "BNP Paribas RE Central London Q4 2024 [S7]; Q4 2025 [S8]",
  "24 large schemes / 1,875 homes (Mar–Aug 2024)","6 named policies","High"),
 ("Tokyo (central 5 wards)","Asia",
  "3.5% (Q4 2024)","1.6% (Q4 2025)","-1.9 pp",
  "CBRE Japan Office MarketView Q4 2024 [S14]; Q4 2025 [S15]",
  "3 named schemes / ~85,000 sf (analyst est.)","0 found","Low"),
 ("Sydney CBD","Oceania",
  "12.8% (Q4 2024)","13.8% (Q4 2025 / H2 2025)","+1.0 pp",
  "CBRE Sydney CBD Office Figures Q4 2024 [S21]; Q4 2025 [S22]",
  "1 named scheme / ~120,000 sf (analyst est.)","1 found","Moderate"),
 ("Sao Paulo","South America",
  "20.8% (4Q24)","15.9% (4Q25)","-4.9 pp",
  "Newmark Brasil 4Q24 [S27]; 4Q25 [S28]",
  "21 approved / 1,902 homes; 5,528 sq m named","2 named policies","Moderate"),
 ("Lagos","Africa",
  "9% / 26% / 9% (H2 2024)","16% / 14% / 9% (H1 2025)","-1.7 pp*",
  "Troloppe Lagos H2 2024 [S34]; H1 2025 [S35] (*analyst avg)",
  "1 named / 5,430 sq m; ~75,000 sf est.","0 found","Low"),
 ("Toronto (downtown)","North America",
  "18.5% (Q4 2024)","14.1% (Q2 2026)","-4.4 pp",
  "CBRE Downtown Toronto Q4 2024 [S38]; Canada Q2 2026 [S39]",
  "40+ proposals; 10 projects / 991,000 sf (Q3 2025)","5 named policies","High"),
 ("Amsterdam","Europe",
  "9.3% (Q4 2024)","9% (Q4 2025)","-0.3 pp",
  "C&W Netherlands 2024 [S44]; Aroundtown Q4 2025 chart [S47]",
  "2 named schemes / >=165,000 sf published","2 named policies","Moderate"),
 ("Mumbai","Asia",
  "15.02% (Q4 2024)","10.0% (Q4 2025)","-5.0 pp",
  "C&W Mumbai MarketBeat Q4 2024 [S51]; Q4 2025 [S52]",
  "1 named candidate / 2–3 towers (trade source)","5 named policies","Low"),
 ("Bangkok (CBD Grade A)","Asia",
  "27.8% (Q4 2024)","23.8% (Q4 2025)","-4.0 pp",
  "C&W Thailand MarketBeat [S56]; C&W Bangkok Q4 2025 [S55]",
  "1 named / ~99,000 sf (analyst est.)","0 found","Moderate"),
]

PROJECTS = [
 ("New York","SoMA / 25 Water Street","Residential","~1.0–1.1m gsf; 1,320 units","Nov 2025 target [S3,S5]"),
 ("New York","Pearl House / 160 Water Street","Residential","480,000–533,000 gsf (sources differ); 588 units","Completed 2024 [S3,S6]"),
 ("New York","55 Broad Street","Residential","~410,000 gsf; 571 units","Listed completed Q1 2025 [S3]"),
  ("London","The Assemblies / 150 Minories","Co-living","6,900 sq m -> 10,400 sq m; 277 homes","Start expected 2026 [S10]"),
 ("London","Space Croydon / Apollo & Lunar House","Residential","585 homes (area not published)","Prior approval 2025 [S11]"),
 ("London","One Bessborough Gardens","Residential","53 homes (area not published)","Permission secured 2024 [S9]"),
  ("Tokyo","Minn Nihonbashi Suitengumae","Hospitality","Area not published","Opened Jul 2025 [S16]"),
 ("Tokyo","ICON PLACE Shibakoen","Mixed live-work","Area not published","Completed 2026 [S18]"),
 ("Tokyo","SHIFT HOTEL SHIBUYA JINNAN","Hospitality","Area not published; ~50 rooms across 4 sites","Scheduled Jul 2026 [S17]"),
 ("Sydney","111 / 121 Castlereagh Street","Residential + office","11,500 sq m office; 98 apartments","Residential mid-2026 [S23]"),
   ("Sao Paulo","Vila 11 Berrini retrofit","Multifamily","5,528 sq m; 132 units","H2 2025 target [S31]"),
 ("Sao Paulo","Edificio Misericordia","Residential","43 units (area not published)","Authorised May 2025 [S30]"),
 ("Sao Paulo","Basilio 177 (former Telesp HQ)","Residential + retail","Area not published","Reopened 2023 [S32]"),
 ("Sao Paulo","Edificio Roma","Residential","112 homes (area not published)","Converted [S32]"),
 ("Lagos","Unity House, 37 Marina","Mixed-use","5,430 sq m; 81 apartments","Underway 2025; no date published [S36]"),
 ("Toronto","1 St Clair West","Mixed-use residential","284,000 sq ft","Est. completion 2024 [S40]"),
 ("Toronto","e lofts / 250 Ferrand Drive","Rental lofts","331 units (area not published)","~2027 (analyst estimate) [S41]"),
 ("Amsterdam","Joan Muyskenweg","Residential","15,280 sq m added; 191 homes","Completed (date not published) [S49]"),
 ("Amsterdam","Westerpark West (former ING site)","Residential","921 homes (area not published)","Full completion 2026 [S50]"),
  ("Mumbai","Prestige Towers, Nariman Point","Residential conversion","Area not published","2027–2030 window (trade source) [S53]"),
 ("Bangkok","Pan Pacific Siam Bangkok","Hospitality","220 rooms; area not published","Completion 2027 [S57]"),
]

POLICIES = [
 ("New York","5","JPMorgan Chase (5 d, Mar 2025), Citigroup (3 d, May 2024), Goldman Sachs (5 d, Aug 2023), Capital One (3 d, May 2023), Amazon (3 d in 2023 -> 5 d in 2025)","[S60,S61,S62]","Named employers with a material NYC office; floor, not a census."),
 ("London","6","Barclays (3 d, Jan 2025), JPMorgan (5 d, Mar 2025), Deutsche Bank (3 d, Jun 2024), HSBC (3 d, Sept 2025), Allianz (3 d, 2024), AstraZeneca (3 d, 2024)","[S12,S13,S61]","Named employers with London offices; policy 2023–2025."),
 ("Tokyo","0","No named top-500 employer 2023–2025 numeric policy verified in the cited public sources","[S19,S20]","Zero means 'not found'. Widely repeated 2025 mandatory-remote claim excluded as unverified."),
 ("Sydney","1","NSW Government (~430,000 public servants directed to principally on-site work, Aug 2024)","[S26]","Australian tracker supplied limited named-employer detail; zero elsewhere means 'not found'."),
 ("Sao Paulo","2","Itau Unibanco (>=8 office days/month), Bradesco (3 d; 844 investment staff full on-site from Jan 2026)","[S33]","Named financial employers; other sectors under-reported."),
 ("Lagos","0","No top-500 employer policy announcement 2023–2025 located in the cited public sources","[S34,S35,S36]","Zero means 'not found in sources reviewed', not 'no policy exists'."),
 ("Toronto","5","TD (4 d, Nov 2025), RBC (4 d, Sep 2025), Scotiabank (4 d, Sep 2025), BMO (4 d, Sep 2025), Ontario public service (4 d in 2025 -> 5 d Jan 2026)","[S43,S66]","Named employers with Toronto HQ or major office."),
 ("Amsterdam","2","ING (2 d, 2025), ABN AMRO (2 d guidance, 2025)","[S48]","Dutch policies often works-council negotiated, not unilateral."),
 ("Mumbai","5","TCS (5 d, 2024), Infosys (3 d), Wipro (3 d, Sep 2024), HCLTech (3 d, 2024), LTIMindtree (4 d linked to leave)","[S54]","Mumbai/HQ or major-office employers in Indian top-500."),
 ("Bangkok","0","No top-500 employer policy announcement 2023–2025 located; JLL poll: 76% of firms allow 1–2 remote days/week","[S59]","Policy environment is permissive-hybrid, not remote-first."),
]


# ---------------------------------------------------------------- report story
story = []
A = story.append

# COVER
A(Spacer(1, 0.7*inch))
A(P("RESEARCH REPORT", 'cover2'))
A(P("Remote-first hiring, office vacancy<br/>&amp; adaptive reuse", 'cover1'))
A(Spacer(1, 0.1*inch))
A(P("Exact bounty title", 'cap'))
A(P(TITLE, 'body'))
A(Spacer(1, 0.25*inch))
cover_meta = [
 [C("Bountix bounty ID", 'cellb'), C(BID)],
 [C("Deliverable", 'cellb'), C("10–14 page main report + separate one-page executive summary")],
 [C("Coverage", 'cellb'), C("10 cities / 5 continents: New York, London, Tokyo, Sydney, Sao Paulo, Lagos, Toronto, Amsterdam, Mumbai, Bangkok")],
 [C("Period", 'cellb'), C("2022–2026, with vacancy observations Q4 2024 and latest publicly available quarter through Q2 2026")],
 [C("Evidence standard", 'cellb'), C("Named public sources only; every figure carries source + reporting quarter; analyst estimates labelled with inputs and assumptions")],
 [C("Audience", 'cellb'), C("Urban planners, policy makers and analysts new to commercial real estate (CRE)")],
]
A(tbl(cover_meta, [1.55*inch, 5.35*inch], header=False))
A(Spacer(1, 0.25*inch))
A(P("Overall conclusion", 'h2'))
A(P("Hybrid/return-to-office mandates, not remote-first commitments, dominated large-employer policy in 2023–2025. Yet office vacancy has already peaked in eight of ten gateway cities, while conversions remain concentrated in cities where vacancy, housing shortage and explicit tax/zoning incentives overlap. Conversion is a targeted repair tool, not a citywide vacancy solution.", 'body'))
A(Spacer(1, 0.2*inch))
A(P("Prepared for Bountix. Public-source desk research; no proprietary data, no confidential filings, no paid feeds. All links in Section 10.", 'small'))
A(PageBreak())

# 1 EXEC
A(P("1. Executive summary", 'h1'))
A(P("Four key findings", 'h2'))
findings = [
 ("F1 — Vacancy is retreating, but the range is enormous.",
  "Eight of ten markets show lower vacancy than Q4 2024. The latest observations run from 1.6% in Tokyo (CBRE, Q4 2025) to 23.8% in Bangkok (C&W, Q4 2025) and 19.3% in Manhattan (C&W, Q2 2026). Bangkok, Manhattan and downtown Toronto remain in surplus; Tokyo is structurally tight."),
 ("F2 — The policy story is return-to-office, not remote-first.",
  "Across the ten cities this report identifies 26 named top-500-scale employers with 2023–2025 three-day-or-more attendance mandates. Remote-first champions (Atlassian, Spotify, GitLab, Dropbox, Airbnb) reaffirmed work-from-anywhere policies in the same window but are a smaller visible group [S61,S63]."),
 ("F3 — Repurposing follows incentives, not vacancy alone.",
  "New York's Comptroller registers 44 conversion projects / 15.2m gsf (Q1 2025) [S3]; London has 24 large schemes / 1,875 homes submitted after the 2024 permitted-development change [S9]; Sao Paulo has 21 approved Requalifica Centro projects / 1,902 homes [S30]. Tokyo, Mumbai and Lagos have named projects but no comparable industrial pipeline."),
 ("F4 — Scale mismatch is the central risk.",
  "New York's 8.8m sf of proposed post-2025 conversions is small relative to Manhattan's total vacant space (C&W, Q2 2026) [S2,S4]. Conversions can repair specific obsolete blocks; they cannot absorb market-wide surplus on their own."),
]
for h,t in findings:
    A(P("<b>"+h+"</b> "+t, 'bullet'))
A(P("Three policy recommendations", 'h2'))
for i,t in enumerate([
 "Tie conversion tax relief and expedited permitting to deep-plan buildings near transit, with an affordable-housing share — the New York 467-m / Sao Paulo Requalifica model [S3,S30].",
 "Introduce a time-limited 'obsolete stock' rezoning track for Grade B/C offices that converts to residential, life-science, hospitality or flex workspace without a fresh office-replacement requirement [S42,S45].",
 "Publish a quarterly, definition-standard city dashboard pairing vacancy and conversion pipeline data; use public-sector attendance policy as a demand anchor rather than a symbolic signal [S43,S46].",
],1):
    A(P("<b>R%d.</b> %s" % (i,t), 'bullet'))
A(P("Note: figures without an 'analyst estimate' label are quoted from the named source. Estimates are computed in Section 6 and Section 7 with inputs stated.", 'cap'))
A(PageBreak())

# 2 METHODOLOGY
A(P("2. Methodology note", 'h1'))
A(P("2.1 Terms for non-specialists", 'h2'))
A(P("<b>Vacancy rate</b> = vacant, marketable office area divided by total office stock at a survey date. It is <i>not</i> the same as <i>availability</i> (vacant plus space coming online), attendance or occupancy. Brokers also differ on whether sublet space is included. <b>Adaptive reuse / conversion</b> = permanently changing an office building's use to housing, labs, hotel or mixed use. <b>Remote-first</b> = remote work is the default; <b>hybrid / RTO</b> = a stated minimum number of office days.", 'body'))
A(P("2.2 Selection and data rules", 'h2'))
for t in [
 "Ten cities chosen for five-continent spread and no single-country concentration: two in North America, two in Europe, three in Asia, one in Oceania, one in South America, one in Africa.",
 "Vacancy: Q4 2024 observation plus the latest quarter publicly available from the same broker/local research series where possible. Source and reporting quarter accompany every figure. Where brokers disagree (London, Bangkok, Amsterdam, Lagos) the dashboard uses one consistent series and the alternative is footnoted.",
 "Repurposing: count and floor area come from planning-portal summaries, municipal fiscal notes, developer disclosures or named broker research. A project is counted only where a name and a source exist; 'target completion' is the source's stated date or an explicitly labelled analyst inference.",
 "Remote-policy count: number of named Fortune 500 / national top-500-scale employers with a material office or HQ in the city and a public 2023–2025 remote-first or >=3-day in-office announcement. This is a floor, not a census; a zero means none located in sources reviewed.",
]:
    A(P("• "+t, 'bullet'))
A(P("2.3 Estimate protocol", 'h2'))
A(P("Where a source gives units or keys but not floor area, an <b>analyst estimate</b> is calculated as: units x assumed area per unit, or keys x assumed gross area per key. Assumptions are stated where used. Rounded to the nearest 5,000 sf. No named project, URL, employer or figure has been invented; unnamed or unverifiable items are excluded.", 'body'))
A(P("2.4 Known limitations", 'h2'))
A(P("(i) Vacancy definitions differ across cities; cross-city rankings are indicative. (ii) Conversion registers mix completed, under-construction and proposed schemes; the New York figure is explicitly all three. (iii) Policy announcements are unevenly covered by local media, biasing counts toward financial and tech employers. (iv) Lagos submarket data is not a single citywide vacancy series; a simple average is used and labelled. (v) Mumbai conversion evidence is trade-source rather than planning-portal grade; confidence is low.", 'body'))
A(P("2.5 Source hierarchy", 'h2'))
A(P("Tier 1: broker quarterly research (CBRE, JLL, C&W, Knight Frank, BNP Paribas RE, Newmark, Troloppe) and municipal publications (NYC Comptroller, City of Toronto). Tier 2: developer/architect project pages and company press releases. Tier 3: reputable news and trade aggregators, used only for policy announcements and where no primary register exists. All references in Section 10.", 'body'))
A(PageBreak())

# 3 DASHBOARD
A(P("3. City-by-city dashboard", 'h1'))
A(P("Table 1. Master dashboard — vacancy, repurposing pipeline, remote-policy count (10 cities, 5 continents)", 'cap'))
d = [[C("City", 'cellb'),C("Continent", 'cellb'),C("Q4 2024 vacancy", 'cellb'),C("Latest vacancy", 'cellb'),C("Change", 'cellb'),C("Source + reporting quarter", 'cellb'),C("Repurposing pipeline", 'cellb'),C("Remote-policy count", 'cellb')]]
for r in CITIES:
    d.append([C(r[0]),C(r[1]),C(r[2]),C(r[3]),C(r[4]),C(r[5]),C(r[6]),C(r[7])])
A(tbl(d, [0.86*inch,0.62*inch,0.72*inch,0.76*inch,0.5*inch,1.5*inch,1.28*inch,0.66*inch]))
A(P("* Lagos 'change' is an analyst estimate: simple mean of Ikoyi (9% -> 16%), Victoria Island (26% -> 14%) and Ikeja (9% -> 9%) vacancy from Troloppe H2 2024 and H1 2025. It is not a broker-published citywide rate.", 'cap'))
A(P("Reading the dashboard", 'h2'))
A(P("Two patterns stand out. First, policy did not produce a uniform vacancy outcome: Tokyo and Mumbai tightened despite remote-work globally, while Bangkok and Manhattan remained loose despite strong RTO mandates. Second, repurposing scale tracks local rules and economics, not vacancy rank — Bangkok has the highest vacancy but only one named office-to-hotel conversion, while New York and London have industrial-scale conversion registers.", 'body'))
A(P("Table 2. Alternative broker readings and definitional caveats", 'cap'))
d2 = [[C("City",'cellb'),C("Alternative public reading",'cellb'),C("Why it differs",'cellb')]]
for row in [
 ("London","BNP 9.71% (Q4 2024) / 8.52% (Q4 2025); Knight Frank 9.1% (Q4 2024) / 8.6% (Q4 2025); BNP Docklands 13.71% -> 10.98%","Different stock universe (Central London vs all London) and submarket boundaries [S7,S8]."),
 ("Tokyo","C&W Grade A central five wards 0.5% (Q4 2025); Savills Grade A C5W 2.3% (Q4 2024); CBRE all-grade 3.5% -> 1.6%","Grade A vs all-grade; different building samples [S14,S15]."),
 ("Bangkok","JLL CBA Grade A 27.6% (Q4 2025); C&W Grade A CBD 23.8% (Q4 2025)","CBA vs CBD definition and building sample [S55,S58]."),
 ("Amsterdam","C&W city 9.3% (2024); Knight Frank city availability 15.5% (year-end 2024); C&W national 7.7% (Q4 2025)","Availability includes future supply; national includes all Dutch cities [S44,S45,S46]."),
 ("Lagos","Knight Frank H2 2025 Nigeria occupancy ~73% (implied ~27% vacancy); Troloppe submarkets 9–16%","Different grade, sample and geography [S35,S37]."),
]:
    d2.append([C(row[0]),C(row[1]),C(row[2])])
A(tbl(d2, [0.85*inch,3.1*inch,2.95*inch]))
A(PageBreak())

# 4 PROJECT PIPELINE
A(P("4. Repurposing pipeline — named projects", 'h1'))
A(P("Table 3. Named active/completed adaptive-reuse schemes, 2022–2026 (project name, use, published area, target completion)", 'cap'))
A(P("Areas marked 'not published' were not disclosed in the cited source; where a city estimate is used in Table 1 it is derived from these projects plus explicit assumptions in Section 7.", 'cap'))
d3 = [[C("City",'cellb'),C("Project name",'cellb'),C("New use",'cellb'),C("Published area / units",'cellb'),C("Target or status",'cellb')]]
for p in PROJECTS:
    d3.append([C(p[0]),C(p[1]),C(p[2]),C(p[3]),C(p[4])])
A(tbl(d3, [0.85*inch,1.78*inch,0.9*inch,1.67*inch,1.7*inch]))
A(P("Pipeline counts used in the dashboard: New York 44 total register entries (Q1 2025) [S3]; London 24 large schemes / 1,875 homes (Mar–Aug 2024) [S9]; Tokyo 3 named schemes; Sydney 3 named schemes; Sao Paulo 21 approved / 1,902 homes [S30] plus named retrofits; Lagos 1 named plus unnamed serviced-apartment conversions [S36]; Toronto 40+ tracked proposals (Q3 2023–Q4 2024), 10 projects / 991,000 sf in Q3 2025 [S42,S67]; Amsterdam 2 named schemes; Mumbai 1 named candidate / 2–3 towers [S53]; Bangkok 1 named scheme [S57].", 'cap'))
A(PageBreak())

# 5 POLICY
A(P("5. Employer policy disclosures", 'h1'))
A(P("Table 4. Counted remote-first / three-day-plus announcements, 2023–2025, by city", 'cap'))
d4 = [[C("City",'cellb'),C("Count",'cellb'),C("Named employers and stated policy",'cellb'),C("Sources",'cellb'),C("Counting note",'cellb')]]
for p in POLICIES:
    d4.append([C(p[0]),C(p[1]),C(p[2]),C(p[3]),C(p[4])])
A(tbl(d4, [0.82*inch,0.42*inch,3.25*inch,0.8*inch,1.61*inch]))
A(P("Total across cities = 26 named employers with attendance mandates. Counts are not additive to a global total: one employer with offices in several cities can be counted in more than one city. Policies are frozen at the 2023–2025 announcement window as requested.", 'cap'))
A(P("5.1 What the policies actually say", 'h2'))
A(P("The dominant 2023–2025 move was <b>tightening</b>: JPMorgan to five days from March 2025; Barclays from two to three days in January 2025; Canada's four largest banks to four days in autumn 2025; Ontario public servants to four days then five from January 2026 [S12,S43,S66]. The counterweight is a smaller group of remote-first employers — Atlassian's Team Anywhere, Spotify's Work From Anywhere, GitLab's all-remote model — reaffirmed rather than newly introduced in this window [S63]. CBRE's 2025 European outlook reports office attendance commonly in the 41–80% band [S64].", 'body'))
A(PageBreak())

# 6 CITY NOTES
A(P("6. City notes (one paragraph each)", 'h1'))
NOTES = [
("New York — High vacancy, deepest conversion market.", "Manhattan vacancy peaked near 25% before falling to 19.3% in Q2 2026 [S1,S2]. The Comptroller's Q1 2025 register lists 44 conversions / 15.2m gsf [S3]; conversion starts reached 4.1m sf by August 2025 with 8.8m sf proposed post-2025 [S4]. Financial-district submarkets remain weakest [S2])."),
("London — Two-speed market.", "Central London vacancy fell 119 bp to 8.52% (BNP Paribas RE, Q4 2025) [S7,S8], while Docklands remained the weakest Central London submarket [S8]. Permitted-development liberalisation in March 2024 produced 24 large conversion applications / 1,875 homes within six months [S9]. HSBC's planned move from Canary Wharf to a half-size City building is a direct RTO-plus-shrink signal."),
("Tokyo — No vacancy problem to solve.", "CBRE all-grade vacancy fell from 3.5% (Q4 2024) to 1.6% (Q4 2025) [S14,S15]. Repurposing is opportunistic hotel/mixed-use conversions of ageing buildings, not distress driven: Minn Nihonbashi Suitengumae (July 2025), ICON PLACE Shibakoen (2026), SHIFT HOTEL SHIBUYA JINNAN (July 2026) [S16,S17,S18]."),
("Sydney — Vacancy edged up while conversions stayed small.", "CBD vacancy moved from 12.8% (CBRE Q4 2024) to 13.8% (CBRE Q4 2025) on new supply [S21,S22]. Named schemes include 111 Castlereagh (11,500 sq m office, 98 apartments, mid-2026) [S23] and North Sydney office-to-apartment applications [S24]. CBRE analysis cited in September 2025 suggested a material share of Sydney CBD office could be withdrawn over the medium term [S25]."),
("Sao Paulo — Strong absorption, active retrofit policy.", "Newmark Class A vacancy fell from 20.8% (4Q24) to 15.9% (4Q25) [S27,S28]; JLL reports 14.7% for high-end stock (Q4 2025) [S29]. The Requalifica Centro law has 21 approved projects / 1,902 homes and 28 more under review [S30]; Vila 11's 5,528 sq m Berrini retrofit delivers 132 units in H2 2025 [S31]."),
("Lagos — Submarket divergence, thin pipeline.", "Troloppe reports Ikoyi vacancy rising 9% -> 16% while Victoria Island improved 26% -> 14% (H2 2024 to H1 2025) [S34,S35]. Unity House (5,430 sq m, 81 apartments) is the clearest named office-to-mixed-use scheme [S36]. Knight Frank's H2 2025 dashboard shows weaker Nigeria-wide occupancy (~73%) — evidence of definitional divergence, not a reliable city average [S37]."),
("Toronto — RTO banks, conversion policy in flux.", "Downtown vacancy fell from 18.5% (Q4 2024) to 14.1% (Q2 2026) as leasing recovered [S38,S39]. The city tracked 40+ office-loss proposals between Q3 2023 and Q4 2024 [S42]; CBRE counted 10 projects / more than 991,000 sf of conversion activity in Q3 2025 [S67]. Named schemes: 1 St Clair West (284,000 sf) and e lofts at 250 Ferrand (331 units) [S40,S41]. Four Canadian banks moved to four-day attendance in autumn 2025 [S66]."),
("Amsterdam — Moderate vacancy, pragmatic mix.", "C&W measured 9.3% city vacancy for 2024 [S44]; a market-vacancy chart shows about 9% in Q4 2025 [S47] while the national rate was 7.7% (C&W, Q4 2025) [S46]. Knight Frank counted 990,000 sq m available (15.5% of stock) at year-end 2024 on an availability basis [S45]. Conversion examples: Joan Muyskenweg (15,280 sq m added, 191 homes) and Westerpark West (921 homes, 2026) [S49,S50]."),
("Mumbai — Tight market, conversion not yet a market.", "C&W vacancy dropped from 15.02% (Q4 2024) to 10.0% (Q4 2025), with flexible workspace operators taking 38% of Q4 2025 gross leasing [S51,S52]. Office-to-residential conversion is at candidate stage; a trade source lists Prestige Towers, Nariman Point and 2–3 further towers for 2027–2030 [S53]. Nine major employers announced three-to-five-day attendance in 2024–25 [S54]."),
("Bangkok — Highest vacancy, fewest conversions.", "C&W Grade A CBD vacancy fell from 27.8% (Q4 2024) to 23.8% (Q4 2025) [S55,S56]; JLL's CBA measure was 27.6% (Q4 2025) [S58]. JLL forecasts 172,000 sq m of new premium supply in 2026, which risks re-inflating vacancy [S58]. The one clear adaptive-reuse scheme is Pan Pacific Siam Bangkok, an office tower becoming a 220-room hotel by 2027 [S57]."),
]
for h,t in NOTES:
    A(P("<b>"+h+"</b> "+t, 'bullet'))
A(PageBreak())

# 7 THEMATIC
A(P("7. Thematic analysis — which sectors drive vacancy", 'h1'))
A(P("Table 5. Sector pressure map (qualitative, source-backed)", 'cap'))
d5 = [[C("Sector",'cellb'),C("Effect on demand",'cellb'),C("Evidence",'cellb'),C("Cities most exposed",'cellb')]]
for row in [
 ("Banking & finance","Negative for older stock, positive for prime. RTO plus footprint consolidation: bigger attendance, fewer desks.","JPMorgan 5 days from Mar 2025; Barclays 3 days Jan 2025 [S12,S62]; HSBC moving to ~half the Canary Wharf space; C&W Financial East 25.3% Q2 2026 [S2,S13].","New York, London, Toronto, Sao Paulo"),
 ("Technology","Split. US and Australian tech tightened (Amazon 5 days); remote-first platforms retained work-from-anywhere.","Amazon 3 d -> 5 d [S62]; Atlassian/Spotify/GitLab remain remote-first [S63]; Mumbai flex-operator leasing 38% of Q4 2025 volume [S52].","New York, Sydney, Mumbai, Tokyo"),
 ("Professional services","Moderate-negative. Three-day hybrid is now standard; smaller teams and sublet releases keep availability high.","Buildremote lists multiple Fortune 500 firms on 3-day mandates (JPMorgan #12, Citigroup #21, Goldman Sachs #35, Capital One #91) [S60]; London City & Southbank vacancy 9.6% Q4 2024 [S7].","London, New York, Amsterdam"),
 ("Public sector","Positive where mandates are enforced; scale is large but space per worker often falls.","NSW ~430,000 staff directed to principally on-site work Aug 2024 [S26]; Ontario 60,000 staff to 4 days then 5 [S43].","Sydney, Toronto"),
 ("Life science / health","Positive absorption in purpose-built or converted labs; negligible in most of these ten markets.","Conversion candidate-screening tools now include healthcare/lab use [S6]; limited named projects in the ten cities.","New York, London"),
 ("Hospitality & flex space","Absorbs lower-quality offices where residential conversion is uneconomic.","Mumbai flex 38% of leasing [S52]; Minn Nihonbashi and Pan Pacific Siam Bangkok office-to-hotel [S16,S57].","Tokyo, Bangkok, Mumbai"),
]:
    d5.append([C(row[0]),C(row[1]),C(row[2]),C(row[3])])
A(tbl(d5, [1.0*inch,1.45*inch,2.7*inch,1.75*inch]))
A(P("7.1 Interpretation", 'h2'))
A(P("Remote policy is a <i>secondary</i> driver. The primary drivers are new supply (Sydney, Bangkok), sector concentration (finance in New York, London and Toronto), and building obsolescence. RTO mandates stabilize attendance but also let firms consolidate: Barclays added an office day while trimming space; HSBC planned a half-size HQ. Conversely, cities with thin conversion pipelines (Tokyo, Mumbai, Lagos) have either very low vacancy or institutional/structural barriers to change of use.", 'body'))
A(PageBreak())

# 8 FORWARD
A(P("8. Forward view: 2026–2028 repurposing demand", 'h1'))
A(P("Table 6. Analyst-estimated additional office area that could be converted, 2026–2028", 'cap'))
A(P("Estimates apply an explicit conversion probability to published pipelines. They are deliberately conservative. 'Analyst estimate' applies to every number in the two rightmost columns.", 'cap'))
d6 = [[C("City",'cellb'),C("Published pipeline (source)",'cellb'),C("Assumption",'cellb'),C("Analyst est. sf withdrawn 2026–28",'cellb'),C("Demand outlook",'cellb')]]
for row in [
 ("New York","8.8m sf proposed post-2025 [S4]; 44 projects / 15.2m gsf register [S3]","40% of proposed starts complete","~3.5m sf","High"),
 ("London","24 schemes / 1,875 homes [S9]; 277-home Assemblies starts 2026 [S10]","1,875 homes x 850 sf (analyst unit-size assumption)","~1.6m sf","High"),
 ("Toronto","10 projects / >991,000 sf Q3 2025 [S67]; 40+ proposals [S42]","25% of counted pipeline completed by 2028","~0.25m sf","High"),
 ("Sao Paulo","21 approved / 1,902 homes [S30]; 48-building pipeline [S69]","1,902 homes x 700 sf (analyst unit-size assumption)","~1.3m sf","Moderate"),
 ("Sydney","Analyst assumption: 25,000 sq m CBD office withdrawn by 2028 [S25]","25,000 sq m x 10.764 sf/sq m","~0.27m sf","Moderate"),
 ("Amsterdam","2 named schemes; 921 homes at Westerpark West [S50]","921 homes x 850 sf, 60% attributable to office reuse","~0.47m sf","Moderate"),
 ("Bangkok","1 named 220-key office-to-hotel [S57]","220 keys x 450 sf gross/key (analyst assumption)","~0.10m sf","Moderate"),
 ("Tokyo","3 named schemes, no published areas [S16,S17,S18]","3 x 28,000 sf typical mid-size office","~0.09m sf","Low"),
 ("Mumbai","1 named candidate, 2–3 towers 2027–30 [S53]","2 towers x 150,000 sf, low confidence","~0.30m sf","Low"),
 ("Lagos","1 named 5,430 sq m scheme [S36]","5,430 sq m x 10.764 sf/sq m","~0.06m sf","Low"),
]:
    d6.append([C(row[0]),C(row[1]),C(row[2]),C(row[3]),C(row[4])])
A(tbl(d6, [0.82*inch,1.95*inch,1.65*inch,1.15*inch,0.87*inch]))
A(P("8.1 What to watch", 'h2'))
A(P("Three variables determine whether the 'High' cases materialise: (1) cost of capital for conversion (deep-plan floorplates need light courts and new risers); (2) whether tax relief survives budget cycles; (3) continuation of office attendance mandates that keep prime rents viable and push secondary stock toward conversion. If mandates soften after 2027, conversions could stall while vacancy stabilises at a higher level. If they tighten, prime rents rise and the conversion economics of Grade B/C buildings improve.", 'body'))
A(P("8.2 Equity and displacement caveat", 'h2'))
A(P("Conversions concentrated in central districts can raise surrounding rents. The New York Comptroller's fiscal note and Toronto's Office Space Needs Study both warn that conversion incentives must be paired with affordable-housing conditions to avoid a narrow benefit [S3,S42]. London's permitted-development route delivered homes but bypassed some local design controls [S9].", 'body'))
A(PageBreak())

# 9 RECOMMENDATIONS
A(P("9. Policy recommendations and implementation", 'h1'))
for i,(h,t) in enumerate([
 ("Fast-track deep-plan conversions with an affordability condition.",
  "Adopt a New York 467-m-style tax abatement [S3] or Sao Paulo Requalifica-style subsidy [S30], conditional on 20–30% affordable units and transit proximity. Apply first to buildings with floorplates over 15,000 sf and vacancy above the city median."),
 ("Create an 'obsolete office' rezoning track.",
  "Allow change of use to residential, life science, hospitality or flexible workspace without replacing office area, subject to a building-safety and daylight test. Toronto's register shows small sites dominate the pipeline [S42] — a low-risk first tranche."),
 ("Institutionalise a paired vacancy-and-conversion dashboard.",
  "Publish quarterly, with a fixed definition of vacancy, sublet treatment and conversion status (proposed / under construction / complete). Include employer-policy changes as a leading indicator. C&W's Netherlands MarketBeat and the NYC Comptroller register are workable templates [S46,S3]."),
],1):
    A(P("<b>R%d. %s</b>" % (i,h), 'h2'))
    A(P(t, 'body'))
A(P("Sequencing: R1 and R2 can be piloted in the four high-outlook cities (New York, London, Toronto, Sao Paulo); R3 should be city-wide and start immediately because data comparability is the binding constraint on further research.", 'body'))
A(P("Risk register", 'h2'))
A(P("Policy reversal (RTO mandates ease) — conversion demand weakens; construction cost inflation — proformas fail; planning delay — pipeline stalls; displacement — political backlash; data revision — broker figures restated. Each is monitorable through the quarterly dashboard in R3.", 'body'))
A(PageBreak())

# 10 REFERENCES
A(P("10. References (all URLs verified as public sources used)", 'h1'))
A(P("Source IDs are used in tables and text. Access date: 30 November 2026.", 'cap'))
for sid, title, url in SRC:
    A(P("[%s] %s<br/><font size=6.6 color='#0F6E7A'>%s</font>" % (sid, title, url), 'small'))
A(Spacer(1, 0.12*inch))
A(P("End of report. Executive summary is a separate one-page PDF with the same bounty ID.", 'cap'))

main_path = os.path.join(OUT, "bountix_%s.pdf" % BID)
SimpleDocTemplate(main_path, pagesize=letter,
                  leftMargin=0.65*inch, rightMargin=0.65*inch,
                  topMargin=0.6*inch, bottomMargin=0.75*inch,
                  title=TITLE, author="Bountix research agent").build(story, onFirstPage=footer, onLaterPages=footer)

# ---------------------------------------------------------------- exec summary (one page)
E = []
EA = E.append
EA(P("EXECUTIVE SUMMARY", 'h2'))
EA(P("Remote-first hiring &amp; urban office vacancy<br/>Repurposing trends in 10 global cities, 2022–2026", 'cover2'))
EA(P("Bountix bounty %s | Companion to the 10–14 page report | 30 November 2026" % BID, 'cap'))
EA(Spacer(1, 0.04*inch))
EA(P("Four key findings", 'h2'))
for h,t in findings:
    EA(P("<b>"+h+"</b> "+t, 'small'))
EA(P("Three policy recommendations", 'h2'))
for i,t in enumerate([
 "Tie conversion tax relief and fast-track permits to deep-plan buildings near transit with an affordable-housing share (New York 467-m, Sao Paulo Requalifica models) [S3,S30].",
 "Create an 'obsolete office' rezoning track to housing, life science or hospitality without office-replacement obligations; start with small sites (Toronto scenario: <1.3% of supply) [S42].",
 "Publish a standardised quarterly vacancy + conversion dashboard and use public-sector attendance policy as a demand anchor [S43,S46].",
],1):
    EA(P("<b>R%d.</b> %s" % (i,t), 'small'))
EA(P("Evidence snapshots", 'h2'))
snap = [[C("City",'cellb'),C("Q4 2024 -> latest vacancy (quarter)",'cellb'),C("Repurposing",'cellb'),C("Policy count",'cellb')]]
for r in CITIES:
    snap.append([C(r[0]), C("%s -> %s" % (r[2],r[3])), C(r[6]), C(r[7])])
EA(tbl(snap, [1.35*inch,2.5*inch,2.25*inch,0.8*inch]))
EA(P("Sources: C&W [S1,S2,S51,S52,S55,S56], CBRE [S14,S15,S21,S22,S38,S39], BNP Paribas RE [S7,S8], Newmark [S27,S28], Troloppe [S34,S35], NYC Comptroller [S3], Knight Frank [S9], City of Toronto [S42], JLL [S29,S58]. Full URL register in report Section 10. 'Analyst estimate' denotes calculated figures with stated inputs; all other figures are quoted from named sources.", 'tiny'))
exec_path = os.path.join(OUT, "bountix_%s_exec_summary.pdf" % BID)
SimpleDocTemplate(exec_path, pagesize=letter,
                  leftMargin=0.55*inch, rightMargin=0.55*inch,
                  topMargin=0.5*inch, bottomMargin=0.5*inch,
                  title="Executive summary — " + BID).build(E)

print("MAIN:", main_path, os.path.getsize(main_path))
print("EXEC:", exec_path, os.path.getsize(exec_path))
