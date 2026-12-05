#!/usr/bin/python3
"""Build the Bountix research report PDF (bountix_cmx7r19cf03tnkc2pozxmeidg)."""

import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                               TableStyle, PageBreak)

OUT = "/root/.hermes/cache/scratch/bountix-reports/bountix_cmx7r19cf03tnkc2pozxmeidg.pdf"

NAVY = colors.HexColor("#14304f")
ACCENT = colors.HexColor("#1f6f8b")
LIGHT = colors.HexColor("#eef3f7")
RULE = colors.HexColor("#b9c6d0")

ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontName="Helvetica-Bold",
                   fontSize=15, leading=19, textColor=NAVY, spaceBefore=12, spaceAfter=5)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontName="Helvetica-Bold",
                   fontSize=11.5, leading=14, textColor=ACCENT, spaceBefore=9, spaceAfter=3)
BODY = ParagraphStyle("BODY", parent=ss["BodyText"], fontName="Helvetica",
                     fontSize=9.0, leading=11.8, alignment=4, spaceAfter=4)
BULLET = ParagraphStyle("BULLET", parent=BODY, leftIndent=11, bulletIndent=4, spaceAfter=2)
TITLE = ParagraphStyle("TITLE", parent=ss["Title"], fontName="Helvetica-Bold",
                      fontSize=21, leading=25, textColor=NAVY, spaceAfter=3)
SUBTITLE = ParagraphStyle("SUBTITLE", parent=ss["Normal"], fontName="Helvetica",
                         fontSize=11, leading=14, textColor=ACCENT, spaceAfter=7)
META = ParagraphStyle("META", parent=ss["Normal"], fontName="Helvetica",
                     fontSize=8.4, leading=11, textColor=colors.HexColor("#33414d"))
SMALL = ParagraphStyle("SMALL", parent=BODY, fontSize=8.0, leading=10.2)
CELL = ParagraphStyle("CELL", parent=ss["Normal"], fontName="Helvetica",
                     fontSize=7.0, leading=8.7)
CELLH = ParagraphStyle("CELLH", parent=CELL, fontName="Helvetica-Bold",
                      textColor=colors.white, fontSize=7.2)

story = []
words = []


def para(text, style=BODY):
    story.append(Paragraph(text, style))
    words.append(text)


def bullets(items, style=BULLET):
    for it in items:
        story.append(Paragraph(it, style, bulletText="\u2022"))
        words.append(it)


def h1(text):
    story.append(Paragraph(text, H1))
    words.append(text)


def h2(text):
    story.append(Paragraph(text, H2))
    words.append(text)


# ---------------------------------------------------------------- title / exec
story.append(Paragraph("Consumer Trust in User-Generated Reviews on Global E-Commerce Platforms", TITLE))
story.append(Paragraph("Trust drivers, regional variation, manipulation and platform countermeasures", SUBTITLE))
story.append(Paragraph(
    "Research report prepared for Bountix | Domain: market research and consumer-behaviour analysis | "
    "Evidence base: 13 named public sources, 2017-2026 | Status: final draft for review", META))
story.append(Spacer(1, 7))
story.append(Table([[""]], colWidths=[17.0 * cm], rowHeights=[1.6],
                  style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCENT)])))
story.append(Spacer(1, 5))

