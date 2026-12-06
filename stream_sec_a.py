"""Story sections 1-5: front matter, executive summary, method, taxonomy, price, content."""
import os
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, PageBreak
from reportlab.lib import colors
from stream_lib import (P, BULLET, bullets, SMALL, NOTE, CAP, BODY, H1, H2, H3, TCELL, TCELL_B, TCELL_H,
                       NAVY, AMBER, SLATE, PALE, ROW, RULE, data_table, figure, callout, source_line,
                       COVER_T, COVER_S, COVER_M, FONT, FONT_B, FIGDIR)


def cover():
    from reportlab.platypus import Spacer, Table, TableStyle, Paragraph, PageBreak
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_LEFT

    s_title = ParagraphStyle("ct", parent=COVER_T, alignment=TA_LEFT)
    s_sub = ParagraphStyle("cs", parent=COVER_S, alignment=TA_LEFT)
    s_meta = ParagraphStyle("cm", parent=COVER_M, alignment=TA_LEFT)
    s_lab = ParagraphStyle("cl", parent=COVER_M, alignment=TA_LEFT, fontName=FONT_B)

    rule = Table([[""]], colWidths=[6.86 * inch], rowHeights=[2])
    rule.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#8A4B08"))]))

    meta_rows = [
        [Paragraph("PREPARED FOR", s_lab), Paragraph("Bountix order cmxbbwsv800t2o30xjwinxeje", s_meta),
         Paragraph("BRIEF", s_lab), Paragraph("cmxbbw3r700smo30xdt50pplc", s_meta)],
        [Paragraph("REPORT DATE", s_lab), Paragraph("6 December 2026", s_meta),
         Paragraph("EVIDENCE BASE", s_lab), Paragraph("37 named public sources", s_meta)],
        [Paragraph("SCOPE", s_lab), Paragraph("OECD economies; video and audio subscription platforms; consumers; post-2022", s_meta),
         Paragraph("EXCLUSIONS", s_lab), Paragraph("B2B entertainment, free ad-supported-only services, pre-2022 baselines", s_meta)],
        [Paragraph("STATUS", s_lab), Paragraph("Final for review", s_meta),
         Paragraph("MODEL OUTPUT", s_lab), Paragraph("Illustrative arithmetic, clearly labelled", s_meta)],
    ]
    mt = Table(meta_rows, colWidths=[1.02 * inch, 2.42 * inch, 1.12 * inch, 2.30 * inch])
    mt.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#2C4460")),
    ]))

    return [
        Spacer(1, 1.15 * inch),
        Paragraph("DATA INSIGHT REPORT", ParagraphStyle("k", parent=s_meta, fontName=FONT_B, fontSize=8.6, textColor=colors.HexColor("#D9A45B"))),
        Spacer(1, 0.22 * inch),
        Paragraph("Why Subscribers Leave", s_title),
        Spacer(1, 0.10 * inch),
        Paragraph("Churn drivers in streaming services across developed economies, 2022 onward", ParagraphStyle("ct2", parent=s_title, fontSize=19, leading=23)),
        Spacer(1, 0.22 * inch),
        rule,
        Spacer(1, 0.22 * inch),
        Paragraph("Cancellation behaviour, price sensitivity, content supply shifts, bundling and technical friction in video and audio subscription platforms, with an evidence register, an illustrative retention model and a source-linked bibliography.", s_sub),
        Spacer(1, 0.45 * inch),
        mt,
        Spacer(1, 0.5 * inch),
        Paragraph("Every quantitative claim carries a bracketed source key (S01-S37) resolved in the bibliography. Estimates are labelled at point of use. No primary data were collected and no figure is modelled without an explicit label.", COVER_M),
        PageBreak(),
    ]


