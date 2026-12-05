"""Chapters 7-8, annex and bibliography."""
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

from build_cmx886evv047rkc2pdywkyj0j import E
from refs_cmx886evv047rkc2pdywkyj0j import REFS


def ch7(e):
    e.h1("7. Documented portfolio cases", pb=False)
    e.p("The claims are easier to test when attached to a portfolio rather than to a pathway in the "
        "abstract. This section presents three cases: one documented individual case study and two "
        "composite portfolios built from published market evidence. The purpose is to show how "
        "pathways combine in practice, not to present a success template.")
    e.h2("7.1 Case one: a long-form video creator who built beyond the platform")
    e.p("The published case study of Cassey Ho and Blogilates, included in Google's 2024 report on "
        "the YouTube Partner Program, documents a multi-year build in which a fitness creator used "
        "long-form video to grow an audience and eventually transition the activity into a full-time "
        "business. The case is useful because it shows the sequence rather than the outcome: content "
        "produced consistently, an audience that returned, and a business model that extended beyond "
        "the video itself. The case study provides no complete revenue breakdown and this report "
        "invents none. It supports a qualitative claim: a creator with a repeatable format and a "
        "clear audience can convert distribution into a broader practice by building a direct "
        "relationship and a second offer. The transition was cumulative, which is why the report "
        "treats diversification as a sequence rather than a switch.")
    e.h2("7.2 Case two: the podcast network as a multi-pathway portfolio")
    e.p("The podcast market provides a documented example of a portfolio in which advertising, "
        "membership and live or event activity coexist. Patreon's podcast network generated about "
        "$350 million in 2023, $472 million in 2024 and more than $629 million in 2025, with growth "
        "of about 35% and then about 33%, and with roughly 47,000 podcasters and 7.6 million paid "
        "podcast memberships. Those figures describe the membership layer of a wider audio economy; "
        "they do not show the advertising or event revenue of the same producers. The portfolio logic "
        "is nevertheless visible: a podcast can carry sponsorship, premium feeds and live recordings, "
        "and the membership layer provides a recurring base that is less dependent on a single "
        "sponsor. For a creator, the case is a reminder that the same audience can support multiple "
        "offers if the value is differentiated, and that the recurring layer is what makes the "
        "portfolio resilient when a sponsor budget changes.")
    e.h2("7.3 Case three: the professional-knowledge writer's portfolio")
    e.p("The professional-knowledge market is illustrated by the subscription-newsletter economy. "
        "Substack reports about 50,000 publications and 5 million paid subscriptions, with independent "
        "estimates of about $45 million in annual recurring revenue by mid-2025, about $37 million "
        "for 2024 and about $30 million for 2023, on a platform take of roughly 10%. A writer in "
        "this market often combines a newsletter with consulting, a course, speaking and licensing "
        "of research or methods. The newsletter provides reach and a recurring relationship; the "
        "services provide high-margin cash and credibility; the course productises the repeatable "
        "part. The constraint is time and proof: competence must be demonstrated before advice is "
        "sold, and services must be scoped so they do not crowd out the product. The case is "
        "composite, but it matches the professional-knowledge cell in Table 5.")


