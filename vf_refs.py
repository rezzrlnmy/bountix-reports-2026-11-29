# -*- coding: utf-8 -*-
"""References and Appendix A."""
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import PageBreak, Spacer

from vf_lib import P, B, N, C, H1, H2, H3, T, img, body, small, tiny, meta


def refs():
    s = []
    s.append(H1("References"))
    s.append(P("All URLs were accessed on 5 December 2026. Bracketed numbers correspond to the citations "
               "in the text. Where a source is paywalled, the public abstract or the publisher record was "
               "used; the report does not claim to have reproduced the full text.", small))

    ref_style = ParagraphStyle(
        "ref", parent=body, fontName="Helvetica", fontSize=7.3, leading=9.3,
        alignment=TA_JUSTIFY, leftIndent=14, firstLineIndent=-14, spaceAfter=4,
    )

    refs_list = [
        "[1] Pennisi G, Gianquinto G, Marcelis LFM, Martin M, Orsini F. Vertical farming: productivity, "
        "environmental impact, and resource use. A review. <i>Agronomy for Sustainable Development</i>. "
        "2025;45:57. doi:10.1007/s13593-025-01055-w. "
        "https://link.springer.com/article/10.1007/s13593-025-01055-w. Accessed 5 Dec 2026.",
        "[2] Arcasi A, Mauro AW, Napoli G, Pantaleo AM. Energy and cost analysis for a crop production "
        "in a vertical farm. <i>Applied Thermal Engineering</i>. 2024;239:122129. "
        "doi:10.1016/j.applthermaleng.2023.122129. "
        "https://www.sciencedirect.com/science/article/pii/S1359431123021580. Accessed 5 Dec 2026.",
        "[3] Stanghellini C, Katzin D. The dark side of lighting: a critical analysis of vertical farms' "
        "environmental impact. <i>Journal of Cleaner Production</i>. 2024;458:142359. "
        "doi:10.1016/j.jclepro.2024.142359. https://doi.org/10.1016/j.jclepro.2024.142359. "
        "Accessed 5 Dec 2026.",
        "[4] van Delden SH, et al. Current status and future challenges in implementing and upscaling "
        "vertical farming systems. <i>Nature Food</i>. 2021;2:944-956. "
        "doi:10.1038/s43016-021-00402-w. "
        "https://www.nature.com/articles/s43016-021-00402-w. Accessed 5 Dec 2026.",
        "[5] Martin M, et al. Environmental life cycle assessment of a large-scale commercial vertical "
        "farm. <i>Journal of Cleaner Production</i>. 2023. "
        "https://www.sciencedirect.com/science/article/pii/S2352550923001525. Accessed 5 Dec 2026.",
        "[6] Dubai Electricity and Water Authority (DEWA). Slab tariff. "
        "https://www.dewa.gov.ae/en/consumer/billing/slab-tariff. Accessed 5 Dec 2026.",
        "[7] DEWA and Masdar. Financial closing on the 1,800 MW sixth phase of the Mohammed bin Rashid Al "
        "Maktoum Solar Park, 21 February 2024. DEWA newsroom, "
        "https://www.dewa.gov.ae/en/media-center/news. Accessed 5 Dec 2026.",
        "[8] European Commission, Blue Economy Observatory. The state of desalination and brine production: "
        "a global outlook. European Commission; 2020. "
        "https://ec.europa.eu/environment/blueeconomy/. Accessed 5 Dec 2026.",
        "[9] UNESCO. <i>United Nations World Water Development Report 2024: Water for prosperity and peace</i>. "
        "Paris: UNESCO; 2024. https://www.unesco.org/en/wwdr/2024. Accessed 5 Dec 2026.",
        "[10] United Nations. <i>2024 SDG 6 Progress Report: Summary on water and sanitation</i>. New York: "
        "United Nations; 2024. https://unstats.un.org/sdgs/report/2024/sdg-06/. Accessed 5 Dec 2026.",
        "[11] Emirates Flight Catering. Emirates Flight Catering opens the world's largest vertical farm "
        "in Dubai. Press release, 18 July 2022. https://www.ekfc.ae/en/news. Accessed 5 Dec 2026.",
        "[12] Dubai Media Office. Dubai Industrial City home to Badia Farms' new large-scale vertical farm. "
        "17 December 2019. https://www.dubaimediaoffice.ae/en. Accessed 5 Dec 2026.",
        "[13] Dubai Media Office. Food Tech Valley signs 27-year agreement with Badia Farms for a new "
        "vertical and horizontal growing hub. 27 October 2024. "
        "https://www.dubaimediaoffice.ae/en. Accessed 5 Dec 2026.",
        "[14] Red Sea Global. Red Sea Global partners with Red Sea Farms on saltwater-cooled agriculture. "
        "2022. https://www.redseaglobal.com. Accessed 5 Dec 2026.",
        "[15] FreshPlaza. $10 million investment for Saudi salt-water growers Red Sea Farms. 2021. "
        "https://www.freshplaza.com. Accessed 5 Dec 2026.",
        "[16] Forbes Middle East. With USD 116.4 million in raised capital, Sky Kurtz, CEO of Pure Harvest "
        "Smart Farms, talks expansion. 2023. https://www.forbes.com.middleeast.com. Accessed 5 Dec 2026.",
        "[17] Spinneys. Meet the producers: Pure Harvest Smart Farms and their tomatoes. 2023. "
        "https://www.spinneys.com. Accessed 5 Dec 2026.",
        "[18] Vertical Farm Daily. Beyond Plenty's bankruptcy filing: industry reactions signal a reality "
        "check for controlled-environment agriculture. 2025. "
        "https://www.verticalfarmdaily.com/article/9718331/beyond-plenty-s-bankruptcy-filing-industry-reactions-signal-a-realit. "
        "Accessed 5 Dec 2026.",
        "[19] Vertical Farm Daily. Improving the productivity of vertical farms. 2023. "
        "https://www.verticalfarmdaily.com/article/9575690/improving-the-productivity-of-vertical-farms/. "
        "Accessed 5 Dec 2026.",
        "[20] University College London. Analysis: Five reasons why vertical farming is still the future, "
        "despite recent business failures. UCL News, January 2025. "
        "https://www.ucl.ac.uk/news/2025/jan/analysis-five-reasons-why-vertical-farming-still-future-despite-recent-business-fa. "
        "Accessed 5 Dec 2026.",
        "[21] Plant Physiology. Vertical farming limitations and potential demonstrated by back-of-the-envelope "
        "calculations. 2025;198(3):kaif056. doi:10.1093/plphys/kiaf056. "
        "https://academic.oup.com/plphys/article/198/3/kiaf056/8104144. Accessed 5 Dec 2026.",
    ]
    for r in refs_list:
        s.append(P(r, ref_style))

    s.append(Spacer(1, 8))
    s.append(C(
        "Source-use note",
        "References [1], [2], [3], [4] and [5] are the main quantitative sources for energy intensity. "
        "[6] and [7] are the electricity-price and solar-PPA sources. [8]-[10] support the water-stress "
        "and desalination evidence. [11]-[17] are the operator and trade sources for the arid-region "
        "cases. [18] and [20] support the failure and market-context evidence. [19] supports the capex, "
        "opex and post-mortem model. [21] supports the dry-matter and back-of-the-envelope estimates. "
        "Where a source is paywalled, the report relies on the public abstract or publisher record and "
        "does not claim to have reproduced the full text."))

    s.append(PageBreak())
    return s