def contents(page_map):
    from reportlab.platypus import Spacer, Table, TableStyle, Paragraph, PageBreak
    from reportlab.lib.styles import ParagraphStyle

    rows = [
        ["1", "Executive summary", page_map.get("1", "\u2014")],
        ["2", "Scope, method and evidence base", page_map.get("2", "\u2014")],
        ["3", "Churn driver taxonomy", page_map.get("3", "\u2014")],
        ["4", "Price sensitivity and thresholds", page_map.get("4", "\u2014")],
        ["5", "Content library shifts", page_map.get("5", "\u2014")],
        ["6", "Bundling, ad-supported tiers and retention levers", page_map.get("6", "\u2014")],
        ["7", "Technical friction and service reliability", page_map.get("7", "\u2014")],
        ["8", "What the evidence shows: statistical summary", page_map.get("8", "\u2014")],
        ["9", "Scenario retention model (illustrative)", page_map.get("9", "\u2014")],
        ["10", "Implications and measurement plan", page_map.get("10", "\u2014")],
        ["11", "Limitations and confidence", page_map.get("11", "\u2014")],
        ["12", "Bibliography (S01-S37)", page_map.get("12", "\u2014")],
    ]
    data = [[Paragraph("<b>Section</b>", TCELL_H), Paragraph("<b>Title</b>", TCELL_H), Paragraph("<b>Page</b>", TCELL_H)]]
    for n, t, pg in rows:
        data.append([Paragraph(n, TCELL_B), Paragraph(t, TCELL), Paragraph(str(pg), TCELL)])
    t = Table(data, colWidths=[0.62 * inch, 5.72 * inch, 0.52 * inch], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ROW]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("ALIGN", (2, 1), (2, -1), "RIGHT"),
    ]))

    dash_rows = [
        ["Premium SVOD gross churn (9 US services)", "5.0%", "2024 year-end", "S20"],
        ["Premium SVOD net churn after resubscribes", "2.8%", "2024 year-end", "S20"],
        ["UK cancellations with no re-subscription intended", "17% \u2192 25%", "2021 \u2192 2023", "S13"],
        ["U.S. adults who would cancel their favourite service at +$5/month", "61%", "2025", "S14"],
        ["U.S. adults who cancelled after a price increase (12 months)", "22%", "Sep 2026", "S16"],
        ["EU subscribers who cancelled due to price increases", "42% (Italy 48%)", "Jun 2024", "S17"],
        ["US scripted series released", "633 \u2192 481", "2022 \u2192 2023", "S23"],
        ["Original series, four global streamers", "395 \u2192 279", "2022 \u2192 2024", "S24"],
        ["Premium SVOD category growth", "+12% \u2192 +7%", "2024 \u2192 2025", "S19"],
    ]
    dt = data_table(["Indicator at a glance", "Value", "Period", "Ref."], dash_rows,
                   [4.05 * inch, 1.35 * inch, 1.10 * inch, 0.50 * inch], font=7.4)

    return [
        Spacer(1, 0.05 * inch),
        Paragraph("Contents", H1),
        Paragraph("Twelve sections, 37 named sources and five exhibits. Page numbers refer to the printed page.", NOTE),
        t,
        Spacer(1, 12),
        Paragraph("At a glance", H2),
        dt,
        source_line("Antenna (S20); Deloitte UK (S13); Deloitte US (S14); Bango/3Gem (S16); Bango (S17); Ampere Analysis (S23); Digital i (S24); Antenna (S19). Values are as reported; they are not a like-for-like panel."),
        Spacer(1, 10),
        Paragraph("How to read this report", H2),
P("Three labels are used. <b>Reported</b> means the figure appears in the cited publication. <b>Derived</b> means arithmetic performed on reported values, with the inputs shown. <b>Illustrative</b> means a scenario constructed for planning discussion, not an estimate of any real outcome."),
        PageBreak(),
    ]


