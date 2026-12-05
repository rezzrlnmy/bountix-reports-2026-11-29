from rlib import P, H1, PageBreak, S
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

_refs = [
 "Good Food Institute. <i>2024 State of the Industry: Plant-Based Meat, Seafood, Eggs, Dairy, and Ingredients.</i> GFI, Washington, DC, 2025.",
 "Good Food Institute. <i>2026 State of the Industry: Plant-Based Meat, Seafood, Eggs, Dairy, and Ingredients.</i> GFI, Washington, DC, 2026.",
 "Statista. <i>Estimated revenue of milk substitutes by region, 2024.</i> Chart of the Day, 22 August 2025.",
 "Statista Research Department. <i>Global plant-based milk and derivatives market 2020 and 2026, by region.</i> Statista Market Insights, 2025.",
 "NielsenIQ. <i>Beyond plant-based: trends reshaping alternative milk.</i> NielsenIQ, 2024.",
 "Kadence International. <i>Taste, trust, or trend? Decoding the plant-based milk movement.</i> Kadence, 2025.",
 "GreenQueen. <i>Trend report: oat milk brands go beyond the latte.</i> GreenQueen, 2025.",
 "US Food and Drug Administration. <i>Labeling of Plant-Based Milk Alternatives and Voluntary Nutrient Statements: Guidance for Industry</i> (draft). FDA, 2023.",
 "Oatly Group AB. <i>Annual Report 2024.</i> Oatly Group AB, 2025.",
 "Poore, J. and Nemecek, T. Reducing food's environmental impacts through producers and consumers. <i>Science</i> 360(6392), 987\u2013992, 2018.",
 "Our World in Data. <i>Environmental footprints of dairy and plant-based milks.</i> OWID, 2024.",
 "Dalhousie University Agri-Food Analytics Lab and Caddle. <i>Almost two Canadians in four intend to continue to buy plant-based alternatives.</i> Dalhousie University, 2023.",
 "Slade, P. and Markevych, M. Killing the sacred dairy cow? Consumer preferences for plant-based milk alternatives. <i>Agribusiness</i> 40(1), 70\u201392, 2024.",
 "Rombach, M., Dean, D.L. and Gan, C. \u201cSoy Boy vs. Holy Cow\u201d\u2014understanding the key factors determining U.S. consumers' preferences and commitment to plant-based milk alternatives. <i>Sustainability</i> 15(18), 13715, 2023.",
 "Tulysewski, G. et al. Factors influencing consumption of plant-based dairy alternatives. <i>Sustainability</i> 16(16), 7168, 2024.",
 "Su, W., Zhang, Y.Y., Li, S. and Sheng, J. Consumers' preferences and attitudes towards plant-based milk. <i>Foods</i> 13(1), 2, 2024.",
 "Ramsing, R. et al. Dairy and plant-based milks: implications for nutrition and planetary health. <i>Current Environmental Health Reports</i> 10(3), 291\u2013302, 2023.",
 "Madududu, P. et al. Consumers' willingness-to-pay for plant-based milk alternatives: a scoping review. <i>Sustainable Production and Consumption</i> 51, 261\u2013277, 2024.",
 "Glover, A., Hayes, H.E., Ni, H. and Raikos, V. A comparison of the nutritional content and price between dairy and non-dairy milks and cheeses in UK supermarkets. <i>Food Quality and Preference</i>, 2024.",
 "Food Foundation. <i>Are sustainable foods accessible for everyone?</i> Food Foundation, 2024.",
 "Gaider, M. and Majchrzak, D. Dynamic sensory evaluation of selected sensory attributes and food-related emotions during consumption of plant-based milk alternatives applying temporal dominance of sensations and temporal dominance of emotions methods. <i>Journal of Sensory Studies</i> 39(3), e12931, 2024.",
 "Alsado, C. et al. Consumer perception and sensory drivers of liking of fortified oat milks. <i>Foods</i> 12(22), 4097, 2023.",
 "McCarron, R., Methven, L., Grahl, S., Elliott, R. and Lignou, S. Oat-based milk alternatives: the influence of physical and chemical properties on the sensory profile. <i>Frontiers in Nutrition</i> 11, 1345371, 2024.",
 "Market Research Future. <i>Dairy alternatives market: size, share and forecast 2025\u20132035.</i> MRFR, 2026.",
 "market.us. <i>Oat milk market size, share and analysis.</i> market.us, 2025.",
 "GFI Europe. <i>UK plant-based food retail market insights 2022\u20132024.</i> GFI Europe, 2025.",
 "GFI Europe. <i>Affordable products driving plant-based retail sales growth.</i> GFI Europe, 2025.",
 "Wolf, C.A., Malone, T. and McFadden, B.R. Beverage milk consumption patterns in the United States. <i>Journal of Dairy Science</i> 103(12), 11209\u201311217, 2020.",
]


def story():
    out = []
    out.append(PageBreak())
    out.append(H1("Bibliography"))
    out.append(P("Sources are listed in the order in which they are first cited in the text. All are "
                 "publicly available. Where a source is a commercial estimate, the report treats it as "
                 "an estimate and does not present it as an observed statistic.", "small"))
    st = ParagraphStyle("ref", parent=S["small"], fontSize=8.1, leading=10.6, spaceAfter=3.4,
                       leftIndent=14, firstLineIndent=-14, alignment=4)
    for i, r in enumerate(_refs, 1):
        out.append(Paragraph(f"<b>[{i}]</b>&nbsp;&nbsp;{r}", st))
    return out