def appendix():
    s = []
    s.append(H1("Appendix A. Calculations and assumptions"))
    s.append(P("This appendix makes the report's arithmetic reproducible. The figures are illustrative "
               "and are not quotes, forecasts or audited project returns. All calculations use the "
               "assumptions stated in the text and in the tables below."))

    s.append(H2("A.1 Conversions and working assumptions"))
    rows = [
        ["1 kWh", "3.6 MJ", "Energy conversion"],
        ["1 tonne", "1,000 kg", "Mass conversion"],
        ["1 m3", "1,000 L", "Volume conversion"],
        ["1 hectare", "10,000 m2", "Area conversion"],
        ["1 sq ft", "0.092903 m2", "Area conversion; 330,000 sq ft = 30,660 m2; 50,000 sq ft = 4,645 m2; 236,000 sq ft = 21,923 m2"],
        ["1 AED", "USD 0.27225", "UAE dirham fixed peg"],
        ["1 EUR", "USD 1.08", "Illustrative reference rate used in the text"],
        ["10 kWh/kg", "10 kWh per kg", "Used for the case arithmetic and the cost stack"],
        ["800 t/year", "800,000 kg/year", "Base case output in Section 10"],
        ["USD 25 million", "USD 25,000,000", "Illustrative capex in Section 10"],
        ["12 years / 80% utilisation", "USD 2,604,167/year", "USD 25,000,000 / 12 / 0.8; rounded to USD 2.60 million in Table 22"],
    ]
    s.extend(T("Table A1. Conversions and working assumptions.",
               ["Quantity / rule", "Value", "Basis / note"], rows,
               [42 * mm, 44 * mm, 84 * mm], font=7.3))

    s.append(H2("A.2 Lighting worked example"))
    s.append(P("DLI = PPFD x 3600 x photoperiod / 1,000,000. LED power per m2 = PPFD / efficacy. "
               "Daily lighting energy per m2 = LED power x photoperiod. Annual energy = daily energy x 365 x area. "
               "SEC = annual energy / annual output."))
    rows = [
        ["PPFD 200 µmol/m2/s; 16 h; 2.5 µmol/J; 10,000 m2; 80 kg/m2/year", "11.52 mol/m2/day; 80 W/m2; 1.28 kWh/m2/day; 4.67 GWh/year; 800 t/year; 5.84 kWh/kg lighting-only"],
        ["PPFD 500 µmol/m2/s; 16 h; 2.5 µmol/J; 10,000 m2; 80 kg/m2/year", "28.8 mol/m2/day; 200 W/m2; 3.2 kWh/m2/day; 11.68 GWh/year; 14.6 kWh/kg lighting-only"],
        ["PPFD 600 µmol/m2/s; 16 h; 2.5 µmol/J; 10,000 m2; 80 kg/m2/year", "34.56 mol/m2/day; 240 W/m2; 3.84 kWh/m2/day; 14.02 GWh/year; 17.5 kWh/kg lighting-only"],
    ]
    s.extend(T("Table A2. Lighting sensitivity.",
               ["Assumptions", "Result"], rows,
               [76 * mm, 94 * mm], font=7.2))

    s.append(H2("A.3 Case arithmetic at 10 kWh/kg and a 44-fils industrial tariff"))
    s.append(P("The Dubai industrial high block is 38 fils/kWh plus a 6-fils fuel surcharge = 44 fils/kWh. "
               "At the fixed peg, 44 fils = USD 0.1198/kWh, rounded to USD 0.120/kWh. The low industrial "
               "block is 23 + 6 = 29 fils/kWh = USD 0.0789/kWh, rounded to USD 0.079/kWh. The energy cost "
               "is kWh/kg x output x tariff. The figures are illustrative and assume the stated output is achieved."))
    rows = [
        ["Bustanica", ">1,000 t/year", "10 GWh/year", "USD 1.20 million/year", "USD 0.40 million at USD 0.04/kWh; USD 2.00 million at USD 0.20/kWh"],
        ["Badia Farms", "1,278 t/year (3,500 kg/day)", "12.78 GWh/year", "USD 1.53 million/year", "USD 0.51 million at USD 0.04/kWh; USD 2.56 million at USD 0.20/kWh"],
        ["Pure Harvest first house", "520 t/year (10 t/week)", "5.20 GWh/year", "USD 0.62 million/year", "USD 0.21 million at USD 0.04/kWh; USD 1.04 million at USD 0.20/kWh"],
    ]
    s.extend(T("Table A3. Case energy and cost arithmetic.",
               ["Case", "Output", "Energy at 10 kWh/kg", "Cost at USD 0.120/kWh", "Cost range"], rows,
               [32 * mm, 32 * mm, 30 * mm, 36 * mm, 40 * mm], font=7.0))

    s.append(H2("A.4 Cost-stack sensitivity"))
    rows = [
        ["Base case", "10 kWh/kg; 800 t/year; 10,000 m2; 12 years; 80% utilisation", "1.96 / 2.76 / 3.56", "USD 0.35/kg capex", "The base table"],
        ["Yield 60 kg/m2/year", "Capex per kg rises by 80/60", "2.08 / 2.88 / 3.67", "USD 0.47/kg capex", "Lower output raises capital cost per kg"],
        ["Yield 120 kg/m2/year", "Capex per kg falls by 80/120", "1.84 / 2.64 / 3.44", "USD 0.23/kg capex", "Higher output lowers capital cost per kg"],
        ["Energy 16.53 kWh/kg", "Post-mortem specific energy", "3.54 at USD 0.12/kWh", "Energy USD 1.98/kg", "Lighting and HVAC loads are higher"],
        ["Capex per cultivated area", "EUR 2,500/m2 applied to 100,000 m2 cultivated", "5.11 / 5.91 / 6.71", "USD 3.50/kg capex", "Floor vs cultivated area ambiguity; the case fails at low prices"],
        ["No desalinated water", "Water term removed", "1.95 / 2.75 / 3.55", "Water USD 0.01/kg", "Water is small in cost terms"],
    ]
    s.extend(T("Table A4. Cost-stack sensitivity.",
               ["Assumption", "Change", "Total USD/kg (0.04 / 0.12 / 0.20)", "Key term", "Comment"], rows,
               [32 * mm, 38 * mm, 38 * mm, 28 * mm, 34 * mm], font=7.0))

    s.append(H2("A.5 Limitations of the model"))
    s.append(B(
        "<b>The model is linear and static.</b> It does not include time-of-use prices, demand charges, "
        "seasonal variation, degradation, maintenance escalation, taxes, depreciation, working capital, "
        "financing fees or the time value of money."))
    s.append(B(
        "<b>The capex basis is ambiguous.</b> Published capex may refer to floor area, cultivated area or "
        "total installed equipment. The report shows both the floor-area and cultivated-area readings "
        "because the difference is an order of magnitude."))
    s.append(B(
        "<b>The output and yield assumptions are not site-specific.</b> 800 t/year and 80 kg/m2/year are "
        "planning values, not measured results from any of the cases. The case arithmetic assumes the "
        "stated outputs are achieved."))
    s.append(B(
        "<b>The energy intensities are generic.</b> 10 kWh/kg is used for all cases to make the comparison "
        "legible. Actual systems differ by crop, lighting, HVAC, climate and operation."))
    s.append(B(
        "<b>The market prices are illustrative.</b> USD 1.00-3.00/kg for lettuce and USD 8-15/kg for herbs "
        "are ranges used for structure, not quotes. A real project needs contracted prices and volumes."))
    s.append(B(
        "<b>The report is not a substitute for a feasibility study.</b> A real project requires site-specific "
        "engineering, legal, environmental, financial and market due diligence."))
    s.append(Spacer(1, 6))
    s.append(P("End of report. Prepared 5 December 2026. All sources accessed 5 December 2026.", tiny))
    return s