def executive_summary():
    s = []
    s.append(Paragraph("1. Executive summary", H1))
    s.append(P("Streaming reached a structural turning point after 2022: subscriber growth flattened, cancellation rates stopped falling, and price became the most contested variable in the consumer relationship. This report examines why subscribers leave video and audio subscription services across developed economies, drawing on platform disclosures, national media regulators, survey research and peer-reviewed churn studies. It does not attempt to produce a single churn forecast. Its purpose is to separate drivers that are consistently observed from those that are plausible but thinly evidenced, and to give a retention leader a defensible basis for prioritisation."))

    s.append(Paragraph("What the evidence supports", H2))
    s.extend([
        P("<b>Churn is persistent and measurable, not a transient shock.</b> Premium US subscription video on demand (SVOD) posted a weighted average gross churn of 5.0% in 2024, against net churn of 2.8% once resubscribes were counted; gross churn rose to 5.2-5.3% in August-September 2024 [S20][S21]. In the United Kingdom, the share of respondents reporting a cancellation with no intention to return rose from 17% in 2021 to 25% in 2023 [S13]."),
        P("<b>Price is the most frequently named cause, but the stated cause often masks a value judgement.</b> 61% of U.S. respondents said they would cancel their favourite service if its monthly price rose by $5 [S14], and 22% reported cancelling a subscription after a price increase in the previous 12 months [S16]. In Europe, 42% reported a price-driven cancellation, peaking at 48% in Italy [S17]. Yet when respondents are asked to rank the first reason they would consider unsubscribing, content limitation dominates Europe (54%) while increasing prices account for only 4-6% [S18]. The gap between stated cause and ranked cause is itself a finding: price is often the proximate trigger for a decision that is really about perceived value."),
        P("<b>Content supply contracted exactly as the market matured.</b> US scripted series releases fell from 633 in both 2021 and 2022 to 481 in 2023 [S23], and original series across Netflix, Disney+, Max and Prime Video fell from 395 in 2022 to 279 in 2024 across measured markets [S24]. Licensed content overtook originals in viewing share in Q3 2023 [S24]. This weakens the top-ranked retention asset precisely when platforms are asking households to pay more."),
        P("<b>Bundling and control are the highest-leverage survey-measured levers.</b> 61% of U.S. adults said they would be more likely to retain a subscription if it were available through a lower-cost bundle; 40% said they had cancelled a service they wanted to keep because they could not pause or downgrade; 49% pay extra for features that were previously included [S16]. These are stated preferences, but they are consistent with the portfolio behaviour documented by platform pricing changes."),
        P("<b>Technical friction is a real but secondary mechanism.</b> Latency, jitter and rebuffering degrade perceived quality and initial viewing, and user-experience and payment-behaviour features appear among the strongest predictors in churn models [S30][S31][S32]. No public premium-SVOD study quantified churn attributable to quality of experience alone, so technical friction is treated here as an amplifier of other drivers rather than a primary cause."),
        P("<b>Retention economics are dominated by resubscription.</b> 22% of cancelers returned within three months, which is why gross and net churn diverge by roughly two percentage points [S20]; 73% of UK cancelers in 2022 expected to resubscribe [S12]. Interventions that reduce the pain of pausing or downgrading may preserve more value than interventions that attempt to block cancellation."),
    ])



    s.extend(callout("How to use the evidence register",
                    "The corroboration rule in Section 2.2 is applied throughout: a major claim needs at least two independent publications or datasets, single-survey claims are flagged, and company-reported subscriber movements are kept distinct from survey-based consumer attitudes. No pooled effect size is reported because the instruments, populations and churn definitions are not comparable.",
                    bg=colors.HexColor("#FBF3E7")))


    return s


def method():
    s = []
    s.append(Paragraph("2. Scope, method and evidence base", H1))

    s.append(Paragraph("2.1 Scope and definitions", H2))
    s.append(P("The report covers consumer subscription video on demand and audio streaming services offered to households in OECD member economies. The evidence is dominated by the United States, the United Kingdom and the EU-27, with a small number of cross-national surveys. Advertising-supported and free ad-supported-only services are included where they are the price point that a price-sensitive household actually chooses; pure free services are out of scope. Business-to-business entertainment, corporate licensing and bundled telecommunications wholesale arrangements are excluded."))
    s.append(P("<b>Churn</b> is defined as the loss of a paying subscription over a stated period. Two measures are used. <i>Gross churn</i> divides cancellations in a period by subscribers at the start of the period. <i>Net churn</i> subtracts resubscribes, so it measures the stock loss that remains. The distinction is not cosmetic: it explains why platform-level retention can look stable while cancellation volumes are high. <i>Cancellation</i> refers to an explicit termination or non-renewal, and is distinguished from suspension, downgrade and non-payment. Survey responses about cancelling a service are self-reports and may include temporary pauses."))
    s.append(P("<b>Post-2022</b> means the analysis weights data published from 2022 onward. Pre-2022 figures appear only where they establish a baseline or a break (for example the 2020-2022 scripted-series peak). No causal identification is claimed anywhere in the report."))

    s.append(Paragraph("2.2 Method", H2))
    s.extend(bullets([
        "<b>Desk review of named public sources.</b> Sources were selected for independent origin: company disclosures, regulator and statistical research, academic/conference literature, and commercial market data. Trade-press summaries were used only to reach the underlying publisher and are cited to that publisher where the original is paywalled.",
        "<b>Inclusion criteria.</b> The source must be publicly accessible or a named publisher's published report; must report a figure, definition or mechanism relevant to consumer subscription churn; and must be dated 2018 or later, with post-2022 weighting. Sources that reported only B2B or pre-subscription streaming metrics were excluded.",
        "<b>Extraction.</b> For each source we recorded the population, fieldwork or reporting period, sample size where published, the exact metric definition, the value, and the URL. Where a report gave a range or a weighted average, the range was retained rather than averaged.",
        "<b>Coding.</b> Findings were coded into six driver families: price and affordability; content and library; portfolio and bundling; technical service quality; life-event and usage patterns; and conversion (password sharing, account migration, ad-tier switching). Coding was descriptive; no automated text analysis was used.",
        "<b>Corroboration rule.</b> A major claim is treated as supported only when at least two independent publications or datasets point in the same direction. Independence means different data collectors, not different articles repeating one press release. Where only one source exists, the claim is presented as single-source and flagged.",
        "<b>No pooled estimation.</b> Because churn definitions, samples and question wordings differ, no meta-analysis or pooled churn rate was computed. Cross-source comparisons are presented as ranges with the source-specific bases stated.",
    ]))

    



    
    return s


