"""Sections 5-9: design effects, categories, regions, trust and the original synthesis."""

from reportlab.platypus import Spacer
from rep_lib import CAP, H1, H2, P, SRC, STYLES, callout, figure, table

story = []

# ------------------------------------------------------------------ 5. design
story += [
    P("5. Design effects: format, framing and context", "h1"),
    P(
        "The most consistent design finding is that the label's information architecture changes the response more than the mere addition of information. In Beyer et al. (2024), the strongest treatment paired monetary framing with a traffic-light display and produced a 9.2 per cent emissions reduction, while other treatments in the same experiment were weaker. That result is important because it separates two questions that are often conflated: does a label change behaviour, and does a particular design change it more? The evidence favours the second reading. A design that makes the climate cost salient in the same units the consumer uses for money, and that encodes intensity in a familiar colour scale, is more likely to shift a decision than a design that presents a single abstract kilogram figure.",
        "body",
    ),
    P(
        "Numeric labels are transparent but cognitively expensive. A kilogram figure requires the consumer to interpret the unit, recall or estimate a comparison, and often to divide by serving size. That burden is unevenly distributed: consumers with higher numeracy and stronger environmental concern benefit most, which can increase inequality in sustainable purchasing rather than reduce it. Graded labels lower that burden by mapping the value onto bands, but they introduce a new problem: band boundaries are arbitrary and can be gamed. A producer can optimise to the top of a mid-band or the bottom of a low-band without changing the underlying impact, and consumers may learn to discount labels whose thresholds have moved.",
        "body",
    ),
    P(
        "Framing matters beyond the mark itself. Monetary framing converts an environmental quantity into a cost, which aligns with budget constraints and was the strongest element in the canteen experiment. Environmental framing appeals to values and may work better for high-involvement purchases. The choice of frame should match the purchase: a small, habitual, low-involvement item may respond to a price-equivalent cue, while a large or ethical purchase may respond to a norm-based message. The evidence does not support a single frame for all categories.",
        "body",
    ),
    P(
        "Context is as important as format. The range of carbon intensities in the choice set determines whether a label can change anything: if all options are similar, the label has little to distinguish. The price gap determines whether a climate-conscious choice is affordable. The purchase occasion determines salience: a lunchtime meal chosen in seconds is different from a weekly grocery shop. The number of alternatives determines comparison cost. The frequency of purchase determines whether a label can operate through habit. Studies that hold the label constant but change these context variables will produce different results, and that is a finding, not a nuisance.",
        "body",
    ),
    P(
        "Design recommendations therefore follow from the decision, not from a preference for a particular graphic. For a menu with a wide emissions range and high frequency, a graded scale with a monetary equivalent is a reasonable default. For a packaged good with a narrow range and a high price, a numeric disclosure may be more honest than a band that implies a meaningful difference where none exists. For a compliance regime, a binary certification mark can be sufficient if the certification is independent and the claim is audited. The common failure is a label that tries to do all three jobs at once and does none well.",
        "body",
    ),
]

