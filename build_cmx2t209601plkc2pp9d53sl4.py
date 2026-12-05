#!/usr/bin/python3
"""Build cited report + 2-page appendix for bounty cmx2t209601plkc2pp9d53sl4."""
import csv
import os
from html import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2t209601plkc2pp9d53sl4"
TITLE = ("research report: the global used-equipment trading platforms for "
         "construction machinery — market structure, trust mechanisms, and "
         "growth outlook 2024–2027")

SOURCES = {
 "S1": ("Growth Market Reports — Used Construction Equipment Market (2024 base; 2033 forecast)", "https://growthmarketreports.com/report/used-construction-equipment-market"),
 "S2": ("SkyQuestt — Used Construction Equipment Market (2024/2025/2033 figures)", "https://www.skyquestt.com/report/used-construction-equipment-market"),
 "S3": ("Growth Market Reports — Heavy Equipment Auction Platform Market (2024 base; 2033 forecast)", "https://growthmarketreports.com/report/heavy-equipment-auction-platform-market"),
 "S4": ("RB Global Inc., Form 10-K FY2023, filed 28 Feb 2024 (SEC)", "https://www.sec.gov/Archives/edgar/data/1046102/000162828024007570/rba-20231231.htm"),
 "S5": ("Ritchie Bros. Auctioneers, Form 10-K FY2022, filed 21 Feb 2023 (SEC)", "https://www.sec.gov/Archives/edgar/data/1046102/000155837023001652/rba-20221231x10k.htm"),
 "S6": ("RB Global — FY2024 results press release, Business Wire, 18 Feb 2025", "https://www.businesswire.com/news/home/20250218757724/en"),
 "S7": ("Equipment Finance News — RB Global FY2024 revenue/GTV summary", "https://equipmentfinancenews.com/news/construction/rb-global-revenue-rises-as-auction-activity-increased-at-yearend/"),
 "S8": ("IronPlanet — IronClad Assurance® inspection page (official)", "https://www.ironplanet.com/ironclad-assurance"),
 "S9": ("IronPlanet — Terms and Conditions / IronClad Assurance Policy (official)", "https://www.ironplanet.com/main/ironclad.jsp"),
 "S10": ("IronPlanet — Buyer fees (official; fee shown per listing)", "https://www.ironplanet.com/buyer-fees"),
 "S11": ("Machinery List — published fee comparison for heavy-equipment channels (secondary)", "https://machinerylist.com/blog/cost-to-sell-heavy-equipment-fees"),
 "S12": ("RB Global / Mascus press release — 25 years and 10 years with Ritchie Bros., Prowly, 22 Sep 2026", "https://ritchie-bros.prowly.com/471828-mascus-marks-25-years-of-taking-used-equipment-online-and-a-decade-with-ritchie-bros"),
 "S13": ("Mascus — About Mascus (official scale figures)", "https://www.mascus.co.uk/about-mascus"),
 "S14": ("Mascus — General Terms of Service, last modified 1 Jul 2020 (official)", "https://www.mascus.com/general-terms"),
 "S15": ("Ritchie Bros. blog — '5 reasons to sell your equipment on a listing website: Mascus', 16 Nov 2023", "https://blog.rbauction.com/5-reasons-to-sell-your-equipment-on-a-listing-website-mascus/"),
 "S16": ("Google Play — MachineryTrader: Buy Equipment app (review and download counts)", "https://play.google.com/store/apps/details?id=sandhills.machinery.app"),
 "S17": ("FleetNow — Machinery Trader cost guide (third-party estimate; not a seller quote)", "https://buyfleetnow.com/news/how-much-does-machinery-trader-cost/"),
 "S18": ("Machineryline — About us / seller services (official scale figures)", "https://machineryline.ph/"),
 "S19": ("SaleMyMachine.com — About Us (official company-reported counts and services)", "https://salemymachine.com/about-us"),
 "S20": ("India Manufacturing Review — SaleMyMachine vendor profile (interview figures)", "https://www.indiamanufacturingreview.com/magazine/vendor/salemymachine-indias-first-marketplace-for-used-construction-equipments-cid-10426.html"),
 "S21": ("IronTread — LinkedIn company page (self-described managed marketplace)", "https://www.linkedin.com/company/irontread"),
 "S22": ("Maquinalista — used-machine search results (official listing count and CNPJ verification)", "https://www.maquinalista.com/buscar/"),
 "S23": ("Revista MT — Elebbre marketplace revenue and auction scale, Brazil/Chile/Peru", "https://revistamt.com.br/Noticias/Exibir/elebbre-oferece-equipamentos-por-meio-de-marketplace"),
 "S24": ("ACM Africa — FAQ (fees, 54 countries, verification, explicit no-inspection disclaimer)", "https://acmafrica.com/faq"),
 "S25": ("ACM Africa — homepage (pan-African positioning)", "https://acmafrica.com/"),
 "S26": ("Antbuildz — homepage (founding year, AI positioning, 100,000+ listings, country coverage)", "https://antbuildz.com/"),
 "S27": ("Antbuildz — Buy and Sell Agreement (published transaction fees and staged payment release)", "https://antbuildz.com/pages/buy_sell_agreement"),
 "S28": ("Antbuildz — FAQ (free sign-up; no commission statement applies to rental side)", "https://antbuildz.com/faq"),
 "S29": ("Antbuildz — Become a Partner (free listings; 24-hour review)", "https://antbuildz.com/partnersguide"),
 "S30": ("Bruto Brasil / usadosmaquinas.com.br — Selo Bruto de Qualidade seal rules", "https://usadosmaquinas.com.br/"),
 "S31": ("HeavyMart — homepage (Asia used-equipment marketplace; seller testimonials)", "https://www.heavymart.com/"),
 "S32": ("Autocar Professional — ICEMA on used-equipment imports and CEV Stage V, India", "https://www.autocarpro.in/news/clean-rules-for-new-machines-open-doors-for-old-ones-construction-equipment-makers-flag-used-import-surge-133644"),
 "S33": ("IMARC Group — India CE emission norms: cost step-up and demand shift to used/rental", "https://www.imarcgroup.com/insight/emission-norms-impact-on-india-construction-equipment-market"),
 "S34": ("Global Infrastructure Hub — Global Infrastructure Outlook ($94tn need / $15tn gap to 2040)", "https://outlook.gihub.org/"),
 "S35": ("Equipment India — Off-Highway Research India CE unit forecasts and NIP INR 111 lakh crore", "https://equipmentindia.com/construction-machinery-news/top-equipment-news/webexclusive/Chasing-Growth-/128008"),
 "S36": ("Trustpilot — Ritchie Bros review profile (227 reviews displayed)", "https://www.trustpilot.com/review/www.rbauction.com"),
 "S37": ("Trustpilot — IronPlanet review profile", "https://www.trustpilot.com/review/www.ironplanet.com"),
 "S38": ("Caterpillar — Warranty Coverage and Registration (Cat Certified Used)", "https://www.cat.com/en_US/support/maintenance/warranty.html"),
 "S39": ("Cat Used — Certified Used value page (up to 140-point inspection)", "https://catused.cat.com/content.aspx?content=valuePage"),
 "S40": ("Arizton press release via ABNewswire — Southeast Asia used CE market 2024/2030", "https://www.abnewswire.com/pressreleases/southeast-asia-used-construction-equipment-market-to-reach-usd-239-billion-by-2030-indonesia-vietnam-philippines-lead-expansion-fueled-by-455-gdp-growth-arizton_769605.html"),
 "S41": ("TuksNovation — Assetshare portfolio page (South African escrow rental marketplace)", "https://tuksnovation.co.za/portfolio/assetshare/"),
 "S42": ("For Construction Pros — RDO on used-equipment supply and longer machine lives", "https://www.forconstructionpros.com/business/business-services/financing-insurance-leasing/article/22926720/rdo-equipment-co-what-a-difference-a-year-makes-the-state-of-used-equipment-market"),
 "S43": ("Iron Mart Online — secondary fee comparison with Mascus subscription range", "https://www.ironmartonline.com/blog/best-platforms-for-selling-used-dozers-2026-guide/"),
 "S44": ("MachineTrader UK / Sandhills East — advertising information (official)", "https://www.machinerytrader.co.uk/info/advertising"),
 "S45": ("Construction Technology Today — post-Budget 2024 industry quotes (INR 100 crore MSME machinery guarantee fund)", "https://www.constructiontechnology.in/public/productsdetail/key-quotes-on-indias-post-budget-2024-raction"),
}

NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#2E6E9E")
LIGHT = colors.HexColor("#EAF1F7")
GREY = colors.HexColor("#667788")
RULE = colors.HexColor("#B8C7D4")

def st(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9.2, leading=12.6, textColor=colors.black,
                alignment=TA_JUSTIFY, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
 "body": st("body"),
 "small": st("small", fontSize=7.7, leading=10.2, spaceAfter=3),
 "tiny": st("tiny", fontSize=6.4, leading=8.1, spaceAfter=2, wordWrap="CJK"),
 "cell": st("cell", fontSize=7.2, leading=9.2, alignment=TA_LEFT, spaceAfter=0),
 "cellb": st("cellb", fontSize=7.2, leading=9.2, alignment=TA_LEFT, spaceAfter=0, fontName="Helvetica-Bold"),
 "cellh": st("cellh", fontSize=7.4, leading=9.4, alignment=TA_LEFT, spaceAfter=0, fontName="Helvetica-Bold", textColor=colors.white),
 "h1": st("h1", fontName="Helvetica-Bold", fontSize=15.5, leading=19, textColor=NAVY, spaceBefore=2, spaceAfter=8, alignment=TA_LEFT),
 "h2": st("h2", fontName="Helvetica-Bold", fontSize=11.2, leading=14, textColor=BLUE, spaceBefore=7, spaceAfter=5, alignment=TA_LEFT),
 "cap": st("cap", fontName="Helvetica-Bold", fontSize=8.2, leading=10.5, textColor=NAVY, spaceBefore=5, spaceAfter=4, alignment=TA_LEFT),
 "bullet": st("bullet", fontSize=9, leading=12.2, leftIndent=11, bulletIndent=2, spaceAfter=3),
 "cover_title": st("cover_title", fontName="Helvetica-Bold", fontSize=20, leading=26, textColor=NAVY, alignment=TA_LEFT, spaceAfter=14),
 "cover_sub": st("cover_sub", fontSize=11, leading=16, textColor=BLUE, alignment=TA_LEFT, spaceAfter=8),
 "note": st("note", fontSize=8, leading=10.8, textColor=colors.HexColor("#334E63"), alignment=TA_LEFT, spaceAfter=5),
}

def P(t, style="body"):
    return Paragraph(t, S[style])

def bullets(items, style="bullet"):
    return [Paragraph("• " + i, S[style]) for i in items]

def cap(n, text):
    label = n if (isinstance(n, str) and n.startswith("Table")) else ("Table " + n if isinstance(n, str) else "Table %d" % n)
    return P(("%s. %s" % (label, text)), "cap")

def mk_table(header, rows, widths, font=7.2, header_bg=NAVY, align_right=()):
    cs = ParagraphStyle("cell_%s" % font, parent=S["cell"], fontSize=font, leading=font*1.3)
    data = [[Paragraph(escape(str(c)), S["cellh"]) for c in header]]
    for r in rows:
        data.append([Paragraph(str(c), cs) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    style = [
        ("BACKGROUND", (0,0), (-1,0), header_bg),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("GRID", (0,0), (-1,-1), 0.35, RULE),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0,0), (-1,-1), 3.5),
        ("RIGHTPADDING", (0,0), (-1,-1), 3.5),
        ("TOPPADDING", (0,0), (-1,-1), 3),
        ("BOTTOMPADDING", (0,0), (-1,-1), 3),
    ]
    for c in align_right:
        style.append(("ALIGN", (c,1), (c,-1), "RIGHT"))
    t.setStyle(TableStyle(style))
    return t

def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    if doc.page > 1:
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.5)
        canvas.line(36*mm, h-15*mm, w-36*mm, h-15*mm)
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(GREY)
        canvas.drawString(36*mm, h-13*mm, "Used-equipment trading platforms — Bountix " + BID)
        canvas.drawRightString(w-36*mm, h-13*mm, "Public sources only | analyst estimates labelled")
        canvas.line(36*mm, 14*mm, w-36*mm, 14*mm)
        canvas.drawString(36*mm, 10*mm, "Prepared 30 Nov 2026 | desk research")
        canvas.drawRightString(w-36*mm, 10*mm, "Page %d" % doc.page)
    canvas.restoreState()

