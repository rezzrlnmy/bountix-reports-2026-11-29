"""Sections 3 and 4: label landscape and behavioural evidence."""

from reportlab.platypus import Spacer
from rep_lib import CAP, H1, H2, P, SRC, STYLES, callout, figure, table

story = []

# ------------------------------------------------------------------ 3. landscape
story += [
    P("3. The label landscape: formats, metrics and governance", "h1"),
    P(
        "A carbon label is a compressed claim. It asserts that a number, or a position on a scale, fairly represents the climate impact of a product over a defined boundary. Every useful label therefore has to answer questions that consumers never see: which emissions are included, over what functional unit, with what allocation method, and with what uncertainty. A label that is accurate in its arithmetic but silent on its boundary can mislead a shopper just as effectively as a label that is arithmetically wrong. The evidence literature often treats a label as a single object, but the studies that report divergent results usually differ in these design parameters as much as in whether a colour scale was used.",
        "body",
    ),
    P(
        "The boundary is the first choice. A cradle-to-gate calculation covers raw material extraction, processing, transport to the factory and manufacturing. A cradle-to-grave calculation adds distribution, retail, use, disposal and, for food, waste. The difference is not academic: for many foods, refrigerated transport and household storage are material, while for others, agricultural production dominates. The functional unit is the second choice. Per kilogram, per serving, per portion and per calorie produce different rankings because they weight energy, water and nutrient density differently. Per-serving labels can make a small portion look climate-friendly; per-kilogram labels can make a low-impact food look high-impact simply because the unit is large. Allocation choices for multi-product processes and multi-functional systems add further variation, and the uncertainty range around a label is often wider than the difference between two products being compared.",
        "body",
    ),
    P(
        "Four format archetypes recur in the literature and in deployed schemes. The first is binary: a certified mark, a yes-or-no statement indicating that a product meets a defined criterion. Binary labels are cheap to administer and easy to understand, but they discard intensity. Two products can both pass while differing by a large factor in emissions. The second is numeric: kilograms of carbon dioxide equivalent per unit, serving or portion. Numeric labels are transparent and reproducible, and they support arithmetic comparison, but they demand numeracy, invite anchoring on the absolute number, and can obscure that the relevant comparison is between close alternatives rather than against an absolute threshold. The third is graded: a three- or five-band scale, often colour-coded, that maps a continuous value onto a few categories. Graded labels trade precision for speed and comprehension, and their results depend on where the bands are drawn. The fourth is comparative: a label that ranks a product against alternatives, such as a best-in-class indicator or a relative score. Comparative labels can be highly informative but are difficult to standardise and can mislead if the comparison set changes.",
        "body",
    ),
    P(
        "Format effects are not purely aesthetic. Consumers scan a shelf in seconds, often with a goal in mind and under time pressure. A colour band can be processed pre-attentively; a number must be located, read and compared, which imposes a working-memory cost. Numeracy varies with age, education and context, and it is correlated with the very environmental concern that predicts sustainable purchasing. A numeric label may therefore favour already-concerned consumers and widen the gap between them and others, while a graded label may narrow the gap by lowering the cognitive threshold. The evidence on comprehension is more consistent than the evidence on behaviour: graded designs generally improve understanding relative to numeric-only or binary designs, but improved understanding does not automatically translate into a purchase change, especially when price, habit and availability dominate.",
        "body",
    ),
    P(
        "Governance has become part of the label's information content. The EU's Empowering Consumers for the Green Transition Directive (EU) 2024/825 adds requirements to the Unfair Commercial Practices Directive on sustainability claims and on labels. Annex I identifies practices that are misleading, including the use of a sustainability label that is not certified by a public or recognised certification scheme, generic environmental claims without recognised excellent performance, partial claims presented as a whole product, and claims of climate neutrality based on offsetting. Microenterprises receive an extended compliance period, reported at 50 months for the new label provision. The point of these rules is not to ban information but to ensure that a label carries a claim a consumer can trust and a firm can substantiate.",
        "body",
    ),
    P(
        "The Australian Competition and Consumer Commission's 2023 guide to environmental claims sets out eight principles: claims must be truthful, supported by evidence, complete, appropriately qualified, not broad, in plain language, visually honest, and compatible with offsets after due diligence. The UK Competition and Markets Authority's Green Claims Code, published in 2021 and updated in 2023, applies similar logic through consumer law, with a compliance guide updated in January 2026. Across these instruments, the recurring risk is not that a label is wrong but that it is unfalsifiable: an offset-based neutrality claim, a broad 'eco' statement, or a comparison that omits the relevant baseline can survive scrutiny only if it is not tested.",
        "body",
    ),
    figure(
        "/root/.hermes/cache/scratch/bountix-reports/assets/fig2_archetypes.png",
        168,
        "Figure 1. Four archetypes of consumer carbon label and the evidence each one generates.",
        "Source: author's synthesis of Kühne et al. (2023), Feucht and Zander (2018), Rondoni and Grasso (2021) and the claim rules in Directive (EU) 2024/825, the ACCC (2023) guide and the CMA Green Claims Code (2021). The figure is a design taxonomy, not a ranking of schemes.",
    ),
]

