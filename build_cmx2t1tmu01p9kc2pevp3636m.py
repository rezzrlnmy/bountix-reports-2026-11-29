#!/usr/bin/python3
"""Build the two Bountix PDFs for bounty cmx2t1tmu01p9kc2pevp3636m."""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.pdfgen import canvas
import textwrap, os

OUT = "/root/.hermes/cache/scratch/bountix-reports"
BID = "cmx2t1tmu01p9kc2pevp3636m"
TITLE = ("research report: global pet food subscription box market - consumer "
         "retention drivers, churn patterns, and unit-economics benchmarks 2024-2026")
MAIN = os.path.join(OUT, "bountix_%s.pdf" % BID)
SUMMARY = os.path.join(OUT, "bountix_%s_summary.pdf" % BID)

NAVY = colors.HexColor("#17324D")
TEAL = colors.HexColor("#0E7C86")
LIGHT = colors.HexColor("#EAF2F4")
GREY = colors.HexColor("#5B6B78")

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["Normal"], fontName="Helvetica", fontSize=9.1,
                      leading=12.6, spaceAfter=6, alignment=TA_LEFT)
small = ParagraphStyle("small", parent=body, fontSize=7.6, leading=10.0, spaceAfter=3)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14.2,
                    leading=17, textColor=NAVY, spaceBefore=10, spaceAfter=7, keepWithNext=1)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.6,
                    leading=13.5, textColor=TEAL, spaceBefore=8, spaceAfter=4, keepWithNext=1)
cap = ParagraphStyle("cap", parent=small, fontName="Helvetica-Bold", textColor=NAVY,
                     spaceBefore=4, spaceAfter=4)
cover_title = ParagraphStyle("ct", parent=ss["Title"], fontName="Helvetica-Bold",
                             fontSize=21, leading=26, textColor=colors.white, alignment=TA_LEFT)
cover_sub = ParagraphStyle("cs", parent=body, fontSize=11.5, leading=16,
                           textColor=colors.white, spaceAfter=8)


def P(t, st=body):
    return Paragraph(t, st)


def tbl(data, widths, header=True, fs=7.5):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B8C7D0")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("FONTSIZE", (0, 0), (-1, -1), fs),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                 ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                 ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT])]
    else:
        cmds += [("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT])]
    t.setStyle(TableStyle(cmds))
    return t


def cell(txt, st=None):
    return P(txt, st or ParagraphStyle("c", parent=small, fontSize=7.5, leading=9.8))


def on_page(cv, doc):
    cv.saveState()
    w, h = A4
    if doc.page == 1:
        cv.setFillColor(NAVY)
        cv.rect(0, 0, w, h, fill=1, stroke=0)
        cv.setFillColor(TEAL)
        cv.rect(0, h - 1.6 * cm, w, 1.6 * cm, fill=1, stroke=0)
        cv.setFillColor(colors.HexColor("#F2B544"))
        cv.rect(0, 0, w, 0.35 * cm, fill=1, stroke=0)
    else:
        cv.setStrokeColor(colors.HexColor("#CBD7DE"))
        cv.setLineWidth(0.5)
        cv.line(1.7 * cm, h - 1.35 * cm, w - 1.7 * cm, h - 1.35 * cm)
        cv.setFont("Helvetica", 7.2)
        cv.setFillColor(GREY)
        cv.drawString(1.7 * cm, h - 1.2 * cm, "Pet food subscription boxes | retention, churn, unit economics 2024-2026")
        cv.drawRightString(w - 1.7 * cm, h - 1.2 * cm, "Bounty " + BID)
        cv.line(1.7 * cm, 1.25 * cm, w - 1.7 * cm, 1.25 * cm)
        cv.drawString(1.7 * cm, 0.9 * cm, "Public sources only. Derived figures are labelled analyst estimate.")
        cv.drawRightString(w - 1.7 * cm, 0.9 * cm, "Page %d" % doc.page)
    cv.restoreState()


doc = BaseDocTemplate(MAIN, pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm,
                      topMargin=1.75 * cm, bottomMargin=1.55 * cm,
                      title=TITLE, author="Desk research", subject="Bounty " + BID)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])

F = []

# ---------------- Cover ----------------
F += [Spacer(1, 2.0 * cm),
      P("BOUNTIX RESEARCH REPORT", ParagraphStyle("k", parent=cover_sub, fontName="Helvetica-Bold",
                                                 fontSize=10, textColor=colors.HexColor("#F2B544"))),
      P(TITLE, cover_title),
      Spacer(1, 0.7 * cm),
      P("Bounty ID: " + BID, cover_sub),
      P("Prepared: 30 November 2026 | Junior-level synthesis | Desk research only", cover_sub),
      Spacer(1, 1.1 * cm)]
cover_facts = [
    [cell("<b>Scope</b>"), cell("Dry, wet and fresh/organic recurring pet-food delivery; curated boxes; autoship/replenishment.")],
    [cell("<b>Geography</b>"), cell("United States, United Kingdom/EU, Australia, Hong Kong/Singapore; global context data.")],
    [cell("<b>Period</b>"), cell("Evidence published 2018-2026; core market data 2023-2025; outlook to 2026.")],
    [cell("<b>Method</b>"), cell("Named public sources only: trade-association releases, SEC filings, earnings calls, peer-reviewed abstracts, brand/vendor case studies and public app-review analyses.")],
    [cell("<b>Evidence rule</b>"), cell("Sourced figures carry [S#] reference IDs. Calculations are labelled 'analyst estimate' with inputs. No private, paywalled or credentialed data is used as fact.")],
]
F += [tbl(cover_facts, [3.0 * cm, 13.7 * cm], header=False, fs=8.2), PageBreak()]

