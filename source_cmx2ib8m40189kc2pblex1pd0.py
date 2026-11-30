#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: global pet-care subscription box industry report.

Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ib8m40189kc2pblex1pd0.py
Outputs PDF + two companion CSVs. Public sources only; no network calls at build time.
"""
import csv, os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, String
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2ib8m40189kc2pblex1pd0"
PDF = os.path.join(OUT, "bountix_%s.pdf" % BID)
OPCSV = os.path.join(OUT, "bountix_%s_operator_matrix.csv" % BID)
PRCSV = os.path.join(OUT, "bountix_%s_pricing_benchmark.csv" % BID)

# ---------------------------------------------------------------- sources
# Numbered references are hand-curated from public pages retrieved 30 Nov 2026.
# [13] and [14] are post-window (2026) platform benchmarks, labelled as such.
REFS = [
 (1, "Growth Market Reports (2025). Pet Subscription Box Market Research Report 2033. 2024 size USD 1.92 bn; 2033 USD 5.68 bn; 12.8% CAGR; North America 48% share.",
  "https://growthmarketreports.com/report/pet-subscription-box-market"),
 (2, "Market.us (2024). Pet Subscription Box Market, Report ID 106830. 2023 size USD 783.2 mn; 2033 USD 2,778.6 mn; 13.5% CAGR; North America 35% / USD 274.12 mn in 2023.",
  "https://market.us/report/pet-subscription-box-market/"),
 (3, "HTF Market Intelligence (2025). Global Pet Subscription Boxes Market Opportunities & Growth Trend to 2033. 2024 USD 0.78 bn; 2033 USD 2.7 bn; 13.5% CAGR; APAC identified as high-growth region.",
  "https://www.htfmarketintelligence.com/report/global-pet-subscription-boxes-market"),
 (4, "Insight Ace Analytic (2025). Pet Subscription Box Market Top Competitors Analysis Report 2025. 2024 USD 811.7 mn; 2034 USD 4,249.4 mn; 18.5% CAGR.",
  "https://www.insightaceanalytic.com/report/pet-subscription-box-market/3154"),
 (5, "Internet Retailing (2025). 'Butternut Box and the rise of premium pet subscriptions.' Funding >GBP 280 mn; 17% of UK dog owners and 13% of cat owners use food/care subscriptions; Pets at Home 1.6 mn care plans, +8% YoY; global market USD 823.5 mn in 2024.",
  "https://internetretailing.net/butternut-box-and-the-rise-of-premium-pet-subscriptions/"),
 (6, "BARK, Inc. (2025). Form 10-K, fiscal year ended 31 March 2025, SEC. Revenue USD 484.182 mn; DTC 85.9%; 13.210 mn orders; AOV USD 31.04; DTC gross margin 66.1%; 1/3/6/12-month plans.",
  "https://www.sec.gov/Archives/edgar/data/1819574/000181957425000024/bark-20250331.htm"),
 (7, "BARK, Inc. (2026). Form 10-Q, quarter ended 30 September 2026, SEC. Subscriber retention 94% (Q2 FY2026) vs 92% (Q2 FY2025); six-month 93% vs 92%. POST-WINDOW benchmark.",
  "https://www.sec.gov/Archives/edgar/data/0001819574/000162828026071128/bark-20260930.htm"),
 (8, "Pets at Home Group Plc (2025). Annual Report and Accounts 2025. 8.2 mn active Pets Club members (+5%); subscriptions 13.0% of consumer revenue (+30%); Easy Repeat +35%.",
  "https://www.petsathomeplc.com/annual-report-2025/"),
 (9, "PYMNTS / sticky.io (April 2023). 'Cost Drives 56% of All Retail Subscription Cancellations.' Census-balanced n=2,242 US retail subscribers; 56% cite cost; 62% cite free shipping as primary reason; 41% would cancel if removed.",
  "https://www.pymnts.com/subscriptions/2023/cost-drives-56percent-of-all-retail-subscription-cancellations/"),
 (10, "PYMNTS / sticky.io (July 2023). '42% of Retail Subscribers May Bail if Merchants Ditch Free Shipping.' n>2,000; 42% free-shipping removal; ~1/3 pause/skip; 30% recurring-charge misinformation; 32% renewal without approval.",
  "https://www.pymnts.com/subscriptions/2023/42-percent-consumers-may-cancel-subscriptions-if-free-shipping-is-discontinued/"),
 (11, "McKinsey & Company (2018). Chen, Fenyo, Yang & Zhang, 'Thinking inside the subscription box.' n=5,093 US consumers; ~40% had cancelled an e-commerce subscription; >1/3 within 3 months, >1/2 within 6; 45% of replenishment subscribers >=1 year.",
  "https://www.mckinsey.com/~/media/McKinsey/Industries/Technology%20Media%20and%20Telecommunications/High%20Tech/Our%20Insights/Thinking%20inside%20the%20subscription%20box%20New%20research%20on%20ecommerce%20consumers/Thinking-inside-the-subscription-box-New-research-on-ecommerce-consumers.ashx"),
 (12, "Banerji, Gupta & Ketron (2024). 'Navigating consumption streams: Toward a utilitarian-hedonic perspective on subscription box customer journeys.' Journal of Consumer Behaviour, DOI 10.1002/cb.2369. n=26 interviews; egression themes include expectation mismatch, waning excitement, product accumulation, marketplace alternatives.",
  "https://open.clemson.edu/cgi/viewcontent.cgi?article=1001&context=marketing_pubs"),
 (13, "Recharge (2026). 'Subscription churn is front-loaded: the first reorder matters more than acquisition.' 20,000+ brands; 61% of voluntary cancels at first two renewals; pets 27.8% cycles 2-3 vs 6.5% cycle 6+. POST-WINDOW benchmark.",
  "https://getrecharge.com/blog/subscription-churn-front-loaded-first-reorder/"),
 (14, "Recharge (2026). 'There's a fresh wave of pet-food M&A...' Pet food/supplement subscribers place 5.4 orders/year vs durables 3.7; pet renewal ~76%; cats ~17% churn, dogs ~14%. POST-WINDOW benchmark.",
  "https://getrecharge.com/blog/pet-food-ma-subscription-data/"),
 (15, "BARK (official). BarkBox / Super Chewer / Combo / Treats Only, from USD 24 per month with free shipping; 1-, 6-, 12-month plans.",
  "https://bark.co/"),
 (16, "The Farmer's Dog (official). FAQ: plans start at about USD 2/day, free shipping; deliveries range from 1 week to 2 months of food.",
  "https://www.thefarmersdog.com/faq"),
 (17, "Butternut Box (official). Help Centre: FSC-certified recyclable boxes; LDPE soft-plastic ice packs; PE/PA meal pouches not yet recyclable.",
  "https://help.butternutbox.com/en/articles/10559777-our-packaging"),
 (18, "European Union (2025). Regulation (EU) 2025/40 on packaging and packaging waste: recyclability requirement from 2030, 70% packaging-waste recycling target by 2030.",
  "https://eur-lex.europa.eu/EN/legal-content/summary/packaging-and-packaging-waste-from-2026.html?fromSummary=19"),
 (19, "meowbox (official). Cat box: 5+ toys/treats; USD 27.95 listed; plans from USD 25.95/month; monthly or every-other-month; skip/cancel anytime; ships to US and Canada.",
  "https://www.meowbox.com/"),
 (20, "Chewy (official). Goody Box product page: curated bundle sold on demand, not a monthly subscription; listed USD 24.99 vs USD 36.41 list price.",
  "https://www.chewy.com/goody-box-brunch-dog-toys-treats/dp/285447"),
 (21, "Pawpfect (official, Australia). Monthly dog box AUD 59: 2 treats, 2 toys, 1 customisable grooming item; Australian-made treats.",
  "https://www.pawpfect.com/"),
 (22, "Japaw Box (official, Japan-origin premium treats). USD 39.50 monthly, USD 37.50 per month on 3-month plan, USD 35.50 on 6-month plan; six Japanese treats per month.",
  "https://japawbox.com/"),
 (23, "Purely Pets (2022). UK dog subscription box comparison: WufWuf from GBP 18.90; Postman Pooch GBP 14-25; Woofbox GBP 24.50; PawPost from GBP 9.95; Bearkind GBP 32.99.",
  "https://www.purelypetsinsurance.co.uk/blogs/the-10-best-dog-subscription-boxes-to-treat-your-dog-with/"),
 (24, "LoveSub (undated, accessed 2026). UK pet subscription comparison: 14 boxes; Butternut Box from GBP 1.56/day; Tails.com from GBP 9.75/delivery; WufWuf GBP 32.90/month; Postman Pooch GBP 24.95/month.",
  "https://lovesub.co.uk/pet-subscription-boxes/"),
 (25, "Happy Bubbles (official, Australia). Paw Box: AUD 39.95 small / AUD 59.95 large; Aussie-made treats; free shipping; monthly, cancel anytime.",
  "https://www.happybubbles.com.au/paw-box"),
]

# ---------------------------------------------------------------- data
OPERATORS = [
 # name, region, country, format, price, personalisation, pause/loyalty, sustainability, refs
 ("BarkBox / Super Chewer", "North America", "United States", "Curated dog toy+treat box", "From USD 24/mo; 1/3/6/12-mo plans", "Dog profile, size, theme, add-to-box", "Plan length, themed drops, add-ons", "Not stated in sources reviewed", "6;15"),
 ("The Farmer's Dog", "North America", "United States", "Personalised fresh-food replenishment", "From about USD 2/day; free shipping", "Weight, age, activity, recipe; portion plans", "Schedule 1 week-2 months; adjust/cancel", "Not stated in sources reviewed", "16"),
 ("Chewy Goody Box", "North America", "United States", "On-demand curated bundle", "USD 24.99 listed; not a subscription", "Pet expert curation; themed boxes", "No recurring commitment", "Not stated in sources reviewed", "20"),
 ("meowbox", "North America", "Canada / United States", "Cat toy+treat curation", "USD 27.95; plans from USD 25.95/mo", "Cat names, birthday, no-treat option", "Monthly or bi-monthly; skip/cancel anytime", "Cardboard box; no explicit claim", "19"),
 ("Pet Treater", "North America", "United States", "Monthly dog/cat box", "Price not verified in retained sources", "Themed toys/treats", "Not verified", "Not verified", "3"),
 ("Butternut Box", "Europe", "United Kingdom / EU", "Fresh-food subscription", "From GBP 1.56/day (comparison site)", "Tailored meal plan by dog profile", "Flexible delivery; Marro cat brand", "FSC boxes; LDPE; pouches not recyclable", "5;17;24"),
 ("Tails.com", "Europe", "United Kingdom", "Tailored dry-food subscription", "From GBP 9.75/delivery (comparison site)", "Tailored nutrition by dog profile", "Delivery-frequency choice", "Not stated in sources reviewed", "5;24"),
 ("WufWuf", "Europe", "United Kingdom", "Themed dog toy/treat box", "GBP 18.90-32.90/mo (two sources)", "Monthly theme; 5 items", "Monthly plan", "Not stated in sources reviewed", "23;24"),
 ("Postman Pooch", "Europe", "United Kingdom", "Tiered dog box", "GBP 14-25/mo (Basic to Standard)", "Puppy/adult/chewer tiers", "Monthly plans", "Not stated in sources reviewed", "23;24"),
 ("Pets at Home Easy Repeat", "Europe", "United Kingdom", "Replenishment + care plans", "Price varies by SKU; not verified", "8.2m Pets Club member base", "Care plans; Easy Repeat +35% YoY", "Retailer-level schemes not verified", "8"),
 ("Pawpfect", "APAC", "Australia", "Customisable dog box", "AUD 59/mo", "Choose grooming item; dog profile", "Monthly; cancel policy not verified", "Eco-friendly grooming item claim", "21"),
 ("Happy Bubbles Paw Box", "APAC", "Australia", "Surprise dog box", "AUD 39.95 / 59.95 per box", "Two box sizes", "Monthly; cancel anytime", "Not stated in sources reviewed", "25"),
 ("Japaw Box", "APAC", "Japan-origin / international", "Japanese dog-treat subscription", "USD 39.50/mo; 3/6-mo discounts", "Six monthly treats", "3- and 6-month plans", "Not stated in sources reviewed", "22"),
]

PRICING = [
 ("Flat monthly curation", "Fixed monthly fee, similar contents", "BarkBox from USD 24/mo; meowbox USD 27.95; WufWuf GBP 18.90-32.90", "Budget certainty; surprise value", "Fit mismatch; stockpiling", "15;19;23;24"),
 ("Tiered / term commitment", "Price falls with longer prepaid term", "BarkBox 1/3/6/12 mo; Japaw USD 39.50-35.50/mo; Happy Bubbles AUD 39.95/59.95 sizes", "Lower churn at renewal; cash upfront", "Anniversary friction; less flexibility", "6;15;22;25"),
 ("Personalised replenishment", "Price by pet weight, calories, recipe", "The Farmer's Dog from USD 2/day; Butternut from GBP 1.56/day; Tails from GBP 9.75/delivery", "High reorder frequency; habit", "Price rises with dog size; delivery planning", "16;24;14"),
 ("Pay-per-item / on demand", "No recurring charge", "Chewy Goody Box USD 24.99; Happy Bubbles single box", "No commitment; low cancellation risk", "No recurring LTV", "20;25"),
 ("Membership / access", "Subscription unlocks plans or perks", "Pets at Home Easy Repeat and Care Plans", "Cross-sell into services", "Participation still low: c3% of Pets Club", "8"),
]

MARKET = [
 ("Growth Market Reports", 2025, 1.92, 5.68, 12.8, "48% North America (2024)", 1),
 ("Market.us", 2024, 0.7832, 2.7786, 13.5, "35% North America, USD 274.12 mn (2023)", 2),
 ("HTF Market Intelligence", 2025, 0.78, 2.7, 13.5, "APAC flagged high-growth", 3),
 ("Insight Ace Analytic", 2025, 0.8117, 4.2494, 18.5, "Regional split not in retained extract", 4),
 ("Internet Retailing (citing market research)", 2025, 0.8235, 1.67, 15.0, "CAGR stated as 'over 15%' to 2030", 5),
]

# ---------------------------------------------------------------- styles
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=12, leading=16.5, spaceAfter=7)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=colors.HexColor("#123047"), spaceAfter=10)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=colors.HexColor("#17607A"), spaceBefore=10, spaceAfter=6)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=24, leading=29, textColor=colors.HexColor("#123047"))
SUB = ParagraphStyle("sub", parent=H2, fontSize=14, leading=19)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=9.5, leading=13, textColor=colors.HexColor("#3C4A55"))
TC = ParagraphStyle("tc", parent=BODY, fontSize=9.2, leading=11.6, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=13, bulletIndent=2, spaceAfter=6)
CAP = ParagraphStyle("cap", parent=SMALL, fontSize=9, leading=12)

story = []
def P(t, s=BODY): story.append(Paragraph(t, s))
def H(t): P(t, H1)
def S(t): P(t, H2)
def B(items):
    for it in items: story.append(Paragraph(it, BUL, bulletText="•"))
def SP(h=6): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())

def tbl(data, widths, font=9.2, header=True, first_col_bold=False):
    body=[]
    for i,row in enumerate(data):
        rr=[]
        for j,cell in enumerate(row):
            st = TH if (header and i==0) else ParagraphStyle("c%d%d"%(i,j), parent=TC, fontSize=font, leading=font*1.26)
            txt = str(cell)
            if first_col_bold and i>0 and j==0: txt = "<b>"+txt+"</b>"
            rr.append(Paragraph(txt, st))
        body.append(rr)
    t=Table(body, colWidths=widths, repeatRows=1 if header else 0)
    cmds=[("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#B9C7D0")),
          ("VALIGN",(0,0),(-1,-1),"TOP"),
          ("LEFTPADDING",(0,0),(-1,-1),3.5),("RIGHTPADDING",(0,0),(-1,-1),3.5),
          ("TOPPADDING",(0,0),(-1,-1),2.8),("BOTTOMPADDING",(0,0),(-1,-1),2.8)]
    if header:
        cmds.append(("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17607A")))
        for i in range(2,len(data),2): cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F2F6F8")))
    else:
        for i in range(1,len(data),2): cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F2F6F8")))
    t.setStyle(TableStyle(cmds)); story.append(t)

def cite(nums): return " [%s]" % nums

# ---------------------------------------------------------------- page 1
SP(44)
P("GLOBAL PET-CARE SUBSCRIPTION BOX MARKET", TITLE)
SP(8)
P("Consumer retention drivers and churn patterns, 2023-2025", SUB)
SP(20)
tbl([["Field","Value"],
 ["Bounty reference", BID],
 ["Report date", "30 November 2026"],
 ["Study window", "1 January 2023 - 31 December 2025; two 2026 platform benchmarks labelled post-window"],
 ["Geographic scope", "North America, Europe and APAC; China excluded from operator set"],
 ["Operator coverage", "%d named operators across 3 regions" % len(OPERATORS)],
 ["Evidence base", "%d numbered public sources; operator filings, operator pages, trade press, market research, academic study" % len(REFS)],
 ["Typography", "12-pt body text; numbered headings; tables set at 9.2 pt for fit"],
 ["Companion files", "operator_matrix.csv; pricing_benchmark.csv"],
 ["Generator", "source_%s.py (reportlab platypus)" % BID],
 ["Verification", "pypdf page count and extracted-text checks"],
 ["Scope compliance", "No Bountix submission; no API keys or credentials; no funds; no social posting"],
 ], [130,370], font=9.5)
SP(16)
P("<b>Bottom line.</b> The market is growing quickly but its published size is unusually contested: 2024 estimates range from USD 0.78 bn to USD 1.92 bn across five named research sources. Retention economics favour consumables and flexible plans; churn concentrates at the first two renewals and is driven by price, fit mismatch, shipping expectations and product accumulation. A new entrant should not launch a broad toy box first." , BODY)
PB()

# ---------------------------------------------------------------- page 2
H("1. Executive summary")
P("Five key findings follow. Every quantitative claim is attributed; analyst calculations are labelled.")
S("Finding 1 - Market size is real but not settled")
P("Five named research publishers put the 2024 global market between USD 0.78 bn and USD 1.92 bn, with 2033 forecasts from USD 1.67 bn (2030) to USD 5.68 bn and stated CAGRs of 12.8-18.5% [1-5]. Analyst working range: USD 0.78-1.92 bn for 2024; midpoint USD 1.35 bn (analyst arithmetic, not a source estimate). The spread is large enough that any single point estimate should be treated as a vendor forecast, not a fact.")
S("Finding 2 - Consumables outperform curation on repeat cadence")
P("Recharge's post-window platform data show pet food and supplement subscribers placing about 5.4 orders a year versus 3.7 for durable pet products, roughly 45% more repeat orders [14]. McKinsey's earlier US survey found 45% of replenishment subscribers had subscribed for at least a year, about ten points above curation or access services [11]. The implication is structural: a food-led core is easier to retain than a toy-led surprise box.")
S("Finding 3 - Churn is front-loaded")
P("In Recharge's post-window data, about 61% of voluntary cancellations occur at the first two renewals; the pet category shows 27.8% active churn at cycles 2-3 versus 6.5% at cycle 6+ [13]. McKinsey found more than one-third of cancellations within three months and more than half within six [11]. A 2024 qualitative study of 26 box subscribers traced exits to expectation mismatch, waning excitement, accumulating products and marketplace alternatives [12].")
S("Finding 4 - Price and shipping policy dominate stated cancellation reasons")
P("PYMNTS/sticky.io surveyed 2,242 US retail subscribers in early 2023: 56% cited cost as a cancellation reason, 62% named free shipping as their primary reason for using a service, and 41% would cancel if free shipping ended [9]. A second 2023 survey (n>2,000) put free-shipping removal at 42% and inability to pause or skip at about one-third [10]. These are cross-category figures, not pet-specific; they are used as directional benchmarks and labelled as such.")
S("Finding 5 - Sustainability claims are asymmetric")
P("Butternut Box discloses that its cardboard boxes and LDPE ice packs are recyclable while its PE/PA meal pouches are not yet recyclable [17]. EU Regulation 2025/40 requires packaging recyclability from 2030 and a 70% packaging-waste recycling target by 2030 [18]. Coupled with HTF Market Intelligence's identification of APAC as a high-growth region [3], packaging credibility is a market-entry variable, not a marketing afterthought.")
PB()

# ---------------------------------------------------------------- page 3
H("2. Scope, method and evidence quality")
S("2.1 Research question")
P("How do pet-care subscription providers in North America, Europe and APAC (excluding China) retain customers, which churn triggers are best supported by public evidence, and how do pricing and packaging strategies compare? The period is 2023-2025. Two Recharge datasets dated 2026 and one BARK filing dated 2026 are retained as explicitly labelled post-window benchmarks because they quantify renewal-cycle behaviour that 2023-2025 sources describe only qualitatively.")
S("2.2 Inclusion rules")
B(["Operator evidence: named provider, public operator page, regulator filing, annual report or named trade publication.",
   "Quantitative claims: attributed to a named publisher with a resolvable URL in Section 16.",
   "Estimates: every analyst-derived number marked 'analyst estimate' or 'analyst arithmetic' with its inputs shown.",
   "China: excluded from the operator matrix. Some market-research reports define APAC to include China; only their non-China figures are used.",
   "No submission, no credential use, no personal accounts, no API calls to Bountix, no social posting, no funds spent."])
S("2.3 Evidence hierarchy (analyst-defined)")
tbl([["Tier","What it is","How used in this report"],
 ["A - primary operator/regulator", "SEC filings, annual reports, official pricing and packaging pages [6-8,15-17,19-22,25]", "Facts about operators; no inference beyond the page"],
 ["B - named survey / research publisher", "PYMNTS, McKinsey, Recharge, market-research firms [1-5,9-14]", "Benchmarks; methodology and date stated at first use"],
 ["C - academic qualitative study", "Banerji et al. 2024, n=26 interviews [12]", "Mechanism and language for churn themes; not a prevalence estimate"],
 ["D - analyst interpretation", "Derived ranges, midpoints, comparisons", "Always labelled; never presented as sourced fact"]], [105,205,190], font=9.2)
S("2.4 Known limitations")
P("Vendor market reports do not publish sampling frames or reconciliation methods; their estimates are not comparable like-for-like. Operator prices change by market and promotion. The PYMNTS and McKinsey surveys are US retail-subscription studies, not pet-only studies. Recharge data are platform data, not a census of the industry. Public company disclosure between 2023 and 2025 does not include a clean cohort retention series at operator level.")
PB()

# ---------------------------------------------------------------- page 4
H("3. Market sizing and growth estimates")
P("Table 1. Published estimates as retrieved. 'Base' is the publisher's stated current-year size; 'Forecast' is the publisher's stated target year and value. No harmonisation has been applied.")
tbl([["Publisher","Published","Base year / size (USD bn)","Forecast","CAGR stated","Regional note","Ref"]] +
    [[r[0], r[1], "%d / %.4f"%(r[1],r[2]), "%.4f bn"%(r[3]), "%.1f%%"%r[4], r[5], "[%d]"%r[6]] for r in MARKET],
    [95,45,75,60,50,125,50], font=8.9)
SP(8)
P("<b>Analyst working range.</b> Low USD 0.78 bn, high USD 1.92 bn, midpoint USD 1.35 bn (analyst arithmetic: (0.78+1.92)/2). The midpoint is a presentation device only; it is not a source estimate and should not be quoted as market data. A defensible planning statement is: 'the 2024 global segment was estimated by named publishers at between roughly USD 0.8 bn and USD 1.9 bn, with double-digit forecast growth' [1-5].")
S("3.1 Growth drivers named by sources")
B(["Pet humanisation and demand for premium, personalised products [1,2,5].",
  "Convenience and recurring-delivery habit formation [1,3,11].",
  "Retailer scale: Pets at Home reported subscriptions at 13.0% of consumer revenue, up 30%, and 8.2 mn active Pets Club members [8].",
  "UK adoption: 17% of dog owners and 13% of cat owners use food/care subscriptions [5].",
  "APAC identified as high-growth by HTF Market Intelligence [3]."])
S("3.2 What the estimates do not tell us")
P("None of the five sources publishes a paid-subscriber count, an operator-level churn series or a consistent definition of 'box'. Some include fresh-food delivery; others emphasise toys and treats. This report therefore separates market-size claims from retention claims and never converts one into the other.")
PB()

# ---------------------------------------------------------------- page 5
H("4. Regional structure (China excluded)")
def bar_chart():
    d=Drawing(500,180)
    d.add(String(0,164,"Published 2024 market-size estimates (USD bn) - source-dependent, not harmonised", fontName="Helvetica-Bold", fontSize=9, fillColor=colors.HexColor("#123047")))
    bc=VerticalBarChart(); bc.x=35; bc.y=25; bc.width=445; bc.height=120
    bc.data=[[0.7832,0.78,0.8117,0.8235,1.92]]
    bc.categoryAxis.categoryNames=["Market.us","HTFMI","Insight Ace","InternetRet.","Growth MR"]
    bc.categoryAxis.labels.fontSize=7.6; bc.categoryAxis.labels.dy=-6
    bc.valueAxis.valueMin=0; bc.valueAxis.valueMax=2.2; bc.valueAxis.valueStep=0.4
    bc.bars[0].fillColor=colors.HexColor("#17607A"); bc.barWidth=22
    d.add(bc); story.append(d)
bar_chart()
P("Figure 1. Each bar is a named publisher's own estimate [1-5]. The spread is the finding; no pooled value is claimed.", CAP)
SP(8)
tbl([["Region","Evidence in this report","Operator examples","Interpretation"],
 ["North America", "Market.us: 35% share and USD 274.12 mn in 2023 [2]; Growth Market Reports: 48% share [1]", "BarkBox, The Farmer's Dog, Chewy Goody Box, meowbox, Pet Treater", "Largest disclosed share; also the only listed public-company operator [6]"],
 ["Europe", "Pets at Home: 8.2 mn members; subscriptions 13% of consumer revenue [8]; UK 17%/13% pet-owner adoption [5]", "Butternut Box, Tails.com, WufWuf, Postman Pooch, Pets at Home", "Retailer-led replenishment plus premium DTC fresh food"],
 ["APAC (ex-China)", "HTFMI flags APAC as high-growth [3]; named operators verified in Australia and Japan", "Pawpfect, Happy Bubbles Paw Box, Japaw Box", "Fragmented, curation-led; less public performance data"],
 ], [80,165,150,105], font=9.0)
S("4.1 Reading the regional evidence")
P("North America has the deepest disclosure: BARK's 10-K reports USD 484.182 mn FY2025 revenue, 85.9% direct-to-consumer, 13.210 mn orders and a USD 31.04 average order value [6]. Europe's strongest evidence is retailer scale: Pets at Home reports 13.0% of consumer revenue from subscriptions and 35% growth in Easy Repeat [8]. APAC evidence is mainly operator pricing pages: AUD 59 for Pawpfect [21], AUD 39.95/59.95 for Happy Bubbles [25], and USD 39.50 monthly for Japaw Box [22]. No China-based operator is included.")
PB()

# ---------------------------------------------------------------- page 6
H("5. Operator comparison matrix - North America")
P("Table 2. Five named North American operators. 'Not verified' means no retained public source confirmed the field; it is not a claim that the feature is absent.")
tbl([["Operator","Format","Published price","Personalisation / retention lever","Pause / term","Source"]] +
    [[o[0],o[3],o[4],o[5],o[6],"["+o[8]+"]"] for o in OPERATORS[:5]], [78,80,92,120,85,45], font=9.0)
SP(10)
S("5.1 What the matrix shows")
P("North American operators split into three models. BARK sells themed curation with term-length discounts and add-to-box purchases [6,15]. The Farmer's Dog prices by the animal rather than by the box [16]. Chewy's Goody Box deliberately removes the recurring commitment [20]. That split matters: the first two face renewal decisions; the third does not.")
S("5.2 Public performance anchor")
P("BARK is the only operator in the matrix with audited public financials in the study window: FY2025 revenue fell 1.2% to USD 484.182 mn, DTC revenue fell 4.7% to USD 415.837 mn while commerce rose 27.2% to USD 68.345 mn, and DTC gross margin improved to 66.1% from 63.9% [6]. These figures describe the company, not a single box SKU. A post-window 10-Q reports subscriber retention of 94% in Q2 FY2026 versus 92% in Q2 FY2025, defined as active subscriptions in a month divided by the prior month [7].")
P("<b>Operator-space limit:</b> BARK receives the most body-text attention in this report, roughly one page of narrative plus two matrix rows, because it is the only operator with audited disclosure. No operator exceeds two pages of body text.", SMALL)
PB()

# ---------------------------------------------------------------- page 7
H("6. Operator comparison matrix - Europe and APAC")
P("Table 3. Eight named operators across Europe and APAC (excluding China). Prices are as displayed on the cited page at retrieval; promotions and local taxes may differ.")
tbl([["Operator","Region","Format","Published price","Retention lever","Sustainability claim","Source"]] +
    [[o[0],o[1],o[3],o[4],o[5] or o[6],o[7],"["+o[8]+"]"] for o in OPERATORS[5:]],
    [75,48,72,90,88,90,37], font=8.7)
SP(10)
S("6.1 Europe")
P("European evidence is strongest for food subscriptions. Butternut Box reports FSC-certified recyclable boxes and LDPE soft plastics, while disclosing that its PE/PA pouches are not yet recyclable [17]. Trade reporting records more than GBP 280 mn of funding, expansion across Europe and a 2024 cat-food launch [5]. Tails.com and Pets at Home represent tailored dry food and retailer-led replenishment respectively [8,24]. Toy-and-treat boxes such as WufWuf and Postman Pooch compete on theme and tier rather than on food formulation [23,24].")
S("6.2 APAC (excluding China)")
P("Australian operators publish clear prices and cadence: Pawpfect AUD 59 with a customisable grooming item [21]; Happy Bubbles small AUD 39.95 / large AUD 59.95, monthly with cancellation at any time [25]. Japaw Box prices Japanese treats at USD 39.50 monthly with 3- and 6-month discounts [22]. These pages demonstrate offer design; they do not disclose retention or subscriber counts. The report makes no quantitative retention claim for any APAC operator.")
PB()

# ---------------------------------------------------------------- page 8
H("7. Retention drivers - personalisation and plan design")
S("7.1 Personalisation depth")
P("Personalisation ranges from light (box theme, pet name) to deep (calorie and recipe planning). BARK's 10-K states that customer profile data are used to personalise products and experiences, which the company believes drives stronger retention and lifetime value [6]. The Farmer's Dog prices from the dog's age, weight, activity and recipe choice [16]. Banerji et al. found that continuing subscribers described experiential match - products fitting lifestyle, taste and self-concept - as a central immersion theme; mismatch drove exit [12].")
tbl([["Depth","Typical inputs","Named example","Retention logic","Main risk"],
 ["Cosmetic", "Pet name, birthday, theme", "meowbox [19]", "Emotional attachment", "Novelty fades"],
 ["Curation fit", "Size, chewer type, allergies, no-treat option", "BarkBox, Postman Pooch, Pawpfect [15,23,21]", "Reduces first-box mismatch", "Preferences change"],
 ["Nutritional", "Weight, age, activity, calories, recipe", "The Farmer's Dog, Butternut Box, Tails.com [16,24]", "Habit and reorder cadence", "Price scales with pet size"],
 ["Service bundle", "Member ID, care plan, repeat SKU", "Pets at Home [8]", "Cross-category switching cost", "Low initial participation"]
 ], [75,140,125,90,70], font=8.9)
S("7.2 Loyalty tiers and term plans")
P("BARK offers 1-, 3-, 6- and 12-month terms [6,15]; Japaw Box discounts 3- and 6-month plans [22]. Recharge's post-window analysis found lower lifetime churn on quarterly and annual billing intervals than monthly across its wider network [13]. That result is directional for pet boxes: the platform data show fewer decision points, not a causal effect for any one brand. McKinsey found curation subscribers less likely than replenishment subscribers to remain a year [11].")
S("7.3 Pause and resume")
P("PYMNTS found that about one-third of retail subscribers would consider cancelling if they could not pause or skip [10]; a June 2023 report put inability to pause or skip at 32.1% [10]. meowbox allows skip or cancel at any time and offers monthly or bi-monthly delivery [19]. This is a policy lever, not a feature gimmick: it lets a subscriber stay subscribed through a low-consumption month.")
PB()

# ---------------------------------------------------------------- page 9
H("8. Retention drivers - cadence, value and lifetime value")
S("8.1 Cadence matching")
P("Banerji et al. report subscribers ending boxes because products accumulated faster than they were used, and because alternatives in the marketplace looked better on value [12]. McKinsey reaches the same mechanism at scale: consumers are much more likely to cancel when products pile up or order volumes cannot be matched to real requirements [11]. A pet-specific implication is that a monthly toy box may outpace a dog's toy consumption while a monthly food box does not.")
S("8.2 Value perception")
P("PYMNTS found cost to be the top cancellation reason at 56% in its April 2023 survey [9]. Chewy's Goody Box is positioned as an on-demand bundle with a stated saving versus list price [20]; BARK includes free shipping from USD 24/month [15]. Value in this segment is therefore a bundle of cash price, shipping, perceived contents value and exclusivity, not a single number.")
S("8.3 Customer lifetime value: what is actually public")
P("Very little operator-level CLV is public. BARK discusses stronger retention and lifetime value in qualitative terms but does not publish a CLV figure in the FY2025 10-K retained for this report [6]. PYMNTS estimated an above-average USD 2,492 LTV for a subset of subscribers identified as likely to cancel over renewal notifications [10]; this is a cross-category survey estimate, not a pet-operator result. Table 4 shows the defensible proxies.")
tbl([["Metric","Value","Population / scope","Source","Caution"],
 ["Average orders/year, pet food or supplements", "5.4", "Recharge pet brands, Jul 2025-Jun 2026", "[14]", "Post-window platform data"],
 ["Average orders/year, durable pet products", "3.7", "Recharge pet brands, same window", "[14]", "Derived comparison ~45%"],
 ["Pet renewal rate", "about 76%", "Recharge pet brands, same window", "[14]", "Cycle-level, not annual CLV"],
 ["Cat vs dog churn", "~17% vs ~14%", "Recharge pet food/supplement brands", "[14]", "Directional keyword grouping"],
 ["Subscriber retention, BARK", "94% Q2 FY2026 vs 92% Q2 FY2025", "Monthly active-subscription ratio", "[7]", "Post-window; company-defined metric"],
 ["Estimated LTV, renewal-sensitive subset", "USD 2,492", "US retail subscribers, PYMNTS", "[10]", "Cross-category; not pet-specific"],
 ], [145,95,120,45,95], font=8.9)
PB()

# ---------------------------------------------------------------- page 10
H("9. Churn-trigger analysis with citations")
P("Table 5. Triggers ordered by strength of direct public support. 'Cross-category' means the cited survey covers retail subscriptions generally and is applied here as a directional benchmark.")
tbl([["Trigger","Evidence as published","Evidence type","Relevance to pet boxes"],
 ["Price / perceived value", "56% of 2,242 US retail subscribers cited cost when cancelling [9]; June 2023 survey 57% [10]", "Named survey, cross-category", "High: mid-market boxes GBP 14-33 compete with retail buy-through"],
 ["Shipping and free-shipping loss", "62% named free shipping as primary reason; 41% would cancel if removed [9]; 42% in a second survey [10]", "Named survey, cross-category", "High: all-in pricing and delivery reliability central to box value"],
 ["No pause / skip", "About one-third would cancel if pause/skip unavailable [10]; 32.1% in full report table [10]", "Named survey, cross-category", "Directly actionable; cadence mismatch documented in [12]"],
 ["Fit mismatch / quality", "Expectation mismatch and contents not matching taste drove exits in n=26 interviews [12]; BARK 10-K flags engagement risk [6]", "Academic qualitative + filing", "High: toy size, chewer strength, allergies, food tolerance"],
 ["Product accumulation", "Subscribers ended boxes as products accumulated and consumption lagged delivery [12]; McKinsey names piling up [11]", "Academic qualitative + survey", "High for monthly toy curation; lower for food"],
 ["Renewal surprise / payment", "30% might cancel over recurring-charge misinformation; 32% over renewal without approval [10]", "Named survey, cross-category", "Operational: clear renewal notices and card retries"],
 ["First-renewal cliff", "61% of voluntary cancels at first two renewals; pets 27.8% at cycles 2-3 [13]", "Post-window platform data", "High: prioritise second box, not acquisition"],
 ["Life-stage change", "BARK 10-K notes subscribers may reduce subscriptions as interest in new dog products declines [6]", "Regulator filing", "Puppy-to-adult and toy fatigue; needs profile update"],
 ], [95,175,95,135], font=8.7)
S("9.1 Causal caution")
P("The surveys report stated reasons or observed timing; they do not randomise triggers. Banerji et al. is a qualitative study of 26 respondents and cannot supply prevalence. Recharge observes cancellation timing but explicitly cannot observe fit tools or previews [13]. The report therefore ranks triggers by corroboration, not by a pooled percentage.")
PB()

# ---------------------------------------------------------------- page 11
H("10. Churn mechanisms, interpreted")
S("10.1 The second box is the decision point")
P("A first box sells anticipation; a second box tests fit, cadence and price. Recharge's post-window renewal curve puts pet active churn at 27.8% across cycles 2-3 and 6.5% from cycle 6 onward [13]. McKinsey's 2018 survey found more than one-third of cancellations within three months [11]. Both point to the same operational window: the first 60-90 days.")
S("10.2 Shipping is a retention policy")
P("Free shipping is not a promotional extra in the cited surveys: 62% of subscribers named it the primary reason for using a retail subscription, and 41-42% said they would cancel if it were removed [9,10]. BarkBox and meowbox advertise free shipping [15,19]; Chewy's on-demand bundle removes the renewal decision entirely [20]. Delivery promises therefore interact with churn even when the box contents are unchanged.")
S("10.3 Quality complaints and expectation mismatch")
P("Banerji et al. quote respondents describing missing items, products that did not fit their lifestyle and fading excitement [12]. In pet boxes the equivalent failure modes are wrong toy size, a treat the animal will not eat, and a food formula that cannot be tolerated. The remedy supported by the evidence is profile capture plus fast service recovery, not a blanket discount.")
S("10.4 Price sensitivity is partly structural")
P("Personalised fresh food scales with animal size: The Farmer's Dog starts near USD 2/day [16], and published UK comparisons show Butternut from GBP 1.56/day and Tails from GBP 9.75 per delivery [24]. Larger dogs create higher recurring cost and more opportunities to reconsider. Trade reporting explicitly flags cost-of-living pressure as a challenge for premium UK pet subscriptions [5].")
S("10.5 Involuntary churn")
P("Failed payments and unexpected renewals are separate from product churn. PYMNTS reports 30% might cancel over recurring-charge misinformation and 32% over renewal without approval [10]. These are control-plane fixes: renewal notices, card-updater workflows and a visible next-charge date.")
PB()

# ---------------------------------------------------------------- page 12
H("11. Pricing-model benchmark table")
P("Table 6. Five pricing architectures with named operators. Currency figures are as published on the cited page; no FX conversion has been applied.")
tbl([["Model","Mechanic","Named example and published price","Strength","Weakness","Ref"]] +
    [[p[0],p[1],p[2],p[3],p[4],"["+p[5]+"]"] for p in PRICING], [88,88,142,80,80,22], font=8.8)
SP(10)
S("11.1 Interpretation")
P("Flat curation maximises simplicity but exposes the operator to fit mismatch [12]. Term commitments reduce the number of cancellation decision points but introduce an anniversary review [6,13]. Personalised replenishment creates the strongest reorder habit but a price that rises with the animal's size [14,16]. Pay-per-item avoids churn by avoiding recurrence but also avoids recurring LTV [20]. Membership/access monetises an existing member base; Pets at Home reports only about 3% of Pets Club members on Easy Repeat, indicating headroom rather than saturation [8].")
S("11.2 Analyst benchmark check")
P("Analyst estimate: a mid-market monthly curation box at USD 24-35 delivers USD 288-420 per subscriber-year before discounts (24x12 and 35x12, analyst arithmetic). A personalised fresh-food plan at USD 2/day delivers about USD 730/year at the entry point (2x365, analyst arithmetic). These are gross-revenue illustrations, not CLV: they exclude churn, food cost, shipping, discounts and failed payments [15,16].")
PB()

# ---------------------------------------------------------------- page 13
H("12. Packaging sustainability claims and regulation")
S("12.1 Named operator claims")
tbl([["Operator","Claim as published","Verification status","Source"],
 ["Butternut Box", "FSC-certified recyclable boxes and toppers; LDPE ice packs and treats/extras plastics; PE/PA pouches not yet recyclable", "Operator self-disclosure; B Corp mentioned on operator site", "[17]"],
 ["meowbox", "Cardboard box; no explicit recyclability claim in retained page", "Not verified", "[19]"],
 ["Pawpfect", "Customisable 'eco-friendly' grooming essential", "Operator marketing claim; no certification cited", "[21]"],
 ["BarkBox / Chewy / Japaw", "No packaging-sustainability claim in retained source pages", "Not verified - absence of evidence, not evidence of absence", "[15,20,22]"],
 ], [88,205,110,52], font=9.0)
SP(8)
S("12.2 Regulatory direction")
P("EU Regulation 2025/40 requires packaging to be recyclable from 2030 and sets a 70% packaging-waste recycling target by 2030 [18]. Butternut Box's own disclosure that its meal pouches are not yet recyclable shows the gap between current practice and the incoming standard [17,18]. For a new entrant, packaging design is a compliance decision as well as a brand decision.")
S("12.3 Claim discipline")
P("This report does not treat 'eco-friendly', 'B Corp' or 'recyclable' as equivalent. FSC certification, LDPE stream acceptance and home-compost certification are distinct claims with distinct verification paths. Where a source did not state a claim, the matrix records 'not stated in sources reviewed' rather than inferring one.")
PB()

# ---------------------------------------------------------------- page 14
H("13. Recommendations for a new entrant")
P("Three actions, ordered by expected effect on retention economics. Each is tied to cited evidence and labelled where the evidence is post-window or cross-category.")
S("13.1 Recommendation 1 - Lead with consumables; use curation as the second motion")
P("Build the core offer around a recurring consumable (food, treats or supplements) sized to the animal, then add a small curated discovery item. Evidence: pet consumables place about 5.4 orders/year versus 3.7 for durables [14] (post-window platform data); replenishment subscribers showed higher one-year tenure in McKinsey's survey [11]. KPI: second-order completion rate by cohort, because 61% of voluntary cancellations concentrate at the first two renewals [13].")
S("13.2 Recommendation 2 - Make flexibility and all-in price part of the product")
P("Publish an all-in monthly price including shipping, offer monthly/bi-monthly cadence, and put pause, skip and plan-change controls in the subscriber portal. Evidence: 62% named free shipping as the primary reason for a retail subscription and 41% would cancel without it [9]; 42% in a second survey and about one-third for loss of pause/skip [10]; product accumulation is a documented exit theme [12]. KPI: pause-to-resume rate and voluntary churn at cycles 2-3.")
S("13.3 Recommendation 3 - Enter with audited packaging claims and a staged geography")
P("Start in one market where packaging expectations are explicit - the UK/EU is the strictest cited regime [18] - and design pouches for recyclability before scaling. Use APAC (excluding China) as a second-stage test only after unit economics are proven: HTFMI flags the region as high-growth [3], but operator-level retention data are not public [21,22,25]. Evidence: Butternut Box discloses both its strong claims and its unresolved pouch problem [17]. KPI: share of packaging by weight that is recyclable in the target market plus complaint rate per 1,000 boxes.")
S("13.4 What not to do")
B(["Do not launch a broad monthly toy box with no cadence control; accumulation and novelty fade are documented exit themes [11,12].",
  "Do not quote a single market-size point estimate as settled fact; five named publishers differ by more than 2x [1-5].",
  "Do not claim sustainability without material-level evidence; the EU standard is moving toward recyclability by 2030 [17,18]."])
PB()

# ---------------------------------------------------------------- page 15
H("14. Evidence gaps, assumptions and limitations")
tbl([["Gap / assumption","Consequence","Handling in this report"],
 ["No operator-level cohort retention for 2023-2025 except BARK's monthly ratio [7]", "Cannot rank operators on true retention", "Matrix records policies, not retention scores"],
 ["Market-report definitions differ on whether fresh food counts as a 'box' [1-5]", "Size estimates not comparable", "Range presented; no pooled estimate"],
 ["PYMNTS/McKinsey surveys are US and cross-category [9-11]", "Churn percentages not pet-specific", "Labelled directional benchmarks"],
 ["Recharge datasets are 2026 platform data [13,14]", "Outside the 2023-2025 window", "Labelled post-window throughout"],
 ["Operator prices change with promotion, location and plan", "Price table is a snapshot", "Retrieval date and source named; no FX conversion"],
 ["No public CLV from studied operators [6]", "CLV section uses proxies", "Proxies labelled; USD 2,492 explicitly cross-category [10]"],
 ["APAC operator pages disclose offers, not retention [21,22,25]", "No APAC retention claim possible", "Matrix limited to observable offer design"],
 ["Chinese operators excluded by brief", "APAC picture incomplete by construction", "Stated in scope; no China figures used"]], [165,165,170], font=8.9)
S("14.1 Analyst arithmetic register")
P("Market midpoint USD 1.35 bn = (0.78+1.92)/2. Annual curation revenue USD 288-420 = 24x12 and 35x12. Entry fresh-food annualised USD 730 = 2x365. Repeat-order advantage ~45% = (5.4-3.7)/3.7. All are analyst arithmetic from cited inputs; none is a source-reported market statistic.")
S("14.2 Compliance statement")
P("This report was generated from public sources only. It does not submit to Bountix, call a Bountix API, read credentials, use personal accounts, post to social media or spend funds. All output files are inside the designated scratch report directory.")
PB()

# ---------------------------------------------------------------- pages 16-18: references
for start in range(0,len(REFS),9):
    H("15. References (%d-%d)"%(start+1,min(start+9,len(REFS))))
    for num,desc,url in REFS[start:start+9]:
        P("<b>%d.</b> %s <font face='Courier' size='8'>%s</font>"%(num,desc,url), SMALL)
        SP(3)
    PB()

# ---------------------------------------------------------------- page 19: appendix
H("16. Appendix - companion data and reproducibility")
S("16.1 Companion files")
B(["bountix_%s_operator_matrix.csv - %d named operators, region, format, published price, retention lever, sustainability claim, source numbers."%(BID,len(OPERATORS)),
  "bountix_%s_pricing_benchmark.csv - %d pricing architectures with named examples and source numbers."%(BID,len(PRICING))])
S("16.2 Reproduction commands")
P("<font face='Courier' size='9'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_%s.py</font>"%BID, SMALL)
P("<font face='Courier' size='9'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('/root/.hermes/cache/scratch/bountix-reports/bountix_%s.pdf'); print(len(r.pages))\"</font>"%BID, SMALL)
S("16.3 Source-use convention")
P("Inline brackets such as [9] map to the numbered references in Section 15. Where a figure is analyst-derived, the word 'analyst' appears next to it. Where a source is outside the 2023-2025 window, it is labelled post-window. End of report.")

# ---------------------------------------------------------------- companions
def write_csvs():
    with open(OPCSV,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["operator","region","country","format","published_price","personalisation","retention_or_pause","sustainability_claim","source_refs"])
        for o in OPERATORS: w.writerow(o)
    with open(PRCSV,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["pricing_model","mechanic","named_example_and_price","strength","weakness","source_refs"])
        for p in PRICING: w.writerow(p)

write_csvs()

# ---------------------------------------------------------------- document
def decorate(canv,doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#17607A")); canv.setLineWidth(0.6)
    canv.line(45,A4[1]-36,A4[0]-45,A4[1]-36)
    canv.setFont("Helvetica",7); canv.setFillColor(colors.HexColor("#5A6B78"))
    canv.drawString(45,A4[1]-31,"Global pet-care subscription box market - retention & churn 2023-2025")
    canv.drawRightString(A4[0]-45,A4[1]-31,BID)
    canv.line(45,30,A4[0]-45,30)
    canv.drawString(45,20,"Public named sources only - estimates labelled - China excluded")
    canv.drawRightString(A4[0]-45,20,"Page %d"%doc.page)
    canv.restoreState()

doc=BaseDocTemplate(PDF,pagesize=A4,leftMargin=45,rightMargin=45,topMargin=50,bottomMargin=40,
                    title="Global pet-care subscription box market: retention and churn 2023-2025",
                    author="Industry research report")
frame=Frame(45,40,A4[0]-90,A4[1]-90,id="main")
doc.addPageTemplates([PageTemplate(id="all",frames=[frame],onPage=decorate)])
doc.build(story)
print("WROTE",PDF)
print("OPERATORS",len(OPERATORS),"REGIONS",sorted(set(o[1] for o in OPERATORS)))
print("PRICING_MODELS",len(PRICING),"REFERENCES",len(REFS))
print("COMPANIONS",OPCSV,PRCSV)