def taxonomy():
    s = []
    s.append(Paragraph("3. Churn driver taxonomy", H1))
    s.append(P("Churn in subscription video is best understood as a decision under substitution, not as a single event. A household cancels when the perceived value of the service falls below the value of the next-best use of the same money, and when the cost of leaving (lost access, re-onboarding, lost shared profiles) is lower than the cost of staying. The taxonomy below separates triggers that act at a point in time from those that erode value gradually, because they require different interventions."))

    s.append(Paragraph("3.1 Two axes: timing and mechanism", H2))
    s.append(P("The first axis is <b>timing</b>. <i>Triggered</i> churn follows a discrete event: a price change, a content removal, a service outage, a billing failure or a life event such as moving house. <i>Gradual</i> churn follows a slow decline in engagement or relevance, often visible only in usage data. The second axis is <b>mechanism</b>: affordability, perceived content value, portfolio convenience, reliability, or switching costs. A useful diagnosis distinguishes the trigger from the underlying mechanism, because the same price increase can be survivable when content is strong and fatal when it is not."))
    s.append(P("The taxonomy is deliberately not a ranking. Relative importance is market-, household- and contract-specific, and the published evidence does not support a universal order. What the evidence does support is that price and content dominate the stated-reason literature, while technical and payment friction are smaller but more actionable for operators."))

    s.append(Paragraph("3.2 The six driver families", H2))
    s.append(data_table(
        ["Driver family", "Mechanism", "Typical evidence in the report", "Confidence", "Design implication"],
        [
            ["Price and affordability", "Perceived value no longer covers price; opportunity cost rises; competitor price gaps widen", "61% would cancel at +$5 [S14]; 22% U.S. / 42% EU cancelled after increases [S16, S17]; 40% cite saving money as the main reason [S15]", "High for association; low for elasticity", "Test smaller, more frequent and better-communicated adjustments; preserve a low-price entry point"],
            ["Content and library", "Joined for a title or genre; catalogue thins; freshness falls; licensed vs original mix changes", "54% rank content limitation first in Europe [S18]; originals 395 \u2192 279 [S24]; scripted series 633 \u2192 481 [S23]", "High for supply trend; moderate for causal effect on churn", "Defend must-have genres and franchise depth; measure completion and search success, not just add volume"],
            ["Portfolio and bundling", "Too many subscriptions; inability to pause or downgrade; bundle value unclear; ad-tier mismatch", "61% more likely to retain via lower-cost bundle; 40% cancelled a wanted service with no pause/downgrade; 49% pay for previously included features [S16]", "Moderate; stated preference", "Offer pause, downgrade and transparent bundles; simplify the plan ladder"],
            ["Technical service quality", "Latency, jitter, rebuffering, low bitrate, app or payment failure; poor start-up", "User-experience and payment features rank high in churn models [S30-S32]; latency/jitter affect initial buffering and MOS [S29]", "Moderate for mechanism; thin for subscription-level magnitude", "Instrument QoE and failed payments; treat reliability as a retention metric, not only a support cost"],
            ["Life events and usage patterns", "Household change, budget shift, seasonal viewing, dormancy, shared-account renegotiation", "Engagement is the strongest predictor in model studies [S30, S31]; 73% of UK cancelers expected to return [S12]; 22% returned within three months [S20]", "Moderate to high for return; weak for prediction from public data", "Cohort and lifecycle models; win-back and pause flows rather than blanket discounts"],
            ["Conversion and portfolio entry", "Password sharing, account migration, ad-tier switching, trial-to-paid", "Netflix added 9.3M in Q1 2024 and 8.0M in Q2 2024, partly from paid-sharing conversion [S33, S34]", "High for volumes; attribution to retention is indirect", "Measure conversion and net adds separately from churn; do not count conversion as retention"],
        ],
        [1.02 * inch, 1.28 * inch, 1.90 * inch, 1.12 * inch, 1.52 * inch], font=6.7))
    s.append(source_line("Author's synthesis of the cited sources. Confidence reflects the strength and independence of the evidence for the mechanism, not the size of the effect."))

    
    return s