# ---------------- Executive summary ----------------
F += [P("1. Executive Summary", h1),
      P("The pet food subscription box market sits inside a resilient but maturing pet-care industry. "
        "Global pet care retail value reached USD 197.6bn in 2023, up 5.9%, while e-commerce rose from "
        "17% of pet-care retail value in 2019 to 30% in 2024 (Euromonitor International, 2024 [S5]). "
        "In the United States, pet food and treats were USD 65.8bn in 2024 (APPA, 2025 [S4]) and 52% of "
        "pet parents reported subscription purchasing, of whom 31% subscribed to food (APPA, 2025 [S3]). "
        "By 2025, overall subscription use slipped to 49% and food subscriptions to 30% (APPA, 2026 [S2]) - "
        "the first clear sign that penetration has plateaued even as total spend rises."),
      P("This report separates two definitions that are often mixed. The narrow 'curated box' segment was "
        "USD 426.1m in 2023 and is forecast to reach USD 903.5m by 2032 at an 8.71% CAGR "
        "(Astute Analytica via GlobeNewswire, 2024 [S7]). The broader recurring-delivery market is several "
        "times larger because fresh-food subscriptions such as The Farmer's Dog are excluded from that "
        "narrow definition. An analyst estimate built from named operators puts the broad 2025 market at "
        "USD 2.3-3.3bn (analyst estimate; inputs in Section 2)."),
      P("Retention is won by fit and reliability, not by novelty alone. A peer-reviewed study of 28,786 "
        "Trustpilot reviews across ten pet-food subscription brands found e-service quality, perceived "
        "healthfulness, ingredient quality and packaging drove satisfaction and continuance intention; "
        "price was not a confirmed positive moderator (Lima et al., Electronic Commerce Research, 2024 [S29]). "
        "A 2026 voice-of-customer study of 6,000+ public subscription comments attributed about 36% of "
        "decision comments to delivery/service problems, 21% to price, 20% to quality/freshness and 13% to "
        "loss of personalization (Insightios, 2026 [S30]). Flexibility helps at the margin: only about 11% "
        "of coded comments concerned product piling up or cadence."),
      P("Unit economics remain fragile. BARK reported an LTV/CAC of 6.3x in FY2021 and 6.6x in Q4 FY2021 "
        "(BARK/PRNewswire, 2021 [S11]), but third-party analysis cites 5.3-8.9% monthly churn and a USD 51.47 "
        "CAC (The Underbite, 2026, secondary analysis of BARK disclosures [S12]). In FY2026 BARK cut marketing "
        "by USD 24.5m and revenue fell 18.5%, while DTC gross margin excluding BARK Air rose to 68.4% "
        "(BARK, 2026 [S10]) - a direct demonstration that subscriber quality and margin can improve while the "
        "top line contracts."),
      P("Table 1 sets the evidence standard used throughout. Figures from full reports behind paywalls or "
        "vendor case studies are marked and never treated as audited fact.", body)]

F += [P("Table 1. Evidence grades and citation convention", cap)]
ev = [[cell("<b>Grade</b>"), cell("<b>What it means</b>"), cell("<b>Examples in this report</b>")],
      [cell("A - primary public"), cell("Regulator filings, company releases, association press releases, public brand pages."),
       cell("APPA [S1]-[S4], SEC filings [S8]-[S10], BARK FY2021 release [S11], Chewy earnings calls [S13]-[S16], Freshpet [S34].")],
      [cell("B - public research"), cell("Peer-reviewed abstract or named research house press release; full report may be paywalled."),
       cell("Euromonitor [S5], [S6], [S36]; Springer/ECR [S29]; Astute Analytica press release [S7]; McKinsey [S31].")],
      [cell("C - self-reported / derived"), cell("Vendor or brand case study, aggregator estimate, or analyst calculation from public inputs."),
       cell("tail/We Are SNS [S22], PawOffers [S23], Joy [S25], [S26], The Underbite [S12], [S27].")]]
F += [tbl(ev, [3.1 * cm, 5.6 * cm, 8.0 * cm]), PageBreak()]

# ---------------- Market size ----------------
F += [P("2. Market-Size Estimate with Explicit Assumptions", h1),
      P("2.1 Top-down anchors", h2),
      P("Global pet care was USD 197.6bn in 2023 (Euromonitor International, 2024 [S5]) and approaches USD 225bn "
        "in 2026, with e-commerce at 35% of retail value (Euromonitor International, 2026 [S6]). Asia-Pacific "
        "pet care was projected at USD 29bn in 2024 (Euromonitor International, 2024 [S36]). US pet industry "
        "spending reached USD 152bn in 2024 and USD 158bn in 2025, with 2026 projected at USD 165bn "
        "(APPA, 2025 [S1]; APPA, 2026 [S2]). These anchors size the parent category, not the subscription niche."),
      P("2.2 Narrow curated-box estimate", h2),
      P("Astute Analytica valued the global pet dog subscription box market at USD 426.1m in 2023 and forecast "
        "USD 903.5m in 2032, an 8.71% CAGR; dog food represented 54.4% of that market and the top seven players "
        "over 70% of share (Astute Analytica via GlobeNewswire, 2024 [S7]). Applying that published CAGR to the "
        "published base gives the analyst estimates in Table 2. The full Astute report is paywalled; only its "
        "public press-release figures are used here."),
      P("2.3 Broad recurring-delivery estimate", h2),
      P("The narrow figure excludes fresh-food subscriptions. An identified-operator floor uses public revenue "
        "claims: The Farmer's Dog at an estimated USD 1.2bn annualized for 2024 (PitchBook-sourced estimate "
        "reported by Contrary Research, 2025 [S17]); Butternut Box at GBP 126.7m FY2023 (MBS Group, 2024 [S20]); "
        "Lyka above AUD 200m ARR at 2025 year-end (Pet Industry News, 2026 [S28]); tails.com at an estimated "
        "GBP 47m (PawOffers, 2026 [S23], low-confidence aggregator estimate); and Buddy Bites above USD 6m ARR "
        "(The Underbite, 2026 [S27]). The USD 1.66bn floor is then multiplied by 1.4-2.0 to allow for unnamed "
        "operators; the multiplier is an analyst assumption, not a published statistic.")]

F += [P("Table 2. Market-size triangulation (USD bn unless stated)", cap)]
ms = [[cell("<b>Measure</b>"), cell("<b>2023/24 base</b>"), cell("<b>2025</b>"), cell("<b>2026E</b>"), cell("<b>Inputs / assumption</b>")],
      [cell("Global pet care retail value"), cell("197.6 (2023)"), cell("n/a"), cell("~225"),
       cell("Euromonitor 2024 [S5]; Euromonitor 2026 [S6]. 2026 e-commerce share 35%.")],
      [cell("Narrow curated dog boxes"), cell("0.426 (2023); 0.463 (2024E)"), cell("0.504"), cell("0.547"),
       cell("Analyst estimate: published 2023 base and 8.71% CAGR [S7] compounded forward.")],
      [cell("Identified-operator floor (broad)"), cell("~1.20 (TFD 2024)"), cell("~1.66"), cell("~1.80"),
       cell("Analyst estimate: TFD 1.2 [S17] grown at 8.71%; Butternut 0.16 [S20] at GBP/USD 1.27; Lyka 0.13 [S28] at AUD/USD 0.65; tails 0.06 [S23]; Buddy Bites 0.006 [S27].")],
      [cell("Broad recurring-delivery range"), cell("n/a"), cell("2.3-3.3"), cell("2.5-3.6"),
       cell("Analyst estimate: floor x 1.4-2.0 for unnamed operators; 2026 grown at 8.71%.")],
      [cell("US pet food and treats (context)"), cell("65.8 (2024)"), cell("67.8 (2024 forecast)"), cell("n/a"),
       cell("APPA 2025 [S3], [S4]. Not a subscription measure.")]]
