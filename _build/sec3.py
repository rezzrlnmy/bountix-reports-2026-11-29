from rlib import P, B, H1, H2, H3, tcap, table, figure, Spacer, PageBreak, S, CONTENT_W, colors, Paragraph, ParagraphStyle, mm
from reportlab.platypus import TableStyle


def story():
    out = []
    out.append(PageBreak())
    out.append(H1("4. Competitive map and market share dynamics"))
    out.append(H2("4.1 Four player archetypes, not two"))
    out.append(P("The competitive map is usually drawn as plant-based brands against dairy incumbents. "
                 "That framing misses the actor that is actually taking volume: the retailer's own brand. "
                 "Four archetypes matter. Pure-play plant-based specialists, of which Oatly is the "
                 "clearest listed example, concentrate capital in one base and disclose the resulting "
                 "mix precisely [9]. Plant-based specialists across nut and soy bases compete on "
                 "differentiation and tend to be smaller, with less scale in refrigeration and "
                 "formulation. Dairy processors and food companies with existing cold-chain, procurement "
                 "and retail relationships can enter without building a distribution network, but they "
                 "carry an incentive to protect animal-protein volumes, which shapes how aggressively "
                 "they price. Retail private label competes on cost and availability rather than on "
                 "brand meaning, and it can absorb volume that branded brands cannot defend on price."))
    out.append(P("The archetypes are not stable. A dairy processor's plant line can scale faster than a "
                 "specialist's because the constraint is usually formulation and shelf presence, not "
                 "manufacturing. A specialist can protect price by narrowing to a defined occasion, "
                 "such as barista, where private label is less often developed. Oatly's 2024 result is "
                 "an illustration of the specialist model under pressure: volume growth of 8.8% with "
                 "price/mix of -4.0% and a pre-tax loss of $198.6 million [9]. Scale is being bought, "
                 "not captured."))
    out.append(tcap("Competitive archetypes in plant-based dairy, 2024\u20132025"))
    out.append(table([
        ["Archetype", "Base focus", "Competitive advantage", "Evidenced pressure"],
        ["Pure-play specialist (e.g. Oatly)", "Oat, adjacent formats", "Category authority, barista specification, brand portfolio", "Negative price/mix; volume-led growth; pre-tax loss [9]"],
        ["Plant-based multi-base specialist", "Almond, soy, blends", "Flavour and occasion breadth", "Almond volume decline; share loss to oat [6]"],
        ["Dairy / food conglomerate plant line", "Multiple bases", "Cold chain, procurement, retail relationships", "Brand volume pressure from own-brand; margin protection"],
        ["Retail private label", "All bases, value tier", "Cost-based pricing, shelf control, assortment", "German PL volume +41.4% vs branded \u22128.3%, 2022\u201324 [27]"],
    ], [40 * mm, 30 * mm, 52 * mm, 64 * mm]))
    out.append(P("Source: Oatly Group AB annual report 2024 [9]; GFI/SPINS data via Kadence [6]; GFI Europe "
                 "market insights [27]. Archetpye descriptions are the author's synthesis; company "
                 "identifications are illustrative, not market-share measurements.", "note"))

    out.append(H2("4.2 Where share is actually moving"))
    out.append(P("Share shifts at two levels. Between bases, almond's dollar share fell from 58% to 54% "
                 "while oat's rose from 22% to 25% in the United States [6]. That is substitution "
                 "between plant bases driven by taste-in-use and price, not a shift from dairy to plants. "
                 "Between ownership models, German private-label volume rose 41.4% across six plant-based "
                 "categories between 2022 and 2024 while branded volume fell 8.3%, with the six-category "
                 "market growing 6.8% to \u20ac1.68 billion [27]. Together those facts describe a category "
                 "in which total value grows slowly, private label takes most incremental volume, and "
                 "branded brands must defend position through performance rather than novelty. Industry "
                 "commentary reaches the same conclusion from a different angle: the US category remains "
                 "large in dollars but is value-led rather than volume-led [5][7]."))

    out.append(P("The UK is a useful contrast because branded plant-based milk still dominates: 81% of "
                 "plant-based milk volume was branded in the year to January 2025, against 24% in the "
                 "animal-based market [26]. That gap suggests British shoppers use plant milk as a "
                 "considered purchase where brand signals formulation and taste, while German shoppers "
                 "treat it more as a commodity alternative with a strong value proposition. The "
                 "implication for a brand is that the same product may need different price and "
                 "packaging architectures in the two markets: specification-led in the UK, cost-led in "
                 "Germany. North America appears closer to the UK pattern in brand-led premium segments, "
                 "but the public evidence there is thinner and is mostly dollar-share data rather than "
                 "volume-by-ownership data."))
    out.append(P("Distribution explains part of the map. Plant-based dairy is a refrigerated category "
                 "with high handling cost, so shelf presence is a function of slotting economics as much "
                 "as demand. The barista channel changes the arithmetic because it is not a retail shelf "
                 "at all: it is foodservice specification, where a brand can lock in a formulation with "
                 "cafes and chains and recover volume without a retail premium. Oatly's $289.2 million "
                 "foodservice revenue against $504.2 million retail shows that channel dependence is "
                 "material even for the category leader [9]. For a smaller brand, the strategic choice is "
                 "often foodservice for volume and retail for margin, in that order."))
    out.append(P("Two forces could redraw the map. First, price deflation in oat and other bases would "
                 "compress the premium that funds formulation investment. Second, regulatory or "
                 "formulation change on fortification and naming would alter what brands can claim, and "
                 "therefore what they can charge. Neither is a forecast; both are conditions to monitor."))
    return out