# ------------------------------------------------------------------ 6. categories
story += [
    P("6. Product categories and emissions intensity", "h1"),
    P(
        "The category is a first-order moderator because it determines the size of the emissions gap between options. Gaines et al. (2024) provide the clearest recent baseline: in a large household purchase dataset, meat accounted for 49 per cent of food-related emissions from 11.2 per cent of purchases, while dairy accounted for 21.1 per cent of purchases and non-alcoholic beverages 20.9 per cent. The reported intensities were 6.81 kilograms of carbon dioxide equivalent per kilogram for meat, 5.56 for confectionery and 4.14 for dairy. Poore and Nemecek (2018) supply the wider literature, including estimates that beef is around 60 kilograms of carbon dioxide equivalent per kilogram and that plant proteins are in the range of 0.5 to 3 kilograms. A label on beef or cheese therefore sits at the high end of the intensity distribution, where a shift in preference can change totals materially.",
        "body",
    ),
    P(
        "The same logic explains why effects may be larger for some products. When the alternative is a plant-based protein with a very different impact, a label can make the gap visible and the choice meaningful. When all options are similar, the label is descriptive noise. This has a design implication: a label should be paired with assortment that contains a genuinely lower-impact alternative. A label on a shelf with no credible substitute will produce either no change or a change to a different, not necessarily lower-impact, product.",
        "body",
    ),
    P(
        "Category effects are also shaped by price and frequency. Meat is expensive and consumed in relatively few, high-value meals; dairy is cheaper per unit and more frequent; fruit and vegetables are cheap but perishable and often bought in small quantities. A label that works at the point of a large, planned purchase may not work in a routine, low-involvement one. Prepared foods and restaurant meals add another layer: the consumer may not see the ingredients, the portion may be large, and the label may be presented as a single number for a composite dish. Composite labelling is where the measurement problem is hardest, because the emissions depend on portion size, cooking method and supply-chain assumptions that the consumer cannot verify.",
        "body",
    ),
    P(
        "Household and durable goods are a different case. Electrical and electronic goods are expensive, infrequent and often purchased with considerable research, so a label is one input among many. The Xu and Lin (2021) survey of Chinese consumers found that 85.97 per cent were willing to pay more for low-carbon electrical and electronic products, with a 7.85 per cent premium, but the high stated support should not be read as a purchase forecast. For these categories, the label may function more as a credibility signal and a qualification than as a direct comparison tool. The practical recommendation is to match the label to the decision: comparison labels for frequent, low-involvement food purchases; certification or verification labels for expensive, infrequent, high-involvement purchases.",
        "body",
    ),
]

# ------------------------------------------------------------------ 7. regions
story += [
    P("7. Regional evidence and market context", "h1"),
    P(
        "The evidence is not evenly distributed geographically. Europe contributes the strongest policy architecture and several of the largest field trials; North America contributes large online-grocery experiments and a mature voluntary claims environment; Oceania contributes regulatory guidance and retail data; and Asia contributes a substantial body of stated-preference and survey work, especially from China, alongside a growing number of field studies. The pattern matters because the same label format can face different consumer numeracy, different assortment structures, different price sensitivity and different enforcement intensity.",
        "body",
    ),
    P(
        "In Europe, the regulatory baseline is the most demanding. The Empowering Consumers Directive adds rules on uncertified sustainability claims, generic environmental claims and offset-based neutrality, with microenterprises receiving an extended compliance period. National enforcement and certification schemes vary, but the direction is toward mandatory, auditable disclosure. The field evidence from the UK and Germany sits inside this context: worksite cafeterias, university canteens and grocery stores are subject to food-safety and information rules, and consumers are increasingly exposed to other sustainability claims that may crowd out or confuse the carbon message.",
        "body",
    ),
    P(
        "In North America, the evidence is strong on choice architecture and weaker on retail-scale emissions. Katare and Zhao's (2024) online grocery experiment found that carbon labels increased plant-based selection by 37 per cent in a simulated US store, a large effect that reflects a simulated environment with a curated product set. The US claims environment is primarily enforcement-based through consumer protection law rather than a comprehensive mandatory carbon labelling regime, which means labels are more heterogeneous and consumers may encounter multiple, incompatible schemes.",
        "body",
    ),
    P(
        "In Oceania, the Australian Competition and Consumer Commission's 2023 guide provides eight principles for environmental claims, and the Australian and New Zealand legal context has been the subject of policy analysis, including work on the Health Star Rating and consumer understanding of environmental claims. Warren (2022) notes high awareness of front-of-pack nutrition symbols but limited knowledge of carbon and climate concepts, a caution that applies to any new label introduced alongside existing ones. The Australian retail data analysed by Gaines et al. (2024) is also relevant to Oceania because it shows how concentrated food emissions are in a small number of categories.",
        "body",
    ),
    P(
        "Asia is the largest source of stated-preference evidence and the fastest-growing source of field evidence. Chinese studies report high willingness to pay for carbon-labelled food and durable goods, with premiums ranging from about 3 to 32 per cent depending on product and design. The results are valuable for understanding demand in large, price-sensitive markets, but they are often based on students, urban respondents or hypothetical scenarios. The policy environment is evolving, with sustainability disclosure rules expanding, but consumer-facing carbon labelling is less standardised than in the EU. Regional generalisation should therefore be cautious: a label that works in a Chinese online experiment may not transfer to a European grocery aisle, and vice versa.",
        "body",
    ),
]