F += [tbl(ms, [3.8 * cm, 2.9 * cm, 1.7 * cm, 1.7 * cm, 6.6 * cm]),
      P("Reading note: ranges are deliberately wide because the public sources use incompatible category "
        "definitions. Treat USD 0.5bn and USD 2.3-3.3bn as two different market boundaries, not as conflicting "
        "facts. FX rates (GBP/USD 1.27, AUD/USD 0.65) are analyst assumptions for comparability, not sourced "
        "market rates.", small), PageBreak()]

# ---------------- Retention taxonomy ----------------
F += [P("3. Retention-Driver Taxonomy", h1),
      P("Four levers recur across operator case studies and review-based research. Table 3 maps each lever to "
        "a mechanism and to public evidence. The taxonomy is ordered by strength of public evidence, not by "
        "claimed importance."),
      P("Personalization depth is the strongest evidence-backed lever. tails.com builds a blend from breed, age, "
        "health and activity (IAB UK case study [S21]); The Farmer's Dog prices by dog size and recipes and "
        "reported more than one billion meals delivered by March 2025 (Contrary Research, 2025 [S17]). The "
        "peer-reviewed review study found healthfulness and ingredient composition positively related to "
        "satisfaction and continuance (Lima et al., 2024 [S29])."),
      P("Shipping flexibility and control reduce avoidable churn. Chewy Autoship lets members set frequency and "
        "change or cancel at any time (Chewy [S14]); Chewy management linked app engagement to retention "
        "'several hundred basis points' higher than web-only customers (Chewy Q3 2024 call [S16]). Scratch "
        "(Australia) explicitly used customer-controlled delivery dates and cohort analysis to reduce friction "
        "(Metorik case study, 2019 [S24])."),
      P("Bundle discounts work but compress margin. Chewy offers 35% off the first Autoship order (maximum USD 20) "
        "and 5% ongoing on eligible items (Chewy [S14]); BARK's published tiering drops from USD 35 single boxes "
        "to USD 20 on twelve-month commitments, which The Underbite (2026 [S12]) estimates at roughly USD 15 "
        "gross margin per box on the six-month tier."),
      P("Community and loyalty perks are the least quantified lever. Chewy+ members in its 2024 test placed more "
        "orders and showed higher Autoship adoption (Chewy Q3 2024 call [S16]); Astute Analytica's public release "
        "mentions loyalty rewards and guarantees (Astute Analytica, 2024 [S7]) but its detailed churn-reduction "
        "claim sits in a paywalled report and is not used as fact here."),
      P("Table 3. Retention-driver taxonomy", cap)]
tax = [[cell("<b>Driver</b>"), cell("<b>Mechanism</b>"), cell("<b>Public evidence</b>"), cell("<b>Operator example</b>")],
       [cell("Personalization depth"), cell("Fit with breed/size/health reduces 'wrong product' cancellations and creates switching cost."),
        cell("28,786 Trustpilot reviews: healthfulness, ingredients and packaging drive satisfaction and continuance (Lima et al., 2024 [S29])."),
        cell("tails.com [S21]; The Farmer's Dog [S17]; Lyka [S28].")],
       [cell("Shipping flexibility"), cell("Owner controls cadence/date; avoids pile-up and gives a save before cancellation."),
        cell("~11% of coded comments cite pile-up/cadence (Insightios, 2026 [S30]); app retention several hundred bps higher (Chewy, 2024 [S16])."),
        cell("Chewy Autoship [S14]; Scratch [S24]; Mogupets 4/6/8-week intervals [S26].")],
       [cell("Bundle discounts / commitment tiers"), cell("Lower effective price and prepaid commitment raise early retention; margin paid for it."),
        cell("35% first / 5% ongoing Autoship discount (Chewy [S14]); BARK tiers USD 35/25/20 (The Underbite, 2026 [S12])."),
        cell("Chewy [S14]; BARK [S12]; The Farmer's Dog 50% first box (Everstood, 2026 [S18]).")],
       [cell("Community / loyalty perks"), cell("Recognition and perks convert transactional replenishment into identity-based retention."),
        cell("Chewy+ test: more orders, higher cross-category penetration and Autoship adoption (Chewy, 2024 [S16])."),
        cell("Chewy+ [S16]; Buddy Bites donation model [S27]; Lyka evidence-led community [S6], [S28].")]]
F += [tbl(tax, [3.2 * cm, 4.4 * cm, 5.1 * cm, 4.0 * cm]), PageBreak()]

# ---------------- Churn ----------------
F += [P("4. Churn-Trigger Analysis", h1),
      P("Churn in this category has three layers: structural early churn, service failures and fit/cadence "
        "mismatch. McKinsey's survey of more than 5,000 US consumers found nearly 40% of subscription e-commerce "
        "subscribers had cancelled, with more than one-third cancelling within three months and more than half "
        "within six (McKinsey, 2018 [S31]). Among curation and access subscribers, 28% named a personalized "
        "experience as the most important reason to continue; replenishment subscribers emphasised convenience "
        "(24%), value (23%) and personalization (22%) [S31]."),
      P("The 2026 voice-of-customer analysis provides a more recent ranking, albeit across physical-product "
        "subscriptions generally, including pet boxes: delivery/service about 36%, price about 21%, "
        "quality/freshness about 20%, personalization loss about 13%, pile-up about 6% and cadence about 5% "
        "(Insightios, 2026 [S30]). Vendor research on app reviews is consistent in direction: in the 500 most "
        "recent US App Store reviews of Chewy to 16 November 2026, 11% were 1-2 star and negative reviews most "
        "often mentioned 'order', 'auto' and 'autoship' (Reviewlist/Makerio, 2026 [S33]). This is a small, "
        "time-bounded sample, not a brand-wide churn rate."),
      P("APPA data show the demand-side context: subscription purchasing among US pet parents fell from 52% in "
        "2024 to 49% in 2025, and food subscriptions from 31% to 30% (APPA, 2025 [S3]; APPA, 2026 [S2]). "
        "SUBTA's 2024 industry outlook likewise reported active subscribers falling from 96% in 2023 to 86% "
        "in 2024, with reduced spending, loss of interest and price range the top cancellation reasons "
        "(SUBTA/SubSummit, 2024 [S32])."),
      P("Table 4. Churn triggers and diagnostic signals", cap)]