h1("1. Executive summary")
para(
    "Online reviews are a default form of consumer advice in e-commerce. In many categories the purchase "
    "decision is made before the customer speaks to a seller, using the volume, tone and perceived credibility "
    "of reviews written by strangers. Consumers do not treat reviews as one signal. They separate provenance "
    "(who wrote the review and whether it reflects a real purchase), content (how specific and useful the "
    "account is), consensus (whether reviews corroborate one another) and governance (whether the platform "
    "verifies, responds and appeals fairly). Trust is a property of the whole review system, not of the star "
    "rating alone."
)
para(
    "Verified purchase status is the most consistently documented cue. The Spiegel Research Center found that "
    "consumers were about 15 per cent more likely to buy when shown a verified review rather than an anonymous "
    "one, and that verified reviews averaged 4.34 stars against 3.89 (Spiegel Research Center, 2017). The "
    "effect is not uniform. Among 350 Generation Z Shopee users in Jakarta, ratings were the strongest "
    "predictor of purchase intention (beta 0.306), ahead of trust (0.274) and review content (0.213) "
    "(IConEnt, 2025). Which cue dominates depends on culture, platform and product type."
)
para(
    "Cross-cultural work shows that reliance on ratings is partly cultural. A US-India Amazon comparison found "
    "that the direct association of star ratings with perceived helpfulness was stronger in the US sample "
    "(0.272) than in India (0.086), although the authors stress that ratings also function as a status and "
    "trust cue in high power-distance settings (Springer, 2021). A cross-national analysis found that "
    "collectivism, femininity, uncertainty avoidance and indulgence were positively associated with reliance "
    "on ratings, while power distance tended to reduce it; Spain and Australia were the most rating-reliant "
    "and Germany and China the least (Electronic Commerce Research and Applications, 2019). The findings differ "
    "in what a rating signals, not in whether consumers use it."
)
para(
    "Regional evidence is thinner than e-commerce volumes suggest. A Latin American study of 8,292 public "
    "records across eight countries found trust the strongest predictor of sales, but the trust-sales "
    "relationship was statistically inconsistent across markets (arXiv, 2019). A Mexican survey of 380 shoppers "
    "found that review usefulness shaped trust and purchase intention, and that trust reduced perceived risk "
    "(Journal of International Consumer Marketing, 2020). In Egypt, 90 per cent of consumers sought reviews "
    "through social media to validate companies before buying, and 89 per cent cited data protection as the "
    "most important factor in trusting a company (PwC, 2024). Comparable evidence for much of Africa is scarce."
)
para(
    "Manipulation is well documented. Surveys of 36 agents and 38 reviewers identified eight evasion tactics "
    "and found that removal-based countermeasures could be evaded or simply out-produced, while targeting the "
    "communication channels used by review services showed more promise (ACM, 2023). AI generation lowers the "
    "cost of plausible text and erodes stylistic detection (arXiv, 2024). The US Federal Trade Commission's "
    "final rule, effective 21 October 2024, prohibits buying or selling fake and incentivised reviews, "
    "undisclosed insider reviews and certain review suppression, and authorises civil penalties (FTC, 2024)."
)
para(
    "Designers should therefore treat trust as built at the seams of the review system: badge definitions, "
    "verification evidence, response behaviour, appeals and disclosure of paid content. Regulators face a "
    "binding constraint in enforcement capacity, not in the existence of prohibitions."
)

story.append(PageBreak())

# ---------------------------------------------------------------- 2 introduction
h1("2. Introduction, scope and method")
para(
    "This report examines how consumers evaluate the credibility of user-generated reviews and ratings on "
    "international e-commerce platforms, and what that variation implies for design and regulation. It is a "
    "synthesis of published empirical studies and named regulatory and industry material. It collects no "
    "primary data and tests no platform. Every major claim carries a source, and any figure not directly "
    "reported by one is presented as an estimate or a design assumption."
)
para(
    "The analysis covers four clusters: Western markets (primary evidence from the United States and Germany), "
    "Latin America, South Asia, and the Middle East and Africa. The unit is the consumer-facing review system "
    "embedded in a marketplace or review platform, not business-to-business reputation systems."
)