def doc_template(path, title):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=36*mm, rightMargin=36*mm,
                          topMargin=19*mm, bottomMargin=19*mm, title=title,
                          author="Desk research", subject=title)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=footer)])
    return doc

# ----------------------------------------------------------------------------
# MAIN REPORT
# ----------------------------------------------------------------------------
M = []
CW = A4[0] - 72*mm

# P1 — cover
M += [Spacer(1, 24*mm), P("BOUNTIX RESEARCH REPORT", "cover_sub"),
      P(TITLE, "cover_title"),
      P("Bounty ID: " + BID, "cover_sub"),
      Spacer(1, 6*mm),
      Table([[""]], colWidths=[CW], rowHeights=[2], style=TableStyle([("BACKGROUND",(0,0),(-1,-1),BLUE)])),
      Spacer(1, 8*mm),
      P("Competitive landscape • trust mechanisms • growth outlook 2024–2027", "cover_sub"),
      P("Experience level: junior | Method: structured desk research using named public websites, SEC filings, annual results and trade press.", "body"),
      P("Audience: first-year finance analyst. All figures attributed to a numbered source; every modelled number is labelled “analyst estimate” with inputs and assumptions.", "body"),
      Spacer(1, 10*mm),
      mk_table(["Deliverable", "Contents"], [
          ["Main report", "9–13 pages: cover, market overview, platform scorecard, trust taxonomy, demand drivers, scenario forecast, references"],
          ["Appendix", "Two pages: raw platform data table, field definitions, fee examples and source index"],
          ["Data file", "bountix_%s_data.csv — machine-readable evidence register" % BID],
      ], [38*mm, CW-38*mm]),
      Spacer(1, 10*mm),
      P("Compliance note: no confidential or internal figures, no credential or account data, and no unverifiable platform metrics. Where a fee or review count is not published, the table says so rather than estimating it.", "note"),
      PageBreak()]

# P2 — executive summary and market overview
M += [P("Executive summary", "h1")]
M += bullets([
 "<b>Market base is large but the digital slice is smaller.</b> Third-party estimates put the 2024 global used construction equipment market at USD 122.4bn [S1] to USD 136.9bn [S2]. The narrower heavy-equipment auction-platform market is estimated at USD 10.2bn in 2024, growing 7.4% a year to 2033 [S3].",
 "<b>One listed parent dominates transparent volume reporting.</b> RB Global reported USD 15.9bn total 2024 GTV and USD 5.8bn commercial construction & transportation GTV [S6]. Its 2022 10-K estimated the whole used-equipment auction segment at about USD 30bn [S5] — a company estimate, not an independent market measure.",
 "<b>Trust is the product.</b> The strongest mechanisms are standardised physical inspection (IronPlanet IronClad, 250+ inspectors [S8]), OEM-backed warranty (Cat Certified Used, at least 12 months [S38]), conditioned payment release (Antbuildz 5% used-equipment fee, 50/50 release [S27]) and verified identity (ACM Africa badges [S24]).",
 "<b>Emerging entrants compete on access, not inspection depth.</b> Antbuildz (Singapore, founded 2020) claims 100,000+ listings across six Southeast Asian markets [S26]; ACM Africa covers 54 African countries with free private listings and R599–R2,499 dealer tiers [S24]. Neither publishes an inspection-backed condition guarantee.",
 "<b>Analyst estimate:</b> on the published USD 10.2bn 2024 auction-platform base [S3], 2027 platform GMV is estimated at USD 11.5bn (bear, 4.0% CAGR), USD 12.6bn (base, 7.4%) or USD 13.6bn (bull, 10.0%). Inputs and arithmetic are in Section 5.",
])
M += [P("How to read this report", "h2"),
      P("<b>GTV</b> = gross transaction value: total proceeds through a marketplace, not the platform’s revenue. <b>Take rate</b> = platform revenue ÷ GTV; RB Global reported 21.3% in Q4 2024 [S6], but that includes automotive and service lines. <b>CAGR</b> = compound annual growth rate. <b>Escrow</b> = a neutral party holds payment until conditions are met. A figure tagged <b>analyst estimate</b> is our calculation from cited inputs; it is not a company disclosure.", "small"),
      P("1. Market overview", "h1"),
      P("Used machinery trades through four overlapping channels: dealer lots and OEM certified programmes, unreserved and timed auctions, fixed-price listing portals, and managed marketplaces that intermediate inspection, finance or payment. Digital platforms do not replace these channels; they put price discovery, inventory and trust signals online and then route the buyer to a physical inspection, a yard or a logistics provider [S3][S15]."),
      cap(1, "Market baselines used in this report (USD billion, public third-party estimates)")]
M += [mk_table(["Measure", "2024", "Later point", "CAGR", "Source"], [
  ["Used construction equipment, global", "122.4", "202.2 (2033)", "5.8%", "[S1]"],
  ["Used construction equipment, global", "136.9", "227.4 (2033)", "5.8%", "[S2]"],
  ["Heavy-equipment auction platforms, global", "10.2", "19.5 (2033)", "7.4%", "[S3]"],
  ["Southeast Asia used construction equipment", "1.83", "2.39 (2030)", "4.54%", "[S40]"],
  ["RB Global commercial construction & transportation GTV", "5.8", "n/a", "n/a", "[S6]"],
  ["RB Global total GTV (all sectors)", "15.9", "n/a", "n/a", "[S6]"],
 ], [58*mm, 17*mm, 27*mm, 17*mm, CW-119*mm])]
M += [P("Note: the two used-equipment totals differ because the providers define scope and sales channels differently; this report uses the lower figure for conservative share calculations and shows the range rather than blending them. RB Global GTV is a company disclosure, not a market size.", "small"), PageBreak()]

# P3 — structure and regions
M += [P("1.1 Market structure: four channel archetypes", "h2"),
      P("The economic difference between archetypes is who carries condition risk and who sets the price. That determines which trust mechanism the platform must supply."),
      cap(2, "Channel archetypes and where value is captured")]
