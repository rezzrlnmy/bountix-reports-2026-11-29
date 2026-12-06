#!/usr/bin/env python3
"""Build the Bountix policy brief on secondhand electronics labelling."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                               Table, TableStyle, PageBreak, KeepTogether, Flowable)
from reportlab.graphics.shapes import Drawing, Rect, String, Line

import report_kit as K
from report_kit import P, B, N, C, TBL, body, body_small, h1, h2, h3, bullet, num, caption, ref_style, NAVY, TEAL, SAND, GREY

OUT = "bountix_cmxbe14db00tqo30xqqc00kkx.pdf"
ACC = "6 December 2026"

# ---------- local styles ----------
h1x = ParagraphStyle("h1x", parent=h1, fontSize=15.5, leading=19, spaceBefore=12, spaceAfter=8)
h2x = ParagraphStyle("h2x", parent=h2, fontSize=11.6, leading=14.5, spaceBefore=10, spaceAfter=5)
h3x = ParagraphStyle("h3x", parent=h3, fontSize=10.2, leading=13, spaceBefore=8, spaceAfter=4)
small = ParagraphStyle("small", parent=body, fontSize=7.9, leading=10.2, spaceAfter=4)
tiny = ParagraphStyle("tiny", parent=body, fontSize=7.2, leading=9.4, textColor=GREY, spaceAfter=3)
white = ParagraphStyle("white", parent=body, fontName="Helvetica", fontSize=8.2, leading=11,
                      textColor=colors.HexColor("#dbe6ee"), alignment=TA_LEFT, spaceAfter=2)
white_b = ParagraphStyle("white_b", parent=white, fontName="Helvetica-Bold", fontSize=9.2, leading=12)
white_h = ParagraphStyle("white_h", parent=body, fontName="Helvetica-Bold", fontSize=24, leading=28,
                        textColor=colors.white, alignment=TA_LEFT, spaceAfter=6)
white_s = ParagraphStyle("white_s", parent=body, fontSize=11.4, leading=15.5,
                        textColor=colors.HexColor("#e8eef3"), alignment=TA_LEFT, spaceAfter=4)
cover_kick = ParagraphStyle("cover_kick", parent=body, fontName="Helvetica-Bold", fontSize=8.6,
                           leading=11, textColor=colors.HexColor("#9fc7c4"), alignment=TA_LEFT, spaceAfter=5)


def link(url, text=None):
    text = text or url
    return '<a href="%s" color="#0b5cad"><u>%s</u></a>' % (url, text)


# ---------- chart ----------
def bar_chart():
    d = Drawing(480, 210)
    base_x, base_y, plot_w, plot_h = 58, 38, 380, 145
    maxv = 100.0
    bars = [
        ("2022\ngenerated", 62, NAVY, "62 Mt"),
        ("2022 documented\ncollection & recycling", 13.8, TEAL, "13.8 Mt"),
        ("2030 projected\ngeneration", 82, colors.HexColor("#b9c4cc"), "82 Mt (proj.)"),
    ]
    bw, gap = 92, 30
    for i, (label, val, col, lab) in enumerate(bars):
        x = base_x + i * (bw + gap)
        h = val / maxv * plot_h
        d.add(Rect(x, base_y, bw, h, fillColor=col, strokeColor=colors.black, strokeWidth=0.4))
        d.add(String(x + bw / 2, base_y + h + 8, lab, fontName="Helvetica-Bold", fontSize=10,
                    fillColor=colors.black, textAnchor="middle"))
        lines = label.split("\n")
        for j, ln in enumerate(lines):
            d.add(String(x + bw / 2, base_y - 12 - j * 11, ln, fontName="Helvetica", fontSize=7.6,
                        fillColor=colors.HexColor("#2b3440"), textAnchor="middle"))
    d.add(Line(base_x, base_y, base_x + 3 * bw + 2 * gap, base_y, strokeColor=colors.HexColor("#4a5560"), strokeWidth=0.8))
    d.add(String(base_x, 12, "Million tonnes (Mt) of electrical and electronic equipment waste", fontName="Helvetica", fontSize=7.6, fillColor=GREY))
    return d


class Chart(Flowable):
    def __init__(self, drawing, w, h):
        Flowable.__init__(self)
        self.d = drawing
        self.w = w
        self.h = h

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        self.d.drawOn(self.canv, 0, 0)


story = []

# =====================================================================
# COVER
# =====================================================================
story.append(Spacer(1, 18 * mm))
cover_inner = [
    Paragraph("POLICY BRIEF  |  CONSUMER PROTECTION AND CIRCULAR ECONOMY", cover_kick),
    Paragraph("One Label, Four Facts", white_h),
    Paragraph("A lightweight disclosure standard for secondhand electronics in mid-income markets", white_s),
    Spacer(1, 4 * mm),
    Paragraph("Regulatory review and proposed framework for cross-border refurbished device sales in Latin America, Southeast Asia, and Sub-Saharan Africa", white),
]
t = Table([[cover_inner]], colWidths=[170 * mm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), NAVY),
    ("LEFTPADDING", (0, 0), (-1, -1), 16), ("RIGHTPADDING", (0, 0), (-1, -1), 16),
    ("TOPPADDING", (0, 0), (-1, -1), 16), ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
]))
story.append(t)
story.append(Spacer(1, 8 * mm))

meta_rows = [
    ["Report type", "Policy brief with comparative regulatory matrix and implementation proposal"],
    ["Prepared", "6 December 2026"],
    ["Scope", "Latin America, Southeast Asia, and Sub-Saharan Africa; cross-border refurbished device sales"],
    ["Evidence base", "17 numbered public sources, including primary legislation, regulator guidance, and international bodies"],
    ["Key finding", "All seven jurisdictions reviewed require some disclosure of second-hand status; none mandates a numeric battery threshold, a common cosmetic grade, or a data-wipe confirmation"],
    ["Status", "Draft for policy discussion. Proposed thresholds are recommendations, not existing law"],
]
mt = Table([[Paragraph("<b>%s</b>" % a, small), Paragraph(b, small)] for a, b in meta_rows],
          colWidths=[34 * mm, 136 * mm])
mt.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c4cc")),
    ("BACKGROUND", (0, 0), (0, -1), SAND),
    ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(mt)
story.append(Spacer(1, 7 * mm))

story.append(C(
    "How to use this brief",
    "Section 1 sets out why condition is the decisive quality variable in used-device trade. Section 2 compares what law requires in Mexico, Brazil, Indonesia, the Philippines, Nigeria, Kenya, and South Africa. Section 3 examines marketplace rules and refurbisher workflows. Section 4 assesses effects on stakeholders and feasibility for small merchants. Section 5 proposes the Four Facts, Two Tiers framework. Section 6 gives a phased implementation path and next steps. The appendix defines the label fields and explains the coding method used for the matrix."
))
story.append(Spacer(1, 5 * mm))
story.append(Paragraph(
    "<b>Reading note.</b> Bracketed numbers refer to the numbered source list. All web sources were accessed on 6 December 2026. "
    "Every figure is attributed to a named public source with publisher and year. Figures described as projections, estimates, or author coding are labelled as such. "
    "This is a policy analysis, not legal advice; statutory references should be checked against the current consolidated text before use.",
    small))
story.append(PageBreak())

# =====================================================================
# EXECUTIVE SUMMARY
# =====================================================================
story.append(Paragraph("Executive summary", h1x))
story.append(P(
    "Secondhand electronics are a mainstream part of the market in mid-income economies, not a fringe alternative to new devices. "
    "They extend the useful life of products, lower the entry price of connectivity, and shift the environmental burden of manufacturing onto a smaller product base. "
    "The problem is not that used devices are sold. The problem is that the condition of a device is usually disclosed in words that sellers, buyers, and regulators interpret differently. "
    "A seller can call a phone \"good\", \"premium\", or \"reacondicionado\" and still be within the law while conveying very different expectations about battery health, cosmetic wear, warranty, and personal data."
))
story.append(P(
    "This brief reviews policy documents, trade association guidance, marketplace rules, and pilot and programme descriptions across Latin America, Southeast Asia, and Sub-Saharan Africa. "
    "It evaluates existing approaches to grading and disclosing condition in cross-border refurbished device sales, then proposes a lightweight framework for mid-income markets. "
    "The central finding is that the law already establishes a floor: most reviewed jurisdictions require sellers to say that goods are used, second-hand, or reconditioned, and some prohibit representing such goods as new. "
    "What is missing is a shared, machine-readable description of the four facts that drive price and risk: functional condition, battery health, warranty, and data-wipe confirmation."
))
story.append(Paragraph("Key findings", h2x))
story.append(N(1, "<b>The legal floor is status, not specification.</b> Mexico's Federal Consumer Protection Law requires a precise and clear warning that goods are used or rebuilt, recorded on the goods, packaging, delivery note, or invoice. "
              "Brazil's Consumer Code requires correct and clear information about characteristics, quality, warranty, and risks, and gives consumers a 90-day decadential period for durable goods. "
              "Indonesia's Consumer Protection Act prohibits trading damaged, defective, or used goods without complete and accurate information. "
              "The Philippines' Consumer Act prohibits presenting a second-hand or reconditioned product as new. South Africa requires a conspicuous notice for reconditioned goods and bars false new-product claims. "
              "Kenya's Consumer Protection Act implies a merchantable-quality warranty and requires disclosures to be clear and comprehensible. Nigeria's Federal Competition and Consumer Protection Act requires a conspicuous notice for used or reconditioned goods, and a 2026 exposure draft would add a longer list of required disclosures. "
              "None of these texts defines a cosmetic grade, a battery-health threshold, or a data-wipe procedure."))
story.append(N(2, "<b>Marketplace rules are more specific than statute, but they are platform-specific.</b> Mercado Libre's refurbished catalogue requires expert inspection, cleaning, and repair; a battery with more than 80% of rated capacity; a seller warranty of at least 90 days; and one of three cosmetic grades (Excelente, Bueno, Aceptable). "
              "Those rules are operational and useful, but they apply only inside the catalogue, use local-language grade names, and do not create a portable record that survives a change of platform or border."))
story.append(N(3, "<b>The evidence base is thin on outcomes.</b> The review did not locate a public, independently evaluated pilot that published condition-grading accuracy, dispute rates, or price effects for secondhand electronics in the three regions. "
              "Existing descriptions are commercial programme descriptions, technical standards for refurbishment, or legal texts. That is itself a policy gap: standards should be piloted and evaluated, not only announced."))
story.append(N(4, "<b>The proposed framework is deliberately light.</b> Four Facts, Two Tiers requires four facts on every listing: a functional status and cosmetic tier; a battery-health figure with test method and date; a warranty statement covering duration and coverage; and a data-wipe statement covering method and verification. "
              "Tier 1 is a seller-declared, platform-validated record. Tier 2 adds independent or platform-operated testing, a tamper-evident identifier, and a longer warranty. The design separates what a seller can do at low cost from what requires a test bench."))
story.append(N(5, "<b>Feasibility depends on enforcement architecture, not on the label alone.</b> Small merchants can produce a Tier 1 record with a checklist and a QR code, but independent battery testing is the cost driver. "
              "Platforms can enforce a schema and dispute process without certifying every device. Regulators can start with guidance, then make a minimum schema binding for marketplace listings. "
              "The main risks are grade inflation, unverifiable battery claims, privacy intrusion during data-wipe verification, and exclusion of informal sellers who lack testing infrastructure."))

story.append(Paragraph("What this means for policy", h2x))
story.append(P(
    "A workable sequence is to adopt a common data schema and label first, use voluntary marketplace participation second, and add statutory minimums third. "
    "That sequence lets small merchants and platforms design workflows before enforcement creates a compliance crisis. "
    "It also avoids the common failure mode of a sophisticated standard that only large distributors can meet. "
    "The brief therefore treats the proposed framework as a policy option with explicit trade-offs, not as a ready-made law."
))
story.append(PageBreak())

# =====================================================================
# 1. CONTEXT
# =====================================================================
story.append(Paragraph("1. Why condition disclosure is the binding constraint", h1x))
story.append(Paragraph("1.1 A market built on inferred quality", h2x))
story.append(P(
    "A new device carries a manufacturer's warranty, a known configuration, and a defined starting condition. A used device carries none of those guarantees by default. "
    "The buyer must infer quality from a listing, a seller's reputation, a grade name, or an inspection. Those signals are real but uneven: a seller's reputation is useful for repeat sellers and nearly invisible for one-off traders; "
    "a grade name is only as good as the definitions behind it; and a photograph cannot show battery capacity, internal repair history, or whether a previous owner erased the device."
))
story.append(P(
    "This asymmetry matters because condition is the main price variable in the used-device market. A device with a healthy battery and a clean cosmetic record can command a substantial premium over a functionally identical device with a worn battery and visible wear. "
    "When the information needed to price that difference is missing, buyers apply a risk premium. Sellers who provide verifiable information can capture part of that premium, and buyers can compete on quality rather than on trust in a particular trader. "
    "That is the consumer-welfare case for disclosure: it is not about forcing a particular quality level, but about making the quality level visible before the transaction."
))
story.append(P(
    "The International Telecommunication Union's 2024 review of refurbished phones describes the sector as a route to digital inclusion, while noting that performance and reliability concerns remain. "
    "The same review notes that refurbished phones can reduce environmental impact relative to new devices, and that certification and warranty are central to consumer confidence. "
    "It also observes that refurbishing infrastructure struggles to reach tier-3 cities and rural areas, which is a feasibility constraint as much as a market opportunity."))

story.append(Paragraph("1.2 The e-waste backdrop", h2x))
story.append(P(
    "The scale of the challenge is large. The Global E-waste Monitor 2024, produced by the International Telecommunication Union and the United Nations Institute for Training and Research, estimated that the world generated 62 million tonnes of electrical and electronic equipment waste in 2022, "
    "or 7.8 kg per person. Only 13.8 million tonnes, or 22.3%, was documented as formally collected and recycled in an environmentally sound manner. "
    "The Monitor projects generation will rise to 82 million tonnes by 2030 and warns that, under a business-as-usual scenario, the documented collection and recycling rate would fall to 20% by 2030. "
    "African countries had the lowest documented collection and recycling rate, at less than 1% of e-waste generated in 2022."
))
story.append(P(
    "Those numbers are about waste, not trade. But they matter for labelling because a device that leaves the market without a clear condition record is more likely to be treated as unspoilt merchandise when it is near end of life, "
    "or to cross a border without the information a receiving market needs to distinguish a tested second-hand device from an untested one. "
    "The Bamako Convention prohibits the import of hazardous waste into Africa, and the Basel/Bamako framework has repeatedly warned that non-functional or untested used equipment can become hazardous waste after importation. "
    "Condition disclosure is therefore not only a consumer-protection issue; it is a trace-and-triage issue for waste managers and border authorities."
))
story.append(Paragraph("Figure 1. Global e-waste generation and documented collection, 2022, with 2030 projection", h3x))
story.append(Chart(bar_chart(), 480, 210))
story.append(Paragraph(
    "Source: ITU and UNITAR (2024), Global E-waste Monitor 2024. The 2022 bars are documented estimates; the 2030 bar is a model projection, not an observation. "
    "The figure covers global e-waste only and is not a measure of second-hand trade.",
    caption))
story.append(P(
    "The Monitor also reports that 81 countries, or 42%, had an e-waste policy, legislation, or regulation in mid-2023, and that 67 of those had applied extended producer responsibility. "
    "These are useful context for a labelling standard: waste policy is spreading, but consumer-facing product information is a different regulatory instrument with a different enforcement chain. "
    "A labelling rule can be administered by consumer authorities and market surveillance, whereas e-waste rules typically sit with environment, waste, and producer-responsibility bodies."
))

story.append(Paragraph("1.3 Why cross-border sales raise the stakes", h2x))
story.append(P(
    "Cross-border device sales combine several transactions: sourcing, shipping, repair, grading, listing, payment, warranty service, and end-of-life handling. "
    "Each step can create or destroy condition information. A device may be graded in one country, repaired in another, listed on a platform that operates in several markets, and warranted by a seller in a third. "
    "If each actor uses a different term for the same condition, the buyer receives a stack of partial claims rather than one consistent description."
))
story.append(P(
    "The EU provides the most developed recent example of data infrastructure for battery and product information, although its scope does not cover smartphone resale directly. "
    "Regulation (EU) 2023/1542 requires a battery passport from 18 February 2027 for light means of transport batteries, industrial batteries above 2 kWh, and electric-vehicle batteries. "
    "The passport is designed to be machine-readable, interoperable, and accessible through a QR code, and it includes state-of-health information. "
    "Regulation (EU) 2023/1670 separately sets ecodesign requirements for smartphones and slate tablets, including minimum battery endurance and seven-year spare-part availability, but it governs placing on the market, not the resale of used devices. "
    "Directive (EU) 2024/1799 adds repair information and a right to repair, including an extended legal guarantee when a consumer chooses repair instead of replacement."
))
story.append(P(
    "The lesson for mid-income markets is not to copy the EU's product categories. It is to borrow the data model: a unique identifier, a QR code, open standards, a machine-readable record, and a rule that the record remains available after the seller or platform changes. "
    "That model is directly relevant to cross-border trade because a portable record can reduce duplicated inspection and make warranty claims easier to adjudicate."
))
story.append(PageBreak())

# =====================================================================
# 2. POLICY LANDSCAPE
# =====================================================================
story.append(Paragraph("2. What existing law requires: seven jurisdictions, one floor", h1x))
story.append(P(
    "The comparative review covers Mexico, Brazil, Indonesia, the Philippines, Nigeria, Kenya, and South Africa. These were selected because they are large or high-volume electronics markets in the three target regions, "
    "and because their consumer statutes contain provisions on second-hand, reconditioned, or grey-market goods. The matrix distinguishes the legal basis, the required disclosure, "
    "and the presence or absence of specific rules on cosmetic grade, battery data, warranty, and data wiping. The coding is the author's reading of the cited texts; it is not an enforcement survey."
))
story.append(Paragraph("Table 1. Comparative matrix: second-hand and reconditioned electronics disclosure", h3x))
rows = [
    ["Mexico\nLFPC art. 39",
     "Precise and clear warning that goods are used or rebuilt; recorded on the goods, packaging, delivery note, or invoice.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "No specific used-goods warranty term in the cited provision.",
     "No data-wipe rule."],
    ["Brazil\nCDC arts. 18, 26, 31, 70",
     "Correct, clear, precise, ostensive information on characteristics, quality, quantity, composition, price, warranty, expiry, origin, and risks. Used replacement parts require consumer consent.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "90-day decadential period for durable goods; 30 days for non-durable goods and services.",
     "No data-wipe rule."],
    ["Indonesia\nUU 8/1999 arts. 4, 8",
     "Prohibition on trading damaged, defective, or used goods without complete and accurate information; right to correct, clear, and honest information on condition and guarantees.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "No specific used-goods warranty duration in the cited provisions.",
     "No data-wipe rule."],
    ["Philippines\nRA 7394 arts. 46, 77",
     "Unlawful to present a deteriorated, altered, reconditioned, reclaimed, or second-hand product as new, original, or unused. General minimum labelling requirements apply.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "No specific used-goods warranty duration in the cited provisions.",
     "No data-wipe rule."],
    ["Nigeria\nFCCPA s. 117; 2026 draft reg. 7",
     "Conspicuous notice that goods are used, second-hand, or reconditioned. The 2026 exposure draft would require plain-language disclosure of reconditioning, repairs, replacements, modifications, known defects, and warranty differences, plus a conspicuous label.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "Draft would require distinguishing a used-goods warranty from a new-goods warranty; no duration specified.",
     "No data-wipe rule."],
    ["Kenya\nCPA ss. 5, 87",
     "Implied warranty of reasonably merchantable quality; disclosures must be clear, comprehensible, and consistent with the Standards Act, and understandable to the consumer.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "No specific used-goods warranty duration in the cited provisions.",
     "No data-wipe rule."],
    ["South Africa\nCPA ss. 25, 41, 55",
     "Conspicuous notice that goods are reconditioned, rebuilt, or remade where they bear the original producer's mark; false or misleading implication that goods are new is prohibited. Expressly agreed specific conditions can displace the quality right.",
     "No statutory cosmetic grade.",
     "No statutory battery data.",
     "No specific used-goods warranty duration in the cited provisions.",
     "No data-wipe rule."],
]
story.extend(TBL("Table 1. What the law requires and what it leaves out (author coding of cited texts)",
    ["Jurisdiction and source", "Status and accuracy disclosure", "Cosmetic grade", "Battery data", "Warranty", "Data wiping"],
    rows, [28 * mm, 44 * mm, 20 * mm, 22 * mm, 34 * mm, 22 * mm], font=7.0))
story.append(Paragraph(
    "Note: \"No statutory rule\" means the cited provision does not establish the requirement; it does not mean that no other law, regulation, or marketplace rule applies. "
    "The matrix covers the consumer-protection provisions identified for this review, not every applicable statute.",
    caption))

story.append(Paragraph("2.1 A typology of regulatory approaches", h2x))
story.append(P(
    "The seven jurisdictions fall into three broad types. The first is status-only disclosure: the law requires a warning that the goods are used, second-hand, or reconditioned, but does not define what that means in operational terms. "
    "Mexico's article 39 is the clearest example: the obligation is to warn precisely and clearly and to record the circumstance in a durable document. The obligation is real, but the seller chooses the evidence."
))
story.append(P(
    "The second type is status plus accuracy. Indonesia prohibits trading used goods without complete and accurate information, and Kenya requires disclosures to be clear, comprehensible, and understandable. "
    "These provisions are broader than a simple label because they reach the adequacy of the information. But they are also harder to enforce without a benchmark: \"accurate\" is assessed after the fact, and the seller may argue that the information given was accurate for the individual transaction."
))
story.append(P(
    "The third type is status plus enumerated disclosures. Nigeria's 2026 exposure draft is the most detailed: it would require disclosure of the nature of reconditioning, repairs, replacements, and modifications; known defects or limitations; a clear distinction between a used-goods warranty and a new-goods warranty; and a conspicuous label. "
    "That approach is closer to the proposed framework because it specifies the categories of information rather than leaving them to interpretation. "
    "It is also the least mature, because the draft is not law and the final text may differ."
))
story.append(P(
    "Across all seven, the common gap is the absence of a minimum data set. A seller can comply with every provision reviewed and still omit battery capacity, cosmetic grade, warranty coverage, and data-wipe verification. "
    "The result is a legal floor that prevents the most obvious deception but does not give a buyer a reliable basis for comparison."
))

story.append(Paragraph("2.2 Why the EU is a benchmark, not a template", h2x))
story.append(P(
    "The EU's 2023 ecodesign and batteries packages are often cited as models for product information. They are useful for three features. First, they set technical performance floors rather than relying on seller descriptions: the smartphone ecodesign rules include minimum battery endurance and seven-year spare-part availability. "
    "Second, they connect physical products to digital records through QR codes, machine-readable data, and interoperability requirements. "
    "Third, they distinguish the product's design life from the consumer's remedy, which is a useful separation for a used-goods standard."
))
story.append(P(
    "They are also a poor template in one important respect: the EU rules govern new products placed on the market, not the resale of used devices. "
    "The battery passport covers light means of transport, industrial, and electric-vehicle batteries, not the removable or embedded batteries in ordinary smartphones as a resale category. "
    "A mid-income market that copied the scope would either miss the transactions it wants to regulate or import a compliance burden designed for a different product chain. "
    "The proportionate move is to take the data fields and the QR-code concept, then calibrate the thresholds to the used-device market."
))
story.append(PageBreak())

# =====================================================================
# 3. INDUSTRY PRACTICE
# =====================================================================
story.append(Paragraph("3. Industry practice: marketplace rules, refurbisher workflows, and the verification gap", h1x))
story.append(Paragraph("3.1 What marketplaces already require", h2x))
story.append(P(
    "Marketplaces have moved further than statute in some respects. Mercado Libre's refurbished catalogue requires the seller to have the device inspected, cleaned, and repaired by experts so that it works like new; "
    "if the device has a battery, the battery must have more than 80% of its capacity; the seller must offer a warranty of at least 90 days; and the listing must use one of three grades: Excelente (subtle signs of use, screen without imperfections), "
    "Bueno (small signs of use, screen without imperfections), or Aceptable (notable signs of use, screen with scratches or scuffs). "
    "The developer documentation shows the same grades as a structured attribute, which means the information is machine-readable at the point of listing."
))
story.append(P(
    "That is a significant practical achievement. It creates a common vocabulary inside one platform, it gives buyers a basis for comparison, and it gives the platform a basis for enforcement. "
    "But it is not a regional standard. The grade names are local-language, the definitions are specific to Mercado Libre's catalogue, and the record is tied to the platform's transaction rather than to the device. "
    "A device sold through a different channel, or resold after the warranty period, may carry no equivalent record."
))
story.append(P(
    "The ITU review describes a similar logic in the refurbishment chain: intake, testing against predetermined parameters, repair, data deletion, and final testing. "
    "It notes that aggregators must comply with the R2:2013 standard for responsible recycling and refurbishment, and that certification is intended to assure buyers that devices have been tested and that data has been handled. "
    "R2 is an operations-and-responsibility standard; it is not a consumer-facing condition grade. That distinction matters: an R2-certified operation can still sell a device with a weak battery if it does not report the figure."
))

story.append(Paragraph("3.2 What refurbishers do, and where the record breaks", h2x))
story.append(P(
    "A typical refurbisher workflow includes device intake, IMEI and blacklist checks, cosmetic assessment, functional testing, battery diagnostics, repair or parts replacement, software reset, and final quality control. "
    "The ITU review identifies battery performance testing, display inspection for dead pixels, sensor checks, connectivity checks, and repair-history verification as part of the assessment. "
    "Data sanitization is usually performed before resale, and the ITU review describes it as a prerequisite for resale. The technical standard for sanitization has moved toward a program-based approach: NIST's 2025 revision of SP 800-88 frames media sanitization as part of a media-disposal or reuse program, "
    "and recommends zeroizing cryptographic keys as the key technique for cryptographic erase."
))
story.append(P(
    "The record breaks at the handoff. The seller may know the test result, but the listing may show only a grade. The platform may know the grade, but the buyer may not know the test method or the date. "
    "The repair shop may replace a battery, but the listing may describe the device as \"renewed\" without stating whether the battery was original or replaced. "
    "Each omission is individually defensible and collectively opaque. A condition label that captures the four facts would close most of those gaps without requiring every seller to become a testing laboratory."
))
story.append(Paragraph("Table 2. The four facts: current coverage and the residual gap", h3x))
rows2 = [
    ["Functional status and cosmetic tier",
     "Status: all seven jurisdictions require some form of used/reconditioned disclosure. Grade: no statutory grade.",
     "Mercado Libre requires one of three cosmetic grades with screen and wear definitions.",
     "Definitions are platform-specific; no cross-border or cross-platform equivalence; photo evidence is not standardized."],
    ["Battery health",
     "No jurisdiction in the matrix requires a battery-capacity figure.",
     "Mercado Libre requires more than 80% battery capacity for refurbished listings.",
     "Test method (device-reported, charge-counter, discharge test), measurement date, and whether the battery is original or replaced are usually absent."],
    ["Warranty",
     "Brazil provides a 90-day decadential period for durable goods; the other cited provisions do not set a used-goods warranty duration.",
     "Mercado Libre requires a seller warranty of at least 90 days.",
     "Coverage, exclusions, who honours the warranty, and cross-border service are usually unspecified."],
    ["Data-wipe confirmation",
     "No jurisdiction in the matrix requires a data-wipe statement for second-hand electronics.",
     "No marketplace rule reviewed specifies a data-wipe attestation.",
     "Method, verification, timing, and privacy notice are not standardized; a factory reset is not the same as a verified sanitization record."],
]
story.extend(TBL("Table 2. What is covered today and what is missing",
    ["Fact", "What law requires (examples)", "What marketplace rules require", "Residual gap"],
    rows2, [27 * mm, 40 * mm, 40 * mm, 63 * mm], font=7.3))

story.append(Paragraph("3.3 Feasibility for small merchants and intermediaries", h2x))
story.append(P(
    "Small merchants face a different constraint from large refurbishers. The fixed cost of a label is low: a checklist, a standard photo set, a QR-code generator, and a listing template can be adopted without new equipment. "
    "The variable cost is independent verification, especially battery testing. That is why the two-tier design matters. Tier 1 lets a small seller declare the four facts with a structured checklist and accept responsibility for accuracy. "
    "Tier 2 is for sellers or product lines that need independent evidence, and the cost can be shared through a platform, a cooperative, or a regional testing hub."
))
story.append(P(
    "Marketplace intermediaries face a different cost: schema design, listing validation, dispute handling, and the operational burden of audits. "
    "A platform can start with a required data schema for its refurbished catalogue, validate format and range, and leave truth-telling to the seller's warranty and the platform's dispute process. "
    "That is proportionate because the platform already has the transaction record and the incentive to reduce returns. It is not a full certification regime, and it should not be presented as one."
))
story.append(P(
    "The review did not locate a public, independently evaluated pilot that published condition-grading accuracy, dispute rates, or price effects for secondhand electronics in the three regions. "
    "That absence is a finding. It means the proposed framework should be introduced as a measured pilot, with pre-agreed indicators, rather than as a finished standard whose effectiveness is assumed. "
    "The pilot should include at least one small-seller cohort and one platform cohort, because the cost and feasibility profiles differ sharply."
))
story.append(PageBreak())

# =====================================================================
# 4. STAKEHOLDER IMPACT
# =====================================================================
story.append(Paragraph("4. Stakeholder impact and feasibility", h1x))
story.append(P(
    "A disclosure standard affects different actors in different ways. The table below separates the short-term compliance effect from the longer-term market effect, and identifies the main risk for each. "
    "It is a qualitative assessment based on the regulatory and marketplace sources reviewed, not a costed impact study."
))
story.append(Paragraph("Table 3. Stakeholder impact assessment", h3x))
rows3 = [
    ["Consumers",
     "A clearer basis for comparing price, condition, battery, warranty, and privacy risk before purchase.",
     "Tier 1 reduces information asymmetry at low cost; Tier 2 adds independent evidence.",
     "False comfort if a grade is not independently verified; labels may create a false sense of completeness."],
    ["Small merchants and independent resellers",
     "A repeatable listing routine and a defensible description of the device.",
     "Tier 1 is feasible with a checklist; Tier 2 testing may be unaffordable.",
     "Exclusion from verified tiers, or pressure to self-certify without capability."],
    ["Large refurbishers and retailers",
     "Efficiency from standardized data, fewer disputes, and a shared warranty language.",
     "Tier 2 can use existing test benches and quality records.",
     "Compliance costs and audit burden if the schema is over-specified."],
    ["Platforms and marketplaces",
     "Better listing quality, lower return rates, and a basis for enforcement.",
     "Schema validation and required fields can be enforced at listing time.",
     "False precision, liability exposure, and the risk of becoming a de facto certifier without resources."],
    ["Regulators and consumer authorities",
     "A common data set for market surveillance, complaints, and enforcement prioritization.",
     "Guidance can be issued before legislation; a minimum schema can be made binding later.",
     "Limited laboratory capacity, unclear jurisdiction, and difficulty reaching informal sellers."],
    ["Informal and cash-based traders",
     "Access to a simple disclosure method that does not require a website or bank account.",
     "A paper or SMS checklist plus a QR code could work, but awareness is the barrier.",
     "Exclusion from formal channels, or informal markets continuing outside the system."],
    ["Repair technicians and waste handlers",
     "Clearer device history, including battery replacement and data-wipe status.",
     "A standard record supports handover and end-of-life triage.",
     "Liability for declaring a device safe or sanitized without adequate training."],
]
story.extend(TBL("Table 3. Stakeholder effects and principal risks",
    ["Stakeholder", "Need or interest", "Effect of the framework", "Principal risk"],
    rows3, [30 * mm, 38 * mm, 44 * mm, 58 * mm], font=7.2))
story.append(P(
    "The stakeholder analysis points to a division of labour. Sellers should declare facts; platforms should validate format and manage disputes; independent testers should provide Tier 2 evidence; "
    "regulators should set the floor and monitor compliance; and waste managers should receive the device history at end of life. "
    "No single actor should be asked to certify the entire chain. That would create a bottleneck and a single point of failure."
))
story.append(Paragraph("4.1 Affordability and the small-merchant test", h2x))
story.append(P(
    "The small-merchant test is simple: can a seller with no dedicated compliance staff produce a Tier 1 record before listing, and can a platform validate it without manual review? "
    "If the answer is no, the standard will be captured by large distributors. If the answer is yes, the standard can diffuse through the market. "
    "The design implication is to put the burden on the platform's listing interface: pre-filled fields, required evidence, and a plain-language summary, rather than a separate document that the seller must find and fill in."
))
story.append(P(
    "The second test is whether the standard creates a new gatekeeper. A certification body can be useful, but it should not be the only route to a lawful listing. "
    "A seller-declared tier with a warranty and a dispute remedy is a lower barrier than third-party certification for every device. "
    "The policy choice is therefore not \"certification or nothing\"; it is a graduated system in which the level of evidence matches the level of risk and the seller's capacity."
))
story.append(PageBreak())

# =====================================================================
# 5. FRAMEWORK
# =====================================================================
story.append(Paragraph("5. A lightweight framework: Four Facts, Two Tiers", h1x))
story.append(P(
    "The proposal is a disclosure standard, not a quality-certification regime. It defines what a seller must state, what evidence supports each statement, and how a buyer can verify the record. "
    "It is designed to be adopted first as marketplace policy or regulator guidance, then made binding for refurbished listings if pilot data support it."
))
story.append(Paragraph("5.1 The four facts", h2x))
story.append(N(1, "<b>Functional status and cosmetic tier.</b> State whether the device passes a defined functional test and assign a cosmetic tier: Tier 1 (near-new, only minor marks not visible at normal viewing distance), Tier 2 (minor wear, visible on close inspection), or Tier 3 (noticeable wear, scratches or dents). "
              "Attach at least one angle photograph and state the inspection date. The proposal deliberately uses a three-tier scale rather than A/B/C grades, because those letters are already used inconsistently by manufacturers and sellers."))
story.append(N(2, "<b>Battery health.</b> Report state of health as a percentage of rated capacity, the test method (device-reported, charge-counter estimate, or discharge test), the measurement date, and whether the battery is original or replaced. "
              "Set a minimum sale threshold of 80% for Tier 1. A device below 80% may still be sold, but the listing must state that the battery is degraded, advise replacement, and reflect the cost in the price. "
              "The 80% figure is a proposal. It draws on the battery-performance language in the EU ecodesign rules and the marketplace threshold, but it is not a statutory requirement in the jurisdictions reviewed."))
story.append(N(3, "<b>Warranty.</b> State the warranty duration, what it covers (parts, labour, battery, water damage, accidental damage), who honours it, and the claim route. "
              "Use a minimum of 90 days for Tier 1 refurbished listings, consistent with the marketplace rule and the Brazilian decadential period, while making clear that a statutory period and a contractual warranty are different instruments. "
              "The proposal requires the warranty to be described in the same terms as a new-goods warranty would be, so the buyer can see what is excluded."))
story.append(N(4, "<b>Data-wipe confirmation.</b> State the sanitization method (for example, factory reset with encryption and key deletion, or a certified purge), the verifier, the date, and whether the device was reset before or after repair. "
              "A factory reset is a common consumer action, but it is not by itself a verified sanitization record. The standard should require a statement that distinguishes \"reset\" from \"verified wipe\", following the distinction in NIST's media-sanitization guidance between clearing, purging, and destroying media."))

story.append(Paragraph("Table 4. The four facts: proposed minimum content and evidence", h3x))
rows4 = [
    ["Functional status and cosmetic tier", "Pass/fail on a stated functional test; cosmetic tier 1-3; inspection date; photo references.", "Seller checklist plus photo; platform format check. Tier 2 adds independent test record.", "Grade inflation; inconsistent photo angles; no functional test definition."],
    ["Battery health", "State of health as % of rated capacity; test method; date; original or replaced battery; replacement below 80%.", "Tier 1: seller-reported or device diagnostic. Tier 2: independent discharge or calibrated test.", "Conflicting battery-fuel-gauge estimates; no date; replaced battery not disclosed."],
    ["Warranty", "Duration; covered components; exclusions; who honours it; claim route; relation to statutory rights.", "Seller declaration; platform warranty record; Tier 2 may extend coverage.", "Warranty language that is legally broad but practically empty; unclear cross-border service."],
    ["Data-wipe confirmation", "Method; verifier; date; reset before or after repair; distinction between reset and verified wipe; privacy notice.", "Tier 1: seller attestation and checklist. Tier 2: vendor attestation or independent log.", "Overclaiming a reset as a sanitization; unverifiable third-party claims; privacy overcollection."],
]
story.extend(TBL("Table 4. Proposed minimum content, evidence, and failure modes",
    ["Fact", "Minimum content", "Evidence by tier", "Common failure mode"],
    rows4, [30 * mm, 45 * mm, 48 * mm, 47 * mm], font=7.2))

story.append(Paragraph("5.2 Two tiers, one label", h2x))
story.append(P(
    "Tier 1, \"Declared\", is the baseline. The seller completes a structured checklist, attaches the four facts and the required photos, and the platform validates the format and range. "
    "The listing carries a QR code that resolves to a public page with the facts, the seller's identity, the test date, the warranty terms, and a note on what is self-declared. "
    "Tier 1 is intended to be affordable for a small merchant and fast enough to use at the point of listing."
))
story.append(P(
    "Tier 2, \"Verified\", adds independent or platform-operated testing against a published protocol. The record includes the tester's identity, the test method, the raw or summarized result, a tamper-evident identifier, and a warranty that is at least as long as the platform's standard. "
    "Tier 2 is not automatically better for every device: a low-value device with a replaced battery and a clean cosmetic record may not justify a full laboratory test. "
    "The standard should let the platform or seller choose the tier based on value, category, and risk, while keeping the four facts mandatory in both tiers."
))
story.append(Paragraph("5.3 Label design and the public record", h2x))
story.append(P(
    "The label should be readable in under a minute. A listing summary should show the four facts in a fixed order, with the tier, the battery percentage, the warranty duration, and the data-wipe status. "
    "The QR page should expand the detail: test method, date, tester, photo references, warranty exclusions, and the seller's dispute-contact route. "
    "The language should be plain. \"State of health 87% (discharge test, 12 November 2026, battery replaced)\" is more useful than \"excellent battery condition\". "
    "The record should be retrievable by device identifier, not only by listing, so that a resale or warranty claim can find the history."
))
story.append(P(
    "Privacy is part of the design. A data-wipe confirmation should not require the buyer or the platform to collect personal data from the previous user. "
    "The verifier should attest to the method and the result, not to the content of the device. If the device has a unique identifier that can be linked to a person, that link should be minimized or removed before the record is published. "
    "The NIST guidance's program approach is relevant here: sanitization is a process with documentation, not a single button press."
))
story.append(C(
    "Proposed label summary (illustration only, not a real device)",
    "<b>Condition:</b> Tier 2, minor wear, functional test passed 12 Dec 2026. "
    "<b>Battery:</b> 87% of rated capacity, discharge test, battery replaced. "
    "<b>Warranty:</b> 180 days, parts and labour, battery excluded after 90 days, seller honours in country of sale. "
    "<b>Data:</b> factory reset with encrypted storage, verified by tester on 12 Dec 2026; personal data not collected. "
    "<b>Tier:</b> 2 (independent verification). QR code resolves to the full record and dispute route."
))
story.append(PageBreak())

# =====================================================================
# 6. IMPLEMENTATION
# =====================================================================
story.append(Paragraph("6. Implementation, next steps, and limitations", h1x))
story.append(Paragraph("6.1 A phased path", h2x))
story.append(P(
    "The implementation path should be staged so that voluntary adoption can inform the binding rules. Phase 0 is definitional and technical: publish the four-fact schema, the cosmetic-tier definitions, the battery test-method categories, "
    "the warranty-language template, and the data-wipe attestation. Phase 1 is a measured pilot with one marketplace and one retail or repair channel in two markets, including a small-seller cohort. "
    "Phase 2 moves to regulator guidance and, where appropriate, a binding minimum schema for refurbished listings on marketplaces. "
    "Phase 3 adds verification, audit, and enforcement capacity, with review after a defined period."
))
story.append(Paragraph("Table 5. Indicative implementation roadmap", h3x))
rows5 = [
    ["Phase 0: define (0-6 months)", "Stakeholder workshop; publish schema, tier definitions, test-method categories, and label template; agree dispute and privacy rules.", "Regulator, platforms, industry association, consumer body", "Published standard and schema; named pilot partners."],
    ["Phase 1: pilot (6-18 months)", "Run Tier 1 and Tier 2 on a defined sample; track listing compliance, dispute rate, price dispersion, small-merchant take-up, and data-wipe incidents.", "Platforms, merchants, independent testers, regulator observer", "Pilot report with pre-agreed indicators; go/no-go recommendation."],
    ["Phase 2: adopt (18-36 months)", "Issue guidance; make the minimum schema binding for refurbished listings on participating marketplaces; require a public record link.", "Regulator; platforms; consumer authority", "Binding listing rule; enforcement guidance; complaint analytics."],
    ["Phase 3: verify (36 months onward)", "Accredit or register testers; audit a sample; review tier thresholds; publish annual compliance and dispute data.", "Accreditation body; regulator; independent auditor", "Audit findings; updated standard; public report."],
]
story.extend(TBL("Table 5. Indicative phased roadmap (dates are illustrative)",
    ["Phase", "Core actions", "Lead actors", "Output"],
    rows5, [34 * mm, 62 * mm, 38 * mm, 36 * mm], font=7.4))
story.append(Paragraph(
    "The dates are illustrative planning assumptions, not commitments. The pilot indicators should be fixed before data collection; otherwise the evaluation will be adjusted to fit the result.",
    caption))

story.append(Paragraph("6.2 Next steps for regulators", h2x))
story.append(B("<b>Publish a minimum data schema before mandating a form.</b> The schema should separate mandatory fields, optional detail, and evidence requirements, and should be versioned so that platforms can build to a stable interface."))
story.append(B("<b>Use guidance first, legislation second.</b> Guidance allows regulators to correct definitions after seeing real listings. A binding rule should follow pilot evidence on compliance cost and dispute effects."))
story.append(B("<b>Assign market-surveillance capacity.</b> A standard without sampling, complaint analysis, and testing capacity is a document. Regulators should identify which authority handles listings, warranties, and cross-border records, and how cases are shared."))
story.append(B("<b>Protect the informal channel.</b> A simple paper or SMS checklist, plus a QR code printed by a repair shop, can reach traders who do not sell on a platform. Any binding rule should include a low-tech route."))
story.append(B("<b>Set the enforcement trigger around material misdescription.</b> The priority is a listing that contradicts the record or omits a required fact, not the absence of a perfect record. Penalties should be proportionate and should support redress for the buyer."))

story.append(Paragraph("6.3 Next steps for platform compliance teams", h2x))
story.append(B("<b>Add the four facts to the listing schema and validate ranges.</b> Require battery percentage, test method, date, cosmetic tier, warranty duration and coverage, and data-wipe status before a refurbished listing can go live."))
story.append(B("<b>Separate declaration from verification in the user interface.</b> Show \"self-declared\" and \"independently verified\" visibly. Do not let a Tier 1 label look like a certification."))
story.append(B("<b>Build a dispute loop with the seller and the tester.</b> The platform should be able to retrieve the record, open a case, and route the claim to the party that made the warranty or testing representation."))
story.append(B("<b>Protect privacy by design.</b> Minimize the data in the public record, separate the device identifier from personal data, and define retention rules for test logs and seller records."))
story.append(B("<b>Publish compliance and dispute metrics.</b> Transparent metrics create pressure for accurate data and allow regulators and consumers to compare outcomes across markets."))

story.append(Paragraph("6.4 Limitations", h2x))
story.append(P(
    "This review is a desk study of publicly available sources. It does not include a primary survey of sellers, buyers, or platforms, and it does not estimate the cost of compliance. "
    "The comparative matrix is an interpretive coding of selected provisions, not a legal opinion or an enforcement study. "
    "The pilot design is a proposal; no pilot results are reported. The 80% battery threshold, the 90-day minimum warranty, and the three-tier cosmetic scale are recommendations, not existing law. "
    "The evidence base is strongest on statutory text and marketplace rules, and weaker on actual listing behaviour, dispute outcomes, and cross-border transaction volumes. "
    "Those gaps should be closed before the framework is made binding."
))
story.append(Paragraph("6.5 Conclusion", h2x))
story.append(P(
    "The problem is not a lack of concern about secondhand electronics. It is a lack of a common, inspectable description of what a buyer is getting. "
    "The jurisdictions reviewed have established that used and reconditioned goods must be disclosed, and at least one regulator has proposed a detailed list of required information. "
    "Marketplaces have created grade and warranty rules that work inside their catalogues. The missing piece is a lightweight, portable record that makes the four decisive facts comparable across sellers, platforms, and borders."
))
story.append(P(
    "Four Facts, Two Tiers offers that record without pretending that every device needs the same evidence. "
    "It gives small merchants a low-cost baseline, gives buyers a comparable summary, gives platforms a schema they can enforce, and gives regulators a basis for guidance and later rules. "
    "The next step is not another principles document. It is a measured pilot with fixed indicators, a small-seller cohort, and a clear review point."
))
story.append(PageBreak())

# =====================================================================
# SOURCES
# =====================================================================
story.append(Paragraph("Sources", h1x))
story.append(Paragraph(
    "All sources were accessed on 6 December 2026. URLs are given in full. The list is numbered to match the bracketed citations in the text.",
    small))
sources = [
    "ITU and UNITAR (2024). <i>The Global E-waste Monitor 2024</i>. Geneva: International Telecommunication Union. " + link("https://www.itu.int/en/ITU-D/Environment/Pages/Publications/The-Global-E-Waste-Monitor-2024.aspx"),
    "Mercado Libre (2026). \"Vender productos reacondicionados\" (Mexico help article). Buenos Aires: Mercado Libre. " + link("https://www.mercadolibre.com.mx/ayuda/productos_reacondicionados_4846"),
    "Mercado Libre (2026). \"Catálogo reacondicionados\" (developer documentation). Buenos Aires: Mercado Libre. " + link("https://developers.mercadolibre.com.ar/es_ar/catalogo-reacondicionados"),
    "Dhiman, D., Kuldeep, Jaiswal, K., Sail, K. S., and Wavhale, A. (2024). <i>Unlocking Access: The Role of Refurbished Mobile Phones in Digital Inclusion and Sustainable Development</i>. ITU Kaleidoscope 2024. Geneva: International Telecommunication Union. " + link("https://www.itu.int/en/ITU-T/academia/kaleidoscope/2024/Documents/S8.5Unlocking-Access-The-Role-of-Refurbished-Mobile-Phones-in-Digital-Inclusion-and-Sustainable-Development.pdf"),
    "Bamako Convention (1991). <i>Bamako Convention on the Ban of the Import into Africa and the Control of Transboundary Movement and Management of Hazardous Wastes within Africa</i>, Article 4(1). Abidjan: Bamako Convention Parties. " + link("https://basel.int/Portals/4/download.aspx?d=UNEP-CHW-LEG-PUB-BamakoConventionText.English.pdf"),
    "Brazil (1990). <i>Lei nº 8.078, de 11 de setembro de 1990</i> (Código de Defesa do Consumidor), arts. 18, 26, 31, and 70. Brasília: Planalto. " + link("https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm"),
    "Mexico (1992, as amended 2004). <i>Ley Federal de Protección al Consumidor</i>, art. 39. Mexico City: Cámara de Diputados. " + link("https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPC.pdf"),
    "Indonesia (1999). <i>Undang-Undang Nomor 8 Tahun 1999 tentang Perlindungan Konsumen</i>, arts. 4 and 8. Jakarta: Peraturan.go.id. " + link("https://www.peraturan.go.id/files/uu8-1999.pdf"),
    "Philippines (1992). <i>Republic Act No. 7394</i> (The Consumer Act of the Philippines), arts. 46 and 77. Manila: WIPO Lex. " + link("https://wipolex-res.wipo.int/edocs/lexdocs/laws/en/ph/ph060en.pdf"),
    "South Africa (2008). <i>Consumer Protection Act 68 of 2008</i>, ss. 25, 41, and 55. Pretoria: Parliament of South Africa. " + link("https://www.parliament.gov.za/storage/app/media/Acts/2008/Act_68_of_2008_Consumer_Protection_Act.pdf"),
    "Kenya (2012). <i>The Consumer Protection Act, No. 46 of 2012</i>, ss. 5 and 87. Nairobi: Kenya Law. " + link("https://new.kenyalaw.org/akn/ke/act/2012/46/eng@2022-12-31/source"),
    "Nigeria (2018). <i>Federal Competition and Consumer Protection Act 2018</i>, s. 117. Abuja: Federal Competition and Consumer Protection Commission. " + link("https://fccpc.gov.ng/wp-content/uploads/2022/07/FCCPA-2018.pdf"),
    "Nigeria (2026). <i>Federal Competition and Consumer Protection Commission (Consumer Protection) Regulations, 2026</i>, exposure draft, regulation 7. Abuja: FCCPC. " + link("https://fccpc.gov.ng/wp-content/uploads/2026/04/FCCP-Consumer-Protection-Regulations-Exposure-Draft-.pdf"),
    "European Commission (2023). <i>Commission Regulation (EU) 2023/1670</i> laying down ecodesign requirements for smartphones, mobile phones other than smartphones, cordless phones and slate tablets. Brussels: European Commission. " + link("https://eur-lex.europa.eu/eli/reg/2023/1670/oj/eng"),
    "European Parliament and Council (2023). <i>Regulation (EU) 2023/1542</i> concerning batteries and waste batteries. Brussels: European Parliament and Council. " + link("https://eur-lex.europa.eu/eli/reg/2023/1542/oj/eng"),
    "European Parliament and Council (2024). <i>Directive (EU) 2024/1799</i> on common rules promoting the repair of goods. Brussels: European Parliament and Council. " + link("https://eur-lex.europa.eu/eli/dir/2024/1799/oj/eng"),
    "National Institute of Standards and Technology (2025). <i>Guidelines for Media Sanitization</i>, NIST Special Publication 800-88 Rev. 2. Gaithersburg, MD: NIST. " + link("https://csrc.nist.gov/pubs/sp/800/88/r2/final"),
]
for i, s in enumerate(sources, 1):
    story.append(Paragraph("<b>[%d]</b>&nbsp; %s" % (i, s), ref_style))
story.append(Spacer(1, 4 * mm))
story.append(Paragraph(
    "Source note: the 2026 Nigerian instrument is an exposure draft, not enacted law. It is cited to show a direction of travel, not as a binding requirement. "
    "Marketplace rules are commercial terms, not legislation; they are cited to show industry practice and can change without notice.",
    tiny))
story.append(PageBreak())

# =====================================================================
# APPENDIX
# =====================================================================
story.append(Paragraph("Appendix A. Definitions and label template", h1x))
story.append(Paragraph("A.1 Definitions", h2x))
story.append(B("<b>Second-hand goods:</b> goods that have been previously supplied to a consumer or otherwise used, as distinct from new goods. The term is used here in the broad sense of the reviewed statutes."))
story.append(B("<b>Reconditioned / refurbished:</b> goods that have been cleaned, inspected, repaired, or parts-replaced before resale. The terms are not synonymous across sources; the brief treats them as overlapping categories and requires the seller to state what was done."))
story.append(B("<b>Cosmetic tier:</b> a three-level description of visible wear, from near-new (Tier 1) to noticeable wear (Tier 3). It is not a functional or safety rating."))
story.append(B("<b>State of health (SoH):</b> a measure of a rechargeable battery's ability to deliver performance compared with its initial condition, usually expressed as a percentage of rated capacity. Measurement method matters; device-reported values are not equivalent to a discharge test."))
story.append(B("<b>Sanitization:</b> the process of rendering data on a medium inaccessible to a given level of effort. NIST distinguishes clear, purge, and destroy; a factory reset is a consumer action and may correspond to a clear or cryptographic erase, but it should be described precisely."))
story.append(B("<b>Decadential period:</b> a Brazilian civil-law limitation period for complaining about apparent defects. It is not the same as a warranty, although it functions as a time limit for a quality claim."))
story.append(B("<b>Extended producer responsibility (EPR):</b> a policy approach under which producers take responsibility for the collection and recycling of their products. It is relevant to e-waste but is not a consumer labelling rule."))

story.append(Paragraph("A.2 Label template (illustrative)", h2x))
label_rows = [
    ["Device", "Make, model, storage, IMEI or internal device ID (last four digits public; full ID restricted)."],
    ["Condition", "Functional test result and date; cosmetic tier 1-3; photo references; inspection method."],
    ["Battery", "State of health as % of rated capacity; test method; date; original or replaced; replacement advice below 80%."],
    ["Warranty", "Duration; covered components; exclusions; who honours it; claim route; statutory rights preserved."],
    ["Data", "Sanitization method; verifier; date; reset before or after repair; distinction between reset and verified wipe; privacy notice."],
    ["Tier", "Tier 1 (declared and platform-validated) or Tier 2 (independently verified)."],
    ["Record", "QR code to the full public record; version and date; seller contact and dispute route."],
]
lt = Table([[Paragraph("<b>Field</b>", small), Paragraph("<b>Required content</b>", small)]] +
           [[Paragraph(a, small), Paragraph(b, small)] for a, b in label_rows],
          colWidths=[38 * mm, 132 * mm])
lt.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b9c4cc")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(lt)
story.append(Spacer(1, 4 * mm))
story.append(Paragraph(
    "The template is a design illustration. It does not create legal obligations, and it should be localized for language, currency, and consumer-law requirements.",
    caption))

story.append(Paragraph("Appendix B. Method and coding of the comparative matrix", h1x))
story.append(P(
    "The review used a structured desk review. The author identified consumer-protection provisions in seven jurisdictions that address used, second-hand, reconditioned, or grey-market goods, "
    "together with international standards and marketplace rules relevant to condition disclosure. Sources were selected for primary legal text where available, regulator or international-body guidance where legislation was silent, "
    "and platform documentation for commercial rules. The review was limited to publicly accessible English-language or translated sources available on 6 December 2026."
))
story.append(P(
    "Each jurisdiction was coded on six dimensions: status disclosure, accuracy disclosure, cosmetic grade, battery data, warranty, and data wiping. "
    "The codes are express (the cited text establishes the requirement), general (the text imposes a broader information or quality obligation that may reach the issue), or silent (the cited text does not establish the requirement). "
    "The coding is interpretive. A reader who disagrees about the scope of a provision may reasonably reach a different code, and the matrix should be treated as a structured summary rather than a legal opinion."
))
story.append(P(
    "The review did not conduct a primary market survey, trace listing-level data, or contact regulators, sellers, or platforms. "
    "It therefore cannot report the prevalence of particular grades, the share of transactions that use refurbished categories, or the effect of disclosure on price. "
    "Those are empirical questions for the pilot described in Section 6. The framework's value is that it makes those questions answerable with a common data schema."
))
story.append(Paragraph("Appendix C. Limitations of the evidence base", h2x))
story.append(B("<b>No independent evaluation located.</b> The review did not find a public pilot with published grading-accuracy, dispute, or price-outcome data for secondhand electronics in the three regions."))
story.append(B("<b>Marketplace rules change.</b> Commercial catalogue rules are cited as of the access date and may be revised. They are not stable legal requirements."))
story.append(B("<b>Battery measurement is not standardized.</b> Device-reported, charge-counter, and discharge-test values can differ. A percentage without a method is not a comparable figure."))
story.append(B("<b>Informal markets are underrepresented.</b> The sources are mostly formal statutes, platform documents, and international reports. Cash-based and person-to-trade activity is less visible."))
story.append(B("<b>Costs are not estimated.</b> The brief identifies the cost driver (independent verification) but does not cost the schema, the label, or the testing program."))


# ---------- document ----------
def footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor("#b9c4cc"))
    canv.setLineWidth(0.4)
    canv.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
    canv.setFont("Helvetica", 7.2)
    canv.setFillColor(GREY)
    canv.drawString(20 * mm, 10.5 * mm, "bountix_cmxbe14db00tqo30xqqc00kkx  |  Policy brief  |  Accessed 6 December 2026")
    canv.drawRightString(190 * mm, 10.5 * mm, "Page %d" % doc.page)
    canv.restoreState()


def cover_page(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#f7f4ee"))
    canv.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
    canv.restoreState()


doc = BaseDocTemplate(
    OUT, pagesize=A4,
    leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
    title="One Label, Four Facts: Policy brief on secondhand electronics labelling",
    author="Policy research desk",
    subject="Standardized labeling for secondhand e-commerce electronics in developing economies",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([
    PageTemplate(id="main", frames=[frame],
                 onPage=lambda c, d: (cover_page(c, d) if d.page == 1 else footer(c, d)))
])
doc.build(story)
print("built", OUT)