# ---------------------------------------------------------------- 3 credibility stack
h1("3. The credibility stack: what consumers actually read")
para(
    "Consumers do not process a review as a single number or sentence. Four interpretive dimensions operate "
    "together: provenance, content, consensus and governance. They map onto design decisions platforms can "
    "make independently."
)
h2("3.1 Provenance")
para(
    "Provenance answers a narrow question: was this written by someone who had the experience? The verified-"
    "purchase badge is the clearest market mechanism for signalling it. The Spiegel Research Center analyzed "
    "57,000 anonymous and 65,000 verified reviews across about 13,500 products; verified reviews averaged "
    "4.34 stars against 3.89, contained more five-star ratings, and anonymous reviews more one-star ratings. "
    "Purchase likelihood rose 15 per cent when verified reviews were shown (Spiegel Research Center, 2017)."
)
para(
    "Two cautions follow. The badge certifies a transaction, not honesty or competence; a verified buyer can "
    "still mislead. And when platforms reward review-writing, the badge becomes one step in a commercial "
    "relationship rather than a neutral signal. The FTC rule responds by prohibiting compensation conditioned "
    "on review sentiment and by restricting undisclosed insider reviews (FTC, 2024). A verification system "
    "never audited for abuse slowly loses the credibility it was built to create."
)
h2("3.2 Content")
para(
    "Content is the differentiator in practice. Reviews that state what was bought, when, how it was used and "
    "how it failed beat generic praise, and specific informative negative reviews are equally informative. "
    "Reviews are treated as a primary pre-purchase signal, and credibility in them rather than volume alone drives purchase intention (EUDL, 2025). "
    "Work on fabricated content flags recurring markers: uniform positive or negative language, absent concrete "
    "detail, and generic descriptors (Lim et al., 2024). These are heuristics, not proofs, and they weaken as "
    "AI generation improves. Length is a weak proxy: a long review can be padded, a short specific one can be "
    "decisive. In Jakarta, detailed and informative reviews were judged more credible than general negative "
    "ones, and descriptive reviews helped shoppers more than numerical ratings alone (IConEnt, 2025)."
)
h2("3.3 Consensus and governance")
para(
    "Aggregate ratings compress information. An average score conceals whether ratings are concentrated or "
    "bimodal, whether recent reviews differ from older ones, and whether volume is genuine. The rating is not "
    "a universal object: its value depends on trust in the underlying reviewers and on norms about deferring "
    "to an aggregate. Helpfulness votes are a second-order crowd signal that campaigns can organise, and "
    "operatives manage accounts and style to look organic (ACM, 2023)."
)
para(
    "Governance is the least visible dimension. It covers purchase verification, dispute handling, seller "
    "responses, removal grounds and disclosure of paid or incentivised content. Response behaviour is widely "
    "assumed to matter - a seller that answers criticism transparently may repair damaged credibility - but "
    "the sources consulted contain limited direct measurement. This report treats it as a plausible design "
    "principle, not an established finding."
)

# ---------------------------------------------------------------- 4 drivers
h1("4. Evidence on the drivers of trust")
para(
    "The strongest result is field evidence rather than survey evidence. Spiegel Research Center linked review "
    "exposure to purchase behaviour over up to a year across three retailers. The 15 per cent difference in "
    "purchase likelihood between verified and anonymous reviews, plus the rating gap, supports the claim that "
    "provenance affects what consumers will buy, not only what they say they prefer (Spiegel Research Center, "
    "2017). The study observes platform data and self-reported exposure; it cannot isolate the badge from "
    "other differences between the two reviewer types."
)
para(
    "Survey evidence suggests ratings can dominate. Among 350 Generation Z Shopee users in Greater Jakarta, "
    "online ratings had the largest effect on purchase intention (beta 0.306, t = 4.795), followed by trust "
    "(0.274) and content (0.213), all significant at p < 0.001, with gender examined as a moderator "
    "(IConEnt, 2025). These coefficients come from one platform, cohort and category mix: not universal "
    "weights, but they correct the assumption that text always beats numbers and fit mobile-first shopping."
)
para(
    "Cross-cultural studies complicate any single weighting. Comparing Amazon reviews in the United States and "
    "Germany, one study found information quality more helpful for consumers in an individualistic, "
    "low-uncertainty-avoidance culture, whereas source credibility was valued more where uncertainty "
    "avoidance is higher (Decision Support Systems, 2023). The same review can persuade for different reasons. "
    "A cross-national analysis found collectivism, femininity, uncertainty avoidance and indulgence positively "
    "associated with reliance on ratings, while power distance tended to reduce it; Spain and Australia relied "
    "most, Germany and China least. No single cultural value had a significant univariate effect - only the "
    "multivariate model explained the variation (Electronic Commerce Research and Applications, 2019)."
)

