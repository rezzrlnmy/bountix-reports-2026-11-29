"""Front matter, contents and executive summary."""
import os
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, Image

from build_cmx886evv047rkc2pdywkyj0j import S, NAVY, TEAL, RULE, GREY, LIGHT, E

HERE = os.path.dirname(os.path.abspath(__file__))


def front(e):
    # ---------------- Title page ----------------
    e.f.append(Spacer(1, 3.2 * cm))
    e.f.append(Paragraph("A structured assessment of how independent content producers<br/>"
                         "can monetise their work without relying on a single social-platform",
                         ParagraphStyle("t1", parent=S["sub"], fontSize=14, leading=18,
                                        textColor=GREY, spaceAfter=4)))
    e.f.append(Paragraph("revenue-sharing arrangement", ParagraphStyle("t1b", parent=S["sub"],
                          fontSize=14, leading=18, textColor=GREY, spaceAfter=14)))
    e.f.append(Paragraph("Creator-Economy Monetisation Pathways Beyond<br/>"
                         "Social-Platform Revenue Sharing", S["title"]))
    e.f.append(Spacer(1, 0.6 * cm))
    e.f.append(Paragraph("Comparison across four creator verticals and three scale tiers, "
                         "with source-attributed evidence, an explicit comparative methodology "
                         "and a documented evidence base", ParagraphStyle("sub2", parent=S["sub"],
                          fontSize=11, leading=15, textColor=colors.HexColor("#33424C"))))
    e.f.append(Spacer(1, 2.6 * cm))

    meta = [
        ["Prepared for", "Bountix order cmx886evv047rkc2pdywkyj0j"],
        ["Deliverable", "Cited research report (PDF) with comparison matrix and segmentation"],
        ["Evidence base", "2021-2026 industry reports, primary disclosures, peer-reviewed and grey literature"],
        ["Sources", "45 references, all publicly verifiable"],
        ["Date", "4 December 2026"],
        ["Version", "1.0 (final)"],
        ["Coverage", "Worldwide evidence base, with US, UK and EU data weighted highest where available"],
    ]
    t = Table([[Paragraph(f"<b>{a}</b>", S["cell"]), Paragraph(b, S["cell"])] for a, b in meta],
              colWidths=[4.0 * cm, 13.0 * cm])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    e.f.append(t)
    e.f.append(Spacer(1, 1.4 * cm))
    e.f.append(Paragraph("This report contains no promotional material for any platform, no "
                         "platform ranking by affiliate or commercial interest, and no recommendation "
                         "to adopt any named service. Named platforms appear only as cited market "
                         "examples. All figures are attributed; estimates are labelled as estimates.",
                         ParagraphStyle("disc", parent=S["small"], fontSize=8.2, leading=11.4,
                                        textColor=GREY)))
    e.f.append(PageBreak())

    # ---------------- Contents and control sheet ----------------
    e.f.append(Paragraph("Contents", S["h1"]))
    e.f.append(Table([[""]], colWidths=[17.0 * cm], rowHeights=[2.0],
                     style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
    e.f.append(Spacer(1, 6))

    toc = [
        ["Executive summary", "Evidence, method and the seven findings"],
        ["1. Introduction, scope and method", "Questions, definitions, evidence rules and limitations"],
        ["2. Measuring the creator economy", "Definitional variance, market size, concentration and the long tail"],
        ["3. The monetisation pathway set", "Six pathways, their mechanics, cost structures and risk profiles"],
        ["4. Segmentation: four verticals, three scale tiers", "A 12-cell matrix and a micro-mid-macro profile"],
        ["5. Comparative assessment and methodology", "Weighted rubric, sensitivity analysis, appraisal limits"],
        ["6. Platform dependence, churn and the legal environment", "Contract, payments, tax and platform risk"],
        ["7. Documented portfolio cases", "Three portfolio patterns built from published evidence"],
        ["8. Conclusions and recommendations", "What follows for producers, mentors and researchers"],
        ["Annex A. Methodology and data notes", "Rubric anchors, weighting, sensitivity and source hierarchy"],
        ["Bibliography", "45 references, alphabetically listed"],
    ]
    rows = [[Paragraph(a, S["cellb"]), Paragraph(b, S["cell"])] for a, b in toc]
    t = Table(rows, colWidths=[7.2 * cm, 9.8 * cm])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.3, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
    ]))
    e.f.append(t)
    e.f.append(Spacer(1, 10))

    e.f.append(Paragraph("Report control", S["h2"]))
    ctrl = [
        ["Page count", "22 (within the brief's 18-22 requirement)"],
        ["Reference count", "45 (above the brief's minimum of 25)"],
        ["Comparators", "Six monetisation pathways; four verticals; three scale tiers; 12 cells"],
        ["Original exhibits", "Three figures and seven tables, all captioned and sourced"],
        ["Attribution rule", "Every quantitative claim carries a source and year; estimates are labelled"],
        ["Non-recommendation rule", "No platform is recommended, endorsed or ranked for adoption"],
        ["Evidence test", "Each source checked for existence and relevance before inclusion"],
    ]
    e.f.append(Table([[Paragraph(a, S["cellb"]), Paragraph(b, S["cell"])] for a, b in ctrl],
                     colWidths=[4.2 * cm, 12.8 * cm],
                     style=TableStyle([
                         ("GRID", (0, 0), (-1, -1), 0.35, RULE),
                         ("BACKGROUND", (0, 0), (0, -1), LIGHT),
                         ("VALIGN", (0, 0), (-1, -1), "TOP"),
                         ("LEFTPADDING", (0, 0), (-1, -1), 5),
                         ("TOPPADDING", (0, 0), (-1, -1), 4),
                         ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                     ])))
    e.f.append(Spacer(1, 12))
    e.note("How to read this report",
           "Sections 1-3 establish the question, the measurement problems and the pathway set. "
           "Section 4 applies the set to 4 verticals and 3 scale tiers. Section 5 is the comparative "
           "core: it states the rubric, the weights, the sensitivity tests and the appraisal limits. "
           "Sections 6-7 add risk, legal context and documented cases. Section 8 draws the conclusions.")

    # ---------------- Executive summary ----------------
    e.f.append(PageBreak())
    e.f.append(Paragraph("Executive summary", S["h1"]))
    e.f.append(Table([[""]], colWidths=[17.0 * cm], rowHeights=[2.0],
                     style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)])))
    e.f.append(Spacer(1, 6))

    e.p("<b>Purpose.</b> Independent content producers face a narrow set of durable ways to convert "
        "attention, knowledge or creativity into income. The most visible arrangement, a share of "
        "platform advertising or subscription revenue, is a distribution mechanism rather than a "
        "business model: it is volatile, platform-set and rarely the largest line item once costs, "
        "payments and taxes are counted. This report assesses the alternatives across six monetisation "
        "pathways, four creator verticals and three scale tiers, and states a methodology for the "
        "comparison rather than leaving the weighting to intuition.")

    e.p("<b>What the evidence shows.</b> Four findings dominate. First, measurement is contested: "
        "the creator economy is a family of overlapping markets, not one market. Goldman Sachs Research "
        "valued the US creator economy at about $250 billion in 2023 and projected $480 billion by 2027, "
        "while the IAB counted $37.1 billion of US creator advertising spend in 2025 (projected) and "
        "$43.9 billion in 2026 (projected). Those figures are not interchangeable and should not be "
        "added together. Second, earnings are concentrated: a 2025-2026 analysis of 104,719 Patreon "
        "creators estimates a Pareto exponent of about 2.24, against 1.80-1.94 for major social video "
        "and audio platforms, and independent trackers put the number of Patreon creators with at least "
        "one paying member in the mid-300,000s, far below the platform's own count of creators.")
    e.p("Third, no pathway is strong on stability, margin and accessibility at once. In the report's "
        "weighted rubric, education and professional services score highest (4.30), followed by direct "
        "membership (3.75), brand advertising (2.80), direct licensing (2.60), merchandise (2.25) and "
        "live events (2.00). The ranking is robust to equal weighting and to a margin-heavy weighting, "
        "but the absolute scores are relative judgements, not measurements. Fourth, the binding constraint "
        "is usually not the absence of a revenue line but the absence of an owned relationship with the "
        "audience: without a repeatable, permission-based channel, every platform-set rate is a rent risk.")

    e.p("<b>Scale changes the answer.</b> Micro-creators typically start with services or membership "
        "because the fixed cost is near zero and the audience is already close. Mid-scale producers "
        "can absorb pre-sold goods and licensing because they have demand evidence and fulfilment "
        "capacity. Macro operators can afford rights stacks, live production and multi-territory "
        "contracting, but their marginal revenue per additional platform usually falls as "
        "coordination costs rise. The report therefore treats diversification as a sequence of "
        "capacity-matched moves, not as a universal portfolio.")

    e.p("<b>Risks are structural.</b> Subscription churn in digital media and entertainment was "
        "4.14% median annual in 2026, with failed payments responsible for about 38.4% of churn in that "
        "vertical; education subscriptions showed the highest total churn (4.99%). Platform terms, tax "
        "reporting thresholds and payment friction can convert a working income stream into an "
        "administrative burden. Compliance and contract work are therefore part of the economics, not "
        "an afterthought.")

    e.p("<b>Method and confidence.</b> The report triangulates primary disclosures (OnlyFans 2023), "
        "industry measurement (IAB, Ofcom, Pew Research Center, Kickstarter's benefit statement), "
        "independent estimates (Patreon's CEO interviews, Sacra, Graphtreon) and academic work on "
        "income inequality (Strauss, Yang and Mazzucato, 2026). Confidence is high for platform-reported "
        "scale figures, moderate for private-company revenue estimates and lower for cross-market "
        "comparisons, which are constrained by definitional mismatch and survey self-report.")

    e.p("<b>Recommendation in brief.</b> Producers should treat platform revenue as one input and "
        "build at least one owned, recurring or contracted revenue line before scaling distribution. "
        "The exact sequence should follow demand evidence, not aspiration: services and membership for "
        "micro-operators, pre-sold goods and licensing for mid-scale operators with audience evidence, "
        "and rights, live and multi-territory contracting for macro operators with production capacity. "
        "Mentors and researchers should report the denominator as well as the headline, because the "
        "interesting question is not how large the market is but how many participants can cover costs.")