M += [mk_table(["Archetype", "Price discovery", "Condition risk", "Typical money flow", "Examples"], [
 ["Dealer / OEM certified", "Seller-set or dealer-quoted", "Seller or OEM warranty", "Asset sale; optional finance", "Cat Certified Used [S38][S39]"],
 ["Unreserved auction", "Bid, hammer price", "Buyer largely, after published inspection window", "Buyer premium + seller commission", "Ritchie Bros. [S5][S11]"],
 ["Timed online auction", "Bid over fixed window", "Platform inspection report where offered", "Buyer transaction fee shown per lot", "IronPlanet [S8][S10]"],
 ["Fixed-price listing", "Asking price, negotiation off-platform", "Buyer, unless dealer warrants", "Listing subscription / per-ad fee", "Mascus [S14][S15], MachineryTrader [S17], Maquinalista [S22]"],
 ["Managed marketplace", "Platform-assisted matching", "Shared; held back until handover", "Listing + success fee / spread", "Antbuildz [S27], SaleMyMachine [S19], IronTread [S21]"],
 ], [24*mm, 26*mm, 28*mm, 31*mm, 29*mm])]
M += [P("1.2 Regional snapshot", "h2")]
M += bullets([
 "<b>North America</b> is the deepest digital auction market. Sandhills’ MachineryTrader app alone shows 100,000+ downloads and about 1,470 ratings [S16]; RB Global’s US and Canada GTV was USD 3.43bn and USD 1.71bn respectively in 2022 [S5].",
 "<b>Europe</b> is listing-led. Mascus reported more than 5,700 professional sellers, about 500,000 listings and 3.1m monthly visits in 2026 [S12], with fees set by a published price list or negotiated agreement [S14]. A separate estimate puts European heavy-equipment auction-platform value at USD 2.1bn in 2024 [S3].",
 "<b>India</b> combines high infrastructure spend with a large price-sensitive buyer base. FY2024–25 central capital expenditure was budgeted at INR 11.11tn (3.4% of GDP) [S33]; Off-Highway Research forecast 91,800 new CE units in 2024, rising to 100,100 in 2025 and 106,200 in 2026 [S35].",
 "<b>Brazil</b> has local listing and auction specialists. Maquinalista displayed 11,972 results on its search page and states it verifies seller CNPJ registration data [S22]; Elebbre reported BRL 70m of 2024 revenue in Brazil (about USD 12m), up 250% on 2023, plus almost USD 15m of marketplace sales across Chile and Peru [S23].",
 "<b>Africa and Southeast Asia</b> are the entrant markets. ACM Africa says it serves all 54 African countries [S24]; Antbuildz says it operates across Singapore, Malaysia, the Philippines, Indonesia, Thailand and Vietnam [S26]. Both are self-described scale claims, not audited volumes.",
])
M += [P("Global infrastructure need is a background floor: the Global Infrastructure Hub projects USD 94tn of investment need to 2040 against a USD 15tn shortfall [S34]. That supports machine hours, which in turn feeds resale supply.", "small"), PageBreak()]

# P4 — scorecard global
M += [P("2. Comparative platform scorecard", "h1"),
      P("Fifteen platforms are profiled across Tables 3 and 4. Selection deliberately mixes global incumbents, European and Indian/Brazilian equivalents, and African/Southeast Asian entrants. “Not published” means no figure was found in the cited public source; it is never a zero. Fees are seller-side unless stated."),
      cap(3, "Scorecard A — global and established platforms")]
M += [mk_table(["Platform / owner", "Model", "Volume or scale (public)", "Fees (published or labelled estimate)", "Trust features", "Coverage"], [
 ["MachineryTrader / Sandhills [S16][S17][S44]", "Classified listings; dealer subscriptions; auction via group brands", "100,000+ app downloads; ~1,470 Google Play ratings [S16]", "No published tariff; third-party estimate USD 99–299 per listing/month, no sale commission [S17 — third-party estimate]", "Detailed specs, photos/video, financing and shipping partners; seller-led inspection", "US-centred, international listings"],
 ["IronPlanet / RB Global [S8][S9][S10]", "Timed online auctions plus buy-now channels", "Parent GTV USD 15.9bn all sectors, 2024 [S6]; IronPlanet-alone GTV not disclosed", "Buyer transaction fee stated on each lot; 2.95% card convenience fee [S10]; seller commission by quote", "IronClad Assurance: 250+ inspectors, component ratings, photos, fluid analysis; dispute window one business day [S8][S9]", "Global"],
 ["Ritchie Bros. Auction / RB Global [S4][S5][S11]", "Live unreserved auctions with online bidding", "2024 CC&T GTV USD 5.8bn [S6]; 2022 total GTV USD 6.0bn [S5]", "Published US buyer fee (secondary source): 10% to USD 30k, 5.5% to USD 75k, flat USD 4,125 above [S11]", "Professional inspection and reports [S5]; title/logistics services [S4]", "~170 countries per company disclosures"],
 ["Mascus / RB Global [S12][S13][S14]", "Fixed-price listings; dealer portal", "~500,000 listings; 5,700 sellers; 3.1m monthly visits [S12]", "Monthly or per-ad fee from price list [S14]; third-party range EUR 50–300/month [S43 — third-party estimate]", "Seller identity, RB price-result data, secure transaction management [S4][S15]", "43 websites, 27 offices, 30+ languages [S12]"],
 ["Machineryline [S18]", "Classified ads plus PRO dealer packages", "970,000 ads; 6,600 client companies; 1.4m daily visitors [S18]", "Free ad entry; PRO/package pricing not published [S18]", "Seller reviews, company pages, standalone dealer sites [S18]", "80 countries, 5 continents"],
 ["HeavyMart [S31]", "Listing marketplace for used equipment", "Unit count and GMV not published", "Not published", "Seller testimonials only; no platform condition certification stated [S31]", "Asia, with Singapore seller base"],
 ["Cat Used / Caterpillar [S38][S39]", "OEM/dealer certified resale channel", "Unit count not published", "Dealer-managed; no public listing tariff", "Up to 140-point inspection; Cat Certified Used warranty at least 12 months or specified hours [S38][S39]", "Global dealer network"],
 ], [22*mm, 20*mm, 25*mm, 30*mm, 23*mm, 18*mm], font=6.2), PageBreak()]

# P5 — scorecard regional
M += [P("Scorecard B — regional and emerging platforms", "h2"),
      cap(4, "Scorecard B — Indian, Brazilian, African and Southeast Asian platforms")]