ch = [[cell("<b>Trigger</b>"), cell("<b>Signal / evidence</b>"), cell("<b>Why it bites in pet food</b>"), cell("<b>Lever</b>")],
       [cell("Delivery or service failure"), cell("~36% of coded decision comments (Insightios, 2026 [S30]); Trustpilot study finds e-service quality central (Lima et al., 2024 [S29])."),
        cell("Late or damaged frozen food cannot be stored; a missed dose breaks the routine."),
        cell("Carrier SLAs, proactive reship, visible tracking.")],
       [cell("Price / promotion expiry"), cell("~21% of coded comments [S30]; top cancel reasons include spend and price range (SUBTA, 2024 [S32])."),
        cell("Introductory discounts reset the reference price; fresh food is already premium."),
        cell("Honest ongoing price, tiering, non-discount convenience (Mogupets [S26]).")],
       [cell("Quality or freshness decline"), cell("~20% of coded comments [S30]; ingredients and nutritional composition significant in 28,786 reviews (Lima et al., 2024 [S29])."),
        cell("Pet rejection or health concern ends the subscription immediately."),
        cell("Recipe consistency, cold-chain control, first-box refund [S18].")],
       [cell("Fit / personalization decay"), cell("~13% of coded comments [S30]; 28% of curation/access subscribers want growing personalization (McKinsey, 2018 [S31])."),
        cell("Dog grows, activity changes or toys accumulate; the box no longer matches the animal."),
        cell("Re-quiz, segmented boxes (Happy Paws Pack [S25]).")],
       [cell("Pile-up and cadence"), cell("~6% and ~5% of coded comments respectively (Insightios, 2026 [S30])."),
        cell("Toys accumulate faster than dogs use them; food deliveries outpace consumption."),
        cell("Pause/skip, 1-8 week cadence (The Farmer's Dog [S18]).")],
       [cell("Structural early churn"), cell(">1/3 cancel within 3 months, >1/2 within 6 (McKinsey, 2018 [S31]); BARK monthly churn 5.3-8.9% (The Underbite, 2026 [S12])."),
        cell("Novelty fades before the habit forms; CAC is unrecovered."),
        cell("Onboarding, early-box rewards, cohort tracking (Scratch [S24]).")]]
F += [tbl(ch, [3.0 * cm, 5.0 * cm, 4.3 * cm, 4.4 * cm]), PageBreak()]

# ---------------- Unit economics ----------------
F += [P("5. Comparative Unit Economics: Five to Six Brands", h1),
      P("Public CAC disclosure is rare. Table 5 therefore shows disclosed figures where they exist and clearly "
        "labelled analyst estimates elsewhere. Gross profit per box/customer is derived from revenue, orders and "
        "gross margin where filings permit; otherwise it is marked 'n/d' (not disclosed). LTV/CAC is shown only "
        "where a public figure exists or where inputs permit a stated formula."),
      P("Worked example (BARK FY2024): DTC gross profit USD 278.868m / 13.924m orders = USD 20.03 gross profit "
        "per order (analyst estimate; BARK FY2024 10-K [S8]). Advertising and marketing of USD 79.282m / "
        "13.924m orders = USD 5.69 marketing spend per order (analyst estimate; not CAC, because spend also "
        "supports repeat sales) [S8]. Public LTV/CAC of 6.3x is from FY2021, a different vintage [S11]. "
        "For Chewy, FY2024 gross profit per active customer-year is USD 11.861bn x 29.2% / 20.5m = USD 169 "
        "(analyst estimate; Chewy Q4 FY2024 call [S13]); a crude Q4 marketing-per-gross-add proxy of USD 588 "
        "(USD 235m / >400k new customers) overstates true CAC because it includes retention marketing [S13]."),
      P("Table 5. Unit-economics benchmarks (disclosed and analyst-estimated)", cap)]
ue = [[cell("<b>Brand / market</b>"), cell("<b>CAC</b>"), cell("<b>Gross profit per box / customer</b>"),
       cell("<b>LTV/CAC</b>"), cell("<b>Basis and confidence</b>")],
      [cell("BARK (US, FY2024/FY2021)"),
       cell("USD 51.47 (Q4 FY2021, secondary [S12])"),
       cell("USD 20.03/order (analyst estimate, FY2024 [S8])"),
       cell("6.3x FY2021; 6.6x Q4 FY2021 (BARK, 2021 [S11])"),
       cell("High for filings; CAC and LTV/CAC vintage mismatch flagged. FY2026 DTC GM 68.4% ex-BARK Air [S10].")],
      [cell("Chewy Autoship (US, FY2024)"),
       cell("n/d; analyst proxy USD 588 (upper bound [S13])"),
       cell("USD 169 gross profit per active customer-year (analyst estimate [S13])"),
       cell("n/d; proxy not comparable"),
       cell("Autoship 79.2% of FY2024 net sales, 20.5m active customers, GM 29.2% [S13].")],
      [cell("tails.com (UK/France)"),
       cell("GBP 39.50 per sign-up (agency case study [S22])"),
       cell("GBP 15.06/box (aggregator estimate [S23])"),
       cell("~5.2:1 (aggregator estimate [S23])"),
       cell("Self-reported/aggregator, not audited. Churn claimed 6.0% to 4.8%/month [S23].")],
      [cell("Butternut Box (UK/EU, FY2023)"),
       cell("GBP 39.50 peer proxy (analyst assumption from [S22])"),
       cell("GBP 26.13/month (analyst estimate: 47.5% GM [S20] x GBP 55/month illustrative AOV [S23])"),
       cell("~7.9x (analyst estimate: 12 months x GBP 26.13 / GBP 39.50)"),
       cell("Revenue GBP 126.7m +82%; subscribers +43.5%; gross profit GBP 60.2m [S20]. Low confidence.")],
      [cell("The Farmer's Dog (US, 2024)"),
       cell("n/d"), cell("n/d; plans cited at USD 2-30/day [S17]"), cell("n/d"),
       cell("Estimated annualized revenue USD 1.2bn (PitchBook-sourced, not audited [S17]); subscription-only until 2026.")],
      [cell("Buddy Bites (Hong Kong/Singapore, 2026)"),
       cell("n/d"), cell("n/d"), cell("n/d"),
       cell("USD 6m ARR +68%; 85.9% of revenue recurring; 10,000 new customers [S27]. Self-reported.")]]
