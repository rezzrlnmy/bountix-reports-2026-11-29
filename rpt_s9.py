"""Section 9 - risks and mitigations; Section 10 - source register."""
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Table, TableStyle, Spacer, PageBreak
from rpt_base import P, B, src, data_table, S, RULE
from sources import SOURCES


def build_risks():
    f = []
    f.append(P("9  Risks and mitigations", "h1num"))
    f.append(P("Twelve risks, with the trigger that would force a change of plan", "h1"))
    f.append(P(
        "The risk register separates risks the brand can control from those it can only monitor. Likelihood "
        "and impact are assessed 1-5; the product is a priority indicator, not a probability. Mitigations "
        "are tied to a measurable trigger so that the response is defined before the event, which is the "
        "difference between risk management and a list of worries.",
        "body"))
    f.append(data_table(
        ["Risk", "L", "I", "Evidence", "Mitigation", "Trigger / response"],
        [["Tariff or origin rate changes", "4", "5", "S31, S32",
          "Localise high-volume components; dual-source; design out duty mass",
          "Rate above 50% for two quarters: pause city two"],
         ["ESPR measure arrives before 2028", "3", "5", "S33, S34",
          "Build passport data now; choose repairable, separable architecture",
          "Measure dated before 2027: re-sequence production"],
         ["Packaging rules tighten from 2026", "4", "3", "S35",
          "Redesign packaging with the SKU, not after the batch",
          "Non-compliance finding: hold first shipment"],
         ["Returns exceed 12%", "3", "4", "S22, S23, S24",
          "Assembly guidance, real scale photography, measured AOV",
          "Returns above 12% for two months: pause ads, review configuration"],
         ["Average order value stays below EUR 100", "3", "5", "S5, S23, S40",
          "Bundle modules; price to the break-even band; reject sub-100 AOV",
          "Blended AOV below EUR 100 at month 9: stop discounting"],
         ["Fulfilment cost per order rises", "3", "3", "S29, S30, S40",
          "Density-based routing; contract volume; negotiate per-order rates",
          "Fulfilment above 10% of revenue: re-route or pause"],
         ["Showroom partner withdraws", "2", "4", "S17, S18",
          "Two partners per city; direct content as backup",
          "No signed partner by month 6: delay city launch"],
                  ["Demand does not materialise", "2", "5", "S1, S47",
          "Pre-sold batches; city selection by compact stock; kill gate",
          "Fewer than 200 pre-orders in city one: exit"],
        ],
        [1.75, 0.3, 0.3, 1.0, 2.1, 2.05]))
    f.append(src(
        "S1, S5, S17, S18, S20 (market and demand context); S22, S23, S24 (returns, margin, cost); "
        "S29, S30, S31, S32, S33, S34, S35, S36, S37 (tariff, ecodesign, packaging, standards, procurement). "
        "Likelihood and impact are the author's assessment."))
    f.append(Spacer(1, 3 * mm))
    return f


def build_sources():
    f = []
    f.append(P("10  Source register", "h1num"))
    f.append(P("48 named public sources, with what each was used for and a resolvable link", "h1"))
    f.append(P(
        "Every in-text key ([S7]) resolves here. Sources are numbered in order of first use. Links are "
        "public and were consulted at the date of preparation; where a publisher reports a figure as a "
        "range, the range is what is cited.",
        "body"))
    rows = []
    for num, pub, title, year, url, use in SOURCES:
        label = f"S{num}. <b>{pub}</b> ({year}). {title}. "
        label += f'<link color="#8A4B08" href="{url}">{url}</link> '
        _ = use
        rows.append([Paragraph(label, S["tcell"])])
    t = Table(rows, colWidths=[396], hAlign="CENTER")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 1.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
        ("LINEBELOW", (0, 0), (-1, -1), 0.2, RULE),
    ]))
    f.append(t)
    f.append(Spacer(1, 3 * mm))
    f.append(P(
        "Coverage: [S6] second-hand substitution; [S11] renter cost burden; [S13], [S14] rents and "
        "unit mix; [S15], [S16], [S48] US store and online sales; [S19], [S21], [S22] DIY, assembly "
        "and consumer research; [S25], [S26] contribution and home-goods margins; [S28] listed furniture "
        "margins; [S29], [S30] container and truckload/LTL indices; [S36] safety standards; "
        "[S38], [S39] repair and environmental preference; [S41], [S42] packaging cost and market; "
        "[S43], [S44] micro-apartment supply; [S45], [S46] IKEA and Ingka results.",
        "body"))
    f.append(P("Note on compilations: S3, S19, S21 and S47 are compilations or secondary summaries and are "
               "used only where a primary source was not available; they are marked as such in the register.",
               "caption"))
    return f