M += [mk_table(["Platform / origin", "Model", "Volume or scale (public)", "Fees (published or labelled estimate)", "Trust features", "Coverage"], [
 ["SaleMyMachine.com / India [S19][S20]", "Managed listing plus inspection, finance and documentation", "3,275+ listed; 2,159+ sold; 35 states/UTs [S19]. Trade press cites 3,000+ assets since 2015 [S20]", "Not published", "Listing review, on-site inspection/valuation, NBFC finance, insurance, RC transfer support [S19]", "India"],
 ["IronTread / India [S21]", "Self-described 'managed marketplace': auctions, direct sale, rental, finance", "No public volume; founded 2015 [S21]", "Not published", "Company states it intermediates the transaction to create trust [S21 — self-described]", "India"],
 ["Maquinalista / Brazil [S22]", "Fixed-price listings with 'send proposal' lead flow", "11,972 results shown on search page [S22]", "Not published", "CNPJ registration verification stated by platform [S22]", "Brazil"],
 ["Elebbre / Brazil [S23]", "Owned-inventory marketplace plus auctions", "BRL 70m 2024 Brazil revenue (~USD 12m), +250% YoY; ~USD 15m Chile+Peru sales [S23]", "Not published", "Direct sale and auction channels; trade-press coverage only", "Brazil, Chile, Peru"],
 ["ACM Africa [S24][S25]", "Free classifieds plus dealer subscriptions and auctions", "54 countries; private sellers get 6 free listings [S24]", "Zero sale commission; Basic R599, Pro R999, Manager R2,499 per month [S24]", "Verified dealer badge and trust score; platform explicitly does not inspect, certify or guarantee condition [S24]", "All 54 African countries"],
 ["Antbuildz / Singapore [S26][S27][S29]", "Rental + buy/sell marketplace; AI positioning", "100,000+ listings, 300+ categories (all rental and sale) [S26]", "2.5% new / 5% used transaction fee [S27]; listings free [S29]", "24-hour listing review; staged release (80/20 new; 50/50 used after Assurance Period) [S27]; 'AI-powered' self-description [S26]", "SG, MY, PH, ID, TH, VN"],
 ["Bruto Brasil / Brazil [S30]", "Marketplace with graded quality seal", "No public volume", "Not published", "Accredited mechanic inspection; Gold/Silver/Bronze Selo Bruto; warranty covers only verified items [S30]", "Brazil"],
 ["Assetshare / South Africa [S41]", "Machinery rental marketplace with escrow", "No public volume; founded 2023 [S41]", "Not published", "Escrow releases payment when machine reaches contractor's site [S41 — incubator description]", "South Africa"],
 ], [22*mm, 20*mm, 26*mm, 30*mm, 22*mm, 18*mm], font=6.2)]
M += [P("2.3 Reading the scorecard", "h2")]
M += bullets([
 "Scale disclosures are not comparable: RB Global reports audited GTV [S6], Mascus and Machineryline report listing/traffic counts [S12][S18], and smaller platforms report self-selected counts [S19][S26]. Do not rank them on a single number.",
 "Fee transparency falls as platforms get smaller. Only ACM Africa and Antbuildz publish usable fee numbers [S24][S27]; MachineryTrader's USD 99–299 range is a third-party estimate [S17], and IronPlanet's buyer fee is set lot by lot [S10].",
 "African and Southeast Asian entrants lead on payment protection and reach, not inspection depth. Antbuildz holds back 50% of used-equipment proceeds [S27]; ACM Africa says it does not certify condition at all [S24].",
])
M += [P("Disclosure caution: IronTread [S21], Assetshare [S41] and several platform scale figures are company or incubator self-descriptions carried by public pages. They are attributed, not independently audited.", "small"), PageBreak()]

# P6 — trust taxonomy
M += [P("3. Trust-mechanism taxonomy", "h1"),
      P("Trust mechanisms solve one of three failures: hidden defects (condition risk), non-payment or non-delivery (counterparty risk), and opaque pricing (valuation risk). Most platforms combine several; few publish the failure rate of any single mechanism."),
      cap(5, "Taxonomy, with a named public example and a finance-analyst caveat")]
M += [mk_table(["Mechanism", "What the buyer receives", "Named public example", "What it does NOT cover", "Analyst read"], [
 ["1. Third-party inspection report", "Component ratings, photos, functional tests; sometimes fluid lab analysis", "IronClad Assurance: 250+ inspectors averaging 20+ years' experience [S8]; reports are visible-condition only [S9]", "No load testing, digging or lifting; no latent defects [S9]", "Reduces condition uncertainty but is a snapshot, not a warranty"],
 ["2. Warranty / certified programme", "Post-sale repair cover for defined components and period", "Cat Certified Used: at least 12 months or specified hours [S38]; up to 140-point inspection [S39]", "Exclusions and dealer terms vary; not a general 'as-new' guarantee", "Transfers residual-value risk from buyer to seller/OEM"],
 ["3. Escrow / staged release", "Funds held or released in tranches after handover or assurance period", "Antbuildz: 50% of used-equipment price held back [S27]; Assetshare escrow on delivery [S41]", "Does not certify machine quality; disputes still need adjudication", "Most effective in cross-border and first-time-buyer deals"],
 ["4. AI condition / price scoring", "Algorithmically ranked condition or pricing signals", "Antbuildz describes itself as AI-powered [S26]; RB Global says IAA Buy Now uses ML pricing recommendations [S4]", "Platforms do not publish model validation or accuracy; 'AI' is a marketing label in several cases", "Treat as decision support, not evidence, until accuracy is disclosed"],
 ["5. Identity and reputation", "Verified-dealer badges, seller trust scores, reviews", "ACM Africa verified badge + trust score [S24]; Maquinalista CNPJ check [S22]; Machineryline seller reviews [S18]", "Review counts are rarely published; Trustpilot counts are all reviews, not verified purchases [S36][S37]", "Useful filter, weak substitute for inspection"],
 ["6. Price transparency / data", "Historical sale results, asking-price indexes, value tools", "Mascus sells Ritchie Bros. price-result access [S15]; Rouse value index covers 3–8-year-old machines [S5]", "Indices are category averages; they cannot price a specific machine's defects", "Supports bid discipline and financing decisions"],
 ], [25*mm, 30*mm, 34*mm, 26*mm, 23*mm]), PageBreak()]