def ch8(e):
    e.h1("8. Conclusions and recommendations", pb=False)
    e.h2("8.1 What the evidence supports")
    e.p("Seven conclusions follow from the analysis. First, the creator economy is large but not one "
        "market; estimates differ by definition, and a credible statement must say what is counted. "
        "Second, earnings are highly concentrated, with a small head and a large tail; the median "
        "creator is a modest or supplementary earner, and the top of the distribution is real but "
        "not representative. Third, no pathway dominates on stability, margin and accessibility "
        "simultaneously; the highest-scoring pathway in the rubric is education and professional "
        "services, followed by membership, but the ordering is a structured judgement, not a law of "
        "the market. Fourth, platform revenue sharing is a distribution mechanism with a "
        "platform-set rate; it is valuable for discovery and can be meaningful at scale, but it is "
        "a weak foundation for a multi-year working life. Fifth, scale changes the answer: micro "
        "producers should optimise for access and recurring relationships, mid producers for "
        "productised offers and pre-sold demand, and macro producers for owned assets and "
        "multi-territory contracting. Sixth, the main risks are concentration, churn, payment "
        "failure, rights gaps and platform-policy change, and each has a monitoring indicator and a "
        "general mitigation. Seventh, compliance and operations are part of the economics, not "
        "separate from them; churn, tax and fulfilment determine net income as much as gross revenue.")
    e.p("The report does not conclude that platform revenue is bad. It concludes that it is insufficient "
        "on its own for most producers who want predictability, and that the correct response is to "
        "build an owned relationship and a diversified base while continuing to use platforms for "
        "discovery. That is a portfolio conclusion, not a platform boycott, and it is consistent with "
        "the evidence that platform scale is real and growing.")

    e.h2("8.2 Recommendations for producers")
    e.numbered([
        "Start with the audience you have. Identify the 100-1,000 people who already pay, recommend or ask for more, and build a direct contact list before adding a new platform.",
        "Choose one recurring line. Membership, a subscription or a retainer provides a baseline that project work cannot.",
        "Price the outcome, not the impression. For services and products, link the fee to the value delivered and the cost to deliver, not to views alone.",
        "Use pre-selling to test physical goods. A pre-order converts demand into evidence and cash before inventory, while accepting the base rate that a substantial share of projects fail to fund.",
        "Protect the rights. Document ownership, scope and term before licensing or merchandise; a rights gap can turn a good deal into a dispute.",
        "Build retention operations. Billing, retries, pause options and onboarding are revenue infrastructure, especially where involuntary churn is high.",
        "Keep a cash buffer and a cash-cycle plan. Project and live revenue arrives late and in lumps; recurring revenue arrives on time and in small increments.",
    ])

    e.h2("8.3 Recommendations for mentors, educators and researchers")
    e.p("Mentors and educators should teach the sequence and the fixed-cost logic: own the relationship, "
        "productise the repeatable part, then invest in the asset. They should also teach the "
        "measurement discipline: define the denominator, label estimates, and avoid comparing a "
        "market-size figure with a creator-income figure. Researchers should report scale and vertical "
        "separately, use consistent definitions across surveys, and seek creator-level microdata to "
        "replace rubric judgements with measured volatility. A useful next study would follow a cohort "
        "of creators over several years, recording revenue by pathway, costs, churn and platform "
        "terms, which would allow the rubric in this report to be calibrated against observed outcomes.")

    e.h2("8.4 Limitations and next steps")
    e.p("The limitations are those stated in Sections 1.5, 5.4 and Annex A: an evidence base "
        "concentrated in the US, UK and EU, private-company figures that are often estimates, a "
        "single-rater rubric, and a fast-changing market. Next steps are concrete: refresh the IAB "
        "and Patreon figures, add a second-rater check, and seek creator-level data for a "
        "longitudinal study. None would change the broad conclusions, but each would sharpen them.")


def annex(e):
    e.h1("Annex A. Methodology and data notes", pb=False)
    e.h2("A.1 Source hierarchy and evidence tests")
    e.p("Sources were selected in four tiers: primary disclosures and official statistics; industry "
        "measurement by established research organisations, with sample size and date stated; "
        "independent estimates and trackers that disclose method and uncertainty; and academic and "
        "grey literature used for mechanism and contestation. Each source was checked for existence, "
        "relevance and date. Figures were not used unless scope, year and denominator were stated, "
        "conflicting sources are both reported, and estimates are labelled as estimates.")
    e.h2("A.2 Rubric, weights and sensitivity")
    e.p("The rubric rates six pathways on stability, margin and accessibility using the anchors in "
        "Table 6. The base weights are 45%, 30% and 25%; the equal-weight scenario uses 33.3% each; "
        "the margin-heavy scenario uses 30%, 50% and 20%; the stability-heavy scenario uses 60%, "
        "20% and 20%. The ranking is invariant across the four scenarios. The ratings are ordinal "
        "judgement scores, not interval measurements; the composite is a weighted sum for "
        "transparency, not a cardinal utility. The sensitivity analysis tests the weights, not the "
        "ratings. A second-rater check would be the natural robustness test.")
    e.h2("A.3 Segment definitions")
    e.p("The four verticals are education, entertainment, niche hobby and professional knowledge. "
        "The tiers are micro (producer-led, small concentrated audience, no dedicated fulfilment or "
        "legal function), mid (repeatable offer, some contractor capacity, demand evidence, ability "
        "to absorb fixed costs) and macro (multiple lines, owned or licensed assets, production and "
        "administrative capacity). The 12 cells are archetypes, not categories; producers combine them.")
    e.h2("A.4 Data limitations")
    e.p("Platform data are company-reported and may exclude or reclassify revenue. Survey data are "
        "self-reported, often non-probability samples and often not representative. Private-company "
        "revenue estimates are modelled and can differ across publishers. Currency and tax treatment "
        "affect comparability. The report does not claim statistical significance for differences "
        "between survey groups, and it does not impute missing values. Where a figure is an estimate "
        "or a projection, that is stated. The analysis is a 2026 snapshot of a 2021-2026 evidence window; "
        "it should be refreshed before use in a current decision.")


def bibliography(e):
    e.h1("Bibliography", pb=False)
    e.p("The bibliography contains 45 references, all publicly available or publicly reported, "
        "listed alphabetically by author or organisation.")
    for author, year, title, publisher, note in REFS:
        e.f.append(Paragraph(
            f"<b>{author}</b> ({year}). <i>{title}</i>. {publisher}.",
            ParagraphStyle("ref", fontName="Helvetica", fontSize=7.4, leading=9.4,
                          alignment=0, spaceAfter=3.2, leftIndent=10, firstLineIndent=-10)))