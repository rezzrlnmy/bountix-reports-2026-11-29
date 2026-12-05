"""Front matter, executive summary, contents, introduction and method."""

from reportlab.platypus import PageBreak, Spacer
from rep_lib import (B, CAP, H1, H2, P, SRC, STYLES, callout)

story = []

# ------------------------------------------------------------------ title page
story += [
    Spacer(1, 34 * 2.834),
    P("RESEARCH REPORT", "kicker"),
    P("Carbon Labelling and Consumer Purchasing Behaviour: A Global Synthesis of Format, Field Evidence and Policy", "title"),
    P("Evidence on whether carbon labels change what people buy, how much they will pay, and what policy and retail decisions follow", "subtitle"),
    Spacer(1, 12 * 2.834),
]

title_tbl = [
    ["Prepared for", "Bountix research order cmx83vxgg044ykc2pj1wz4ed8"],
    ["Deliverable", "Cited research report, 6,000-8,000 words, 25 or more sources, original synthesis table"],
    ["Publication date", "December 2026"],
    ["Scope", "Europe, North America, Oceania and selected Asian markets; evidence published 2016-2026"],
    ["Evidence base", "26 sources: peer-reviewed experiments, field trials, reviews, meta-analysis, official guidance and legislation"],
    ["Method", "Structured review; source extraction; original cross-study synthesis; no new primary data collection"],
]
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
t = Table(title_tbl, colWidths=[42 * mm, 132 * mm])
t.setStyle(TableStyle([
    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
    ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
    ("FONTSIZE", (0, 0), (-1, -1), 8.6),
    ("LEADING", (0, 0), (-1, -1), 11.5),
    ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#12324f")),
    ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#c9d4d9")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story += [t, Spacer(1, 14 * 2.834)]

story += [
    P("<b>Note on evidence.</b> Every figure in this report is attributed to a named source and year in the text or in a source column. Where a study reports a range, a confidence interval or an accepted premium that is not the same construct as the headline number, the report says so. Estimates are labelled as estimates. No citation, URL, price or sample size has been invented; sources not independently verifiable at the publisher, preprint or government record level were excluded rather than used.", "body"),
    Spacer(1, 6 * 2.834),

]
story.append(PageBreak())

# ------------------------------------------------------------------ contents
story += [
    P("Contents", "h1"),
    P("Executive summary. Why this question is policy relevant, what the evidence base shows, and the seven conclusions that follow.", "toc"),
    P("1. Introduction and scope. The policy shift, the definitional problem, and what this report does and does not answer.", "toc"),
    P("2. Methodology and evidence base. Inclusion rules, study designs, coding conventions and the limits of cross-study comparison.", "toc"),
    P("3. The label landscape. Formats, metrics, schemes and the governance rules that now constrain what a label may say.", "toc"),
    P("4. Evidence on purchase behaviour and willingness to pay. Stated and revealed effects, field trials, online groceries and the WTP meta-analysis.", "toc"),
    P("5. Design effects. Binary versus graded labels, absolute versus relative metrics, and the role of context and framing.", "toc"),
    P("6. Product categories and emissions intensity. Why the same label produces different effects in different baskets.", "toc"),
    P("7. Regional evidence. Europe, North America, Oceania and Asia, with policy context and market maturity.", "toc"),
    P("8. Trust, salience and the intention-behaviour gap. Credibility, clutter and the distance between intention and purchase.", "toc"),
    P("9. Original synthesis. A comparative matrix of schemes, formats, settings, outcomes and limits.", "toc"),
    P("10. Limitations and evidence gaps. Heterogeneity, publication bias, missing field data and unresolved causal questions.", "toc"),
    P(
        "11. Conclusions and actionable recommendations. Ten actions for policymakers, retailers and label designers, with measures and review points.",
        "toc",
    ),
    P("Bibliography. 26 sources, all published 2016 or later, with stable identifiers.", "toc"),
    Spacer(1, 5 * 2.834),
    callout(
        "How to read this report",
        "Section 4 answers the behavioural question with the strongest available evidence. Section 9 is the report's original contribution: a single matrix that rows schemes by information content and format and columns by setting, design, measured outcome, stated premium and principal limit. Sections 10 and 11 state what the matrix cannot support.",
    ),
    PageBreak(),
]

# ------------------------------------------------------------------ executive summary
story += [
    P("Executive summary", "h1"),
    P(
        "Carbon labelling is no longer a niche communication device. It is a regulatory option, a retail merchandising decision and a research field that has produced an unusually large evidence base in a short time. The central question is narrower and harder than whether people care about carbon: when a real shopper stands at a shelf, or a real diner faces a menu, does disclosing the carbon intensity of a product change what is bought, and by how much? This report synthesises 26 sources published between 2016 and 2026, covering field experiments, randomised trials, online grocery experiments, discrete choice experiments, meta-analyses, qualitative studies and the policy instruments that now govern environmental claims.",
        "lead",
    ),
    P(
        "Three findings dominate. First, stated and revealed preferences for carbon-labelled products are real but their size depends heavily on what is measured. Willingness-to-pay estimates from discrete choice experiments and surveys cluster at modest premiums in many studies, yet some field and survey work reports premiums of 24 to 32 per cent for specific food products. The spread is not noise: it tracks product category, sample composition, the payment mechanism and whether the respondent is choosing between alternatives or naming a price for one item.",
        "body",
    ),
    P(
        "Second, effects on actual purchases are smaller and less consistent than the headline literature implies. The largest preregistered field experiment in the evidence base, conducted in a German student canteen with 29,478 main dishes, reported that the strongest information treatment reduced food-related carbon emissions by 9.2 per cent, lowered the likelihood of selecting a meat or fish dish by 7.1 percentage points and reduced food purchased by 2.3 per cent. That is a substantial result, but it comes from a single canteen, a short window and a menu with strong carbon variation. Large restaurant trials are much more muted: an 111,837-meal, 28-site worksite study found no evidence of change, a 96-site randomised trial with 54 analysed cafeterias found no significant effect, and a four-call-centre trial found a 1.5-percentage-point shift from meat to vegetarian that was concentrated in the first week and did not persist.",
        "body",
    ),
    P(
        "Third, format matters more than the simple presence of a label. Graded, colour-coded traffic-light designs generally outperformed binary yes-or-no marks and were understood better, while absolute numeric kilograms of carbon dioxide equivalent helped consumers make trade-offs but were associated with more processing cost, lower engagement and, in some designs, difficulty comparing items without a reference point. The evidence therefore does not support a single universal label design. It supports design selection matched to category, purchase occasion and the decision the label is meant to support.",
        "body",
    ),
    P(
        "The report's original synthesis table rows twenty-nine sources by scheme, format, setting, design, outcome, stated premium and principal limit. Its central finding is that the literature has strong internal validity for narrow questions and weak external validity for the question policymakers actually ask. Trials reliably show that a label can shift choices under the conditions it was tested in. They rarely show that a label reduces emissions at scale, because emissions depend on what people choose overall, how often, and whether the label changes the composition of the basket or only the price they pay.",
        "body",
    ),
    P(
        "Seven conclusions follow. One, labels are most credible and most effective when they are mandatory, auditable and tied to a recognised methodology. Two, the strongest evidence is for high-emission, high-visibility categories such as meat, dairy and prepared food, where the absolute difference between options is large. Three, graded labels improve comprehension relative to numeric-only and binary labels, but only when consumers understand the metric and the band boundaries. Four, passive shelf labels have modest effects; active interventions such as defaults, menu placement and category reorganisation produce larger shifts. Five, WTP is not the same as purchase: respondents will pay for a label in a survey more readily than they will change a habitual purchase in a store. Six, the policy environment matters: disclosure rules and enforcement can raise the credibility that determines whether a label works at all. Seven, the next evidence priority is large, preregistered, multi-market field trials with emissions outcomes, not more stated-preference studies.",
        "body",
    ),
    PageBreak(),
]

# ------------------------------------------------------------------ 1. introduction
story += [
    P("1. Introduction and scope", "h1"),
    P(
        "Governments and firms have been experimenting with carbon labelling for more than two decades. The first wave was voluntary and modest: an icon, a number or a logo intended to let a shopper compare the climate impact of a product. The second wave, which this report covers, is more institutional. The European Union's revised Empowering Consumers Directive introduces binding rules on sustainability claims and on the use of labels that are not certified by an authorised scheme, effective from 2026 and 2027 depending on the provision. The UK's Competition and Markets Authority has maintained a Green Claims Code and a compliance guide since 2021. Australia's Competition and Consumer Commission published a guide to environmental claims in 2023 with eight principles for truthful, substantiated and non-misleading claims. The regulatory direction is consistent: vague, offset-based or uncertified climate claims are increasingly treated as a compliance risk rather than a marketing option.",
        "body",
    ),
    P(
        "That regulatory shift raises a practical question for firms and for researchers. If a label becomes the default way to communicate climate performance, what will it actually do to purchasing behaviour? The literature contains answers to several related questions, but they are not the same question. Some studies ask whether consumers prefer a labelled product in a hypothetical choice. Some ask whether they will pay more in a lab auction. Some ask whether the number of labelled items sold changes in a canteen or a supermarket. Some ask whether the label reduces the emissions associated with the chosen purchase. Only the last is the policy-relevant outcome, and it is measured least often.",
        "body",
    ),
    P(
        "This report addresses the policy-relevant question in a deliberately bounded way. Its scope is the consumer-facing use of carbon or climate labels on packaged food, food service, household goods and, where the evidence is comparable, other consumer categories. It covers Europe, North America, Oceania and selected Asian markets, with emphasis on studies published from 2016 onward. It excludes industrial emissions accounting, corporate scope-three disclosure, and claims about the emissions of entire supply chains unless the study links them to a consumer choice. It also excludes non-climate environmental labels such as organic, fair trade and biodiversity marks, except where a study tests them in combination with a carbon label, because bundling changes the response and the combination is itself informative.",
        "body",
    ),
    PageBreak(),
]

# ------------------------------------------------------------------ 2. methodology
story += [
    P("2. Methodology and evidence base", "h1"),
    P(
        "This is a structured literature review with a quantitative synthesis of reported estimates. It is not a meta-analysis. The source set was assembled in two passes. The first pass identified peer-reviewed experiments, field trials and meta-analyses of consumer responses to environmental or carbon labels. The second pass identified the regulatory and policy documents that define what a label may claim, how it is enforced and what count as a sustainability claim. Policy documents are treated as primary sources for the rule, not as evidence about behaviour.",
        "body",
    ),
    P(
        "Inclusion required that a source be publicly available, named, dated, and either peer-reviewed, a preprint with a clear title and authors, a government or regulatory publication, or an established industry report. The study had to report consumer-facing information about carbon or climate impact and at least one outcome relating to awareness, understanding, stated preference, willingness to pay, purchase, consumption or emissions. Sources published before 2016 were excluded unless they were used only for historical context, and none are used for empirical claims in this report. Sources that could not be checked at the publisher, preprint or government record level were dropped.",
        "body",
    ),
    P(
        "The final set contains 26 sources. Of these, 21 are research or analysis sources, four are policy, regulatory or legal instruments, and one is an industry survey. The research sources include eight field or natural experiments, three stated-preference or choice experiments, three surveys, one qualitative study, four reviews or meta-analyses, one secondary-data analysis and one large-scale field experiment reported separately from the review set. Classification is by primary design, not by journal. A study that combines a survey with a field component is coded by the component that carries the causal claim.",
        "body",
    ),
    P(
        "Each source was coded for country or market, product category, label format, metric, study design, sample or transaction count, outcome measured, direction and size of reported effect, stated premium where available, and principal limitation. Reported effects were recorded as published, with the original unit retained. Where a study reported a percentage and a percentage-point effect for different outcomes, both were kept and not combined. Where a study reported a range, the range was kept rather than replaced by a midpoint. This convention matters because several of the most-cited numbers in the field are upper bounds or subgroup estimates rather than population averages.",
        "body",
    ),
    P(
        "The synthesis is original in three ways. It converts heterogeneous outcomes into a common comparative matrix without pretending they are the same construct. It separates design effects from market effects, so that a difference between two trials is not automatically attributed to geography. And it distinguishes evidence about the label from evidence about the claims regime that surrounds the label, which most reviews do not do. The comparative matrix in Section 9 is the report's own construction. It is a coding of the source set, not a new estimate of a pooled effect.",
        "body",
    ),
    PageBreak(),
]