def price():
    s = []
    s.append(Paragraph("4. Price sensitivity and thresholds", H1))
    s.append(P("Price is the variable platforms control most directly and the variable consumers most often cite. The evidence shows three distinct things: a high stated tolerance for cancellation at a sharp price increase, a substantial share of already-realised price-driven cancellations, and a weak relationship between the size of a price change and the size of the reaction once content and bundle context are held constant. That last point is an inference from the pattern, not a measured elasticity."))

    s.extend(figure(
        os.path.join(FIGDIR, "fig1_price_vs_content.png"),
        "Figure 1. Price-triggered cancellation and first-ranked reasons to consider unsubscribing",
        "Sources: Deloitte US Digital Media Trends 2025 [S14]; Bango Subscription Snapshot via 3Gem [S16]; Bango European Subscription Wars [S17]; Oliver Wyman Media Consumer Survey 2024 [S18].",
        extra="Note: panel A mixes stated intent (Deloitte) with reported behaviour (Bango). The bases, fieldwork years and question wording differ; the panels are not a single scale."))

    s.append(Paragraph("4.1 What the price data show", H2))
    s.extend(bullets([
        "<b>The $5 anchor.</b> In the Deloitte U.S. survey of 3,575 respondents aged 14 and older (fieldwork October-November 2025), 61% said they would cancel their favourite service if monthly prices increased by $5, and 73% said they were frustrated that services continue to raise prices. The same survey reports churn of around 40% and average household streaming spend of $69 per month [S14].",
        "<b>Realised behaviour.</b> A Bango survey of 2,500 U.S. adults (3Gem fieldwork, 24-30 September 2026) found that 22% had cancelled a subscription after a price increase in the previous 12 months, while 61% said they would be more likely to retain subscriptions through a lower-cost bundle [S16].",
        "<b>European intensity.</b> In a Bango survey of 5,000 European subscribers, 42% had recently cancelled a subscription due to price increases, peaking at 48% in Italy. The same survey put average annual European subscription spend at EUR 696, excluding standard TV, phone and internet bills [S17].",
        "<b>The reason mix.</b> Simon-Kucher's Global Streaming Study found that more than four in five respondents selected subscription price as the most important purchase criterion, up four percentage points year on year; two in five cited saving money as the biggest reason for cancelling, and about a third of cancelers cited high price. Willingness to pay per subscription fell by almost 30% year on year, while total willingness to pay fell by almost 10% [S15].",
        "<b>The UK cut.</b> Ofcom's 2023 VoD survey found that among those who had unsubscribed, 24% of Netflix cancelers cited price increases, while 27% of Netflix, 31% of Amazon Prime and 23% of Disney+ cancelers said the service was too expensive; 29% of Prime and 30% of Disney+ cancelers said they were not using the service enough to justify the cost [S10].",
        "<b>The 2024 UK update.</b> In Ofcom's 2024 survey, 32% of Netflix cancelers said the service was too expensive and 28% said its price had increased; for Amazon Prime, 38% said they did not use it enough to justify the cost and 31% cited a promotional offer that had ended [S11].",
    ]))

    s.append(Paragraph("4.2 Price events and observed responses", H2))
    s.append(P("Company-reported results allow a limited event study, but the episodes are confounded. The 2022 Netflix losses coincide with the Russian withdrawal and intensifying competition, and the company itself described UCAN churn as \"slightly elevated but now returning to levels seen prior to the price increases\" [S02]. The Disney+ episode is the cleanest illustration of why attribution is hard: a December 2022 increase from $7.99 to $10.99 for the ad-free tier coincided with a 2.4 million net decline, but 3.8 million of that came from Disney+ Hotstar in India, while the US and other international markets gained 1.4 million [S06][S07][S08]. Management characterised the loss as \"de minimis\" relative to the price change [S06]. Across the same period the pattern was a one-off loss followed by normalisation: Netflix reported global declines in Q2 2022 and a return to growth in Q3 2022 as the advertising tier launched, while Disney+ gained subscribers outside the United States as its US losses mounted [S01][S03][S04][S05][S09]."))
    

    s.append(Paragraph("4.3 Why the reaction is not a simple price elasticity", H2))
    s.append(P("Three moderators appear consistently. First, <b>the alternative set</b>: a household that already pays for five services reacts differently from one that pays for one, and the \"too many subscriptions\" motive (30% of those considering cancellation in Simon-Kucher's study [S15]) is a portfolio problem as much as a price problem. Second, <b>the tier they would move to</b>: the existence of an ad-supported or mobile-only option converts a cancellation into a downgrade, which is why 40% of Bango respondents cancelled a service they wanted to keep only because pausing or downgrading was unavailable [S16]. Third, <b>the perceived content rationale</b>: when a specific title or genre is the reason for subscribing, a price increase is more easily absorbed than when the catalogue is generic [S18][S24]."))

    return s