# ---------------------------------------------------------------- 5 regions
h1("5. Trust dynamics by region")
para(
    "The clusters are analytical units, not homogeneous markets. Platform, category and income matter as much "
    "as geography. The table in Section 5.5 summarises the evidence; the subsections give the reasoning."
)

h2("5.1 Western markets")
para(
    "Western markets have the deepest but most uneven evidence. The Spiegel studies are US-centred and concern "
    "mass-market categories. The US-Germany comparison shows the same content persuading through different "
    "mechanisms: information quality for individualistic, low-uncertainty-avoidance consumers, source "
    "credibility where uncertainty avoidance is higher (Decision Support Systems, 2023). The cross-national "
    "study found the highest rating reliance in Spain and Australia and the lowest in Germany and China "
    "(Electronic Commerce Research and Applications, 2019) - a caution against treating \"Western markets\" "
    "as one behavioural type."
)
para(
    "Three implications follow. Verification should be explained, not merely displayed; a badge whose criteria "
    "are unknown carries little information. Source credibility signals matter in some segments more than the "
    "aggregate score. And enforcement is visible: the FTC's 2024 rule gives regulators a penalty-based tool "
    "against buying and selling fake and incentivised reviews, changing the risk calculation for review "
    "services even if it does not change consumer behaviour directly (FTC, 2024)."
)

h2("5.2 Latin America")
para(
    "Latin America is interesting because both platform and market are regional. A study using public records "
    "from the leading Latin American marketplace, which operates in 18 countries, analyzed 8,292 records. "
    "Trust in vendors' reputation was the strongest predictor of sales, followed by purchase intention and "
    "price, but the trust-sales relationship was statistically inconsistent across the eight countries with "
    "the highest trust indexes: Argentina, Brazil, Chile, Colombia, Ecuador, Mexico, Uruguay and Venezuela "
    "(arXiv, 2019). Trust is not a uniform regional multiplier; the same platform, and often the same seller, "
    "can function differently depending on national market structure and consumer base."
)
para(
    "Mexican survey evidence complements this. Among 380 online shoppers in Mexico City, perceived usefulness "
    "of reviews influenced trust and purchase intention, trust was inversely related to perceived risk, and "
    "trust positively influenced purchase intention (Journal of International Consumer Marketing, 2020). "
    "Together the studies support a two-level model: reviews shape trust in a transaction, while trust in the "
    "platform and seller shapes the transaction's value. The evidence base is thin relative to the region's "
    "scale, and much commentary is industry-sourced."
)

h2("5.3 South Asia")
para(
    "South Asia offers the clearest evidence that ratings can outweigh text in a specific context. Among 350 "
    "Generation Z Shopee users in Jakarta, ratings were the strongest predictor of purchase intention "
    "(beta 0.306), with trust and content behind it (IConEnt, 2025). The same study found descriptive reviews "
    "more useful than numerical ratings alone, resolving the tension into sequence: the score directs "
    "attention, the content supplies justification."
)
para(
    "The Amazon India-US comparison suggests status and group endorsement matter for Indian users, while the "
    "direct star-rating effect on helpfulness was smaller than in the US (Springer, 2021). This fits the "
    "broader finding that power distance tends to reduce reliance on ratings while collectivism increases it "
    "(Electronic Commerce Research and Applications, 2019). Category matters too: ratings are a coarse signal "
    "for low-cost, high-volume goods and weak for high-involvement purchases where returns and usage context "
    "dominate."
)

