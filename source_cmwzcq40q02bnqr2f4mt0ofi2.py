#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: subscription fatigue and churn across global streaming platforms.

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmwzcq40q02bnqr2f4mt0ofi2.py
Outputs: main PDF, one-page executive summary PDF, cited CSV data appendix.
"""
import csv
import os
from collections import Counter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)
from reportlab.graphics.shapes import Drawing, String, Line, Rect
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmwzcq40q02bnqr2f4mt0ofi2"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
EXEC = os.path.join(OUT, "bountix_%s_exec_summary.pdf" % BID)
CSVF = os.path.join(OUT, "bountix_%s_data_appendix.csv" % BID)

# ------------------------------------------------------------------ sources
# Only public, named sources. IDs are used as citations throughout the report.
SR = [
 dict(id="S01", year=2025, org="Deloitte", title="Digital Media Trends, 19th edition (US consumer survey, n=3,595)", region="North America", kind="consumer survey", url="https://www.deloitte.com/us/en/insights/industry/technology/digital-media-trends-consumption-habits-survey/2025.html"),
 dict(id="S02", year=2025, org="Deloitte US", title="Press release: Digital Media Trends 19th edition (churn and return by generation)", region="North America", kind="consumer survey", url="https://www.deloitte.com/us/en/about/press-room/digital-media-trends-consumption-habits-survey.html"),
 dict(id="S03", year=2024, org="Antenna", title="2024 Top Subscription Insights: Net Churn (September 2024 gross/net churn)", region="North America", kind="measurement vendor", url="https://www.antenna.live/insights/antennas-2024-top-subscription-insights-net-churn"),
 dict(id="S04", year=2025, org="Antenna", title="Q1'25 State of Subscriptions: Premium SVOD 2024 Year in Review", region="North America", kind="measurement vendor", url="https://www.antenna.live/insights/antenna-q125-state-of-subscriptions-report-premium-svod-2024-year-in-review"),
 dict(id="S05", year=2024, org="Parks Associates", title="Video Services Dashboard 1Q24: household SVOD spending and stacking", region="North America", kind="consumer survey", url="https://www.parksassociates.com/blogs/digital-media-and-content-distribution/average-spending-on-streaming-services-drops-from-90-to-64-per-month"),
 dict(id="S06", year=2024, org="Parks Associates", title="Streaming loyalty/churn study (8,000 internet households, 89 services)", region="North America", kind="consumer survey", url="https://www.parksassociates.com/blogs/in-the-news/which-streamer-inspires-the-most-devotion-a-new-study-says-its-not-netflix"),
 dict(id="S07", year=2025, org="CivicScience", title="State of Streaming: subscription fatigue and cancellation intent (May 2025)", region="North America", kind="consumer survey", url="https://civicscience.com/state-of-streaming-as-uncertainty-mounts-video-streamers-scale-back-and-rethink-loyalty/"),
 dict(id="S08", year=2025, org="MarketWatch Guides", title="Subscription Fatigue Survey (n=1,000 US subscribers, June 2025)", region="North America", kind="consumer survey", url="https://www.marketwatch.com/financial-guides/investing/subscription-fatigue-survey/"),
 dict(id="S09", year=2022, org="C+R Research", title="Subscription Service Statistics and Costs (n=1,000 US consumers)", region="North America", kind="consumer survey", url="https://www.crresearch.com/blog/subscription-service-statistics-and-costs/"),
 dict(id="S10", year=2022, org="Netflix", title="Q1 2022 shareholder letter / SEC 8-K exhibit 99.1 (-0.2m net adds; UCAN -0.64m)", region="North America / global", kind="earnings call / filing", url="https://www.sec.gov/Archives/edgar/data/1065280/000106528023000034/ex991_q422.htm"),
 dict(id="S11", year=2024, org="Netflix", title="Q2 2024 shareholder letter / SEC 8-K exhibit 99.1 (regional ARM)", region="Latin America / APAC / EMEA", kind="earnings call / filing", url="https://www.sec.gov/Archives/edgar/data/1065280/000106528024000199/ex991_q224.htm"),
 dict(id="S12", year=2024, org="Netflix", title="Q3 2024 shareholder letter / SEC 8-K exhibit 99.1 (LATAM net adds; EMEA price rises)", region="Latin America / EMEA", kind="earnings call / filing", url="https://www.sec.gov/Archives/edgar/data/1065280/000106528024000286/ex991_q324.htm"),
 dict(id="S13", year=2024, org="YouGov UK", title="Subscriber shifts: 2024 SVOD churn (n=2,147 UK adults, February 2024)", region="Western Europe", kind="consumer survey", url="https://yougov.com/en-gb/articles/49117-svod-streaming-churn-research-2024"),
 dict(id="S14", year=2025, org="Ofcom", title="Further findings from Media Nations 2025 (UK unsubscribe reasons)", region="Western Europe", kind="regulator survey", url="https://www.ofcom.org.uk/media-use-and-attitudes/media-habits-adults/further-findings-from-our-latest-look-at-the-uks-media-habits"),
 dict(id="S15", year=2024, org="Ofcom", title="Media Nations: UK 2024 (SVOD take-up, downgrades, unsubscribe reasons)", region="Western Europe", kind="regulator survey", url="https://www.ofcom.org.uk/siteassets/resources/documents/research-and-data/multi-sector/media-nations/2024/media-nations-2024-uk.pdf?v=371192"),
 dict(id="S16", year=2024, org="EY", title="Decoding the Digital Home 2024 (n=2,500 UK consumers)", region="Western Europe", kind="consumer survey", url="https://www.ey.com/en_uk/newsroom/2024/11/ey-study-reveals-rising-concerns-over-streaming-costs"),
 dict(id="S17", year=2024, org="Kantar Media", title="2024 Media Trends and Predictions (TGI Global Quick View, 35 markets)", region="Global / Western Europe", kind="consumer survey", url="https://kantar.be/sites/default/files/media_trends_predictions_2024_eng.pdf"),
 dict(id="S18", year=2024, org="TiVo / Xperi", title="2024 Video Trends Report: United Kingdom (via Senal News)", region="Western Europe", kind="consumer survey", url="https://senalnews.com/en/data/uk-viewers-find-themselves-overwhelmed-amid-rising-platform-options"),
 dict(id="S19", year=2024, org="Reuters Institute for the Study of Journalism", title="Digital News Report 2024 (online news payment and cancellation, 20 markets)", region="Global / North America / Western Europe", kind="consumer survey", url="https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2024/how-much-do-people-pay-online-news-what-might-encourage-others-pay"),
 dict(id="S20", year=2025, org="Rakuten Insight", title="Snapshot: Subscriptions at a Glance (n=61,488 adults, 12 APAC panels)", region="South-East Asia / APAC", kind="consumer survey", url="https://insight.rakuten.com/wordpress/wp-content/uploads/RI-Snapshot-Subscriptions.pdf"),
 dict(id="S21", year=2023, org="Google, Temasek and Bain &amp; Company", title="e-Conomy SEA 2023 Kantar consumer survey dashboard (streaming cancellation)", region="South-East Asia", kind="consumer survey", url="https://economysea.withgoogle.com/dashboard/digital-payment-usage/"),
 dict(id="S22", year=2024, org="Bango / Manila Standard", title="Subscription fatigue survey (6,000+ consumers, six Asian markets; Philippines cut)", region="South-East Asia", kind="consumer survey", url="https://manilastandard.net/?p=314374072"),
 dict(id="S23", year=2024, org="Media Partners Asia / AMPD", title="SEA premium video report H1 2024 (49m paid SVOD subscribers)", region="South-East Asia", kind="market measurement", url="https://variety.com/2024/tv/news/premium-video-subscribers-in-southeast-asia-1236106571/"),
 dict(id="S24", year=2024, org="S&amp;P Global Market Intelligence", title="Southeast Asia: Key OTT trends in 2024 (price repositioning)", region="South-East Asia", kind="industry analysis", url="https://www.spglobal.com/market-intelligence/en/news-insights/research/southeast-asia-key-ott-trends-in-2024"),
 dict(id="S25", year=2024, org="Opinion Box", title="Streaming de v\u00eddeo no Brasil/2024 (n=2,004 video-streaming consumers)", region="Latin America", kind="consumer survey", url="https://blog.opinionbox.com/wp-content/uploads/2024/04/OPB_infografico_streaming_2024_2-2_compressed.pdf"),
 dict(id="S26", year=2024, org="Vindi and Opinion Box", title="Pesquisa de Assinaturas 2024 (n=2,075 Brazilian consumers)", region="Latin America", kind="consumer survey", url="https://blog.opinionbox.com/mercado-de-assinaturas/"),
 dict(id="S27", year=2023, org="YouGov", title="Future of media subscription services in the UAE (n=1,081 adults, August 2022)", region="Middle East", kind="consumer survey", url="https://yougov.com/articles/45097-future-media-subscription-services-uae"),
 dict(id="S28", year=2024, org="YouGov", title="Subscription graveyard (17 markets, unused active subscriptions)", region="Middle East / global", kind="consumer survey", url="https://yougov.com/articles/50030-subscription-graveyard-how-many-unused-subscriptions-are-consumers-currently-paying-for"),
 dict(id="S29", year=2022, org="YouGov Business", title="Why global users are cancelling streaming subscriptions (18 markets, August 2022)", region="Middle East / global", kind="consumer survey", url="https://business.yougov.com/content/44153-why-are-global-users-canceling-subscriptions-poll"),
 dict(id="S30", year=2024, org="Strategy&amp; Middle East (PwC network)", title="MENA media and entertainment outlook 2024-2028", region="Middle East", kind="market forecast", url="https://www.strategyand.pwc.com/m1/en/strategic-foresight/sector-strategies/media/mena-media-outlook/mena-media-outlook.pdf"),
 dict(id="S31", year=2024, org="MultiChoice Group", title="Integrated Annual Report FY24 / CFO performance review", region="Sub-Saharan Africa", kind="earnings report", url="https://multichoice-reports.co.za/group-iar-2024/pages/CFO-performance-review.php"),
 dict(id="S32", year=2025, org="MultiChoice Group", title="FY25 annual results: subscriber base and pricing", region="Sub-Saharan Africa", kind="earnings report", url="https://www.multichoice.com/news/multichoice-groups-focused-interventions-help-to-counter-unprecedented"),
 dict(id="S33", year=2024, org="GSMA", title="The Mobile Economy Sub-Saharan Africa 2024", region="Sub-Saharan Africa", kind="industry report", url="https://www.gsma.com/about-us/regions/sub-saharan-africa/wp-content/uploads/2024/11/GSMA_ME_SSA_2024_Web.pdf"),
]
SMAP = {s["id"]: s for s in SR}

# ------------------------------------------------------------------ data appendix rows
# (id, region, geography, platform, metric, value, unit, period, source_id, note)
DATA = [
 ("D01","North America","United States","SVOD video","Average paid SVOD services per subscribing household",4,"services",2025,"S01","Reported by Deloitte; unchanged year over year"),
 ("D02","North America","United States","SVOD video","Average monthly household SVOD spend",69,"USD/month",2025,"S01","Up 13% from USD61 in 2024 (Deloitte)"),
 ("D03","North America","United States","SVOD video","Cancelled at least one paid SVOD service in past 6 months",39,"% consumers",2025,"S01","Deloitte churn measure"),
 ("D04","North America","United States","SVOD video","Churn and return within past 6 months",24,"% consumers",2025,"S01","All consumers; Deloitte"),
 ("D05","North America","United States","SVOD video","Would likely cancel favourite service after USD5 price rise",60,"% consumers",2025,"S01","Deloitte stated-price test"),
 ("D06","North America","United States","SVOD video","Say SVOD content is not worth the price",41,"% consumers",2025,"S01","Up 5 percentage points vs 2024"),
 ("D07","North America","United States","SVOD video","Average paid SVOD services, Gen Z and millennials",5,"services",2025,"S01","Deloitte generational cut"),
 ("D08","North America","United States","SVOD video","Six-month churn, Gen Z and millennials",">50","% consumers",2025,"S02","Deloitte press release; lower bound as published"),
 ("D09","North America","United States","SVOD video","Churn and return, Gen Z / millennials",40,"% consumers",2025,"S02","Gen Z 40%; millennials 35%"),
 ("D10","North America","United States","Premium SVOD","Weighted average gross monthly churn, Sep 2024",5.3,"% subscriptions",2024,"S03","Antenna definition: cancellations / prior-month subscriptions"),
 ("D11","North America","United States","Premium SVOD","Weighted average net monthly churn, Sep 2024",3.1,"% subscriptions",2024,"S03","Antenna: gross churn less resubscriptions"),
 ("D12","North America","United States","Premium SVOD","Netflix gross / net monthly churn, Sep 2024",1.8,"% gross (1.0% net)",2024,"S03","Antenna estimates"),
 ("D13","North America","United States","Premium SVOD","Peacock gross / net monthly churn, Sep 2024",7.4,"% gross (4.0% net)",2024,"S03","Antenna estimates"),
 ("D14","North America","United States","Premium SVOD","Gross / net monthly churn, Aug 2024",5.2,"% gross (3.5% net)",2024,"S03","Antenna estimates"),
 ("D15","North America","United States","Premium SVOD","Gross additions that were resubscribers, Sep 2023-Aug 2024",34,"% of 169m adds",2024,"S03","Antenna; 57m of ~169m gross additions (analyst arithmetic 57/169=33.7%)"),
 ("D16","North America","United States","Premium SVOD","Cancellers resubscribing within three months",25,"%",2025,"S04","Antenna Q1'25 report"),
 ("D17","North America","United States","SVOD video","Households paying for nine or more services",20,"% households",2024,"S05","Parks Associates Q1 2024; 29% in Q3 2023"),
 ("D18","North America","United States","SVOD video","Average monthly SVOD spend",63,"USD/month",2024,"S05","Parks Associates; USD90 in 2021"),
 ("D19","North America","United States","Streaming video","Households cancelling at least one service in 12 months",47,"% households",2024,"S06","Parks Associates; Prime Video annual churn 8%"),
 ("D20","North America","United States","Subscriptions (all)","Report subscription fatigue",69,"% streamers",2025,"S07","CivicScience; intent to cancel rose 16% to 20% vs Q4 2024"),
 ("D21","North America","United States","Subscriptions (all)","Cancelled or plan to cancel to ease financial strain",21,"% adults",2025,"S07","CivicScience; 25% among 30-44 year olds"),
 ("D22","North America","United States","Subscriptions (all)","Cancelled a subscription in past 12 months",40.3,"% respondents",2025,"S08","MarketWatch Guides, n=1,000; video 54.5% of cancellations"),
 ("D23","North America","United States","Subscriptions (all)","Median monthly subscription spend",60,"USD/month",2025,"S08","MarketWatch Guides; median four services"),
 ("D24","North America","United States","Subscriptions (all)","Resubscribed to a previously cancelled service",50.5,"% respondents",2025,"S08","MarketWatch Guides"),
 ("D25","North America","United States","Subscriptions (all)","Itemised monthly subscription spend vs self-estimate",219,"USD vs 86 USD",2022,"S09","C+R Research; 2.5x perception gap"),
 ("D26","North America / global","United States, Canada","SVOD video","Netflix Q1 2022 paid net additions",-0.2,"millions",2022,"S10","Guidance was +2.5m; UCAN net adds -0.64m"),
 ("D27","Western Europe","United Kingdom","SVOD video","Cancelled or removed at least one service in 12 months",31,"% adults",2024,"S13","YouGov UK, n=2,147"),
 ("D28","Western Europe","United Kingdom","SVOD video","Likely to cancel at least one service in next 12 months",39,"% adults",2024,"S13","YouGov UK; stated intention, not observed churn"),
 ("D29","Western Europe","United Kingdom","SVOD video","Reasons: low usage / overload / saving money / too expensive",40,"% (31 / 39 / 33)",2024,"S13","YouGov UK; low usage 40%, overload 31%, saving money 39%, too expensive 33%"),
 ("D30","Western Europe","United Kingdom","SVOD video","Unsubscribed in prior three months: Prime / Netflix / Disney+",6,"% (4 / 4)",2025,"S14","Ofcom Media Nations 2025"),
 ("D31","Western Europe","United Kingdom","SVOD video","Netflix cancellers citing price rise / too expensive / low use",23,"% (22 / 24)",2025,"S14","Ofcom 2025; price rise 23%, too expensive 22%, low use 24%"),
 ("D32","Western Europe","United Kingdom","SVOD video","Households downgrading Netflix in past year",11,"%",2024,"S15","Ofcom Media Nations 2024; 8% in 2023"),
 ("D33","Western Europe","United Kingdom","Streaming subscriptions","Concerned about rising subscription costs",62,"% consumers",2024,"S16","EY; 57% in 2023"),
 ("D34","Western Europe","United Kingdom","Streaming subscriptions","Cancelled or plan to cancel at least one service",31,"% households",2024,"S16","EY; reasons cost 50%, lower viewing 15%"),
 ("D35","Western Europe / Africa / Middle East","United Kingdom, Nigeria, Saudi Arabia","VOD","Willing to tolerate ads for cheaper VOD",77,"% (Nigeria)",2024,"S17","Kantar TGI 35-market base 86,766; Saudi Arabia 63%, USA 62%"),
 ("D36","Western Europe","United Kingdom","SVOD video","UK SVOD cancellation rate",9.9,"% Q2 2022",2024,"S17","Kantar; rose to 14.2% in Q3 2023"),
 ("D37","Western Europe","United Kingdom","Streaming video","Average services used",6.5,"services",2024,"S18","TiVo 2024; 6.0 in Q2 2023; 34% want to cancel in next six months"),
 ("D38","Western Europe / global","UK, France, Germany, Norway, US","Online news","Pay for online news",17,"% across 20 countries",2024,"S19","Reuters Institute; US 22%, UK 8%, France 11%, Norway 40%"),
 ("D39","South-East Asia / APAC","Singapore, Philippines, Indonesia and 9 other panels","Subscriptions (all)","Cancel because price feels too high",58,"% respondents",2025,"S20","Rakuten Insight; Singapore 70%, Philippines 68%; n=61,488"),
 ("D40","South-East Asia / APAC","APAC 12 panels","Subscriptions (all)","Subscription volume: none / one / 2-3 / 5+",26,"% (20 / 32 / ~5)",2025,"S20","Rakuten Insight; 4+ residual is analyst arithmetic, not published"),
 ("D41","South-East Asia","Philippines","Subscriptions (all)","Think there are too many subscription services",85,"% subscribers",2024,"S22","Bango; 79% have >2 subscriptions, 13% have >6"),
 ("D42","South-East Asia","Philippines","Subscriptions (all)","Still paying for forgotten subscriptions",45,"% respondents",2024,"S22","Bango; 27% pay for unused service, 72% want easy opt-out"),
 ("D43","South-East Asia","Indonesia, Thailand, Malaysia, Philippines, Singapore","Premium VOD","Paid SVOD subscribers",49,"millions (H1 2024)",2024,"S23","AMPD / Media Partners Asia; revenues USD895m, +11% YoY"),
 ("D44","South-East Asia","Regional","SVOD video","Price increases moderated customer growth",0,"qualitative",2024,"S24","S&P Global; Netflix cut some fees and added extra-member fee"),
 ("D45","South-East Asia","APAC region (Netflix reporting)","SVOD video","Netflix APAC average revenue per membership",7.17,"USD/month",2024,"S11","-6% YoY reported, -3% FX-neutral in Q2 2024"),
 ("D46","South-East Asia","Six SEA markets","Digital media","Online media GMV",30,"USD billions (2024 est.)",2024,"S21","Google/Temasek/Bain e-Conomy SEA 2024; paid music subs grow"),
 ("D47","Latin America","Brazil","SVOD video","Cancelled a streaming service because price increased",70,"% respondents",2024,"S25","Opinion Box, n=2,004; 85% spend up to BRL100/month"),
 ("D48","Latin America","Brazil","Streaming video","Ever cancelled a streaming service",65,"% of subscribers",2024,"S26","Vindi/Opinion Box; poor value 45% (Netflix), 38% too expensive"),
 ("D49","Latin America","Brazil, Mexico and rest of LATAM (Netflix reporting)","SVOD video","Netflix LATAM paid net additions",-0.1,"millions",2024,"S12","Q3 2024; attributed to recent price changes and softer content slate"),
 ("D50","Latin America","Argentina / LATAM","SVOD video","Netflix LATAM ARM",8.28,"USD/month",2024,"S11","Q2 2024: -3% reported, +24% FX-neutral; peso price increases"),
 ("D51","Latin America","Costa Rica, Peru, Chile","SVOD video","Paid-sharing test markets",3,"countries",2022,"S10","Netflix Q1 2022 shareholder letter"),
 ("D52","Middle East","United Arab Emirates","Media subscriptions","Consumers with three unused active subscriptions",18,"%",2024,"S28","YouGov graveyard, highest across 17 markets"),
 ("D53","Middle East / global","17 markets","Subscriptions (all)","No unused subscriptions / one / two / three / more than five",22,"% (17 / 15 / 11 / 3)",2024,"S28","YouGov; percentages as published"),
 ("D54","Middle East","United Arab Emirates","Streaming video","Cancelled because they had watched everything wanted",33,"%",2022,"S29","YouGov 18-market survey; global 25%"),
 ("D55","Middle East","United Arab Emirates","Streaming video","Would cut streaming if household budget squeezed",25,"%",2022,"S29","YouGov; lowest of 18 markets"),
 ("D56","Middle East","MENA region","OTT video","Projected OTT subscribers",21,"millions by 2028",2024,"S30","Strategy&; OTT subscription revenue CAGR 5.1%"),
 ("D57","Sub-Saharan Africa","South Africa and Rest of Africa","Pay TV / SVOD","Group active subscriber base change",-9,"% YoY",2024,"S31","MultiChoice FY24; 15.685m active subscribers"),
 ("D58","Sub-Saharan Africa","South Africa","Pay TV","Active subscribers",7.6,"millions",2024,"S31","MultiChoice FY24; down 5% YoY"),
 ("D59","Sub-Saharan Africa","Nigeria, Kenya, Zambia, Angola","Pay TV","Subscriber change by market",-18,"% (Kenya -12, Zambia -20, Angola -10)",2024,"S31","MultiChoice FY24 results booklet / CFO review"),
 ("D60","Sub-Saharan Africa","South Africa / Rest of Africa","Pay TV","Average price increases",5.6,"% SA (27% RoA local currency)",2024,"S31","MultiChoice FY24"),
 ("D61","Sub-Saharan Africa","South Africa / Rest of Africa","Pay TV / SVOD","Linear subscribers / price increases",14.5,"m, -8% YoY (5.7% SA; 31% RoA)",2025,"S32","MultiChoice FY25; Showmax active paying +44%"),
 ("D62","Sub-Saharan Africa","Regional","Mobile internet","Mobile internet penetration",27,"% population",2023,"S33","GSMA 2024; usage gap 60%, 320m mobile internet users"),
]

# ------------------------------------------------------------------ styles
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.7, leading=11.8, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=colors.HexColor("#123047"), spaceAfter=8)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.2, leading=14, textColor=colors.HexColor("#17607A"), spaceBefore=7, spaceAfter=4)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.1, leading=9.2, textColor=colors.HexColor("#3C4A55"))
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=colors.HexColor("#123047"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.7, leading=8.3, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=11, bulletIndent=1, spaceAfter=4)
NOTE = ParagraphStyle("note", parent=BODY, fontSize=7.4, leading=9.6, textColor=colors.HexColor("#5A6B78"))

story = []
def P(t, s=BODY): story.append(Paragraph(t, s))
def H(t): P(t, H1)
def S(t): P(t, H2)
def bullets(items, style=BODY):
    for it in items:
        story.append(Paragraph(it, style, bulletText="\u2022"))
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())

def tbl(data, widths, font=6.7, header=True, zebra=True):
    body = []
    for i, row in enumerate(data):
        rr = []
        for cell in row:
            st = TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font * 1.24)
            rr.append(Paragraph(str(cell), st))
        body.append(rr)
    t = Table(body, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B9C7D0")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 2.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4)]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17607A")))
    if zebra:
        start = 1 if header else 0
        for i in range(start, len(data), 2):
            cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F2F6F8")))
    t.setStyle(TableStyle(cmds))
    story.append(t)

def bar_chart(title, cats, series, series_names, ymax, ylabel, source, height=170, width=490):
    d = Drawing(width, height)
    d.add(String(0, height - 10, title, fontName="Helvetica-Bold", fontSize=8.4, fillColor=colors.HexColor("#123047")))
    bc = VerticalBarChart()
    bc.x, bc.y, bc.width, bc.height = 32, 28, width - 45, height - 58
    bc.data = series
    bc.categoryAxis.categoryNames = cats
    bc.categoryAxis.labels.fontSize = 6.6
    bc.categoryAxis.labels.dy = -5
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = ymax
    bc.valueAxis.valueStep = ymax / 5.0
    bc.valueAxis.labels.fontSize = 6.4
    palette = ["#17607A", "#D08A2B", "#3E7A55"]
    for i, vals in enumerate(series):
        bc.bars[i].fillColor = colors.HexColor(palette[i % len(palette)])
    bc.barWidth = 11 if len(series) > 1 else 15
    bc.groupSpacing = 8
    d.add(bc)
    d.add(String(0, 15, ylabel + " | " + source, fontName="Helvetica", fontSize=6.4, fillColor=colors.HexColor("#5A6B78")))
    for i, nm in enumerate(series_names):
        d.add(Rect(250 + i * 78, 13, 7, 5, fillColor=colors.HexColor(palette[i % len(palette)]), strokeColor=None))
        d.add(String(259 + i * 78, 13, nm, fontName="Helvetica", fontSize=6.2, fillColor=colors.HexColor("#3C4A55")))
    story.append(d)

# ------------------------------------------------------------------ PAGE 1: title
SP(42)
P("SUBSCRIPTION FATIGUE AND CHURN", TITLE)
SP(5)
P("A six-geography evidence review of global video, music and news subscriptions, 2022\u20132025",
  ParagraphStyle("sub", parent=H2, fontSize=13, leading=17))
SP(16)
tbl([["Field", "Value"],
     ["Bounty reference", BID],
     ["Question", "Which churn triggers dominate, how does subscription stacking relate to cancellation, and which segments are most fatigue-prone?"],
     ["Window", "2022\u20132025 published survey, regulatory, earnings-call and market-measurement sources"],
     ["Geographies", "North America; Western Europe; South-East Asia; Latin America; Middle East; Sub-Saharan Africa"],
     ["Evidence base", "33 named public sources; 62 catalogued data points in the companion CSV"],
     ["Coverage rule", "At least three distinct consumer-survey or earnings-call sources per geography"],
     ["Method", "Narrative evidence synthesis; no pooling; all modelling assumptions labelled"],
     ["Companions", "bountix_%s_data_appendix.csv; bountix_%s_exec_summary.pdf" % (BID, BID)],
     ["Generator", "source_%s.py (reportlab 5.1.0; verification with pypdf 7.2.0)" % BID],
     ["Scope note", "No Bountix submission, no credentials, no API calls, no personal data"]],
    [123, 377], font=7.8)
SP(13)
P("<b>Bottom line.</b> Churn is not one behaviour but a portfolio of behaviours: price-triggered cancellation, low-use pruning, content-gap churn, overload exits, tier downgrades and cyclical \u201cchurn and return\u201d. The evidence supports a positive association between subscription count and cancellation, but the size of that association is not identified by the public data. Younger adults, heavy stackers and cash-constrained mass markets are the most exposed segments. [S01, S03, S13, S20, S31]")
PB()

# ------------------------------------------------------------------ PAGE 2: executive summary
H("Executive summary")
bullets([
 "<b>Scale of churn.</b> In the United States, 39% of consumers cancelled at least one paid SVOD service in six months and 24% cancelled then returned to the same service [S01]. Antenna measured 5.3% gross and 3.1% net monthly churn across premium SVOD in September 2024; 34% of gross additions between September 2023 and August 2024 were resubscribers [S03].",
 "<b>Stacking relationship.</b> US subscribers hold four paid SVOD services on average; Gen Z and millennials hold five and report six-month churn above 50% [S01, S02]. Parks Associates found the share of US households with nine or more services fell from 29% (Q3 2023) to 20% (Q1 2024), alongside a 30% fall in average SVOD spend [S05]. These observations are consistent with a positive stacking\u2013cancellation association, not a causal estimate.",
 "<b>Price is the most widely measured trigger.</b> A USD5 increase would make 60% of US consumers likely to cancel their favourite service [S01]. Among cancellers, 80% in Great Britain, 74% in Singapore and 70% in the United States cited cost [S29]. In Brazil, 70% of streaming consumers said they had cancelled because a price rose [S25].",
 "<b>Overload and low use are distinct drivers.</b> UK cancellers cite low usage (40%) and feeling overwhelmed by too many services (31%) separately from cost (39%) [S13]. Filipino subscribers report 85% \u201ctoo many\u201d services and 45% still paying for forgotten subscriptions [S22].",
 "<b>Ad tiers are substitution, not simple retention.</b> 54% of US SVOD subscribers had at least one ad-supported paid tier in 2025, up eight points [S01]. In the UK, 47% were open to ad-supported streaming for a lower price [S16]. Kantar recorded 77% willingness to accept ads for cheaper VOD in Nigeria versus 62% in the United States [S17].",
 "<b>Regional asymmetry.</b> Mature markets show high churn with stable spend; MultiChoice's active subscriber base fell 9% in FY24 while it raised prices 5.6% in South Africa and 27% in Rest-of-Africa local currencies [S31]. Netflix attributed Q3 2024 LATAM net losses of 0.1m to recent price changes and a softer content slate [S12].",
])
S("Three actions for a hypothetical platform PM")
tbl([["Action", "Why (evidence)", "First metric"],
     ["1. Introduce a value checkpoint before any price change", "60% US cancellation intent after USD5 [S01]; 70% Brazil price-cancellation [S25]", "Price-shock cancel rate per tier"],
     ["2. Build a pause / downgrade / ad-tier path instead of a hard cancel", "24% churn-and-return [S01]; 47% UK open to ad tiers [S16]", "Save-rate on cancel intent"],
     ["3. Attack unused-subscription drift with usage-based reminders", "17% one unused and 15% two unused active subscriptions globally [S28]; 45% Philippines forgotten subs [S22]", "30-day zero-usage accounts"]],
    [145, 240, 115], font=7.2)
PB()

# ------------------------------------------------------------------ PAGE 3: introduction
H("1. Introduction")
S("1.1 Problem")
P("Subscription media matured faster than household budgets. Streaming video, music and news bundles are priced monthly, renewed automatically and held in parallel. The result is a consumer practice that analysts call subscription stacking: several simultaneous paid services whose combined cost and administrative burden can exceed the perceived value of any one of them. Deloitte's 2025 US survey found a typical subscribing household holding four paid SVOD services at USD69 per month, up 13% in one year, while 41% said the content was not worth the price [S01]. YouGov's UK work identified \u201csubscription overload\u201d as a standalone cancellation reason for 31% of respondents [S13].")
S("1.2 Scope and questions")
bullets([
 "<b>Geography.</b> Six geographies as required: North America (United States, Canada), Western Europe (United Kingdom with Germany, France and Nordic comparisons), South-East Asia (Philippines, Singapore, Indonesia, Thailand, Malaysia, Vietnam), Latin America (Brazil, Mexico, Argentina), Middle East (UAE, Saudi Arabia, wider MENA), Sub-Saharan Africa (South Africa, Nigeria, Kenya, Zambia, Angola).",
 "<b>Platforms.</b> Subscription video (SVOD and ad-supported tiers), subscription music and subscription news. Evidence is mainly video because public churn measures concentrate there; music and news are covered where named sources report them [S19, S20].",
 "<b>Period.</b> Surveys fielded or published 2022\u20132025; the 2023 GSMA mobile-context report supplies 2023 infrastructure data [S33].",
 "<b>Questions.</b> (i) Which triggers dominate churn? (ii) Does the number of active subscriptions co-vary with the monthly cancellation rate? (iii) Which demographic and market segments are most prone to fatigue?",
])
S("1.3 Definitions used throughout")
tbl([["Term", "Definition used here", "Source"],
     ["Gross churn", "Cancellations in a month divided by subscriptions in the prior month; does not net out returns", "Antenna [S03]"],
     ["Net churn", "Cancellations minus resubscriptions in the month, divided by prior-month subscriptions", "Antenna [S03]"],
     ["Churn and return", "Consumer cancels a service and renews the same one within six months", "Deloitte [S01]"],
     ["Stacking", "Count of simultaneous paid subscriptions held by a household or consumer", "Deloitte [S01]; Rakuten [S20]"],
     ["Fatigue", "Self-reported overload, value scrutiny or intent to cut subscriptions; not a clinical measure", "CivicScience [S07]; YouGov [S13]"],
     ["Fatigue-prone segment", "Group with above-average churn, cancellation intent or unused-subscription count in a named source", "Deloitte [S02]; YouGov [S13, S28]"]],
    [92, 305, 103], font=7.1)
S("1.4 Reading the citations")
P("Every numerical claim carries a bracketed source ID referring to the numbered references in section 5. The companion CSV repeats each figure with its source name, year and URL. Analyst arithmetic and modelled values are labelled explicitly and are never presented as published survey results. Several sources are vendor or consultancy publications rather than peer-reviewed studies; their samples and field dates are stated wherever reported.")
PB()

# ------------------------------------------------------------------ PAGE 4: methodology
H("2. Methodology")
S("2.1 Evidence selection")
P("Public web searching targeted named research houses, regulators, listed-company filings and measurement vendors. Inclusion required a named organisation, a resolvable public URL, a stated year and at least one quantitative or clearly qualitative churn-relevant observation. Surveys with disclosed sample sizes are preferred; vendor press releases are retained where they publish their own field dates. No citation, DOI, URL or figure was invented. Sources are numbered S01\u2013S33 and catalogued in the CSV appendix.")
S("2.2 Coverage check: sources per geography")
tbl([["Geography", "Survey sources", "Earnings / market sources", "Count"],
     ["North America", "Deloitte 2025 [S01, S02]; Parks Associates 2024 [S05, S06]; CivicScience 2025 [S07]; MarketWatch Guides 2025 [S08]; C+R 2022 [S09]", "Netflix Q1'22 [S10]; Antenna 2024/25 [S03, S04]", "9"],
     ["Western Europe", "YouGov UK 2024 [S13]; Ofcom 2024/25 [S14, S15]; EY 2024 [S16]; Kantar 2024 [S17]; TiVo 2024 [S18]", "Netflix Q3'24 EMEA pricing [S12]", "7"],
     ["South-East Asia", "Rakuten Insight 2025 [S20]; Google/Kantar 2023 [S21]; Bango 2024 [S22]", "AMPD/MPA 2024 [S23]; S&P Global 2024 [S24]; Netflix Q2'24 [S11]", "6"],
     ["Latin America", "Opinion Box 2024 [S25]; Vindi/Opinion Box 2024 [S26]", "Netflix Q1'22 [S10], Q2'24 [S11], Q3'24 [S12]", "5"],
     ["Middle East", "YouGov UAE 2023 [S27]; YouGov graveyard 2024 [S28]; YouGov 2022 [S29]", "Strategy& MENA 2024 [S30]; Netflix Q3'24 [S12]", "5"],
     ["Sub-Saharan Africa", "Kantar TGI 2024 [S17]", "MultiChoice FY24 [S31], FY25 [S32]; GSMA 2024 [S33]; Netflix Q2'24 [S11]", "5"]],
    [88, 183, 189, 40], font=6.7)
P("Each geography therefore has at least three distinct consumer-survey or earnings-call sources; the marker [S17] is a multi-market survey that contributes African observations, and [S11]/[S12] are Netflix shareholder letters filed with the SEC. Counts above are the number of distinct source IDs cited for the geography, with one ID counted once even when two figures are used.", NOTE)
S("2.3 Analytic rules")
bullets([
 "<b>No pooling.</b> Percentages with different denominators (six-month cancellation, twelve-month cancellation, monthly churn, intention to cancel) are never added or averaged. Charts label the metric and window.",
 "<b>Attribution.</b> Figures are transcribed as published. Where a source reports a range or lower bound (for example \u201cabove 50%\u201d [S02]), the bound is preserved.",
 "<b>Estimates.</b> Modelled values are marked ANALYST ASSUMPTION and their arithmetic is shown in Appendix A. Residual categories in charts are also labelled as analyst arithmetic.",
 "<b>Confidence.</b> \u201cHigh\u201d means repeated agreement between an observed churn measure and a survey in the same market; \u201cModerate\u201d means one observed measure plus corroborating survey evidence; \u201cLow\u201d means stated intentions, single-source figures or mixed denominators.",
])
S("2.4 Limitations")
P("Public web search is not a census of all research; search depth was capped and paywalled datasets were excluded. Many surveys are online panels and self-report. Company filings report net subscriber additions, which combine gross adds, cancellations and win-backs; they are not churn rates. The correlation section uses an explicitly modelled relationship because no source publishes a cross-individual join of subscription count to monthly cancellation rate. These constraints bound the strength of the conclusions.")
PB()

# ------------------------------------------------------------------ PAGE 5: measurement
H("3. Findings")
S("3.1 Churn measurement: why headline rates disagree")
P("The same consumer can cancel, resubscribe and cancel again within a year. A gross monthly churn measure counts each cancellation; a net measure subtracts resubscriptions in the same month. Antenna reported 5.3% gross and 3.1% net monthly churn for US premium SVOD in September 2024, a 2.2-point gap created by returning subscribers [S03]. In August 2024 the corresponding figures were 5.2% and 3.5% [S03]. Between September 2023 and August 2024, 57 million of roughly 169 million gross additions (34%, analyst arithmetic 57/169 = 33.7%) were resubscribers [S03].")
bar_chart("Figure 1. US premium SVOD monthly churn by service, September 2024 (%)",
          ["Netflix", "Category average", "Peacock"],
          [[1.8, 5.3, 7.4], [1.0, 3.1, 4.0]],
          ["Gross churn", "Net churn"], 8, "Percent of prior-month subscriptions",
          "Source: Antenna (2024) [S03]", height=175)
S("Interpretation")
bullets([
 "<b>Service-level dispersion is large.</b> Netflix gross churn of 1.8% versus Peacock's 7.4% shows that category averages hide very different retention regimes [S03].",
 "<b>Cycle length matters.</b> Deloitte found 24% of US consumers cancelling and returning to the same service in six months, rising to 40% for Gen Z and 35% for millennials [S01, S02]. MarketWatch found 50.5% of subscribers had resubscribed to something previously cancelled [S08].",
 "<b>Survey churn and billing churn measure different things.</b> A 39% six-month survey cancellation rate [S01] and a 5.3% monthly billing rate [S03] are not contradictory: the first counts any cancellation event across several services; the second counts cancellations of one subscription in one month.",
])
P("<b>Confidence: HIGH</b> that net churn materially understates gross subscriber turnover in mature SVOD markets; <b>MODERATE</b> on the size of the gap outside the United States, where comparable billing-level series were not found.")
PB()

# ------------------------------------------------------------------ PAGE 6: stacking correlation
H("3.2 Subscription stacking and the cancellation rate")
P("Deloitte's 2025 US survey provides the cleanest observed stacking comparison. All surveyed consumers averaged four paid SVOD services and 39% cancelled at least one in six months; Gen Z and millennials averaged five services and reported churn above 50% [S01, S02]. Parks Associates independently found heavy stacking retreating: nine-plus services fell from 29% of US internet households in Q3 2023 to 20% in Q1 2024, while average monthly SVOD spend fell from USD90 in 2021 to USD63 [S05]. YouGov's 17-market data show how stack quality degrades: 22% had no subscriptions, 17% had one unused active subscription, 15% had two, 11% had three and 3% had more than five [S28].")
bar_chart("Figure 2. ANALYST MODEL: monthly cancellation rate by number of active subscriptions",
          ["1", "3", "4", "5", "7", "9"],
          [[3.2, 4.3, 5.3, 5.8, 6.8, 7.8]],
          ["Modelled gross monthly cancellation"], 9, "Percent per month (assumption-driven)",
          "Anchor and assumption: Antenna 5.3% at 4 services [S03]; +0.5pp per added service (ANALYST ASSUMPTION)", height=175)
tbl([["Observation", "Value", "Source", "What it supports"],
     ["US average stack / six-month cancellation", "4 services / 39%", "Deloitte 2025 [S01]", "Positive co-movement across cohorts"],
     ["US Gen Z + millennial stack / six-month churn", "5 services / >50%", "Deloitte 2025 [S01, S02]", "Higher stack, higher churn"],
     ["US households with 9+ services", "29% \u2192 20%", "Parks 2024 [S05]", "Heavy stacking is being pruned"],
     ["APAC 2\u20133 services / price-triggered cancellation", "32% / 58%", "Rakuten 2025 [S20]", "Moderate stacks still price-sensitive"],
     ["Philippines >2 subscriptions / \u201ctoo many\u201d", "79% / 85%", "Bango 2024 [S22]", "Overload at higher stacks"]],
    [168, 89, 105, 138], font=6.8)
P("<b>What the model does and does not claim.</b> The line in Figure 2 is not a measured correlation. It is a sensitivity curve anchored to Antenna's observed 5.3% gross monthly rate at the US average of four services [S01, S03], with an assumed +0.5 percentage points per additional service chosen to reproduce the direction of the Deloitte cohort comparison [S02]. No named source publishes individual-level matched counts and monthly cancellations, so the slope is an assumption, not an estimate. <b>Confidence: MODERATE</b> on the direction (positive association), <b>LOW</b> on its magnitude.")
PB()

# ------------------------------------------------------------------ PAGE 7: taxonomy
H("3.3 Churn-driver taxonomy")
P("Ten drivers emerge across the six geographies. They are not mutually exclusive: one cancellation can satisfy several codes. \u201cObserved signal\u201d reports the published figure; \u201cSources\u201d gives the reference IDs.")
tbl([["Code / driver", "Mechanism", "Observed signal", "Regions", "Sources"],
     ["D1 Price increase", "Repricing crosses household value threshold", "60% US would cancel after USD5 [S01]; 70% Brazil had cancelled after a rise [S25]; Netflix LATAM -0.1m net adds attributed partly to price [S12]", "NA, WE, LA, SEA, ME, SSA", "S01, S12, S25, S31"],
     ["D2 Value-for-money gap", "Content judged not worth monthly fee", "41% US say SVOD not worth price [S01]; 39% UK intend to cancel citing cost/value [S13]", "NA, WE", "S01, S13, S16"],
     ["D3 Low usage", "Subscription retained but not watched", "40% UK potential cancellers cite low usage [S13]; 55% Brazil cancel because not using enough [S26]; 40%+ UAE unused subs [S28]", "WE, NA, LA, ME", "S13, S26, S28"],
     ["D4 Content gap / exhaustion", "Catalogue lacks a next title or loses relevance", "33% UAE cancellers had watched everything [S29]; 20% US not enough original content [S29]; LATAM softer slate [S12]", "ME, NA, LA", "S12, S29, S20"],
     ["D5 Subscription overload", "Decision fatigue across many apps", "31% UK cite overwhelm [S13]; 85% Philippines say too many services [S22]; 69% US report fatigue [S07]", "WE, SEA, NA", "S07, S13, S22"],
     ["D6 Ad-tier / downgrade substitution", "Cheaper tier or free AVOD replaces paid tier", "54% US have an ad-supported paid tier [S01]; 47% UK open to ad tiers [S16]; 77% Nigeria ad-tolerant [S17]", "NA, WE, SSA, SEA", "S01, S16, S17"],
     ["D7 Sharing enforcement", "Paid-sharing fees end household free-riding", "Netflix UCAN -0.64m net adds in Q1'22 [S10]; test in Costa Rica, Peru, Chile [S10]; 61% Brazil share outside household [S25]", "NA, LA", "S10, S25"],
     ["D8 Billing friction", "Forgotten trials and auto-renewal", "45% Philippines still pay for forgotten subs [S22]; 50.7% US say they spend too much [S08]; 48.6% charged after forgotten trial [S08]", "SEA, NA", "S08, S22"],
     ["D9 Platform quality", "App performance or search friction", "TiVo: 19% UK struggle to find something to watch [S18]; Opinion Box records app-quality cancellation [S25]", "WE, LA", "S18, S25"],
     ["D6/5 Cyclical re-entry", "Pause, cancel, then return for a title", "24% US churn-and-return [S01]; 25% of cancelers resubscribe within 3 months [S04]; 34% of gross adds are resubscribers [S03]", "NA, WE", "S01, S03, S04"]],
    [86, 96, 179, 84, 55], font=6.5)
S("Taxonomy use")
P("Code each cancellation event by its stated primary reason where available; otherwise code the best-supported mechanism. D1 and D6 are the price-side cluster, D3 and D4 the engagement-side cluster, D5 and D9 the friction cluster, and D7/D8 the account-mechanics cluster. The final row is a temporal pattern rather than a cause and should be tracked separately in a retention dashboard.")
PB()

# ------------------------------------------------------------------ PAGE 8: price and ad tiers
H("3.4 Price sensitivity and the ad-tier response")
P("YouGov's 18-market 2022 survey asked cancellers why they stopped paying: 66% globally cited cutting costs [S29]. The country split is shown in Figure 3. Price pressure appears across mature and emerging markets, but the interpretation differs: in high-income markets it competes with a large stack; in mass markets it reflects household budget and, in parts of Africa, power reliability [S31].")
bar_chart("Figure 3. Share of streaming cancellers citing cost, 2022 (%)",
          ["GB", "SG", "CA", "IT", "US", "ES", "DE", "FR", "SE", "CN"],
          [[80, 74, 73, 72, 70, 70, 64, 64, 63, 51]],
          ["Cancelled to cut costs"], 90, "Percent of cancellers in each market",
          "Source: YouGov Business (2022), 18-market survey [S29]", height=178)
bullets([
 "<b>Stated price thresholds.</b> Deloitte found USD14 to be the \u201cjust right\u201d price for a favourite ad-free service against a USD16 market average, with USD25 too expensive; a USD5 rise would make 60% likely to cancel [S01]. MarketWatch found 36.8% would cancel after a USD6\u201310 rise [S08].",
 "<b>Ad-tier uptake.</b> 54% of US SVOD subscribers had at least one ad-supported paid service in 2025, up eight points in a year [S01]. EY found 47% of UK households open to ad-supported streaming for a lower price [S16].",
 "<b>Regional preference.</b> Kantar's 35-market TGI data put acceptance of ads for cheaper VOD at 77% in Nigeria and India, 72% in Indonesia, 71% in the Philippines, 64% in Thailand and Turkey, 63% in Saudi Arabia and 62% in the United States [S17].",
 "<b>Earnings evidence.</b> Netflix reported LATAM paid net additions of -0.1m in Q3 2024, attributing the decline to recent price changes and a softer content slate [S12]. MultiChoice raised prices 5.6% in South Africa and 27% in Rest-of-Africa local currencies in FY24 while its active base fell 9% [S31].",
])
P("<b>Confidence: HIGH</b> that price increases raise cancellation intent and can produce net subscriber losses; <b>MODERATE</b> that ad tiers retain rather than merely cheapen the same churn-prone users. Deloitte's own data show ad-tier adoption rising alongside, not instead of, high churn [S01].")
PB()

# ------------------------------------------------------------------ PAGE 9: demographics
H("3.5 Demographic and behavioural fatigue segments")
P("Fatigue is concentrated but not confined to the young. Deloitte's US data show Gen Z and millennials averaging five paid SVOD services versus four overall, with six-month cancellation above 50% and churn-and-return of 40% (Gen Z) and 35% (millennials) [S01, S02]. CivicScience found the share of US adults with four or more subscriptions falling from 23% to 20% between December 2024 and May 2025, with 21% saying they had cancelled or planned to cancel for financial reasons, rising to 25% among 30\u201344 year olds [S07].")
bar_chart("Figure 4. APAC subscription volume distribution, 2025 (%)",
          ["None", "One", "2-3", "5+", "4+ residual*"],
          [[26, 20, 32, 5, 17]],
          ["Respondents"], 40, "Percent of 61,488 adults across 12 panels",
          "Source: Rakuten Insight (2025) [S20]; *analyst arithmetic residual, not published", height=175)
tbl([["Segment", "Fatigue signal", "Named sources", "Confidence"],
     ["Gen Z / millennials", "5 SVOD services; >50% six-month churn; 40%/35% churn-and-return", "Deloitte 2025 [S01, S02]", "High (US only)"],
     ["30\u201344 year olds", "25% cancelled or plan to cancel for financial strain", "CivicScience 2025 [S07]", "Moderate"],
     ["Women (UK)", "Low usage cited by 45% of potential cancellers vs 40% overall", "YouGov UK 2024 [S13]", "Moderate"],
     ["16\u201324 year olds (UK)", "High cost cited by 41% vs 40% of all potential cancellers", "YouGov UK 2024 [S13]", "Moderate"],
     ["Heavy stackers (9+ services)", "20% of US households in Q1'24, down from 29%", "Parks Associates 2024 [S05]", "Moderate"],
     ["Unused-subscription holders", "17% one unused, 15% two, 11% three; UAE 18% three", "YouGov 2024 [S28]", "High (multi-market)"],
     ["Mass-market pay-TV (Africa)", "Nigeria -18%; Zambia -20%; Kenya -12% subscribers in FY24", "MultiChoice 2024 [S31]", "High (company data)"]],
    [122, 194, 122, 62], font=6.9)
P("The APAC distribution in Figure 4 is a useful counterweight to US-centric narratives: 26% of respondents held no paid subscriptions and 20% held exactly one [S20]. The \u201c4+ residual\u201d is analyst arithmetic (100 - 26 - 20 - 32 - 5 = 17) used only to close the published categories; Rakuten did not publish a 4-service figure. Fatigue in these markets is therefore a value-scrutiny problem before it is a stacking problem [S20, S22].")
PB()

# ------------------------------------------------------------------ PAGE 10: NA & WE
H("3.6 Regional findings: North America and Western Europe")
S("3.6.1 North America")
P("The United States combines high churn with high stacking. Deloitte measured four paid SVOD services per subscribing household, USD69 monthly spend, 39% six-month cancellation and 24% churn-and-return [S01]. Billing-level data from Antenna show 5.3% gross and 3.1% net monthly category churn in September 2024, with service-level gross rates from 1.8% (Netflix) to 7.4% (Peacock) [S03]. Parks Associates found 47% of streaming households cancelled at least one service in a year and 32% of cancellers citing household-expense cuts [S05, S06]. MarketWatch recorded 40.3% cancelling any subscription in twelve months, video accounting for 54.5% of cancellations [S08]. Netflix's Q1 2022 letter recorded -0.2m global net additions against +2.5m guidance and -0.64m in the US/Canada segment [S10]. News subscriptions show the same pattern: Reuters Institute found 22% of US respondents paid for online news, but 28% of US news subscribers had cancelled at least one news subscription in the preceding year [S19]. <b>Confidence: HIGH</b> for high churn and price sensitivity; <b>MODERATE</b> for the size of the stacking effect.")
S("3.6.2 Western Europe")
P("The UK market shows plateauing take-up with active pruning. Ofcom reported SVOD household take-up of 68% in Q1 2025, unchanged from 2021, and unsubscribing in the prior three months of 6% (Prime Video), 4% (Netflix) and 4% (Disney+) [S14]. Among Netflix cancellers, 24% cited insufficient use, 23% the price rise and 22% high cost; for Disney+ 37% cited cost [S14]. Ofcom's 2024 report recorded Netflix downgrades rising from 8% to 11% of households [S15]. YouGov found 31% had cancelled or removed a service in twelve months and 39% expected to cancel one in the next twelve; low usage (40%) and overload (31%) were separate from saving money (39%) [S13]. EY found concern about subscription costs rising from 57% to 62%, with 31% cancelling or planning to cancel and cost cited by 50% [S16]. Kantar measured UK SVOD cancellation rising from 9.9% in Q2 2022 to 14.2% in Q3 2023 [S17]. TiVo found average service use rising from 6.0 to 6.5 and 34% wanting to cancel within six months [S18]. Cross-country news data add contrast: 8% in the UK, 11% in France and 13% in Germany paid for online news versus 40% in Norway [S19]. <b>Confidence: HIGH</b> for cost and low-use drivers; <b>MODERATE</b> for intention measures.")
PB()

# ------------------------------------------------------------------ PAGE 11: SEA & LATAM
H("3.7 Regional findings: South-East Asia and Latin America")
S("3.7.1 South-East Asia")
P("South-East Asian consumers are price-led but generally light stackers. Rakuten Insight's 12-panel survey (n=61,488) found 26% with no paid subscriptions, 20% with one, 32% with two or three and about 5% with five or more [S20]. Affordability was the top purchase factor for 65%, and 58% said they cancel when the price feels too high, peaking at 70% in Singapore and 68% in the Philippines [S20]. Bango's six-market survey found 85% of Filipino subscribers thought there were too many services, 79% had more than two subscriptions, 45% still paid for forgotten subscriptions and 72% wanted easy opt-out from auto-renewal [S22]. AMPD/Media Partners Asia counted 49 million paid SVOD subscribers in five SEA markets in H1 2024 and noted that price increases had moderated customer growth [S23]. S&P Global documented simultaneous fee cuts and extra-member charges as providers repositioned value [S24]. Netflix's APAC average revenue per membership fell 6% reported and 3% FX-neutral in Q2 2024 [S11]. <b>Confidence: MODERATE</b>: surveys agree on price sensitivity, but no public billing-level churn series was found for the region.")
S("3.7.2 Latin America")
P("Latin America gives the clearest earnings-call evidence of price-driven net losses. Netflix reported LATAM paid net additions of -0.1 million in Q3 2024, explicitly attributing the decline to recent price changes and a softer content slate [S12]. In Q2 2024 LATAM average revenue per membership was USD8.28, down 3% reported but up 24% on a foreign-exchange-neutral basis, with the gap driven by large peso price increases in Argentina [S11]. In Q1 2022 the region lost 0.35 million net memberships, and the paid-sharing test began in Costa Rica, Peru and Chile [S10]. Brazilian survey evidence aligns with the company account: Opinion Box found 70% of video-streaming consumers had cancelled a subscription because the price rose and 85% spent up to BRL100 per month [S25]. Vindi and Opinion Box found 82% held at least one video-streaming service, while among cancellers poor value (45% for Netflix) and \u201ctoo expensive for my finances\u201d (38%) dominated [S26]. <b>Confidence: HIGH</b> that price is a material LATAM churn trigger; <b>LOW</b> on exact churn rates, which the company does not disclose regionally.")
PB()

# ------------------------------------------------------------------ PAGE 12: ME & SSA
H("3.8 Regional findings: Middle East and Sub-Saharan Africa")
S("3.8.1 Middle East")
P("The Middle East combines low stated budget pressure with high unused-subscription drift. YouGov's 18-market 2022 survey found the UAE least likely of all markets to cut streaming if budgets tightened (25%), yet 33% of UAE cancellers said they had watched everything they wanted, above the 25% global figure [S29]. YouGov's 2024 17-market study found the UAE had the highest share of consumers with three unused active subscriptions (18%) [S28]. A 2023 YouGov UAE infographic reported 21% of consumers likely to stream video much more that year and covered reasons for cancelling video subscriptions, based on 1,081 adults fielded in August 2022 [S27]. Strategy& projected MENA OTT subscribers reaching 21 million by 2028 with OTT subscription revenue growing 5.1% annually, and Saudi Arabia plus the UAE rising from 64% to 66% of regional media revenue [S30]. Netflix said in Q3 2024 that it had raised prices in several EMEA countries [S12]. <b>Confidence: MODERATE</b>: survey coverage is good but sample sizes for the UAE are small and no regional churn series is public.")
S("3.8.2 Sub-Saharan Africa")
P("African evidence is dominated by one listed operator and one connectivity report. MultiChoice's active subscriber base fell 9% year on year to 15.685 million in FY24, split 8.1 million households in Rest of Africa and 7.6 million in South Africa [S31]. Market-level declines were severe: Nigeria -18%, Zambia -20%, Kenya -12% and Angola -10% [S31]. The group applied average price increases of 5.6% in South Africa and 27% in local currencies across Rest of Africa [S31]; in FY25 the linear base fell a further 8% to 14.5 million with price increases of 5.7% and 31% respectively [S32]. Management explicitly cited customers unable to pay consistently and unreliable power as causes [S31]. Showmax, the streaming platform, grew paying subscribers 16% after relaunch in FY24 and 44% in FY25 [S31, S32]. GSMA reported 27% mobile internet penetration at end-2023 and a 60% usage gap, the highest globally, constraining the addressable paying base [S33]. Kantar's TGI data put Nigeria at 77% willingness to accept ads for cheaper VOD [S17]. <b>Confidence: HIGH</b> for subscriber direction from audited company reporting; <b>LOW</b> for consumer-survey churn drivers in the region.")
S("3.8.3 Cross-region synthesis")
P("The same trigger has different mechanics. In North America and the UK, price rises hit households already holding four to six services [S01, S18]. In LATAM and parts of Africa, inflation and currency moves force repeated nominal price increases with weaker ability to absorb them [S11, S31]. In South-East Asia and the Middle East, light stacks and forgotten subscriptions matter more than heavy stacking [S20, S28]. Any single global retention playbook will therefore mis-target at least two of the six geographies.")
PB()

# ------------------------------------------------------------------ PAGE 13: implications PM
H("4. Implications")
S("4.1 Three actions for a platform product manager")
tbl([["Action", "Rationale in evidence", "Implementation", "Guardrail"],
     ["1. Price-change checkpoint: show a personalised value summary and offer pause/downgrade before the increase lands", "60% US cancellation intent after USD5 [S01]; 70% Brazil had cancelled after a rise [S25]; LATAM net adds -0.1m [S12]", "Trigger at renewal minus 14 days; present usage, next-best ad tier and a pause option", "Measure cancellation per exposed account, not global churn"],
     ["2. Anti-drift usage loop: alert after 14 and 30 days of zero use; auto-suggest a cheaper tier or pause", "17% one and 15% two unused active subscriptions [S28]; 45% Philippines forgotten paid subs [S22]; 40% UK cite low usage [S13]", "In-app and email nudges with one-click tier switch", "Suppress nudges for seasonal services with justified gaps"],
     ["3. Bundle or aggregate the stack: telco/billing integration and a single cancellation surface", "91% Philippines want a single hub [S22]; 48% UK willing to pay for aggregation [S16]; 31% UK cite overload [S13]", "Pilot with one telco partner; expose one bill and one pause control", "Track cannibalisation of standalone ARPU"]],
    [128, 152, 118, 102], font=6.9)
S("4.2 What not to do")
bullets([
 "<b>Do not treat net churn as the retention KPI.</b> Antenna's 2.2-point gross/net gap [S03] and Deloitte's 24% churn-and-return [S01] mean a healthy net figure can conceal repeated cancel\u2013return cycles.",
 "<b>Do not assume an ad tier solves price churn.</b> Ad tiers grew while churn stayed high [S01], and in some markets they express value-seeking rather than loyalty [S17].",
 "<b>Do not copy a US stack narrative into Asia or Africa.</b> 26% of Rakuten's APAC panel had no subscriptions [S20]; GSMA reports a 60% usage gap in Sub-Saharan Africa [S33].",
 "<b>Do not infer causality from cohort differences.</b> The stacking association in section 3.2 is confounded by age, income and content preference.",
])
S("4.3 Measurement plan")
P("A platform PM should instrument four metrics with the same definitions used by the sources: gross monthly cancellations divided by prior-month subscriptions [S03]; net churn after resubscriptions [S03]; six-month cancellation incidence per subscriber [S01]; and zero-usage accounts at 30 days [S28]. Segment each by tenure, age band and stack size at signup. Report intentions separately from observed cancellations, because YouGov's UK intention measure (39%) exceeded its observed twelve-month cancellation measure (31%) by eight points [S13].")
PB()

# ------------------------------------------------------------------ PAGE 14: limitations/decision
H("4.4 Decision brief and evidence quality")
S("Decision")
P("For a hypothetical platform PM the defensible decision is to spend the next retention budget on price-exposure management and anti-drift engagement, not on another generic content-volume push. Price is the best-measured trigger across all six geographies [S01, S25, S29, S12, S20, S31]. Low use and overload are the second cluster, measurable in the UK, US and Philippines [S13, S07, S22]. Content gaps matter but are less consistently quantified, with the clearest signals in the UAE and Netflix's LATAM commentary [S29, S12].")
S("Evidence-quality matrix")
tbl([["Claim", "Quality", "Basis", "What would improve it"],
     ["Price increases raise cancellation", "High", "Stated intent [S01, S08], observed cancellations [S25, S29], net adds [S12]", "Randomised price test with cohort churn"],
     ["Net churn understates turnover", "High", "Two-month Antenna series [S03] plus resubscription rates [S01, S04, S08]", "Public monthly series for non-US markets"],
     ["More subscriptions \u2192 more cancellation", "Moderate (direction only)", "Deloitte cohort comparison [S01, S02]; heavy-stack pruning [S05]", "Individual-level matched stack and monthly churn"],
     ["Ad tiers retain price-sensitive users", "Low to moderate", "Adoption rising [S01], preference high [S16, S17], churn still high [S01]", "Cohort retention by tier choice"],
     ["Younger adults are most fatigue-prone", "Moderate", "US [S01, S02, S07] and UK [S13] age cuts", "Age-stratified billing data outside US/UK"],
     ["Africa churn is affordability-driven", "Moderate", "MultiChoice subscriber and price series [S31, S32]; GSMA usage gap [S33]", "Consumer survey with stated reasons"]],
    [150, 90, 155, 105], font=6.9)
S("Full limitations")
bullets([
 "Search was limited to public web sources; peer-reviewed literature on subscription fatigue was not systematically indexed here.",
 "Survey question wording differs across providers: \u201ccancelled in six months\u201d, \u201ccancelled in twelve months\u201d and \u201clikely to cancel\u201d are not interchangeable.",
 "Earnings letters give net additions, not cancellations; attribution to price is management's explanation, not a controlled estimate.",
 "Several sources are vendor publications with commercial interests; methodology notes were transcribed where available [S03, S20, S22].",
 "The 2025 Rakuten PDF and the 2023 e-Conomy dashboard are cited for the editions named; dashboards may be updated by their publishers after publication.",
 "No source was accessed with credentials; no personal or account data were used; nothing was submitted to Bountix.",
])
S("Reproduction")
P("Run <font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_%s.py</font>. It regenerates the PDF, executive summary, CSV appendix and verification output." % BID, NOTE)
PB()

# ------------------------------------------------------------------ PAGE 15 & 16: references + appendix
for start in range(0, len(SR), 17):
    H("5. References (%d\u2013%d)" % (start + 1, min(start + 17, len(SR))))
    chunk = SR[start:start + 17]
    for s in chunk:
        P("<b>[%s]</b> %s (%d). <i>%s</i>. %s. URL: <font face='Courier' size='6.6'>%s</font>" %
          (s["id"], s["org"], s["year"], s["title"], s["kind"], s["url"]), SMALL)
        SP(2.4)
    if start == 0:
        S("Appendix A. Analyst arithmetic and assumptions")
        tbl([["Item", "Value", "Arithmetic / basis"],
             ["Resubscriber share of gross adds", "33.7% \u2248 34%", "57m / 169m [S03]"],
             ["Modelled monthly cancellation slope", "+0.5pp per service", "ANALYST ASSUMPTION; not a published estimate"],
             ["Model anchor", "5.3% at 4 services", "Antenna September 2024 [S03] + Deloitte average stack [S01]"],
             ["APAC 4+ residual", "17%", "100 - 26 - 20 - 32 - 5 [S20]; analyst arithmetic"],
             ["UK intention minus observed cancellation", "+8 points", "39% - 31% [S13]; different question windows"],
             ["Gross minus net monthly churn", "2.2 points", "5.3% - 3.1% [S03]"]],
            [140, 100, 260], font=6.9)
    PB()

# ------------------------------------------------------------------ build main PDF
def decorate(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A"))
    canv.setLineWidth(0.6)
    canv.line(45, A4[1] - 38, A4[0] - 45, A4[1] - 38)
    canv.setFont("Helvetica", 7)
    canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45, A4[1] - 33, "Subscription fatigue and churn across global streaming platforms, 2022-2025")
    canv.drawRightString(A4[0] - 45, A4[1] - 33, BID)
    canv.line(45, 32, A4[0] - 45, 32)
    canv.drawString(45, 22, "Public named sources only - estimates labelled - no Bountix submission")
    canv.drawRightString(A4[0] - 45, 22, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="Subscription fatigue and churn across global streaming platforms 2022-2025",
                      author="Bountix data insight report")
frame = Frame(45, 42, A4[0] - 90, A4[1] - 94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])
doc.build(story)
print("WROTE", PDF)

# ------------------------------------------------------------------ CSV appendix
HEAD = ["row_type", "record_id", "region", "geography", "platform", "metric",
        "value", "unit", "period", "source_id", "source_name", "source_year",
        "source_url", "note"]
with open(CSVF, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(HEAD)
    for r in DATA:
        rid, reg, geo, plat, metric, val, unit, period, sid, note = r
        s = SMAP[sid]
        w.writerow(["DATA", rid, reg, geo, plat, metric, val, unit, period, sid,
                    s["org"] + " - " + s["title"].replace("&amp;", "&"), s["year"], s["url"], note])
    for s in SR:
        w.writerow(["SOURCE", s["id"], s["region"], "", "", s["title"], "", "", s["year"],
                    s["id"], s["org"], s["year"], s["url"], s["kind"] + " - named public source"])
print("WROTE", CSVF, "ROWS", len(DATA) + len(SR))

# ------------------------------------------------------------------ one-page executive summary PDF
exdoc = BaseDocTemplate(EXEC, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                        title="Executive summary: subscription fatigue and churn", author="Bountix data insight report")
exframe = Frame(45, 42, A4[0] - 90, A4[1] - 94, id="main")
exdoc.addPageTemplates([PageTemplate(id="all", frames=[exframe], onPage=decorate)])
estory = []
def EP(t, st=BODY): estory.append(Paragraph(t, st))
EP("EXECUTIVE SUMMARY", TITLE)
EP("Subscription fatigue and churn across global streaming platforms, 2022\u20132025", H2)
SP(6)
EP("<b>Evidence.</b> 33 named public sources; six geographies; at least three survey or earnings sources per geography. Companion CSV: bountix_%s_data_appendix.csv. Main report: bountix_%s.pdf." % (BID, BID), SMALL)
SP(8)
EP("Key findings", H2)
EP("1. Churn is cyclical, not one-way. US six-month SVOD cancellation is 39% and churn-and-return 24% [S01]; Antenna measured 5.3% gross versus 3.1% net monthly churn in September 2024 [S03].", BODY)
EP("2. Stacking co-moves with cancellation. US households average four paid SVOD services [S01]; Gen Z and millennials average five with churn above 50% [S02]. The size of the association is not identified by public data.", BODY)
EP("3. Price is the best-measured trigger. 60% of US consumers would cancel after a USD5 rise [S01]; 70% of Brazilian streaming consumers had cancelled after a price rise [S25]; Netflix attributed Q3 2024 LATAM net losses partly to price [S12].", BODY)
EP("4. Overload and low use are separate drivers. UK cancellers cite low usage (40%) and overload (31%) [S13]; 85% of Filipino subscribers say there are too many services [S22].", BODY)
SP(6)
EP("Three actions for a hypothetical platform PM", H2)
ex_tbl = Table([
    [Paragraph("<b>Action</b>", TH), Paragraph("<b>First metric</b>", TH), Paragraph("<b>Evidence</b>", TH)],
    [Paragraph("Price-change checkpoint with pause / downgrade", TC), Paragraph("Cancellation per exposed account", TC), Paragraph("[S01, S12, S25]", TC)],
    [Paragraph("Zero-usage reminder loop at 14/30 days", TC), Paragraph("30-day zero-use accounts", TC), Paragraph("[S13, S28, S22]", TC)],
    [Paragraph("Telco / bundle aggregation pilot", TC), Paragraph("Save-rate on cancel intent", TC), Paragraph("[S16, S22]", TC)],
], colWidths=[195, 150, 115])
ex_tbl.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B9C7D0")),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17607A")),
                            ("VALIGN", (0, 0), (-1, -1), "TOP")]))
estory.append(ex_tbl)
SP(8)
EP("<b>Caution.</b> Survey intentions are not observed cancellations; earnings letters report net additions, not churn; the stacking slope in the main report is an explicitly labelled analyst assumption.", NOTE)
exdoc.build(estory)
print("WROTE", EXEC)

# ------------------------------------------------------------------ verification
from pypdf import PdfReader
r = PdfReader(PDF)
n = len(r.pages)
text = "\n".join((p.extract_text() or "") for p in r.pages)
required = ["Introduction", "Methodology", "Findings", "Implications", "References",
            "Churn-Driver Taxonomy", "Antenna", "Deloitte", "MultiChoice", "Rakuten"]
missing = [k for k in required if k.lower() not in text.lower()]
assert 12 <= n <= 18, "Page count outside 12-18: %d" % n
assert not missing, "Missing key sections: %s" % missing
assert os.path.getsize(CSVF) > 1000
er = PdfReader(EXEC)
assert len(er.pages) == 1, "Executive summary is not one page"
print("VERIFICATION PASS: main_pdf_pages=%d, exec_pages=%d, csv_bytes=%d, sources=%d, data_rows=%d, required_sections=OK" %
      (n, len(er.pages), os.path.getsize(CSVF), len(SR), len(DATA)))