# P7 — trust details
M += [P("3.1 How the trust stack changes the economics", "h2")]
M += bullets([
 "<b>Inspection converts an asset into a describable commodity.</b> IronPlanet's published process requires an inspector to visit the item, photograph it and rate key systems [S8]. That reduces the cost of remote bidding and widens the buyer pool. The legal limit matters: the policy states reports cover visible condition on inspection day, exclude load testing and latent defects, and disclaim any warranty that the machine will operate after delivery [S9].",
 "<b>Warranty is priced as a separate product.</b> Cat Certified Used offers at least 12 months of cover [S38] on a machine that has passed up to 140 inspection points [S39]. The buyer pays for that certainty through a certified-use price premium; the report does not quantify the premium because no public figure was found.",
 "<b>Escrow attacks payment risk, not mechanical risk.</b> Antbuildz's buy/sell agreement releases 80% of new-equipment proceeds at handover and 20% after its Assurance Period; for used equipment the split is 50/50 [S27]. South Africa's Assetshare uses escrow that releases funds when the machine reaches site [S41].",
 "<b>Claim discipline is part of the mechanism.</b> IronPlanet requires notice within one business day of receipt and only covers substantial inaccuracies in the report [S8][S9]. A first-year analyst should treat the claim window as an operating cost of trust, not a free guarantee.",
])
M += [P("3.2 What the evidence does not show", "h2"),
      P("No platform in this sample publishes a verified-purchase review count. Trustpilot's Ritchie Bros. profile displayed 227 reviews when checked [S36]; Google Play showed about 1,470 ratings for the MachineryTrader app [S16]. Neither number proves a verified transaction, and the appendix records them with that limitation. Fee schedules also move: IronPlanet states its buyer transaction fee is shown on each listing page rather than as one house tariff [S10], while a secondary source reports Ritchie Bros. US buyer fees of 10% up to USD 30,000, 5.5% to USD 75,000 and a flat USD 4,125 above that for auctions opening from August 2026 [S11]. Confirm any fee against the live lot before modelling a deal.", "body"),
      P("Worked fee example (analyst estimate): on a USD 50,000 Ritchie Bros. US lot using the published secondary schedule [S11], the buyer premium is 5.5% = USD 2,750, but the USD 3,000 minimum applies, so the buyer pays USD 53,000 before tax and documentation. The same arithmetic is the basis of the appendix fee table; it is a calculation, not a quote.", "note"),
      P("Trustpilot review counts are snapshot figures [S36][S37] and will change. They are used only to show that third-party reputation data exist, never as a proxy for transaction volume.", "small"), PageBreak()]

# P8 — demand drivers
M += [P("4. Demand-side driver analysis", "h1"),
      P("Demand for used equipment is derived demand: it follows infrastructure activity, replacement cycles and the availability of capital. Platforms grow when those forces push price-sensitive buyers toward transparent secondary supply."),
      cap(6, "Drivers, evidence and direction of impact on platform volumes")]
M += [mk_table(["Driver", "Public evidence", "Mechanism", "Impact on platform model", "Principal counterweight"], [
 ["Infrastructure pipeline", "NIP INR 111 lakh crore [S35]; India FY2024–25 capex INR 11.11tn = 3.4% of GDP [S33]; global need USD 94tn to 2040 with USD 15tn gap [S34]", "More projects → more machine hours → more resale lots", "Positive; underpins lot supply and buyer geography", "Project delays and state-level procurement friction"],
 ["Fleet ageing / replacement", "RDO reports longer working lives and tight supply of 1–2-year-old machines [S42]; Rouse indexes track 3–8-year-old assets [S5]", "Older fleets create liquid secondary inventory; scarce young units hold value", "Positive for listings; positive for price-data tools", "Oversupply of old units compresses resale values"],
 ["Emission regulation", "India CEV Stage V effective 1 Jan 2025; new-machine cost +12–15% [S32]; CEV Stage IV cost step-up cited at 8–15% [S33]", "New machines dearer → used and rental demand rises; old imports create compliance risk", "Mixed: more used demand, but verification burden and import restrictions", "Import rules such as ICEMA's Stage V request [S32]"],
 ["Financing availability", "RB Global offers loan-origination and appraisal services [S4][S5]; SaleMyMachine arranges bank/NBFC finance [S19]; India announced an INR 100 crore guarantee fund for collateral-free MSME machinery loans [S45]", "Credit converts enquiry into completed sale", "Positive; finance attach raises conversion and take rate", "Higher rates raise holding cost for dealers"],
 ["Cross-border price discovery", "Mascus operates 43 sites in 30+ languages [S12]; Machineryline spans 80 countries [S18]; SEA used-CE market USD 1.83bn in 2024 [S40]", "Buyers compare global inventory; exports absorb local surplus", "Positive for multilingual platforms and logistics add-ons", "Shipping cost, duties and age-import limits"],
 ["Rental / mechanisation", "Antbuildz began as a rental marketplace [S26]; India new CE units forecast 91,800 (2024) to 106,200 (2026) [S35]", "Rental fleets renew machines and resell them on schedule", "Positive; creates recurring, high-quality used supply", "Utilisation drops if construction slows"],
 ], [24*mm, 38*mm, 26*mm, 28*mm, 22*mm]), PageBreak()]

# P9 — method
M += [P("5. Scenario-based growth forecast, 2024–2027", "h1"),
      P("The forecast is deliberately narrow: it models value flowing through heavy-equipment auction platforms, not the whole used-equipment market. That avoids double counting dealer-to-dealer resale. The base is a published third-party estimate, and the scenarios are analyst estimates."),
      P("5.1 Method", "h2"),
      P("Step 1 — take the 2024 global heavy-equipment auction-platform market of USD 10.2bn [S3]. Step 2 — adopt the same source's 7.4% CAGR as the base case, then set a bear case 3.4pp below (4.0%) and a bull case 2.6pp above (10.0%). The band brackets the 5.8% used-equipment CAGR in [S1][S2] and the faster digital-adoption narrative in [S3]. Step 3 — compound the base for three years to 2027. Step 4 — cross-check implied share of the total used-equipment market, grown at 5.8% from USD 122.4bn [S1]. All outputs are analyst estimates."),
      cap(7, "Scenario inputs — analyst estimate; inputs are public, outputs are calculated")]
M += [mk_table(["Input", "Bear", "Base", "Bull", "Basis"], [
 ["2024 platform GMV (USD bn)", "10.2", "10.2", "10.2", "Published estimate [S3]"],
 ["2024–2027 CAGR", "4.0%", "7.4%", "10.0%", "Base from [S3]; band is analyst estimate"],
 ["Total used-equipment market CAGR for cross-check", "5.8%", "5.8%", "5.8%", "Published [S1][S2]"],
 ["2024 used-equipment base (USD bn)", "122.4", "122.4", "122.4", "Conservative end of published range [S1]"],
 ["Model form", "GMV_t = GMV_2024 × (1+g)^t", "same", "same", "Standard compounding; t = 1…3"],
 ], [44*mm, 18*mm, 18*mm, 18*mm, 40*mm])]
