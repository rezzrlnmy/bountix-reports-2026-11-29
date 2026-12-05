from rlib import P, B, H1, H2, H3, tcap, table, figure, Spacer, PageBreak, S, CONTENT_W, colors, Paragraph, ParagraphStyle, mm
from reportlab.platypus import TableStyle


def story():
    out = []
    out.append(PageBreak())
    out.append(H1("5. Private label and the reallocation of retail shelf space"))
    out.append(H2("5.1 Own brand as the volume engine"))
    out.append(P("Private label is the clearest structural change in the category. In Germany, volume of "
                 "private-label products across six plant-based categories rose 41.4% between 2022 and "
                 "2024, while branded volume fell 8.3%; the six categories together grew 6.8% to \u20ac1.68 "
                 "billion [27]. The Netherlands shows the same pattern in a narrower category: private-label "
                 "yogurt volume rose 4.9%, a reminder that the category extends beyond drinks. In the UK, private label accounted for about 10% of plant-based milk "
                 "and drinks sales value in the year to January 2025, but private-label products were "
                 "36% more expensive than private-label animal milk, while branded plant-based milk was "
                 "only 16% more expensive than branded animal milk [26]. The asymmetry is the finding: "
                 "in the UK the value own brand is priced above the value own brand it competes with, "
                 "so it is not yet a price leader, while in Germany it is taking volume at scale."))
    out.append(P("The UK data also show where branded plant-based volume is growing: barista alternatives "
                 "to animal-based milk up 10.4%, yogurt up 6.3% and cream up 3.3% on the year, while "
                 "private-label plant-based milk volume fell 8.9% and branded fell 2.3% [26]. "
                 "That is a formulation story. The occasions that are growing \u2014 coffee, yogurt, "
                 "culinary \u2014 reward consistency and functionality, which is where branded suppliers "
                 "have an edge over a value pack designed for cereal. The likely outcome is that private "
                 "label wins the staple occasion and branded brands win the functional ones, which is "
                 "also the pattern visible in the German category totals."))
    out.append(H2("5.2 Retail distribution and the refrigeration constraint"))
    out.append(P("Plant-based dairy is a chilled category with a short shelf life and high handling cost. "
                 "Distribution is therefore a constraint on growth before it is a constraint on demand: "
                 "a retailer will allocate chilled linear footage to the product with the best turnover "
                 "and margin, and private label often wins both because it can be priced to move. This "
                 "is why category growth in dollars can outpace volume: mix shifts toward formats with "
                 "better margin (barista, culinary, lactose-free adjacent) rather than because more "
                 "shoppers are buying milk."))
    out.append(P("Three distribution channels matter and should not be conflated. Retail shelf, which is "
                 "what most market-size estimates count. Foodservice, where Oatly reported $289.2 "
                 "million of $823.7 million revenue in 2024, and where specification, not shelf space, "
                 "is the gate [9]. And e-commerce, which is largely absent from the panel and scanner "
                 "data used here and which therefore understates direct-to-consumer and online grocery "
                 "channels. Any statement that the category is \u201c90% retail\u201d is an artefact of "
                 "the source, not a description of consumption."))
    out.append(tcap("Published estimates of the plant-based premium over dairy"))
    out.append(table([
        ["Market", "Method and basis", "Dairy", "Plant-based", "Premium"],
        ["United States, 2024", "Retail price per gallon", "$4.10", "$8.31", "+103%"],
        ["United Kingdom, 2024", "Median retail price per litre, oat vs dairy", "\u00a30.90", "\u00a31.60", "+78%"],
        ["United Kingdom, 2024", "Representative basket, per litre", "\u00a31.24", "\u00a31.92", "+55%"],
        ["United Kingdom, 2024", "Oat vs dairy (brand comparison)", "\u00a31.20", "\u00a31.90", "+58%"],
        ["United Kingdom, year to Jan 2025", "Branded plant milk vs branded dairy", "\u2014", "\u2014", "+16%"],
        ["United Kingdom, year to Jan 2025", "Private-label plant milk vs private-label dairy", "\u2014", "\u2014", "+36%"],
    ], [44 * mm, 62 * mm, 24 * mm, 32 * mm, 22 * mm]))
    out.append(P("Source: Statista, chart 32887 and Market Insights [3][4]; Glover et al. (2024) [19]; "
                 "Food Foundation (2024) [20]; GFI Europe (2025) [26]. The five rows are not comparable: "
                 "they differ in country, unit, brand tier and whether the plant product is a single SKU "
                 "or a basket. They are shown together to demonstrate the size of the estimation problem, "
                 "not to be averaged.", "note"))
    out.append(P("The range is the finding. The same category shows a premium of 16% when like-for-like "
                 "brand and own-brand comparisons are made, and 103% when a per-gallon US plant milk "
                 "price is compared with a per-gallon dairy price. The difference reflects tier, package "
                 "size, fortification and regional pricing, not a single market fact. For a brand, the "
                 "practical conclusion is that the premium must be justified per serving and per "
                 "occasion, and that a premium sustained above roughly 50% requires a clear functional "
                 "reason such as barista performance or fortification. A premium sustained below 20% "
                 "suggests the product is being treated as a commodity, which is the private-label "
                 "threat in practical terms."))
    return out