# ------------------------------------------------------------------ 4. evidence
story += [
    P("4. Evidence on purchase behaviour and willingness to pay", "h1"),
    P(
        "Stated-preference work consistently finds a positive association between a carbon label and purchase intention or willingness to pay, but the magnitude varies by product, sample and design. Feucht and Zander (2018) surveyed and interviewed consumers in six European countries and found that a carbon label increased purchase probability, with a willingness-to-pay premium of up to 20 per cent. Participants preferred a horizontal traffic-light scale combined with an absolute carbon dioxide equivalent number, suggesting that a graded scale and a concrete quantity can serve different functions: the scale for rapid comparison, the number for precision. Zhao et al. (2020), using a hedonic auction and field consumption data with student respondents in Chengdu, found that purchase was price-driven and that the maximum accepted price premium was 3.2 per cent. The same product, in a different sample and design, produced a much lower figure than the European survey work, which is a reminder that the estimate is a property of the study as much as of the product.",
        "body",
    ),
    P(
        "Chinese evidence illustrates both the scale of stated support and its design sensitivity. Xu and Lin (2021) surveyed consumers in first-tier Chinese cities about low-carbon electrical and electronic products and reported that 85.97 per cent were willing to pay more, with an estimated price premium of 7.85 per cent after correcting for sample selection. Xu et al. (2024) surveyed 641 respondents in Shanghai, Nanjing, Wuhan and Xi'an and reported willingness-to-pay premiums of 29.73 per cent for corn, 27.50 per cent for milk, 26.86 per cent for bananas, 26.51 per cent for tomatoes and 24.26 per cent for eggs, with the highest premiums in eastern China. Zhan, Ren and Xu (2025) studied carbon-label recognition in a Chinese online experiment and found that respondents who recognised the label had a higher willingness-to-pay premium, with the effect mediated by perceived quality and quality value and moderated by advertising appeal. These estimates are high relative to many European studies, but they come from single-category, often hypothetical, settings and should not be read as market prices.",
        "body",
    ),
    P(
        "The meta-analytic picture is more sobering. Bastounis et al. (2021) synthesised 43 discrete choice experiments with 41,777 participants and estimated a mean willingness-to-pay premium of 3.79 PPP dollars per kilogram for environmentally labelled foods. Subgroups were materially different: meat and dairy products carried a premium of 9.24 PPP dollars per kilogram, seafood 2.71, and fruits, vegetables and nuts 0.72. The ordering is economically sensible and has a direct design implication: a label on a low-emissions, low-price product may be financially irrelevant to consumers even if it is symbolically important, while a label on meat and dairy carries a larger absolute premium because the product is expensive and the emissions gap is large. The meta-analysis also shows very high heterogeneity, which means the pooled estimate describes an average across designs that differ in ways that matter.",
        "body",
    ),
    P(
        "Field evidence is the strongest test of whether labels change behaviour, and it is also the most disappointing in its average. Beyer et al. (2024) conducted a preregistered field experiment in a large German student canteen over ten days, with 29,478 main dishes and more than 22,000 meals chosen. Treatments varied measurement units and visualisations. The strongest condition, which combined monetary framing with a traffic-light display, led diners to purchase 2.3 per cent less food, reduced the likelihood of selecting a meat or fish dish by 7.1 percentage points and cut food-related carbon dioxide equivalent emissions by 9.2 per cent relative to no information. The authors report that effects were strongest for monetary units expressed as environmental costs and colour-coded in the familiar traffic-light scheme. This is a genuine and important result: it shows that information can change both composition and quantity, not just price. It is also a single site, a short window and a menu with substantial carbon variation, which limits generalisation.",
        "body",
    ),
    P(
        "The large restaurant and worksite trials tell a more mixed story. Pechey et al. (2022) analysed 111,837 meals across 28 worksite cafeterias over 31 weeks, with 15 sites as controls and 13 as intervention sites. The label did not produce a statistically detectable change in environmental impact. Luick et al. (2025) randomised 96 cafeterias, of which 54 were analysed, over 12 weeks from January to April 2022, and found no significant effect; the mean difference was -1.4 per cent with a 95 per cent confidence interval from -33.6 to 30.8 per cent, an interval so wide that it is compatible with both meaningful improvement and meaningful deterioration. Lowrie and Lohmann (2025) studied four cafeterias in northern English call centres, with two treated and two control sites, over the autumn of 2023, and found a 1.5-percentage-point shift from meat to vegetarian dishes relative to university trials that reported effects of 1.7 to 4.6 points. The effect was concentrated in the first week and did not persist, and there was no significant change in average emissions. The contrast between these results and Beyer et al. is not a contradiction: it reflects differences in menu carbon range, the salience of the label, the number of alternatives, the length of exposure and the outcome measured.",
        "body",
    ),
    P(
        "Online and retail settings add two useful observations. Katare and Zhao (2024) ran an experiment in a simulated US online grocery store with 2,359 participants and 8,320 checked-out items. Carbon footprint labels increased the selection of plant-based products by 37 per cent, while product categorisation increased it by 25 per cent; the combination was not simply additive. The simulated store had more than 11,000 real-world products and the outcome was selection, not emissions, so the result speaks to choice architecture rather than to realised impact. Mazurek, Spitzley and Neidlinger (2026) ran a field study in three German grocery stores over 24 days in 2022, labelling 102 products across bananas, apples, cucumbers and tomatoes with a multi-level climate score. Products with an A score sold 8.07 units more than the previous month, and the effect was concentrated in tomatoes, where C-to-E score products showed a statistically significant sales reduction. The design is a before-after comparison without randomisation, so seasonality and stock effects are plausible alternatives, but it is one of the few studies to use real retail sales data rather than simulated purchases.",
        "body",
    ),
    P(
        "Casati et al. (2023) examined 1,737 orders from 99 regular customers at a restaurant and found no immediate label effect, but an effect that grew with repeated exposure before diminishing. That pattern is theoretically important: it suggests that some labels work through familiarity and habit rather than through a single conscious trade-off, which implies that short trials can underestimate effects for routine purchases and overestimate them for one-off novelty. The countervailing finding from Lowrie and Lohmann is that the effect can also fade quickly. The resolution is not a single time constant but a interaction with category, purchase frequency and how well the label maps onto an existing decision rule.",
        "body",
    ),
    P(
        "The table below consolidates the main stated-preference and field estimates. It is a coding aid, not a pooled effect. Rows with different outcome constructs are not comparable, and the table should be read with the source-specific caveats that accompany each entry.",
        "body",
    ),
]