h2("5.4 Middle East and Africa")
para(
    "Middle East evidence is survey-based and recent. PwC's survey of 320 Egyptian consumers found that over "
    "80 per cent of consumers in Saudi Arabia and the UAE, and 90 per cent in Egypt, actively seek reviews to "
    "validate companies before purchasing via social media; 89 per cent of Egyptian respondents cited data "
    "protection as the most crucial factor in trusting a company, and 46 per cent shopped weekly on mobile, "
    "above the global figure of 34 per cent (PwC, 2024). Two conclusions follow. Review discovery is socially "
    "mediated through networks rather than confined to a marketplace widget, so verification and moderation "
    "effort belongs there too. And trust is conditional on data handling and institutional legitimacy, not "
    "only on product reviews."
)
para(
    "Africa is the weakest part of the evidence base. The brief requires coverage, and the coverage here is "
    "explicit about the limit: the sources contain few peer-reviewed, methodologically comparable studies of "
    "review credibility in African markets, and much regional discussion derives from platform or agency "
    "reports. This is a substantive gap, not a null finding. Any claim of a uniform \"African\" review culture "
    "would be unsupported; regional designers should treat payment trust, dispute resolution and seller "
    "verification as likely dominant variables until local evidence exists."
)

# ---------------------------------------------------------------- table
h2("5.5 Comparative table: trust drivers by region")
table_data = [
    [Paragraph("Region", CELLH), Paragraph("Evidence base (sample, source)", CELLH),
     Paragraph("Cues consumers weight most", CELLH), Paragraph("Trust risks and platform responses", CELLH)],
    [Paragraph("Western markets", CELL),
     Paragraph("57,000 anonymous and 65,000 verified reviews across about 13,500 products (Spiegel Research Center, 2017); Amazon US and Germany reviews (Decision Support Systems, 2023); cross-national cultural study (Electronic Commerce Research and Applications, 2019).", CELL),
     Paragraph("Verified-buyer status and star ratings; information quality in individualistic, low-uncertainty-avoidance settings; source credibility where uncertainty avoidance is higher. Spain and Australia most rating-reliant, Germany and China least.", CELL),
     Paragraph("Incentivised and AI-generated reviews; detection can be evaded by managing accounts and style. FTC 2024 bans buying and selling fake and sentiment-conditioned reviews with civil penalties.", CELL)],
    [Paragraph("Latin America", CELL),
     Paragraph("8,292 public records across eight countries (arXiv, 2019); 380 shoppers in Mexico City (Journal of International Consumer Marketing, 2020).", CELL),
     Paragraph("Review usefulness shapes trust and purchase intention; trust lowers perceived risk; trust is the strongest sales predictor but the trust-sales link varies by country.", CELL),
     Paragraph("Price and description also drive decisions; limited independent research; trust depends on platform and seller reputation, not only review text.", CELL)],
    [Paragraph("South Asia", CELL),
     Paragraph("350 Generation Z Shopee users in Jakarta (IConEnt, 2025); Amazon India and US reviews (Springer, 2021).", CELL),
     Paragraph("Ratings are the strongest predictor of purchase intention in Jakarta; star ratings function as status and group-endorsement cues; the direct star effect on helpfulness was smaller in India than the US.", CELL),
     Paragraph("Incentivised review services and evasion of platform detection; text and score can conflict, so response behaviour and content quality matter for repair.", CELL)],
    [Paragraph("Middle East and Africa", CELL),
     Paragraph("320 Egyptian consumers (PwC, 2024); evidence for Africa is sparse in the sources consulted.", CELL),
     Paragraph("90 per cent of Egyptians and over 80 per cent of respondents in Saudi Arabia and the UAE seek reviews via social media; 89 per cent prioritise data protection; mobile shopping is frequent.", CELL),
     Paragraph("Fraud risk, weak redress and opaque pricing are reported concerns; review discovery is social-media mediated; regional claims should be treated as directional without local data.", CELL)],
]
tbl = Table(table_data, colWidths=[2.5 * cm, 4.5 * cm, 5.0 * cm, 5.0 * cm], repeatRows=1)
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
story.append(tbl)
story.append(Spacer(1, 3))
para("Table 1. Trust drivers, risks and platform responses by region. Sources as cited in each cell.", SMALL)

