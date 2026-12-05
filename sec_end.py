"""Sections 10-11 and the bibliography."""

from reportlab.platypus import Spacer
from rep_lib import CAP, H1, H2, P, SRC, STYLES, B, callout, table

story = []

# ------------------------------------------------------------------ 10. limitations
story += [
    P("10. Limitations and evidence gaps", "h1"),
    P(
        "The evidence base has four structural limitations. The first is heterogeneity: products, markets, label designs, populations and outcome measures differ, so no pooled effect is meaningful and the synthesis is necessarily qualitative. The second is duration. Most field trials last weeks or months, and the few longer studies show that effects can fade as novelty wears off. A label that changes behaviour in week one may not change the annual basket.",
        "body",
    ),
    P(
        "Reporting bias is a further concern. Positive results are more likely to be published, particularly in laboratory and survey work, and the field literature contains several well-publicised null results that are less memorable. The policy environment is also changing quickly: the EU directive, the ACCC guide and the CMA code are recent or recently updated, and the behavioural evidence for mandatory regimes is still thin. Four evidence gaps follow: few studies report emissions outcomes rather than purchase quantities, so the attribution of most label effects remains modelled; mandatory regimes are too recent to observe a full procurement cycle; retail pilots rarely randomise at store level; and evidence from Asian and Oceanic categories is thin. Recommendations should therefore be treated as a research agenda as much as a set of proven actions.",
        "body",
    ),
]

# ------------------------------------------------------------------ 11. conclusions
story += [
    P("11. Conclusions and actionable recommendations", "h1"),
    P(
        "Carbon labelling works under identifiable conditions and fails under others. It works when the emissions gap between options is large, the label is credible and audited, the information is easy to process, and the purchase is a frequent, comparative decision. It works less well when the gap is small, the label is the only information available, the purchase is habitual, or the claim is unverifiable. The strongest evidence in this report comes from well-designed field experiments that combined a clear format with a meaningful choice set; the weakest comes from extrapolating stated premiums to market outcomes.",
        "lead",
    ),
    P(
        "The recommendations below are ordered by expected value and feasibility. Each names an actor, an action, a measure and a review point. They are designed to be adopted incrementally, because labelling policy and retail practice change on different cycles.",
        "body",
    ),
    B("<b>1. Make certification mandatory for any public carbon claim.</b> Policymakers: prohibit uncertified sustainability labels and generic climate claims, following the approach in Directive (EU) 2024/825 and the ACCC's eight principles. Measure: proportion of claims with independent certification; compliance actions. Review: annually."),
    B("<b>2. Mandate a common methodological baseline.</b> Policymakers and standards bodies: require a stated boundary, functional unit, allocation method and uncertainty range, using recognised product-level methods. Measure: share of labels meeting the baseline. Review: every three years."),
    B("<b>3. Prioritise high-emission categories for mandatory disclosure.</b> Policymakers and retailers: start with meat, dairy, prepared food and high-impact commodities where the intensity gap is largest. Measure: labelled share of category sales; emissions per household. Review: annually."),
    B("<b>4. Require a comparison, not a threshold.</b> Label designers: present the product relative to a defined reference set or a band, rather than an absolute number that consumers cannot contextualise. Measure: comprehension tests; choice data. Review: after each band revision."),
    B("<b>5. Pair graded formats with a monetary or energy equivalent.</b> Retailers and label designers: combine a traffic-light or letter grade with a price-equivalent or per-serving quantity, as the strongest canteen treatments did. Measure: selection and basket composition. Review: after one season."),
    B("<b>6. Change the choice architecture, not just the shelf.</b> Retailers and food service: use defaults, placement, portion design and assortment to make the lower-impact option the easier option. Measure: share of sales; total emissions. Review: quarterly."),
    B("<b>7. Fund preregistered, multi-market field trials.</b> Research funders and public agencies: require independent audit, a pre-specified primary outcome (emissions) and at least 12 months of follow-up. Measure: trials completed; reproducibility. Review: every two years."),
    B("<b>8. Measure the basket, not the item.</b> Researchers and retailers: report emissions and nutrition outcomes at the basket or household level, and separate composition effects from quantity effects. Measure: total emissions; rebound; substitution. Review: with each evaluation."),
    B("<b>9. Coordinate claims to reduce proliferation.</b> Policymakers and industry bodies: limit the number of concurrent climate marks, require plain-language explanations and publish a claims taxonomy. Measure: consumer confusion indices; number of marks per category. Review: every two years."),
    B("<b>10. Publish null and negative results.</b> Researchers and journals: mandate registration and reporting of null findings in labelling trials. Measure: share of registered trials published. Review: annually."),
    P(
        "Taken together, these actions treat carbon labelling as one instrument in a broader transition. A label that is mandatory, methodologically transparent, comparative and embedded in a changed choice set has a credible chance of shifting purchasing. A label that is voluntary, uncertified, absolute and isolated on the shelf is likely to produce awareness without change. The evidence does not support the claim that labelling alone will decarbonise a food system, and it does support the claim that a well-designed label can move choices in the right direction when the underlying gap is large and the information is trustworthy.",
        "body",
    ),
]

