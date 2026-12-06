"""Section 4 - distribution channel viability and D2C versus retail economics."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak
from rpt_base import P, B, src, data_table


def build():
    f = []
    f.append(P("4  Distribution channel viability and D2C versus retail economics", "h1num"))
    f.append(P("Direct channels keep the margin and lose the advice; retail keeps the advice and takes the margin", "h1"))
    f.append(P(
        "Channel choice is a margin-and-advice trade. Benchmark data show gross margins from <b>25 to 75 "
        "per cent</b> depending on channel and mix, but net margins settle at <b>5 to 15 per cent</b> once "
        "freight, returns and advertising are charged [S23, S24, S26, S27]. Fulfilment and packaging add "
        "<b>16 per cent</b> of revenue at a <b>USD 30</b> average order, <b>6 per cent</b> at USD 75 and "
        "<b>3 per cent</b> at USD 150 before postage [S40], and returns of <b>8-15 per cent</b> add "
        "handling and restocking on top. At a non-product cost of <b>EUR 81-121</b> per order, the cited "
        "break-even order value is about <b>EUR 126</b> [S24].",
        "body"))
    f.append(P(
        "US sales structure supports direct: store sales grew only slightly over the first ten months of "
        "2025 while online furniture sales grew much faster [S15, S48], and online furniture's share of "
        "US sales is tracked in the low-to-mid thirties, rising each year [S16]. The same studies find "
        "online purchase as the default for functional, smaller items and in-store preference for large, "
        "expensive or design-led purchases [S17, S18]. Modular furniture is both: small components sell "
        "online, assembled pieces need verification.",
        "body"))

    f.append(P("4.1  Channel comparison", "h2"))
    f.append(data_table(
        ["Channel", "Margin position", "Cost evidence", "Viability verdict"],
        [["D2C own site",
          "Highest gross; net 5-15% [S23, S26]",
          "Fulfilment 16% at USD 30 AOV; EUR 81-121 non-product per order [S24, S40]",
          "Viable above the EUR 126 break-even; needs paid acquisition to overcome the consultation gap"],
         ["D2C + showroom partner",
          "Lower gross, lower acquisition cost",
          "Showroom fee or commission; consultation still needed [S17]",
          "Best first-phase model: advice without building a sales force"],
         ["Retail / partner shop",
          "Wholesale discount, 25-45% gross depending on mix [S27]",
          "Returns and markdowns borne by brand; delivery to store",
          "Useful for trust and volume, weak for margin and data"],
         ["Marketplace",
          "Commission plus ads; net near zero at low AOV",
          "Fee stack plus freight; returns to marketplace",
          "Not a launch channel; use only for demand testing"],
         ["Dropshipping / fulfilment-as-a-service",
          "25-45% gross, 5-15% net [S24, S25]",
          "EUR 81-121 non-product per order; break-even EUR 126 [S24]",
          "Reject as a launch model; acceptable only for a small test batch"]],
        [1.35, 1.55, 2.05, 2.05]))
    f.append(src(
        "S23, S24, S25, S26 (margin, CAC, shipping, returns, break-even benchmarks), S27, S28 (retail and "
        "listed furniture margins), S15, S16, S48 (US retail versus online sales), S17, S18 (shopping "
        "behaviour), S40 (fulfilment cost by order value)."))
    f.append(Spacer(1, 2 * mm))

    f.append(P("4.2  What the channel decision changes", "h2"))
    f.append(P(
        "A showroom partner is the highest-value first step because it solves the consultation gap without "
        "building retail infrastructure: the partner supplies floor space and advice, the brand supplies "
        "the modular system and the data. Direct fulfilment then runs to the customer, which preserves "
        "the order-level margin that retail wholesale would take. The cost is that the brand must own "
        "delivery scheduling, returns and assembly coordination, each of which is a fixed operating cost "
        "before the first sale.",
        "body"))
    f.append(Spacer(1, 3 * mm))
    return f