table_data = [
    ["Study (year)", "Market and category", "Design and sample", "Reported premium or effect", "Principal limit"],
    ["Feucht and Zander (2018)", "Six European countries; packaged food", "Choice experiment, survey and interviews", "Purchase probability rises; WTP premium up to 20%", "Stated preference; band boundaries"],
    ["Zhao et al. (2020)", "Chengdu, China; milk", "Hedonic auction and field consumption; students", "Maximum accepted premium 3.2%", "Student sample; narrow category"],
    ["Xu and Lin (2021)", "China first-tier cities; electrical and electronic goods", "Survey with sample-selection correction", "85.97% willing to pay more; 7.85% premium", "Cross-sectional; one category"],
    ["Xu et al. (2024)", "Shanghai, Nanjing, Wuhan, Xi'an; five foods", "Questionnaire; 641 respondents", "24.26-29.73% by product", "Stated; city-specific"],
    ["Zhan, Ren and Xu (2025)", "China; household and durable goods", "Online experiment", "Higher WTP where label is recognised; mediated by quality value", "Hypothetical; single experiment"],
    ["Bastounis et al. (2021)", "International; foods", "Meta-analysis; 43 choice experiments; 41,777 participants", "3.79 PPP dollars/kg; meat and dairy 9.24; seafood 2.71; fruit, vegetables and nuts 0.72", "Heterogeneous designs; PPP conversion"],
    ["Katare and Zhao (2024)", "United States; simulated online grocery", "Experiment; 2,359 participants; 8,320 items", "Carbon labels raise plant-based selection by 37%", "Simulated store; selection, not emissions"],
    ["Beyer et al. (2024)", "German student canteen; menu food", "Preregistered field experiment; 29,478 main dishes", "-9.2% emissions; -7.1 percentage points meat or fish; -2.3% food purchased", "Single site; 10 days"],
    ["Pechey et al. (2022)", "UK worksite cafeterias; menu food", "Randomised trial; 28 sites; 111,837 meals; 31 weeks", "No statistically detectable change", "Menu and measurement"],
    ["Luick et al. (2025)", "German cafeteria sites; menu food", "Randomised trial; 96 sites, 54 analysed; 12 weeks", "-1.4% (95% CI -33.6 to 30.8); not significant", "Attrition; analysis set"],
    ["Lowrie and Lohmann (2025)", "Northern England call centres; menu food", "Field experiment; 4 cafeterias; 2 treated, 2 control", "+1.5 percentage points meat to vegetarian; first week only; no average emissions change", "Small; short"],
    ["Mazurek, Spitzley and Neidlinger (2026)", "Three German retail stores; fruit and vegetables", "Field study; 24 days; 102 labelled products", "A score +8.07 sales units; C-to-E tomatoes lower", "Before-after; no randomisation"],
]

story += [
    figure(
        "/root/.hermes/cache/scratch/bountix-reports/assets/fig1_wtp.png",
        158,
        "Figure 2. Stated premium accepted for carbon-labelled products, by product and study.",
        "Source: Xu et al. (2024) for the five Chinese food products; Xu and Lin (2021) for electrical and electronic goods; Zhao et al. (2020) for the student sample. Values are the accepted premiums reported in each study. The chart is not a meta-analysis and the bars are not directly comparable across products.",
    ),
    callout(
        "What the behavioural evidence can and cannot support",
        "It can support claims that a carbon label is associated with higher stated willingness to pay, that graded designs are understood better than numeric-only or binary designs, and that a well-designed label can shift composition in a defined setting. It cannot support a pooled estimate of emissions reduction, a universal design recommendation, or the claim that labelling alone will decarbonise a food system. The evidence is strongest for short-run, high-salience, high-variability choices and weakest for habitual, low-salience, low-variability purchases.",
    ),
    Spacer(1, 2 * 2.834),
]
