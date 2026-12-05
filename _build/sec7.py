from rlib import P, B, H1, H2, H3, tcap, table, figure, Spacer, PageBreak, S, CONTENT_W, colors, Paragraph, ParagraphStyle, mm
from reportlab.platypus import TableStyle


def story():
    out = []
    out.append(H1("9. Regional variation: Northern and Southern/Western Europe, and the US versus Canada"))
    out.append(P("Any regional claim in this field has to survive a difference in what is being measured. "
                 "European data are mostly household incidence or category value from panels; North "
                 "American data are mostly retail value from scanners. Those are not the same quantity, "
                 "so a 46% household purchase rate in Spain cannot be compared with a $2.8 billion US "
                 "retail figure without restating the instrument [26][27]. Within Europe, the variation "
                 "is systematic rather than random: Northern Europe leads on penetration and brand "
                 "leadership, while Southern Europe and Western Europe sit closer to a value-led, "
                 "high-frequency model."))
    out.append(P("Northern and north-western Europe \u2014 the United Kingdom, Germany, the Netherlands and "
                 "the Nordic markets \u2014 combines high penetration with brand leadership and, in "
                 "Germany, with private-label pressure. The UK recorded 32% of households buying "
                 "plant-based milk at least once in 2024, against 37% in Germany and 46% in Spain [27]; "
                 "plant-based milk and drinks held 6.7% of the volume of all milk and dairy drinks in "
                 "the UK in the year to January 2025, and 81% of that volume was branded [26]. Spain, "
                 "by contrast, shows high household incidence (46%) alongside a category that accounted "
                 "for close to 10% of all milk sold, which points to a value-led, high-frequency market "
                 "rather than a premium niche [27]. Southern and Western European markets therefore "
                 "differ less in adoption than in price architecture and brand dependence."))
    out.append(P("The United States and Canada differ in structure as much as in level. The US evidence is "
                 "retail-value based: plant-based milk was worth about $2.8 billion in 2024, almond "
                 "held 54% of dollars and oat 25%, and the category was losing volume in several bases "
                 "while dollars held [1][6]. Canada's best evidence is household-panel incidence: 42.2% "
                 "of respondents had consumed a dairy alternative in twelve months and 50.4% of those "
                 "did so weekly, with provincial rates from 20% to 49% [12]. Canada also has a "
                 "supply-managed fluid-milk sector that raises the relative price of dairy, a structural "
                 "headwind for dairy that the US does not face; that difference is a plausible reason "
                 "Canadian incidence is high even though Canadian retail-value data are scarce. The "
                 "correct conclusion is not that Canada leads the US, but that the two markets measure "
                 "different things and should not be merged into a single \u201cNorth America\u201d "
                 "growth rate."))
    out.append(tcap("Regional evidence snapshot: what each market actually measures"))
    out.append(table([
        ["Market", "Indicator", "Value", "What it can and cannot show"],
        ["United Kingdom", "Share of all milk and dairy drink volume", "6.7% (Jan 2025)", "Share of volume; 81% branded"],
        ["Germany", "Household purchase of plant-based milk", "37% of households (2024)", "Trial incidence; not value"],
        ["Spain", "Household purchase; share of all milk sold", "46%; near 10%", "Trial incidence; category share of dairy"],
        ["Canada", "12-month consumption; weekly among consumers", "42.2%; 50.4%", "Household incidence; not retail value"],
        ["United States", "Retail sales; dollar shares by base", "$2.8bn; almond 54%, oat 25%", "Retail value; not household incidence"],
    ], [30 * mm, 58 * mm, 42 * mm, 56 * mm]))
    out.append(P("Source: GFI/SPINS via Kadence [6]; GFI Europe (2025) [26][27]; Dalhousie/Caddle (2023) [12]. "
                 "Indicators are not comparable across rows; the table is a map of evidence, not a ranking.", "note"))
    out.append(H1("10. Strategic implications for brands and retailers"))
    out.append(P("For brands, the evidence points to four moves. First, win the occasion before the category. "
                 "Barista, culinary and cereal perform differently, and the occasions that grew in the UK "
                 "(barista +10.4%, yogurt +6.3%, cream +3.3%) are functional rather than lifestyle "
                 "claims [26]. Second, compete on cost per serving as well as price per litre, because "
                 "the premium range (16% to 103% depending on comparison) means the shopper's reference "
                 "point is a serving, not a carton [19][20][26]. Third, treat fortification and protein "
                 "quality as part of the product, not the back of pack: soy's protein advantage is "
                 "real, and oat and almond need formulation to match it [17]. Fourth, use "
                 "sustainability as confirmation rather than as the primary claim, since its premium "
                 "(34%) sits below welfare, organic and origin [18]."))
    out.append(P("For retailers, the strategic question is portfolio architecture rather than category "
                 "support. Own brand is the volume engine in Germany (+41.4% private-label volume, "
                 "branded -8.3%, 2022-24) [27], and in the UK private label is priced 36% above "
                 "private-label dairy while branded plant milk is only 16% above branded dairy [26] \u2014 "
                 "a gap that suggests own brand has room to close on price without leaving the tier. "
                 "The practical design is a value base for the staple occasion, a branded functional "
                 "range for barista and culinary, and a shelf allocation rule based on turnover and "
                 "margin per linear metre rather than on category growth alone. Retailers that treat "
                 "the category as a marketing line rather than a cost-to-serve problem will keep "
                 "squeezing the branded suppliers who carry the formulation cost."))
    out.append(P("The financial reality is that scale does not automatically produce margin. Oatly grew "
                 "volume 8.8% with price/mix of -4.0% and still posted a $198.6 million pre-tax loss "
                 "in 2024 [9]. Any strategy that assumes volume growth alone restores profitability "
                 "is contradicted by the category's own disclosures. Cost per litre, packaging, cold "
                 "chain and formulation efficiency are the levers; price is the least reliable one."))
    out.append(H1("11. Limitations and research agenda"))
    out.append(P("This is a desk review of public sources. It contains no primary interviews, no consumer "
                 "panel and no proprietary scanner data, so it cannot establish causality or current "
                 "share. Market-size figures come from commercial producers with differing scopes and "
                 "are estimates; the report reports ranges and names the discrepancy rather than "
                 "resolving it. Canadian evidence rests on one large household survey and one "
                 "experimental study, and the US evidence on product shares is a single vendor series. "
                 "Foodservice and e-commerce are under-covered, and 2025 figures are the most recent "
                 "available for several sources. The research agenda is straightforward: harmonised "
                 "incidence and value panels by country, product-level formulation data, and "
                 "occasion-level sensory testing under real coffee conditions."))
    out.append(H1("12. Conclusions"))
    out.append(P("The plant-based dairy category has reached a plateau in volume and a low-growth phase in "
                 "value. Global retail plant-based dairy was estimated at $22.4 billion in 2024 and "
                 "$22.7 billion in 2025, with plant-based milk at least 80% of the total [1][2]; US "
                 "plant-based milk remains the largest single sub-category at about $2.8 billion but is "
                 "losing units [1][6]. The category's growth, such as it is, is being delivered by oat, "
                 "by private label and by functional formats, not by broad-based switching."))
    out.append(P("The competitive map has shifted from brand-versus-dairy to brand-versus-own-brand, "
                 "with the difference varying by market: brand-led in the UK (81% branded plant milk "
                 "volume) and own-brand-led in Germany (+41.4% private-label volume) [26][27]. Consumer "
                 "behaviour is consistent with that shift: a minority cites environment or animal "
                 "welfare, health is the most common stated motive but commands the smallest health "
                 "premium, and taste is a gating condition rather than a priced attribute [12][18]. "
                 "Sustainability evidence is strong and actionable, but only when paired with taste and "
                 "fortification [10][17]."))
    out.append(P("The strategic conclusion is that the category will continue to consolidate into fewer, "
                 "better-formulated brands and a much larger value tier, with the middle \u2014 "
                 "branded, mid-priced, general-purpose \u2014 under the most pressure. Firms that "
                 "win will be those that can demonstrate a specific performance in a specific "
                 "occasion at a defensible cost per serving, and that can price it without relying on "
                 "a sustainability premium the market has not yet been shown to sustain at scale."))
    out.append(H2("12.1 Recommendations"))
    out.append(P("For brands, protect the occasions: barista and cereal performance should be "
                 "demonstrated in trials, not claimed. For private label and retailers, price the "
                 "value tier below the branded premium and use the shelf to set the expectation. "
                 "For marketers, replace broad sustainability claims with a specific, verified "
                 "claim tied to one occasion, paired with a taste guarantee and a fortification "
                 "statement. For observers, the next data worth collecting are occasion-level trials "
                 "and cost per serving, not more category aggregates."))
    return out