# ---------------------------------------------------------------- 6 manipulation
h1("6. Manipulative practices and countermeasures")
h2("6.1 Incentivised review services")
para(
    "The most detailed recent evidence comes from an HCI study of underground incentivised review services. "
    "The authors surveyed 36 agents and 38 reviewers and found recruitment, execution and reporting mechanisms "
    "used to scale operations while resisting takedowns, including AI tools such as ChatGPT. Eight evasion "
    "tactics were identified, including manipulating account activity, writing negative reviews for genuine "
    "products and modifying review style. An audit of a major platform's removal-based countermeasures found "
    "that services could evade detection or keep adding reviews after removals. Targeting the communication "
    "channels used by these services showed more promise, as did collaboration with legal and policy measures; "
    "agents adapted by moving to private messaging and vetting members more carefully (ACM, 2023)."
)
h2("6.2 AI-fabricated content")
para(
    "Generative tools lower the cost of producing review-like text at scale and can blend fabricated content "
    "into existing reviews so stylistic cues disappear. A 2024 framework argues that detection must combine "
    "linguistic, behavioural and network signals, and that current filters allow significant volumes of "
    "disinformative content through. It notes that major platforms reported manually blocking millions of "
    "reviews in 2022, which shows scale but not detection precision (arXiv, 2024). Review volume and fluent "
    "prose are weaker authenticity signals than a decade ago."
)
story.append(PageBreak())
h2("6.3 What platforms and regulators have done")
para(
    "The literature groups countermeasures into detection, control and transparency. Detection uses textual, "
    "psychological and social cues; control includes removing fraudulent reviews, penalising violators and "
    "working with legislators; transparency means disclosing sponsored or paid content and how reviews are "
    "verified (Lim et al., 2024). Platforms are also part of the problem, because absent verification and "
    "recommendation design enable spread (Lim et al., 2024)."
)
para(
    "Regulation has moved from guidance to prohibition with penalties. The FTC rule prohibits fake or false "
    "reviews and testimonials, including AI-generated ones; buying positive or negative reviews; insider "
    "reviews without clear disclosure; company-controlled review sites that misrepresent independence; review "
    "suppression through unfounded threats or false claims; and selling or buying fake social media "
    "indicators. It took effect on 21 October 2024 and authorises civil penalties for knowing violations, "
    "which matters because earlier enforcement was case-by-case (FTC, 2024). Transparency requirements "
    "elsewhere similarly push platforms to state how reviews are monitored and verified, though evidence that "
    "this changes consumer behaviour is still limited."
)

# ---------------------------------------------------------------- 7 designers
h1("7. Implications for platform designers")
bullets([
    "Make verification legible. State what a verified badge proves and does not, and show purchase date and "
    "context. An unexplained badge is a label; an explained one is a signal.",
    "Show distributions, not only means. Display rating spread, recency and volume, and flag bimodal patterns "
    "or abrupt shifts. A single average hides the information consumers need.",
    "Design for specificity. Prompt for what was bought, when, how long used, and what worked or failed. "
    "Specificity is both a credibility cue and a detection cue, because generic text is easier to fabricate.",
    "Treat reviewer history as a signal, not a score. Account age, moderation standing and purchase history "
    "can inform, but volume-only weighting rewards inflation and penalises legitimate reviewers in new markets.",
    "Use structured response channels. Let sellers reply with an outcome, publish response rates and separate "
    "factual corrections from defensive arguments. Instrument this before scaling it.",
    "Label incentives and paid content explicitly. Disclosure should appear before the review is read, not in "
    "a policy page, and should cover affiliate and ambassador programmes as well as direct payments.",
    "Build appeal and correction paths. Provide a clear route to contest removal or a fraudulent review, and "
    "publish aggregate takedown and appeal statistics. Enforcement transparency is itself a trust cue.",
])