table_data = [
    ["Region", "Key evidence", "Policy and market context", "Direction of effect", "Main caveat"],
    ["Europe", "Beyer et al. (2024); Pechey et al. (2022); Luick et al. (2025); Feucht and Zander (2018)", "Empowering Consumers Directive (EU) 2024/825; CMA Green Claims Code; strong certification infrastructure", "Positive in well-designed trials; null in large worksite and cafeteria RCTs", "Policy maturity varies; label formats not harmonised"],
    ["North America", "Katare and Zhao (2024); Lin-type online grocery evidence", "Enforcement-based consumer protection; no comprehensive mandatory carbon label", "Positive for plant-based selection in simulated store", "Simulated environment; selection not emissions"],
    ["Oceania", "Gaines et al. (2024); Warren (2022); ACCC (2023)", "ACCC eight principles; Australian and NZ consumer law; front-of-pack nutrition labels common", "Descriptive evidence; awareness high for nutrition, low for climate", "Limited retail-scale causal evidence"],
    ["Asia", "Zhao et al. (2020); Xu and Lin (2021); Xu et al. (2024); Zhan et al. (2025)", "Evolving disclosure rules; large urban markets; high stated support", "Positive stated effects; field evidence thinner", "Student and urban samples; hypothetical settings"],
    ["Global", "Bastounis et al. (2021); Poore and Nemecek (2018); Bain and Company (2022)", "Cross-market claims regimes; growing consumer research", "Positive but heterogeneous; pooled premium modest", "Heterogeneity and publication bias"],
]

# ------------------------------------------------------------------ 8. trust
story += [
    P("8. Trust, salience and the intention-behaviour gap", "h1"),
    P(
        "A label only works if it is believed. Trust depends on who produces the label, how the underlying data are collected, whether the claim is audited, and whether the consumer can verify it. Independent certification and public methodologies raise credibility; self-declared claims and offset-based neutrality claims lower it. The EU rules explicitly target the latter, and the ACCC and CMA guidance emphasise substantiation and due diligence. The implication for design is that a label's format is secondary to its provenance: a clear traffic light from an uncertified source may be less influential than a simpler mark from a trusted certifier.",
        "body",
    ),
    P(
        "Salience is the second condition. Consumers see a fraction of the information on a shelf, and they see it in the context of price, promotion, familiarity and habit. A label that is small, low-contrast or placed at the back of the pack will be missed. The field evidence suggests that effects are largest when the label is integrated into the decision, for example as part of the price or the menu description, rather than as a separate disclosure. This is consistent with the canteen result, where monetary framing and a traffic-light display were combined.",
        "body",
    ),
    P(
        "The intention-behaviour gap is the largest structural limitation. Stated-preference studies show support; field studies often show small or null effects. The gap arises because purchasing is habitual, constrained by price and availability, and often not the moment at which environmental considerations are salient. A label can change the consideration set, but it cannot by itself change the budget, the menu or the routine. This is why the strongest effects appear in studies that combine the label with a change in the choice architecture: a default, a placement change, a portion design or a category reorganisation.",
        "body",
    ),
    P(
        "The practical conclusion is that trust and salience are conditions of effectiveness, not secondary considerations. A label that is accurate, auditable, prominent and integrated into the purchase decision has a credible chance of changing behaviour. A label that is accurate but obscure, or prominent but untrusted, is unlikely to do so. This is why the recommendations in Section 11 pair design guidance with claims enforcement and measurement.",
        "body",
    ),
]