# ------------------------------------------------------------------ bibliography
story += [
    P("Bibliography", "h1"),
    P("All sources are public and were checked at the publisher, preprint, government or regulatory record level. Entries are listed alphabetically by author. Where a source reports a range or an upper bound, the text identifies it as such.", "small"),
    Spacer(1, 2 * 2.834),
]

bib = [
    "Australian Competition and Consumer Commission (2023). Making environmental claims: a guide for business.",
    "Bain & Company (2022). Consumer research on sustainability in Asia-Pacific markets. Survey of 16,824 consumers across 11 markets.",
    "Bastounis, A., et al. (2021). Nutrients, 13(8), 2677. doi:10.3390/nu13082677",
    "Beyer, B., et al. (2024). Journal of Accounting Research, 62(1), 101-136. doi:10.1111/1475-679X.12505",
    "Casati, F., et al. (2023). Food Policy. Field study of 1,737 orders from 99 regular customers.",
    "Competition and Markets Authority (2021). Green Claims Code; compliance guide updated January 2026.",
    "Directive (EU) 2024/825 on empowering consumers for the green transition. Official Journal of the European Union.",
    "Feucht, S. and Zander, P. (2018). Journal of Cleaner Production, 178, 740-748. doi:10.1016/j.jclepro.2017.12.236",
    "Gaines, S., et al. (2024). Nature Food, 5, 524-532. doi:10.1038/s43016-024-00971-6",
    "Katare, B. and Zhao, S. (2024). PNAS, 121(50), e2319018121. doi:10.1073/pnas.2319018121",
    "Kuhn, M., et al. (2023). Frontiers in Psychology, 13, 902869. doi:10.3389/fpsyg.2022.902869",
    "Lohmann, P. M., et al. (2022). Journal of Environmental Economics and Management. Large-scale field experiment.",
    "Lowrie, J. and Lohmann, P. M. (2025). Behavioural Public Policy, 1-11. doi:10.1017/bpp.2025.10023",
    "Luick, T., et al. (2025). BMC Public Health, 25, 127. doi:10.1186/s12889-024-21272-4",
    "Mazurek, J., Spitzley, F. and Neidlinger, S. M. (2026). Customer Needs and Solutions, 13, 5. doi:10.1007/s40547-026-00164-1",
    "Pechey, R., et al. (2022). Appetite, 179, 106277. doi:10.1016/j.appet.2022.106277",
    "Poore, J. and Nemecek, T. (2018). Science, 360(6392), 987-992. doi:10.1126/science.aar0126",
    "Potter, C., et al. (2021). Environmental Behavior, 53(8), 891-925.",
    "Rondoni, I. and Grasso, E. (2021). Journal of Cleaner Production, 301, 127031. doi:10.1016/j.jclepro.2021.127031",
    "Sengupta, S., et al. (2026a). Public Health Nutrition, 29(1), e250. doi:10.1017/S1368980026103917",
    "Sengupta, S., et al. (2026b). Appetite, 108537. doi:10.1016/j.appet.2026.108537",
    "Warren, J. (2022). Carbon labelling and consumer law in Australia and New Zealand. UNSW Law Journal Student Series, 26.",
    "Xu, S. and Lin, Z. (2021). Journal of Environmental Management, 286, 112201. doi:10.1016/j.jenvman.2021.112201",
    "Xu, Y., et al. (2024). Economic Papers (EconStor), 8, 100363.",
    "Zhan, Y., Ren, S. and Xu, X. (2025). Scientific Reports, 15, 1783. doi:10.1038/s41598-025-86202-9",
    "Zhao, X., et al. (2020). International Journal of Environmental Research and Public Health, 17(19), 7026. doi:10.3390/ijerph17197026",
]

for entry in bib:
    story.append(P(entry, "bib"))