F += [tbl(ue, [3.2 * cm, 3.1 * cm, 3.9 * cm, 3.5 * cm, 3.0 * cm]),
      P("Benchmark caution: the widely repeated 3:1 LTV/CAC rule lacks a disclosed ecommerce benchmark sample "
        "(MageLoyalty, 2026 [S40]); treat 3:1 as a rule of thumb, not a measured industry average. Private brands "
        "do not publish CAC, so 'n/d' is the honest answer rather than an invented number.", small),
      PageBreak()]

# ---------------- Case studies I ----------------
F += [P("6. Operating Brand Case Studies", h1),
      P("Six-plus operating brands across four geography groups are summarised below. Each case uses only public "
        "information; self-reported operator claims are marked."),
      P("6.1 BARK / BarkBox - United States", h2),
      P("BARK is the clearest public window into curated-box economics. FY2024 delivered 13.924m orders at a "
        "USD 31.34 average order value, with DTC gross margin of 63.9% and USD 79.282m of advertising and "
        "marketing (BARK, 2024 [S8]). FY2025 DTC gross margin rose to 66.1% on 13.210m orders (BARK, 2025 [S9]). "
        "FY2026 then showed the other side of the trade-off: a deliberate USD 24.5m marketing reduction coincided "
        "with an 18.5% revenue decline, while DTC gross margin excluding BARK Air reached 68.4% (BARK, 2026 [S10]). "
        "Third-party analysis puts monthly churn at 5.3-8.9% and CAC at USD 51.47 in Q4 FY2021 (The Underbite, "
        "2026 [S12]); the company's own FY2021 LTV/CAC was 6.3x (BARK, 2021 [S11])."),
      P("6.2 Chewy Autoship - United States", h2),
      P("Chewy is a replenishment benchmark rather than a toy-box peer. Autoship sales reached USD 2.2bn and "
        "77.6% of net sales in Q1 2024 (Chewy Q1 2024 call [S15]), 80% in Q3 2024 (Chewy Q3 2024 call [S16]) and "
        "USD 9.39bn or 79.2% of FY2024 net sales (Chewy Q4 FY2024 call [S13]). Management reported lower churn, "
        "better cohort retention and higher app retention than web customers [S13], [S16]. The mechanic is simple "
        "and public: 35% off the first order (capped at USD 20) plus 5% ongoing on eligible items, with schedule "
        "changes and cancellation at any time (Chewy [S14])."),
      P("6.3 The Farmer's Dog - United States", h2),
      P("The Farmer's Dog sells fresh, personalized meals by subscription, priced from about USD 2 per day and "
        "delivered every one to eight weeks according to dog size; pause, cancel and date changes are self-service "
        "(Everstood, 2026 [S18]). Contrary Research (2025 [S17]) reports an estimated USD 1.2bn annualized net "
        "revenue for 2024, up from an estimated USD 800m in 2023, and more than one billion meals delivered by "
        "March 2025. These are second-hand estimates sourced to PitchBook, not audited figures. The strategic "
        "lesson is that personalization plus a long delivery cadence creates habit without a daily box."),
      P("6.4 Butternut Box - United Kingdom and EU", h2),
      P("Butternut Box reported GBP 126.7m revenue in 2023, up 82%, with active subscribers up 43.5% and gross "
        "profit rising from GBP 26.3m to GBP 60.2m (MBS Group, 2024 [S20]). The British Business Bank (2026 [S19]) "
        "reports delivery across eight markets, 1,200 employees and 29% year-on-year revenue growth. The case "
        "illustrates a subscription brand using owned factories and geographic expansion to defend fresh-food "
        "margin; reported revenue growth is agency-sourced, not SEC-audited."),
      P("6.5 tails.com - United Kingdom and France", h2),
      P("tails.com personalizes kibble blends from breed, age, health, activity and flavour preferences and "
        "handles 6,000-10,000 unique orders a day (IAB UK case study [S21]). A paid-social case study reported "
        "180 sign-ups at GBP 39.50 each from a test-and-learn influencer programme (We Are SNS case study [S22]). "
        "An aggregator estimate claims churn improved from 6.0% to 4.8% monthly after a pricing and portioning "
        "redesign, with about GBP 15.06 gross margin per box (PawOffers, 2026 [S23]). Treat the churn and margin "
        "figures as low-confidence vendor estimates."),
      PageBreak()]

# ---------------- Case studies II + outlook ----------------
F += [P("6.6 Scratch - Australia", h2),
      P("Scratch, a Melbourne subscription dog-food brand, passed USD 30m in annual recurring revenue while "
        "using customer-controlled delivery dates and cohort analysis to find which subscribers stayed and why "
        "(Metorik case study, 2019 [S24]). Its founder framed friction directly: 'friction equals churn, and "
        "churn equals less dollars' [S24]. The case is older than the 2024-2026 core window but remains one of "
        "the few public, named operator accounts of churn instrumentation."),
      P("6.7 Happy Paws Pack and 77Paws - Australia", h2),
      P("Happy Paws Pack sells four segmented boxes - Power Play, Active & Cozy, Tasty Treat and Power Chewer - "
        "so owners self-select a box matched to the dog, reducing the 'wrong items' churn trigger (Joy case study, "
        "2026 [S25]). 77Paws instead runs pure replenishment on premium food the pet already eats; the vendor "
        "argues health dependency creates the lowest churn in the category (Joy case study, 2026 [S26]). Neither "
        "case publishes audited retention rates."),
      P("6.8 Buddy Bites and Mogupets - Hong Kong, Singapore", h2),
      P("Buddy Bites reported USD 6m ARR, 68% year-on-year growth, 85.9% of revenue from subscriptions and 10,000 "
        "new customers in the year to August 2026, alongside a USD 4.2m Series A (The Underbite, 2026 [S27]). "
        "Its one-kilogram donated food per two kilograms sold gives a cause-led acquisition hook in a market "
        "dominated by Mars, Nestle Purina and Hill's [S27]. Singapore reseller Mogupets takes a different path: "
        "four-, six- and eight-week intervals at zero recurring discount, relying on the chore removed rather "
        "than a price cut (Joy case study, 2026 [S26])."),
      P("6.9 Lyka - Australia", h2),
      P("Lyka finished 2025 with more than AUD 200m ARR, over 100,000 active dogs and more than 100m meals "
        "delivered, and raised AUD 67m in a Series C (Pet Industry News, 2026 [S28]). Euromonitor (2026 [S6]) "
        "cites Lyka's publication of research-based ingredient evidence as an example of the shift from claims "
        "to evidence in pet health. That is a retention mechanism built on trust, not discounts."),
      P("7. Forward Outlook to 2026", h1),
      P("Three forces shape 2026. First, the parent category keeps growing but slows: APPA projects USD 165bn of "
        "US pet spending in 2026, with roughly 2 percentage points of the 4.4% increase attributable to inflation "
        "(APPA, 2026 [S2]); Euromonitor projects about USD 225bn global pet care retail value and a 35% e-commerce "
        "share in 2026 (Euromonitor International, 2026 [S6]). Second, subscription penetration has stopped rising "
        "in the US (49% in 2025 versus 52% in 2024 [S2], [S3]), so growth must come from wallet share and "
        "retention. Third, operators are trading growth for margin: BARK's FY2026 marketing cut and margin "
        "expansion [S10] may become a template if paid acquisition stays expensive."),
      P("Table 6. 2026 scenarios and watch indicators", cap)]