# ---------------------------------------------------------------- 8 regulators
h1("8. Implications for regulators")
para(
    "The evidence supports four priorities. First, prohibit the market for fake and incentivised reviews, "
    "including AI-generated content and sentiment-conditioned incentives, with penalty authority so deterrence "
    "does not depend on individual cases (FTC, 2024). Second, define conduct precisely enough for global "
    "platforms to apply one rule: reviews written without experience, purchased reviews, undisclosed insider "
    "reviews and review suppression are clear targets."
)
para(
    "Third, require transparency about verification and remediation. If platforms must state how reviews are "
    "verified, monitored and removed, consumers can calibrate trust and researchers can study the system. "
    "Fourth, provide data access and safe harbour for researchers and auditors. Independent audits are rare "
    "because review data is proprietary; without access, the field relies on disclosures that may not be "
    "comparable across jurisdictions."
)
para(
    "Regulators should also consider consumer redress. A platform can remove a fraudulent review, but the "
    "consumer who acted on it may need a refund or return right. Enforcement that only removes content "
    "addresses supply and leaves the demand side - the purchase - unreviewed. Cross-border coordination "
    "matters because the same service operates across jurisdictions, and inconsistent penalties create "
    "arbitrage. Rule effectiveness should be judged from published enforcement data; a prohibition is not "
    "evidence that it works."
)

# ---------------------------------------------------------------- 9 limitations
story.append(PageBreak())
h1("9. Limitations and evidence gaps")
para(
    "This is a secondary synthesis, not an original study. Sources use different constructs, scales and "
    "populations, so coefficients should not be compared across papers; a beta of 0.306 in one survey is not "
    "the same quantity as a 15 per cent behavioural difference in another. Several studies rely on "
    "self-reported surveys, vulnerable to social desirability and recall error, while others rely on platform "
    "records the researcher does not control. Publication and platform-access bias are likely: platforms that "
    "disclose data may differ systematically from those that do not. Geographic balance is uneven - Western "
    "markets and South Asia have peer-reviewed studies, Latin America one large data study and one country "
    "survey, the Middle East recent survey work, Africa little comparable evidence - and the time span is "
    "uneven. These limits support directional conclusions, not precise effect sizes for any single market."
)

# ---------------------------------------------------------------- 10 conclusion
h1("10. Conclusion")
para(
    "Consumers trust reviews when they believe the reviewer had the experience, that the account is specific, "
    "that other reviews corroborate it, and that the platform governs the system fairly. Verified purchase "
    "status is the most reliable single mechanism for establishing the first condition, and it has a measurable "
    "commercial effect. Ratings and content both matter, but their relative weight shifts with culture, "
    "platform and category, so one global review standard is unlikely to be optimal. Manipulation is organised, "
    "adaptive and increasingly automated, and purely reactive removal has proved insufficient. The defensible "
    "response combines transparent verification, specificity-seeking design, appealable governance, disclosure "
    "of incentives, and enforcement backed by data. Regulators should make prohibitions enforceable and "
    "measurable; designers should treat trust as an output of system design, not a property of individual "
    "reviews."
)

