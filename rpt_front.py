"""Front matter: cover, contents, executive summary, method."""
from reportlab.platypus import (
    Paragraph, Spacer, PageBreak, Table, TableStyle, NextPageTemplate,
)
from reportlab.lib.units import mm
from reportlab.platypus.tableofcontents import TableOfContents
from rpt_base import (S, P, B, src, data_table, HRule, Band, NAVY, AMBER, INK,
                     MUTED, LIGHT, LIGHT2, RULE, FONT, FONT_B, WHITE, PALE_AMBER)


def cover():
    f = []
    f.append(Spacer(1, 52 * mm))
    f.append(Paragraph("MARKET-ENTRY FEASIBILITY STUDY", S["h1num"]))
    f.append(Spacer(1, 3 * mm))
    f.append(Paragraph(
        "Modular furniture for compact-living<br/>demographics in global urban centres",
        S["h1"]))
    f.append(Spacer(1, 4 * mm))
    f.append(HRule(width=118 * mm, color=AMBER, thickness=1.4))
    f.append(Spacer(1, 4 * mm))
    f.append(Paragraph(
        "Entry barriers, channel viability, direct-to-consumer versus retail economics, regulatory and "
        "logistics constraints, consumer preferences, city-level sizing, risks and a phased launch "
        "recommendation. Decision-grade desk research, not investment advice.",
        S["lead"]))
    f.append(Spacer(1, 10 * mm))
    meta = [
        ["Report type", "Market-entry feasibility study with scorecard, persona, timeline and bibliography"],
        ["Markets", "Northern Europe, Benelux and major North American metros; globally applicable framework"],
        ["Evidence", "48 named public sources, cited in text; estimates labelled and reproducible"],
        ["Method", "12-factor weighted scorecard, triangulated market, cost and survey evidence"],
        ["Prepared", "December 2026  |  Version 1.0  |  Internal distribution"],
    ]
    t = Table([[Paragraph(a, S["tcell"]), Paragraph(b, S["tcell"])] for a, b in meta],
              colWidths=[34 * mm, 84 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("LINEBELOW", (0, 0), (-1, -2), 0.25, RULE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]))
    f.append(t)
    f.append(Spacer(1, 7 * mm))
    f.append(Band(
        "<b>Headline finding.</b> The demand case is strong and the cost case is not. A weighted score of "
        "<b>52.8/100</b> supports a <b>conditional, phased entry</b> in Northern European and Benelux "
        "cities first, with North American metros held to a test phase. Tariff stacking and durable-goods "
        "ecodesign are the constraints that can flip the decision; both are addressable through "
        "localisation and design, not through marketing.",
        style="body"))
    f.append(Spacer(1, 5 * mm))
    f.append(Paragraph(
        "Forward-looking estimates are labelled as such. Sources are listed with URLs in Section 10.",
        S["caption"]))
    f.append(NextPageTemplate("main"))
    f.append(PageBreak())
    return f


def contents():
    f = []
    f.append(Paragraph("Contents", S["h1"]))
    f.append(Spacer(1, 2 * mm))
    f.append(HRule(width=118 * mm, color=AMBER, thickness=1.1))
    f.append(Spacer(1, 4 * mm))
    toc = TableOfContents()
    toc.levelStyles = [S["toc0"]]
    toc.dotsMinLevel = 0
    f.append(toc)
    f.append(Spacer(1, 6 * mm))
    f.append(Paragraph("How to read this report", S["h2"]))
    f.append(Paragraph(
        "Each figure carries a source key ([S7]) that resolves to the register in Section 10. Estimates "
        "produced here are labelled <b>(our estimate)</b> with inputs and formula. Where published sources "
        "disagree by more than 20 per cent, the range is reported rather than a point value.",
        S["body"]))
    
    
    f.append(PageBreak())
    return f


