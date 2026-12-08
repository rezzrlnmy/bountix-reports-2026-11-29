#!/usr/bin/env python3
"""Build the Bountix market-entry report for bounty cmxe2y28k076fmh4nkhx001xl."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate)

OUT = "/root/bountix-repo/bountix_cmx2y28k076fmh4nkhx001xl.pdf"
F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("D", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DI", F + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DBI", F + "DejaVuSans-BoldOblique.ttf"))

NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#0E6B6B")
LIGHT = colors.HexColor("#EEF3F6")
LIGHT2 = colors.HexColor("#F7F9FA")
GREY = colors.HexColor("#5B6770")
GRID = colors.HexColor("#C9D2D8")

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["BodyText"], fontName="D", fontSize=9.1, leading=12.6,
                     alignment=TA_JUSTIFY, spaceAfter=5)
small = ParagraphStyle("small", parent=body, fontSize=7.4, leading=9.8, alignment=TA_LEFT, spaceAfter=2)
tiny = ParagraphStyle("tiny", parent=small, fontSize=6.7, leading=8.6, textColor=GREY)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="DB", fontSize=17, leading=21,
                   textColor=NAVY, spaceBefore=2, spaceAfter=7)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="DB", fontSize=12.2, leading=15,
                   textColor=TEAL, spaceBefore=8, spaceAfter=4)
h3 = ParagraphStyle("h3", parent=ss["Heading3"], fontName="DB", fontSize=10.2, leading=13,
                   textColor=NAVY, spaceBefore=6, spaceAfter=3)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=10, bulletIndent=2, spaceAfter=2.5)
cell = ParagraphStyle("cell", parent=small, fontSize=7.1, leading=9.0, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="DB")
cellc = ParagraphStyle("cellc", parent=cell, alignment=TA_CENTER)
title = ParagraphStyle("title", parent=ss["Title"], fontName="DB", fontSize=25, leading=30,
                      textColor=NAVY, alignment=TA_LEFT, spaceAfter=8)
subtitle = ParagraphStyle("subtitle", parent=body, fontSize=12.4, leading=16.5, textColor=TEAL,
                         alignment=TA_LEFT, spaceAfter=14)
covermeta = ParagraphStyle("covermeta", parent=small, fontSize=9.0, leading=13)
quote = ParagraphStyle("quote", parent=body, fontSize=9.6, leading=13.4, leftIndent=10,
                      rightIndent=10, textColor=NAVY)


def P(t, s=body):
    return Paragraph(t, s)


def B(items):
    return [Paragraph(t, bullet, bulletText="•") for t in items]


def table(data, widths, header=True, font=7.0, pad=3.2):
    rows = []
    for i, r in enumerate(data):
        rows.append([Paragraph(str(c), cellb if (header and i == 0) else cell) for c in r])
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.35, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]
        for i in range(1, len(rows)):
            if i % 2 == 0:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT2))
    t.setStyle(TableStyle(cmds))
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(GRID)
    canvas.setLineWidth(0.4)
    canvas.line(17 * mm, 16 * mm, 193 * mm, 16 * mm)
    canvas.setFont("D", 7)
    canvas.setFillColor(GREY)
    canvas.drawString(17 * mm, 11.5 * mm, "Market-entry study: cross-border e-commerce fulfillment")
    canvas.drawRightString(193 * mm, 11.5 * mm, "Bountix order cmxe305xd0779mh4n02kma873  |  08 Dec 2026")
    canvas.restoreState()


def cover_bg(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
    canvas.setFillColor(TEAL)
    canvas.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, stroke=0, fill=1)
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], 8 * mm, stroke=0, fill=1)
    canvas.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=17 * mm, rightMargin=17 * mm,
                     topMargin=18 * mm, bottomMargin=20 * mm,
                     title="Cross-border e-commerce fulfillment market-entry study",
                     author="Independent market research", subject="Bountix bounty cmxe2y28k076fmh4nkhx001xl")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame], onPage=cover_bg),
    PageTemplate(id="main", frames=[frame], onPage=header_footer),
])

S = []
S.append(NextPageTemplate("main"))
S.append(Spacer(1, 8 * mm))
S.append(P("Market-entry study", ParagraphStyle("k", parent=body, fontName="DB", fontSize=9,
              textColor=TEAL, spaceAfter=4)))
S.append(P("Cross-border e-commerce fulfillment<br/>for small manufacturers", title))
S.append(P("Three active regional corridors, five benchmarked fulfillment partners per corridor, and a cost model built for a pilot", subtitle))
S.append(P("<b>Bounty</b> cmxe2y28k076fmh4nkhx001xl &nbsp;&nbsp;|&nbsp;&nbsp; <b>Order</b> cmxe305xd0779mh4n02kma873<br/>"
          "<b>Prepared</b> 8 December 2026 &nbsp;&nbsp;|&nbsp;&nbsp; <b>Scope</b> Vietnam → EU, India → UAE, Brazil → Chile<br/>"
          "<b>Sources</b> Public regulatory, customs and trade sources dated 2024-2026; all market figures attributed.", covermeta))
S.append(Spacer(1, 10 * mm))
S.append(P("<b>How to read this report.</b> The report separates three things that are often mixed together: what the market is, what the destination rules allow, and what it costs to serve a small order. The cost model is a planning tool, not a carrier quote. Provider scores are analyst judgments against five explicit criteria; the underlying lane and service facts are sourced in Appendix A. Where a figure is an estimate, the basis is stated.", body))
S.append(P("<b>Bottom line.</b> India → UAE is the strongest first pilot: the India-UAE CEPA gives duty elimination on 97% of UAE tariff lines covering 99% of Indian exports, the de minimis is USD 270, and a regional specialist (Aramex) scores highest on lane fit. Vietnam → EU has the largest absolute trade flow and a clear FTA path, but the new EUR 3 item duty and the 2028 IOSS/Customs Data Hub change make it a later, higher-compliance step. Brazil → Chile has the lowest planned landed cost and a clean USD 500 low-value regime, but the smallest flow of the three and a platform-dependent last-mile market.", body))
S.append(Spacer(1, 5 * mm))
S.append(P("Key findings", h3))
S.extend(B([
    "<b>Scale is not the same as ease.</b> The EU received close to 5.9 billion low-value e-commerce items in 2025, four times the 2022 volume, yet about 90% originated from China. Volume alone does not open a corridor; origin rules and de minimis design do.",
    "<b>Customs has changed the economics.</b> From 1 July 2026 the EU charges a temporary EUR 3 duty per item on consignments up to EUR 150 and removes the EUR 150 duty exemption. The IOSS EUR 150 threshold is removed from 1 July 2028, when the Customs Data Hub becomes mandatory for e-commerce.",
    "<b>De minimis is a pricing lever, not a detail.</b> The UAE applies a USD 270 de minimis (5% VAT only below it; 5% duty plus 5% VAT above it). Chile moved its low-value threshold to USD 500 and, for registered sellers, collects 19% VAT at checkout with no duty.",
    "<b>Freight is the largest variable cost.</b> In the model, a 1 kg / USD 100 order carries USD 12-28 of economy freight and USD 5-9 of last-mile. Express air can add USD 25-55 and turns a viable order into a loss-making one below about USD 250.",
    "<b>VAT treatment is a cash-flow decision.</b> Under IOSS, the Chilean simplified regime or a marketplace-deemed-supplier model, VAT is collected at checkout and remitted. Without that registration, the same VAT becomes a seller-borne cost and can add 19-20% to the order.",
    "<b>Provider choice is corridor-specific.</b> Aramex leads India → UAE on coverage, customs and integration. DHL leads the EU lane on reach and duty handling. Mercado Envíos leads Brazil → Chile on platform-integrated fulfillment, but is not a general-purpose cross-border carrier.",
]))
S.append(PageBreak())

# ---------------- Executive summary / contents ----------------
S.append(P("Executive summary", h1))
S.append(P("Small manufacturers in emerging economies can sell internationally, but the binding constraints are now rules and service design rather than demand. This study maps three corridors that are geographically distinct and legally distinct: Vietnam to the EU (FTA, high compliance), India to the UAE (CEPA, low de minimis), and Brazil to Chile (Mercosur/ACE, low-value VAT reform). For each it sets out the trade base, the duty and VAT treatment, the onboarding sequence, a five-provider benchmark and a pilot recommendation.", body))
S.append(P("The central finding is that a single fulfilment model does not fit all three. The EU corridor rewards compliance-first, consolidated shipping and an IOSS-ready operating model. The UAE corridor rewards a regional specialist with pre-clearance and COD capability. The Chile corridor rewards a low-value registration path and a platform that can absorb last-mile complexity.", body))
S.append(P("Scope and method", h2))
S.append(P("The study covers physical goods sold B2C from a small manufacturer or exporter to consumers in the destination country. It excludes B2B projects, digital services, cross-border returns in depth (they are modelled as a reserve), and carrier rate negotiations. The cost model uses one representative parcel: 1 kg actual, 40 x 30 x 20 cm, USD 100 of goods, DDP to the consumer, with VAT pass-through where the destination regime allows it. A USD 200 case is shown as a sensitivity. Provider scores use five criteria, each 1-5: lane coverage, customs/DDP capability, last-mile density, integration/API fit, and minimum-volume flexibility.", body))
S.append(P("Decision summary", h2))
S.append(table([
    ["Corridor", "Best first move", "Why", "Pilot gate"],
    ["India → UAE", "Start with Aramex or DHL on CEPA-originating goods", "CEPA covers 97% of lines / 99% of value; USD 270 de minimis; Aramex scores 25/25", "200 orders, 4 weeks, cost per order within model ±10%"],
    ["Vietnam → EU", "Prepare IOSS/EORI and EVFTA origin, then consolidated air", "Largest flow but EUR 3 item duty and 2028 hub; express is uneconomic at low AOV", "IOSS live, 3 SKUs, origin documents, 100 orders"],
    ["Brazil → Chile", "Test via Mercado Envíos with a registered SII user number", "USD 500 low-value path at 19% VAT, no duty; smallest flow, platform-dependent", "50 orders, 3 weeks, returns and delivery-time data"],
], [27 * mm, 45 * mm, 63 * mm, 40 * mm], font=7.0))
S.append(Spacer(1, 4 * mm))
S.append(P("What would change the recommendation", h2))
S.extend(B([
    "A change to the EU 2028 IOSS timeline or a different Data Hub start date would move the Vietnam case earlier or later.",
    "A UAE government change to the USD 270 de minimis or the 5% duty base would alter the UAE landing cost; the model would need re-basing, not a new narrative.",
    "If the pilot's measured freight is more than 20% above the planning range, the case should switch from express to a consolidator or postal product before scaling.",
]))
S.append(PageBreak())

# ---------------- Market context and method ----------------
S.append(P("1. Market context and method", h1))
S.append(P("1.1 The opportunity is large, but the parcel mix is dominated by a few origins", h2))
S.append(P("Global cross-border e-commerce revenue is estimated at USD 1,135 billion in 2025, rising to USD 1,209 billion in 2026, a 7.7% compound annual growth rate for 2023-2026 (ECDB, 2026). That is a large market, but the EU's low-value parcel stream is unusually concentrated: at the end of 2025 the EU had taken in close to 5.9 billion low-value items, four times the 2022 volume, and over 90% originated from China. Those items were about 97% of parcel volume but only about 2.1% of import value, with an average item value below EUR 9 (European Commission, 2026).", body))
S.append(P("The practical implication for a small manufacturer is that winning EU e-commerce is not a matter of sending more parcels from a low-cost country. It is a matter of meeting origin, documentation and compliance requirements that China's scale advantages do not automatically satisfy. The three corridors in this study were chosen to show three different answers: an FTA corridor with a large flow (Vietnam-EU), a CEPA corridor with a low de minimis and a regional specialist (India-UAE), and a low-value VAT reform corridor with a small but clean regime (Brazil-Chile).", body))
S.append(P("1.2 Corridor trade base", h2))
S.append(table([
    ["Corridor", "2025 trade base", "Direction and relevance", "Why it is in the study"],
    ["Vietnam → EU", "EUR 76.047bn total EU-Vietnam goods trade in 2025; EU imports from Vietnam EUR 63.873bn; Vietnam exports to the EU above USD 56bn (Vietnam Customs via MOIT; EC factsheet)", "Large, diversified; textiles, furniture, electronics, footwear", "FTA corridor with real scale and a rules-of-origin test"],
    ["India → UAE", "USD 101.25bn bilateral merchandise trade in FY 2025-26; non-oil trade USD 76.2bn; India exports to UAE USD 37.36bn", "Large, energy-heavy but labour-intensive lines also present", "CEPA corridor with a regional specialist and a low de minimis"],
    ["Brazil → Chile", "USD 12.0bn bilateral goods trade in 2025; Brazil exports USD 7.2bn, Chile exports USD 4.9bn", "Small, complementary; agri-food, machinery, consumer goods", "Low-value VAT reform corridor with a clear USD 500 rule"],
], [24 * mm, 52 * mm, 44 * mm, 55 * mm], font=6.9))
S.append(Spacer(1, 2 * mm))
S.append(P("Sources: European Commission, EU trade relations with Viet Nam (2025 factsheet); Vietnam Ministry of Industry and Trade (2026); Press Information Bureau, India-UAE trade (FY 2025-26); Brazilian/Chilean customs data as reported for 2025. Figures are bilateral goods trade, not e-commerce-specific; they establish the prize, not the parcel volume.", tiny))
S.append(PageBreak())
S.append(P("1.3 Method and cost model", h2))
S.append(P("The report uses a transparent cost model rather than a carrier quote. The representative order is 1 kg, 40 x 30 x 20 cm, USD 100 of goods, DDP, with VAT collected at checkout where a registration path exists. Components are goods value, freight, duty, last-mile, pick/pack, returns reserve and VAT. Freight is a planning range: USD 15-28 for economy/consolidated air, USD 40-75 for express air, with the Vietnam-EU express case anchored to the published 2026 DHL Express 1 kg Vietnam export rate (Zone 5) of VND 1,936,300, converted at an assumed 26,000 VND/USD to about USD 74.5. The other express figures are planning ranges, not quotes. Duty is 0% where the relevant FTA/CEPA/ACE origin applies, and the non-originating rate is shown as a sensitivity. VAT is shown separately as pass-through or seller-borne.", body))
S.append(table([
    ["Cost component", "Vietnam → EU", "India → UAE", "Brazil → Chile", "Basis"],
    ["Economy freight (1 kg)", "USD 18-28", "USD 16-24", "USD 12-20", "Planning range; 15-30% of revenue benchmark"],
    ["Express freight (1 kg)", "USD 60-90 (DHL 1 kg: ~USD 74.5)", "USD 40-60", "USD 30-50", "Published rate anchor for EU; planning for others"],
    ["Duty, base case", "0% with EVFTA origin; 12% if not", "0% with CEPA origin; 5% if not", "0% up to USD 500; 6% above", "FTA/CEPA/ACE; non-originating sensitivity"],
    ["VAT", "20%; pass-through via IOSS", "5%; pass-through via registration", "19%; pass-through via SII simplified regime", "Destination standard rates"],
    ["Last-mile", "USD 7-12", "USD 6-10", "USD 5-9", "Planning range for urban/suburban"],
    ["Pick/pack", "USD 2.00-3.00", "USD 2.00-3.00", "USD 2.00-3.00", "Planning range"],
    ["Returns reserve", "5% of goods value", "5% of goods value", "5% of goods value", "Assumption for B2C e-commerce"],
], [32 * mm, 36 * mm, 36 * mm, 36 * mm, 31 * mm], font=6.8))
S.append(Spacer(1, 2 * mm))
S.append(P("The model is deliberately simple so that a pilot can measure the same buckets: freight, duty, last-mile, pick/pack, returns and tax treatment. It does not include payment fees, marketplace commissions, returns processing beyond the reserve, or currency conversion. Those are material at scale and should be added in the pilot's actuals.", small))
S.append(PageBreak())

# ---------------- Corridor 1 ----------------
S.append(P("2. Corridor 1: Vietnam to the European Union", h1))
S.append(P("2.1 Market and route logic", h2))
S.append(P("The EU is Vietnam's largest goods market in ASEAN and the EU's 14th largest goods partner. In 2025, two-way goods trade was EUR 76.047 billion, with EU imports from Vietnam at EUR 63.873 billion and an EU deficit of EUR 51.700 billion. Vietnam's own customs figure is higher in USD terms: more than USD 73.8 billion of two-way trade in 2025 and exports to the EU above USD 56 billion, up about 8.6% year on year. The product mix is broad, but the most relevant lines for a small manufacturer are textiles and apparel, footwear, furniture and selected electronics accessories.", body))
S.append(P("The route logic is air-first for speed and consolidation-first for cost. A 1 kg express parcel from Vietnam to a major EU hub is expensive: the published 2026 DHL Express Vietnam export rate for 1 kg in Zone 5 is VND 1,936,300, about USD 74.5 at an assumed 26,000 VND/USD. That is a 74% add-on to a USD 100 order before duty, last-mile or pick/pack. The corridor therefore works only with either a higher average order value, consolidated shipments, or a postal/economy product. The EU's 5.9 billion-item low-value stream shows that volume is available, but it is China-dominated and price-led; a Vietnamese seller must differentiate on origin, compliance or product, not on being another cheap parcel.", body))
S.append(P("2.2 Customs and VAT: the 2026-2028 sequence", h2))
S.append(table([
    ["Date", "Rule", "Consequence for a small seller"],
    ["1 Jul 2026", "EUR 150 customs duty exemption removed; temporary EUR 3 duty per item on consignments up to EUR 150 (Council Reg. (EU) 2026/382)", "A USD 100 order now attracts EUR 3 per item, not zero duty. Platforms/sellers become responsible for duty and compliance."],
    ["From 1 Jul 2026", "IOSS used for distance sales; VAT collected at checkout instead of at import", "VAT is a pass-through if the seller uses IOSS or the platform is deemed supplier. Without it, import VAT can be seller-borne."],
    ["9 Nov 2026", "Council general approach to remove the EUR 150 IOSS threshold", "Prepares the single-registration model for all values, not just consignments under EUR 150."],
    ["1 Jul 2028", "IOSS threshold removal and mandatory EU Customs Data Hub for e-commerce, when the Hub is operational", "The operating model must be ready to file through the Data Hub and to treat the platform as deemed supplier for all goods."],
], [22 * mm, 70 * mm, 83 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("The EUR 3 duty is temporary until the Data Hub regime applies; the underlying removal of the EUR 150 duty exemption is permanent. For a seller, the practical sequence is: classify the goods, confirm EVFTA origin, register for IOSS or use a platform that is deemed supplier, price VAT into the checkout, and prepare for Data Hub filing from 2028. The EU General Product Safety Regulation adds a separate requirement: a non-EU manufacturer needs an EU responsible person, and online listings must show the manufacturer and responsible-person details, product identification and warnings in the local language. CE marking applies only where sector-specific harmonisation law requires it; GPSR does not itself introduce CE marking.", body))
S.append(P("2.3 Provider benchmark (five per corridor)", h2))
S.append(table([
    ["Provider", "Lane / service fit", "Customs and tax", "Last mile and integration", "Score /25"],
    ["DHL", "DHL Parcel International Direct/Standard; 37 key e-commerce markets; door-to-door express and economy", "Duty & tax management; IOSS-compatible filing; DDP/DDU options", "Global network; MyDHL+ APIs; strong EU carrier network", "23"],
    ["FedEx", "International Priority and International Economy export/import; 2026 list rates; door-to-door", "Import/export clearance; duty and tax handling via service options", "Broad EU reach; API/rate tools; strong for higher-value parcels", "22"],
    ["Kuehne + Nagel", "Cross-border e-commerce logistics; air/ocean/road; B2B and B2C flows", "Forwarding and clearance; DDP capability", "Less last-mile density than local specialists; strong integration for larger volumes", "20"],
    ["DSV", "eCommerce and forwarding; DB Schenker integration; Jebel Ali and European warehouse base", "Clearance and customs services; DDP options", "Warehouse/network strength; last-mile through partners", "17"],
    ["Maersk", "Integrated cross-border e-commerce logistics; returns management", "Clearance and compliance through forwarder network", "Parcel reach narrower than express specialists; integration limited", "15"],
], [24 * mm, 48 * mm, 48 * mm, 60 * mm, 15 * mm], font=6.8))
S.append(Spacer(1, 2 * mm))
S.append(P("Scores are analyst assessments against five 1-5 criteria (coverage, customs/DDP, last-mile, integration, flexibility). They are not contractual ratings. DHL and FedEx are the safe express benchmarks; Kuehne + Nagel and DSV are stronger when the order consolidates to a pallet or a higher volume; Maersk is useful for integrated freight but not the default for a 1 kg parcel.", small))
S.append(P("2.4 Cost model for the EU corridor", h2))
S.append(table([
    ["Line item", "Economy, VAT pass-through", "Express, VAT pass-through", "Economy, VAT seller-borne"],
    ["Goods value", "100.00", "100.00", "100.00"],
    ["Freight", "22.00", "75.00", "22.00"],
    ["Duty (EVFTA origin)", "0.00", "0.00", "0.00"],
    ["Last-mile + pick/pack", "11.50", "11.50", "11.50"],
    ["Returns reserve", "5.00", "5.00", "5.00"],
    ["VAT at 20% on goods + freight", "0.00 (collected)", "0.00 (collected)", "24.40"],
    ["Total seller-side cost (incl. goods)", "138.50", "191.50", "162.90"],
    ["Logistics + compliance cost (excl. goods)", "38.50", "91.50", "62.90"],
    ["Logistics + compliance as % of goods value", "38.5%", "91.5%", "62.9%"],
    ["At USD 200 goods, same freight/last-mile", "21.8%", "48.3%", "44.0%"],
], [55 * mm, 40 * mm, 40 * mm, 40 * mm], font=7.2))
S.append(Spacer(1, 2 * mm))
S.append(P("The EU corridor is not a low-AOV business on express. At USD 100, express consumes 91.5% of goods value before payment fees and returns processing. The viable path is consolidated economy with an average order value above about USD 150, or a marketplace subsidy. At USD 200, the same economy model falls to 21.8%, which is within a normal cross-border logistics range. The 12% non-originating duty sensitivity adds USD 12: the pre-VAT logistics load rises from 38.5% to 50.5%, and the seller-borne total including VAT is 62.9% at USD 100. Origin documentation is therefore not an administrative nicety; it is the difference between a viable and an unviable logistics load.", body))
S.append(P("2.5 Onboarding and pilot recommendation", h2))
S.append(table([
    ["Step", "Action", "Evidence / note"],
    ["1", "Entity, EORI and customs representation", "An EU-established importer of record or a fulfilment provider with EORI; non-EU seller needs an EU responsible person for GPSR."],
    ["2", "VAT and IOSS", "Register for IOSS, or confirm the marketplace is deemed supplier. Without this, VAT is collected at import and can be seller-borne."],
    ["3", "Product compliance", "GPSR responsible person, technical documentation, warnings, language; CE/other directives only where applicable."],
    ["4", "Origin and classification", "HS classification; EVFTA proof of origin (EUR.1 or supplier's declaration as applicable); verify the HS-level staging and fabric-forward rule."],
    ["5", "Data Hub readiness", "Design the filing and reconciliation process for the 2028 regime; do not wait for the deadline to test the data model."],
    ["6", "Pilot", "3 SKUs, 100 orders, average order value USD 150+, consolidated economy, measured freight and refusal rates."],
], [14 * mm, 55 * mm, 106 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("<b>Verdict:</b> Vietnam → EU is a scale opportunity with a compliance barrier. Start preparation now, but run the commercial pilot only after IOSS and origin documents are live. A first SKU with no origin paperwork will lose 12% duty and may still face Data Hub penalties in 2028.", body))
S.append(PageBreak())

# ---------------- Corridor 2 ----------------
S.append(P("3. Corridor 2: India to the United Arab Emirates", h1))
S.append(P("3.1 Market and route logic", h2))
S.append(P("India and the UAE are natural trade partners. Bilateral merchandise trade crossed USD 100 billion for the first time, reaching USD 101.25 billion in FY 2025-26, with non-oil trade at USD 76.2 billion. India exported about USD 37.36 billion to the UAE in that fiscal year. The relationship is energy-heavy, but the CEPA also covers labour-intensive lines such as textiles, clothing, leather, footwear, gems and jewellery, furniture, agri-products and engineering goods. For a small manufacturer, the UAE is a compact, high-density market with a strong Indian diaspora and a regional logistics hub at Jebel Ali and Dubai.", body))
S.append(P("The route logic is different from the EU. The UAE applies a USD 270 de minimis: below that, goods are subject only to 5% VAT; above it, 5% customs duty plus 5% VAT apply to most products. That means a USD 100 order is in the simplified VAT-only band, while a USD 300 order crosses into duty. CEPA gives preferential access on 97% of UAE tariff lines covering 99% of India's exports, with immediate elimination on over 80% of lines. The corridor therefore has a clear split: small parcels are a VAT and last-mile problem; larger or non-originating shipments are a duty and origin-certificate problem.", body))
S.append(P("3.2 Customs and VAT: license, code and the USD 270 line", h2))
S.append(table([
    ["Item", "Rule", "Practical effect"],
    ["De minimis", "USD 270 (AED 1,000) per shipment", "Below: simplified import, 5% VAT only, no formal duty clearance in most cases. Above: 5% duty plus 5% VAT."],
    ["Duty", "5% of CIF for most goods above de minimis; FTA/CEPA rates for originating goods", "CEPA can eliminate duty for qualifying Indian-origin goods; a certificate of origin is required to claim it."],
    ["VAT", "5% of CIF plus duty", "Registration is mandatory above AED 375,000 of taxable supplies/imports in 12 months; voluntary from AED 187,500."],
    ["Licensing", "E-commerce trade licence from the relevant DED/free zone, plus TDRA e-trade approval", "A licence is needed to operate online and, for imports, to obtain a customs code. Free-zone and mainland models have different customs and immigration consequences."],
    ["Compliance", "Importer code, commercial invoice, air waybill, country of origin; product-specific approvals for food, cosmetics, chemicals", "The carrier can clear, but the seller/importer is accountable for classification and product rules."],
], [26 * mm, 70 * mm, 79 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("The UAE's regime is simpler than the EU's in some ways: one standard VAT rate, a single de minimis, and a specialist regional carrier with pre-clearance and COD capability. The complexity is in the license and customs-code chain. A seller importing into a free zone may face different rules from a mainland importer; the customs code is tied to the entity. For a pilot, use a single legal entity, one customs code, and a clear DDP or DDU decision. Do not split the pilot across free zones and mainland operations before the cost baseline is measured.", body))
S.append(P("3.3 Provider benchmark (five per corridor)", h2))
S.append(table([
    ["Provider", "Lane / service fit", "Customs and tax", "Last mile and integration", "Score /25"],
    ["Aramex", "E-commerce fulfilment portal; international and domestic express; 220+ countries; strong MENA/South Asia", "In-house clearance, pre-clearance, clearance documentation; DDP/DDU; COD support", "Shopify/Magento/WordPress integration; 24/7 tracking; outlet pickup; no setup fee", "25"],
    ["DHL", "DHL Parcel International Direct/Standard; express and economy; door-to-door", "Duty & tax management; IOSS-equivalent UAE VAT/DDP handling; clearance", "Global network; APIs; strong for higher-value and time-definite goods", "23"],
    ["Kuehne + Nagel", "Cross-border e-commerce logistics; air/ocean/road; forwarding and clearance", "Forwarding and customs clearance; DDP capability", "Integration for consolidated volumes; less retail last-mile density", "19"],
    ["FedEx", "International Priority/Economy export/import; 2026 list rates; door-to-door", "Import/export clearance; duty and tax handling", "Broad GCC reach; API/rate tools; strong for higher-value parcels", "18"],
    ["Maersk", "Integrated cross-border e-commerce logistics; returns", "Clearance through forwarder network", "Limited last-mile density for a 1 kg parcel; better for consolidated flows", "13"],
], [24 * mm, 48 * mm, 48 * mm, 60 * mm, 15 * mm], font=6.8))
S.append(Spacer(1, 2 * mm))
S.append(P("Aramex's edge is not just coverage; it is the operational fit for a small seller: a fulfilment portal, COD, pre-clearance, no setup fee, and no minimum billing for the first three months in its SME offer. That is exactly the profile of a pilot. DHL is the fallback when volume or service requirements outgrow the regional specialist. Kuehne + Nagel and Maersk are better for consolidated air/ocean than for one-parcel-at-a-time e-commerce.", small))
S.append(P("3.4 Cost model for the UAE corridor", h2))
S.append(table([
    ["Line item", "Economy, VAT pass-through", "Express, VAT pass-through", "Economy, VAT seller-borne"],
    ["Goods value", "100.00", "100.00", "100.00"],
    ["Freight", "19.00", "50.00", "19.00"],
    ["Duty (CEPA origin)", "0.00", "0.00", "0.00"],
    ["Last-mile + pick/pack", "9.50", "9.50", "9.50"],
    ["Returns reserve", "5.00", "5.00", "5.00"],
    ["VAT at 5% on goods + freight", "0.00 (collected)", "0.00 (collected)", "5.95"],
    ["Total seller-side cost (incl. goods)", "133.50", "164.50", "139.45"],
    ["Logistics + compliance cost (excl. goods)", "33.50", "64.50", "39.45"],
    ["Logistics + compliance as % of goods value", "33.5%", "64.5%", "39.5%"],
    ["At USD 200 goods, same freight/last-mile", "19.3%", "34.8%", "24.7%"],
], [55 * mm, 40 * mm, 40 * mm, 40 * mm], font=7.2))
S.append(Spacer(1, 2 * mm))
S.append(P("The UAE corridor is the most forgiving at low order value because the 5% VAT is low and the de minimis keeps small parcels in the simplified band. The cost advantage is partly regulatory and partly structural: a regional carrier has last-mile density that a global express carrier does not. The risk is the USD 270 line. A USD 250 order and a USD 300 order face very different duty treatment; pricing must be set by destination-value band, not by a single blended rate. If CEPA origin cannot be proven, the 5% duty adds USD 15 on a USD 300 order and changes the pilot's contribution margin.", body))
S.append(P("3.5 Onboarding and pilot recommendation", h2))
S.append(table([
    ["Step", "Action", "Evidence / note"],
    ["1", "Entity and trade licence", "Mainland, free zone or e-Trader licence with e-commerce activity; TDRA approval; bank account and payment gateway."],
    ["2", "Customs code and importer profile", "Register for a customs code; assign an importer code; confirm free-zone vs mainland treatment before shipping."],
    ["3", "VAT registration", "Register above AED 375,000 (mandatory) or AED 187,500 (voluntary); otherwise use the marketplace/agent where permitted."],
    ["4", "CEPA origin", "Obtain a certificate of origin or supplier declaration for the relevant HS lines; verify 97% line coverage and the 80% immediate-elimination schedule."],
    ["5", "Product compliance", "Food/cosmetics/chemical approvals if applicable; labelling and country-of-origin marking; invoice, packing list and airway bill."],
    ["6", "Pilot", "200 orders, 4 weeks, USD 100-300 destination bands, DDP, Aramex or DHL; measure duty, VAT, refusals and cost per order."],
], [14 * mm, 55 * mm, 106 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("<b>Verdict:</b> India → UAE is the best first pilot. It combines the largest provider score, a low de minimis, a CEPA origin path and a regional carrier with pre-clearance. The pilot should be designed around the USD 270 line and the CEPA certificate, not around a single blended shipping rate.", body))
S.append(PageBreak())

# ---------------- Corridor 3 ----------------
S.append(P("4. Corridor 3: Brazil to Chile", h1))
S.append(P("4.1 Market and route logic", h2))
S.append(P("Brazil and Chile are neighbours in a regional trade relationship, not a typical long-haul e-commerce corridor. Bilateral goods trade was about USD 12.0 billion in 2025: Brazil exported USD 7.2 billion and Chile exported USD 4.9 billion. Brazil is Chile's ninth-largest export market, taking 2.1% of Brazil's exports. The flows include crude oil, meat, automobiles and tractors, but also consumer goods, machinery and agri-food. For a small manufacturer, the corridor is short, geographically contiguous and served by road and air, but the absolute volume is much smaller than the other two corridors.", body))
S.append(P("The route logic is cost-first and compliance-light at low value. Chile raised its low-value de minimis from USD 41 to USD 500 and, since 25 October 2025, requires registered sellers or platforms to charge 19% VAT at checkout on goods up to USD 500. For those registered sellers, the goods are exempt from the 6% customs duty and benefit from expedited entry. Above USD 500, the general regime applies: 6% duty on CIF plus 19% VAT. That is a clean, well-defined break point. It is also a revenue-critical line: a USD 480 order and a USD 520 order have different tax and clearance paths.", body))
S.append(P("4.2 Customs and VAT: the USD 500 break point", h2))
S.append(table([
    ["Date / item", "Rule", "Consequence for a small seller"],
    ["25 Oct 2025", "Low-value de minimis raised from USD 41 to USD 500; 19% VAT charged at checkout by registered sellers/platforms on goods up to USD 500", "No border duty and no import VAT for registered sellers; simplified entry and faster clearance."],
    ["Registered seller", "19% VAT at checkout; goods exempt from the 6% duty for consignments up to USD 500", "VAT is pass-through; the seller must register under SII's simplified tax regime and provide the user number and VAT-charged evidence per shipment."],
    ["Unregistered seller", "19% VAT and 6% duty collected at customs by the buyer/importer", "The seller bears commercial risk of refusal, delays and buyer complaints; not recommended for a pilot."],
    ["Above USD 500", "6% general duty on CIF plus 19% VAT on CIF plus duty; trade agreements may reduce duty", "The Brazil-Chile ACE generally gives preferential/zero treatment for qualifying goods, but the general 6% rate is the fallback."],
], [28 * mm, 74 * mm, 73 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("The ACE (Acuerdo de Complementación Económica) between Chile and Mercosur eliminates duties on a broad range of goods, so the base case for qualifying Brazilian-origin goods is 0% duty, not 6%. The USD 500 rule is therefore about VAT and simplified entry, not about the general tariff. The practical requirement is a certificate of origin or the equivalent ACE proof, plus SII registration for the low-value VAT regime. Chilean labelling and product rules apply in Spanish; the seller should not treat the corridor as a pure shipping exercise.", body))
S.append(P("4.3 Provider benchmark (five per corridor)", h2))
S.append(table([
    ["Provider", "Lane / service fit", "Customs and tax", "Last mile and integration", "Score /25"],
    ["Mercado Envíos", "Mercado Libre fulfilment in Chile; ME2/Full modes; 19 hubs incl. 1 in Chile; partner carriers Starken, Chilexpress, Correos", "Platform/deemed-supplier VAT handling; simplified low-value regime; customs integration", "API/portal; same-day/next-day in major regions; platform-dependent", "25"],
    ["DHL", "DHL Parcel International Direct/Standard; express and economy; door-to-door", "Clearance and VAT/DDP options; global network", "EU-style global reach; APIs; strong for higher-value or non-platform sellers", "19"],
    ["FedEx", "International Priority/Economy export/import; 2026 list rates; door-to-door", "Import/export clearance; duty and tax handling", "Broad Latin America reach; API/rate tools; strong for higher-value parcels", "18"],
    ["Kuehne + Nagel", "Cross-border e-commerce logistics; air/ocean/road; forwarding and clearance", "Clearance and customs; DDP capability", "Consolidation strength; limited local last-mile density", "15"],
    ["UPS", "International express and parcel; door-to-door; global network", "Clearance and tax handling; DDP options", "Moderate local density; strong for higher-value/time-definite", "14"],
], [24 * mm, 52 * mm, 46 * mm, 58 * mm, 15 * mm], font=6.8))
S.append(Spacer(1, 2 * mm))
S.append(P("Mercado Envíos scores highest because the pilot can use the platform's fulfilment and VAT workflow rather than assembling them. That is an advantage only if the seller is already on or willing to join Mercado Libre; for a general D2C brand, DHL or FedEx are the cleaner standalone options. Kuehne + Nagel and UPS are useful for consolidated or high-value flows, but they are not the default for low-value last-mile in Chile.", small))
S.append(P("4.4 Cost model for the Chile corridor", h2))
S.append(table([
    ["Line item", "Economy, VAT pass-through", "Express, VAT pass-through", "Economy, VAT seller-borne"],
    ["Goods value", "100.00", "100.00", "100.00"],
    ["Freight", "15.00", "40.00", "15.00"],
    ["Duty (ACE/registered, ≤USD 500)", "0.00", "0.00", "0.00"],
    ["Last-mile + pick/pack", "9.50", "9.50", "9.50"],
    ["Returns reserve", "5.00", "5.00", "5.00"],
    ["VAT at 19% on goods + freight", "0.00 (collected)", "0.00 (collected)", "21.85"],
    ["Total seller-side cost (incl. goods)", "129.50", "154.50", "151.35"],
    ["Logistics + compliance cost (excl. goods)", "29.50", "54.50", "51.35"],
    ["Logistics + compliance as % of goods value", "29.5%", "54.5%", "51.4%"],
    ["At USD 200 goods, same freight/last-mile", "17.3%", "29.8%", "37.7%"],
], [55 * mm, 40 * mm, 40 * mm, 40 * mm], font=7.2))
S.append(Spacer(1, 2 * mm))
S.append(P("Chile has the lowest planned landed cost of the three corridors because the base-case duty is zero, the de minimis is high (USD 500) and the low-value VAT is a pass-through. The 19% VAT is still large in absolute terms: without registration it adds USD 21.85 to a USD 100 order, lifting the cost to 51.4%. The corridor's weakness is not tax; it is volume and platform dependence. A pilot should be small and measured, not used as a scale commitment.", body))
S.append(P("4.5 Onboarding and pilot recommendation", h2))
S.append(table([
    ["Step", "Action", "Evidence / note"],
    ["1", "Chilean tax identity", "RUT and SII registration; register under the simplified tax regime for low-value remote sales; obtain the user number."],
    ["2", "Customs code and importer profile", "Register with the customs authority; confirm whether the seller or platform is the importer of record for each band."],
    ["3", "VAT collection", "Charge 19% at checkout for goods up to USD 500; retain the VAT-charged evidence and user number per shipment; above USD 500, use the general import regime."],
    ["4", "Origin and classification", "HS classification; ACE certificate of origin for 0% duty; confirm the Mercosur/ACE staging and product eligibility."],
    ["5", "Product and labelling", "Spanish labelling, product-specific rules, customs invoice and packing list; test the DIA/e-declaration workflow."],
    ["6", "Pilot", "50 orders, 3 weeks, USD 100-500 bands, Mercado Envíos if on-platform; measure VAT, duty, delivery and returns."],
], [14 * mm, 55 * mm, 106 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("<b>Verdict:</b> Brazil → Chile is the lowest-cost corridor and the cleanest low-value regime, but the smallest flow and the most platform-dependent last mile. It is a good second pilot or a test-and-learn corridor, not the first scale move unless the seller already has a Mercado Libre operation.", body))
S.append(PageBreak())

# ---------------- Cross-corridor comparison ----------------
S.append(P("5. Cross-corridor comparison and recommendations", h1))
S.append(P("5.1 The four numbers that decide the corridor", h2))
S.append(table([
    ["Metric", "Vietnam → EU", "India → UAE", "Brazil → Chile"],
    ["Trade base (2025)", "EUR 76.047bn; EU imports EUR 63.873bn", "USD 101.25bn; India exports USD 37.36bn", "USD 12.0bn; Brazil exports USD 7.2bn"],
    ["Duty, base case", "0% with EVFTA origin; 12% otherwise", "0% with CEPA origin; 5% otherwise", "0% with ACE/registered ≤USD 500; 6% above"],
    ["VAT / low-value rule", "20%; EUR 3 item duty ≤EUR 150; IOSS; 2028 hub", "5%; USD 270 de minimis; VAT only below", "19%; USD 500 low-value; VAT at checkout for registered sellers"],
    ["Planned seller-side cost at USD 100", "38.5% economy / 91.5% express", "33.5% economy / 64.5% express", "29.5% economy / 54.5% express"],
    ["Best provider score", "DHL 23/25", "Aramex 25/25", "Mercado Envíos 25/25"],
    ["Pilot fit", "Preparation now; pilot after IOSS/origin", "Best first pilot", "Second pilot / test-and-learn"],
], [38 * mm, 46 * mm, 42 * mm, 49 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("The comparison shows a consistent pattern: the corridor with the largest trade base is not the easiest to enter, and the corridor with the smallest trade base has the cleanest low-value rules. The deciding variables are (1) whether the seller can prove preferential origin, (2) whether VAT is a pass-through or a cost, and (3) whether the provider has last-mile density at the destination. Duty and VAT rules set the ceiling; provider and process design determine whether the seller approaches it.", body))
S.append(P("5.2 Recommendations", h2))
S.extend(B([
    "<b>Run the India → UAE pilot first.</b> Use Aramex as the primary provider and DHL as the service-level backup. Design the pilot around CEPA origin, the USD 270 band and a DDP price. The 200-order / 4-week gate should measure cost per order, duty/VAT accuracy, delivery time and refusal rate.",
    "<b>Prepare Vietnam → EU now, pilot later.</b> Register for IOSS, establish an EU responsible person, complete EVFTA origin documentation and build the Data Hub data model. Run a 100-order pilot only after those are live. Do not use express at a USD 100 average order value.",
    "<b>Use Brazil → Chile as a controlled second test.</b> If the seller is already on Mercado Libre, use Mercado Envíos; otherwise use DHL/FedEx and accept a higher cost per order. Keep the pilot under USD 500 to stay in the registered low-value regime, and test the >USD 500 path separately.",
    "<b>Do not blend corridors in one pricing model.</b> The de minimis lines, VAT rates and origin evidence are different. A single 'economy parcel' price will fail in at least one corridor.",
    "<b>Make origin evidence a gating item.</b> EVFTA, CEPA and ACE all depend on documents. A pilot without them is a pilot of customs exceptions, not of the business model.",
]))
S.append(P("5.3 90-day pilot design", h2))
S.append(table([
    ["Window", "Activity", "Success measure"],
    ["Days 0-15", "Entity, licences, customs codes, VAT/IOSS/SII registration, provider contracts, SKU selection", "All registrations live; documents complete; price list approved"],
    ["Days 16-45", "50-200 pilot orders per corridor; daily freight/customs exception log", "Cost per order within model ±10%; VAT/duty errors &lt;2%; delivery SLA met"],
    ["Days 46-75", "Price and service adjustment; add the second provider; test a high-value and a low-value band", "Contribution per order positive after freight, duty and returns reserve"],
    ["Days 76-90", "Scale decision; document the standard operating procedure; plan the 2028 EU data migration", "Go/no-go with measured cost per order and a repeat-order rate"],
], [24 * mm, 78 * mm, 73 * mm], font=7.0))
S.append(Spacer(1, 2 * mm))
S.append(P("The pilot should not optimise for the cheapest rate alone. It should measure the full cost-to-serve, including customs exceptions, failed deliveries, returns and payment chargebacks. A provider that is 10% cheaper on the headline rate but 5% more expensive in exceptions is not cheaper.", body))
S.append(KeepTogether([
    P("5.4 Risks and mitigations", h2),
    table([
        ["Risk", "Corridor", "Mitigation"],
        ["EU 2028 IOSS/Data Hub change", "Vietnam → EU", "Use IOSS now; build a data model that can file through the Hub; do not rely on a one-off declaration."],
        ["Loss of EVFTA/CEPA/ACE origin", "All", "Verify HS-level rules of origin and keep certificates; do not assume blanket zero duty."],
        ["De minimis threshold change", "UAE/Chile", "Price by destination-value band; test both sides of the threshold."],
        ["VAT registration delay", "All", "Register before the pilot; use a deemed-supplier marketplace only if the contract allocates VAT and compliance correctly."],
        ["Provider concentration", "All", "Dual-provider pilot; keep the smaller provider as a backup with clear SLAs and data access."],
        ["Returns and refusals", "All", "Model a 5% reserve; measure actual returns; adjust pricing and packaging."],
    ], [48 * mm, 38 * mm, 89 * mm], font=7.0),
]))
S.append(P("5.5 How to use the pilot gates", h2))
S.append(P("The gates in 5.3 are thresholds, not targets. A pilot that misses the cost gate by 5% but has clean VAT and duty filing is a better signal than a pilot that hits cost by cutting a compliance corner. The correct reading is: cost per order within ±10% of the model, VAT/duty errors below 2%, and at least one repeat order or a measured repeat-intent rate. If those three hold, scale the service; if cost is the only miss, renegotiate or consolidate; if compliance is the miss, stop and fix before any scale decision. The same logic applies to the two preparation tracks: Vietnam → EU should be judged on document completeness and filing readiness, not on order volume; Brazil → Chile should be judged on VAT-charged evidence and platform integration, not on headline freight.", body))
S.append(PageBreak())

# ---------------- Appendix ----------------
S.append(P("Appendix A. Sources", h1))
S.append(P("All sources are public and dated 2024-2026. Figures are reproduced as reported; where a source is a range or an estimate, that is stated in the text. The report does not use paywalled material, internal Bountix data, or any non-public account information.", small))
src = [
    ["#", "Source", "Used for", "Date"],
    ["1", "ECDB, Cross-border E-commerce 2026 report (static.ecdb.com/media/2026/06/cross-border-e-commerce-2026-14327.pdf)", "Global market size 2025-2026 and CAGR", "Jun 2026"],
    ["2", "European Commission, Goods bought online (taxation-customs.ec.europa.eu)", "5.9bn items 2025; 97% of parcels; 2.1% of value; &lt;EUR 9 average", "2026"],
    ["3", "European Commission, EU Customs Reform (taxation-customs.ec.europa.eu/customs/eu-customs-reform_en)", "EUR 3 duty; Data Hub 1 Jul 2028; 90% China origin", "2026"],
    ["4", "Council Regulation (EU) 2026/382 and VAT e-Commerce explanatory notes addendum", "EUR 3 item duty; IOSS mechanics", "11 Feb 2026"],
    ["5", "European Commission, Commission welcomes Council agreement removing EUR 150 IOSS threshold (9 Nov 2026); Council press release 9 Nov 2026", "IOSS threshold removal; 1 Jul 2028 application", "9 Nov 2026"],
    ["6", "European Commission, EU trade relations with Viet Nam (2025 factsheet); Vietnam MOIT news on 2025 trade", "EUR 76.047bn trade; EUR 63.873bn imports; USD 73.8bn / >USD 56bn exports", "2026"],
    ["7", "European Commission, EVFTA rules of origin (Access to Markets); Vietnam Circular 14/2026/TT-BCT", "EVFTA textile/apparel 0% after staging; fabric-forward rule; HS-level PSR", "2026"],
    ["8", "European Commission, GPSR guidance and responsible-person summaries (Regulation (EU) 2023/988)", "EU responsible person; listing requirements; CE vs GPSR", "2026"],
    ["9", "Press Information Bureau, India-UAE trade (FY 2025-26); Ministry of External Affairs, India-UAE economic cooperation", "USD 101.25bn trade; non-oil USD 76.2bn; India exports USD 37.36bn", "2026"],
    ["10", "PIB, India-UAE CEPA one-year/implementation materials; Government of India trade agreements compilation", "97% lines / 99% value; 80% immediate elimination; CEPA in force 1 May 2022", "2026"],
    ["11", "DHL, 'The sky's the limit: exporting to UAE'; DHL Express Global Payment Portal FAQ (UAE); UPS UAE Country Guide", "USD 270 de minimis; 5% duty; 5% VAT; importer code; free-zone rules", "2026"],
    ["12", "UAE Ministry of Economy / u.ae eCommerce; FTA VAT registration page; Tajnes 2026 licence guide", "Trade licence; TDRA e-trade approval; VAT thresholds AED 375k/187.5k; customs code", "2026"],
    ["13", "Chile Customs Service FAQ; SII Directives 93/2025 and 103/2025; Carey/TID/Outpost summaries of Resolution 103/3507", "USD 500 de minimis; 19% VAT at checkout; 6% duty above USD 500; simplified regime", "2025-2026"],
    ["14", "DHL Express Service & Rate Guide 2026: Vietnam (1 kg Zone 5 export: VND 1,936,300)", "Express freight anchor for Vietnam → EU", "2026"],
    ["15", "Mercado Libre, Mercado Envíos shipping solutions and developer docs; Mercado Libre news on fulfillment hubs", "Chile fulfilment; ME2/Full; Starken/Chilexpress/Correos; 19 hubs", "2026"],
    ["16", "Aramex e-commerce fulfilment pages (UAE/global); Aramex SME solutions", "Fulfilment portal; COD; pre-clearance; Shopify/Magento; no setup fee; 3-month no minimum", "2026"],
    ["17", "DHL eCommerce international shipping pages; FedEx 2026 service/rate guides; Kuehne + Nagel, DSV, Maersk and UPS cross-border e-commerce capability pages", "Provider service descriptions and lane coverage", "2026"],
    ["18", "Mordor Intelligence and Technavio cross-border e-commerce logistics market reports (2026)", "Provider landscape; regional specialists; market structure", "2026"],
]
S.append(table(src, [8 * mm, 76 * mm, 82 * mm, 22 * mm], font=6.6))
S.append(Spacer(1, 3 * mm))
S.append(P("Appendix B. Assumptions, glossary and limitations", h1))
S.append(P("B.1 Assumptions", h2))
S.extend(B([
    "One representative parcel: 1 kg actual, 40 x 30 x 20 cm, USD 100 of goods, DDP to the consumer. The 40 x 30 x 20 cm parcel has a volumetric weight of 2.4 kg under the common 5,000 divisor; the model uses 1 kg chargeable and flags dimensional-weight risk. A real rate quote may be higher.",
    "Freight ranges are planning ranges, not quotes. The Vietnam-EU express figure is anchored to the published 2026 DHL Express Vietnam rate guide (1 kg, Zone 5: VND 1,936,300) converted at an assumed 26,000 VND/USD. The other express figures are planning ranges.",
    "Duty is zero in the base case only where the relevant preferential origin is proven and the HS line qualifies. The non-preferential rates are 12% (EU apparel), 5% (UAE most goods) and 6% (Chile above USD 500 or without ACE).",
    "VAT is pass-through in the base case. IOSS (EU), the UAE VAT/import regime, and Chile's simplified tax regime are the registration paths. Without registration, the same VAT is seller-borne.",
    "Returns reserve is 5% of goods value. Pick/pack is USD 2.00-3.00. Last-mile is USD 5-12 depending on corridor and density. Payment fees, marketplace commissions and currency conversion are excluded.",
    "Provider scores are analyst assessments (1-5 per criterion) against documented service features. They are not contractual guarantees or price quotes.",
]))
S.append(P("B.2 Glossary", h2))
S.append(table([
    ["Term", "Meaning"],
    ["DDP", "Delivered duty paid: the seller/importer handles duty and tax; the buyer receives the goods without a customs bill."],
    ["DDU", "Delivered duty unpaid: the buyer handles duty and tax at import; the seller delivers the goods."],
    ["IOSS", "Import One-Stop Shop: an EU VAT registration that lets non-EU sellers/marketplaces collect and remit import VAT on distance sales."],
    ["CEPA / EVFTA / ACE", "India-UAE Comprehensive Economic Partnership Agreement; EU-Vietnam Free Trade Agreement; Chile-Mercosur Economic Complementation Agreement."],
    ["EORI", "Economic Operators Registration and Identification number used for EU customs."],
    ["De minimis", "The value below which import duty (and in some cases VAT) is not charged or simplified clearance applies."],
    ["Data Hub", "The EU Customs Data Hub, the single digital interface for EU customs operations; mandatory for e-commerce from 1 July 2028."],
], [35 * mm, 140 * mm], font=7.2))
S.append(Spacer(1, 3 * mm))
S.append(P("B.3 Limitations", h2))
S.append(P("This is a desk study. It does not include carrier quotations, customs broker quotes, warehouse rent, labour costs, payment processing, marketplace fees, or legal/tax advice. The cost model is illustrative and should be replaced with actual pilot data before a scale decision. Regulatory dates and rates can change; the EU 2028 IOSS/Data Hub timeline is the most important item to re-check. The report does not speculate about future market size or tariff policy beyond the dated sources cited.", body))
S.append(Spacer(1, 4 * mm))
S.append(P("End of report. Prepared for Bountix order cmxe305xd0779mh4n02kma873, bounty cmxe2y28k076fmh4nkhx001xl, 8 December 2026.", tiny))

doc.build(S)
print("built", OUT, os.path.getsize(OUT))