def content():
    s = []
    s.append(Paragraph("5. Content library shifts", H1))
    s.append(P("Content is the most frequently cited reason for considering unsubscribing in European surveys, yet the industry has been reducing the volume of new scripted output and leaning more heavily on licensed libraries. This section examines that shift and what it implies for retention. The evidence is strongest on supply; the link from supply to individual cancellation is inferential, because viewing and cancellation are not observed at the same level of detail."))

    s.extend(figure(
        os.path.join(FIGDIR, "fig3_content.png"),
        "Figure 2. Scripted and original series supply, 2020-2024",
        "Sources: Ampere Analysis via IBC, 24 January 2024 [S23]; Digital i, Are You Still Watching? (2024) via senalnews and Advanced Television, 22 May 2025 [S24].",
        extra="Note: panel A counts US scripted series; panel B counts original series on four global streamers in measured markets. The panels are not the same unit and should not be added."))

    s.append(Paragraph("5.1 The supply contraction", H2))
    s.extend(bullets([
        "<b>US scripted series.</b> Ampere Analysis counted 633 scripted US series released in each of 2021 and 2022, against 510 in 2020 and 481 in 2023. Netflix reduced its releases from 107 in 2022 to 68 in 2023; Peacock fell by 20 titles, Hulu by 11, Max by 9 and Paramount+ by 4. The number of US commissions by the top eight SVODs fell from 342 to 202, while international commissions fell from 429 to 295 [S23].",
        "<b>Global originals.</b> Digital i reported 395 original series on Netflix, Disney+, Max and Prime Video in 2022, falling to 279 in 2024 across measured markets, a decline of about 29%. Licensed programming overtook originals in viewing share for the first time in Q3 2023, and library titles such as <i>Grey's Anatomy</i> recorded more than two billion global viewing hours in 2024 [S24].",
        "<b>The rate of new-title growth slowed before the absolute count fell.</b> Parrot Analytics reported that the growth rate of new quarterly streaming titles fell from 11% pre-pandemic to 3.9% by the relevant quarter, and that the global supply of originals had risen 296% from early 2020 through Q2 2024 before decelerating [S25].",
        "<b>Perception matters as well as count.</b> Hub Research found that the share of consumers saying streaming services produce more originals than others declined in 2024 for the first time in several years, even as 60% agreed that more shows are available in places different from where they originally aired [S26].",
    ]))

    s.append(Paragraph("5.2 Why a smaller library can still retain", H2))
    s.append(P("A shrinking slate is not automatically a retention problem. Two features of the evidence suggest the opposite for part of the market. First, licensed and library content is cheap relative to originals and can sustain completion: the report cites the dominance of long-running library dramas as evidence that familiarity is an asset, not a substitute for newness [S24]. Second, consumers appear to value <i>access</i> more than <i>newness</i>: 60% agreeing that more shows are available elsewhere indicates that the market is treating content as a portfolio across services rather than a single-slate bet [S26]. The European Commission's evidence review reports that about 75% of users of major services say they are more likely to continue subscribing as original content increases, consistent with original output retaining a motivational role even as its volume falls [S29]."))
    s.append(P("The counter-argument is that the top-ranked reason in Europe is content limitation [S18]. If content is the reason people consider leaving, then a narrower slate reduces the marginal reason to stay, even if it lowers cost per hour. The tension is real and unresolved in the public evidence. The most defensible reading is that content strategy should be segmented: a core of must-have genres and franchises for price-sensitive and acquisition-sensitive households, with a leaner experimental slate for premium tiers."))


    return s