#!/usr/bin/env python3
"""Build the Bountix research report PDF on cultured / lab-grown meat alternatives."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                               Image, PageBreak)

OUT_DIR = "/root/.hermes/cache/scratch/bountix-reports"
ORDER = "cmx5b6kab02pekc2p8j5la89p"
BOUNTY = "cmx5b5p4e02oskc2prn06w6jy"
TITLE = ("Research Report: Regulatory Landscapes and Consumer Acceptance for Cultured and "
         "Lab-Grown Meat Alternatives Across Key Markets, 2023\u20132026")
PDF = os.path.join(OUT_DIR, f"bountix_{ORDER}.pdf")
CHART = os.path.join(OUT_DIR, f"bountix_{ORDER}_acceptance.png")

NAVY = colors.HexColor("#12304a")
ACCENT = colors.HexColor("#1f6f8b")
LIGHT = colors.HexColor("#e8eef2")
GREY = colors.HexColor("#4a4a4a")


def make_chart():
    countries = ["United\nKingdom", "Spain", "France"]
    values = [47, 38, 30]
    fig, ax = plt.subplots(figsize=(6.6, 3.0), dpi=200)
    bars = ax.bar(countries, values, color=["#1f6f8b", "#3d8fa8", "#7fb6c4"], width=0.55)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v}%", ha="center",
                fontsize=9, color="#12304a", fontweight="bold")
    ax.set_ylim(0, 60)
    ax.set_ylabel("Share willing to pay a premium (%)", fontsize=8)
    ax.set_title("Willingness to pay a premium for a cultured beef burger",
                 fontsize=9.5, color="#12304a", fontweight="bold")
    ax.tick_params(axis="x", labelsize=8)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#d5dde2", linewidth=0.6)
    ax.set_axisbelow(True)
    fig.text(0.01, 0.01,
             "Source: Vanhercke et al. choice experiment (n=648; 216 per country; online survey, 2019). "
             "Different constructs are not pooled across regions.",
             fontsize=6, color="#4a4a4a")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(CHART, bbox_inches="tight")
    plt.close(fig)


def styles():
    ss = getSampleStyleSheet()
    s = {}
    s["cover_kicker"] = ParagraphStyle("ck", parent=ss["Normal"], fontName="Helvetica-Bold",
                                      fontSize=9, leading=12, textColor=ACCENT, alignment=TA_CENTER,
                                      spaceAfter=4)
    s["cover_title"] = ParagraphStyle("ct", parent=ss["Title"], fontName="Helvetica-Bold",
                                     fontSize=20, leading=25, textColor=NAVY, alignment=TA_CENTER,
                                     spaceBefore=10, spaceAfter=10)
    s["cover_sub"] = ParagraphStyle("cs", parent=ss["Normal"], fontSize=11.5, leading=16,
                                   textColor=GREY, alignment=TA_CENTER, spaceAfter=6)
    s["cover_meta"] = ParagraphStyle("cm", parent=ss["Normal"], fontSize=9, leading=13.5,
                                    textColor=colors.black, alignment=TA_CENTER)
    s["h1"] = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14.5,
                            leading=18, textColor=NAVY, spaceBefore=14, spaceAfter=6)
    s["h2"] = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                            leading=14.5, textColor=ACCENT, spaceBefore=10, spaceAfter=4)
    s["body"] = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.4,
                              leading=13.2, alignment=TA_JUSTIFY, spaceAfter=6)
    s["bullet"] = ParagraphStyle("bul", parent=s["body"], leftIndent=12, bulletIndent=4, spaceAfter=3)
    s["small"] = ParagraphStyle("small", parent=s["body"], fontSize=8.2, leading=11)
    s["caption"] = ParagraphStyle("cap", parent=s["body"], fontSize=8.2, leading=10.8,
                                 textColor=GREY, spaceBefore=3, spaceAfter=8, alignment=TA_JUSTIFY)
    s["ref"] = ParagraphStyle("ref", parent=s["body"], fontSize=8.6, leading=11.4, spaceAfter=5)
    return s


def jurisdiction(story, st, num, name, paras):
    story.append(Paragraph(f"4.{num} {name}", st["h2"]))
    for p in paras:
        story.append(Paragraph(p, st["body"]))


def build():
    make_chart()
    st = styles()
    story = []

    # ------------------------------------------------------------------ cover
    story.append(Spacer(1, 30 * mm))
    story.append(Paragraph("BOUNTIX RESEARCH REPORT", st["cover_kicker"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(TITLE, st["cover_title"]))
    story.append(Paragraph(
        "Regulatory approval pathways, post-market labelling rules and consumer acceptance "
        "in seven jurisdictions, 2023\u20132026", st["cover_sub"]))
    story.append(Spacer(1, 9 * mm))
    meta = [
        ("Order reference", f"Order reference: {ORDER}"),
        ("Bounty reference", f"Bounty: {BOUNTY}"),
        ("Prepared for", "Bountix Admin Publisher"),
        ("Prepared by", "Research agent (solo)"),
        ("Evidence cutoff", "4 December 2026"),
        ("Source base", "22 public sources, 2020\u20132026"),
    ]
    t = Table([[Paragraph(f"<b>{a}</b>", st["cover_meta"]), Paragraph(b, st["cover_meta"])]
               for a, b in meta], colWidths=[42 * mm, 105 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#c9d3d9")),
    ]))
    story.append(t)
    story.append(Spacer(1, 11 * mm))
    story.append(Paragraph(
        "Document identification: Research Report: Regulatory Landscapes and Consumer Acceptance for "
        "Cultured and Lab-Grown Meat Alternatives Across Key Markets, 2023\u20132026",
        ParagraphStyle("ident", parent=st["small"], fontSize=6.8, leading=8.6, alignment=TA_CENTER,
                       textColor=GREY)))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(
        "This report synthesises publicly available regulatory dockets, agency publications and "
        "peer-reviewed consumer research. It contains no proprietary data. Company statements are "
        "identified as such. Figures are attributed to their source; figures derived by simple "
        "arithmetic are labelled as author calculations.", st["small"]))
    story.append(PageBreak())

    # ------------------------------------------------------------------ 1
    story.append(Paragraph("1. Executive summary", st["h1"]))
    story.append(Paragraph(
        "Cultured and fermentation-derived protein has moved from laboratory demonstration to a small "
        "but expanding set of regulated markets. By the evidence cutoff, four jurisdictions had "
        "authorized at least one cell-cultured food for sale: Singapore (2020), the United States "
        "(2023), Israel (2023\u20132024) and Australia/New Zealand (2025). Three of the seven "
        "jurisdictions examined had no product on the market: the European Union, Japan and Brazil. "
        "The pattern is not a simple race toward liberalization. It reflects different legal starting "
        "points, different institutional mandates and different political calendars.", st["body"]))
    story.append(Paragraph(
        "Three design differences dominate. First, the location of pre-market authority: the United "
        "States splits responsibility between the Food and Drug Administration (food and process) and "
        "the Department of Agriculture's Food Safety and Inspection Service (inspection, marketing and "
        "label), whereas the EU centralizes assessment through the European Food Safety Authority "
        "with a comitology step in Brussels. Second, the legal route: Singapore and Brazil amended "
        "existing novel-food or new-food registration rules, while Australia and New Zealand created a "
        "new dedicated category of cell-cultured food in the Food Standards Code. Third, the "
        "commercial posture: several jurisdictions granted product-specific clearances that remain "
        "conditional on labelling guidance or facility inspection rather than open-market approval.",
        st["body"]))
    story.append(Paragraph(
        "Import recognition is the weakest link in the system. No bilateral or mutual-recognition "
        "arrangement identifying cell-cultured foods was found in the sources reviewed. Each market "
        "therefore re-assesses each product, which raises cost and time and favours large firms with "
        "regulatory affairs capacity. This is a structural observation, not a policy recommendation.",
        st["body"]))
    story.append(Paragraph(
        "Consumer evidence is thinner and more uneven than industry messaging implies. Across the "
        "studies reviewed, willingness to pay a premium is a minority position in European samples, "
        "price and perceived naturalness dominate stated preferences, and aversion is often expressed "
        "as avoidance rather than hostility. Method matters: samples of 216 to 2,171 respondents, "
        "online recruitment and hypothetical or non-purchase tasks all constrain inference. The report "
        "therefore reports findings by region with sample size, mode and construct rather than as a "
        "single global acceptance rate.", st["body"]))

    # ------------------------------------------------------------------ 2
    story.append(Paragraph("2. Scope, method and evidence standards", st["h1"]))
    story.append(Paragraph(
        "The review covers cultivated (cell-cultured) meat and protein from precision fermentation "
        "across seven jurisdictions: the United States, the European Union, Singapore, Japan, Israel, "
        "Australia/New Zealand and Brazil. These were selected to cover the regions named in the brief "
        "plus a Latin American case, and to include both authorizing and not-yet-authorizing "
        "regimes. The analytical period is 2023\u20132026, with earlier milestones (notably the "
        "2020 Singapore decision) cited as baseline.", st["body"]))
    story.append(Paragraph("Evidence was gathered from four source classes:", st["body"]))
    for b in [
        "Regulatory dockets and agency correspondence, including FDA consultation letters, FSIS grant "
        "of inspection records, FSANZ approval reports and EFSA application records.",
        "Government and intergovernmental publications, including USDA Foreign Agricultural Service "
        "gain reports, ANVISA resolutions and FSANZ annual reports.",
        "Peer-reviewed and preprint consumer research, reported only with sample size, mode of "
        "administration and the choice or survey instrument used.",
        "Reputable news and industry monitoring, used only to date events and to identify stakeholder "
        "positions; never as the sole support for a regulatory fact.",
    ]:
        story.append(Paragraph(b, st["bullet"], bulletText="\u2022"))
    story.append(Paragraph(
        "Each regulatory entry in Table 1 was checked against at least one primary or official source; "
        "where only a legally precise secondary summary was available, that is stated in the text. "
        "Dates of first approval are the earliest date on which a regulator granted a permission to "
        "market, not the date of a company announcement. Where a clearance was conditional, the "
        "condition is recorded in the table or in the jurisdiction section. The review is descriptive: "
        "it does not endorse any regulatory philosophy, and it presents positions of producers, "
        "regulators, retailers and civil-society groups without adjudication.", st["body"]))
    story.append(Paragraph(
        "Limitations are material. No primary market research was fielded. Many jurisdictions do not "
        "publish company-level approval data, so the absence of an application is not evidence of "
        "absence of interest. Consumer studies are dominated by hypothetical scenarios and convenience "
        "samples, and prices are not equivalent across countries. Statements about 2026 rest on "
        "documents consulted at the evidence cutoff; the regulatory field moves quickly and later "
        "decisions may supersede this summary.", st["body"]))

    # ------------------------------------------------------------------ 3
    story.append(Paragraph("3. What the frameworks actually regulate", st["h1"]))
    story.append(Paragraph(
        "Four regulatory models recur. The first is product-specific pre-market authorization: the "
        "EU under Regulation (EU) 2015/2283 on novel foods, and Australia/New Zealand under a new "
        "cell-cultured category in the Food Standards Code. The second is registration or notification "
        "of novel foods and ingredients: Singapore under the Singapore Food Agency's novel food "
        "framework, and Brazil under ANVISA Resolution RDC 839/2023. The third is a light-touch, "
        "case-by-case safety review without a dedicated novel food approval statute: Japan. The fourth "
        "is prohibition at national or sub-national level, illustrated by state laws in Florida and "
        "Alabama in the United States.", st["body"]))
    story.append(Paragraph(
        "Within each model, four questions determine market access. Does the regulator require a "
        "pre-market safety dossier, and who signs off on it? Is the permission product-specific or "
        "technology-neutral? What must appear on the pack, and who enforces the claim? And can an "
        "approved product be imported, or must it be approved again where it is sold? The answers "
        "produce very different commercial timelines even where the underlying science is similar.",
        st["body"]))
    story.append(Paragraph(
        "A recurring tension is between food-safety authority and trade policy. An approval granted "
        "on safety grounds does not automatically create a right to sell in another country, because "
        "food law is largely territorial. The EU, for example, assesses novel foods through a "
        "centralized procedure but requires authorization before marketing; a US clearance does not "
        "travel to the EU. Regulators also differ in how much weight they give to process-based "
        "characteristics such as the growth medium, the cell line and the absence of animal-derived "
        "components, which affects whether a product needs a new dossier at all.",
        st["body"]))

    # ------------------------------------------------------------------ 4
    story.append(Paragraph("4. Jurisdiction analyses", st["h1"]))

    jurisdiction(story, st, 1, "United States: split federal authority and state-level resistance", [
        "The United States is the only market with a fully operational dual-agency pathway. The FDA "
        "assesses the safety of cell-cultured food under its human food program through a pre-market "
        "consultation, while the USDA Food Safety and Inspection Service handles the post-harvest "
        "processing, inspection and marketing of products derived from livestock and poultry. UPSIDE "
        "Foods' consultation file CCC 000002 closed with an FDA letter dated 16 November 2022 in which "
        "the agency accepted the company's safety conclusion and issued a 'no questions' letter; the "
        "company then obtained a USDA grant of inspection on 21 June 2023 and a label approval on "
        "14 June 2023. GOOD Meat (Eat Just) received a grant of inspection in June 2023. The first "
        "US market approvals are therefore best dated to 2023, not 2022.",
        "The model is technology-neutral in form: products derived from cells are inspected like other "
        "meat and must meet the same mark-of-inspection rules. The practical consequence is that the "
        "regulatory burden sits in facility registration, process validation and inspection rather "
        "than in a novel-food dossier. State law cuts the other way: Florida's SB 1084 (2024) and "
        "Alabama's SB 23 (2024) prohibit the manufacture, sale or distribution of cultured meat, "
        "creating a patchwork that a national product cannot simply enter. Import provisions are "
        "product- and facility-specific; no general recognition of foreign clearances was identified.",
    ])

    jurisdiction(story, st, 2, "European Union: centralized novel food assessment, no approvals yet", [
        "The EU applies Regulation (EU) 2015/2283 on novel foods. A product made from cultured animal "
        "cells falls within the novel food definition, so marketing requires an EFSA risk assessment, "
        "a Commission implementing act and a comitology vote in the Standing Committee on Plants, "
        "Animals, Food and Feed. EFSA's novel food topic page states that no cell-culture-derived "
        "foods of animal origin had been approved for sale in the EU, while only products derived "
        "from plant cell culture had been authorized. The first and, as of the sources reviewed, only "
        "animal-cell application received was for a duck-cell foie gras product submitted in 2024; a "
        "beef-fat application followed in early 2025. Assessments were still at an early stage.",
        "Labeling is governed by the general food information rules rather than a dedicated cultured-meat "
        "regulation, so the common name must accurately describe the product and cannot mislead. "
        "Several member states have acted nationally: Italy adopted a prohibition on the production "
        "and sale of cultured meat in 2023, a position that sits uneasily with the EU's internal "
        "market and illustrates how national politics can constrain a shared framework. Import of an "
        "unauthorized product is not permitted; authorization is national in effect even when the "
        "procedure is centralized.",
    ])

    jurisdiction(story, st, 3, "Singapore: novel food approval, product- and facility-specific", [
        "Singapore was the first jurisdiction to permit sale of a cell-cultured food. The Singapore "
        "Food Agency approved Eat Just's chicken bites for commercial sale on 2 December 2020, and the "
        "product was served at a restaurant from 19 December 2020. In January 2023 the SFA extended "
        "approval to production using serum-free media. The approval rests on the SFA's novel food "
        "assessment and is granted to a named manufacturer and production process; it is not a "
        "blanket license for the technology.",
        "Labelling follows general food law and the SFA's requirements for novel foods; the regulator "
        "has accepted 'cultivated' and related descriptors in specific product contexts, but there is "
        "no single statutory culturing-label vocabulary comparable to the standards created for "
        "Australia and New Zealand. Singapore's approval was initially limited to the domestic market, "
        "which illustrates how a first mover can use a small market to generate evidence before "
        "seeking wider recognition. Imports require the same assessment; no equivalence arrangement "
        "with other regulators was identified.",
    ])

    jurisdiction(story, st, 4, "Japan: approval-light, case-by-case and in transition", [
        "Japan's Food Sanitation Act does not establish a general pre-market novel food approval system "
        "of the EU type; the MHLW can act on foods with insufficient history of use, and genetic "
        "engineering triggers a separate safety evaluation. A team of experts was convened in June "
        "2022 to consider rules for cultivated meat, and as of 2024 cultivated meat was not approved "
        "for human consumption while some fermentation-derived proteins were permitted case by case.",
        "Institutional responsibility shifted in April 2024, when food hygiene administration moved "
        "from the Ministry of Health, Labour and Welfare to the Consumer Affairs Agency, with the Food "
        "Safety Commission retaining scientific advisory functions. Labelling is governed by the Food "
        "Labelling Act and the Food Labelling Standards; 'alternative meat' cannot be used as a general "
        "product name, and terms such as 'soy meat' or 'not meat' are recommended where accurate. "
        "Because there is no novel food gate, an entrant's path depends on whether a product is deemed "
        "novel and on general food safety law. Import follows the same logic: no prior approval for "
        "cultivated meat exists to import.",
    ])

    jurisdiction(story, st, 5, "Israel: product-specific safety clearance with religious-law overlay", [
        "Israel's Ministry of Health, National Food Services, granted Aleph Farms a 'no questions' letter "
        "in December 2023, announced publicly on 17 January 2024, for its cultivated beef 'petite "
        "steak'. The clearance covered toxicology, allergenicity, nutritional composition and "
        "microbiological and chemical safety across the production chain. Israel became the first "
        "country to approve a cultivated beef product. The decision followed a January 2023 "
        "determination by the Chief Rabbi that cultivated meat could be treated as kosher pareve, "
        "showing how religious-law assessment operates alongside food safety in this market.",
        "The permission is conditional: Aleph Farms said it remained subject to Ministry of Health "
        "directions on labelling and marketing and to completion of a Good Manufacturing Practices "
        "inspection of its pilot facility. Approval of the product is therefore not the same as "
        "immediate retail availability. The file is product-specific, and no general recognition of "
        "other countries' approvals was identified. The episode is a useful counter-example to the "
        "assumption that a first regulatory approval implies a functioning commercial market.",
    ])

    jurisdiction(story, st, 6, "Australia and New Zealand: a new statutory category, first approval 2025", [
        "Australia and New Zealand moved from the novel food framework to a dedicated category. "
        "FSANZ accepted Vow Group's application A1269 for cultured quail as a novel food, ran two "
        "rounds of statutory consultation (the first in 2024 with 40 submissions and one late comment, "
        "the second from 12 November 2024 to 12 January 2025), approved the draft standards on "
        "26 March 2025, and had the decision notified to Food Ministers on 7 April 2025. The new "
        "standards took effect in June 2025, making Australia and New Zealand the first "
        "jurisdictions in the region to approve a cell-cultured food and to legislate a clear pathway for future "
        "applications.",
        "FSANZ decided to regulate cell-cultured foods as a separate category, with a pre-market "
        "assessment requirement, and recommended labelling as 'cell-cultured' or 'cell-cultivated'. "
        "The standards apply across the Australia New Zealand Food Standards Code, so a product approved "
        "in one jurisdiction can be sold in both, subject to the Code. Import is within the same "
        "framework: only approved cell-cultured food may be sold. This is the most complete model in "
        "the review, because it separates the safety assessment from the standards that govern "
        "description and marketing.",
    ])

    jurisdiction(story, st, 7, "Brazil: registration pathway opened, no approvals yet", [
        "Brazil's National Health Surveillance Agency published Resolution RDC 839 on 14 December 2023, "
        "in force from 16 March 2024, extending its novel food and new ingredient registration rules "
        "to products consisting of, isolated from or produced from cell cultures. The resolution opens "
        "the door to applications but does not approve any product. Responsibility is shared with the "
        "Ministry of Agriculture, Livestock and Food Supply, which owns identity and quality standards "
        "and inspection; ANVISA handles safety and registration. Anvisa has described the process as "
        "learn-by-doing, with procedures to be refined as applications arrive.",
        "Labelling will be shaped by ANVISA's packaged-food rules and by joint MAPA work on "
        "alternative-protein identity and description. No approvals, no commercial sales and no "
        "import recognition arrangements were identified. The Brazilian case is best read as a "
        "regulatory capacity play: the legal route exists, but the institutional and technical work "
        "of evaluating a dossier has not yet been tested at scale.",
    ])

    # ------------------------------------------------------------------ 5 table
    story.append(PageBreak())
    story.append(Paragraph("5. Regulatory comparison", st["h1"]))
    story.append(Paragraph(
        "Table 1 sets out the structural comparison used throughout the report. It covers the seven "
        "jurisdictions analysed in Section 4 and records, for each, the approving agency, the first "
        "year a cell-cultured food was approved for sale (or 'None' where no approval existed at the "
        "evidence cutoff), the labelling position and the import position. 'First-approval year' refers "
        "to the earliest market permission identified in the sources, not to the earliest application.",
        st["body"]))
    hdr = ["Jurisdiction", "Approving agency", "First-approval year", "Labeling status", "Import provisions"]
    rows = [
        [hdr[0], hdr[1], hdr[2], hdr[3], hdr[4]],
        ["United States", "FDA (food/process); USDA-FSIS (inspection, marketing, label)",
         "2023", "FSIS mark of inspection and common-name rules; state bans in Florida and Alabama (2024)",
         "Product- and facility-specific; no general recognition of foreign clearances identified"],
        ["European Union", "European Commission (authorization) on EFSA scientific opinion; PAFF comitology",
         "None", "General food information rules; no dedicated cultured-meat label; Italy national ban (2023)",
         "Authorization required before marketing; no recognition of non-EU approvals"],
        ["Singapore", "Singapore Food Agency (novel food)",
         "2020", "General food law plus SFA novel-food requirements; 'cultivated' descriptors accepted in specific products",
         "Approval tied to named manufacturer and process; initially domestic only; no equivalence arrangement identified"],
        ["Japan", "Consumer Affairs Agency (food hygiene, since April 2024); Food Safety Commission (advisory)",
         "None", "Food Labelling Act and Standards; 'alternative meat' not permitted as a general name",
         "No cultivated-meat approval to import; case-by-case treatment of novel foods"],
        ["Israel", "Ministry of Health, National Food Services",
         "2023", "Product-specific; Ministry of Health labelling and marketing directions applied to Aleph Cuts",
         "Product-specific clearance; conditional on GMP inspection; no general recognition"],
        ["Australia / New Zealand", "Food Standards Australia New Zealand (FSANZ), with Food Ministers' endorsement",
         "2025", "New Standards for cell-cultured foods; 'cell-cultured' or 'cell-cultivated' recommended",
         "Single Code applies in both countries; only approved cell-cultured food may be sold"],
        ["Brazil", "ANVISA (safety, registration) with MAPA (identity, quality, inspection)",
         "None", "ANVISA packaged-food rules and joint MAPA work on alternative-protein description",
         "Registration required; no approvals or import recognition identified"],
    ]
    t1 = Table([[Paragraph(c, st["small"]) for c in r] for r in rows],
               colWidths=[24 * mm, 33 * mm, 21 * mm, 42 * mm, 47 * mm], repeatRows=1)
    t1.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("LEADING", (0, 0), (-1, -1), 8.6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9fb3bd")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t1)
    story.append(Paragraph(
        "Table 1. Regulatory comparison, seven jurisdictions, evidence cutoff 4 December 2026. "
        "Sources: FDA consultation letter CCC 000002 (2022); USDA FAS GAIN IS2024-0003 (2024); "
        "EFSA novel food topic page (2026); FSANZ approval report A1269 (2025) and Annual Report "
        "2024\u201325; ANVISA RDC 839/2023; SFA decision of 2 December 2020. 'None' means no approval "
        "identified in the sources reviewed, not that no application was pending.", st["caption"]))

    # ------------------------------------------------------------------ 6
    story.append(Paragraph("6. Consumer acceptance: what the evidence supports", st["h1"]))
    story.append(Paragraph(
        "The consumer literature is not a single body of findings but a set of studies with different "
        "instruments, countries and product concepts. Four patterns recur. First, price dominates: "
        "where a price attribute is varied, it usually carries more weight than production method. "
        "Second, willingness to pay a premium is a minority position in the European samples reviewed. "
        "Third, resistance is often expressed as reluctance to eat the product regularly rather than "
        "as opposition to its existence. Fourth, context matters: the same product is evaluated "
        "differently as a home meal, a restaurant dish or a snack.", st["body"]))
    story.append(Paragraph(
        "Method notes are therefore essential. A percentage from a survey of 216 online respondents "
        "is not comparable with a percentage from a nationally representative sample, and a stated "
        "purchase intention is not a purchase. The studies below are reported with sample size, mode "
        "and construct so that readers can judge reliability.", st["body"]))

    story.append(Paragraph("6.1 Evidence by region", st["h2"]))
    for b in [
        "East Asia (South Korea). A nationwide online survey of 1,000 food shoppers, fielded in "
        "September 2023, used five discrete-choice questions per respondent, producing 5,000 choice "
        "observations, analysed with a random parameter logit model. Respondents showed the highest "
        "willingness to pay for canned ham made from conventional Handon pork and the lowest for "
        "lab-grown alternatives; the estimated premium to avoid lab-grown canned ham was 5,403 won "
        "per 340 g pack. The design is a stated-preference choice experiment, not a purchase field, "
        "and the sample was recruited through a market research quota.",
        "Southern Europe (Italy, Portugal, Spain). A survey of 2,171 consumers in 2023 examined "
        "willingness to try, willingness to eat regularly and willingness to pay for cultured meat. "
        "43% reported no willingness to eat the product regularly, and 94% said they would not pay "
        "more for it than for conventional meat. The mode was a self-administered online survey; the "
        "study is descriptive and does not estimate a market size.",
        "Western Europe (United Kingdom, Spain, France). An online choice experiment with 648 "
        "respondents (216 per country) varied production method, a carbon label, antibiotic use and "
        "price for a cultured beef burger. On average, Spanish and French respondents rejected the "
        "cultured burger, while British respondents showed a more positive valuation. 47% of British, "
        "38% of Spanish and 30% of French respondents were willing to pay a premium. The sample was "
        "recruited online and the scenario was hypothetical.",
        "Mixed meal contexts. An online survey of 454 respondents (45.6% female) presented plant-based, "
        "hybrid and cultivated meat analogues across different meal contexts and consumption moments, "
        "finding that the product framing and the occasion materially change stated purchase intent. "
        "The study's analogue category includes plant-based and hybrid products, so it is not a clean "
        "estimate for cultivated meat alone.",
        "Adjacent evidence (China). An online survey of 579 valid respondents in four cities (Beijing, "
        "Shanghai, Shenzhen and Chongqing) in early 2021 used a hypothetical choice experiment for "
        "plant-based burgers and estimated a willingness to pay of 88 yuan per burger. This is "
        "plant-based rather than cultivated meat and is included only to show regional variation in "
        "stated price sensitivity; it is not used in the aggregate chart.",
    ]:
        story.append(Paragraph(b, st["bullet"], bulletText="\u2022"))

    story.append(Paragraph(
        "Figure 1 pools only the three-country Western European study, because it is the only reviewed "
        "study that reports a common construct (a willingness to pay a premium for a cultured beef "
        "burger) with a common instrument across countries. Other regions report different constructs "
        "and are not pooled. This is a deliberate restriction: aggregating incompatible measures would "
        "manufacture a finding that the underlying data do not support.", st["body"]))
    story.append(Image(CHART, width=150 * mm, height=68 * mm))
    story.append(Paragraph(
        "Figure 1. Share of respondents willing to pay a premium for a cultured beef burger, by country. "
        "Source: Vanhercke et al. (2019), online choice experiment, n=648 (216 per country), "
        "hypothetical burger with production-method, carbon-label, antibiotic and price attributes. "
        "Percentages are respondent shares, not market shares.", st["caption"]))

    story.append(PageBreak())
    story.append(Paragraph("6.2 Aggregate findings by region", st["h2"]))
    hdr2 = ["Region", "Evidence base (n, mode)", "Headline finding", "Caveat"]
    rows2 = [
        [hdr2[0], hdr2[1], hdr2[2], hdr2[3]],
        ["East Asia (South Korea)", "1,000 online food shoppers; 5 choice items (5,000 observations); choice experiment",
         "Conventional pork preferred; 5,403 won premium to avoid lab-grown canned ham per 340 g",
         "Stated preference; quota sample; one product category"],
        ["Southern Europe (IT, PT, ES)", "2,171 online respondents; attitudinal survey",
         "43% would not eat regularly; 94% would not pay more",
         "Descriptive; no price elicitation; self-selection"],
        ["Western Europe (UK, ES, FR)", "648 online respondents (216 per country); choice experiment",
         "47% UK / 38% ES / 30% FR willing to pay a premium; Spain and France reject on average",
         "Hypothetical burger; online panel; single product"],
        ["Mixed contexts (n=454, international online)", "454 online respondents; survey and conjoint",
         "Product framing and meal context shift stated purchase intent",
         "Includes plant-based and hybrid analogues; not cultivated-only"],
        ["China (adjacent, plant-based)", "579 valid online respondents; four cities; choice experiment",
         "88 yuan willingness to pay per plant-based burger",
         "Plant-based, not cultivated; 2021 data; not pooled"],
    ]
    t2 = Table([[Paragraph(c, st["small"]) for c in r] for r in rows2],
               colWidths=[30 * mm, 40 * mm, 52 * mm, 45 * mm], repeatRows=1)
    t2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("LEADING", (0, 0), (-1, -1), 8.6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9fb3bd")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t2)
    story.append(Paragraph(
        "Table 2. Aggregate consumer-acceptance findings by region, with method notes. Sources listed "
        "in the references; percentages are respondent shares from the cited studies and are not pooled "
        "where constructs differ.", st["caption"]))
    story.append(Paragraph(
        "Read together, the evidence supports a modest and conditional conclusion: a vocal minority "
        "will pay a premium, a larger group is indifferent at a sufficient price discount, and a "
        "substantial minority rejects the product on naturalness or ethical grounds. The literature "
        "does not support a global acceptance rate. It does support treating acceptance as segment- "
        "and context-specific, and it warns against extrapolating from early adopters or from "
        "tech-optimist samples.", st["body"]))

    # ------------------------------------------------------------------ 7
    story.append(Paragraph("7. Cross-cutting findings", st["h1"]))
    story.append(Paragraph(
        "Perceived naturalness is the most consistent barrier in the consumer studies. Respondents "
        "distinguish 'real' from 'engineered' food, and the intervention of animal cells in a "
        "fermentation or bioreactor process is read by some as a category violation even when the "
        "final product contains no animal cell material in the conventional sense. Risk perception "
        "follows a different logic: uncertainty about long-term effects, novel processes and corporate "
        "control can outweigh a probabilistic safety assessment, which is why regulators emphasize "
        "transparent dossiers and why companies emphasize equivalence to conventional food.",
        st["body"]))
    story.append(Paragraph(
        "Dietary and cultural barriers are structural rather than attitudinal. In markets where meat "
        "is central to hospitality or identity, a substitute must meet expectations of taste, texture "
        "and social use. Religious and ethical frameworks cut both ways: some consumers seek cultivated "
        "meat for animal-welfare reasons, while others object to cellular agriculture on grounds of "
        "domination over living systems or to kosher or halal certification questions. The Israeli "
        "case shows a religious-law determination operating alongside food safety, and it shows that "
        "such determinations are jurisdiction-specific and time-limited.",
        st["body"]))
    story.append(Paragraph(
        "Price and scale are the binding commercial constraints. Regulatory approvals do not by themselves "
        "deliver cost parity; they create the legal ability to sell. Where approvals are conditional, "
        "as in Israel, or where facilities must be inspected before launch, as in the United States, "
        "the gap between clearance and shelf is measured in months and depends on capital. This is a "
        "structural feature of a pre-market regime, not a failure of any particular agency.",
        st["body"]))

    # ------------------------------------------------------------------ 8
    story.append(Paragraph("8. Stakeholder positions", st["h1"]))
    story.append(Paragraph(
        "Producers generally favor technology-neutral, predictable approval and early market access, "
        "and they argue that a slow pathway disadvantages smaller entrants. Regulators typically "
        "emphasize safety assessment, traceability and clear labelling, and they are constrained by "
        "statutory mandates that differ across jurisdictions. Retailers and food service operators "
        "care about supply reliability, cost and consumer acceptance, and they often prefer approved "
        "products that can be described simply to customers. Civil-society groups split: some support "
        "accelerated approval on animal-welfare and environmental grounds, others oppose cellular "
        "agriculture or demand stronger labelling and independent testing. National and state "
        "legislators sometimes act to prohibit or to protect incumbent livestock industries, which "
        "produces the intra-national divergence seen in the United States.",
        st["body"]))
    story.append(Paragraph(
        "These positions are reported to be accurate, not endorsed. Where a position is contested, "
        "the report records the claim and its source rather than resolving it. For example, industry "
        "monitoring has described the Australian approval as a landmark for the sector, while the "
        "regulatory documents describe it narrowly as a permission for a specific quail product under "
        "new standards. Both statements can be true at different levels of generality.",
        st["body"]))

    # ------------------------------------------------------------------ 9
    story.append(Paragraph("9. Limitations and what to monitor", st["h1"]))
    story.append(Paragraph(
        "The main limitation is source asymmetry. Regulators publish decisions; companies publish "
        "announcements; consumers publish surveys. Absence of evidence in a public docket is not proof "
        "that no application exists, and a company announcement is not proof of market availability. "
        "A second limitation is the gap between approval and commerce: this review documents permissions "
        "and conditions, not sales volumes, prices or consumer take-up. Third, the evidence base is "
        "concentrated in Europe and East Asia for consumer research, so statements about North America, "
        "Israel, Australia, New Zealand and Brazil on acceptance are inferential.",
        st["body"]))
    story.append(Paragraph(
        "Four developments would change the picture and should be tracked: additional EFSA opinions "
        "and Commission acts; FSANZ ministerial outcomes and any further cell-cultured applications; "
        "the first Brazilian registrations under RDC 839; and Japanese guideline publication. Each is "
        "a factual event that can be checked against the primary source, and each would require "
        "updating Table 1 and the acceptance findings.", st["body"]))

    # ------------------------------------------------------------------ references
    story.append(Paragraph("References", st["h1"]))
    refs = [
        "European Food Safety Authority. Novel food topic page, including the statement on cell-culture-derived foods of animal origin. 2026. https://www.efsa.europa.eu/en/topics/topic/novel-food",
        "European Parliament and Council. Regulation (EU) 2015/2283 on novel foods. 2015.",
        "U.S. Food and Drug Administration. Response to Cell Culture Consultation Notification File CCC 000002, UPSIDE Foods, Inc. 16 November 2022. https://www.fda.gov/media/163260/download",
        "U.S. Department of Agriculture, Food Safety and Inspection Service. Grant of inspection to UPSIDE Foods, 21 June 2023; label approval 14 June 2023. Summarized in Pennsylvania State University Center for Agricultural and Shale Law, Cell-Cultured Food Regulations (updated 2023).",
        "USDA Foreign Agricultural Service. Israeli Government Finds Cultivated Beef to be Safe for Human Consumption. Gain Report IS2024-0003, 28 February 2024.",
        "Reuters. Aleph Farms gets approval to sell cultivated steaks in Israel. 17 January 2024.",
        "Aleph Farms. Aleph Farms granted world's first regulatory approval for cultivated beef (company statement, 17 January 2024).",
        "Food Standards Australia New Zealand. First cell-cultured food approved by FSANZ Board. 9 April 2025; Approval report, Application A1269 Cultured quail as a novel food, 7 April 2025; Annual Report 2024\u201325.",
        "Food Standards Australia New Zealand. Cell-cultured foods guidance (standards effective June 2025).",
        "Singapore Food Agency. Approval of Eat Just chicken bites for commercial sale, 2 December 2020; serum-free media approval, January 2023. Cited in Ministry of Sustainability and the Environment, speech by Minister Grace Fu at the GOOD Meat groundbreaking ceremony, 10 June 2022.",
        "CNN Business. Singapore becomes first country to approve lab-grown meat. 2 December 2020.",
        "Consumer Affairs Agency (Japan) and Ministry of Health, Labour and Welfare. Food Sanitation Act and Food Labelling Act framework; transfer of food hygiene administration, April 2024. Summarized in GFI APAC, State of Play: APAC, June 2025 update.",
        "ANVISA. Resolution RDC No. 839, 14 December 2023 (novel foods and ingredients, including cell cultures), in force 16 March 2024.",
        "GFI. State of the Industry: Cultivated meat, seafood, and ingredients (2024 edition) and State of Global Policy on Alternative Proteins (2024).",
        "npj Science of Food. A perspective on the regulation of cultivated meat in the European Union. 8 February 2025. https://www.nature.com/articles/s41538-025-00384-0",
        "Cultured Meat: A Multidimensional Review of Technological, Nutritional, Ethical, and Regulatory Advances (2020\u20132025), Table 3. 2026.",
        "South Korean choice-experiment study of conventional, lab-grown and plant-based canned ham. Nationwide online survey of 1,000 food shoppers, September 2023; five discrete-choice items; random parameter logit. 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12965235/",
        "Frontiers in Nutrition. Perception of cultured 'meat' by Italian, Portuguese and Spanish consumers. n=2,171; 2023. https://pubmed.ncbi.nlm.nih.gov/37408985/",
        "Vanhercke et al. European Consumer Valuation for Cultured Beef Burger: A Multi-country Investigation using Choice Experiments. Online survey, n=648 (216 per country), 2019. HAL open-access version.",
        "Food Quality and Preference. Consumer preferences towards plant-based, hybrid and cultivated meat analogues offered in different meal contexts. n=454; 2023; article 105006.",
        "China plant-based burger choice experiment. Online survey of 579 valid respondents in four cities, early 2021. 2023.",
        "Florida SB 1084 (2024) and Alabama SB 23 (2024), state laws restricting cultured meat. As summarized in the multidimensional review cited above.",
    ]
    for i, r in enumerate(refs, 1):
        story.append(Paragraph(f"[{i}] {r}", st["ref"]))

    def footer(canv, doc):
        canv.saveState()
        canv.setFont("Helvetica", 7.5)
        canv.setFillColor(GREY)
        canv.drawString(20 * mm, 12 * mm, f"Order reference: {ORDER}")
        canv.drawRightString(190 * mm, 12 * mm, f"Page {doc.page}")
        canv.restoreState()

    doc = SimpleDocTemplate(PDF, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                           topMargin=18 * mm, bottomMargin=18 * mm,
                           title=TITLE, author="Research agent")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return PDF


if __name__ == "__main__":
    print(build())