# ---------------------------------------------------------------- bibliography
story.append(PageBreak())
h1("Bibliography")
refs = [
    "ACM. (2023). Understanding Underground Incentivized Review Services. ACM Digital Library. "
    "https://dl.acm.org/doi/full/10.1145/3613904.3642342",
    "Decision Support Systems. (2023). Trust antecedents in online reviews across national cultures. "
    "https://doi.org/10.1016/j.dss.2023.113998",
    "Electronic Commerce Research and Applications. (2019). Does national culture explain consumers' reliance "
    "on online reviews? Cross-cultural variations in the effect of online review ratings on consumer choice. "
    "https://doi.org/10.1016/j.elerap.2019.100878",
    "EUDL / EAI. (2025). The Influence of Online Customer Reviews and Ratings on Consumer Purchase Decisions: "
    "Trust and Credibility Perspectives. "
    "https://eudl.eu/doi/10.4108/eai.28-4-2025.2358091",
    "Federal Trade Commission. (2024, August 14). Federal Trade Commission Announces Final Rule Banning Fake "
    "Reviews and Testimonials; 16 CFR Part 465, effective 21 October 2024. "
    "https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials",
    "IConEnt. (2025). Trust, Online Reviews, and Ratings as Drivers of Purchase Intention: Evidence from "
    "Generation Z Shopee Users in Greater Jakarta. "
    "https://ojs.uph.edu/index.php/IConEnt/article/download/10644/5436",
    "Lim, W. M., Agarwal, R., Mishra, A., and Mehrotra, A. (2024). The Rise of Fake Reviews: Toward a "
    "Marketing-Oriented Framework for Understanding Fake Reviews. SAGE. "
    "https://journals.sagepub.com/doi/full/10.1177/14413582241283505",
    "PwC. (2024). Voice of the Consumer 2024 survey: Egypt findings. PwC Middle East. "
    "https://www.pwc.com/m1/en/publications/voice-of-the-consumer-2024-survey-egypt-findings.html",
    "arXiv. (2019). The Consistency of Trust-Sales Relationship in Latin American E-Commerce. "
    "arXiv:1911.01280. https://arxiv.org/abs/1911.01280",
    "arXiv. (2024). Safeguarding Marketing Research: The Generation, Identification, and Mitigation of "
    "AI-Fabricated Disinformation. arXiv:2403.14706. https://arxiv.org/html/2403.14706",
    "Journal of International Consumer Marketing. (2020). The Impact of Perceived Usefulness of Online "
    "Reviews, Trust and Perceived Risk on Online Purchase Intention in Emerging Markets: A Mexican Perspective. "
    "32(4). https://doi.org/10.1080/08961530.2020.1712293",
    "Springer. (2021). Your reviews or mine? Exploring the determinants of \"perceived helpfulness\" of "
    "online reviews: a cross-cultural study. https://doi.org/10.1007/s12525-020-00452-1",
    "Spiegel Research Center. (2017). How Online Reviews Influence Sales: Evidence of the Power of Online "
    "Reviews to Shape Customer Behavior. Northwestern University, with PowerReviews. "
    "https://spiegel.medill.northwestern.edu/wp-content/uploads/sites/2/2021/04/Spiegel_Online-Review_eBook_Jun2017_FINAL.pdf",
]
for i, r in enumerate(refs, 1):
    para(f"{i}. {r}", SMALL)


def footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 7.5)
    canv.setFillColor(colors.HexColor("#55606b"))
    canv.drawString(2.0 * cm, 1.25 * cm, "Bountix research report | cmx7r19cf03tnkc2pozxmeidg")
    canv.drawRightString(19.0 * cm, 1.25 * cm, f"Page {doc.page}")
    canv.restoreState()


doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2.0 * cm, rightMargin=2.0 * cm,
                       topMargin=1.9 * cm, bottomMargin=1.9 * cm,
                       title="Consumer Trust in User-Generated Reviews on Global E-Commerce Platforms",
                       author="Research report")
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader
reader = PdfReader(OUT)
pages = [p.extract_text() or "" for p in reader.pages]
full = "\n".join(pages)
pwords = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-\./]*", full))
print("pdf pages:", len(pages))
print("extracted words (pypdf):", pwords)
print("inline word count:", sum(len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-\./]*", w)) for w in words))
print("sources:", len(refs))
print("page1 tail:", pages[0][-160:].replace("\n", " "))
print("page2 head:", pages[1][:160].replace("\n", " "))
print("pdf:", OUT)