from rlib import P, B, H1, H2, H3, tcap, table, figure, Spacer, PageBreak, S, CONTENT_W, colors, Paragraph, ParagraphStyle, mm
from reportlab.platypus import TableStyle


def story():
    out = []
    out.append(PageBreak())
    out.append(H1("6. Consumer behaviour: drivers, willingness to pay and the price premium"))
    out.append(H2("6.1 Who buys: incidence is much larger than regular use"))
    out.append(P("Canadian household data are the best public evidence on incidence because they ask about "
                 "the previous twelve months rather than about a purchase occasion. In the Dalhousie "
                 "Agri-Food Analytics Lab and Caddle survey of 5,507 respondents, 42.2% had consumed a "
                 "dairy alternative in the previous year, and 50.4% of those consumers did so weekly "
                 "[12]. Provincial results range from 20% in Prince Edward Island to 49% in British "
                 "Columbia, with Ontario at 45%, Quebec at 33% and Newfoundland and Labrador at 27% "
                 "[12]. The gap between having tried and buying weekly is the single most important "
                 "number in this section: a little under half of all adults are in the trial pool, but "
                 "only about one in four are regular buyers. Marketing that assumes trial converts to "
                 "habit will overstate demand; marketing that targets the weekly occasion is addressing "
                 "a much smaller and more price-sensitive population."))
    out.append(P("Motives are narrower than the category's advertising. Health benefits were cited by "
                 "30.7% of consumers, personal taste by 12.6%, environmental benefits by 12.1% and "
                 "animal welfare by 8.9%, while 33.8% said they liked the taste and only 22.3% "
                 "considered such products affordable [12]. Read together, these figures suggest that "
                 "health is the headline motive but affordability is the constraint, and that taste is "
                 "the real dividing line between trying and repeating. Environmental motivation is "
                 "strong in the aggregate but weak at the individual level: a minority cites it, and "
                 "its effect on purchase appears conditional on the product already being acceptable."))
    out.append(H2("6.2 Willingness to pay: the premium is attribute-specific"))
    out.append(P("A scoping review of 123 studies found that 42% used discrete-choice experiments and 25% "
                 "contingent valuation, with an average premium of 44% across all attributes [18]. "
                 "The distribution matters more than the average. Organic carried a 55% premium, animal "
                 "welfare 53%, origin 45% and quality or safety 45%; brand contributed 40%, environmental "
                 "attributes 34% and health attributes 25%. Sensory attributes carried the smallest "
                 "premium at 22% [18]. The pattern is counterintuitive: ethical and quality attributes "
                 "command more than taste. Two explanations are plausible and not mutually exclusive. "
                 "Consumers may be paying for certainty \u2014 that a product is what it says, that it is "
                 "produced acceptably \u2014 rather than for hedonic pleasure. And sensory risk may be "
                 "treated as a defect rather than an attribute, so a poor taste reduces willingness to pay "
                 "more than a good one raises it."))
    out.append(tcap("Average stated premiums by attribute in a review of 123 studies"))
    out.append(table([
        ["Attribute", "Average premium", "What the figure implies"],
        ["Organic", "55%", "Production-method premium is the strongest single attribute"],
        ["Animal welfare", "53%", "Ethical production commands a premium close to organic"],
        ["Origin", "45%", "Provenance and localness are valued as quality signals"],
        ["Quality / safety", "45%", "Reassurance is valued as highly as origin"],
        ["Brand", "40%", "Brand equity substitutes for product uncertainty"],
        ["Environmental", "34%", "Climate claims are valued below welfare and organic"],
        ["Health", "25%", "Health claims are weak as a standalone purchase driver"],
        ["Sensory", "22%", "Taste is not separately priced; it is a gating condition"],
    ], [46 * mm, 38 * mm, 102 * mm]))
    out.append(P("Source: Madududu et al. (2024), scoping review of 123 willingness-to-pay studies [18]. "
                 "Premiums are averages across heterogeneous methods, populations and products; they are "
                 "not additive and should not be applied as a pricing formula.", "note"))
    out.append(P("Two cautions follow. First, the studies are heterogeneous: different countries, products, "
                 "price levels and elicitation methods, so a 22% sensory premium is a central tendency, "
                 "not a market rate. Second, stated premiums systematically overstate behaviour when the "
                 "purchase is consequential. The Canadian data show the gap between stated motive and "
                 "actual buying: 30.7% cite health, but only 22.3% find the products affordable, and "
                 "weekly use is concentrated in a minority [12]. The practical reading is that consumers "
                 "will pay a premium for reassurance and for taste they trust, and will not pay one for "
                 "a benefit they cannot verify or cannot afford."))
    out.append(H2("6.3 Substitution, and why the counterfactual is not the behaviour"))
    out.append(P("Experimental work on substitution is instructive but easy to over-read. A study of 902 "
                 "Canadian consumers estimated counterfactual substitution of dairy by plant-based "
                 "alternatives at 57% to 83%, but found treatment effects generally insignificant once "
                 "baseline preferences and household characteristics were controlled [13]. The potential "
                 "for substitution is large in modelling terms, while the observed behavioural response "
                 "to a price or availability change is not reliably detectable. US beverage-milk data "
                 "show the same pattern: dairy remains the majority category even among households that "
                 "buy plant-based alternatives [28]. For a brand, incremental share is won on "
                 "occasion-level usability and price, not on a single claim."))

    out.append(H2("6.4 Messaging: what changes the purchase"))
    out.append(P("The evidence supports a specific hierarchy. Sustainability is a secondary motive for most "
                 "consumers and a 34% premium attribute, below welfare, organic and origin [18]; health is "
                 "a stated motive for 30.7% but commands only 25%, and the nutritional basis for health "
                 "claims depends on fortification rather than plant source [12][17][18]. Quality and safety "
                 "carry a 45% premium and brand 40%, so shoppers buy certainty as much as benefit. The "
                 "defensible strategy is a specific, verifiable claim tied to an occasion, backed by a "
                 "taste guarantee, rather than a broad sustainability narrative."))

    return out
