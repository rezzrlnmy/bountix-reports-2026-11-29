from rlib import P, B, H1, H2, H3, tcap, table, figure, Spacer, PageBreak, S, CONTENT_W, colors, Paragraph, ParagraphStyle, mm
from reportlab.platypus import TableStyle


def story():
    out = []
    out.append(H1("7. Flavour, texture and sensory acceptance"))
    out.append(P("Sensory science explains more of the category's stalls than any single ingredient claim. "
                 "The profile of a plant-based milk is set by the base's volatile aroma, the mouthfeel "
                 "contributed by fat and protein, and the way the product is heated in coffee. Oat is the "
                 "most coffee-compatible large base: its flavour is cereal and slightly sweet rather than "
                 "beany, and its fat and fibre system produces a creamy mouthfeel when protein is balanced "
                 "[21][23]. Soy is creamy but carries beany notes, which makes unsweetened soy more "
                 "polarising than flavoured soy [22]. Almond is thin and nutty; its weakness is body, not "
                 "taste, which is why almond milks often need added fat or gums to behave in a latte."))

    out.append(P("Off-flavours are the technical ceiling. Hexanal, a lipid-oxidation product formed from "
                 "unsaturated fatty acids and lipoxygenase activity, is the compound most associated with "
                 "cardboard and green notes, and it was the most abundant aldehyde in every commercial "
                 "oat sample tested, varying by more than an order of magnitude across brands [21][23]. "
                 "Fortification is a second lever: adding protein and beta-glucan to oat drinks improves "
                 "liking, while sweetness and flavourings mask residual off-notes [22]. Consumers often "
                 "cannot identify the source of a liking difference, which means the brand that controls "
                 "the formulation controls the experience."))

    out.append(P("Texture is judged in the first seconds. Gaider and Majchrzak used temporal dominance of "
                 "sensations and emotions with 43 consumers evaluating nine plant drinks (three brands each "
                 "of oat, almond and soy) against three cow's-milk references. Oaty flavour exceeded the "
                 "significance threshold before swallowing for all oat samples, almond flavour in one "
                 "product was associated with dissatisfaction, and one soy drink was preferred to dairy on "
                 "sweetness and creaminess; oat drinks were more similar to each other than almond or soy "
                 "were to each other [21]. The comparison is therefore won or lost early, before sweetness "
                 "or temperature changes the impression."))

    out.append(H1("8. Sustainability messaging versus health messaging"))
    out.append(P("The category's two dominant narratives are not equally supported by purchase behaviour. "
                 "On the environmental side, the peer-reviewed evidence is strong and unusually "
                 "consistent: per litre, cow's milk accounts for about 3.15 kg CO\u2082e, oat 0.90, soy "
                 "0.98 and almond 0.70, with land use of 8.95, 0.76, 0.66 and 0.50 m\u00b2 respectively "
                 "[10]. Water is the exception: almond uses about 371 litres per 100 ml against 48 for "
                 "oat and 28 for soy, while cow's milk uses about 628 litres per litre of milk [10][11]. "
                 "These are life-cycle averages with large regional variation, and they should be quoted "
                 "with that caveat rather than as absolute claims."))
    out.append(P("On the health side, the evidence is more conditional. Soy protein is comparable to "
                 "cow's milk by protein content and scores well on digestibility, while oat and almond "
                 "score lower on protein quality; only fortified soy is typically included in dairy "
                 "nutritional groups [17]. Most plant milks are not equivalent to cow's milk for "
                 "calcium, vitamin D or B12 unless fortified, and fortification is a formulation choice "
                 "that varies by brand and market [17]. That creates a messaging risk: a health claim "
                 "that is true of the category but not of the product on shelf is a liability, not an "
                 "asset."))
    out.append(P("The behavioural evidence is consistent with the difference. Environmental attributes "
                 "carry a 34% premium in the willingness-to-pay review, against 53% for animal welfare "
                 "and 25% for health [18]; in Canada, only 12.1% cite environmental benefits as a motive, "
                 "against 30.7% for health [12]. The implication is that sustainability messaging works "
                 "best as a supporting reason that confirms a decision already made on taste, price or "
                 "health, and worst as the sole reason. Brands that lead with climate and lose the "
                 "sensory argument will find the premium does not survive the shelf."))
    return out