sc = [[cell("<b>Scenario</b>"), cell("<b>Analyst view</b>"), cell("<b>Key watch indicator</b>")],
      [cell("Base case"), cell("Narrow curated boxes ~USD 0.55bn; broad recurring delivery ~USD 2.5-3.6bn (analyst estimate, 8.71% CAGR applied to [S7] and Section 2 inputs)."),
       cell("APPA 2026 subscription penetration; Chewy Autoship share of sales [S13].")],
      [cell("Margin-first consolidation"), cell("Lower marketing spend, fewer new subscribers, higher DTC gross margin; BARK FY2026 is the live example [S10]."),
       cell("Marketing as % of revenue; monthly churn disclosed by public peers [S10], [S12].")],
      [cell("Fresh-food convergence"), cell("DTC brands add retail/shelf-stable formats to cut cold-chain cost; The Farmer's Dog retail launch and Buddy Bites shelf-stable plan are public signals [S27]."),
       cell("Retail launch announcements; delivery cadence and shipping cost per box [S18], [S27].")],
      [cell("APAC scaling"), cell("Asia-Pacific pet care at USD 29bn in 2024 [S36]; Hong Kong/Singapore brands show high recurring mix [S27]."),
       cell("Subscription share of revenue; marketplaces vs D2C channel mix [S6].")]]
F += [tbl(sc, [3.5 * cm, 8.0 * cm, 5.0 * cm]), PageBreak()]

# ---------------- Limitations ----------------
F += [P("8. Limitations, Data Quality and Practical Implications", h1),
      P("Data-quality note. The Astute Analytica market figures come from its public press release; the full "
        "report is paywalled and was not used. The Springer/Electronic Commerce Research item [S29] is cited from "
        "its public abstract; the full paper may require a subscription. Agency and vendor case studies "
        "([S19], [S22], [S23], [S25], [S26], [S35]) are self-reported marketing material, not audited data. "
        "Contrary Research's USD 1.2bn The Farmer's Dog figure [S17] is a PitchBook-sourced estimate repeated in "
        "secondary press, not a company filing. No paywalled figure is presented in this report as established fact."),
      P("Method limits. CAC is not disclosed by most private operators; where a peer CAC is used as a proxy it is "
        "labelled as an analyst assumption. Monthly churn figures for BARK come from a 2026 secondary analysis "
        "of 2021 disclosures [S12] and are not current. App-review sentiment [S33] covers 500 recent US reviews "
        "over a few weeks in November 2026 and cannot be extrapolated to a churn rate. FX conversions in Table 2 "
        "are analyst assumptions."),
      P("Practical implications for a junior analyst or market entrant:", body)]
for t in [
    "1. Define the market before quoting its size. A curated-box number near USD 0.5bn and a broad recurring-delivery number near USD 2-3bn describe different products.",
    "2. Underwrite retention before acquisition. The review literature puts service, price, freshness and fit ahead of novelty; discounts buy first boxes, not durability.",
    "3. Instrument cohorts early. Scratch [S24] and Chewy [S13], [S16] show that cadence control and app engagement are measurable levers; BARK [S10] shows that cutting low-return acquisition can improve margin while shrinking revenue.",
    "4. Treat LTV/CAC as a range. Public values span 5.2:1 (tails.com aggregator estimate [S23]) to 6.3x (BARK FY2021 [S11]), while private brands disclose nothing; do not import a 3:1 figure as a measured benchmark.",
]:
    F += [P(t, body)]
P("9. Conclusion", h1) if False else None
F += [P("9. Conclusion", h1),
      P("The category is real, growing and constrained. Parent-category spend and e-commerce share continue to "
        "rise, but subscription penetration in the US has flattened and the best-documented public operator "
        "chose margin over subscriber growth in FY2026. Winners are likely to be brands that make the recurring "
        "box fit the animal (personalization), make the schedule fit the owner (flexibility), and make the "
        "quality visible (ingredients, evidence, reliable delivery). The most defensible 2026 market view is a "
        "narrow curated-box segment near USD 0.55bn and a broad recurrent-delivery segment of roughly "
        "USD 2.5-3.6bn, both analyst estimates on public inputs."), PageBreak()]