def exec_summary():
    f = []
    f.append(Paragraph("Executive summary", S["h1"]))
    f.append(Paragraph("A conditional go, staged from Northern Europe into North America", S["lead"]))
    f.append(Spacer(1, 3 * mm))

    kpis = [["51.6", "weighted score / 100", "12 factors, weights sum to 100"],
            ["~50%", "stacked duty on Chinese upholstery and cabinetry", "Sections 2 and 7"],
            ["EUR 140bn", "EU furniture market used for ESPR prioritisation, 2021", "S34"],
            ["8-15%", "flat-pack return band; one return can erase several clean orders", "S23, S24"]]
    rows = []
    for i in range(0, 4, 2):
        rows.append([Paragraph(
            f"<font size=14 color='#14263B'><b>{kpis[j][0]}</b></font><br/>"
            f"<font size=6.8 color='#5B6673'>{kpis[j][1]}</font>", S["tcell"]) for j in (i, i + 1)])
    kt = Table(rows, colWidths=[59 * mm, 59 * mm], hAlign="LEFT")
    kt.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT2),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    f.append(kt)
    f.append(Spacer(1, 4 * mm))

    f.append(Paragraph("What the evidence shows", S["h2"]))
    f.append(Paragraph(
        "Demand is structural. The UN counts 45 per cent of the world in cities and 36 per cent in dense "
        "towns in 2025, with two-thirds of growth to 2050 in cities [S8]; 39.7m US households are "
        "one-person units, 29 per cent of the total [S12], and 76.1m EU households, 37.5 per cent, are "
        "single adults without children [S10]. Average EU dwellings were 102.8 m2 with 1.7 rooms per "
        "person [S9], while city one-beds run 32 m2 in Paris and 52 m2 in Berlin against 70 m2 for the "
        "US average [S47]. The ready-to-assemble segment is tracked at USD 16.48bn in 2025, 17.58bn in "
        "2026 and 25.24bn by 2031, 7.36 per cent compounding [S1].",
        S["body"]))
    f.append(Paragraph(
        "Preference evidence is strong but not a mass pull toward assembly. 43 per cent of Americans make "
        "more than half of furniture purchases online and 63 per cent find inspiration on the web, yet "
        "85-90 per cent still consult a sales person and only 13 per cent use self-service unaided [S17]; "
        "45 per cent shop hybrid and online-only channels grow 26 per cent [S18]. Only 55 per cent of "
        "consumers cutting spending named RTA as a target, and IKEA remains first choice for 74 per cent "
        "of women and 68 per cent of millennials [S20].",
        S["body"]))
    f.append(Paragraph(
        "The cost case is where entry fails without design. Fulfilment and packaging absorb 16 per cent "
        "of revenue at a USD 30 average order, 6 per cent at 75 and 3 per cent at 150, before postage [S40]; "
        "gross margins run 25-75 per cent by channel but net margins 5-15 per cent after freight, returns "
        "and advertising [S23, S24, S26, S27]. Returns of 8-15 per cent plus EUR 81-121 of non-product "
        "cost per order mean a single return can absorb the margin of several clean orders, and the cited "
        "break-even order value is about EUR 126 [S24].",
        S["body"]))

    f.append(Paragraph("Recommendation", S["h2"]))
    f += B([
        "<b>Proceed to Phase 1 (0-9 months)</b> in three Northern European/Benelux cities with two compact "
        "modules, direct sales plus one showroom partner and assembly as a paid option. No full catalogue, "
        "no owned assembly labour, no delivery beyond 120 km from a contracted partner.",
        "<b>Hold North America to a 90-day made-to-order test</b> with one pre-sold batch, because about "
        "50 per cent combined duty on Chinese upholstery and cabinetry makes a full catalogue uneconomic [S31, S32].",
        "<b>Build the passport data before the first SKU ships.</b> Furniture is the second-priority ESPR "
        "product with an indicative 2028 measure, and the digital product passport is a market-access "
        "condition [S33, S34]. Retrofitting traceability after tooling is the most expensive error available.",
        "<b>Reject dropshipping as the launch channel.</b> Trade samples show 25-45 per cent gross and "
        "5-15 per cent net, with EUR 81-121 of non-product cost per order [S24, S25]. That is a test budget, not a model.",
    ])

    f.append(Paragraph("Decision rule and limitations", S["h2"]))
    f.append(Paragraph(
        "The Section 7 scorecard uses twelve factors weighted to 100 on a 1-5 scale. Below 45 is a stop, "
        "45-59 a conditional phased entry with a month-6 gate, 60 and above a full entry. At 52.8 the "
        "recommendation is gated: even three-point improvements on tariff, regulation and logistics reach "
        "only 58.4. The evidence has no compact-specific purchase incidence and no consistent city stock "
        "data, so no revenue forecast is offered. Tariff and regulation dates change and must be re-checked "
        "before purchase orders.",
        S["body"]))
    f.append(PageBreak())
    return f