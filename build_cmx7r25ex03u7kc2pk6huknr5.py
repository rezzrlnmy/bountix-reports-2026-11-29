#!/usr/bin/env python3
"""Build the Bountix micro-SaaS monetization research report PDF (reportlab)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                               Table, TableStyle, KeepTogether)
from reportlab.lib import colors

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7r25ex03u7kc2pk6huknr5.pdf"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

PW, PH = A4
LM = RM = 18 * mm
TM = 16 * mm
BM = 17 * mm
AVAIL = PW - LM - RM

body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.0,
                     alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14, leading=17,
                   spaceBefore=12, spaceAfter=5, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.8, leading=13.5,
                   spaceBefore=8, spaceAfter=3, keepWithNext=1)
small = ParagraphStyle("small", fontName="Helvetica", fontSize=8, leading=10.5,
                      textColor=colors.HexColor("#333333"), spaceAfter=4)
title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=25,
                      spaceAfter=4)
subtitle = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=11, leading=14,
                         textColor=colors.HexColor("#333333"), spaceAfter=8)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.2, leading=8.9)
cellb = ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=7.2, leading=8.9)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=10, bulletIndent=2, spaceAfter=3)

story = []

# ---------------------------------------------------------------- page 1
story.append(Paragraph("Monetization diversity in niche micro-SaaS acquisitions",
                      title))
story.append(Paragraph(
    "How subscription tiers, usage-based pricing, add-on marketplace fees and licensing "
    "shape price multiples and buyer type across worldwide markets, 2020 onward", subtitle))
story.append(Paragraph(
    "Research report | Junior level | 13 public sources | 3 December 2026", small))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "<b>Executive summary</b>", h1))

story.append(Paragraph(
    "Micro-SaaS, defined here as software with trailing twelve-month revenue of about "
    "US$1 million or less [S1], is not one market but a set of transactions struck on "
    "different denominators. The most important finding is that many published comparisons "
    "of multiples are invalid, because buyers and sellers divide headline price by "
    "different things: revenue, gross profit, seller's discretionary earnings (SDE) or net "
    "profit. A 3.9x sale on net profit and a 1.48x sale on revenue can describe the same "
    "business [S2]."))

story.append(Paragraph(
    "Four monetization models dominate the micro-SaaS landscape. Tiered subscription "
    "pricing remains the default for workflow and collaboration tools. Usage-based pricing "
    "aligns cost with consumption and is strongest where usage tracks customer value, but "
    "it makes revenue harder to forecast. Add-on and marketplace fees turn a core product "
    "into a platform and shift part of the value chain to a third party. Licensing, once "
    "the default in enterprise software, survives in niches that need control, "
    "on-premises deployment or predictable budget treatment [S7]."))

story.append(Paragraph(
    "No model determines a price on its own. Deal size, growth, retention, customer "
    "concentration and the buyer's strategic rationale move multiples more than the "
    "pricing label. The evidence assembled here shows private SaaS transactions clearing at "
    "a median of about 4.1x revenue in 2024, against 5.6x for public peers, while "
    "marketplace micro-SaaS sales clustered near 3.9x net profit, a lower-looking figure "
    "that reflects a much smaller and less diversified denominator [S1][S2][S3]."))

story.append(Paragraph(
    "Geography matters more for deal availability than for model choice. Europe accounted "
    "for roughly a quarter of recorded SaaS deals in the decade to 2024, with the United "
    "Kingdom the largest national market, and disclosed UK small-software transactions "
    "have recently cleared at 1.7x to 2.9x revenue [S4][S5]."))

story.append(Paragraph(
    "For a seller, the practical implication is to make the revenue denominator legible "
    "and revenue quality provable. For a buyer, the implication is to value the model, "
    "not the label."))

story.append(PageBreak())

# ---------------------------------------------------------------- 2 scope
story.append(Paragraph("2. Scope, method and terminology", h1))
story.append(Paragraph(
    "<b>Scope.</b> This report covers monetization models in small software businesses "
    "sold or acquired from 2020 onward, with emphasis on targets of about US$1 million or "
    "less in trailing twelve-month revenue. It covers angel and individual buyers, "
    "micro-private-equity (micro-PE) funds, search funds and strategic acquirers. It does "
    "not value any specific company and does not recommend a transaction.", body))
story.append(Paragraph(
    "<b>Method.</b> The analysis synthesises 13 public sources: marketplace transaction "
    "data, investment-bank and advisory M&amp;A reports, survey research and disclosed deal "
    "records. Figures are reported as published. Where sources differ, the difference is "
    "explained rather than averaged. No figure is extrapolated beyond the source that "
    "reports it, and no source is treated as a market quote for a particular business.", body))
story.append(Paragraph(
    "<b>Terminology.</b> <i>Multiple</i> always names its denominator. <i>Net revenue "
    "retention</i> (NRR) is revenue from the existing customer base in the current period "
    "divided by that base in the prior period. <i>Hybrid pricing</i> means a recurring "
    "platform fee plus a consumption or add-on charge [S7]. <i>SDE</i> is seller's "
    "discretionary earnings as reported by the data provider, before adjustments the "
    "provider does not make.", body))
story.append(Paragraph(
    "<b>Estimates.</b> Where this report reasons from published data, the arithmetic is "
    "shown and labelled illustrative. Every figure is attributed to a named source; none "
    "is presented as a precise market observation.", body))

# ---------------------------------------------------------------- 3 framework
story.append(Paragraph("3. Classification framework: models mapped to deal types", h1))
story.append(Paragraph(
    "The framework maps each monetization model to the deal types it most often supports, "
    "the denominator a buyer is likely to use, and the evidence that separates a healthy "
    "deployment from a fragile one. It is written to be applied without further training: "
    "read across a row, then test the target against the evidence column. The framework is "
    "a screening tool, not a valuation formula; it identifies what to ask, not what to pay.", body))

fw = [[Paragraph("Model", cellb), Paragraph("What it monetises", cellb),
       Paragraph("Deal types it supports", cellb), Paragraph("Buyer's lens", cellb),
       Paragraph("Evidence that matters", cellb)],
      [Paragraph("Tiered subscription", cell),
       Paragraph("Seats, features, usage allowances", cell),
       Paragraph("Owner-operator sale; micro-PE platform; strategic bolt-on", cell),
       Paragraph("Recurring revenue, ARR, churn", cell),
       Paragraph("NRR above 100%; low customer concentration", cell)],
      [Paragraph("Usage-based / consumption", cell),
       Paragraph("API calls, transactions, compute, minutes", cell),
       Paragraph("Micro-PE; platform roll-up; strategic", cell),
       Paragraph("Revenue quality; predictability", cell),
       Paragraph("Committed minimums; usage concentration; cost to serve", cell)],
      [Paragraph("Add-on and marketplace fees", cell),
       Paragraph("Distribution or transaction value", cell),
       Paragraph("Platform-led acquisition; strategic", cell),
       Paragraph("Take-rate; counterparty dependency", cell),
       Paragraph("Revenue share by platform; fee-change notice", cell)],
      [Paragraph("Licensing", cell),
       Paragraph("Right to use software, often on-premises", cell),
       Paragraph("Strategic or enterprise; niche vertical", cell),
       Paragraph("Licence backlog; renewal", cell),
       Paragraph("Support renewal; conversion to subscription", cell)],
      [Paragraph("Hybrid (base plus usage or add-ons)", cell),
       Paragraph("Subscription floor plus variable increment", cell),
       Paragraph("Most common micro-SaaS structure; micro-PE; strategic", cell),
       Paragraph("Blended growth; mix shift", cell),
       Paragraph("Component-level growth and NRR", cell)]]
t1 = Table(fw, colWidths=[AVAIL * x for x in (0.16, 0.18, 0.24, 0.20, 0.22)], repeatRows=1)
t1.setStyle(TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#888888")),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8e8e8")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
]))
story.append(t1)
story.append(Paragraph("Table 1. Classification framework mapping monetization models to deal types, buyer lenses and diligence evidence.", small))
story.append(Paragraph(
    "The first model, tiered subscription, sells access in packages that differ by seats, "
    "features or usage allowances. It suits products with predictable seat-based workflows "
    "and gives buyers recurring, contract-backed revenue. Its weakness is that price can "
    "track headcount rather than value, so growth stalls when the customer base stops "
    "hiring. The second, usage-based pricing, charges for consumption such as API calls, "
    "transactions, compute or minutes. It aligns cost with use and can support strong "
    "expansion, but it produces lumpy revenue and can penalise the most productive "
    "customers unless caps or commitments are added. The third, add-on and marketplace "
    "fees, monetises distribution or adjacent transactions while a marketplace, app store "
    "or partner network takes a share or provides reach. It widens the funnel but "
    "introduces platform dependency and, in app-store contexts, regulatory fee changes. "
    "The fourth, licensing, sells the right to use software rather than access to a "
    "service, and fits on-premises, regulated or air-gapped deployments; it produces large, "
    "lumpy licence revenue and a recurring services stream, but weak conversion to "
    "subscription unless the vendor modernises the offering.", body))
story.append(Paragraph(
    "The models are not mutually exclusive. Most real micro-SaaS businesses combine a "
    "subscription base with usage or add-ons, and hybrid is increasingly the modal "
    "arrangement: in a 2025 survey of more than 240 software companies, hybrid pricing "
    "rose from 27% to 41% as the primary model over twelve months, while seat-based "
    "pricing fell from 21% to 15% and flat-fee subscriptions from 29% to 22% [S7].", body))

# ---------------------------------------------------------------- 4 pricing
story.append(Paragraph("4. What micro-SaaS deals are actually priced on", h1))
story.append(Paragraph(
    "Two facts organise this section. First, the median private-SaaS revenue multiple was "
    "4.1x in 2024, against 5.6x for public SaaS, a 36% public premium [S3]. Second, the "
    "median revenue at sale across private software deals was US$5.9 million, so the "
    "typical 2024 transaction was an order of magnitude larger than a micro-SaaS target "
    "[S3]. Micro-SaaS is priced in a thinner, more opaque market where sellers often use "
    "profit rather than revenue.", body))
story.append(Paragraph(
    "Marketplace data behave differently from advisory data. Acquire.com reported a median "
    "of 3.9x yearly net profit across 129 confirmed SaaS sales in 2025 and the same median "
    "across 205 sales in 2024 [S2]. BVR DealStats, covering the information sector, "
    "reported 2.9x SDE and 1.48x revenue in 2024, falling to 2.4x SDE and 1.06x revenue "
    "in 2025, while EBITDA multiples held at 5.9x in both years [S2]. The divergence "
    "matters: falling revenue and SDE multiples alongside a stable EBITDA multiple "
    "indicate that margin discipline, not top-line growth, is setting price.", body))
story.append(Paragraph(
    "Advisory datasets tell the same story at a larger scale. Software Equity Group counted "
    "a median 4.0x trailing revenue across 2,784 SaaS acquisitions in the twelve months to "
    "the second quarter of 2026 [S8]. Aventis Advisors, using 543 deals from 2015 to early "
    "2026, reported a median 4.5x revenue with an interquartile range of 2.4x to 8.1x; its "
    "yearly median fell to 2.9x in 2024 and recovered to 3.8x in 2025 [S8]. Its longer "
    "series shows a 2015-2024 median of 4.7x, with a quarter of deals above 8.3x, and a "
    "2024 median near 3x [S4].", body))
story.append(Paragraph(
    "Three consequences follow. First, size discounts are real: sub-US$1 million ARR "
    "businesses are conventionally valued at 2.5x to 4x revenue or 4x to 6x SDE, while "
    "US$10 million to US$20 million ARR businesses clear at 4x to 6x revenue [S8]. Second, "
    "profit-based and revenue-based prices are not comparable: a 3.9x net-profit multiple "
    "implies a very different enterprise value from 1.48x revenue unless margins are "
    "extremely high [S2]. Third, buyer type changes the lens: strategic acquirers have "
    "historically paid a 1.5x to 2x premium over financial buyers on comparable deals, and "
    "private companies trade at a 30% to 50% discount to comparable public peers [S12]. "
    "For scale, private SaaS transactions in 2024-2025 have generally ranged from 3x to 10x "
    "ARR for companies of US$3 million to US$50 million ARR, with the top quartile clearing "
    "8x to 12x for exceptional growth and retention [S11].", body))

bm = [[Paragraph("Segment or transaction", cellb), Paragraph("Denominator", cellb),
       Paragraph("Median multiple", cellb), Paragraph("Period", cellb),
       Paragraph("Source", cellb)],
      [Paragraph("Acquire.com SaaS sales (US marketplace)", cell),
       Paragraph("Price divided by yearly net profit", cell),
       Paragraph("3.9x (205 deals); 3.9x (129 deals)", cell),
       Paragraph("2024; 2025", cell), Paragraph("[S1][S2]", cell)],
      [Paragraph("BVR DealStats, information sector", cell),
       Paragraph("Price divided by SDE", cell),
       Paragraph("2.9x; 2.4x", cell), Paragraph("2024; 2025", cell), Paragraph("[S2]", cell)],
      [Paragraph("BVR DealStats, information sector", cell),
       Paragraph("Price divided by EBITDA", cell),
       Paragraph("5.9x; 5.9x", cell), Paragraph("2024; 2025", cell), Paragraph("[S2]", cell)],
      [Paragraph("BVR DealStats, information sector", cell),
       Paragraph("Price divided by revenue", cell),
       Paragraph("1.48x; 1.06x", cell), Paragraph("2024; 2025", cell), Paragraph("[S2]", cell)],
      [Paragraph("Software Equity Group, reported by FounderPath", cell),
       Paragraph("Trailing revenue", cell),
       Paragraph("4.0x (2,784 deals)", cell),
       Paragraph("12 months to Q2 2026", cell), Paragraph("[S8]", cell)],
      [Paragraph("Aventis Advisors, reported by FounderPath", cell),
       Paragraph("Revenue", cell),
       Paragraph("4.5x; interquartile 2.4x to 8.1x", cell),
       Paragraph("2015 to early 2026 (543 deals)", cell), Paragraph("[S8]", cell)],
      [Paragraph("Aventis Advisors", cell),
       Paragraph("Revenue", cell),
       Paragraph("About 3.0x (2024); 4.7x (2015-2024 median)", cell),
       Paragraph("2015 to 2024", cell), Paragraph("[S4]", cell)],
      [Paragraph("Saasrise / PitchBook, private and public SaaS", cell),
       Paragraph("Revenue", cell),
       Paragraph("4.1x private; 5.6x public", cell),
       Paragraph("2024", cell), Paragraph("[S3]", cell)],
      [Paragraph("Saasrise, global and US samples", cell),
       Paragraph("Revenue", cell),
       Paragraph("4.8x global; 5.5x US", cell),
       Paragraph("2015 to 2024", cell), Paragraph("[S3]", cell)],
      [Paragraph("Conventional size bands, reported by FounderPath", cell),
       Paragraph("SDE or ARR", cell),
       Paragraph("2.5x-4x SDE under US$1M ARR; 4x-6x revenue at US$10-20M ARR", cell),
       Paragraph("Current guidance", cell), Paragraph("[S8]", cell)]]
t2 = Table(bm, colWidths=[AVAIL * x for x in (0.27, 0.17, 0.27, 0.18, 0.11)], repeatRows=1)
t2.setStyle(TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#888888")),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8e8e8")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
]))
story.append(t2)
story.append(Paragraph("Table 2. Reported private-SaaS and micro-market multiples by segment and denominator. Denominators are not interchangeable.", small))

# ---------------------------------------------------------------- 5 models
story.append(Paragraph("5. The four monetization models in detail", h1))
story.append(Paragraph(
    "The models differ in what they charge for and, therefore, in what a buyer must "
    "underwrite. The subsections below define each model, explain the buyer's logic, give "
    "an illustrative product example and name the principal risk. The examples are "
    "mechanics illustrations, not transactions analysed in this report.", body))

story.append(Paragraph("5.1 Tiered subscription", h2))
story.append(Paragraph(
    "<b>Definition.</b> Tiered subscription pricing sells access in packages that differ by "
    "seats, features or usage allowances. It is the default for collaboration, "
    "project-management and vertical workflow tools because the buyer's need scales with "
    "users or locations. <b>Why buyers like it.</b> Revenue is recurring and contractually "
    "observable, which supports ARR-based valuation and comparison across deals; diligence "
    "can focus on churn, seat expansion and plan mix rather than consumption forecasting. "
    "<b>Acquisition logic.</b> The multiple is usually applied to ARR or recurring revenue, "
    "and price is sensitive to NRR. A seller with flat seats and no expansion path is "
    "valued on the current run-rate, not on an assumed upgrade curve. <b>Example.</b> Slack's "
    "paid plans are organised by tier and, for larger accounts, by app and compliance "
    "features, monetising users and workflow depth rather than raw consumption. "
    "<b>Risks.</b> Seat-based pricing can lag value adoption when a customer automates work "
    "without reducing seats, and pricing pressure is strongest in crowded categories with "
    "easy substitution.", body))

story.append(Paragraph("5.2 Usage-based and consumption pricing", h2))
story.append(Paragraph(
    "<b>Definition.</b> Usage-based pricing charges for consumption, either alone or with a "
    "platform fee, and aligns the customer's cost with value delivered. <b>Why buyers like "
    "it.</b> It can produce the highest NRR in the top quartile, because spend rises as the "
    "account succeeds: one benchmark reports about 120% median NRR for usage-based pricing "
    "against about 110% for subscription-only peers [S10], and a vendor survey reports that "
    "33% of usage-based companies reach NRR of 120% or more [S7]. <b>Acquisition "
    "logic.</b> Buyers value usage businesses on revenue quality: committed minimums, "
    "usage concentration and the cost of serving the largest accounts matter more than "
    "headline ARR, and predictability is weaker, so some buyers apply a discount or a "
    "committee to the revenue multiple. <b>Example.</b> Twilio monetises communication "
    "volume through per-message and per-segment pricing, so the bill rises with usage rather "
    "than seats. <b>Risks.</b> Revenue can fall as fast as it grows: the same consumption "
    "curve that produces expansion can produce a downgrade, forecast error is higher, and "
    "variable cost is harder for the buyer to model.", body))

story.append(Paragraph("5.3 Add-on and marketplace fees", h2))
story.append(Paragraph(
    "<b>Definition.</b> Add-on and marketplace fees monetise distribution or adjacent "
    "transactions: the vendor takes a share of a transaction on its platform, or a marketplace "
    "takes a share of app sales, while the core subscription remains the anchor. "
    "<b>Why buyers like it.</b> Marketplace economics can lower customer acquisition cost by "
    "borrowing another party's traffic, and transaction-based add-ons scale with the "
    "customer's activity rather than with seats. <b>Acquisition logic.</b> Buyers separate "
    "core recurring revenue from fee revenue, because the latter may be shared with a "
    "platform and is exposed to platform policy; a high take-rate is worth less if the "
    "platform can change the fee. <b>Example.</b> Apple's App Store charges a standard 30% "
    "commission on in-app digital goods, reduced to 15% for qualifying small businesses "
    "and for subscriptions after the first year, illustrating how a marketplace fee is "
    "both a revenue source and a regulatory variable. <b>Risks.</b> Platform dependency is "
    "central: a fee change, delisting or ranking shift can remove a large share of revenue "
    "overnight, and app-store commission rules are an active pricing-pressure channel.", body))

story.append(Paragraph("5.4 Licensing", h2))
story.append(Paragraph(
    "<b>Definition.</b> Licensing sells the right to use software, often with a perpetual "
    "term plus annual support or maintenance, or under a subscription licence, and dominates "
    "on-premises, regulated and air-gapped environments. <b>Why buyers like it.</b> Licences "
    "give control over deployment and data residency, and the fee is predictable at "
    "signature; support contracts then create an annuity. <b>Acquisition logic.</b> Buyers "
    "value licence backlog and renewal rates separately from current licence revenue, "
    "because a licence book does not renew itself, and support margins often carry more "
    "value than the licence. <b>Example.</b> Adobe's shift from the perpetual Creative Suite "
    "to the subscription Creative Cloud is a clear illustration of licensing being converted "
    "into recurring revenue, changing both revenue timing and customer lock-in. "
    "<b>Risks.</b> Conversion is expensive and can depress near-term revenue while customers "
    "migrate, and a perpetual licence base can leave a vendor with a large installed base "
    "and a weak recurring base, which buyers penalise in the multiple.", body))

story.append(Paragraph("5.5 Hybrid arrangements are the modal case", h2))
story.append(Paragraph(
    "Most micro-SaaS businesses are hybrids: a platform subscription plus per-use overages, "
    "or a core licence plus marketplace add-ons. The commercial case for a usage element "
    "rests on expansion, but the forecast must model both components separately, because a "
    "single blended growth rate conceals the fact that the subscription floor funds the "
    "usage tail. Buyers who see a blended figure often test whether the variable component "
    "is growing faster or slower than the base, since divergence between the two is the "
    "clearest early signal of pricing-model stress.", body))

# ---------------------------------------------------------------- 6 model vs buyer
story.append(Paragraph("6. Model choice, price multiples and buyer type", h1))
story.append(Paragraph(
    "The relationship between model and multiple is weaker than the model list suggests, "
    "because every model can be priced on revenue or on profit. What differs is the risk "
    "the buyer is underwriting.", body))
story.append(Paragraph(
    "<b>Tiered subscription buyers underwrite retention.</b> The question is whether "
    "existing customers spend more without new sales. Where NRR exceeds 100%, the base "
    "compounds and the multiple can sit at the upper end of the size band; where NRR is near "
    "or below 100%, the buyer is financing a static asset and the multiple compresses toward "
    "the floor [S10]. <b>Usage-based buyers underwrite utilisation and cost to serve.</b> A "
    "high NRR is not sufficient if the largest accounts consume a disproportionate share of "
    "infrastructure; contribution margin per unit of consumption matters more. Benchmarks "
    "show hybrid companies growing at a median 21% and subscription-only companies at 20%, "
    "against 13% for pure usage-only businesses, a reminder that pure usage is a minority, "
    "higher-risk structure [S7]; buyers therefore favour a committed minimum or a hybrid "
    "floor. <b>Add-on and marketplace buyers underwrite platform durability.</b> A fee stream "
    "that depends on a third party's catalogue, ranking or commission schedule carries "
    "counterparty risk that a direct subscription does not, so diligence should quantify "
    "revenue share by platform and the notice period for fee changes. "
    "<b>Licensing buyers underwrite renewal and conversion.</b> Value sits in the support "
    "annuity and in the option value of a future migration to subscription; a licence-heavy "
    "book with low renewal is worth less than its headline revenue suggests.", body))
story.append(Paragraph(
    "Buyer type then sets the discount. Micro-PE and search-fund buyers prioritise cash flow "
    "and a defensible niche, so they favour profit-based pricing and often apply a size "
    "discount; strategic buyers can pay a premium for cross-sell or data synergies and have "
    "historically paid 1.5x to 2x more than financial buyers on comparable deals [S8]. Private "
    "equity firms led SaaS acquisition activity in 2024, accounting for 57% of deals, while "
    "strategic buyers represented 42% [S13]. The "
    "practical rule for a seller is to present the same business on both denominators, with "
    "the margin bridge, so the buyer can see which one is being quoted.", body))

# ---------------------------------------------------------------- 7 geography
story.append(Paragraph("7. Geographic spread and deal-size structure", h1))
story.append(Paragraph(
    "Geographic spread is a deal-availability story before it is a pricing story. Aventis "
    "Advisors recorded 3,598 SaaS deals between 2013 and the end of 2024, with 2024 volume "
    "up more than 41% on 2023; Europe was the second-largest region with 912 deals, 25.3% "
    "of the total, and the United Kingdom led with 269 transactions [S4]. Saasrise reports "
    "that Europe has grown to roughly 20% of global SaaS deals, led by the United Kingdom, "
    "France, Germany and the Netherlands, and that the ten-year median revenue multiple was "
    "4.8x globally but 5.5x in the United States sample [S3]. Silverpeak's review of "
    "European and North American software M&amp;A notes that North American buyers held a "
    "smaller share of European deals by volume but a larger share by value, and that 37 "
    "disclosed European software deals between US$100 million and US$1 billion were "
    "completed in 2024 [S6]. That value skew is consistent with a market in which large "
    "European assets attract cross-border capital while small European businesses are sold "
    "domestically or to regional buyers.", body))
story.append(Paragraph(
    "At the small end, PKF Smith Cooper puts UK software M&amp;A at roughly 500 deals a year, "
    "about two-thirds of European software deal volume, with fintech the largest sub-sector "
    "at about 20% [S5]. Disclosed UK transactions show how thin the margins can be: "
    "Microlise's sale of Enterprise Software Systems in January 2024 was priced at up to "
    "GBP 8.5 million on revenue of about GBP 5.1 million, or up to 1.7x revenue and 8.5x "
    "adjusted EBITDA; Software Circle's acquisition of Link Maker in July 2024 was priced at "
    "up to GBP 4.5 million on GBP 1.56 million of revenue, or 2.9x revenue and 5.1x EBIT "
    "[S5]. These are not micro-SaaS deals in the US$1 million-and-under sense, but they "
    "show the same denominator problem: 1.7x revenue and 8.5x EBITDA describe a business "
    "with a thin EBITDA margin, and the two numbers are not competing estimates of value.", body))
story.append(Paragraph(
    "Three regional conclusions follow. First, model choice is not strongly regional: tiered "
    "and hybrid subscription dominate where seat-based workflows are common, and usage-based "
    "models cluster in infrastructure and communication products worldwide. Second, deal "
    "availability is regional: Europe's share of recorded deals is substantial, but disclosed "
    "small-software multiple data is thinner than US marketplace data, so European sellers "
    "should expect more bilateral negotiation and less comparable pricing. Third, "
    "cross-border activity is concentrated at the top of the market; the middle and small "
    "end is served by local buyers, regional private equity and founder networks.", body))

reg = [[Paragraph("Region or period", cellb), Paragraph("Recorded volume", cellb),
        Paragraph("Median multiple as reported", cellb), Paragraph("Source", cellb),
        Paragraph("Comparison caveat", cellb)],
       [Paragraph("Global, 2015-2024", cell), Paragraph("All recorded SaaS deals", cell),
        Paragraph("4.8x revenue", cell), Paragraph("[S3]", cell),
        Paragraph("US sample higher at 5.5x", cell)],
       [Paragraph("United States, ten years to 2024", cell), Paragraph("US SaaS deals", cell),
        Paragraph("5.5x revenue", cell), Paragraph("[S3]", cell),
        Paragraph("Selected US sample", cell)],
       [Paragraph("Europe, 2013-2024", cell),
        Paragraph("912 deals, 25.3% of total", cell),
        Paragraph("4.7x revenue (2015-2024 median)", cell), Paragraph("[S4]", cell),
        Paragraph("UK led with 269 deals", cell)],
       [Paragraph("United Kingdom, current", cell), Paragraph("About 500 deals a year", cell),
        Paragraph("1.7x-2.9x revenue in disclosed cases", cell), Paragraph("[S5]", cell),
        Paragraph("Small number of deals; denominators vary", cell)],
       [Paragraph("Europe, 2024, US$100m-US$1bn", cell), Paragraph("37 disclosed deals", cell),
        Paragraph("Not reported", cell), Paragraph("[S6]", cell),
        Paragraph("Large-cap end; cross-border skew", cell)]]
t3 = Table(reg, colWidths=[AVAIL * x for x in (0.22, 0.20, 0.26, 0.10, 0.22)], repeatRows=1)
t3.setStyle(TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#888888")),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8e8e8")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
]))
story.append(t3)
story.append(Paragraph("Table 3. Regional deal volume and reported multiples. Sources use different denominators and deal-selection rules.", small))

# ---------------------------------------------------------------- 8 risks
story.append(Paragraph("8. Regulatory and pricing-pressure risks", h1))
story.append(Paragraph(
    "<b>Subscription and tiered pricing</b> face consumer-protection and auto-renewal rules, "
    "price-display requirements and, in some jurisdictions, scrutiny of dark patterns. The "
    "risks are procedural but can force repricing or cancellation rights. <b>Usage-based "
    "pricing</b> faces the sharpest forecasting and fairness scrutiny: per-unit pricing can "
    "be perceived as unpredictable, and enterprise buyers and regulators increasingly demand "
    "caps, committed spend or clear metering, while price changes can trigger termination "
    "rights in multi-year terms. <b>Marketplace and add-on fees</b> face the most active "
    "regulation. App-store commission levels have been the subject of litigation and "
    "legislative challenge in several jurisdictions, and fee changes redistribute value "
    "between platform, vendor and developer; a vendor dependent on a marketplace fee should "
    "treat a policy change as a material risk event, not a pricing detail. "
    "<b>Licensing</b> faces antitrust and merger-control scrutiny in consolidation markets, "
    "with authorities focusing on roll-up activity and on acquisitions of smaller targets by "
    "larger entities, which can affect deal timing and certainty even where the target is "
    "tiny [S9]. Across all models, the common pricing pressure is substitution: buyers can "
    "switch tools, renegotiate at renewal or internalise a function. The defence is switching "
    "cost and data, not the label on the invoice.", body))

# ---------------------------------------------------------------- 9 limitations
story.append(Paragraph("9. Limitations and what would change the conclusion", h1))
story.append(Paragraph(
    "This is a synthesis of public data, not a valuation or a deal advisory. Four limits "
    "matter. First, published multiples use different denominators, so cross-market "
    "comparison is directional. Second, disclosed deals are selected: parties disclose when "
    "a price or multiple is favourable or newsworthy, and marketplace data covers only "
    "businesses listed on that marketplace. Third, most datasets report trailing figures, "
    "which cannot capture a recent pricing change. Fourth, survey evidence on pricing models "
    "is vendor-commissioned or practitioner-sourced and records the primary model by "
    "self-declaration, not revenue mix. What would change the conclusion: a transaction-level "
    "dataset that prices the same business on a consistent denominator across regions, or "
    "evidence that pricing-model mix explains more variance in multiples than size, growth "
    "and retention do. Neither is available in the public sources used here.", body))

# ---------------------------------------------------------------- references
story.append(Paragraph("References", h1))
refs = [
 "[S1] Acquire.com (2025). <i>Annual Multiples Report 2025</i>. https://blog.acquire.com/wp-content/uploads/2025/02/acquire-annual-report-2025.pdf",
 "[S2] Livmo (2026). <i>How to Value a Micro-SaaS</i>. https://livmo.com/blog/micro-saas-valuation/",
 "[S3] Saasrise (2025). <i>The SaaS M&amp;A Report 2025</i>. https://www.saasrise.com/blog/the-saas-m-a-report-2025",
 "[S4] Aventis Advisors (2025). <i>SaaS M&amp;A Transactions: Insights and Trends in 2024</i>. https://aventis-advisors.com/saas-ma-landscape/",
 "[S5] Mastella Group (2026). <i>UK B2B software and tech-enabled services M&amp;A 2026: what owners should know before they sell</i>. https://mastellagroup.com/insights/software-tech-enabled-ma-2026/",
 "[S6] Silverpeak (2025). <i>Software M&amp;A Report 2024</i>. https://www.silverpeakib.com/wp-content/uploads/2025/02/Software-MA-report-H2-2024.pdf",
 "[S7] Karter McKinley (2025). <i>SaaS pricing models: moving beyond per-seat to usage and outcomes</i>. https://kartermckinley.com/insights/saas-pricing-models",
 "[S8] FounderPath (2026). <i>SaaS Multiples and Valuation Guide for Founders</i>. https://founderpath.com/blog/saas-multiples",
 "[S9] FE International (2024). <i>2024 SaaS M&amp;A Report</i>. https://www.scribd.com/document/744345024/2024",
 "[S10] B2B Growth Hacking (2025). <i>Net revenue retention benchmarks (B2B SaaS)</i>. https://b2bgrowthhacking.com/benchmarks/net-revenue-retention",
 "[S11] TechCo / FIH (2026). <i>Tech Valuations: How Software and SaaS Companies Are Valued</i>. https://fih.com/saas-valuation",
 "[S12] Alex Berman (2024). <i>SaaS Revenue Multiples: What Your Business Is Worth</i>. https://alexberman.com/saas-revenue-multiples-2024",
 "[S13] SaaS Barometer (2025). <i>SaaS M&amp;A Volumes and Valuations</i>. https://thesaasbarometer.substack.com/p/saas-m-and-a-volumes-and-valuations",
]
for r in refs:
    story.append(Paragraph(r, ParagraphStyle("ref", parent=small, leftIndent=12, firstLineIndent=-12, spaceAfter=3)))

def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(colors.HexColor("#555555"))
    canv.drawString(LM, 10 * mm, "Micro-SaaS monetization diversity | Bountix research report")
    canv.drawRightString(PW - RM, 10 * mm, "Page %d" % doc.page)
    canv.restoreState()

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                       topMargin=TM, bottomMargin=BM,
                       title="Monetization diversity in niche micro-SaaS acquisitions",
                       author="Bountix research desk",
                       subject="Research report on micro-SaaS monetization models and acquisition multiples")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("built", OUT, os.path.getsize(OUT))