# ---------------- References ----------------
REFS = [
    ("S1", "APPA (2025), 2025 State of the Industry Report press release: USD 152bn US pet spending in 2024.",
     "https://americanpetproducts.org/news/the-american-pet-products-association-appa-releases-2025-state-of-the-industry-report-archive"),
    ("S2", "APPA 2026 State of the Industry Report, via Pet Food Processing (2026): USD 158bn 2025, USD 165bn 2026E, 49% subscription use.",
     "https://www.petfoodprocessing.net/articles/20316-us-pet-owners-spend-29-more-on-pet-products-in-2025"),
    ("S3", "APPA 2025 State of the Industry Report, via Pet Food Processing (2025): 52% subscription use in 2024, 31% food.",
     "https://www.petfoodprocessing.net/articles/19128-us-pet-parents-spent-41-more-on-pet-products-in-2024"),
    ("S4", "APPA 2025 State of the Industry Report, via Pet Food Processing (2025): USD 65.8bn US pet food and treats in 2024.",
     "https://www.petfoodprocessing.net/articles/19123-us-pet-food-treat-industry-amasses-65-billion-in-sales"),
    ("S5", "Euromonitor International (2024), press release: global pet care USD 197.6bn in 2023; e-commerce 30% in 2024.",
     "https://www.euromonitor.com/press/press-releases/september-2024/pet-humanisation-and-premium-products-drive-global-pet-care-sales-up-by-5.9-to-usd197.6-billion-euromonitor-international"),
    ("S6", "Euromonitor International (2026), Top Five Trends Shaping Pet Care in 2026: ~USD 225bn, 35% e-commerce.",
     "https://www.euromonitor.com/article/top-five-trends-shaping-pet-care-in-2026"),
    ("S7", "Astute Analytica via GlobeNewswire (2024): pet dog subscription boxes USD 426.1m in 2023, USD 903.5m in 2032, 8.71% CAGR. Full report paywalled.",
     "https://www.globenewswire.com/news-release/2024/08/12/2928505/0/en/Pet-Dog-Subscription-Boxes-Market-Poised-to-Reach-USD-903-5-Million-by-2032-Astute-Analytica.html"),
    ("S8", "BARK, Inc. (2024), Form 10-K FY ended 31 March 2024, SEC: orders, AOV, DTC gross profit/margin, ad spend.",
     "https://www.sec.gov/Archives/edgar/data/1819574/000181957424000025/bark-20240331.htm"),
    ("S9", "BARK, Inc. (2025), Form 10-K FY ended 31 March 2025, SEC: 13.210m orders, 66.1% DTC gross margin.",
     "https://www.sec.gov/Archives/edgar/data/1819574/000181957425000024/bark-20250331.htm"),
    ("S10", "BARK, Inc. (2026), FY2026 results 8-K exhibit, SEC: marketing cut, revenue decline, 68.4% DTC GM ex-BARK Air.",
     "https://www.sec.gov/Archives/edgar/data/1819574/000162828026041892/exhibit991-q4fy26pressrele.htm"),
    ("S11", "BARK / Northern Star Acquisition Corp. (2021), preliminary FY2021 results via PRNewswire: LTV/CAC 6.3x FY, 6.6x Q4.",
     "https://www.prnewswire.com/news-releases/northern-star-acquisition-corp-and-bark-announce-barks-preliminary-fourth-quarter-and-fiscal-year-2021-results-and-reaffirm-fiscal-2022-outlook-301293361.html"),
    ("S12", "The Underbite (2026), analysis of pet subscription economics citing BARK disclosures: 5.3-8.9% monthly churn, USD 51.47 CAC, price tiers.",
     "https://www.theunderbite.co/marketing/pet-subscription-box-business"),
    ("S13", "Chewy (2025), Q4/FY2024 earnings call transcript: USD 11.86bn sales, 29.2% GM, 79.2% Autoship, 20.5m active customers, >400k Q4 new customers.",
     "https://tickertrends.io/transcripts/CHWY/Q4-earnings-transcript-2024"),
    ("S14", "Chewy, Autoship & Save program page: 35% first order (max USD 20), 5% ongoing, schedule/cancel anytime.",
     "https://www.chewy.com/b/autoship-save-15682"),
    ("S15", "Chewy (2024), Q1 2024 earnings call transcript: Autoship 77.6% of net sales, cohort retention commentary.",
     "https://tickertrends.io/transcripts/CHWY/Q1-earnings-transcript-2024"),
    ("S16", "Chewy (2024), Q3 2024 earnings call transcript: Autoship 80% of net sales, Chewy+ test, app retention commentary.",
     "https://tickertrends.io/transcripts/CHWY/Q3-earnings-transcript-2024"),
    ("S17", "Contrary Research (2025), The Farmer's Dog business breakdown: estimated USD 1.2bn annualized 2024 revenue (PitchBook-sourced).",
     "https://research.contrary.com/company/the-farmers-dog"),
    ("S18", "Everstood (2026), The Farmer's Dog teardown citing brand FAQ: 1-8 week cadence, pause/cancel, 50% first box.",
     "https://everstood.com/teardowns/farmersdog"),
    ("S19", "British Business Bank (2026), Butternut Box impact case study: eight markets, 1,200 staff, 29% YoY revenue growth.",
     "https://www.british-business-bank.co.uk/our-impact/case-studies/butternut-box"),
    ("S20", "MBS Group (2024), Butternut Box: GBP 126.7m FY2023 revenue, +82%, subscribers +43.5%, gross profit GBP 60.2m.",
     "https://www.thembsgroup.co.uk/external/butternut-box-grows-subscribers-and-increases-sales/"),
    ("S21", "IAB UK, tails.com case study: personalized dog food, 6,000-10,000 unique orders/day, UK/NI/France delivery.",
     "https://www.iabuk.com/bornonline/tails"),
    ("S22", "We Are SNS, tails.com influencer case study: 180 sign-ups at GBP 39.50 each (vendor-reported).",
     "https://wearesns.com/work/tails.com-case-study"),
    ("S23", "PawOffers (2026), tails.com estimate: GBP 15.06/box gross margin, 4.8% monthly churn, ~5.2:1 LTV:CAC (aggregator estimate).",
     "https://www.pawoffers.co.uk/deal/tails"),
    ("S24", "Metorik (2019), Scratch case study: >USD 30m ARR, cohort analysis, delivery-date control, friction/churn commentary.",
     "https://metorik.com/customer/scratch-subscription-dog-food-ruffling-up-the-pet-food-industry"),
    ("S25", "Joy Subscriptions (2026), Happy Paws Pack case study: four segmented Australian dog boxes.",
     "https://www.joysubscription.com/case-studies/happy-paws-pack-subscription-case-study"),
    ("S26", "Joy Subscriptions (2026), Mogupets case study: Singapore, 4/6/8-week intervals, zero recurring discount.",
     "https://www.joysubscription.com/case-studies/mogupets-subscription-case-study"),
    ("S27", "The Underbite / e27 (2026), Buddy Bites: USD 4.2m Series A, USD 6m ARR, 85.9% subscription revenue, 10,000 new customers.",
     "https://www.theunderbite.co/news/buddy-bites-4-2m-series-a"),
    ("S28", "Pet Industry News (2026), Lyka: AUD 67m Series C, >AUD 200m ARR, >100,000 active dogs.",
     "https://petnews.com.au/lyka-raises-67-million-to-fund-innovation-and-expansion"),
    ("S29", "Lima, Ramos & Oliveira (2024), 'Customer satisfaction in the pet food subscription-based online services', Electronic Commerce Research 24(2): 28,786 Trustpilot reviews. Abstract public; full text may be paywalled.",
     "https://link.springer.com/article/10.1007/s10660-024-09807-8"),
    ("S30", "Insightios (2026), voice-of-customer study of 6,000+ public comments on pausing/skipping/cancelling physical subscriptions.",
     "https://www.insightios.com/research/subscription-pause-vs-cancel"),
    ("S31", "McKinsey & Company (2018), 'Thinking inside the subscription box': survey of 5,093 US consumers; churn and continuation drivers.",
     "https://www.mckinsey.com/~/media/McKinsey/Industries/Technology%20Media%20and%20Telecommunications/High%20Tech/Our%20Insights/Thinking%20inside%20the%20subscription%20box%20New%20research%20on%20ecommerce%20consumers/Thinking-inside-the-subscription-box-New-research-on-ecommerce-consumers.ashx"),
    ("S32", "SUBTA / SubSummit (2024), State of Subscription Commerce Industry Outlook: active subscriber share and cancellation reasons.",
     "https://21921350.fs1.hubspotusercontent-na1.net/hubfs/21921350/SubSummit_AnnualReport2024.pdf"),
    ("S33", "Reviewlist/Makerio (2026), analysis of 500 recent US App Store reviews per pet app; Chewy 4.44 average, 11% 1-2 star.",
     "https://reviewlist.makerio.net/pet-apps-reviews/"),
    ("S34", "Freshpet (2025), FY2024 results 8-K exhibit, SEC: USD 975.2m net sales, 40.6% GAAP gross margin.",
     "https://www.sec.gov/Archives/edgar/data/1611647/000161164725000005/frpt-exx991x2025220.htm"),
    ("S35", "Noam Marketing, 5 Hounds by Dr Will case study: 38% lower CAC via full-funnel paid media (vendor-reported).",
     "https://www.noammarkting.com/5-hounds-by-dr-will/"),
    ("S36", "Euromonitor International (2024), Asia-Pacific pet care projected at USD 29bn in 2024.",
     "https://www.euromonitor.com/press/press-releases/june-2024/asia-pacifics-pet-care-market-projected-to-reach-usd$29-billion-in-2024---euromonitor-international"),
    ("S40", "MageLoyalty (2026), Ecommerce Customer Acquisition Cost Benchmarks: no trusted disclosed ecommerce LTV:CAC benchmark; 3:1 is vendor folklore.",
     "https://www.mageloyalty.com/benchmarks/customer-acquisition-cost"),
]
F += [P("10. References", h1),
      P("All URLs below were discovered via public web search/extract. Reference IDs match inline citations. "
        "Paywall status is noted where relevant.", small)]