M += [P("Assumptions and limitations", "h2")]
M += bullets([
 "Auction-platform GMV is used as a proxy for digitally intermediated used-equipment value. Listings-only portals (Mascus, MachineryTrader, Machineryline) monetise ads rather than GMV, so their activity is partly outside this measure [S14][S17][S18].",
 "The 7.4% base CAGR comes from a single third-party report covering all heavy equipment, not construction alone [S3]. A construction-only cut could grow faster or slower; no public split was found.",
 "The cross-check uses the lower of two 2024 used-equipment baselines [S1][S2]. Using USD 136.9bn [S2] would lower implied platform share by roughly 1.1 percentage points.",
 "No exchange-rate, inflation or country-weighting adjustment is made; figures are nominal USD as published by the sources.",
])
M += [P("Because the inputs are third-party estimates with different definitions, the scenario band is an ordering of outcomes, not a probability distribution. It should not be used as a valuation without a primary-data bridge.", "small"), PageBreak()]

# P10 — forecast results + risks
M += [P("5.2 Scenario results", "h2"),
      cap(8, "Projected auction-platform GMV, 2024–2027 (USD billion; analyst estimate)")]
M += [mk_table(["Year", "Bear (4.0%)", "Base (7.4%)", "Bull (10.0%)", "Base case implied share of used-equipment market"], [
 ["2024", "10.20", "10.20", "10.20", "8.3%"],
 ["2025", "10.61", "10.95", "11.22", "8.4%"],
 ["2026", "11.03", "11.76", "12.34", "8.6%"],
 ["2027", "11.47", "12.63", "13.57", "8.7%"],
 ], [22*mm, 30*mm, 30*mm, 30*mm, CW-112*mm], align_right=(1,2,3,4))]
M += [P("Calculation check (analyst estimate): 10.2 × 1.074³ = 12.63. Cross-check denominator: 122.4 × 1.058³ = 145.1, so 12.63 ÷ 145.1 = 8.7%. Bear 2027 = 10.2 × 1.04³ = 11.47; bull = 10.2 × 1.10³ = 13.57. The 2027 spread is USD 2.1bn, about 16% of the base case.", "small"),
      P("5.3 Interpretation", "h2")]
M += bullets([
 "<b>Base case:</b> platforms grow faster than the overall used market (7.4% vs 5.8% [S1][S3]) but remain under 9% of used-equipment value. Most transactions still clear through dealers, brokers and informal networks.",
 "<b>Bull case:</b> requires inspection and escrow to become standard outside the premium auctioneers, plus wider acceptance of cross-border digital buying. Antbuildz's staged-release model [S27] and ACM Africa's continental reach [S24] are early examples.",
 "<b>Bear case:</b> emission-related import restrictions [S32], weak infrastructure awards, or a fall in used values [S42] reduce lot volumes and buyer leverage.",
])
M += [cap(9, "Evidence quality and key forecast risks")]
M += [mk_table(["Risk", "Evidence status", "Effect on forecast", "Mitigation / watch item"], [
 ["Market-size definitions differ", "Two 2024 baselines: USD 122.4bn [S1] and USD 136.9bn [S2]", "Changes implied share, not the platform GMV path", "Report range; do not blend"],
 ["Platform-only GTV undisclosed", "RB Global reports group and sector GTV, not IronPlanet-alone [S6]", "Cannot verify base-case split by brand", "Use audited sector totals only"],
 ["Regulatory tightening on used imports", "ICEMA request for mandatory Stage V on imports [S32]", "Lower bull-case probability in India", "Track import rules and CEV Stage V enforcement"],
 ["Fee schedules move by lot and date", "IronPlanet per-lot fee [S10]; Ritchie Bros. schedule from secondary source [S11]", "Changes take-rate assumptions, not GMV", "Re-check live terms before any transaction model"],
 ], [38*mm, 45*mm, 38*mm, CW-121*mm]), PageBreak()]

# P11 — conclusion + refs part 1
M += [P("6. Conclusion", "h1"),
      P("The competitive frontier is not inventory count; it is the credibility of the condition description attached to a remote bid. RB Global's auction brands set the standard with physical inspection and data services [S4][S8], OEM programmes add warranty [S38], and entrants in Africa and Southeast Asia combine reach with identity checks or held-back payments [S24][S27]. For a finance analyst, the practical split is clear: listing platforms sell advertising; auction platforms sell transaction certainty and charge a buyer premium; managed marketplaces sell trust and take a success fee. The 2027 base case of USD 12.6bn (analyst estimate) leaves room for several regional platforms to grow without displacing the incumbents."),
      P("References", "h1"),
      P("All URLs below were accessed during public web research for this report. Source numbers match the in-text brackets and the appendix source index.", "small")]
refs_items = list(SOURCES.items())
def refs_block(items):
    return [Paragraph("[%s] %s <font size=6.3 color='#445566'>%s</font>" % (k, escape(v[0]), escape(v[1])), S["tiny"]) for k, v in items]
M += refs_block(refs_items[:22])
M += [PageBreak()]
# P12 — refs part 2
M += [P("References (continued)", "h1")]
M += refs_block(refs_items[22:])
M += [Spacer(1, 4*mm), P("End of main report. Companion file: bountix_%s_appendix.pdf (two pages)." % BID, "note")]

main_doc = doc_template(os.path.join(OUT, "bountix_%s.pdf" % BID), TITLE)
main_doc.build(M)

