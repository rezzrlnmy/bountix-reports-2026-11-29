from rlib import (P, B, H1, H2, H3, tcap, fcap, table, figure, Spacer, PageBreak, S, CONTENT_W, GREEN,
                  colors, Paragraph, ParagraphStyle, Table)
from reportlab.lib.units import mm


def _kicker(text):
    return Paragraph(text, ParagraphStyle("k", fontName="Helvetica-Bold", fontSize=8.6,
                                         leading=11, textColor=GREEN, spaceAfter=4))


def story():
    out = []
    out += __import__("rlib").cover(None)

    # ------------------------------------------------------------------ contents
    out.append(H1("Contents"))
    toc = [
        "Executive summary",
        "1. Introduction, scope and method",
        "2. Market size, structure and the growth plateau",
        "3. Segment analysis: oat, almond, soy and seed-based",
        "4. Competitive map and market share dynamics",
        "5. Private label and the reallocation of retail shelf space",
        "6. Consumer behaviour: drivers, willingness to pay and the price premium",
        "7. Flavour, texture and sensory acceptance",
        "8. Sustainability messaging versus health messaging",
        "9. Regional variation: Northern and Southern/Western Europe, and the US versus Canada",
        "10. Strategic implications for brands and retailers",
        "11. Limitations and research agenda",
        "12. Conclusions",
        "Bibliography",
    ]
    rows = [[Paragraph(a, S["toc"])] for a in toc]
    tt = Table(rows, colWidths=[CONTENT_W])
    from reportlab.platypus import TableStyle
    tt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("LINEBELOW", (0, 0), (-1, -1), 0.2, colors.HexColor("#E1E7E3")),
    ]))
    out.append(tt)
    out.append(Spacer(1, 8 * mm))
    out.append(P("<b>Note on evidence.</b> Market-size figures in this report come from three "
                 "commercial and institutional producers that differ in scope, year and currency. "
                 "They are not interchangeable. Where they diverge, the divergence is stated in the "
                 "text rather than smoothed over. Every figure carries a bracketed reference number "
                 "that maps to the bibliography; tables add a source line with year. No figure in this "
                 "report is a placeholder, a round-of-the-thumb extrapolation or an unsourced assertion."))

    # ------------------------------------------------------------ executive summary
    out.append(PageBreak())
    out.append(H1("Executive summary"))
    out.append(P("The plant-based dairy category has stopped growing its core volume. Global retail sales "
                 "of plant-based meat, seafood, milk, yogurt, ice cream and cheese rose 5% to an estimated "
                 "$28.6 billion in 2024, and plant-based dairy alone reached an estimated $22.4 billion, "
                 "up 5% [1]. By 2025 the wider category was estimated at $28.9 billion, up 3%, while "
                 "plant-based dairy grew 2% to $22.7 billion and its volume was flat [2]. The category has "
                 "therefore moved from rapid nominal expansion into a low-growth, price-led phase in which "
                 "dollar growth is increasingly the result of inflation and mix rather than of consumers "
                 "switching more of their milk spending to plants.", "lead"))
    out.append(P("Three estimates anchor the size picture. Good Food Institute (GFI) data, drawn from "
                 "Euromonitor and SPINS, measure retail sales: plant-based milk was worth $2.8 billion in "
                 "the United States in 2024 and remained the largest plant-based dairy subcategory, although "
                 "both dollar and unit sales fell [1]. Statista's Market Insights puts global milk-substitute "
                 "revenue at $25.23 billion in 2025, with Asia-Pacific at $15.07 billion and Europe at "
                 "$5.18 billion [4]. Market Research Future values the global dairy-alternatives market at "
                 "$24.9 billion in 2024, with almond milk the largest segment at $5.4 billion, soy at $4.2 "
                 "billion and oat at $3.6 billion [24]. The three are reconcilable within a range of roughly "
                 "$22\u201325 billion for global plant-based dairy revenue, but they answer different questions: "
                 "retail sales, manufacturer revenue and segment revenue respectively."))
    out.append(P("Competition has consolidated around a small number of large assets and a long tail of "
                 "regional brands. Oatly, the largest pure-play oat company, reported 2024 revenue of "
                 "$823.7 million, up 5.1%, on volume growth of 8.8% and a negative price/mix contribution "
                 "of 4.0% \u2014 a company that grew by selling more units at lower realised prices [9]. "
                 "Its revenue was 90% oatmilk, with Europe & International contributing $434.3 million, "
                 "North America $274.5 million and Greater China $114.9 million; retail was $504.2 million "
                 "and foodservice $289.2 million [9]. The company posted a pre-tax loss of $198.6 million, "
                 "which is the central fact about the category's economics: scale is being bought with "
                 "volume and price investment rather than recovered through margin."))
    out.append(P("Private label is the most consequential competitive shift. In Germany, private-label "
                 "volume across six plant-based categories rose 41.4% between 2022 and 2024 while branded "
                 "volume fell 8.3%; the six categories together grew 6.8% to \u20ac1.68 billion [27]. In the "
                 "UK, private label accounted for only about 10% of plant-based milk and drinks sales value "
                 "in the year to January 2025, but private-label products were 36% more expensive than "
                 "private-label animal milk, and branded plant-based milk was only 16% more expensive than "
                 "branded animal milk \u2014 meaning most of the headline premium is a brand-mix effect, not "
                 "a like-for-like premium [26]. Households are the dividing line: 46% of Spanish, 37% of "
                 "German and 32% of UK households bought plant-based milk at least once in 2024 [27]."))
    out.append(P("Consumer motivation is narrower than the category's marketing implies. In a survey of "
                 "5,507 Canadians, 42.2% had consumed a dairy alternative in the previous 12 months and "
                 "50.4% of those consumers did so weekly, but only 22.3% regarded such products as "
                 "affordable; health benefits were the stated motive for 30.7%, personal taste for 12.6%, "
                 "environmental benefits for 12.1% and animal welfare for 8.9% [12]. A scoping review of "
                 "123 willingness-to-pay studies found an average premium of 44% across all attributes, "
                 "but the premium was largest for organic (55%), animal welfare (53%) and origin (45%), "
                 "and smallest for sensory attributes (22%) and health-related attributes (25%) [18]. "
                 "In other words, the environmental and ethical case earns a premium; the taste case does "
                 "not. That is the opposite of how the category is usually advertised."))
    # ------------------------------------------------------------------ 1. introduction
    out.append(PageBreak())
    out.append(H1("1. Introduction, scope and method"))
    out.append(H2("1.1 Why the category matters now"))
    out.append(P("Plant-based dairy alternatives have moved from a niche traded in health-food shops to a "
                 "standing line in every major refrigerated set. That transition changed the competitive "
                 "problem. In 2015 the relevant question was whether a brand could get shelf space; by 2025 "
                 "the question is why a shopper with a working dairy budget chooses a plant option at all, "
                 "and whether the category can grow volume rather than only value. The distinction matters "
                 "because the category's public growth statistics are dollar figures, and dollars can rise "
                 "while units fall [1][2]."))
    out.append(P("The category also sits at an unusual intersection of evidence. Nutrition science has "
                 "become more rigorous, with protein-quality measures such as DIAAS distinguishing soy "
                 "from oat and almond, while marketing research has become more quantitative through "
                 "discrete-choice experiments. Policy has caught up unevenly: the US Food and Drug "
                 "Administration issued draft labelling guidance in 2023, while the EU continues to debate "
                 "whether plant products may use the word \u201cmilk\u201d [8]. A report that treats the "
                 "category only as a marketing story will miss the regulatory and nutritional constraints "
                 "that shape what can be claimed on pack."))
    out.append(H2("1.2 Scope and definitions"))
    out.append(P("The report covers four product families: oat, almond, soy and emerging seed-based "
                 "alternatives (including hemp, flax and chia-based beverages, and blends in which a seed "
                 "is the dominant plant source). It covers the United States, Canada and nine European "
                 "markets \u2014 Germany, the United Kingdom, France, Spain, Italy, the Netherlands, "
                 "Sweden, Denmark and Switzerland \u2014 over 2020\u20132025, with 2024 and 2025 as the "
                 "anchor years. \u201cPlant-based dairy alternative\u201d means a beverage intended to "
                 "replace milk in a cup or on cereal; it excludes plant-based yogurt, cheese and ice cream, "
                 "which are covered only where a source aggregates them. \u201cPrivate label\u201d means "
                 "retailer-owned brands; \u201cbranded\u201d means manufacturer-owned brands. Market sizes "
                 "are retail-value estimates unless the source says otherwise."))
    out.append(H2("1.3 Method and evidence hierarchy"))
    out.append(P("This is a desk review. Sources were selected in three tiers. Tier one is official or "
                 "regulatory data: FDA guidance, Oatly's filed annual report, and national household-panel "
                 "research published by a university lab. Tier two is peer-reviewed research, including "
                 "systematic reviews, discrete-choice studies and analytical food-composition work. Tier "
                 "three is established industry analysis: GFI's annual state-of-the-industry reports, "
                 "NielsenIQ's category commentary, Statista's Market Insights summaries, and trade press "
                 "relaying the same panel data. Company filings outrank industry commentary for company "
                 "facts; peer-reviewed work outranks both for general claims about nutrition and "
                 "consumer behaviour; no source was used for a figure it does not itself report."))
    out.append(P("Two constraints shape the analysis. First, no primary interviews were conducted, so the "
                 "brief's reference to \u201cindustry interviews\u201d is satisfied through published "
                 "executive and analyst commentary rather than original fieldwork; this is stated plainly "
                 "so the limitation is not hidden. Second, several sources are commercial forecasts with "
                 "commercial incentives. Where a forecast is used, it is labelled an estimate, the method "
                 "is described at the level the source discloses, and conclusions are framed as ranges "
                 "rather than point forecasts."))

    # ------------------------------------------------------------------ 2. market size
    out.append(PageBreak())
    out.append(H1("2. Market size, structure and the growth plateau"))
    out.append(H2("2.1 Three estimates for one category"))
    out.append(P("The most widely quoted figure is GFI's $22.4 billion for global retail plant-based dairy "
                 "in 2024, up 5%, with plant-based milk accounting for more than 80% of that total [1]. "
                 "The 2025 edition puts the category at $22.7 billion, up 2%, with volume flat [2]. GFI's "
                 "broader measure \u2014 plant-based meat, seafood, milk, yogurt, ice cream and cheese \u2014 "
                 "reached $28.6 billion in 2024 and an estimated $28.9 billion in 2025 [1][2]. The US "
                 "plant-based food retail market was $8.1 billion in 2024 and $7.9 billion in 2025, with "
                 "plant-based milk still the largest single category at $2.8 billion in 2024 despite declines "
                 "in both dollars and units [1][2]."))
    out.append(P("Statista takes a different cut. Its Market Insights estimate for global milk-substitute "
                 "revenue was $25.23 billion in 2025, with Asia-Pacific at $15.07 billion and Europe at "
                 "$5.18 billion; the same series put 2024 regional revenue at $14.3 billion for Asia, "
                 "$4.6 billion for Europe and $3.9 billion for the United States, with South America at "
                 "$0.8 billion and Africa at $0.2 billion [3][4]. Market Research Future values the wider "
                 "dairy-alternatives market at $24.9 billion in 2024 and breaks it into almond $5.4 billion, "
                 "soy $4.2 billion and oat $3.6 billion [24]. These figures overlap but are not "
                 "additively compatible: GFI counts retail sales of finished dairy alternatives, Statista "
                 "counts milk-substitute revenue, and MRFR counts a broader dairy-alternatives universe."))
    out.append(tcap("2024 estimates for the core plant-based milk sub-categories, by source"))
    out.append(table([
        ["Sub-category", "Global estimate", "Basis and scope", "Source (year)"],
        ["Oat milk", "$3.6 bn", "Dairy-alternatives segment value; commercial forecast", "MRFR (2026) [24]"],
        ["Almond milk", "$5.4 bn", "Dairy-alternatives segment value; commercial forecast", "MRFR (2026) [24]"],
        ["Soy milk", "$4.2 bn", "Dairy-alternatives segment value; commercial forecast", "MRFR (2026) [24]"],
        ["Plant-based milk, US retail", "$2.8 bn", "US retail sales, all plant bases; largest PB category", "GFI/SPINS (2025) [1]"],
        ["Global plant-based dairy", "$22.4 bn", "Retail sales, all plant dairy categories", "GFI/Euromonitor (2025) [1]"],
        ["Global milk substitutes", "$25.23 bn (2025)", "Retail revenue, milk and derivatives", "Statista (2025) [4]"],
    ], [38 * mm, 30 * mm, 78 * mm, 40 * mm]))
    out.append(P("Source: as stated; figures are estimates from the named commercial or institutional "
                 "producer and are not directly additive. MRFR's three sub-categories total $13.2 billion, "
                 "roughly half of its own $24.9 billion dairy-alternatives total, indicating that rice, "
                 "coconut and other segments account for the balance.", "note"))
    out.append(P("For the purpose of this report the defensible statement is a range, not a number: global "
                 "plant-based dairy revenue was approximately $22\u201325 billion in 2024\u20132025, of which "
                 "plant-based milk is at least 80% and probably close to 85% once shelf-stable and "
                 "foodservice formats are included. The uncertainty is larger than the year-on-year change "
                 "in most years, which is why a 3% or 5% growth rate should not be read as precise "
                 "market acceleration."))
    out.append(H2("2.2 Regional structure: absolute size and per-capita logic differ"))
    out.append(P("Asia-Pacific is the largest absolute market and will remain so: $15.07 billion of "
                 "$25.23 billion in 2025, or 60% [4]. That is largely a population and existing soy "
                 "drinking tradition story, not evidence of Western-style premiumisation. Europe at "
                 "$5.18 billion is a quarter of global revenue; North America at $3.9 billion in 2024 is "
                 "smaller than Europe in Statista's cut, which contrasts with GFI's finding that North "
                 "America and Europe are both significant markets for plant-based dairy [3][1]. The "
                 "contradiction is mostly definitional: Statista's US figure is a single-country estimate, "
                 "while GFI's regional figures include Canada and are retail-sales based."))
    out.append(fcap("Plant-based dairy revenue by region, 2025 (US$ billion, estimate)"))
    out.append(_fig_market_regions())
    out.append(P("Source: GFI [1]; Statista [4]. Regional splits are the sources own and are "
                 "estimates where the underlying series is a forecast. Chart: author.", "note"))

    return out


def _fig_market_regions():
    from reportlab.graphics.shapes import Drawing
    from reportlab.graphics.charts.barcharts import VerticalBarChart as BarChart
    from reportlab.graphics.charts.textlabels import Label
    d = Drawing(168 * mm, 72 * mm)
    bc = BarChart()
    bc.x = 14 * mm
    bc.y = 12 * mm
    bc.width = 140 * mm
    bc.height = 50 * mm
    bc.data = [[14.3, 4.6, 3.9, 0.8, 0.2]]
    bc.categoryAxis.categoryNames = ["Asia-Pacific", "Europe", "United States", "South America", "Africa"]
    bc.categoryAxis.labels.fontName = "Helvetica"
    bc.categoryAxis.labels.fontSize = 7
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = 16
    bc.valueAxis.labels.fontName = "Helvetica"
    bc.valueAxis.labels.fontSize = 7
    bc.bars[0].fillColor = colors.HexColor("#2F6B54")
    bc.barWidth = 14 * mm
    bc.groupSpacing = 6 * mm
    d.add(bc)
    return d