for sid, desc, url in REFS:
    F += [P("<b>[%s]</b> %s <font color='#0E7C86'>%s</font>" % (sid, desc, url), small)]

doc.build(F)

# ---------------- One-page slide-ready summary ----------------
w, h = landscape(A4)
c = canvas.Canvas(SUMMARY, pagesize=(w, h))
c.setTitle("Three key takeaways - " + TITLE)
c.setAuthor("Bounty " + BID)
c.setFillColor(NAVY); c.rect(0, 0, w, h, fill=1, stroke=0)
c.setFillColor(TEAL); c.rect(0, h - 74, w, 74, fill=1, stroke=0)
c.setFillColor(colors.HexColor("#F2B544")); c.rect(0, 0, w, 9, fill=1, stroke=0)
c.setFillColor(colors.white)
c.setFont("Helvetica-Bold", 18)
c.drawString(34, h - 31, "SLIDE-READY SUMMARY | PET FOOD SUBSCRIPTION BOXES")
c.setFont("Helvetica", 10)
c.drawString(34, h - 53, "Retention drivers, churn patterns and unit economics 2024-2026  |  Bounty " + BID)

def card(x, y, cw, ch, n, head, lines):
    c.setFillColor(colors.white)
    c.roundRect(x, y, cw, ch, 8, fill=1, stroke=0)
    c.setFillColor(TEAL)
    c.roundRect(x, y + ch - 30, cw, 30, 8, fill=1, stroke=0)
    c.rect(x, y + ch - 40, cw, 10, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 12)
    c.drawString(x + 14, y + ch - 21, "KEY TAKEAWAY %d" % n)
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 12)
    c.drawString(x + 14, y + ch - 52, head)
    c.setFont("Helvetica", 9.6)
    yy = y + ch - 72
    for ln in lines:
        for wrap in textwrap.wrap(ln, 58):
            c.drawString(x + 14, yy, wrap)
            yy -= 13
        yy -= 4

cw = (w - 3 * 34 - 2 * 16) / 3
cy = h - 108
ch = 272
card(34, cy - ch, cw, ch, 1,
     "Market is bigger than the 'box' label",
     ["Narrow curated dog boxes: USD 426.1m (2023) to USD 903.5m (2032), 8.71% CAGR [S7].",
      "Analyst estimate: ~USD 0.50bn narrow in 2025; ~USD 2.3-3.3bn broad recurring delivery.",
      "US pet food/treats: USD 65.8bn (2024) [S4]; subscription use 52% (2024) to 49% (2025) [S3], [S2].",
      "Source mix: named operators TFD [S17], Butternut [S20], Lyka [S28], Buddy Bites [S27]."])
card(34 + cw + 16, cy - ch, cw, ch, 2,
     "Retention = fit, reliability, control",
     ["28,786 Trustpilot reviews: e-service quality, healthfulness, ingredients and packaging drive continuance [S29].",
      "6,000+ public comments: ~36% delivery/service, ~21% price, ~20% quality, ~13% personalization [S30].",
      "Only ~11% cite pile-up/cadence - flexibility helps, but cannot fix service or quality.",
      "Chewy Autoship 79.2% of FY24 sales [S13]; tails.com, Scratch and Mogupets show cadence control [S21], [S24], [S26]."])
card(34 + 2 * (cw + 16), cy - ch, cw, ch, 3,
     "Unit economics punish churn",
     ["BARK: 6.3x LTV/CAC (FY2021) [S11]; 5.3-8.9% monthly churn and USD 51.47 CAC (secondary [S12]).",
      "FY2026: USD 24.5m marketing cut, revenue -18.5%, DTC GM 68.4% ex-BARK Air [S10].",
      "Analyst estimates: BARK USD 20.03 gross profit/order [S8]; tails.com ~5.2:1 [S23].",
      "Implication: underwrite retention before scaling paid acquisition; 3:1 is folklore, not a measured benchmark [S40]."])

c.setFillColor(colors.HexColor("#D6E3E9"))
c.rect(34, 66, w - 68, 46, fill=1, stroke=0)
c.setFillColor(NAVY); c.setFont("Helvetica", 8.6)
foot = ("Public sources only. Full Astute report [S7] and Springer paper [S29] are paywalled beyond public "
        "abstracts/press releases; vendor case studies are self-reported. Derived figures labelled analyst estimate. "
        "Full report: bountix_%s.pdf" % BID)
for i, ln in enumerate(textwrap.wrap(foot, 130)):
    c.drawString(44, 95 - i * 12, ln)
c.showPage()
c.save()

print("MAIN", MAIN, os.path.getsize(MAIN))
print("SUMMARY", SUMMARY, os.path.getsize(SUMMARY))