# ----------------------------------------------------------------------------
# APPENDIX — exactly two pages
# ----------------------------------------------------------------------------
PLATFORMS = [
 ("MachineryTrader", "Classified listings; dealer subscription", "Not published; third-party est. USD 99–299/listing/month; no sale commission [S17]", "US; international listings", "1,470 Google Play ratings (all ratings, not verified purchases) [S16]", "S16,S17,S44"),
 ("IronPlanet", "Timed online auction / buy now", "Buyer fee per lot; 2.95% card fee [S10]; seller commission by quote", "Global", "n/d — Trustpilot profile found, total not captured [S37]", "S8,S9,S10,S37"),
 ("Ritchie Bros. Auction", "Live unreserved auction + online bid", "Buyer fee 10%≤USD30k; 5.5% to USD75k; flat USD4,125 above (secondary) [S11]", "~170 countries [S4]", "227 Trustpilot reviews (all reviews; includes Verified labels) [S36]", "S4,S5,S6,S11,S36"),
 ("Mascus", "Fixed-price listing / dealer portal", "Monthly or per-ad from price list [S14]; secondary est. EUR50–300/month [S43]", "43 sites; 27 offices; 30+ languages [S12]", "n/d — no verified-review count published", "S12,S13,S14,S15,S43"),
 ("Machineryline", "Classified ads; PRO dealer packages", "Free ad entry; PRO price not published [S18]", "80 countries, 5 continents [S18]", "n/d — seller reviews offered, count not published [S18]", "S18"),
 ("HeavyMart", "Used-equipment listings", "Not published", "Asia; Singapore seller base [S31]", "n/d — testimonials only [S31]", "S31"),
 ("Cat Used / Certified Used", "OEM/dealer certified resale", "Dealer-managed; no public tariff", "Global dealer network [S38]", "n/a — dealer channel", "S38,S39"),
 ("SaleMyMachine.com", "Managed listing + inspection/finance", "Not published", "India, 35 states/UTs [S19]", "n/d — no verified-review count published", "S19,S20"),
 ("IronTread", "Managed marketplace; auction/direct/rental", "Not published", "India [S21]", "n/d — no verified-review count published", "S21"),
 ("Maquinalista", "Listings + 'send proposal' leads", "Not published", "Brazil [S22]", "n/d — CNPJ check stated; no review count [S22]", "S22"),
 ("Elebbre", "Owned inventory + auctions", "Not published", "Brazil, Chile, Peru [S23]", "n/d — no verified-review count published", "S23"),
 ("ACM Africa", "Free classifieds + dealer tiers + auctions", "Zero commission; R599 / R999 / R2,499 per month [S24]", "All 54 African countries [S24]", "n/d — trust score exists, count not published [S24]", "S24,S25"),
 ("Antbuildz", "Rental + buy/sell marketplace", "2.5% new / 5% used transaction fee [S27]; free listings [S29]", "SG, MY, PH, ID, TH, VN [S26]", "n/d — listings reviewed in 24h; no review count [S29]", "S26,S27,S28,S29"),
 ("Bruto Brasil", "Marketplace + graded quality seal", "Not published", "Brazil [S30]", "n/d — no verified-review count published", "S30"),
 ("Assetshare", "Rental marketplace with escrow", "Not published", "South Africa [S41]", "n/d — no verified-review count published", "S41"),
]

A = []
A += [P("Raw data appendix — platform-level evidence table", "h1"),
      P("Companion to main report, bounty ID " + BID + ". Table A1 is a raw extract: figures are copied or minimally paraphrased from the cited public pages. “n/d” means no public figure was found; it is not zero. “est.” marks a third-party estimate, not a platform tariff.", "small"),
      cap("A1", "Raw data table — platform, model, fees, regions and verified-review count")]
rows = []
for i, (name, model, fees, regions, reviews, src) in enumerate(PLATFORMS, 1):
    rows.append([str(i), name, model, fees, regions, reviews, src])
A += [mk_table(["#", "Platform", "Model", "Fees", "Regions", "Verified-review count (public)", "Source"],
               rows, [6*mm, 20*mm, 24*mm, 30*mm, 20*mm, 28*mm, 10*mm], font=5.7)]
A += [Spacer(1, 2*mm), PageBreak()]
A += [P("Appendix notes, worked examples and source index", "h1"),
      cap("A2", "Field definitions and calculation examples")]
A += [mk_table(["Field", "Definition / example"], [
 ["Model", "How value is exchanged: listing (advertising fee), auction (buyer premium + seller commission), or managed (success fee / held-back payment)."],
 ["Fees", "Seller-side unless labelled buyer fee. 'Not published' = no public tariff found in the cited source."],
 ["Regions", "Platform's own stated coverage; not a count of completed transactions."],
 ["Verified-review count", "Public count of reviews labelled Verified by a third party. No such count was found; n/d records that fact. Third-party totals are listed with their type."],
 ["Worked buyer fee — analyst estimate", "USD 50,000 Ritchie Bros. US lot: 5.5% × 50,000 = 2,750, but USD 3,000 minimum applies → buyer pays USD 53,000 before tax/docs using [S11] schedule."],
 ["Worked Antbuildz fee — analyst estimate", "USD 20,000 used-equipment sale: 5% × 20,000 = USD 1,000 fee [S27]; USD 10,000 released at handover, USD 10,000 after Assurance Period."],
 ["Worked forecast — analyst estimate", "10.2 × 1.074³ = 12.63 (USD bn) base-case 2027 platform GMV; source input [S3]."],
 ], [42*mm, CW-42*mm])]
A += [P("Caveats: Trustpilot totals are all reviews, not verified-purchase counts [S36][S37]; Google Play ratings are app ratings [S16]. Ritchie Bros. percentages come from a secondary fee source [S11]; IronPlanet fees are per lot [S10].", "small"),
      Spacer(1, 2*mm),
      P("Selected full source URLs used in this appendix (all public; complete register with titles is in the main report, pages 11–12):", "small")]
key_ids = ["S3","S6","S10","S11","S12","S14","S16","S17","S18","S19","S22","S24","S27","S30","S36","S41"]
for k in key_ids:
    A += [Paragraph("[%s] %s" % (k, escape(SOURCES[k][1])), S["tiny"])]
A += [P("Appendix compiled from public pages only. No credential, account or internal pipeline file was read or used.", "small")]

app_doc = doc_template(os.path.join(OUT, "bountix_%s_appendix.pdf" % BID), "Raw data appendix — " + BID)
app_doc.build(A)

# ----------------------------------------------------------------------------
# CSV
# ----------------------------------------------------------------------------
csv_path = os.path.join(OUT, "bountix_%s_data.csv" % BID)
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["platform","model","fees","regions","verified_review_count_public","source_ids"])
    for r in PLATFORMS:
        w.writerow(r)
    w.writerow([])
    w.writerow(["source_id","title","url"])
    for k, v in SOURCES.items():
        w.writerow([k, v[0], v[1]])
print("built", os.path.join(OUT, "bountix_%s.pdf" % BID))
print("built", os.path.join(OUT, "bountix_%s_appendix.pdf" % BID))
print("built", csv_path)