# ------------------------------------------------------------------ 9. synthesis
story += [
    P("9. Original synthesis: a comparative matrix of schemes and outcomes", "h1"),
    P(
        "The matrix below is the report's original synthesis. It rows schemes and formats by the information they provide, the settings in which they have been tested, the evidence available, the outcome reported and the principal limit. It is designed to answer a different question from the individual studies: not 'what did this trial find?' but 'what can be said about this kind of label, across the evidence base, and where should confidence stop?' The matrix does not pool estimates, and it should not be read as one.",
        "body",
    ),
]

table_data = [
    ["Scheme or format", "Information content", "Settings", "Evidence base", "Reported outcome", "Principal limit"],
    ["Binary certified mark", "Pass/fail against a criterion; no intensity", "Packaging, certification schemes, compliance", "Assurance and trust studies; limited causal evidence on choice", "May raise credibility and consideration; little effect on choice among compliant products", "No comparison; both compliant products look identical"],
    ["Numeric kg CO2e per unit or serving", "Absolute intensity; high precision", "Packaged food, food service, online", "Stated-preference and some field evidence", "Supports trade-offs where consumers can interpret the number; mixed purchase effects", "Numeracy burden; anchoring; unit and serving-size confusion"],
    ["Graded traffic light", "Banded intensity; rapid comparison", "Canteens, retail, online grocery", "Largest experimental evidence base; strong comprehension results", "Best understanding; strongest effects when combined with monetary framing", "Band boundaries; anchoring; gaming of thresholds"],
    ["Letter-grade climate score", "Ordinal five-band score", "Grocery retail (Germany)", "One field study with real sales data", "A-score products sold 8.07 units more; C-to-E tomatoes lower", "Before-after design; no randomisation; calibration risk"],
    ["Relative or best-in-class", "Comparison against a reference set", "Complex assortments, menus", "Few dedicated studies; inferential from comparative designs", "Can inform choice within a defined set", "Reference-set dependence; misleading if the set changes"],
    ["Nutrition plus sustainability dual label", "Two criteria on one mark", "Food packaging, retail pilots", "Systematic review evidence on dual labelling", "May improve salience but risks confusion and label proliferation", "Cognitive load; inconsistent prioritisation"],
    ["Mandatory audited disclosure", "Legal requirement plus verification", "EU market and comparable regimes", "Policy and compliance analysis; emerging behavioural evidence", "Raises credibility and excludes uncertified claims; effects on choice not yet established", "Enforcement capacity; adaptation and gaming"],
    ["Offset-based neutrality claim", "Net-zero assertion, often not product-specific", "Marketing, corporate claims", "Policy analysis; limited consumer research", "Increasingly treated as misleading or unsubstantiated", "Offset quality; no product-level comparison"],
]

story += [
    table(table_data, [28, 28, 26, 30, 40, 26]),
    CAP("Table 1. Original synthesis matrix of label schemes, formats and reported outcomes."),
    SRC("Source: author's synthesis of the sources cited in Sections 3 to 8. The matrix is a coding aid, not a pooled estimate or a ranking. 'Reported outcome' summarises the published finding; rows are not directly comparable because studies differ in design, setting and outcome."),
    Spacer(1, 2 * 2.834),
    P(
        "The matrix supports a narrower conclusion than the review literature sometimes implies. Carbon labelling is a credible tool for increasing the salience and comparability of climate information, and it can shift choices in specific, measured settings. It is not a stand-alone decarbonisation strategy. Its effect depends on the emissions gap between options, the credibility of the scheme, the cognitive load it imposes, and the extent to which it is embedded in a broader choice architecture. The strongest policy and retail designs therefore treat the label as one component of a portfolio that also includes assortment, defaults, portion design, reformulation and enforcement.",
        "body",
    ),
]
