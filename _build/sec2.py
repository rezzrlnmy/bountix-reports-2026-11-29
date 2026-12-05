from rlib import P, B, H1, H2, H3, tcap, table, figure, Spacer, PageBreak, S, CONTENT_W, colors, Paragraph, ParagraphStyle, mm
from reportlab.platypus import TableStyle


def story():
    out = []
    out.append(PageBreak())
    out.append(H1("3. Segment analysis: oat, almond, soy and seed-based"))
    out.append(P("The category is often described as a single market. It is not. The four bases have "
                 "different cost structures, different flavour profiles, different regulatory treatment "
                 "and different competitive sets. Oat competes with dairy on barista performance and on "
                 "oat's neutral, cereal-like taste. Almond competes on portability and price-per-serving "
                 "in coffee. Soy competes on protein and on Asian cultural familiarity. Seed-based "
                 "products compete on ingredient novelty, usually in blends where a seed is a modifier "
                 "rather than the base. Treating them as one market is the main analytical error in most "
                 "category commentary."))

    out.append(H2("3.1 How the segments are measured, and why the totals disagree"))
    out.append(P("Two vendor bases give incompatible global segment figures. Market Research Future reports "
                 "dairy alternatives at $24.9 billion in 2024, with almond $5.4 billion, soy $4.2 billion "
                 "and oat $3.6 billion [24]. market.us reports a global oat milk market of $1.9 billion in "
                 "2024 growing to $7.6 billion by 2034 at a 14.8% CAGR, with Asia-Pacific at 46.8% of the "
                 "base and $0.8 billion in value [25]. The two oat figures differ by a factor of about "
                 "two, and they are not reconcilable from public information: MRFR appears to include all "
                 "oat-based dairy analogues (drinks, yogurt, ice cream) while market.us appears limited to "
                 "beverages. The correct reading is that oat is the fastest-growing large base and that its "
                 "absolute size depends on scope, which is exactly why a report should state the scope "
                 "attached to every number."))
    out.append(P("Within the United States, the picture is clearer because one source tracks dollar and unit "
                 "splits separately. Almond's dollar share of plant-based milk fell from 58% in 2022 to 54% "
                 "in 2024, while oat's rose from 22% to 25% [6]. Oat was worth about $700 million in 2024, "
                 "down 1% in dollars and up 1% in units, a rare case of a segment growing volume while "
                 "losing value [6]. The US plant-based milk market was $2.71 billion in 2024, more than "
                 "double its 2019 level [6], yet the category's growth is now being carried by price and "
                 "mix rather than by volume. That is the arithmetic the rest of this report has to explain: "
                 "why do dollars hold up while units slip, and what happens to the premium when they do?"))
    out.append(tcap("2024 position of the main plant-based milk bases"))
    out.append(table([
        ["Base", "US dollar share of PB milk", "US 2024 volume / dollar signal", "Global 2024 estimate", "Sensory profile", "Binding constraint"],
        ["Oat", "25% (from 22% in 2022)", "About $700 m; units +1%, dollars \u22121%", "$3.6 bn (MRFR); $1.9 bn (market.us)", "Oaty, cereal, slightly sweet", "Cereal cost; oxidised off-flavours; private label"],
        ["Almond", "54% (from 58% in 2022)", "Not separately reported for 2025", "$5.4 bn (MRFR)", "Nutty, thin, grainy", "Water use in California; price per unit; texture"],
        ["Soy", "About 21% residual", "Not separately reported in the same series", "$4.2 bn (MRFR)", "Beany, creamy, neutral when flavoured", "Protein quality is strong; perception and fortification"],
        ["Seed-based / other", "Not separately reported", "Not separately reported", "Not independently estimated", "Neutral to grassy, often blended", "No public segment estimate; formulation complexity"],
    ], [22 * mm, 28 * mm, 38 * mm, 34 * mm, 34 * mm, 38 * mm]))
    out.append(P("Source: GFI/SPINS via Kadence and trade press [6]; Market Research Future [24]; market.us "
                 "[25]. The US residual for soy and other bases is arithmetic from the published shares and "
                 "is an estimate. Figures are not additive across sources.", "note"))

    # ---------------------------------------------------------------- oat
    out.append(H2("3.2 Oat: the value leader and the economics behind it"))
    out.append(P("Oat is the category's most valuable addition and its most exposed to cost. In the United "
                 "States it took about $700 million of retail sales in 2024 with units up 1% and dollars "
                 "down 1%, and it added three percentage points of dollar share in two years [6]. Globally, "
                 "the forecasters disagree on size but agree on direction: oat is projected to compound at "
                 "double-digit rates, with market.us at 14.8% to 2034 and MRFR treating oat as a top-three "
                 "base [24][25]. The difference between a 14.8% forecast and a 2% actual category growth "
                 "rate in 2025 is the central tension of the segment: the base is growing in relative terms "
                 "while the category is flat in absolute volume."))
    out.append(P("Oatly is the cleanest case study because its own filing discloses the mechanics. Revenue "
                 "was $823.7 million in 2024, up 5.1% from $783.3 million, but volume rose 8.8% while "
                 "price/mix contributed -4.0% [9]. Gross profit was $236.5 million, up 55.5%, and the "
                 "pre-tax loss narrowed to $198.6 million from $408.2 million [9]. In other words, the "
                 "company converted volume into margin while taking a price hit: more litres, lower average "
                 "realisation, better gross margin, still a loss. That is a coherent strategy for a "
                 "category where private label is taking volume, and it is a warning for anyone modelling "
                 "oat as a high-margin business. The geographic mix reinforces the point. Europe & "
                 "International generated $434.3 million, North America $274.5 million and Greater China "
                 "$114.9 million; retail contributed $504.2 million and foodservice $289.2 million [9]. "
                 "Oatmilk was about 90% of revenue, so this is a single-ingredient business in a "
                 "multi-ingredient category."))
    out.append(P("The sensory case for oat is stronger than for soy. Oat drinks do not carry the beany note "
                 "that limits soy for many consumers, and their cereal flavour works with coffee, which "
                 "explains the barista channel's importance. The counter-argument is oxidation: hexanal, "
                 "a lipid-oxidation marker, is the compound most associated with cardboard and green "
                 "off-flavours, and it varies across commercial oat milks [21][23]. Fortification and "
                 "processing can lift liking by improving protein and fibre content, and sweetened or "
                 "chocolate formulations are liked more than unsweetened ones, in part because flavour "
                 "masks off-notes [22]. The practical conclusion is that oat's premium is bought with "
                 "formulation and consistency, not with the oat itself."))

    # ---------------------------------------------------------------- almond
    out.append(H2("3.3 Almond: the volume leader losing share"))
    out.append(P("Almond remains the largest base by US dollar share at 54% in 2024, down from 58% in 2022, "
                 "but its momentum has reversed. Almond's dollar share has fallen for two consecutive years and "
                 "its volume is reported as declining faster than the category overall [5][6]. The base's historical "
                 "advantage came from portability: a shelf-stable, low-moisture product with a nutty "
                 "flavour that works in coffee and cereal, and a price point that often undercut dairy "
                 "per serving even when per-litre prices look higher [6][7]."))
    out.append(P("The sustainability argument for almond is more contested than the marketing suggests. Per "
                 "litre, almond carries the lowest greenhouse-gas figure in the standard comparison at "
                 "0.70 kg CO\u2082e, and the lowest land use at 0.50 m\u00b2, but the highest water use at "
                 "about 371 litres per 100 ml, roughly seven to eight times oat's 48 litres [10]. That is "
                 "not an argument against almond; it is an argument that the category cannot make one "
                 "environmental claim. A shopper who reads water scarcity in California will not be "
                 "convinced by a carbon-only message, and a brand that leads with carbon while remaining "
                 "silent on water is exposed in exactly the markets where almond is strongest."))
    out.append(P("Competitive pressure is coming from both directions. From private label, which can source "
                 "almond base at lower cost and use the same nutty taste with a cheaper fat and sugar "
                 "system. From oat, which is taking share in the barista and cereal occasions where almond "
                 "was once default. And from dairy itself, which in the US has been losing volume but not "
                 "as fast as plant-based milk lost dollars in 2024\u20132025. The likely outcome is that "
                 "almond consolidates into fewer, larger brands and private-label contracts, while the "
                 "independent mid-market almond brands struggle with ingredient and carton costs."))

    # ---------------------------------------------------------------- soy
    out.append(H2("3.4 Soy: the protein anchor and the perception problem"))
    out.append(P("Soy's case is nutritional rather than gustatory. Soy milk contains 3.47 g of protein per "
                 "100 g, marginally above cow's milk at 3.42 g and goat's at 3.25 g, and soy protein has a "
                 "PDCAAS of 0.84\u20131.00, compared with oat at 0.54\u20130.57 and almond at 0.40; the cow's "
                 "milk DIAAS reference value is 1.45 [17]. Soy is therefore the only large base that can "
                 "reasonably be positioned as a protein equivalent without heavy fortification. That "
                 "positioning is undercut by two things: many plant milks are not fortified to "
                 "the levels needed to replace cow's milk for calcium, vitamin D and B12 [17], and soy's "
                 "cultural baggage is specific. The public discourse around soy and masculinity, captured "
                 "in the \u201csoy boy\u201d framing, is a marketing artefact as much as a nutritional "
                 "claim; the study itself finds that environmental concerns, food safety, health and "
                 "sustainability predict both preference and commitment, with animal welfare relevant only "
                 "to commitment [14]."))
    out.append(P("Soy's weakness in Western retail is sensory. Beany notes from volatile compounds formed "
                 "during processing make unsweetened soy more polarising than flavoured soy, and the "
                 "\u201csoy boy\u201d framing has become standard shorthand in US brand debate. In Asia, "
                 "soy is an established beverage category and the question is premiumisation rather than "
                 "adoption [3]. The strategic lesson is that soy is a strong ingredient with a weak retail "
                 "narrative in Western markets and a strong one where soy is familiar."))

    # ---------------------------------------------------------------- seed
    out.append(H2("3.5 Seed-based and blended products: a data-poor edge"))
    out.append(P("Hemp, flax and chia beverages are the most interesting part of the market and the least "
                 "measured. Public estimates do not isolate them; MRFR's \u201cother\u201d residual and "
                 "Statista's broader milk-substitute definition absorb them, and no GFI product-level series "
                 "separates them [1][24]. This report therefore does not assign a market size to seed-based "
                 "alternatives, because doing so would require inventing a figure. What can be said is that "
                 "they are predominantly blend ingredients: the visible products are often oat or soy bases "
                 "with a seed added for omega-3 or texture, and the seed contributes more to the nutrition "
                 "claim than to the taste. That makes the segment a formulation story rather than a "
                 "standalone category, and it explains why seed-based claims rarely appear as the lead "
                 "pack claim."))
    out.append(P("Across all four bases, the pattern is consistent: the base that wins an occasion wins it "
                 "on taste-in-use, not on the nutrition panel, and the base that loses does so on "
                 "consistency and price rather than on a fundamental flaw in the plant source. The "
                 "competitive question for 2026\u20132028 is therefore not which plant will win, but which "
                 "formulation can be produced at a cost per serving that survives private-label pricing."))
    return out