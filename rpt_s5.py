"""Section 5 - operating model and unit economics."""
from reportlab.lib.units import mm
from reportlab.platypus import Spacer, PageBreak
from rpt_base import P, B, src, data_table


def build():
    f = []
    f.append(P("5  Operating model and unit economics", "h1num"))
    f.append(P("A modular brand is a service business with furniture attached: assembly, returns and advice dominate cost", "h1"))
    f.append(P(
        "The operating model that fits the evidence has three parts: a small product core (two modules and "
        "their variants), a contracted logistics and assembly partner, and a direct sales motion supported "
        "by one showroom partner. Owning assembly is rejected in phase one because labour, liability and "
        "scheduling are fixed costs that a three-city test cannot absorb; paid assembly as a service keeps "
        "the cost variable and preserves the higher-margin sale.",
        "body"))
    f.append(P(
        "The commercial logic is simple and unforgiving. Gross margin at <b>30 per cent</b> on a "
        "<b>USD 30</b> order is <b>USD 9</b>, before fulfilment and packaging of about <b>USD 4.80</b>, "
        "leaving <b>USD 4.20</b> per order for returns, advertising and overhead [S23, S24, S40]. At "
        "<b>USD 126</b> the same gross margin is <b>USD 37.80</b> against about <b>USD 4.65</b> of "
        "fulfilment and packaging, leaving <b>USD 33.15</b>. The format only works where order value is "
        "high and density is high.",
        "body"))

    f.append(P("5.1  Unit economics by order value (our estimate)", "h2"))
    f.append(data_table(
        ["Order value", "Gross margin at 30%", "Fulfilment + packaging", "Contribution before marketing"],
        [["USD 30", "USD 9.00", "USD 4.80 (16%)", "USD 4.20"],
         ["USD 75", "USD 22.50", "USD 4.50 (6%)", "USD 18.00"],
         ["USD 126", "USD 37.80", "USD 4.65 (3.7%)", "USD 33.15"],
         ["USD 150", "USD 45.00", "USD 4.50 (3%)", "USD 40.50"]],
        [1.3, 1.75, 2.1, 2.35]))
    f.append(src(
        "Gross margin assumption of 30 per cent is our estimate. Fulfilment and packaging percentages and "
        "the 16/6/3 cost structure are from S40; the per-order dollar figures are derived by applying those "
        "rates to the order values shown. Returns and advertising are excluded from contribution."))
    f.append(Spacer(1, 2 * mm))

    f.append(P("5.3  What must be true for the model to hold", "h2"))
    f += B([
        "<b>Average order value at or above EUR 100.</b> Below that, contribution before marketing is "
        "thin enough that acquisition cost decides the outcome, not the product.",
        "<b>Returns at or below 12 per cent.</b> At 8-15 per cent [S23], each return consumes the "
        "contribution of several clean orders at low order values.",
        "<b>Assembly priced separately.</b> Bundling labour into the product price converts a variable "
        "cost into a fixed one and removes the ability to serve low-density markets.",
        "<b>Showroom consultation before purchase.</b> With 85-90 per cent of buyers consulting a sales "
        "person [S17], a pure e-commerce funnel leaks conversion that the model does not show.",
    ])
    f.append(Spacer(1, 3 * mm))
    return f